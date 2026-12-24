<h1>Konveksi: Lapisan Batas Termal dan Korelasi Nusselt</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 03. Konversi Energi dan Termofluida<br>
<strong>Rumpun:</strong> Perpindahan Kalor dan Massa<br>
<strong>Buku:</strong> 39</p>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Batas Cakupan:</strong> Konveksi bebas dan paksa; lapisan batas termal dan momentum; bilangan tak berdimensi (Nu, Pr, Gr, Ra); difusivitas termal &alpha;; korelasi Nusselt konveksi bebas (McAdams, Churchill-Chu) dan paksa (flat plate, pipe flow, cylinder crossflow) tingkat pengantar; pengantar pendidihan/pengembunan (rincian di Buku 40) dan aliran dua fasa pengantar. <strong>TIDAK</strong> membahas derivasi lapisan batas penuh, reaktor atau aliran dua fasa mendalam (milik Buku 40), serta tidak membahas CFD dan pemodelan turbulensi (milik Buku 12).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons.<br>
2. Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill.<br>
3. Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press.</p>
<details>
<summary><h2>Bab 1: Fondasi Perpindahan Kalor Konveksi</h2></summary>
<p><strong>Catatan:</strong> Pengantar mekanisme konveksi, hukum pendinginan Newton, dan perbedaan konveksi paksa dengan bebas.</p>
  <details>
  <summary><h3>A. Hakikat Fisik Perpindahan Kalor Konveksi</h3></summary>
  <p><strong>Catatan:</strong> Konveksi memadukan konduksi lokal di dekat dinding dan adveksi oleh gerak fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran difusi molekuler dan gerak makroskopik fluida dalam konveksi.</p>
  <h4>Poin bahasan</h4><p>Konduksi pada lapisan fluida diam di dinding; transportasi entalpi oleh adveksi; peran kecepatan fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>q'' = fluks kalor (W/m^2); u = kecepatan fluida (m/s); k_f = konduktivitas termal fluida (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di dinding (y=0), berlaku kondisi tanpa selip sehingga q''_s = -k_f (dT/dy)|_{y=0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat panas 80 C ditiup udara 25 C; jika gradien suhu di dinding -2000 K/m dan k_f = 0,026 W/m.K, maka q''_s = 52 W/m^2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsep fisik; derivasi persamaan Navier-Stokes tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep konduksi dari Buku 37. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira konveksi hanya terjadi akibat gerak fluida tanpa konduksi pada sublapisan di dinding.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Pendinginan Newton dan Koefisien h</h3></summary>
  <p><strong>Catatan:</strong> Rumus empiris praktis yang menghubungkan fluks kalor dengan beda suhu permukaan-fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hukum pendinginan Newton untuk menghitung laju perpindahan kalor konveksi.</p>
  <h4>Poin bahasan</h4><p>Definisi h lokal dan rata-rata; luas perpindahan kalor A_s; resistansi termal konveksi R_conv.</p>
  <h4>Definisi &amp; notasi</h4><p>q = h A_s (T_s - T_inf); h = koefisien konveksi (W/m^2.K); T_s = suhu dinding; T_inf = suhu fluida bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_conv = 1 / (h A_s) dalam satuan K/W. Untuk permukaan datar, h rata-rata adalah integral h_x dibagi panjang L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat 0,5 m^2 bersuhu 90 C dalam udara 30 C dengan h = 25 W/m^2.K melepaskan q = 25 x 0,5 x (90 - 30) = 750 W.</p>
  <h4>Batas Cakupan</h4><p>Koefisien h bukan sifat termodinamika fluida, melainkan fungsi aliran dan geometri.</p>
  <h4>Keterkaitan</h4><p>Analogi resistansi termal terhubung dengan Buku 37. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai h selalu konstan untuk fluida tertentu tanpa memperhatikan kecepatan atau geometri.</p>
  </details>
  <details>
  <summary><h3>C. Konveksi Paksa versus Konveksi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Dua mode utama penggerak aliran fluida dalam perpindahan kalor konveksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan kasus rekayasa sebagai konveksi paksa, bebas, atau campuran.</p>
  <h4>Poin bahasan</h4><p>Sumber penggerak (pompa/kipas vs gaya apung); orde nilai h untuk udara dan air; konveksi campuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Konveksi paksa: h udara 25-250 W/m^2.K; konveksi bebas: h udara 2-25 W/m^2.K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan parameter Gr/Re^2: jauh lebih kecil dari 1 berarti paksa dominan; jauh lebih besar dari 1 berarti bebas dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendingin CPU berkipas (Re = 20.000, Gr = 1e6 -> Gr/Re^2 = 0,0025 << 1) adalah konveksi paksa, sedangkan radiator ruang tanpa kipas (Re ~ 0) adalah konveksi bebas.</p>
  <h4>Batas Cakupan</h4><p>Korelasi terperinci masing-masing mode dibahas di Bab 5 sampai Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan untuk pemilihan korelasi Nusselt. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 1 & 6.</p>
  </details>
  <details>
  <summary><h3>D. Difusivitas Termal dan Sifat Fluida</h3></summary>
  <p><strong>Catatan:</strong> Peran sifat termofisika fluida pada suhu film dalam korelasi konveksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung difusivitas termal dan menentukan sifat fluida pada suhu film.</p>
  <h4>Poin bahasan</h4><p>Definisi massa jenis, viskositas dinamik/kinematik, panas jenis c_p, konduktivitas k, dan difusivitas termal alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>alpha = k / (rho c_p) dalam satuan m^2/s; T_f = (T_s + T_inf) / 2 (suhu film).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk udara pada T_f = 300 K: k = 0,0263 W/m.K, rho = 1,1614 kg/m^3, c_p = 1007 J/kg.K, sehingga alpha = 2,25e-5 m^2/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung T_f jika T_s = 100 C dan T_inf = 20 C: T_f = (100+20)/2 = 60 C (333 K).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan tabel sifat standar; tidak membahas model persamaan keadaan gas nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan wajib bagi semua bilangan tak berdimensi di Bab 3. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Aliran Internal dan Eksternal dalam Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan topologi aliran di luar benda dibandingkan di dalam saluran tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan geometri aliran eksternal dan internal beserta suhu acuan masing-masing.</p>
  <h4>Poin bahasan</h4><p>Pelat datar, silinder, bola (eksternal) vs pipa dan duktus (internal); suhu bebas T_inf vs suhu curah T_m.</p>
  <h4>Definisi &amp; notasi</h4><p>T_inf = suhu fluida bebas eksternal (C atau K); T_m(x) = suhu curah rata-rata aliran internal (C atau K); x = posisi aksial (m); D = diameter dalam pipa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada aliran eksternal dipakai T_inf; pada aliran internal dipakai suhu rata-rata curah T_m(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran udara di luar sayap pesawat adalah eksternal; aliran air pendingin di dalam tabung radiator adalah internal.</p>
  <h4>Batas Cakupan</h4><p>Geometri heat exchanger lengkap dibahas pada buku terpisah (Buku 42).</p>
  <h4>Keterkaitan</h4><p>Memandu pemilihan Bab 5-6 (eksternal) atau Bab 7-9 (internal). Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 6 & 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konsep Lapisan Batas Kecepatan dan Termal</h2></summary>
<p><strong>Catatan:</strong> Gambaran fisik perkembangan lapisan batas momentum dan termal di sepanjang permukaan.</p>
  <details>
  <summary><h3>A. Lapisan Batas Kecepatan (Momentum)</h3></summary>
  <p><strong>Catatan:</strong> Zona tipis di dekat dinding tempat kecepatan berubah dari nol hingga 99% kecepatan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi ketebalan lapisan batas kecepatan dan pengaruh viskositas.</p>
  <h4>Poin bahasan</h4><p>Kondisi tanpa selip; definisi delta pada u/u_inf = 0,99; tegangan geser dinding tau_s.</p>
  <h4>Definisi &amp; notasi</h4><p>delta = ketebalan lapisan batas kecepatan pada u/u_inf = 0,99 (m); u = kecepatan lokal (m/s); u_inf = kecepatan bebas (m/s); tau_s = tegangan geser dinding (Pa); mu = viskositas dinamik (Pa.s); C_f = koefisien gesekan kulit (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>tau_s = mu (du/dy)|_{y=0}; C_f = tau_s / (0,5 rho u_inf^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat datar x = 0,2 m dengan Re_x = 10.000, ketebalan laminar delta ≈ 5x/sqrt(Re_x) = 5(0,2)/100 = 10 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus interpretasi fisik; solusi persamaan Blasius penuh tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan mekanika fluida Buku 09. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Batas Termal</h3></summary>
  <p><strong>Catatan:</strong> Zona di dekat permukaan tempat suhu fluida berubah dari T_s menuju T_inf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ketebalan lapisan batas termal dan hubungannya dengan gradien suhu dinding.</p>
  <h4>Poin bahasan</h4><p>Definisi delta_t pada (T_s - T)/(T_s - T_inf) = 0,99; evolusi h_x terhadap jarak x.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_t = ketebalan lapisan batas termal pada (T_s - T)/(T_s - T_inf) = 0,99 (m); h_x = koefisien konveksi lokal (W/m^2.K); k_f = konduktivitas termal fluida (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>h_x = -k_f (dT/dy)|_{y=0} / (T_s - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara (Pr = 0,71) di x = 0,2 m dengan delta = 10 mm, tebal termal delta_t ≈ delta / Pr^(1/3) = 11,2 mm; pada x = 0,05 m nilainya setengah lebih tipis sehingga h_x dua kali lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derivasi persamaan energi diferensial lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman penurunan h_x sepanjang pelat. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Transisi Laminar ke Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Perubahan struktur aliran dari berlapis teratur menjadi acak dengan pencampuran kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lokasi transisi menggunakan bilangan Reynolds kritis pada pelat datar.</p>
  <h4>Poin bahasan</h4><p>Kriteria Re_x,c = 5 x 10^5 untuk pelat datar; efek turbulensi terhadap delta dan koefisien h.</p>
  <h4>Definisi &amp; notasi</h4><p>Re_x = bilangan Reynolds lokal (-); Re_x,c = bilangan Reynolds kritis transisi pelat datar (5 x 10^5); nu = viskositas kinematik (m^2/s); x_c = lokasi transisi (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_x = rho u_inf x / mu = u_inf x / nu; lokasi transisi x_c = Re_x,c nu / u_inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara (nu = 1,5e-5 m^2/s) pada u_inf = 10 m/s mengalami transisi di x_c = 5e5 x 1,5e-5 / 10 = 0,75 m.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan turbulensi k-epsilon atau LES tidak dibahas (milik Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan korelasi laminar vs campuran di Bab 5. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Ketebalan Lapisan Batas dengan Pr</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan pertumbuhan lapisan batas kecepatan dan termal melalui bilangan Prandtl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi apakah delta_t lebih tipis atau lebih tebal daripada delta berdasarkan nilai Pr.</p>
  <h4>Poin bahasan</h4><p>Skala delta/delta_t ~ Pr^(1/3) untuk fluida Pr >= 0,6; kasus gas, air, minyak, dan logam cair.</p>
  <h4>Definisi &amp; notasi</h4><p>delta = tebal lapisan batas kecepatan (m); delta_t = tebal lapisan batas termal (m); Pr = bilangan Prandtl fluida (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>delta / delta_t ≈ Pr^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk minyak mesin (Pr = 1000), delta/delta_t ≈ 10 sehingga lapisan batas termal sepuluh kali lebih tipis dari kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Rumus skala berlaku untuk pendekatan lapisan batas laminar pelat datar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan eksponen Pr^(1/3) pada korelasi Nusselt. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Analogi Reynolds dan Chilton-Colburn</h3></summary>
  <p><strong>Catatan:</strong> Hubungan praktis antara koefisien gesekan kulit dan koefisien perpindahan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi koefisien konveksi dari faktor gesekan menggunakan analogi Chilton-Colburn.</p>
  <h4>Poin bahasan</h4><p>Bilangan Stanton St; faktor j_H; syarat berlakunya analogi Reynolds (Pr = 1) vs Chilton-Colburn (0,6 < Pr < 60).</p>
  <h4>Definisi &amp; notasi</h4><p>St = bilangan Stanton = Nu/(Re Pr) (-); C_f = koefisien gesekan kulit (-); j_H = faktor Colburn (-); c_p = panas jenis tekanan konstan (J/kg.K); rho = massa jenis (kg/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>St Pr^(2/3) = C_f / 2; St = Nu / (Re Pr) = h / (rho c_p u_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika C_f,x = 0,004 dan udara (Pr = 0,71, Pr^(2/3) = 0,796), maka St_x = 0,002 / 0,796 = 0,00251.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk aliran dengan pemisahan parah seperti di belakang silinder.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hambatan aliran (Buku 09) dengan transfer kalor. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai analogi Reynolds sederhana untuk minyak ber-Pr tinggi tanpa faktor koreksi Pr^(2/3).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bilangan Tak Berdimensi dalam Konveksi</h2></summary>
<p><strong>Catatan:</strong> Definisi fisik dan rumus kelompok tak berdimensi utama: Re, Pr, Nu, Gr, dan Ra.</p>
  <details>
  <summary><h3>A. Bilangan Reynolds (Re)</h3></summary>
  <p><strong>Catatan:</strong> Rasio gaya inersia terhadap gaya viskositas sebagai penentu rezim aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Re untuk berbagai panjang karakteristik L_c.</p>
  <h4>Poin bahasan</h4><p>Pemilihan L_c: x/L untuk pelat, D untuk pipa dan silinder, D_h untuk saluran non-lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Re = bilangan Reynolds (-); L_c = panjang karakteristik geometri (m); u = kecepatan aliran (m/s); rho = massa jenis (kg/m^3); mu = viskositas dinamik (Pa.s); nu = viskositas kinematik (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Re = rho u L_c / mu = u L_c / nu.</p>
  <h4>Contoh &amp; latihan</h4><p>Air (nu = 1,0e-6 m^2/s) mengalir di pipa D = 0,05 m pada u = 0,8 m/s memiliki Re = 0,8 x 0,05 / 1e-6 = 40.000 (turbulen).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi konveksi; penurunan analisis dimensional penuh ada di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Masukan utama seluruh korelasi konveksi paksa. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Prandtl (Pr)</h3></summary>
  <p><strong>Catatan:</strong> Rasio difusivitas momentum terhadap difusivitas termal fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan nilai Pr untuk kelompok fluida umum.</p>
  <h4>Poin bahasan</h4><p>Logam cair (Pr << 1), gas (Pr ~ 0,7), air (Pr ~ 1-10), minyak kental (Pr >> 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pr = bilangan Prandtl (-); nu = difusivitas momentum (m^2/s); alpha = difusivitas termal (m^2/s); c_p = panas jenis (J/kg.K); k = konduktivitas termal (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pr = nu / alpha = mu c_p / k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara pada 300 K: mu = 1,85e-5 Pa.s, c_p = 1007 J/kg.K, k = 0,0263 W/m.K menghasilkan Pr = 0,708.</p>
  <h4>Batas Cakupan</h4><p>Nilai Pr hanya bergantung pada sifat fluida dan suhu, bukan kecepatan.</p>
  <h4>Keterkaitan</h4><p>Penghubung lapisan batas momentum dan termal dari Bab 2. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Nusselt (Nu)</h3></summary>
  <p><strong>Catatan:</strong> Rasio perpindahan kalor konveksi terhadap konduksi murni pada lapisan fluida setebal L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi hasil korelasi Nu menjadi koefisien konveksi h.</p>
  <h4>Poin bahasan</h4><p>Makna Nu = 1 (konduksi murni); Nu lokal vs Nu rata-rata; penentuan panjang karakteristik L.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu = bilangan Nusselt tak berdimensi (-); h = koefisien konveksi (W/m^2.K); L = panjang karakteristik (m); k_f = konduktivitas termal fluida (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu = h L / k_f sehingga h = Nu k_f / L.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Nu = 120, k_f = 0,026 W/m.K, dan L = 0,5 m, maka h = 120 x 0,026 / 0,5 = 6,24 W/m^2.K.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari bilangan Biot karena Nu memakai konduktivitas fluida k_f, bukan padatan k_s.</p>
  <h4>Keterkaitan</h4><p>Hasil akhir dari seluruh korelasi Bab 5-13. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menukar konduktivitas padatan k_s dengan fluida k_f saat menghitung h dari Nu.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Grashof (Gr) dan Ekspansi Termal</h3></summary>
  <p><strong>Catatan:</strong> Rasio gaya apung terhadap gaya viskositas dalam konveksi bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Gr dan koefisien ekspansi termal beta untuk gas ideal.</p>
  <h4>Poin bahasan</h4><p>Definisi Gr; pendekatan gas ideal beta = 1 / T_f (dalam Kelvin); pengaruh beda suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Gr_L = bilangan Grashof (-); g = percepatan gravitasi (9,81 m/s^2); beta = koefisien ekspansi termal (K^-1); T_s = suhu dinding (K); T_inf = suhu fluida bebas (K); L = panjang karakteristik (m); nu = viskositas kinematik (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gr_L = g beta (T_s - T_inf) L^3 / nu^2; untuk gas ideal beta = 1 / T_f [K^-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara T_f = 330 K (beta = 0,00303 K^-1), dT = 60 K, L = 0,5 m, nu = 1,9e-5 m^2/s: Gr = 9,81 x 0,00303 x 60 x 0,125 / 3,61e-10 = 6,18e8.</p>
  <h4>Batas Cakupan</h4><p>Untuk cairan, beta harus dibaca dari tabel sifat cairan, bukan 1/T.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan konveksi bebas di Bab 10-13. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Bilangan Rayleigh (Ra)</h3></summary>
  <p><strong>Catatan:</strong> Perkalian Grashof dan Prandtl yang menentukan rezim konveksi bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Ra dan menggunakannya untuk mengidentifikasi transisi konveksi bebas.</p>
  <h4>Poin bahasan</h4><p>Definisi Ra; nilai kritis pelat vertikal Ra_c ≈ 10^9; perbedaan Ra laminar vs turbulen.</p>
  <h4>Definisi &amp; notasi</h4><p>Ra_L = bilangan Rayleigh = Gr_L Pr (-); Ra_c = Rayleigh kritis transisi pelat vertikal (~10^9); alpha = difusivitas termal (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ra_L = Gr_L Pr = g beta (T_s - T_inf) L^3 / (nu alpha).</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh 3D dengan Pr = 0,705: Ra_L = 6,18e8 x 0,705 = 4,36e8 (masih di bawah 10^9, rezim laminar).</p>
  <h4>Batas Cakupan</h4><p>Ra juga digunakan pada ruang tertutup (enclosure) di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Parameter utama korelasi Churchill-Chu dan McAdams. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>F. Bilangan Peclet (Pe) dan Ringkasan Tabel Kelompok</h3></summary>
  <p><strong>Catatan:</strong> Parameter gabungan Re.Pr untuk transportasi adveksi relatif terhadap difusi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh bilangan tak berdimensi konveksi dalam satu peta keputusan.</p>
  <h4>Poin bahasan</h4><p>Pe = Re Pr; perbandingan cepat Nu vs Bi; alur pemilihan parameter untuk kasus paksa dan bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pe = bilangan Peclet = Re Pr (-); u = kecepatan aliran (m/s); L = panjang karakteristik (m); alpha = difusivitas termal (m^2/s); Bi = bilangan Biot (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pe = u L / alpha = Re Pr.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air pada Re = 5000 dan Pr = 6, Pe = 30.000 sehingga adveksi sangat mendominasi difusi aksial.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konduksi transien dengan Bi ada di Buku 37 dan Buku 45.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi parameter sebelum masuk korelasi. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Strategi Penentuan Sifat Fluida dan Pemakaian Korelasi</h2></summary>
<p><strong>Catatan:</strong> Prosedur baku membaca tabel sifat, memilih suhu referensi, dan menghindari galat korelasi.</p>
  <details>
  <summary><h3>A. Suhu Film dan Suhu Curah Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Aturan penentuan suhu evaluasi sifat fluida untuk aliran eksternal dan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan suhu evaluasi sifat fluida yang benar sesuai jenis aliran.</p>
  <h4>Poin bahasan</h4><p>T_f = (T_s + T_inf)/2 untuk eksternal; T_m = (T_m,i + T_m,o)/2 untuk internal.</p>
  <h4>Definisi &amp; notasi</h4><p>T_f = suhu film evaluasi aliran eksternal (K atau C); T_m = suhu curah rata-rata aliran internal (K atau C); T_m,i = suhu masuk (C); T_m,o = suhu keluar (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika aliran masuk pipa 20 C dan keluar 60 C, sifat dievaluasi pada T_m = 40 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat 120 C dalam udara 20 C, evaluasi sifat di T_f = 70 C (343 K).</p>
  <h4>Batas Cakupan</h4><p>Untuk cairan sangat kental, korelasi Sieder-Tate menambah koreksi rasio viskositas mu/mu_s.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat sifat hingga 20-30% pada beda suhu besar. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6 & 8.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi Linear Tabel Sifat Termofisika</h3></summary>
  <p><strong>Catatan:</strong> Teknik cepat memperoleh nilai k, nu, alpha, dan Pr di antara baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan interpolasi linear yang rapi untuk sifat udara dan air.</p>
  <h4>Poin bahasan</h4><p>Rumus interpolasi dua titik; verifikasi satuan SI; cek tren perubahan terhadap suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>y = sifat terinterpolasi; y_1, y_2 = nilai sifat pada suhu tabel T_1, T_2; k (W/m.K), nu (m^2/s), alpha (m^2/s), Pr (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>y = y_1 + (T - T_1)/(T_2 - T_1) x (y_2 - y_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nu udara pada 300 K = 15,89e-6 dan pada 350 K = 20,92e-6 m^2/s, pada 325 K diperoleh 18,41e-6 m^2/s.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi linear cukup akurat untuk rentang interval tabel buku teks standar.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang di seluruh contoh Bab 5 sampai Bab 15. Sumber: Çengel & Ghajar (2020), ed. ke-6, Lampiran A.</p>
  </details>
  <details>
  <summary><h3>C. Batas Validitas dan Ketidakpastian Korelasi Empiris</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa korelasi konveksi empiris memiliki toleransi kesalahan sekitar 15-25%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa rentang Re, Pr, dan Ra sebelum menerapkan korelasi Nusselt.</p>
  <h4>Poin bahasan</h4><p>Sumber deviasi eksperimen; kondisi permukaan kasar; pentingnya mencantumkan rentang validitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Re, Pr, Ra = bilangan tak berdimensi penentu validitas korelasi (-); galat relatif korelasi empiris tunggal (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidakpastian umum korelasi konveksi tunggal: ±15% sampai ±25%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan memakai korelasi Dittus-Boelter pada Re = 1.500 karena hanya valid untuk aliran turbulen Re >= 10.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik regresi eksperimental tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Membentuk disiplin verifikasi insinyur di Bab 17. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7 & 8.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Enam Langkah Perhitungan Konveksi</h3></summary>
  <p><strong>Catatan:</strong> Urutan kerja sistematis dari sketsa geometri sampai verifikasi kewajaran nilai h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur kerja standar untuk setiap soal konveksi paksa maupun bebas.</p>
  <h4>Poin bahasan</h4><p>1) Sketsa & kondisi batas, 2) Suhu referensi, 3) Sifat fluida, 4) Re atau Ra, 5) Korelasi Nu, 6) Hitung h dan q.</p>
  <h4>Definisi &amp; notasi</h4><p>A_s = luas permukaan perpindahan kalor (m^2); h = koefisien konveksi (W/m^2.K); q = laju kalor (W); T_s, T_inf = suhu dinding dan fluida (C atau K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi akhir: bandingkan nilai h dengan rentang fisik wajar (udara bebas 2-25, udara paksa 25-250 W/m^2.K).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil perhitungan udara diam menunjukkan h = 500 W/m^2.K, periksa ulang satuan atau eksponen.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk analisis satu dimensi tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Kerangka kerja seragam untuk Bab 5 hingga Bab 18. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Bila Suhu Permukaan atau Keluaran Tidak Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus desain dengan T_s atau T_m,o yang harus ditebak di awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan iterasi sederhana hingga nilai suhu tebakan konvergen.</p>
  <h4>Poin bahasan</h4><p>Tebak T_s awal, evaluasi sifat di T_f, hitung h dan T_s baru, ulangi jika selisih > 2 K.</p>
  <h4>Definisi &amp; notasi</h4><p>T_s,baru, T_s,lama = tebakan suhu permukaan iterasi berurutan (C); T_f = suhu film evaluasi ulang (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria berhenti praktis: |T_s,baru - T_s,lama| <= 1 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua putaran iterasi umumnya sudah cukup untuk udara dan air karena sifat berubah perlahan terhadap T.</p>
  <h4>Batas Cakupan</h4><p>Solusi numerik sistem terkopel penuh tidak dibahas (milik Buku 46).</p>
  <h4>Keterkaitan</h4><p>Mendukung contoh perhitungan rekayasa di Bab 5 sampai Bab 13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8 & 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konveksi Paksa pada Pelat Datar</h2></summary>
<p><strong>Catatan:</strong> Korelasi Nusselt lokal dan rata-rata untuk aliran sejajar di atas pelat datar.</p>
  <details>
  <summary><h3>A. Pelat Datar Laminar Lokal dan Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Korelasi klasik Blasius/Pohlhausen untuk pelat datar bersuhu seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_x dan Nu_L untuk aliran laminar sejajar pelat datar.</p>
  <h4>Poin bahasan</h4><p>Syarat Pr >= 0,6 dan Re_L <= 5e5; hubungan Nu_L = 2 Nu_x(L).</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_x = Nusselt lokal (-); Nu_L = Nusselt rata-rata sepanjang pelat L (-); Re_x, Re_L = Reynolds lokal dan ujung pelat (-); Pr = bilangan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_x = 0,332 Re_x^0,5 Pr^(1/3); Nu_L = 0,664 Re_L^0,5 Pr^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Re_L = 1,0e5 dan Pr = 0,71 (Pr^(1/3)=0,892): Nu_L = 0,664 x 316,23 x 0,892 = 187,3.</p>
  <h4>Batas Cakupan</h4><p>Untuk logam cair (Pr << 1), digunakan korelasi khusus terpisah.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan panel surya dan pelat pendingin datar. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Pelat Datar Turbulen dan Aliran Campuran</h3></summary>
  <p><strong>Catatan:</strong> Korelasi untuk pelat panjang yang mengalami transisi dari laminar ke turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_L rata-rata pada pelat datar dengan aliran campuran.</p>
  <h4>Poin bahasan</h4><p>Syarat 5e5 <= Re_L <= 1e7 dan 0,6 <= Pr <= 60; arti konstanta 871 pada Re_x,c = 5e5.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_L = Nusselt rata-rata pelat datar (-); Re_L = Reynolds ujung pelat (5e5-1e7); Re_x,c = Reynolds kritis transisi (5e5); Pr = bilangan Prandtl (0,6-60).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = (0,037 Re_L^0,8 - 871) Pr^(1/3).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_L = 1,5e6 dan Pr = 0,71: Re_L^0,8 = 87.285; Nu_L = (0,037 x 87.285 - 871) x 0,892 = 2.104.</p>
  <h4>Batas Cakupan</h4><p>Jika aliran sudah turbulen sejak x=0 (tripped), suku -871 dihilangkan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk dinding kendaraan atau atap gedung besar. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus laminar murni padahal Re_L sudah melampaui 5 x 10^5.</p>
  </details>
  <details>
  <summary><h3>C. Pelat Datar dengan Fluks Kalor Seragam</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan koefisien korelasi antara kondisi T_s konstan dan q''_s konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan suhu permukaan lokal maksimum pada pelat berpemanas seragam.</p>
  <h4>Poin bahasan</h4><p>Konstanta laminar 0,453 vs 0,332; suhu tertinggi terjadi di ujung belakang pelat x = L.</p>
  <h4>Definisi &amp; notasi</h4><p>q''_s = fluks kalor permukaan konstan (W/m^2); T_s(x) = suhu permukaan lokal (C); h_x = koefisien konveksi lokal (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_x = 0,453 Re_x^0,5 Pr^(1/3) (laminar); Nu_x = 0,0308 Re_x^0,8 Pr^(1/3) (turbulen).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada q''_s = 400 W/m^2, T_inf = 25 C, dan h_x(L) = 16 W/m^2.K, suhu ujung pelat T_s(L) = 25 + 400/16 = 50 C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyebaran panas konduksi lateral di dalam pelat.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk elemen pemanas datar dan papan sirkuit. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Panjang Awal Tidak Dipanaskan (Unheated Starting Length)</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian korelasi bila pemanasan baru dimulai pada x = xi > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_x saat lapisan batas kecepatan berkembang lebih dulu daripada termal.</p>
  <h4>Poin bahasan</h4><p>Faktor koreksi [1 - (xi/x)^(3/4)]^(-1/3) untuk laminar; efek terhadap h_x di awal zona panas.</p>
  <h4>Definisi &amp; notasi</h4><p>xi = panjang awal pelat tidak dipanaskan (m); x = jarak dari tepi depan pelat (m); Nu_x(xi) = Nusselt lokal dengan awal tak dipanaskan (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_x(xi) = Nu_x(0) / [1 - (xi/x)^(3/4)]^(1/3) (laminar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika xi = 0,2 m dan x = 0,4 m, faktor pembagi adalah (1 - 0,5^0,75)^(1/3) = 0,740 sehingga Nu_x meningkat ~35%.</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran turbulen digunakan pangkat berbeda (9/10 dan 1/9).</p>
  <h4>Keterkaitan</h4><p>Melengkapi variasi kondisi batas pelat datar. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Terpadu Pelat Datar</h3></summary>
  <p><strong>Catatan:</strong> Latihan lengkap dari sifat udara hingga total daya kalor pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan laju perpindahan kalor pelat datar dua sisi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi T_f, hitung Re_L, pilih korelasi campuran, hitung h dan q total.</p>
  <h4>Definisi &amp; notasi</h4><p>L = panjang pelat searah aliran (m); W = lebar pelat (m); A_s = luas perpindahan kalor (m^2); u_inf = kecepatan udara (m/s); q = laju kalor total (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = h A_s (T_s - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat 1,2 m x 0,8 m pada T_s = 80 C dalam udara 20 C (u=8 m/s, T_f=50 C, nu=1,8e-5 m^2/s, k=0,0274 W/m.K, Pr=0,71): Re_L = 5,33e5; Nu_L = (0,037 x (5,33e5)^0,8 - 871) x 0,71^(1/3) = 482,6 (dibulatkan 483); h = 482,6 x 0,0274 / 1,2 = 11,02 W/m^2.K; untuk dua sisi pelat (A_s = 1,92 m^2) diperoleh q = 11,02 x 1,92 x 60 = 1.269 W. Latihan: hitung ulang jika u = 12 m/s (kunci: Re_L = 8,0e5, Nu_L = 965).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan radiasi termal; efek radiasi akan dipelajari di Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menjadi template penyelesaian soal aliran eksternal datar. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konveksi Paksa Aliran Silang pada Silinder dan Bola</h2></summary>
<p><strong>Catatan:</strong> Korelasi empiris untuk aliran melintang tabung tunggal, pipa, dan bola.</p>
  <details>
  <summary><h3>A. Fenomena Fisik Aliran Melintang Silinder</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan lapisan batas dan terbentuknya daerah wake di belakang silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan variasi h lokal di sekeliling silinder melintang aliran.</p>
  <h4>Poin bahasan</h4><p>Titik stagnasi depan (theta=0); titik pisah laminar (~80 deg) vs turbulen (~140 deg); pemulihan h di daerah wake.</p>
  <h4>Definisi &amp; notasi</h4><p>theta = sudut dari titik stagnasi depan silinder (deg); D = diameter luar silinder (m); Re_D = bilangan Reynolds berbasis diameter (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_D = u_inf D / nu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran udara melintasi pipa, koefisien h maksimum berada di titik stagnasi depan dan minimum dekat titik pisah.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi vortex shedding terperinci berada di cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa korelasi rata-rata silinder bersifat empiris. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Hilpert untuk Silinder Melintang</h3></summary>
  <p><strong>Catatan:</strong> Korelasi pangkat sederhana yang sangat populer untuk estimasi cepat pipa silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel konstanta C dan m korelasi Hilpert berdasarkan rentang Re_D.</p>
  <h4>Poin bahasan</h4><p>Tabel C dan m untuk 5 rentang Re_D (0,4 sampai 4e5); bentuk juga berlaku untuk penampang non-lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>C, m = konstanta empiris korelasi Hilpert berdasarkan rentang Re_D (-); Nu_D = Nusselt rata-rata silinder (-); Pr = bilangan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = C Re_D^m Pr^(1/3). Untuk 4000 <= Re_D <= 40000: C = 0,193, m = 0,618.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_D = 10.000 dan Pr = 0,71: Nu_D = 0,193 x (10000^0,618) x 0,892 = 51,1.</p>
  <h4>Batas Cakupan</h4><p>Gunakan sifat fluida pada suhu film T_f.</p>
  <h4>Keterkaitan</h4><p>Alternatif cepat sebelum memakai Churchill-Bernstein. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Churchill-Bernstein untuk Semua Re_D</h3></summary>
  <p><strong>Catatan:</strong> Satu rumus tunggal yang mencakup rentang penuh Re_D dari merayap hingga sangat turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_D menggunakan korelasi Churchill-Bernstein.</p>
  <h4>Poin bahasan</h4><p>Syarat Pe_D = Re_D Pr >= 0,2; keunggulan akurasi untuk perhitungan berbasis komputer/skrip.</p>
  <h4>Definisi &amp; notasi</h4><p>Pe_D = Re_D Pr = bilangan Peclet berbasis diameter (-); Nu_D = Nusselt rata-rata Churchill-Bernstein (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 0,3 + [0,62 Re_D^0,5 Pr^(1/3) / (1 + (0,4/Pr)^(2/3))^(1/4)] x [1 + (Re_D/282000)^(5/8)]^(4/5).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Re_D = 10.000 dan Pr = 0,71: diperoleh Nu_D = 53,6 (konsisten dengan Hilpert 51,0).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan tanda kurung dan eksponen saat menghitung dengan kalkulator.</p>
  <h4>Keterkaitan</h4><p>Korelasi standar industri untuk pipa terpapar angin. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Konveksi Paksa pada Bola (Korelasi Whitaker)</h3></summary>
  <p><strong>Catatan:</strong> Rumus perpindahan kalor untuk tetesan cairan, pelet, atau bola baja yang didinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju pendinginan bola tunggal menggunakan korelasi Whitaker.</p>
  <h4>Poin bahasan</h4><p>Evaluasi sifat di T_inf dan koreksi (mu/mu_s)^(1/4); batas 3,5 <= Re_D <= 7,6e4.</p>
  <h4>Definisi &amp; notasi</h4><p>mu = viskositas fluida pada T_inf (Pa.s); mu_s = viskositas fluida pada suhu dinding T_s (Pa.s); D = diameter bola (m); Nu_D = Nusselt bola (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 2 + (0,4 Re_D^0,5 + 0,06 Re_D^(2/3)) Pr^0,4 (mu/mu_s)^(1/4).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola Re_D = 2000, Pr = 0,71, mu/mu_s = 1: Nu_D = 2 + (17,89 + 9,52) x 0,872 = 25,9.</p>
  <h4>Batas Cakupan</h4><p>Suku angka 2 menyatakan batas konduksi murni pada fluida diam (Re = 0).</p>
  <h4>Keterkaitan</h4><p>Aplikasi pada proses pengeringan butiran dan pendinginan termokopel. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Susunan Bank Tabung (Tube Bank)</h3></summary>
  <p><strong>Catatan:</strong> Gambaran awal aliran silang melintasi sekumpulan tabung sejajar atau selang-seling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan susunan aligned dan staggered serta definisi kecepatan maksimum V_max.</p>
  <h4>Poin bahasan</h4><p>Pitch longitudinal S_L dan transversal S_T; kenaikan turbulensi dan peningkatan Nu pada baris belakang.</p>
  <h4>Definisi &amp; notasi</h4><p>S_T = pitch transversal antar tabung (m); S_L = pitch longitudinal (m); D = diameter tabung (m); V_max = kecepatan maksimum di celah (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk susunan sejajar: V_max = [S_T / (S_T - D)] V.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S_T = 2D, maka kecepatan di celah antar tabung menjadi dua kali kecepatan datang V.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lengkap penukar kalor tabung dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju aplikasi industri boiler dan kondensor. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dasar Konveksi Paksa Aliran Internal (Pipa)</h2></summary>
<p><strong>Catatan:</strong> Konsep kecepatan rata-rata, suhu curah, dan daerah masuk hidrodinamik serta termal.</p>
  <details>
  <summary><h3>A. Kecepatan Rata-Rata dan Diameter Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Definisi parameter aliran pada pipa bundar dan saluran berpenampang non-bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Re untuk pipa lingkaran maupun duktus persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Definisi V_avg = m_dot/(rho A_c); rumus D_h = 4 A_c / P; kriteria aliran laminar Re_D < 2300.</p>
  <h4>Definisi &amp; notasi</h4><p>V_avg = kecepatan rata-rata (m/s); m_dot = laju aliran massa (kg/s); A_c = luas penampang saluran (m^2); P = keliling basah (m); D_h = diameter hidrolik (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_h = 4 A_c / P. Untuk duktus persegi a x b: D_h = 2ab / (a + b).</p>
  <h4>Contoh &amp; latihan</h4><p>Duktus HVAC 0,4 m x 0,2 m memiliki D_h = 2(0,08)/(0,6) = 0,267 m.</p>
  <h4>Batas Cakupan</h4><p>D_h digunakan untuk Re dan Nu, bukan langsung untuk luas permukaan perpindahan kalor.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan analisis rugi gesekan pipa Buku 09. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Suhu Curah Rata-Rata (T_m) dan Neraca Energi</h3></summary>
  <p><strong>Catatan:</strong> Penghubung laju aliran massa, perubahan suhu fluida, dan fluks kalor dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu keluar fluida dalam pipa menggunakan neraca energi.</p>
  <h4>Poin bahasan</h4><p>Konsep mixing-cup temperature T_m; perbedaan kasus q''_s konstan (kenaikan T_m linear) dan T_s konstan (eksponensial).</p>
  <h4>Definisi &amp; notasi</h4><p>T_m = suhu curah mixing-cup (C); T_m,i, T_m,o = suhu masuk dan keluar (C); c_p = panas jenis fluida (J/kg.K); q = laju kalor (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = m_dot c_p (T_m,o - T_m,i).</p>
  <h4>Contoh &amp; latihan</h4><p>Air (c_p = 4180 J/kg.K) 0,2 kg/s dipanaskan dari 20 C menjadi 50 C menyerap q = 0,2 x 4180 x 30 = 25.080 W.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengabaikan perubahan energi kinetik dan potensial fluida.</p>
  <h4>Keterkaitan</h4><p>Prasyarat utama untuk semua desain pemanas pipa di Bab 8. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Daerah Masuk Hidrodinamik dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Panjang pipa yang dibutuhkan sebelum profil kecepatan dan suhu menjadi berkembang penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi panjang masuk laminar dan turbulen pada pipa.</p>
  <h4>Poin bahasan</h4><p>L_h,lam ≈ 0,05 Re_D D; L_t,lam ≈ 0,05 Re_D Pr D; aliran turbulen L_h ≈ L_t ≈ 10 D.</p>
  <h4>Definisi &amp; notasi</h4><p>L_h = panjang masuk hidrodinamik (m); L_t = panjang masuk termal (m); D = diameter dalam pipa (m); Re_D, Pr = bilangan Reynolds dan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pipa D = 0,02 m dengan aliran turbulen, panjang masuk praktis ≈ 10 x 0,02 = 0,20 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air laminar Re = 1000, Pr = 5, D = 0,02 m: L_t = 0,05 x 1000 x 5 x 0,02 = 5,0 m.</p>
  <h4>Batas Cakupan</h4><p>Banyak pipa pendek berada pada daerah masuk sehingga korelasi berkembang penuh akan meremehkan h.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan korelasi berkembang penuh vs daerah masuk. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Log Mean Temperature Difference (LMTD) Pipa Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Beda suhu rata-rata logaritmik untuk pipa bersuhu dinding T_s seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perpindahan kalor dan suhu keluaran pada pipa T_s konstan.</p>
  <h4>Poin bahasan</h4><p>Penurunan eksponensial beda suhu; definisi dT_lm; rumus T_m,o eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>dT_lm = beda suhu rata-rata logaritmik (C atau K); dT_i = T_s - T_m,i (C); dT_o = T_s - T_m,o (C); A_s = luas dinding dalam pipa (m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_m,o = T_s - (T_s - T_m,i) exp[-h A_s / (m_dot c_p)]; dT_lm = (dT_o - dT_i) / ln(dT_o / dT_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_s = 100 C, T_m,i = 20 C, dan (h A_s)/(m_dot c_p) = 0,693, maka T_m,o = 100 - 80 x 0,5 = 60 C.</p>
  <h4>Batas Cakupan</h4><p>Gunakan dT_lm, bukan rata-rata aritmetik, ketika dT_o/dT_i jauh dari 1.</p>
  <h4>Keterkaitan</h4><p>Konsep ini diperluas untuk penukar kalor di Buku 42. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetik suhu untuk menghitung q pada pipa yang sangat panjang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbedaan Aliran Laminar dan Turbulen Internal</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan cepat profil kecepatan, koefisien h, dan rugi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off peningkatan perpindahan kalor versus daya pompa.</p>
  <h4>Poin bahasan</h4><p>Nu konstan pada laminar berkembang penuh vs fungsi Re^0,8 pada turbulen; efek kekasaran pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_lam = Nusselt laminar berkembang penuh (-); Re_D = Reynolds pipa (-); dP = penurunan tekanan aliran (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_laminar = 4,36 (q''_s konstan) atau 3,66 (T_s konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Meningkatkan Re dari 1500 ke 15000 menaikkan Nu dari ~4 menjadi ~45, tetapi menaikkan rugi tekanan secara drastis.</p>
  <h4>Batas Cakupan</h4><p>Optimasi pompa dan biaya operasi dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Membuka pemilihan korelasi pipa di Bab 8. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Korelasi Nusselt untuk Aliran Internal Pipa</h2></summary>
<p><strong>Catatan:</strong> Kumpulan rumus standar laminar, turbulen Dittus-Boelter, Gnielinski, dan daerah masuk.</p>
  <details>
  <summary><h3>A. Aliran Laminar Berkembang Penuh dalam Pipa</h3></summary>
  <p><strong>Catatan:</strong> Solusi analitik eksak bilangan Nusselt konstan untuk pipa lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai Nu = 4,36 atau 3,66 sesuai kondisi batas termal dinding.</p>
  <h4>Poin bahasan</h4><p>Syarat Re_D < 2300 dan x > L_t; catatan bahwa Nu tidak bergantung pada Re maupun Pr.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_D = Nusselt laminar pipa bundar (-); q''_s = fluks kalor dinding konstan (W/m^2); T_s = suhu dinding konstan (C); k_f = konduktivitas fluida (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 4,36 (fluks konstan q''_s); Nu_D = 3,66 (suhu dinding konstan T_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak di pipa D = 0,02 m (k = 0,14 W/m.K) pada T_s konstan memiliki h = 3,66 x 0,14 / 0,02 = 25,6 W/m^2.K.</p>
  <h4>Batas Cakupan</h4><p>Untuk saluran persegi/segitiga digunakan tabel Nu rasio aspek.</p>
  <h4>Keterkaitan</h4><p>Pipa penukar panas oli sering beroperasi di rezim ini. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Dittus-Boelter untuk Aliran Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Korelasi klasik paling umum untuk pemanasan dan pendinginan fluida di pipa mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_D aliran turbulen berkembang penuh dengan Dittus-Boelter.</p>
  <h4>Poin bahasan</h4><p>Syarat 0,6 <= Pr <= 160, Re_D >= 10.000, L/D >= 10; eksponen n = 0,4 (pemanasan) atau 0,3 (pendinginan).</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_D = Nusselt pipa turbulen (-); Re_D = Reynolds berbasis diameter (>=10.000); Pr = Prandtl (0,6-160); n = 0,4 (pemanasan) atau 0,3 (pendinginan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 0,023 Re_D^0,8 Pr^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Air dipanaskan (n=0,4) pada Re_D = 40.000 dan Pr = 5,0: Re_D^0,8 = 4804,6; Pr^0,4 = 1,904; Nu_D = 0,023 x 4804,6 x 1,904 = 210,4.</p>
  <h4>Batas Cakupan</h4><p>Galat dapat mencapai 25% jika beda suhu dinding-fluida sangat besar.</p>
  <h4>Keterkaitan</h4><p>Korelasi andalan desain cepat di industri proses. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai n=0,3 saat fluida sedang dipanaskan atau memakainya pada Re = 4000.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Sieder-Tate dan Gnielinski</h3></summary>
  <p><strong>Catatan:</strong> Korelasi lanjutan untuk beda suhu besar dan wilayah transisi Re = 3000-10000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih Gnielinski atau Sieder-Tate ketika Dittus-Boelter kurang akurat.</p>
  <h4>Poin bahasan</h4><p>Koreksi (mu/mu_s)^0,14 pada Sieder-Tate; penggunaan faktor gesekan f Darcy pada Gnielinski.</p>
  <h4>Definisi &amp; notasi</h4><p>f = faktor gesekan Darcy pipa mulus (-); mu, mu_s = viskositas dinamik pada T_m dan T_s (Pa.s); Nu_D = Nusselt korelasi Gnielinski (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gnielinski: Nu_D = [(f/8)(Re_D - 1000)Pr] / [1 + 12,7(f/8)^0,5 (Pr^(2/3) - 1)].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Re_D = 5000, Pr = 0,71, dan f = 0,038: Gnielinski memberikan Nu_D = 16,4.</p>
  <h4>Batas Cakupan</h4><p>Faktor gesekan f dapat diestimasi dengan korelasi Petukhov untuk pipa mulus.</p>
  <h4>Keterkaitan</h4><p>Direkomendasikan oleh Bergman untuk ketelitian lebih tinggi. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Aliran Laminar Daerah Masuk (Hausen/Sieder-Tate)</h3></summary>
  <p><strong>Catatan:</strong> Korelasi untuk pipa pendek yang belum berkembang penuh secara termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_D rata-rata menggunakan bilangan Graetz pada daerah masuk laminar.</p>
  <h4>Poin bahasan</h4><p>Definisi Gz_D = (D/L) Re_D Pr; korelasi Hausen untuk T_s konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gz_D = bilangan Graetz = (D/L) Re_D Pr (-); L = panjang pipa (m); D = diameter dalam pipa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 3,66 + [0,0668 (D/L) Re_D Pr] / [1 + 0,04 ((D/L) Re_D Pr)^(2/3)].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Gz_D = 100, suku tambahan memberi +6,68 / (1 + 0,04 x 21,54) = +3,59 sehingga Nu_D = 7,25.</p>
  <h4>Batas Cakupan</h4><p>Semakin besar L/D, nilai Nu_D mendekati batas 3,66.</p>
  <h4>Keterkaitan</h4><p>Penting pada tabung kecil radiator atau microchannel pengantar. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Pipa Pemanas Air</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus lengkap menentukan panjang pipa yang diperlukan untuk memanaskan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang L pipa tembaga agar air mencapai suhu target.</p>
  <h4>Poin bahasan</h4><p>Tentukan T_m, evaluasi sifat, hitung m_dot, Re_D, Nu_D, h, lalu pecahkan persamaan LMTD untuk L.</p>
  <h4>Definisi &amp; notasi</h4><p>L = panjang pipa yang diperlukan (m); D = diameter pipa (m); h = koefisien konveksi dalam pipa (W/m^2.K); m_dot = laju massa (kg/s); c_p = panas jenis (J/kg.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>L = -[m_dot c_p / (h pi D)] ln[(T_s - T_m,o)/(T_s - T_m,i)].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h = 1500 W/m^2.K, D = 0,025 m, m_dot = 0,5 kg/s, c_p = 4180, T_s=100, T_i=20, T_o=60 C: L = 12,3 m.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi dinding tembaga dan fouling.</p>
  <h4>Keterkaitan</h4><p>Integrasi antara Bab 7 dan Bab 8. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konveksi Paksa pada Geometri Non-Silinder dan Ringkasan Eksternal</h2></summary>
<p><strong>Catatan:</strong> Ekstensi korelasi untuk duktus persegi, anulus, dan pembanding pilihan korelasi.</p>
  <details>
  <summary><h3>A. Aliran Turbulen pada Duktus Persegi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan diameter hidrolik D_h pada korelasi Dittus-Boelter untuk saluran HVAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien konveksi udara dalam saluran persegi panjang.</p>
  <h4>Poin bahasan</h4><p>D_h = 2ab/(a+b); luas permukaan dinding P x L = 2(a+b)L; kehati-hatian pada rasio aspek ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>a, b = lebar dan tinggi duktus persegi panjang (m); D_h = 2ab/(a+b) (m); Re_Dh = Reynolds berbasis D_h (-); Nu_Dh = Nusselt berbasis D_h (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_Dh = V D_h / nu; h = Nu_Dh k_f / D_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Duktus 0,3 m x 0,15 m (D_h = 0,2 m) membawa udara V = 5 m/s (nu=1,6e-5 m^2/s): Re_Dh = 62.500 (turbulen).</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran laminar di saluran non-bundar, D_h saja tidak cukup akurat.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung pada sistem pengondisian udara. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Konveksi dalam Ruang Anulus Pipa Konsentris</h3></summary>
  <p><strong>Catatan:</strong> Perpindahan kalor pada penukar kalor pipa ganda antara tabung dalam dan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan D_h dan koefisien h untuk aliran di ruang anulus.</p>
  <h4>Poin bahasan</h4><p>Definisi D_h = D_o - D_i; perbandingan perpindahan kalor dinding dalam vs dinding luar terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>D_i = diameter luar pipa dalam (m); D_o = diameter dalam pipa luar (m); D_h = D_o - D_i = diameter hidrolik anulus (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_h = D_o - D_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa luar D_o = 0,08 m dan pipa dalam D_i = 0,05 m menghasilkan D_h = 0,03 m.</p>
  <h4>Batas Cakupan</h4><p>Tabel Nu_i dan Nu_o untuk laminar anulus berbeda bergantung rasio D_i/D_o.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung ke double-pipe heat exchanger di Buku 42. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Peningkatan Konveksi dengan Kekasaran dan Sirip Internal</h3></summary>
  <p><strong>Catatan:</strong> Gambaran konseptual teknik pasif untuk menaikkan koefisien h di dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan termal dan penalti penurunan tekanan dari permukaan kasar.</p>
  <h4>Poin bahasan</h4><p>Tabung beralur, kawat spiral (twisted tape), micro-fin; konsep thermal enhancement factor.</p>
  <h4>Definisi &amp; notasi</h4><p>f = faktor gesekan pipa yang ditingkatkan (-); Nu = Nusselt permukaan kasar/bersirip internal (-); rasio peningkatan termal vs penalti tekan (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan h sering diikuti kenaikan faktor gesekan f dalam proporsi serupa atau lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat spiral internal dapat menaikkan Nu aliran laminar hingga 2 kali lipat dengan kenaikan rugi tekan 3-4 kali.</p>
  <h4>Batas Cakupan</h4><p>Desain sirip eksternal rinci sudah dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 38 dan Buku 39 dalam rekayasa nyata. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Keputusan Cepat Korelasi Konveksi Paksa</h3></summary>
  <p><strong>Catatan:</strong> Peta perbandingan satu halaman untuk seluruh korelasi Bab 5 hingga Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih korelasi konveksi paksa yang tepat tanpa bingung antar rumus.</p>
  <h4>Poin bahasan</h4><p>Pelat datar, silinder, bola, pipa laminar, pipa turbulen, duktus; suhu evaluasi dan rentang validitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Re_L, Re_D, Re_Dh = panjang karakteristik Reynolds sesuai geometri (-); T_f, T_m = suhu evaluasi sifat fluida (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Re_L (eksternal pelat), Re_D (silinder/bola/pipa), dan Re_Dh (duktus).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat datar Re=1e5 -> 0,664 Re^0,5 Pr^(1/3); Pipa Re=4e4 -> Dittus-Boelter 0,023 Re^0,8 Pr^n.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fluida non-Newtonian atau aliran supersonik.</p>
  <h4>Keterkaitan</h4><p>Panduan referensi cepat sebelum beralih ke konveksi bebas. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Perbandingan Pendinginan dengan Udara vs Air</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa air memiliki h puluhan kali lipat lebih tinggi dari udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju perpindahan kalor pipa yang sama untuk udara dan air.</p>
  <h4>Poin bahasan</h4><p>Perbedaan konduktivitas termal k_f dan bilangan Pr antara gas dan cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>h_air, h_udara = koefisien konveksi air dan udara (W/m^2.K); k_f = konduktivitas termal fluida (W/m.K); Pr = bilangan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada geometri identik, h_air / h_udara umumnya berada di rentang 20 hingga 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Air di pipa D=0,025 m menghasilkan h ≈ 2500 W/m^2.K, sedangkan udara pada kecepatan sama hanya ≈ 50 W/m^2.K.</p>
  <h4>Batas Cakupan</h4><p>Daya pompa perlu dipertimbangkan saat memilih cairan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian konveksi paksa dengan intuisi rekayasa. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Fondasi Konveksi Bebas (Alami)</h2></summary>
<p><strong>Catatan:</strong> Mekanisme gaya apung, profil kecepatan khas, dan bilangan Rayleigh pada pelat vertikal.</p>
  <details>
  <summary><h3>A. Mekanisme Gaya Apung dan Gradien Kerapatan</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perbedaan suhu menciptakan sirkulasi fluida tanpa pompa atau kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan terbentuknya gaya apung dan perbedaannya dengan aliran paksa.</p>
  <h4>Poin bahasan</h4><p>Pemanasan fluida di dekat dinding panas menurunkan rho; naiknya plume fluida hangat; pendekatan Boussinesq.</p>
  <h4>Definisi &amp; notasi</h4><p>F_buoyancy = gaya apung per satuan volume (N/m^3); g = percepatan gravitasi (9,81 m/s^2); rho = massa jenis fluida (kg/m^3); beta = koefisien ekspansi termal (K^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_buoyancy = g (rho_inf - rho) ≈ g rho beta (T - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara di dekat dinding vertikal panas 70 C dalam ruangan 20 C mengalami kenaikan gaya apung menuju ke atas.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Boussinesq berlaku selama variasi kerapatan relatif kecil.</p>
  <h4>Keterkaitan</h4><p>Dasar fisik seluruh korelasi Bab 10-13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Profil Kecepatan dan Suhu pada Pelat Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Ciri khas lapisan batas konveksi bebas yang kecepatan keduanya nol di dinding dan di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menafsirkan profil kecepatan serta suhu konveksi bebas.</p>
  <h4>Poin bahasan</h4><p>Kecepatan u=0 di y=0 dan y->inf; puncak kecepatan u_max di tengah lapisan batas; transisi ke turbulen.</p>
  <h4>Definisi &amp; notasi</h4><p>u(y) = profil kecepatan vertikal terhadap jarak dinding y (m/s); u_max = puncak kecepatan dalam lapisan batas bebas (m/s); Ra_x = Rayleigh lokal (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>u(y) mencapai maksimum lalu meluruh ke 0 saat y membesar; transisi terjadi sekitar Ra_x ≈ 10^9.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari konveksi paksa, kecepatan di luar lapisan batas termal tetap nol (diam).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi kemiripan Ostrach secara penuh.</p>
  <h4>Keterkaitan</h4><p>Membedakan struktur fisik Bab 2 dengan konveksi bebas. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Ekspansi Termal beta untuk Gas dan Cairan</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan beta dan pengaruhnya pada nilai bilangan Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beta secara tepat untuk udara dan cairan.</p>
  <h4>Poin bahasan</h4><p>beta = -1/rho (d rho / dT)_p; gas ideal beta = 1/T [K^-1]; kesalahan umum memakai Celsius.</p>
  <h4>Definisi &amp; notasi</h4><p>beta = koefisien ekspansi termal volumetrik (K^-1); rho = massa jenis fluida (kg/m^3); T_f = suhu film absolut dalam Kelvin (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>beta_gas = 1 / T_f(K).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_f = 50 C (323,15 K), beta udara = 1/323,15 = 3,094e-3 K^-1, bukan 1/50.</p>
  <h4>Batas Cakupan</h4><p>Air mendekati 4 C memiliki beta mendekati nol sehingga konveksi bebas sangat lemah.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kritis pada seluruh soal Ra. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam Celsius ke rumus beta = 1/T_f sehingga Ra menjadi salah besar.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Panjang Karakteristik L_c Konveksi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Aturan penentuan L_c yang berbeda untuk pelat vertikal, horizontal, dan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan L_c yang benar untuk setiap geometri konveksi bebas.</p>
  <h4>Poin bahasan</h4><p>Pelat vertikal: tinggi L; pelat horizontal: L_c = A_s / P; silinder horizontal: diameter D.</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = panjang karakteristik konveksi bebas (m); A_s = luas permukaan pelat horizontal (m^2); P = keliling pelat horizontal (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pelat horizontal persegi panjang a x b: L_c = ab / [2(a + b)].</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat horizontal 0,6 m x 0,4 m memiliki L_c = 0,24 / 2,0 = 0,12 m.</p>
  <h4>Batas Cakupan</h4><p>Definisi ini wajib dipatuhi agar korelasi McAdams memberikan nilai benar.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan fatal pada Bab 12. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Konveksi Campuran (Bebas + Paksa)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi perbandingan kekuatan gaya apung dan gaya inersia melalui Gr / Re^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah efek konveksi bebas dapat diabaikan pada aliran berkecepatan rendah.</p>
  <h4>Poin bahasan</h4><p>Gr/Re^2 << 1: paksa murni; Gr/Re^2 ≈ 1: campuran; Gr/Re^2 >> 1: bebas murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Ri = bilangan Richardson = Gr_L / Re_L^2 (-); Gr_L = Grashof (-); Re_L = Reynolds (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ri = Gr_L / Re_L^2 (bilangan Richardson).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Gr = 1e8 dan Re = 1e4, maka Gr/Re^2 = 1,0 sehingga kedua mekanisme harus diperhitungkan.</p>
  <h4>Batas Cakupan</h4><p>Korelasi campuran Nu^n = Nu_F^n ± Nu_N^n dibahas sekilas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bagian paksa dan bebas buku ini. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Korelasi Konveksi Bebas Pelat Vertikal (Churchill-Chu)</h2></summary>
<p><strong>Catatan:</strong> Korelasi standar untuk dinding, pintu oven, dan papan pendingin vertikal.</p>
  <details>
  <summary><h3>A. Korelasi Churchill-Chu Rentang Penuh</h3></summary>
  <p><strong>Catatan:</strong> Persamaan komprehensif yang akurat untuk laminar maupun turbulen pada pelat vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_L pelat vertikal untuk seluruh rentang Ra_L.</p>
  <h4>Poin bahasan</h4><p>Rumus umum Churchill-Chu; keunggulan tidak perlu mengganti rumus di batas Ra = 10^9.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_L = Nusselt rata-rata pelat vertikal Churchill-Chu (-); Ra_L = bilangan Rayleigh (-); Pr = bilangan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = {0,825 + [0,387 Ra_L^(1/6)] / [1 + (0,492/Pr)^(9/16)]^(8/27)}^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ra_L = 10^8 dan Pr = 0,71: diperoleh Nu_L = 61,1. Latihan: hitung pada Ra_L = 10^9 (kunci: Nu_L = 122,9 atau dibulatkan 123).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh nilai Pr dan Ra_L > 0.</p>
  <h4>Keterkaitan</h4><p>Korelasi utama pelat vertikal di Buku 39. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Churchill-Chu Sederhana untuk Laminar</h3></summary>
  <p><strong>Catatan:</strong> Bentuk yang lebih ringkas dan sedikit lebih akurat untuk Ra_L <= 10^9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bentuk laminar Churchill-Chu untuk perhitungan cepat.</p>
  <h4>Poin bahasan</h4><p>Syarat Ra_L <= 10^9; perbandingan angka dengan rumus rentang penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_L = Nusselt pelat vertikal laminar (-); Ra_L <= 10^9 (-); Pr = bilangan Prandtl (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = 0,68 + [0,670 Ra_L^(1/4)] / [1 + (0,492/Pr)^(9/16)]^(4/9).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ra_L = 10^8 dan Pr = 0,71: Nu_L = 0,68 + 67,0 / 1,303 = 52,1 (penyebut memakai pangkat 4/9). Latihan: uji pada Ra_L = 10^7 (kunci: Nu_L = 29,6).</p>
  <h4>Batas Cakupan</h4><p>Untuk Ra_L di atas 10^9 wajib memakai rumus rentang penuh 11A.</p>
  <h4>Keterkaitan</h4><p>Memudahkan hitungan tangan saat desain awal. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Daya Sederhana C Ra_L^n</h3></summary>
  <p><strong>Catatan:</strong> Bentuk ringkas ala McAdams untuk estimasi kasar laminar dan turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi Nu_L cepat menggunakan konstanta C dan n.</p>
  <h4>Poin bahasan</h4><p>Laminar (10^4-10^9): C=0,59, n=1/4; turbulen (10^9-10^13): C=0,10, n=1/3.</p>
  <h4>Definisi &amp; notasi</h4><p>C, n = konstanta korelasi daya McAdams untuk pelat vertikal (-); Ra_L = bilangan Rayleigh (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = C Ra_L^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Ra_L = 10^8 (laminar), Nu_L ≈ 0,59 x 100 = 59,0 (sangat dekat dengan 11A).</p>
  <h4>Batas Cakupan</h4><p>Catatan: pada rezim turbulen (n=1/3), nilai h menjadi tidak bergantung pada tinggi pelat L.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai untuk cek kewajaran cepat hasil Churchill-Chu. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Pelat Miring dan Efek Sudut Kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Adaptasi korelasi vertikal menggunakan komponen gravitasi sejajar permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konveksi bebas pada permukaan miring seperti panel surya.</p>
  <h4>Poin bahasan</h4><p>Penggantian g dengan g cos(theta) untuk 0 <= theta <= 60 deg dari vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>theta = sudut kemiringan permukaan terhadap sumbu vertikal (deg); g cos(theta) = komponen gravitasi efektif (m/s^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ra_L,miring = g cos(theta) beta (T_s - T_inf) L^3 / (nu alpha).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kemiringan 45 deg, gravitasi efektif turun menjadi 0,707 g sehingga Nu sedikit menurun.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sisi bawah pelat panas atau sisi atas pelat dingin.</p>
  <h4>Keterkaitan</h4><p>Memperluas kegunaan Churchill-Chu ke atap dan panel surya. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Dinding Ruang Oven</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan kalor konveksi bebas dari pintu oven vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan lengkap Ra_L, Nu_L, h, dan q untuk pintu oven.</p>
  <h4>Poin bahasan</h4><p>T_s = 120 C, T_inf = 20 C, tinggi L = 0,8 m, lebar W = 0,6 m; evaluasi T_f = 70 C.</p>
  <h4>Definisi &amp; notasi</h4><p>L, W = tinggi dan lebar pintu oven (m); T_s, T_inf = suhu dinding dan udara ruang (C); q = laju kehilangan kalor konveksi (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = h (L x W) (T_s - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_f = 343 K (nu=2,02e-5, alpha=2,87e-5, k=0,0292, Pr=0,705): Ra_L = 2,52e9 -> Nu_L = 163,7 -> h = 163,7 x 0,0292 / 0,8 = 5,98 W/m^2.K -> q = 5,98 x 0,48 x 100 = 287 W.</p>
  <h4>Batas Cakupan</h4><p>Kehilangan radiasi pintu oven dapat setara atau lebih besar (lihat Buku 41).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Churchill-Chu secara utuh. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Korelasi Konveksi Bebas Pelat Horizontal dan Silinder (McAdams)</h2></summary>
<p><strong>Catatan:</strong> Perbedaan tajam antara permukaan panas menghadap ke atas dan ke bawah.</p>
  <details>
  <summary><h3>A. Pelat Horizontal Panas Menghadap ke Atas</h3></summary>
  <p><strong>Catatan:</strong> Plume panas naik bebas sehingga membentuk pencampuran lebih intensif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu untuk permukaan atas pelat panas atau permukaan bawah pelat dingin.</p>
  <h4>Poin bahasan</h4><p>Korelasi McAdams: laminar 10^4 <= Ra <= 10^7 dan turbulen 10^7 <= Ra <= 10^11.</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = A_s/P pelat horizontal (m); Ra_L = bilangan Rayleigh (-); Nu_L = Nusselt permukaan atas pelat panas (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = 0,54 Ra_L^(1/4) (10^4-10^7); Nu_L = 0,15 Ra_L^(1/3) (10^7-10^11).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat panas menghadap atas dengan Ra_L = 1,0e8: Nu_L = 0,15 x 464,2 = 69,6.</p>
  <h4>Batas Cakupan</h4><p>Gunakan L_c = A_s / P, bukan sisi terpanjang pelat.</p>
  <h4>Keterkaitan</h4><p>Korelasi klasik McAdams untuk meja panas dan atap. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Pelat Horizontal Panas Menghadap ke Bawah</h3></summary>
  <p><strong>Catatan:</strong> Udara hangat terperangkap di bawah pelat sehingga konveksi lebih lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu untuk permukaan bawah pelat panas atau permukaan atas pelat dingin.</p>
  <h4>Poin bahasan</h4><p>Korelasi McAdams untuk rentang 10^5 <= Ra_L <= 10^11; perbandingan nilai h dengan kasus 12A.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_L = Nusselt permukaan bawah pelat panas (-); Ra_L = bilangan Rayleigh (10^5-10^11); L_c = A_s/P pelat horizontal (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_L = 0,27 Ra_L^(1/4).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ra_L = 1,0e8, Nu_L = 0,27 x 100 = 27,0 (jauh lebih kecil dari 69,6 di sisi atas).</p>
  <h4>Batas Cakupan</h4><p>Jangan tertukar antara orientasi menghadap atas dan bawah.</p>
  <h4>Keterkaitan</h4><p>Penting untuk perhitungan kehilangan kalor lantai dan plafon. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korelasi 0,54 Ra^(1/4) untuk permukaan bawah pelat panas.</p>
  </details>
  <details>
  <summary><h3>C. Silinder Horizontal Panjang (Churchill-Chu)</h3></summary>
  <p><strong>Catatan:</strong> Korelasi konveksi bebas untuk pipa uap atau kabel listrik horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kehilangan kalor konveksi bebas per meter panjang pipa horizontal.</p>
  <h4>Poin bahasan</h4><p>L_c = diameter D; batas Ra_D <= 10^12; bentuk rumus Churchill-Chu khusus silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter luar silinder horizontal (m); Ra_D = Rayleigh berbasis diameter (-); Nu_D = Nusselt silinder horizontal (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = {0,60 + [0,387 Ra_D^(1/6)] / [1 + (0,559/Pr)^(9/16)]^(8/27)}^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pipa D = 0,1 m dengan Ra_D = 5,0e6 dan Pr = 0,71: diperoleh Nu_D = 23,1.</p>
  <h4>Batas Cakupan</h4><p>Untuk pipa sangat pendek, efek ujung dapat meningkatkan nilai h.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung pada perpipaan energi dan distribusi uap. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Bola dalam Konveksi Bebas (Churchill)</h3></summary>
  <p><strong>Catatan:</strong> Rumus perpindahan kalor alami dari tangki bulat atau lampu pijar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Nu_D untuk bola berpendingin udara diam.</p>
  <h4>Poin bahasan</h4><p>Suku batas konduksi 2; syarat Pr >= 0,7 dan Ra_D <= 10^11.</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter bola (m); Ra_D = Rayleigh berbasis diameter (-); Nu_D = Nusselt bola konveksi bebas (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu_D = 2 + [0,589 Ra_D^(1/4)] / [1 + (0,469/Pr)^(9/16)]^(4/9).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ra_D = 10^6 dan Pr = 0,71: Nu_D = 2 + 18,63 / 1,296 = 16,4 (penyebut memakai pangkat 4/9).</p>
  <h4>Batas Cakupan</h4><p>Untuk bola kecil sekali (Ra sangat kecil), Nu_D mendekati 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog geometri konveksi bebas. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Pipa Uap Horizontal Tanpa Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus kehilangan energi pipa uap di ruang pabrik tanpa kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total rugi konveksi bebas per meter pipa horizontal.</p>
  <h4>Poin bahasan</h4><p>D = 0,08 m, T_s = 140 C, T_inf = 20 C, T_f = 80 C (353 K).</p>
  <h4>Definisi &amp; notasi</h4><p>q' = laju kehilangan kalor per meter panjang pipa (W/m); D = diameter luar pipa (m); h = koefisien konveksi (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>q' = h pi D (T_s - T_inf) [W/m].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Ra_D = 4,1e6 memberi Nu_D = 21,3 dan k = 0,030 W/m.K, maka h = 7,99 W/m^2.K dan q' = 7,99 x 0,2513 x 120 = 241 W/m.</p>
  <h4>Batas Cakupan</h4><p>Rugi radiasi pada 140 C sangat signifikan dan harus ditambahkan di Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan ekonomis pemasangan isolasi termal (Buku 37). Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Konveksi Bebas dalam Ruang Tertutup dan Kombinasi</h2></summary>
<p><strong>Catatan:</strong> Gambaran pengantar konveksi pada rongga dinding ganda dan konveksi campuran.</p>
  <details>
  <summary><h3>A. Rongga Persegi Panjang Vertikal (Jendela Kaca Ganda)</h3></summary>
  <p><strong>Catatan:</strong> Perilaku sel sirkulasi di celah tipis berisi udara antara dua kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perpindahan kalor melalui celah udara vertikal tertutup.</p>
  <h4>Poin bahasan</h4><p>Tebal celah L sebagai panjang karakteristik; efek rasio aspek H/L; kapan konduksi murni mendominasi.</p>
  <h4>Definisi &amp; notasi</h4><p>L = tebal celah udara rongga tertutup (m); H = tinggi rongga (m); Ra_L = Rayleigh berbasis tebal celah (-); Nu_L = faktor konduksi efektif (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila Ra_L < 1000, Nu_L ≈ 1 (konduksi murni); untuk Ra_L lebih besar dipakai korelasi rasio aspek.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika celah udara L = 12 mm memiliki dT = 15 K (T_f = 293 K, k = 0,0257 W/m.K) dan Ra_L < 1000, maka Nu_L = 1 dan q'' = 0,0257 x 15 / 0,012 = 32,1 W/m^2.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan rinci geometri rongga miring dan silinder konsentris ada di literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan insulasi bangunan Buku 37. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Sirip Optimal pada Konveksi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Konsep mengapa sirip yang terlalu rapat justru menghambat aliran udara alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan estimasi jarak optimum antar sirip vertikal pada heat sink pasif.</p>
  <h4>Poin bahasan</h4><p>Pertemuan dua lapisan batas termal; korelasi Bar-Cohen & Rohsenow tingkat pengantar.</p>
  <h4>Definisi &amp; notasi</h4><p>S_opt = jarak optimal antar sirip vertikal (m); L = tinggi sirip (m); Ra_L = Rayleigh berbasis tinggi sirip (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_opt = 2,714 L / Ra_L^(1/4) (untuk pelat paralel vertikal bersuhu seragam).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tinggi sirip L = 0,1 m dan Ra_L = 10^6, maka S_opt = 2,714 x 0,1 / 31,62 = 8,6 mm.</p>
  <h4>Batas Cakupan</h4><p>Desain heat sink elektronik lengkap dibahas di Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 38 (sirip) dan Buku 39 (konveksi). Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi Gabungan Konveksi Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Nu efektif ketika aliran paksa lambat berpadu dengan gaya apung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Nu_paksa dan Nu_bebas menggunakan aturan pangkat n.</p>
  <h4>Poin bahasan</h4><p>Aliran saling menguatkan (assisting: tanda +) vs berlawanan (opposing: tanda -); eksponen n ≈ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Nu_F = Nusselt konveksi paksa (-); Nu_N = Nusselt konveksi bebas (-); n = eksponen penggabungan (umumnya 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nu^n = Nu_F^n ± Nu_N^n (umumnya n = 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Nu_F = 40 dan Nu_N = 30 (assisting): Nu = (64.000 + 27.000)^(1/3) = 45,0.</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran melintang, tanda tambah digunakan bila gaya apung searah atau tegak lurus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas di Bab 10E. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Peran Radiasi yang Sering Sebanding dengan Konveksi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Pengingat praktis agar insinyur tidak melupakan radiasi pada suhu ruang ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan orde h_conv bebas dan h_rad pada permukaan beremisivitas tinggi.</p>
  <h4>Poin bahasan</h4><p>Definisi h_rad linearized; mengapa pelat hitam membuang kalor hampir 2x lebih banyak dari logam mengilap.</p>
  <h4>Definisi &amp; notasi</h4><p>h_rad = koefisien perpindahan kalor radiasi linear (W/m^2.K); eps = emisivitas permukaan (-); sigma = konstanta Stefan-Boltzmann (5,67e-8 W/m^2.K^4).</p>
  <h4>Rumus &amp; prosedur</h4><p>h_rad = eps sigma (T_s + T_surr)(T_s^2 + T_surr^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_s = 70 C, T_surr = 20 C, dan eps = 0,9: h_rad ≈ 6,5 W/m^2.K, setara dengan h_conv udara diam.</p>
  <h4>Batas Cakupan</h4><p>Teori lengkap radiasi termal dibahas tuntas di Buku 41.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan perancangan pendinginan pasif. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Korelasi Konveksi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Peta cepat pemilihan L_c dan korelasi untuk semua geometri Bab 10-13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rumus konveksi bebas yang tepat berdasarkan orientasi permukaan.</p>
  <h4>Poin bahasan</h4><p>Pelat vertikal, pelat miring, horizontal atas/bawah, silinder horizontal, bola, dan rongga.</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = panjang karakteristik per geometri (m); Gr, Pr, Ra = kelompok tak berdimensi konveksi bebas (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa Gr, Pr, Ra, dan L_c sebelum menghitung h.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat vertikal -> Churchill-Chu; Horizontal -> McAdams (0,54 atau 0,27/0,15); Silinder -> Churchill-Chu silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konveksi bebas logam cair (Pr sangat kecil).</p>
  <h4>Keterkaitan</h4><p>Menutup blok konveksi satu fasa buku ini. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Pendidihan (Boiling)</h2></summary>
<p><strong>Catatan:</strong> Gambaran kualitatif kurva pendidihan dan rezim utama sebagai pengantar menuju Buku 40.</p>
  <details>
  <summary><h3>A. Mekanisme Pendidihan dan Kelebihan Suhu (dT_e)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan evaporasi permukaan dengan pendidihan yang membentuk gelembung uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan kelebihan suhu dT_e dan peran inti nukleasi.</p>
  <h4>Poin bahasan</h4><p>Definisi dT_e = T_s - T_sat; pool boiling vs flow boiling; peran tegangan permukaan dan kekasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>dT_e = T_s - T_sat = kelebihan suhu permukaan terhadap titik jenuh (C atau K); q'' = fluks kalor pendidihan (W/m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>q'' = h (T_s - T_sat) = h dT_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Air mendidih pada 1 atm (T_sat = 100 C) di panci bersuhu 108 C memiliki dT_e = 8 C.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar kualitatif; korelasi Rohsenow rinci ada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca ke Buku 40. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Empat Rezim Kurva Pendidihan Nukiyama</h3></summary>
  <p><strong>Catatan:</strong> Perubahan dramatis fluks kalor terhadap dT_e dari konveksi bebas hingga pendidihan film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat rezim utama pada kurva pendidihan air.</p>
  <h4>Poin bahasan</h4><p>1) Konveksi bebas, 2) Nucleate boiling, 3) Transition boiling, 4) Film boiling.</p>
  <h4>Definisi &amp; notasi</h4><p>CHF = fluks kalor kritis (W/m^2); dT_e = kelebihan suhu (C); rezim nukleat, transisi, dan film boiling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat rezim utama pada kurva Nukiyama air 1 atm: konveksi bebas (dT_e &lt; 5 C), nucleate boiling (5-30 C), transition boiling (30-120 C), dan film boiling (&gt; 120 C), dengan puncak CHF sekitar 1 MW/m^2 di dT_e ≈ 30 C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elemen pemanas seluas A_s = 0,01 m^2 di air 1 atm (CHF = 1 MW/m^2), batas daya aman 80% CHF adalah 0,8 x 1e6 x 0,01 = 8,0 kW. Latihan: hitung batas daya aman 80% CHF untuk elemen seluas A_s = 0,025 m^2 (kunci: 20,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika pertumbuhan gelembung secara matematis.</p>
  <h4>Keterkaitan</h4><p>Peta dasar keselamatan termal mesin uap. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Fluks Kalor Kritis (CHF) dan Fenomena Burnout</h3></summary>
  <p><strong>Catatan:</strong> Mengapa melampaui CHF pada elemen berpemanas fluks konstan dapat merusak material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya lonjakan suhu saat melewati titik CHF.</p>
  <h4>Poin bahasan</h4><p>Terbentuknya selimut uap isolator; titik Leidenfrost; lonjakan suhu pada kawat pemanas.</p>
  <h4>Definisi &amp; notasi</h4><p>q''_max = batas fluks kalor kritis/CHF (W/m^2); T_Leidenfrost = suhu minimum pendidihan film (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat q'' > CHF, suhu permukaan air melonjak ratusan derajat menuju rezim film boiling.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen pemanas silinder berluas 0,02 m^2 dengan CHF 1 MW/m^2 dibatasi pada daya maksimum 0,8 x 1e6 x 0,02 = 16 kW.</p>
  <h4>Batas Cakupan</h4><p>Korelasi Zuber dan pemodelan krisis dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pentingnya batas keselamatan desain termal. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Orde Nilai Koefisien Konveksi Pendidihan</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan besarnya h pendidihan terhadap konveksi satu fasa air dan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keunggulan perpindahan kalor perubahan fasa.</p>
  <h4>Poin bahasan</h4><p>Rentang h pool boiling (2.500-25.000 W/m^2.K) dan flow boiling (5.000-100.000 W/m^2.K).</p>
  <h4>Definisi &amp; notasi</h4><p>h = koefisien konveksi pendidihan (W/m^2.K); dT_e = beda suhu terhadap suhu jenuh (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>h pendidihan air dapat 500 kali lebih besar daripada konveksi bebas udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan h = 10.000 W/m^2.K dan dT_e = 10 C, fluks kalor mencapai q'' = 100 kW/m^2 (500x lebih besar dari udara diam).</p>
  <h4>Batas Cakupan</h4><p>Nilai spesifik bergantung fluida, tekanan, dan permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama pemakaian pendinginan dua fasa. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Sederhana Panas Uap Boiler</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju penguapan air dari fluks kalor rata-rata yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan q dengan laju massa uap menggunakan panas laten h_fg.</p>
  <h4>Poin bahasan</h4><p>Definisi h_fg = panas laten penguapan; neraca energi perubahan fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>h_fg = panas laten penguapan (J/kg atau kJ/kg); m_dot_uap = laju pembentukan uap (kg/s); q = daya termal (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>m_dot_uap = q / h_fg.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h_fg air = 2257 kJ/kg dan permukaan menyerap q = 45,14 kW, maka m_dot = 45,14 / 2257 = 0,02 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan korelasi boiler industri mendalam ada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Penutup pengantar pendidihan yang aplikatif. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar Pengembunan (Condensation)</h2></summary>
<p><strong>Catatan:</strong> Gambaran dasar kondensasi film dan tetes pada dinding dingin menuju Buku 40.</p>
  <details>
  <summary><h3>A. Kondensasi Film versus Kondensasi Tetes (Dropwise)</h3></summary>
  <p><strong>Catatan:</strong> Dua pola kondensasi uap pada permukaan di bawah suhu jenuh T_sat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme fisik dan keunggulan laju kalor kondensasi tetes.</p>
  <h4>Poin bahasan</h4><p>Lapisan cairan kontinu (tahanan termal) vs tetesan terpisah; peran permukaan hidrofobik.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sat = suhu jenuh uap (C); h_dropwise, h_filmwise = koefisien kondensasi tetes dan film (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>h dropwise dapat 5 sampai 10 kali lebih tinggi daripada h filmwise.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa tembaga berlapis tipis oksida umumnya mengalami kondensasi filmwise dalam jangka panjang.</p>
  <h4>Batas Cakupan</h4><p>Rekayasa pelapisan permukaan dibahas di literatur khusus dan Buku 40.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pengantar pendidihan di Bab 14. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Analisis Film Nusselt Pelat Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Gambaran fisis lapisan film kondensat yang menebal ke bawah akibat gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa h kondensasi film menurun dari atas ke bawah pelat.</p>
  <h4>Poin bahasan</h4><p>Ketebalan film delta(x) bertambah; tahanan konduksi melintasi film; pengabaian subcooling.</p>
  <h4>Definisi &amp; notasi</h4><p>delta(x) = ketebalan film kondensat pada jarak x dari tepi atas (m); h_x = koefisien kondensasi lokal (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>delta(x) ~ x^(1/4) sehingga h_x ~ x^(-1/4) pada rezim laminar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat vertikal pendek memiliki h rata-rata lebih tinggi daripada pelat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap persamaan Nusselt 1916 berada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kemiripan fisik dengan lapisan batas termal. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi Tabung Horizontal versus Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kondensor industri hampir selalu memakai tabung horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi kondensasi pada tabung horizontal dan vertikal.</p>
  <h4>Poin bahasan</h4><p>Jarak alir kondensat pendek (diameter D vs panjang L); efek penetesan pada baris tabung bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>D = diameter luar tabung horizontal (m); L = panjang tabung vertikal (m); N = jumlah baris tabung vertikal (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk L/D = 100, satu tabung horizontal tunggal dapat memiliki h jauh lebih tinggi daripada tabung vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kondensor pembangkit uap menyusun ratusan tabung secara horizontal.</p>
  <h4>Batas Cakupan</h4><p>Korelasi deret tabung (N^-1/4) dirinci di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi desain peralatan konversi energi. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Gas Tak Terkondensasi (Non-Condensable Gas)</h3></summary>
  <p><strong>Catatan:</strong> Penurunan tajam efisiensi kondensor bila ada udara bocor di sisi uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme penghalang difusi massa oleh udara di dekat film.</p>
  <h4>Poin bahasan</h4><p>Akumulasi udara dekat permukaan cairan; penurunan tekanan parsial uap; kebutuhan sistem vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>p_uap = tekanan parsial uap air (Pa); p_udara = tekanan parsial gas tak terkondensasi (Pa); h = koefisien kondensasi (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kehadiran beberapa persen udara saja dapat menurunkan koefisien h kondensasi lebih dari 50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Oleh karena itu kondensor turbin dilengkapi ejektor uap atau pompa vakum.</p>
  <h4>Batas Cakupan</h4><p>Analisis difusi massa mendalam tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan pembangkit termal. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Neraca Energi Kondensor Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju air pendingin yang dibutuhkan untuk mengembunkan uap air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban kalor kondensasi dan kenaikan suhu air pendingin.</p>
  <h4>Poin bahasan</h4><p>q = m_dot_uap h_fg = m_dot_air c_p (T_o - T_i).</p>
  <h4>Definisi &amp; notasi</h4><p>m_dot_uap = laju massa uap terkondensasi (kg/s); m_dot_air = laju massa air pendingin (kg/s); h_fg = panas laten penguapan (kJ/kg); c_p = panas jenis air (kJ/kg.K); T_i, T_o = suhu masuk dan keluar air pendingin (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = m_dot_uap h_fg, lalu laju air pendingin m_dot_air = q / [c_p (T_o - T_i)].</p>
  <h4>Contoh &amp; latihan</h4><p>Uap 0,1 kg/s (h_fg = 2257 kJ/kg) melepas 225,7 kW; jika air pendingin naik 10 C (c_p=4,18 kJ/kg.K), dibutuhkan m_dot_air = 5,40 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Pengabaian efek subcooling kondensat.</p>
  <h4>Keterkaitan</h4><p>Penutup pengantar kondensasi sebelum masuk aliran dua fasa. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengantar Aliran Dua Fasa</h2></summary>
<p><strong>Catatan:</strong> Gambaran pola aliran gas-cair di dalam pipa sebagai jembatan ke Buku 40.</p>
  <details>
  <summary><h3>A. Pola Aliran Dua Fasa dalam Pipa Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Peralihan bentuk antarmuka uap dan cairan seiring bertambahnya kualitas uap x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali enam pola dasar aliran dua fasa di pipa horizontal.</p>
  <h4>Poin bahasan</h4><p>Bubbly, slug, stratified, wavy, annular, dan mist flow; pengaruh gravitasi dan kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>x = kualitas uap massa (-); pola bubbly, slug, stratified, wavy, annular, mist pada pipa horizontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kualitas uap rendah dominan bubbly/slug; pada kualitas tinggi dominan annular dan mist.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaporator AC sering beroperasi pada peralihan slug ke annular sepanjang pipa tembaga.</p>
  <h4>Batas Cakupan</h4><p>Peta aliran Baker/Taitel-Dukler tidak dibahas penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung ke materi mendalam Buku 40. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Pola Aliran Dua Fasa dalam Pipa Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Simetri sumbu aliran naik uap-cair dan hilangnya stratifikasi gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pola aliran vertikal terhadap horizontal.</p>
  <h4>Poin bahasan</h4><p>Bubbly, slug (Taylor bubble), churn, annular, dan droplet flow.</p>
  <h4>Definisi &amp; notasi</h4><p>x = kualitas uap = m_dot_v / (m_dot_v + m_dot_l) (-); m_dot_v, m_dot_l = laju massa uap dan cairan (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kualitas uap x = m_dot_vapor / (m_dot_vapor + m_dot_liquid).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabung pembangkit uap vertikal, aliran annular menjaga dinding tetap basah hingga titik dryout.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan slip ratio mendalam berada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks perpindahan kalor boiler pipa air. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Dryout pada Aliran Annular</h3></summary>
  <p><strong>Catatan:</strong> Terputusnya lapisan film cair di dinding pipa uap berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan DNB (bubbly) dan dryout (annular).</p>
  <h4>Poin bahasan</h4><p>Penurunan mendadak koefisien h saat dinding mengering; kenaikan suhu logam tabung.</p>
  <h4>Definisi &amp; notasi</h4><p>x_dryout = kualitas uap saat film cair dinding mengering (-); DNB = departure from nucleate boiling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dryout terjadi pada kualitas uap tinggi ketika laju penguapan melebihi pengendapan tetesan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancang boiler membatasi beban termal lokal agar tidak melampaui batas dryout.</p>
  <h4>Batas Cakupan</h4><p>Analisis krisis didih lanjut dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan CHF Bab 14 dengan aliran internal. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Penurunan Tekanan Dua Fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengapa aliran campuran gas-cair memiliki rugi tekan jauh lebih besar dari satu fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen rugi tekan gesekan, gravitasi, dan akselerasi.</p>
  <h4>Poin bahasan</h4><p>Kenaikan volume spesifik akibat penguapan; percepatan aliran sepanjang pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>dP_total, dP_gesekan, dP_gravitasi, dP_akselerasi = komponen penurunan tekanan aliran dua fasa (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>dP_total = dP_gesekan + dP_gravitasi + dP_akselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penguapan air bertekanan rendah meningkatkan kecepatan aliran secara tajam sehingga dP_akselerasi meningkat.</p>
  <h4>Batas Cakupan</h4><p>Metode Lockhart-Martinelli lengkap ada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek pengantar dua fasa di Buku 39. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Batas Tegas antara Buku 39 dan Buku 40</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan cakupan agar pembaca tahu topik apa yang dilanjutkan di buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kompetensi konveksi satu fasa (Buku 39) dengan perubahan fasa mendalam (Buku 40).</p>
  <h4>Poin bahasan</h4><p>Buku 39: fondasi BL, Nu, paksa/bebas, pengantar fasa. Buku 40: Rohsenow, Zuber, Nusselt 1916, flow boiling.</p>
  <h4>Definisi &amp; notasi</h4><p>Re, Nu, Pr, Ra = cakupan konveksi satu fasa (Buku 39); Ja, CHF, Lockhart-Martinelli = cakupan lanjut (Buku 40).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat dasar uap-cair merujuk kembali ke tabel termodinamika Buku 01-03.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang sudah menguasai Bab 1-13 siap menerapkan seluruh korelasi konveksi satu fasa di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori kondensor atau menara pendingin penuh.</p>
  <h4>Keterkaitan</h4><p>Transisi bersih ke Buku 40. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terintegrasi dan Kesalahan Umum Konveksi</h2></summary>
<p><strong>Catatan:</strong> Penerapan gabungan konveksi eksternal, internal, dan analisis galat rekayasa.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pendinginan Pipa Udara Melintang</h3></summary>
  <p><strong>Catatan:</strong> Analisis pipa air panas 80 C yang dialiri angin luar 10 m/s pada 20 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan konveksi internal (Dittus-Boelter) dan eksternal (Churchill-Bernstein).</p>
  <h4>Poin bahasan</h4><p>Menghitung R_in, R_out, dan laju kehilangan kalor per meter; mengidentifikasi resistansi pengendali.</p>
  <h4>Definisi &amp; notasi</h4><p>U_o = koefisien perpindahan kalor keseluruhan berbasis luas luar (W/m^2.K); h_i, h_o = koefisien dalam dan luar (W/m^2.K); D_i, D_o = diameter pipa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_o = 1 / [1/h_o + (D_o/D_i)/h_i] (mengabaikan dinding tipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h_in = 2000 dan h_out = 55 W/m^2.K, maka R_out mengendalikan lebih dari 95% total tahanan termal.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini menjadi motivasi kuat pemasangan sirip eksternal (Buku 38).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6, 8, dan konsep R termal Buku 37. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 7 & 8.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pendinginan Kotak Elektronik Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi konveksi bebas luar pada casing aluminium dengan daya internal 40 W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi kenaikan suhu permukaan casing menggunakan kombinasi pelat vertikal dan horizontal.</p>
  <h4>Poin bahasan</h4><p>Hitung area vertikal dan horizontal atas; terapkan Churchill-Chu dan McAdams; abaikan dulu radiasi untuk batas atas konservatif.</p>
  <h4>Definisi &amp; notasi</h4><p>h_v, h_h = koefisien konveksi bebas sisi vertikal dan horizontal (W/m^2.K); A_v, A_h = luas sisi vertikal dan horizontal (m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (h_v A_v + h_h A_h)(T_s - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kotak 0,3 x 0,3 x 0,2 m, total luas efektif menghasilkan dT ≈ 35-45 C tanpa radiasi.</p>
  <h4>Batas Cakupan</h4><p>Menambahkan radiasi (Bab 13D) dapat menurunkan T_s hingga 10-15 C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori konveksi bebas ke perangkat nyata. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Lima Kesalahan Umum dalam Pemilihan Korelasi Nusselt</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa pencegahan galat perhitungan konveksi yang paling sering terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan dan memperbaiki kesalahan penerapan rumus Re, Ra, Nu, dan T_f.</p>
  <h4>Poin bahasan</h4><p>1) Salah L_c, 2) Celsius di beta=1/T, 3) k_s bukan k_f di Nu, 4) Mengabaikan rezim aliran, 5) Lupa koreksi dT_lm.</p>
  <h4>Definisi &amp; notasi</h4><p>L_c = panjang karakteristik (m); beta = 1/T(K) (K^-1); dT_lm = beda suhu rata-rata logaritmik (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cetak dimensi satuan di setiap langkah perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai T_f = 50 C alih-alih 323 K menghasilkan rasio beta 323/50 = 6,46 sehingga nilai Gr dan Ra salah 6,46 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada disiplin perhitungan manual dan verifikasi skrip.</p>
  <h4>Keterkaitan</h4><p>Rangkuman peringatan dari Bab 1 sampai Bab 13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6-9.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kewajaran Nilai h Secara Cepat</h3></summary>
  <p><strong>Catatan:</strong> Tabel referensi orde besaran h untuk mendeteksi kesalahan desimal atau satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah hasil numerik h masuk akal secara fisik.</p>
  <h4>Poin bahasan</h4><p>Udara bebas (2-25), udara paksa (25-250), air bebas (50-1000), air paksa (100-20000), pendidihan (2500-100000 W/m^2.K).</p>
  <h4>Definisi &amp; notasi</h4><p>h = koefisien konveksi (W/m^2.K); orde besaran untuk udara, air, dan pendidihan sebagai cek kewajaran satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji batas saat mereview output simulasi atau spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cek: udara diam (h wajar 2-25 W/m^2.K) yang terhitung h = 1200 W/m^2.K mengindikasikan kesalahan faktor 100-1000 pada satuan mu atau k.</p>
  <h4>Batas Cakupan</h4><p>Rentang adalah panduan umum pada kondisi atmosfer standar.</p>
  <h4>Keterkaitan</h4><p>Melatih intuisi insinyur termofluida. Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 1 & 6.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Evaluasi Komprehensif</h3></summary>
  <p><strong>Catatan:</strong> Seri lima soal latihan ringkas mencakup seluruh tujuan utama Buku 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji penguasaan pemilihan dan pelaksanaan korelasi konveksi.</p>
  <h4>Poin bahasan</h4><p>Soal 1: pelat datar; Soal 2: silinder silang; Soal 3: pipa Dittus-Boelter; Soal 4: pelat vertikal bebas; Soal 5: neraca boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Re, Pr, Nu, Ra, h, q = seluruh parameter utama yang diintegrasikan pada latihan evaluasi akhir Buku 39.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prosedur 6 langkah dari Bab 4D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh evaluasi ringkas (Soal 3): air dipanaskan (n = 0,4) pada Re_D = 40.000, Pr = 5,0 dalam pipa D = 0,025 m (k = 0,63 W/m.K) memberi Nu_D = 0,023 x 40.000^0,8 x 5,0^0,4 = 210,4 dan h = 5.302 W/m^2.K. Kunci cepat: Soal 1 laminar pelat Re=1e5, Pr=0,71 -> Nu_L = 187,3; Soal 2 silinder Hilpert Re=1e4, Pr=0,71 -> Nu_D = 51,0; Soal 4 pelat vertikal Ra=1e8, Pr=0,71 -> Nu_L = 61,1; Soal 5 uap 0,02 kg/s (h_fg=2257 kJ/kg) -> q = 45,14 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk soal CFD atau turbulensi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Persiapan penutupan buku dan evaluasi mandiri. Sumber: Lienhard & Lienhard (2024), ed. ke-6, Bab 6-9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Peta Lanjut Perpindahan Kalor</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh capaian Buku 39 dan membuka jalur ke Buku 40, 41, dan 42.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Konveksi</h3></summary>
  <p><strong>Catatan:</strong> Diagram konseptual hubungan lapisan batas, bilangan tak berdimensi, dan korelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum benang merah dari hukum Newton hingga aliran dua fasa pengantar.</p>
  <h4>Poin bahasan</h4><p>Geometri -> Suhu referensi -> Sifat fluida -> Re atau Ra -> Nu -> h -> q.</p>
  <h4>Definisi &amp; notasi</h4><p>T_f, T_m = suhu referensi (K); Re, Ra, Pr, Nu = rantai perhitungan menuju h (W/m^2.K) dan q (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = h A_s dT dengan h = Nu k_f / L_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Semua korelasi di buku ini hanyalah cara sistematis menemukan angka Nu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah rumus baru di bab penutup.</p>
  <h4>Keterkaitan</h4><p>Sintesis menyeluruh Bab 1 sampai Bab 17. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6-10.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku 40: Pendidihan dan Pengembunan</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan topik lanjutan perubahan fasa yang akan dibahas mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prasyarat dari Buku 39 untuk mempelajari Buku 40.</p>
  <h4>Poin bahasan</h4><p>Kurva Nukiyama, CHF, kondensasi film Nusselt, dan pola aliran dua fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ja = bilangan Jakob (-); CHF = fluks kalor kritis (W/m^2); h_fg = panas laten (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat jenuh uap-cair dan bilangan tak berdimensi Ja/Pr menjadi fondasi selanjutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari pengantar kualitatif Bab 14-16, Buku 40 masuk ke korelasi Rohsenow, Zuber, dan Lockhart-Martinelli.</p>
  <h4>Batas Cakupan</h4><p>Rincian rumus tidak diduplikasi di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Kelanjutan langsung dalam rumpun Perpindahan Kalor dan Massa. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Buku 41: Radiasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mode perpindahan kalor ketiga harus digabungkan dengan konveksi bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan radiasi tidak dapat diabaikan dalam perhitungan teknik.</p>
  <h4>Poin bahasan</h4><p>Hukum Stefan-Boltzmann, emisivitas permukaan, dan koefisien radiasi linear h_rad.</p>
  <h4>Definisi &amp; notasi</h4><p>q_total = q_conv + q_rad (W); h_rad = koefisien radiasi linear (W/m^2.K); eps = emisivitas permukaan (-).</p>
  <h4>Rumus &amp; prosedur</h4><p>q_total = q_conv + q_rad.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada permukaan logam dicat pada suhu 100 C di ruang 25 C, porsi radiasi sering mencapai 40-50%.</p>
  <h4>Batas Cakupan</h4><p>Detail faktor pandang (view factor) dibahas penuh di Buku 41.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga mekanisme perpindahan kalor (Buku 37, 39, 41). Sumber: Çengel & Ghajar (2020), ed. ke-6, Bab 12.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 42: Penukar Kalor dan CFD (Buku 12)</h3></summary>
  <p><strong>Catatan:</strong> Penerapan nilai h internal dan eksternal pada desain peralatan industri nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kompetensi Buku 39 ke perancangan heat exchanger dan simulasi numerik.</p>
  <h4>Poin bahasan</h4><p>Koefisien keseluruhan U, metode LMTD dan epsilon-NTU, serta pengantar validasi CFD.</p>
  <h4>Definisi &amp; notasi</h4><p>U = koefisien keseluruhan penukar kalor (W/m^2.K); A = luas perpindahan kalor (m^2); LMTD = beda suhu rata-rata logaritmik (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1 / (U A) = 1/(h_i A_i) + R_wall + 1/(h_o A_o).</p>
  <h4>Contoh &amp; latihan</h4><p>Korelasi empiris Buku 39 selalu menjadi pembanding wajib saat memvalidasi model CFD (Buku 12).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma solver CFD.</p>
  <h4>Keterkaitan</h4><p>Peta pengembangan kompetensi rekayasa termal. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir kemampuan yang diperoleh setelah menuntaskan Buku 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap tujuan pembelajaran tercapai secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mampu menghitung Nu/h pelat, silinder, pipa, konveksi bebas vertikal/horizontal, dan mengenali pola dua fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>k_f (W/m.K), rho (kg/m^3), c_p (J/kg.K), mu (Pa.s), h (W/m^2.K), q (W) = himpunan satuan SI baku konveksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mandiri dalam evaluasi T_f, interpolasi tabel, cek validitas, dan satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji mandiri: hitung h udara di atas pelat panas 1 m pada u=5 m/s dan bandingkan dengan konveksi bebasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cakupan rinci buku di luar Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 39 dengan tuntas dan terarah. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 6-10.</p>
  </details>
</details>


<h2>Daftar Pustaka</h2>
<ul>
<li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</li>
<li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill.</li>
<li>Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press. https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf</li>
</ul>
