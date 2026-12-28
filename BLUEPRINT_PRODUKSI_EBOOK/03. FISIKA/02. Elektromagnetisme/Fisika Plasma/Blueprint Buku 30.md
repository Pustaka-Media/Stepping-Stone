<h1>Plasma di Laboratorium: Busur, Glow Discharge, dan Proses Industri</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 02. Elektromagnetisme — Rumpun Fisika Plasma — Buku 30.</p>
<p><strong>Batas Cakupan:</strong> Jenis plasma laboratorium: busur (arc), glow discharge, RF, dan mikrowave; pemrosesan plasma (semikonduktor, deposisi tipis, etsa); sistem penyalaan dan diagnosis dasar (probe Langmuir, spektroskopi emisi optik); keamanan listrik dan radiasi serta fotografi plasma. TIDAK membahas proses manufaktur sipil/industri skala penuh di luar fisika plasma laboratorium, tidak membahas fusi termonuklir astrofisika (milik Buku 31 dan cabang Astrofisika), dan tidak membahas elektrodinamika relativistik.</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Lieberman, M. A., &amp; Lichtenberg, A. J. (2005). <em>Principles of Plasma Discharges and Materials Processing</em> (2nd ed.). Wiley-Interscience, ISBN <code>978-0-471-72001-0</code> (lucutan <em>glow</em>, RF CCP/ICP, <em>sheath</em>, etsa/deposisi, dan probe Langmuir).</li>
  <li><strong>[S2]</strong> Chen, F. F. (2016). <em>Introduction to Plasma Physics and Controlled Fusion</em> (3rd ed.). Springer, ISBN <code>978-3-319-22308-7</code> (panjang Debye, frekuensi plasma, plasma dingin/atmosfer, dan aplikasi laboratorium).</li>
</ul>

<details>
<summary><h2>Bab 1: Pengantar Plasma Laboratorium dan Skala Energinya</h2></summary>
<p><strong>Catatan:</strong> Memposisikan plasma buatan manusia di antara gas netral dan plasma astrofisika.</p>
  <details>
  <summary><h3>A. Apa yang Membedakan Plasma Lab dari Gas Biasa</h3></summary>
  <p><strong>Catatan:</strong> Quasi-netralitas dan perilaku kolektif partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan tiga syarat utama suatu gas terionisasi disebut plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Kerapatan elektron ≈ kerapatan ion ($n_e \approx n_i$); panjang Debye $\lambda_D \ll L$; frekuensi plasma melebihi frekuensi tumbukan netral [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_D = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_e e^2}} \approx 743 \sqrt{\frac{T_e(\text{eV})}{n_e(\text{cm}^{-3})}}$ cm [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\lambda_D$. 2) Bandingkan dengan ukuran ruang tabung $L$. 3) Pastikan $\lambda_D \ll L$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: glow discharge dengan $T_e = 2$ eV dan $n_e = 10^{10}\ \text{cm}^{-3}$ memiliki $\lambda_D \approx 743 \sqrt{2 \times 10^{-10}} \approx 0{,}0105\text{ cm} = 0{,}105$ mm (jauh lebih kecil dari tabung 10 cm!) [S2]. Latihan: hitung $\lambda_D$ bila $n_e = 10^{12}\ \text{cm}^{-3}$ dan $T_e = 2$ eV (jawaban: $\approx 0{,}0105$ mm = $10{,}5\ \mu$m).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi lengkap fungsi distribusi Boltzmann dirujuk ke referensi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuka Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap nyala api kecil otomatis merupakan plasma padat ideal.</p>
  </details>
  <details>
  <summary><h3>B. Plasma Termal (LTE) vs Plasma Non-Termal (Dingin)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa lampu neon tidak melelehkan tabung kaca meski elektronnya panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan suhu elektron $T_e$ dari suhu ion/gas netral $T_g$.</p>
  <h4>Poin bahasan</h4>
  <p>Plasma termal (arc/obor plasma): $T_e \approx T_i \approx T_g$ ribuan K; Plasma non-termal (glow/RF): $T_e \approx 1$–$5$ eV ($10^4$ K) sementara $T_g \approx 300$–$500$ K [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1\text{ eV} \approx 11.605$ K; derajat ionisasi $\alpha = n_e / (n_e + n_g)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan $T_e$ terhadap $T_g$. 2) Cek tekanan kerja (rendah memicu non-termal) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T_e = 3$ eV setara suhu kinetik $\approx 34.815$ K, namun karena massa elektron jauh lebih kecil dari atom argon dan tekanan rendah, gas tetap hangat disentuh [S1]. Latihan: konversi $T_e = 2{,}5$ eV ke kelvin (jawaban: $\approx 29.013$ K).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis spektroskopi bintang.</p>
  <h4>Keterkaitan</h4>
  <p>Pembeda utama Bab 3 (glow) vs Bab 4 (arc).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu elektron 3 eV berarti dinding reaktor bersuhu 35.000 K.</p>
  </details>
  <details>
  <summary><h3>C. Rentang Tekanan, Kerapatan, dan Daya di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rezim operasi dari vakum tinggi hingga atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kerapatan gas netral $n_g$ dari tekanan $P$ (mTorr/Pa).</p>
  <h4>Poin bahasan</h4>
  <p>Hukum gas ideal $n_g = P / (k_B T_g)$; glow discharge ~0,01–10 Torr, arc ~1 atm, ICP ~1–50 mTorr [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1\text{ Torr} = 133{,}32$ Pa; pada 300 K, $n_g(\text{cm}^{-3}) \approx 3{,}22 \times 10^{16} P(\text{Torr})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah tekanan ke Torr atau Pa. 2) Hitung $n_g$. 3) Hitung derajat ionisasi $\alpha = n_e/n_g$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argon 100 mTorr (0,1 Torr) pada 300 K memiliki $n_g \approx 3{,}22 \times 10^{15}\ \text{cm}^{-3}$; jika $n_e = 10^{10}\ \text{cm}^{-3}$, maka $\alpha \approx 3{,}1 \times 10^{-6}$ [S1]. Latihan: hitung $n_g$ pada tekanan 10 mTorr (0,01 Torr) (jawaban: $\approx 3{,}22 \times 10^{14}\ \text{cm}^{-3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan satuan SI atau cm⁻³ secara konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur Torr dan Pa tanpa faktor 133,32.</p>
  </details>
  <details>
  <summary><h3>D. Peran Elektron Cepat dan Tumbukan Ionisasi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana medan listrik luar menjaga plasma tetap menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keseimbangan antara laju ionisasi dan kehilangan partikel ke dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Tumbukan elastis vs tak elastis (eksitasi penghasil cahaya dan ionisasi penghasil pasangan elektron–ion baru) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mean free path $\lambda_m = 1 / (n_g \sigma)$ dengan $\sigma$ penampang tumbukan ($\text{m}^2$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\lambda_m$. 2) Bandingkan terhadap jarak antar-elektroda $d$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n_g = 3 \times 10^{21}\ \text{m}^{-3}$ dan $\sigma = 10^{-19}\ \text{m}^2$, $\lambda_m = 1 / 300 \approx 3{,}3$ mm [S1]. Latihan: hitung $\lambda_m$ bila tekanan dinaikkan 2× sehingga $n_g = 6 \times 10^{21}\ \text{m}^{-3}$ (jawaban: $\approx 1{,}67$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva penampang lintang kuantum tidak diturunkan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar hukum Paschen Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ion berat yang paling banyak mengionisasi gas pada lucutan dingin.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 30 terhadap Buku 31 dan Cabang Lain</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan eksperimen laboratorium dari matahari (Buku 31).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi topik milik Buku 30 vs Buku 31.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 30 fokus pada lucutan lab (glow, arc, RF, mikrowave), diagnosis, pengolahan permukaan, K3, dan foto; Buku 31 fokus pada keseimbangan bintang/matahari [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lab vs Astrophysical plasma: skala sentimeter buatan manusia vs skala jutaan kilometer gravitasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk Buku 31 untuk kesetimbangan hidrostatik bintang dan Bidang 04 untuk desain catu daya industri [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung tegangan breakdown argon 1 cm ada di Buku 30; menghitung tekanan inti matahari ada di Buku 31 [S1]. Latihan: di buku mana diagnosis probe Langmuir dibahas (jawaban: Buku 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses manufaktur skala pabrik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas seri Fisika Plasma.</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas fusi gravitasi bintang di dalam bab lucutan vakum.</p>
  </details>
  <details>
  <summary><h3>F. Peta Jalan 18 Bab Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alur dari penyalaan hingga aplikasi dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami urutan topik di sepanjang Buku 30.</p>
  <h4>Poin bahasan</h4>
  <p>Blok 1 (Bab 2–5): penyalaan, glow, arc, RF/mikrowave; Blok 2 (Bab 6–8): sheath, vakum, pemrosesan plasma; Blok 3 (Bab 9–11): diagnosis &amp; fotografi; Blok 4 (Bab 12–18): keselamatan, kasus, latihan, dan sintesis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostic loop: nyalakan → ukur → pahami → optimalkan dengan aman [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelajari teori dasar lucutan sebelum memasuki eksperimen pemrosesan atau fotografi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bab 10 (probe Langmuir) menggunakan konsep sheath dari Bab 6 dan suhu elektron dari Bab 1 [S1]. Latihan: blok bab mana yang membahas hukum Paschen dan sistem penyalaan (jawaban: Bab 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan struktur buku.</p>
  <h4>Keterkaitan</h4>
  <p>Peta navigasi Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan sumber RF tanpa membaca bab keselamatan dan matching network.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Penyalaan Plasma (Breakdown) dan Hukum Paschen</h2></summary>
<p><strong>Catatan:</strong> Menguraikan bagaimana gas isolator berubah mendadak menjadi konduktor bercahaya.</p>
  <details>
  <summary><h3>A. Avalanche Townsend dan Emisi Sekunder Katoda</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme berantai yang melipatgandakan satu elektron bebas menjadi jutaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor pengali elektron $e^{\alpha d}$ dalam medan listrik seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron primer menumbuk atom menghasilkan elektron baru ($\alpha$); ion positif menabrak katoda melepas elektron sekunder ($\gamma$) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Townsend criterion: $\gamma (e^{\alpha d} - 1) = 1$ untuk lucutan mandiri (self-sustaining) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan elektron memperoleh energi cukup sebelum tumbukan. 2) Cek syarat $\gamma$ material katoda [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\alpha d = 5$, faktor pengali $e^5 \approx 148{,}4$; agar mandiri butuh $\gamma \ge 1/147{,}4 \approx 0{,}0068$ [S1]. Latihan: hitung $e^{\alpha d}$ bila $\alpha d = 4$ (jawaban: $\approx 54{,}6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model 1D seragam tanpa distorsi muatan ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar hukum Paschen Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu elektron tanpa emisi sekunder katoda cukup menyalakan glow DC stabil.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Paschen dan Minimum Breakdown Voltage</h3></summary>
  <p><strong>Catatan:</strong> Mengapa terlalu rendah atau terlalu tinggi tekanan sama-sama sulit dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bentuk kurva U Paschen terhadap hasil kali $p \cdot d$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus empiris: $V_B = \frac{B \cdot p d}{\ln(A \cdot p d) - \ln[\ln(1 + 1/\gamma)]}$ dengan konstanta gas $A, B$ [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p \cdot d$: produk tekanan (Torr) dan jarak celah elektroda (cm) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan jenis gas dan jarak $d$. 2) Cari titik minimum $(pd)_{\min}$ untuk penyalaan termudah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada udara standar, tegangan breakdown minimum $\approx 327$ V terjadi sekitar $pd \approx 0{,}57$ Torr·cm (jauh lebih rendah dari 30 kV/cm pada 1 atm!) [S1]. Latihan: pada $d = 2$ cm, tekanan berapa (Torr) agar udara tepat berada di minimum Paschen (jawaban: $0{,}57 / 2 = 0{,}285$ Torr).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva bergeser pada celah sangat mikro (&lt; 10 μm) akibat field emission.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci desain sistem vakum Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mevakumkan ruang serendah mungkin ($10^{-6}$ Torr) lalu heran mengapa plasma DC tidak mau menyala.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Tegangan Breakdown di Berbagai Gas (Ar, He, N2, Udara)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa gas mulia jauh lebih mudah dinyalakan daripada gas diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan argon dan helium terhadap nitrogen dan oksigen.</p>
  <h4>Poin bahasan</h4>
  <p>Gas mulia tidak membuang energi elektron ke getaran/rotasi molekul; argon paling populer untuk plasma lab karena murah dan mudah menyala [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Electron-impact energy loss: gas molekul menyerap energi ke eksitasi vibrasional sebelum ionisasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan argon untuk mulai menyalakan plasma (gas pembantu). 2) Baru masukkan gas reaktif (O2/N2) secara bertahap [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tegangan breakdown minimum argon $\approx 137$ V (jauh lebih rendah daripada udara $\approx 327$ V dan nitrogen $\approx 251$ V) [S1]. Latihan: hitung selisih tegangan minimum udara terhadap argon (jawaban: 190 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai bergantung kebersihan permukaan katoda.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung Bab 8 (plasma processing).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan gas oksigen murni pada tegangan DC rendah tanpa gas penyala.</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik Kurva I–V Lucutan Gas DC</h3></summary>
  <p><strong>Catatan:</strong> Dari dark discharge → normal glow → abnormal glow → arc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan mode kerja laboratorium pada peta arus–tegangan.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah breakdown, tegangan jatuh tajam ke tegangan nyala stabil; normal glow bertegangan konstan saat area katoda terisi bertahap; abnormal glow menaikkan tegangan &amp; menutupi seluruh katoda [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ballast resistor ($R_b$): tahanan seri pembatas arus agar glow tidak meluncur menjadi arc merusak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang resistor seri. 2) Hitung arus kerja $I = (V_{\text{sumber}} - V_{\text{plasma}})/R_b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumber DC 1.000 V, $V_{\text{plasma}} = 300$ V, $R_b = 10\ \text{k}\Omega$ → $I = (1000-300)/10.000 = 70$ mA [S1]. Latihan: hitung $I$ bila $R_b$ dinaikkan menjadi $20\ \text{k}\Omega$ (jawaban: 35 mA).</p>
  <h4>Batas Cakupan</h4>
  <p>Resistor wajib berdaya tahan panas cukup ($P = I^2 R$).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar rangkaian catu daya Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan elektroda glow langsung ke sumber DC tegangan tinggi tanpa ballast resistor.</p>
  </details>
  <details>
  <summary><h3>E. Sumber Daya Penyalaan: DC, Pulsa, dan Igniter Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Tiga cara praktis memulai nyala plasma secara aman dan terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode penyalaan sesuai jenis reaktor dan tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Lonjakan pulsa singkat (overvoltage) untuk glow/arc; igniter RF berdaya rendah untuk memicu elektron awal; lampu UV untuk menurunkan jitter breakdown [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Breakdown delay: jeda waktu antara pemberian tegangan dan munculnya nyala plasma [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan interlock vakum aktif. 2) Naikkan tegangan perlahan atau beri pulsa terkontrol. 3) Turunkan ke daya operasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya hilang pada ballast resistor 70 mA, $10\ \text{k}\Omega$ adalah $P = (0{,}07)^2(10.000) = 49$ W (wajib pakai resistor ≥ 100 W!) [S1]. Latihan: hitung daya resistor jika arus 50 mA dan $R_b = 10\ \text{k}\Omega$ (jawaban: 25 W).</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian elektronika daya detail ada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor karbon kecil 0,5 W sebagai ballast lucutan plasma.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Glow Discharge: Struktur Daerah dan Fisika Dasar</h2></summary>
<p><strong>Catatan:</strong> Membedah lapisan terang-gelap khas tabung lucutan DC tekanan rendah.</p>
  <details>
  <summary><h3>A. Peta Daerah Katoda: Aston, Cathode Glow, Crookes Dark Space</h3></summary>
  <p><strong>Catatan:</strong> Mengapa area paling terang tidak selalu menempel tepat di katoda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi lokasi jatuhnya tegangan terbesar di dalam tabung.</p>
  <h4>Poin bahasan</h4>
  <p>Cathode fall (Crookes dark space) menanggung sebagian besar penurunan tegangan DC dan mempercepat ion ke katoda untuk emisi sekunder [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cathode fall voltage ($V_c$): tegangan jatuh antara katoda dan tepi negative glow [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati tebal daerah gelap katoda. 2) Ingat bahwa tebalnya berbanding terbalik dengan tekanan gas ($p d_c \approx \text{konstan}$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada 0,5 Torr tebal cathode fall adalah 8 mm, maka saat tekanan naik ke 1,0 Torr tebalnya menyempit menjadi $\approx 4$ mm [S1]. Latihan: berapa perkiraan tebal pada 0,25 Torr (jawaban: $\approx 16$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan medan ruang analitik Child-Langmuir penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 6 (sheath).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan listrik terbagi rata lurus dari katoda ke anoda.</p>
  </details>
  <details>
  <summary><h3>B. Negative Glow dan Positive Column</h3></summary>
  <p><strong>Catatan:</strong> Bagian paling bercahaya tempat aplikasi dan demonstrasi berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme eksitasi di negative glow dari positive column.</p>
  <h4>Poin bahasan</h4>
  <p>Negative glow ditenagai berkas elektron cepat dari katoda; positive column quasi-netral panjang mengisi sisa tabung (seperti pada lampu neon) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Positive column: plasma seragam dengan medan aksial lemah $E$ yang menyeimbangkan ionisasi dan difusi ke dinding [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perpanjang tabung → positive column bertambah panjang, sementara daerah katoda tetap. 2) Sesuaikan tegangan sumber untuk $E \cdot L_{\text{pc}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung dengan $V_c = 250$ V, medan positive column $E = 5$ V/cm, panjang 30 cm membutuhkan tegangan nyala total $V = 250 + 5(30) = 400$ V [S1]. Latihan: hitung tegangan nyala bila panjang positive column diperpanjang jadi 50 cm (jawaban: 500 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas arus rendah menjaga gas tetap non-termal.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar fotografi plasma Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh panjang tabung lampu neon mengalami tegangan jatuh katoda.</p>
  </details>
  <details>
  <summary><h3>C. Warna Emisi Khas Gas dan Eksitasi Atom</h3></summary>
  <p><strong>Catatan:</strong> Mengapa argon tampak ungu-kebiruan, neon oranye-merah, dan nitrogen merah muda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan panjang gelombang foton $\lambda$ dengan selisih energi tingkat atom $\Delta E$.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron bebas mengeksitasi elektron terikat; saat turun kembali ke tingkat rendah, atom memancarkan foton spesifik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E = h c / \lambda \approx 1240 / \lambda(\text{nm})$ eV [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur panjang gelombang puncak emisi. 2) Hitung $\Delta E$ (eV) untuk mengidentifikasi transisi gas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis merah neon di $\lambda = 640$ nm setara selisih energi $\Delta E = 1240/640 \approx 1{,}94$ eV [S1]. Latihan: hitung $\Delta E$ untuk garis biru argon di $\lambda = 450$ nm (jawaban: $\approx 2{,}76$ eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis spektrum kuantum multi-elektron di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar spektroskopi OES Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira warna cahaya plasma berubah hanya karena suhu tabung seperti filamen pijar.</p>
  </details>
  <details>
  <summary><h3>D. Normal vs Abnormal Glow dan Aplikasi Sputtering</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sputtering dan pelapisan memilih mode abnormal glow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan menutupi seluruh permukaan katoda secara seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Pada abnormal glow, menaikkan tegangan menaikkan energi ion bombarding katoda sehingga atom target terlontar keluar (sputtering) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sputter yield ($Y$): jumlah atom target yang terlontar per 1 ion datang [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Operasikan pada mode abnormal glow agar cakupan merata. 2) Jaga tekanan agar atom terlontar mencapai substrat tanpa terlalu banyak hamburan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi ion argon 500 eV menumbuk target tembaga menghasilkan $Y \approx 2$ atom/ion; pada arus ion 10 mA ($6{,}24 \times 10^{16}$ ion/s), laju lontar $\approx 1{,}25 \times 10^{17}$ atom/s [S1]. Latihan: hitung laju lontar bila arus ion naik ke 20 mA (jawaban: $\approx 2{,}50 \times 10^{17}$ atom/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail magnetron sputtering dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke pemrosesan material Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha menyemprot lapisan merata pada mode normal glow yang hanya menyentuh sebagian katoda.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan Panas dan Stabilitas Glow Discharge</h3></summary>
  <p><strong>Catatan:</strong> Mencegah glow berubah mendadak menjadi busur panas (glow-to-arc transition).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pemicu transisi arc: pemanasan berlebih katoda dan hotspot lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Bila daya listrik per luas katoda terlalu tinggi, emisi termionik mengambil alih dan arus melonjak tajam membentuk busur sempit [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Power density $p_d = V \cdot J$ ($\text{W/cm}^2$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batasi arus dengan ballast resistor. 2) Gunakan pendingin air di katoda target bila daya tinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katoda luas $20\ \text{cm}^2$ dengan $V = 400$ V dan $I = 0{,}2$ A menerima daya 80 W → densitas daya $4\ \text{W/cm}^2$ [S1]. Latihan: hitung densitas daya jika arus naik menjadi $0{,}5$ A pada luas sama (jawaban: $10\ \text{W/cm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi ke Bab 4 (Arc).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik merah pijar kecil di sudut katoda yang menandai awal arc.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Plasma Busur (Arc Discharge) dan Aplikasi Termal</h2></summary>
<p><strong>Catatan:</strong> Membahas lucutan arus tinggi bertegangan rendah yang mendekati kesetimbangan termal.</p>
  <details>
  <summary><h3>A. Karakteristik Fisika Busur Listrik (Arc)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tegangan arc hanya puluhan volt namun arusnya puluhan hingga ratusan ampere.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme emisi termionik katoda arc dari emisi sekunder glow.</p>
  <h4>Poin bahasan</h4>
  <p>Katoda sangat panas ($&gt; 2.500$ K) memancarkan elektron termionik; plasma sangat padat ($n_e \sim 10^{16}$–$10^{18}\ \text{cm}^{-3}$) dan mendekati LTE ($T_e \approx T_g \approx 5.000$–$15.000$ K) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karakteristik I–V menurun (negative differential resistance): makin besar arus, makin rendah tegangan arc [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Wajib memakai sumber arus konstan (CC) atau induktor/resistor pembatas. 2) Lindungi elektroda dari pelelehan cepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: obor arc 100 A pada tegangan 25 V melepas daya $P = 2.500$ W ($2{,}5$ kW) di ruang hanya beberapa sentimeter kubik [S1]. Latihan: hitung daya busur bila arus 150 A dan tegangan 30 V (jawaban: 4,5 kW).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan teknik las industri (lihat bidang 02).</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung dengan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan busur langsung ke sumber tegangan konstan tanpa pembatas arus.</p>
  </details>
  <details>
  <summary><h3>B. Emisi Termionik dan Pemilihan Material Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tungsten dan grafit menjadi elektroda utama busur lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan titik lebur dan fungsi kerja ($\phi$) terhadap umur elektroda.</p>
  <h4>Poin bahasan</h4>
  <p>Tungsten (titik lebur ~3.422 °C) dan karbon/grafit tahan panas ekstrem; penambahan thoria/ceria menurunkan fungsi kerja agar elektron lebih mudah lepas [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Richardson–Dushman secara kualitatif: arus emisi naik eksponensial terhadap suhu dan turun tajam saat $\phi$ kecil [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih elektroda bertitik lebur tinggi. 2) Gunakan aliran gas inert (argon) agar elektroda tidak cepat teroksidasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan suhu kerja katoda dengan paduan oksida bertitik kerja rendah mengurangi penguapan elektroda secara drastis [S1]. Latihan: sebutkan alasan utama udara biasa cepat mengikis elektroda grafit panas (jawaban: oksidasi karbon membentuk gas CO/CO₂ pada suhu tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi mekanika kuantum Richardson di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan ke perangkat pemanas lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai elektroda tembaga tipis tanpa pendingin air pada busur DC kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Obor Plasma (Plasma Torch): Transferred vs Non-Transferred</h3></summary>
  <p><strong>Catatan:</strong> Dua konfigurasi utama jet plasma atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan busur langsung ke benda kerja dari busur tertutup di dalam nozzle.</p>
  <h4>Poin bahasan</h4>
  <p>Transferred arc menyambung ke benda kerja konduktif (pemanasan/potong); Non-transferred menyemburkan gas panas dari dua elektroda internal (spray coating/non-konduktif) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal efficiency = panas terserap gas atau benda / daya listrik total [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan transferred untuk target logam konduktif. 2) Gunakan non-transferred untuk keramik atau limbah [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: obor 10 kW dengan efisiensi 60% menyalurkan 6 kW panas ke aliran gas [S2]. Latihan: jika kapasitas panas efektif gas mengangkat suhu 1 g/s sebesar 3 kJ/g, berapa aliran gas maksimum yang bisa dipanaskan 6 kW (jawaban: 2 g/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain pendinginan air nozzle detail ada di bidang 02.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan transferred arc pada sampel keramik isolator.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Radiasi UV Intens dan Pendinginan Busur</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mata dan kulit dapat terbakar hanya dalam hitungan detik melihat busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan proteksi optik, perisai panas, dan ventilasi ozon/NOx.</p>
  <h4>Poin bahasan</h4>
  <p>Emisi UV-C kuat memicu photokeratitis; busur di udara membentuk ozon ($\text{O}_3$) dan $\text{NO}_x$ beracun [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Welding shade filter: kaca gelap berperingkat yang meredam UV/IR ekstrem [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan pelindung mata shade sesuai arus. 2) Tutup seluruh kulit lengan/leher. 3) Aktifkan local exhaust ventilation [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paparan busur terbuka tanpa kacamata dalam 5 detik pada jarak 1 m sudah berisiko memicu nyeri mata beberapa jam kemudian [S2]. Latihan: sebutkan dua gas berbahaya yang lahir saat busur dinyalakan di udara terbuka (jawaban: ozon dan nitrogen oksida / NOx).</p>
  <h4>Batas Cakupan</h4>
  <p>Dirinci lebih lanjut pada Bab 12 (Keselamatan).</p>
  <h4>Keterkaitan</h4>
  <p>Kritis untuk praktikum lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata hitam biasa sebagai pengganti kacamata filter UV arc.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Lab: Sintesis Nanopartikel dan Spektroskopi Busur</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan praktis suhu ekstrem arc di riset fisika dan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali contoh penggunaan busur selain pemotongan logam.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis karbon nanotube (arc discharge), pemurnian sampel spektrometri, dan pengujian ketahanan panas material dirgantara [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>High-enthalpy flow: aliran gas berenergi panas sangat tinggi untuk uji pelindung panas [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga kestabilan celah elektroda. 2) Pantau laju pendinginan produk untuk mengontrol ukuran partikel [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak celah dijaga konstan ~2 mm selama 60 detik agar laju penguapan grafit seragam [S2]. Latihan: sebutkan satu dampak bila celah elektroda melebar tanpa kontrol (jawaban: tegangan busur naik hingga melebihi batas catu daya dan busur padam).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi ke Bab 5 (RF &amp; Mikrowave).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arc hanya dipakai untuk pengelasan bengkel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Plasma RF (CCP/ICP) dan Plasma Mikrowave</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan sumber plasma tanpa elektroda dalam yang mendominasi industri semikonduktor modern.</p>
  <details>
  <summary><h3>A. Mengapa Memakai Frekuensi Radio (13,56 MHz) dan Bukan DC</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penumpukan muatan pada isolator dan mengurangi keausan elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana medan bolak-balik cepat menyalakan gas walau berdinding kaca/kuarsa.</p>
  <h4>Poin bahasan</h4>
  <p>Pada 13,56 MHz (pita ISM standar), elektron ringan mengikuti medan cepat sementara ion berat merespons medan rata-rata; mampu memproses wafer silikon/kaca isolator [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\omega_{pe} = \sqrt{\frac{n_e e^2}{\varepsilon_0 m_e}}$; $f_{pe}(\text{Hz}) \approx 9000 \sqrt{n_e(\text{cm}^{-3})}$ [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan frekuensi sumber ($13{,}56$ MHz) dengan $f_{pe}$ dan $f_{pi}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plasma dengan $n_e = 10^{10}\ \text{cm}^{-3}$ memiliki $f_{pe} \approx 9000 \times 10^5 = 900$ MHz (jauh di atas 13,56 MHz!) [S2]. Latihan: hitung $f_{pe}$ bila $n_e = 10^{12}\ \text{cm}^{-3}$ (jawaban: $9\times 10^9$ Hz = 9 GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan rangkaian LC penuh ada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 5 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira DC dapat menembus pelat kaca tebal tanpa kehilangan nyala.</p>
  </details>
  <details>
  <summary><h3>B. Capacitively Coupled Plasma (CCP) vs Inductively Coupled Plasma (ICP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua arsitektur reaktor semikonduktor paling populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan cara kopling daya dan rentang kerapatan plasma keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>CCP memakai dua pelat sejajar (kerapatan sedang $10^9$–$10^{11}\ \text{cm}^{-3}$, energi ion tinggi); ICP memakai kumparan RF di luar tabung kuarsa (kerapatan tinggi $10^{11}$–$10^{12}\ \text{cm}^{-3}$, kontrol energi ion terpisah!) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Independent control: keunggulan ICP mengatur kerapatan plasma (kumparan) terpisah dari energi tumbukan ion (bias wafer) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih CCP untuk reaktor sederhana dan etsa dielektrik energi tinggi. 2) Pilih ICP untuk laju tinggi dan kerusakan rendah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan daya koil ICP dari 300 W ke 600 W hampir menggandakan $n_e$ tanpa menaikkan tegangan sheath secara drastis [S1]. Latihan: sebutkan satu keunggulan ICP dibanding CCP untuk permukaan sensitif (jawaban: dapat menghasilkan kerapatan plasma tinggi pada tekanan rendah dengan energi ion lebih lembut dan terkendali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain simulasi elektromagnetik koil 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan CCP dan ICP sebagai reaktor identik.</p>
  </details>
  <details>
  <summary><h3>C. Jaringan Penyesuai Impedansi (RF Matching Network)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa daya RF akan memantul dan merusak generator tanpa matching box.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio pantulan sederhana dan pentingnya SWR rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Generator RF baku berimpedansi $50\ \Omega$, sedangkan plasma bersifat kapasitif–resistif; matching network kapasitor variabel menyelaraskan ke $50\ \Omega$ [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reflection coefficient $\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$; daya pantul $P_r = |\Gamma|^2 P_f$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau forward power ($P_f$) dan reflected power ($P_r$). 2) Targetkan $P_r &lt; 1$–$5\%\ P_f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $P_f = 200$ W dan $P_r = 20$ W, maka pantulan 10% sehingga daya bersih masuk plasma hanya $180$ W [S1]. Latihan: hitung daya masuk bersih bila $P_f = 500$ W dan $P_r = 25$ W (jawaban: 475 W, pantulan 5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan Smith Chart detail ada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib untuk operasi RF aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan generator RF daya tinggi terus-menerus saat daya pantul melebihi 30%.</p>
  </details>
  <details>
  <summary><h3>D. Plasma Mikrowave (2,45 GHz) dan ECR</h3></summary>
  <p><strong>Catatan:</strong> Sumber plasma berfrekuensi sangat tinggi tanpa elektroda internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip cutoff gelombang dan resonansi siklotron elektron (ECR).</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi 2,45 GHz (sama dengan oven microwave rumah) memicu kerapatan tinggi; bila ditambah medan magnet $B = 875$ Gauss ($0{,}0875$ T), terjadi resonansi ECR yang sangat efisien pada tekanan rendah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\omega_{ce} = eB/m_e$; $f_{ce}(\text{GHz}) \approx 28\,B(\text{T})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $B$ untuk resonansi pada $f = 2{,}45$ GHz. 2) Jaga jendela kuarsa bersih dari lapisan konduktif [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $B = 2{,}45 / 28 \approx 0{,}0875$ T $= 875$ Gauss tepat menghasilkan resonansi siklotron elektron [S2]. Latihan: hitung medan magnet $B$ (T) bila frekuensi mikrowave adalah 5,6 GHz (jawaban: $5{,}6 / 28 = 0{,}20$ T).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain pandu gelombang WR340 tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta sumber plasma.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plasma mikrowave bisa dioperasikan dengan pintu perisai logam terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Plasma Tekanan Atmosfer (Dielectric Barrier Discharge / DBD)</h3></summary>
  <p><strong>Catatan:</strong> Membuat plasma dingin tanpa pompa vakum mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran lapisan dielektrik mencegah DBD menjadi busur panas.</p>
  <h4>Poin bahasan</h4>
  <p>Dua elektroda dilapisi kaca/kuarsa dan diberi tegangan AC/pulsa kV sehingga tercipta mikro-lucutan dingin untuk sterilisasi dan modifikasi plastik [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Microdischarge: filamen kecil berdurasi nanodetik yang padam sendiri saat muatan menumpuk di dielektrik [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga celah udara kecil (1–3 mm). 2) Gunakan pelapis dielektrik bebas retak agar tak korslet menjadi arc [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: celah udara 2 mm pada tekanan 1 atm sering dioperasikan dengan tegangan AC 6–12 kV puncak pada 1–20 kHz [S2]. Latihan: sebutkan satu keunggulan besar DBD dibanding glow discharge vakum (jawaban: tidak membutuhkan pompa dan ruang vakum mahal sehingga cocok untuk perlakuan kontinu di udara terbuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi modern plasma dingin [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh elektroda DBD dengan tangan karena mengira plasma dingin bebas bahaya kejut listrik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Fisika Sheath (Lapisan Antarmuka Plasma–Dinding)</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa setiap benda yang menyentuh plasma otomatis membentuk lapisan muatan ruang.</p>
  <details>
  <summary><h3>A. Mengapa Sheath Terbentuk dan Kriteria Bohm</h3></summary>
  <p><strong>Catatan:</strong> Elektron bergerak jauh lebih cepat dari ion sehingga dinding bermuatan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan masuk minimum ion ke sheath (kecepatan Bohm).</p>
  <h4>Poin bahasan</h4>
  <p>Agar sheath stabil, ion harus dipercepat di daerah presheath hingga mencapai kecepatan Bohm $u_B$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$u_B = \sqrt{k_B T_e / M_i}$ dengan $M_i$ massa ion [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah $T_e$ ke joule (kali $1{,}602 \times 10^{-19}$). 2) Masukkan massa ion $M_i$ (kg). 3) Hitung $u_B$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argon ($M_i = 40 \times 1{,}66 \times 10^{-27} = 6{,}64 \times 10^{-26}$ kg) pada $T_e = 3$ eV → $u_B = \sqrt{4{,}81 \times 10^{-19} / 6{,}64 \times 10^{-26}} \approx 2.690$ m/s [S1]. Latihan: hitung perkiraan $u_B$ bila $T_e = 12$ eV (naik $4\times$) (jawaban: $\approx 5.380$ m/s, naik $2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk plasma elektropositif sederhana tanpa medan magnet miring.</p>
  <h4>Keterkaitan</h4>
  <p>Inti interaksi plasma–permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ion dan elektron tiba di dinding dengan kecepatan sama.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Mengambang (Floating Potential) dan Potensial Plasma</h3></summary>
  <p><strong>Catatan:</strong> Mengukur beda tegangan alami yang dialami isolator di dalam plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir $V_p - V_f$ untuk gas argon dari suhu elektron.</p>
  <h4>Poin bahasan</h4>
  <p>Pada benda terisolasi (floating), arus elektron dan ion harus sama besar sehingga benda berpotensial negatif terhadap plasma [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_p - V_f \approx \frac{k_B T_e}{2e} \ln\left(\frac{M_i}{2\pi m_e}\right) \approx 4{,}7\,T_e(\text{eV})$ untuk argon [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur/estimasi $T_e$ dalam eV. 2) Kalikan $\approx 4{,}7$ untuk argon [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plasma argon dengan $T_e = 2{,}5$ eV, selisih $V_p - V_f \approx 4{,}7 \times 2{,}5 = 11{,}8$ V [S1]. Latihan: hitung perkiraan $V_p - V_f$ untuk $T_e = 4$ eV (jawaban: $\approx 18{,}8$ V).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta 4,7 bergantung pada jenis gas (berbeda untuk H₂ atau He).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung di probe Langmuir Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap benda netral di dalam plasma pasti berpotensial 0 V relatif terhadap plasma.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Child–Langmuir untuk Tebal Sheath Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa lebar daerah gelap sheath saat tegangan bias besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan skala ketebalan sheath terhadap $V_0^{3/4}$ dan $n_e^{-1/2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sheath non-tumbukan bertegangan $V_0 \gg T_e/e$, tebal sheath bertambah seiring tegangan naik dan menyempit saat plasma makin padat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$s = \frac{\sqrt{2}}{3} \lambda_D \left(\frac{2 e V_0}{k_B T_e}\right)^{3/4}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\lambda_D$. 2) Hitung rasio $2 e V_0 / (k_B T_e)$. 3) Evaluasi $s$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\lambda_D = 0{,}1$ mm, $T_e = 2$ eV, dan $V_0 = 200$ V → $(400/2)^{3/4} = 200^{0{,}75} \approx 53{,}2 \to s \approx 0{,}471 \times 0{,}1 \times 53{,}2 \approx 2{,}5$ mm [S1]. Latihan: jika tegangan $V_0$ tetap tetapi $n_e$ naik $4\times$ ($\lambda_D$ setengahnya), bagaimana tebal sheath berubah (jawaban: menjadi setengahnya, $\approx 1{,}25$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi ion masuk tanpa tumbukan di dalam sheath.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan daerah gelap Bab 3.A dan etsa Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketebalan sheath tidak berubah saat daya RF dinaikkan.</p>
  </details>
  <details>
  <summary><h3>D. Energi Ion Tumbuk Permukaan dan Arah Tegak Lurus</h3></summary>
  <p><strong>Catatan:</strong> Mengapa plasma etsa mampu mengukir parit mikro lurus ke bawah (anisotropik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi kinetik ion saat menabrak wafer pada tegangan sheath $V_s$.</p>
  <h4>Poin bahasan</h4>
  <p>Ion dipercepat hampir tegak lurus permukaan oleh medan listrik sheath sehingga memukul dasar parit tanpa mengikis dinding samping [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_i \approx e (V_p - V_w) = e V_s$ (tanpa tumbukan di sheath) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung beda potensial $V_s$. 2) Energi ion tunggal dalam eV numeriknya sama dengan $V_s$ (volt) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wafer diberi bias sehingga $V_s = 150$ V → ion tunggal menghantam dengan energi $150$ eV [S1]. Latihan: jika tekanan dinaikkan tinggi sehingga ion mengalami banyak tumbukan di sheath, bagaimana dampak terhadap arah dan energi ion (jawaban: energi turun dan arah tumbukan menjadi miring/tersebar).</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi energi ion RF dua-frekuensi dirujuk ke [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Kunci langsung etsa semikonduktor Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan tekanan tinggi saat mengharapkan etsa parit vertikal tajam.</p>
  </details>
  <details>
  <summary><h3>E. Self-Bias Negatif pada Elektroda Asimetris RF</h3></summary>
  <p><strong>Catatan:</strong> Mengapa elektroda kecil otomatis memiliki tegangan DC negatif lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip pembagian tegangan sheath pada reaktor CCP asimetris.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio luas elektroda ($A_1 &lt; A_2$) memaksa elektroda lebih kecil (tempat wafer) memperoleh sheath voltage jauh lebih besar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_1 / V_2 \approx (A_2 / A_1)^q$ dengan $q$ umumnya 1–4 tergantung model sheath [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang wafer di elektroda berluas kecil bila butuh energi ion tinggi. 2) Gunakan kapasitor pemblokir (blocking capacitor) pada jalur RF [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dinding ruang ter-ground seluas $A_2 = 2 A_1$ dan $q = 2$, maka $V_1/V_2 \approx 4$ [S1]. Latihan: untuk tujuan energi ion serendah mungkin pada wafer, mana elektroda yang lebih baik (jawaban: elektroda berluas besar / simetris).</p>
  <h4>Batas Cakupan</h4>
  <p>Eksponen $q$ riil di lab biasanya $\approx 1$–$2{,}5$ akibat efek geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Bingung melihat pembacaan multimeter negatif tinggi pada elektroda RF yang memakai kapasitor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Sistem Vakum dan Penanganan Gas Dasar untuk Reaktor Plasma</h2></summary>
<p><strong>Catatan:</strong> Menguraikan syarat fisik ruang kerja vakum agar plasma stabil, bersih, dan aman.</p>
  <details>
  <summary><h3>A. Komponen Inti Ruang Vakum Plasma</h3></summary>
  <p><strong>Catatan:</strong> Ruang reaksi, pompa, katup, pengukur tekanan, dan pengatur aliran gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan jalur aliran gas dari tabung hingga knalpot pembuangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pompa kasar (rotary/dry scroll) untuk mTorr–Torr; turbomolecular untuk tekanan dasar rendah; mass flow controller (MFC) untuk dosis gas akurat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Base pressure vs operating pressure: tekanan paling rendah sebelum gas masuk vs tekanan saat plasma menyala [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pompa ke base pressure rendah dulu agar uap air/oksigen hilang. 2) Baru alirkan gas proses lewat MFC [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang dibersihkan hingga base pressure $10^{-4}$ Torr lalu diisi argon 100 mTorr sehingga kontaminasi udara hanya $0{,}1\%$ [S1]. Latihan: hitung persen kontaminasi sisa bila base pressure hanya 1 mTorr dan gas diisi 100 mTorr (jawaban: $1{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan konduktansi pipa vakum penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat eksperimen Bab 8–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan plasma tanpa memeriksa kebocoran dan base pressure.</p>
  </details>
  <details>
  <summary><h3>B. Laju Alir Gas (sccm) dan Waktu Tinggal (Residence Time)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan seberapa cepat gas segar menggantikan produk samping di ruang reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu tinggal rata-rata gas $\tau_{\text{res}}$ dari volume, tekanan, dan aliran.</p>
  <h4>Poin bahasan</h4>
  <p>Aliran terlalu lambat menumpuk produk samping; aliran terlalu cepat membuang gas sebelum bereaksi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_{\text{res}} = \frac{P \cdot V}{Q}$ (satuan konsisten, mis. Torr·L dibagi Torr·L/s; $1\text{ sccm} \approx 0{,}0127$ Torr·L/s pada 273 K) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah sccm ke Torr·L/s. 2) Hitung $P \cdot V$ dalam Torr·L. 3) Bagi untuk mendapat detik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $V = 20$ L, $P = 0{,}1$ Torr, $Q = 20$ sccm ($0{,}254$ Torr·L/s) → $\tau_{\text{res}} = 2 / 0{,}254 \approx 7{,}9$ detik [S1]. Latihan: bagaimana $\tau_{\text{res}}$ berubah jika aliran $Q$ digandakan ke 40 sccm (jawaban: menjadi setengahnya, $\approx 3{,}9$ detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Abaikan gradien suhu lokal saat estimasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci konsistensi proses Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuka katup gas lebih besar otomatis menaikkan efisiensi reaksi.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Kebocoran Sederhana (Rate-of-Rise Test)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ruang bebas retak atau seal O-ring kotor sebelum menyalakan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju kenaikan tekanan saat katup pompa ditutup sementara.</p>
  <h4>Poin bahasan</h4>
  <p>Outgassing dinding ruang vs kebocoran udara nyata (air leak menaikkan tekanan terus secara linier) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Leak rate $q_L = V \cdot \frac{\Delta P}{\Delta t}$ (Torr·L/s) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tutup katup utama pompa. 2) Catat tekanan tiap 30 detik selama 3 menit. 3) Bandingkan terhadap batas lulus lab [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $V = 10$ L; tekanan naik dari 10 mTorr ke 28 mTorr dalam 60 s ($\Delta P = 0{,}018$ Torr) → $q_L = 10 \times 0{,}018 / 60 = 0{,}003$ Torr·L/s [S1]. Latihan: hitung $q_L$ bila $V = 20$ L dan $\Delta P = 0{,}015$ Torr dalam 60 s (jawaban: $0{,}005$ Torr·L/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian titik bocor mikro helium ada di manual alat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kemurnian warna plasma Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap plasma berwarna pucat aneh sebagai masalah catu daya padahal O-ring bocor.</p>
  </details>
  <details>
  <summary><h3>D. Jendela Pengamatan (Viewport) dan Seal O-Ring</h3></summary>
  <p><strong>Catatan:</strong> Memilih kaca pengamatan agar tahan vakum sekaligus aman untuk diagnosa/foto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kaca borosilikat biasa dari kuarsa (fused silica) untuk transmisi UV.</p>
  <h4>Poin bahasan</h4>
  <p>Borosilikat menyerap UV-C; kuarsa meloloskan UV hingga ~190 nm (penting untuk spektroskopi OES); seal Viton tahan suhu dan gas reaktif lebih baik daripada NBR biasa [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Optical transmission window: rentang panjang gelombang yang lolos melewati jendela pengamatan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan kuarsa bila ingin mengukur spektrum UV. 2) Cek goresan pada kaca dan O-ring sebelum vakum [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis emisi OH di 309 nm gagal terbaca lewat jendela akrilik, tetapi terbaca kuat lewat kuarsa [S1]. Latihan: sebutkan satu alasan kaca jendela tergores dalam tidak aman untuk vakum besar (jawaban: perbedaan tekanan 1 atm menciptakan gaya besar yang bisa memecahkan kaca).</p>
  <h4>Batas Cakupan</h4>
  <p>Penting untuk Bab 10 (OES) dan Bab 11 (foto).</p>
  <h4>Keterkaitan</h4>
  <p>Praktik lab vakum.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kaca akrilik tipis di dekat plasma panas sehingga melengkung/bocor.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Gas Proses (Gas Inert vs Reaktif/Beracun)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga laboratorium aman dari asfiksia maupun gas beracun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan perbedaan bahaya argon/nitrogen dari gas oksigen dan etsa.</p>
  <h4>Poin bahasan</h4>
  <p>Argon/N₂ tidak beracun tetapi dapat menggantikan oksigen ruangan (asfiksia); oksigen tinggi memicu kebakaran pompa oli biasa; gas etsa halogen sangat korosif/beracun [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Oxygen-compatible oil: pelumas khusus pompa vakum saat mengalirkan gas oksigen pekat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang sensor oksigen bila memakai gas inert besar di ruang tertutup. 2) Salurkan knalpot pompa ke scrubber/exhaust luar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa oli hidrokarbon biasa yang memompa gas oksigen murni berisiko meledak akibat oksidasi minyak panas [S1]. Latihan: sebutkan risiko utama kebocoran tabung argon di ruang bawah tanah tanpa ventilasi (jawaban: pengusiran oksigen yang menyebabkan sesak/pingsan tanpa bau peringatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Dirinci bersama keselamatan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib sebelum praktikum.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang gas buang pompa langsung ke dalam ruang lab tertutup.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pemrosesan Plasma untuk Semikonduktor dan Material</h2></summary>
<p><strong>Catatan:</strong> Menguraikan tiga aplikasi industri utama: etsa, deposisi tipis (PECVD/sputtering), dan pembersihan permukaan.</p>
  <details>
  <summary><h3>A. Etsa Plasma (Reactive Ion Etching / RIE)</h3></summary>
  <p><strong>Catatan:</strong> Mengukir pola nanometer pada wafer dengan ketajaman vertikal tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan sinergi kimia radikal + tumbukan ion fisik tegak lurus.</p>
  <h4>Poin bahasan</h4>
  <p>Etsa kimia murni bersifat isotropik (mengikis ke segala arah); ion sheath mempercepat pengikisan hanya ke dasar parit (anisotropik) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Etch rate ($ER = \Delta d / \Delta t$, nm/mnt); Selectivity ($S = ER_{\text{target}} / ER_{\text{mask}}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur ketebalan lapisan sebelum dan sesudah proses. 2) Hitung $ER$ dan rasio selektivitas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengikis silikon 600 nm dalam 4 menit memberi $ER = 150$ nm/mnt; bila masker hanya terkikis 15 nm ($3{,}75$ nm/mnt), maka selektivitas $S = 40:1$ [S1]. Latihan: berapa lama mengikis 900 nm pada $ER = 150$ nm/mnt (jawaban: 6 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia spesifik resep pabrik semikonduktor di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan energi ion selalu menaikkan selektivitas terhadap masker.</p>
  </details>
  <details>
  <summary><h3>B. Deposisi Tipis: Sputtering vs PECVD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua cara melapisi substrat memakai plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih sputtering (fisik) vs PECVD (kimia berbantuan plasma).</p>
  <h4>Poin bahasan</h4>
  <p>Sputtering melontarkan atom dari target padat (logam/oksida); PECVD mengurai gas prekursor menjadi film tipis (SiO₂, Si₃N₄) pada suhu lebih rendah daripada CVD termal [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deposition rate ($DR = d / t$, nm/mnt) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah bahan tersedia sebagai target padat atau gas. 2) Cek batas suhu substrat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu substrat PECVD ~250–350 °C (aman bagi logam aluminium), sedangkan CVD termal sering butuh &gt; 700 °C [S1]. Latihan: hitung tebal film setelah 12 menit pada laju deposisi 25 nm/mnt (jawaban: 300 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Proses manufaktur skala fab lengkap di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait ke Bab 3.D dan 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih CVD termal suhu tinggi pada substrat polimer yang mudah meleleh.</p>
  </details>
  <details>
  <summary><h3>C. Pembersihan dan Aktivasi Permukaan (Plasma Cleaning)</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan keterbasahan plastik/kaca sebelum direkatkan atau dicat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur keberhasilan aktivasi dari penurunan sudut kontak air.</p>
  <h4>Poin bahasan</h4>
  <p>Plasma oksigen atau udara memutus kontaminan hidrokarbon tipis dan membentuk gugus polar hidrofilik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contact angle ($\theta$): sudut tetesan air di permukaan (makin kecil makin hidrofilik/mudah menempel) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur sudut kontak awal. 2) Beri paparan plasma singkat 30–120 detik. 3) Ukur ulang segera [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan PTFE/polimer memiliki sudut kontak $85^\circ$ sebelum plasma, lalu turun ke $25^\circ$ setelah 60 detik plasma oksigen [S2]. Latihan: apakah penurunan sudut kontak menandakan permukaan makin mudah dibasahi air atau makin menolak air (jawaban: makin mudah dibasahi / hidrofilik).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek penuaan (hydrophobic recovery) membuat permukaan harus segera diproses.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi cepat di lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu 1 minggu setelah plasma cleaning baru mengoleskan lem.</p>
  </details>
  <details>
  <summary><h3>D. Nitriding dan Modifikasi Permukaan Logam Ringan</h3></summary>
  <p><strong>Catatan:</strong> Gambaran ringkas pengerasan permukaan baja memakai plasma nitrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan kontrol lokal dan ramah lingkungan dibanding gas konvensional.</p>
  <h4>Poin bahasan</h4>
  <p>Ion nitrogen aktif berdifusi pada suhu 400–550 °C membentuk lapisan nitrid keras tahan aus [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Case depth: kedalaman lapisan permukaan yang termodifikasi ($\mu$m) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bersihkan permukaan dari oksida dengan sputtering awal argon. 2) Alirkan N₂/H₂ pada suhu terkontrol [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perlakuan plasma 4 jam menghasilkan kedalaman lapisan keras ~40 μm dengan laju rata-rata 10 μm/jam [S2]. Latihan: perkirakan waktu kasar untuk 60 μm jika laju linier sama (jawaban: 6 jam — catatan: difusi nyata mengikuti akar waktu $\sqrt{t}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail metalurgi perlakuan panas ada di Bidang 02.</p>
  <h4>Keterkaitan</h4>
  <p>Wawasan lintas disiplin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laju difusi selalu linier tanpa memperhitungkan perlambatan akar waktu.</p>
  </details>
  <details>
  <summary><h3>E. Kendali Keseragaman dan Pengulangan Proses</h3></summary>
  <p><strong>Catatan:</strong> Mengapa hasil di tepi wafer sering berbeda dari bagian tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase ketidakseragaman (non-uniformity) dari 5 titik ukur.</p>
  <h4>Poin bahasan</h4>
  <p>Ukur di titik tengah dan 4 tepi; variasi dipicu distribusi gas, profil medan listrik, dan suhu dinding [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NU = \frac{\max - \min}{2 \cdot \bar{x}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur ketebalan di 5–9 titik. 2) Hitung rata-rata, maks, min, dan $NU$. 3) Perbaiki aliran gas/jarak elektroda bila $NU &gt; 5\%$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 titik laju etsa memberi 104, 100, 99, 98, 99 nm/mnt ($\bar{x}=100$, maks=104, min=98) → $NU = (104-98)/200 = 3{,}0\%$ [S1]. Latihan: hitung $NU$ bila maks=110, min=90, rata-rata=100 (jawaban: $10\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke diagnosis Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur 1 titik tengah sampel lalu menyatakan seluruh luas merata.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Diagnosis Dasar Plasma — Probe Langmuir</h2></summary>
<p><strong>Catatan:</strong> Mengukur langsung kerapatan elektron, suhu elektron, dan potensial plasma dengan seutas kawat halus.</p>
  <details>
  <summary><h3>A. Prinsip Kerja dan Rangkaian Probe Langmuir</h3></summary>
  <p><strong>Catatan:</strong> Menyisipkan elektroda kawat kecil ke plasma dan menyapu tegangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar kurva karakteristik I–V probe dengan benar.</p>
  <h4>Poin bahasan</h4>
  <p>Ujung tungsten/platinum halus (diameter ~0,1–0,5 mm) berinsulasi keramik; tegangan disapu dari negatif dalam ke positif [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probe current $I(V_B) = I_e(V_B) - I_i(V_B)$ sebagai fungsi tegangan bias probe $V_B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sapu tegangan perlahan dari $-50$ V hingga $+30$ V. 2) Rekam arus kecil (μA–mA) secara akurat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bias sangat negatif ($-40$ V), seluruh elektron tertolak sehingga yang terukur hanya arus saturasi ion $I_{is}$ [S1]. Latihan: bagian kurva mana yang terjadi ketika $I_{\text{probe}} = 0$ (jawaban: tepat pada potensial mengambang $V_f$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi probe kecil agar tidak mengganggu plasma.</p>
  <h4>Keterkaitan</h4>
  <p>Inti Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan batang logam tebal yang menyedot habis elektron dan mengubah plasma.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Tiga Daerah Kurva I–V Probe</h3></summary>
  <p><strong>Catatan:</strong> Arus saturasi ion, daerah transisi eksponensial, dan saturasi elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan $V_f$, $V_p$, dan $I_{is}$ secara visual dari grafik.</p>
  <h4>Poin bahasan</h4>
  <p>Titik potong nol = $V_f$; lutut (knee) atas = potensial plasma $V_p$; daerah tengah eksponensial untuk menghitung $T_e$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_e = I_{es} \exp\left(\frac{e(V_B - V_p)}{k_B T_e}\right)$ untuk $V_B &lt; V_p$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan $I_{is}$ dari arus total untuk mendapat $I_e$. 2) Plot $\ln(I_e)$ terhadap $V_B$. 3) Ambil kemiringan garis lurus [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kemiringan plot $\ln(I_e)$ vs $V_B$ adalah $0{,}5\ \text{V}^{-1}$, maka $T_e = 1 / 0{,}5 = 2{,}0$ eV [S1]. Latihan: hitung $T_e$ bila kemiringan garis lurusnya $0{,}25\ \text{V}^{-1}$ (jawaban: $4{,}0$ eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Valid jika distribusi elektron mendekati Maxwellian.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kemiringan dari arus total tanpa mengurangkan arus ion dulu.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Kerapatan Elektron ($n_e$) dari Arus Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah arus terukur dalam mA menjadi jumlah elektron per $\text{cm}^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $n_e$ dari arus saturasi ion Bohm $I_{is}$ dan luas probe $A_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Arus Bohm: $I_{is} \approx 0{,}6\,e\,n_e\,A_p\,u_B$ [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_e = \frac{I_{is}}{0{,}6\,e\,A_p\,u_B}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung luas permukaan silinder ujung probe $A_p$. 2) Hitung $u_B$ dari $T_e$. 3) Substitusi $I_{is}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $I_{is} = 0{,}1$ mA ($10^{-4}$ A), $A_p = 10^{-5}\ \text{m}^2$, $u_B = 2.690$ m/s → $n_e = 10^{-4} / (0{,}6 \times 1{,}602\times 10^{-19} \times 10^{-5} \times 2690) \approx 3{,}87 \times 10^{16}\ \text{m}^{-3} = 3{,}87 \times 10^{10}\ \text{cm}^{-3}$ [S1]. Latihan: jika $I_{is}$ naik $2\times$ pada $T_e$ sama, berapa $n_e$ barunya (jawaban: naik $2\times$, $\approx 7{,}74 \times 10^{10}\ \text{cm}^{-3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Periksa pula efek pelebaran sheath di sekitar probe silinder halus.</p>
  <h4>Keterkaitan</h4>
  <p>Pengukuran langsung parameter Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor luas silinder $2\pi r L$ dengan benar.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan Probe pada Plasma RF dan Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa probe DC biasa rusak dibaca di reaktor 13,56 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali perlunya filter kompensasi RF dan pembersihan ujung probe.</p>
  <h4>Poin bahasan</h4>
  <p>Osilasi potensial RF mendistorsi kurva I–V sehingga $T_e$ tampak terlalu tinggi; endapan isolator (deposition) menutupi ujung kawat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RF-compensated probe: probe yang diberi induktor/kapasitor penapis agar ujungnya ikut berosilasi sefase plasma [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang RF choke filter pada 13,56 MHz. 2) Beri bias negatif sesaat untuk membersihkan lapisan tipis (sputter cleaning) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa kompensasi RF, suhu elektron 3 eV sering terbaca palsu menjadi 8–10 eV [S1]. Latihan: sebutkan satu tanda visual bahwa ujung probe sudah tertutup lapisan isolator tipis (jawaban: arus probe mendadak anjlok drastis dan kurva mengalami histeresis).</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan rangkaian choke RF ada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap Bab 5 dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai probe DC mentah tanpa filter di dalam plasma RF berdaya tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Cepat: Double Probe dan Retarding Field Analyzer</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebutuhan referensi dinding ground besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui keunggulan double probe pada plasma melayang atau tanpa dinding logam.</p>
  <h4>Poin bahasan</h4>
  <p>Double probe terdiri dari dua kawat identik terisolasi yang hanya menarik arus maksimum sebatas arus ion (gangguan sangat kecil) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Symmetric double probe: kurva I–V berbentuk huruf S (tanh) simetris [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan double probe untuk plasma gas mulia kecil atau kaca tanpa elektroda referensi luas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus total ditarik double probe tidak pernah melampaui $I_{is}$ (mikro–miliampere) sehingga jauh lebih lembut bagi plasma kecil [S1]. Latihan: sebutkan satu keunggulan utama double probe terhadap single probe (jawaban: tidak membutuhkan elektroda ground referensi dan sangat minim mengganggu plasma).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi ke diagnosis non-kontak Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan satu ujung double probe langsung ke ground.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Diagnosis Non-Kontak — Spektroskopi Emisi Optik (OES)</h2></summary>
<p><strong>Catatan:</strong> Mengukur jenis atom, suhu, dan kestabilan proses hanya dari cahaya yang keluar lewat jendela.</p>
  <details>
  <summary><h3>A. Keunggulan OES: Tanpa Menyentuh Plasma</h3></summary>
  <p><strong>Catatan:</strong> Mengapa OES menjadi favorit lini industri semikonduktor dan lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan metode optik dibanding probe fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Nol gangguan ke plasma, tahan plasma sangat panas/korosif, pemantauan real-time lewat serat optik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OES (Optical Emission Spectroscopy): penguraian cahaya plasma berdasarkan panjang gelombang $\lambda$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Arahkan lensa serat optik tegak lurus jendela kuarsa. 2) Rekam spektrum 200–900 nm. 3) Cocokkan puncak ke database NIST [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: munculnya puncak kuat di 309 nm (OH) atau 337 nm ($\text{N}_2$) saat plasma argon menandakan kebocoran udara/uap air [S1]. Latihan: sebutkan satu batas OES dibanding probe Langmuir (jawaban: tidak langsung memberi nilai $n_e$ absolut tanpa model radiasi tambahan).</p>
  <h4>Batas Cakupan</h4>
  <p>Database transisi NIST tersedia terbuka daring.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan spektrometer melalui kaca plastik biasa lalu mencari garis UV 250 nm.</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi Spesies Gas dan Deteksi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Membaca sidik jari unsur dari garis emisi khas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan spektrum argon murni dari argon terkontaminasi nitrogen/oksigen.</p>
  <h4>Poin bahasan</h4>
  <p>Argon khas di 750–850 nm; oksigen atom di 777 nm; hidrogen $H_\alpha$ di 656,3 nm; nitrogen pita 337 nm [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spectral fingerprint: susunan garis unik yang hanya dimiliki satu jenis atom/molekul [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil spektrum latar (background) sebelum plasma menyala. 2) Kurangkan latar dari spektrum plasma. 3) Identifikasi 5 puncak tertinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat O-ring bocor kecil, rasio intensitas garis $I_{337}(\text{N}_2) / I_{750}(\text{Ar})$ melonjak lebih dari $5\times$ [S1]. Latihan: garis merah 656,3 nm adalah penanda unsur gas apa (jawaban: hidrogen, garis Balmer $H_\alpha$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran resolusi tinggi efek Zeeman/Stark di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi cepat pemeliharaan lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengurangan spektrum latar lampu ruangan.</p>
  </details>
  <details>
  <summary><h3>C. Endpoint Detection pada Etsa Plasma</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui detik tepat saat seluruh lapisan tipis selesai terhapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantau turun-naiknya intensitas satu garis produk reaksi secara real-time.</p>
  <h4>Poin bahasan</h4>
  <p>Begitu lapisan target habis, produk reaksi lenyap sehingga intensitas garis emisinya jatuh tajam → sinyal matikan mesin [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Endpoint trace: grafik intensitas satu panjang gelombang terhadap waktu selama etsa [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih garis emisi unik produk reaksi. 2) Rekam grafik tiap 0,2–1 detik. 3) Hentikan RF saat kurva jatuh mendatar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: intensitas CO/SiF stabil di 5.000 counts selama 3 menit lalu anjlok ke 800 counts di menit 3:15 → proses etsa dihentikan tepat waktu [S1]. Latihan: sebutkan kerugian jika etsa tidak dihentikan saat endpoint tercapai (jawaban: pengikisan berlebih / over-etching merusak lapisan di bawahnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelengkap langsung Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai industri nyata OES.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak waktu etsa tetap saja tanpa memantau perubahan intensitas.</p>
  </details>
  <details>
  <summary><h3>D. Actinometry Sederhana untuk Memantau Radikal</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan sinyal agar kebal terhadap perubahan daya atau jendela kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rasio intensitas gas reaktif terhadap sedikit gas mulia tracer (argon).</p>
  <h4>Poin bahasan</h4>
  <p>Jika jendela mulai berembun tipis, kedua garis turun bersama sehingga rasionya tetap mencerminkan perubahan kerapatan radikal [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{n_X}{n_{\text{Ar}}} \propto \frac{I_X}{I_{\text{Ar}}}$ (pada syarat energi eksitasi mirip) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambah 1–5% gas tracer argon. 2) Ukur $I_X$ dan $I_{750}(\text{Ar})$. 3) Pantau rasionya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: intensitas $I_X$ turun dari 1.000 ke 800 dan $I_{\text{Ar}}$ turun dari 500 ke 400 → rasio tetap $2{,}0$ (artinya jendela sedikit kotor, bukan radikalnya turun!) [S1]. Latihan: hitung rasio bila $I_X = 900$ dan $I_{\text{Ar}} = 300$ (jawaban: $3{,}0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat utama: kedua tingkat eksitasi harus mirip agar kurva sensitivitas serupa.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan akurasi OES [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai intensitas mentah absolut saat jendela pengamatan mulai tertutup lapisan tipis.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Singkat Interferometri Mikrowave</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kerapatan elektron rata-rata tanpa probe fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui prinsip pergeseran fasa gelombang mikro melewati plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang mikro berfrekuensi di atas $f_{pe}$ menembus plasma dan mengalami pergeseran fasa sebanding dengan kerapatan garis elektron $\int n_e\,dl$ [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta \phi \propto \frac{n_e \cdot L}{f}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $f_{\text{probe}} &gt; f_{pe}$ agar gelombang tidak dipantulkan. 2) Ukur beda fasa saat plasma nyala vs mati [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk plasma $n_e = 10^{11}\ \text{cm}^{-3}$ ($f_{pe} \approx 2{,}85$ GHz), pilih interferometri di 10–35 GHz agar tembus penuh [S1]. Latihan: apa yang terjadi jika frekuensi gelombang lebih rendah dari $f_{pe}$ (jawaban: gelombang terpantul / cutoff dan tidak menembus plasma).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi indeks bias plasma ada di Bab 4 buku [S1]/[S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap gelombang radio menembus semua kerapatan plasma.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Fotografi dan Dokumentasi Visual Plasma</h2></summary>
<p><strong>Catatan:</strong> Teknik sederhana memotret lucutan tanpa membuat sensor kamera rusak atau gambar overexposed.</p>
  <details>
  <summary><h3>A. Tantangan Utama Memotret Plasma</h3></summary>
  <p><strong>Catatan:</strong> Rentang kecerahan ekstrem antara filamen terang dan daerah gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur eksposur manual agar warna asli dan struktur lapisan terlihat jelas.</p>
  <h4>Poin bahasan</h4>
  <p>Mode auto kamera sering membakar terang pusat plasma menjadi putih polos; matikan flash dan kunci ISO rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dynamic range: rasio bagian paling terang ke paling gelap yang mampu direkam sensor kamera [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Matikan lampu lab (ruang gelap). 2) Gunakan tripod dan mode Manual (M). 3) Mulai dari ISO 100–200 dan kecepatan rana cepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: glow discharge redup butuh 1/15–1/4 detik, sedangkan busur arc sangat terang butuh 1/4000 detik + filter ND gelap [S1]. Latihan: mengapa flash kamera wajib dimatikan saat memotret plasma (jawaban: kilatan flash memantul di kaca jendela dan menenggelamkan cahaya plasma asli).</p>
  <h4>Batas Cakupan</h4>
  <p>Fotografi seni di luar cakupan fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang dokumentasi eksperimen Bab 1–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotret arc terang langsung tanpa filter gelap sehingga sensor jenuh putih.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Filter dan Pengurangan Cahaya Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sensor kamera saat merekam busur plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih filter ND (Neutral Density) atau kaca gelap untuk fotografi busur.</p>
  <h4>Poin bahasan</h4>
  <p>Filter ND menurunkan seluruh intensitas cahaya tanpa mengubah warna; jangan mengarahkan kamera tanpa filter ke arc berarus besar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ND8 = meredam 3 stop ($1/8$ cahaya masuk); ND1000 = 10 stop ($1/1000$ cahaya masuk) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang filter ND sesuai kecerahan. 2) Gunakan Live View (bukan jendela bidik optik langsung mata!) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memotret busur dengan ND8 memangkas cahaya masuk menjadi $12{,}5\%$ sehingga detail filamen biru tampak tegas [S1]. Latihan: berapa persen cahaya lolos pada filter ND16 (4 stop) (jawaban: $1/16 = 6{,}25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu utamakan keselamatan mata di atas kamera.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait ke Bab 4.D dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat busur lewat viewfinder optik DSLR secara langsung.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan Metadata Teknis pada Setiap Foto</h3></summary>
  <p><strong>Catatan:</strong> Mengubah foto indah menjadi data ilmiah yang dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan gas, tekanan, daya, jarak celah, dan parameter kamera.</p>
  <h4>Poin bahasan</h4>
  <p>Foto tanpa catatan tekanan dan arus tidak bisa diulang maupun dipakai memverifikasi perubahan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Photo log: catatan ringkas parameter fisik + eksposur untuk setiap bingkai [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat nama file sistematis (mis. `Ar_100mTorr_50W.jpg`). 2) Jaga posisi tripod tetap untuk perbandingan seri tekanan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan 4 foto argon pada 50, 100, 300, dan 800 mTorr dengan eksposur identik langsung memperlihatkan menyempitnya daerah gelap katoda [S1]. Latihan: sebutkan satu alasan menjaga eksposur tetap sama saat membandingkan seri tekanan (jawaban: agar perubahan kecerahan foto mencerminkan kondisi plasma asli, bukan koreksi kamera).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ketelitian eksperimen.</p>
  <h4>Keterkaitan</h4>
  <p>Pendukung laporan lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kamera mengubah ISO otomatis antar-foto seri perbandingan.</p>
  </details>
  <details>
  <summary><h3>D. High-Speed Video untuk Transisi dan Filamen DBD</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kejadian mikro–milidetik yang tak terlihat mata telanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kebutuhan frame rate (fps) terhadap durasi lucutan.</p>
  <h4>Poin bahasan</h4>
  <p>Mata manusia merata-rata puluhan ms; kamera 1.000–10.000 fps mulai membekukan osilasi busur dan gerak filamen [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frame interval $\Delta t = 1 / \text{fps}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung durasi kejadian fisik. 2) Pilih fps yang cukup untuk menangkap minimal 5–10 frame per siklus [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: video 1.000 fps memiliki jeda 1 ms antar-bingkai sehingga mampu memetakan perambatan busur berdurasi 10 ms [S2]. Latihan: berapa jeda waktu antar-frame pada kamera 5.000 fps (jawaban: 0,2 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Kamera ultra-high-speed (ICCD nanodetik) merupakan instrumen riset lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan ke Bab 5.E (DBD).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira video ponsel 30 fps sanggup membekukan kilatan DBD nanodetik.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Warna dan Profil Intensitas Sederhana dari Foto</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak ketebalan sheath dan keseragaman secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca grafik kecerahan piksel sepanjang garis tengah foto plasma.</p>
  <h4>Poin bahasan</h4>
  <p>Software pengolah citra gratis (seperti ImageJ) dapat mengukur tebal daerah gelap katoda dalam piksel lalu mengonversi ke mm lewat penggaris skala [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pixel calibration: faktor konversi mm/piksel dari foto penggaris di posisi yang sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Foto penggaris skala di bidang fokus. 2) Ambil profil garis intensitas. 3) Ukur lebar daerah gelap [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggaris 10 mm terukur 200 piksel ($0{,}05$ mm/px); lebar daerah gelap 90 piksel setara **4,5 mm** [S1]. Latihan: hitung lebar sebenarnya bila terukur 120 piksel pada skala sama (jawaban: 6,0 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mengandalkan kanal RGB kamera untuk suhu elektron kuantitatif (gunakan OES).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur panjang piksel tanpa kalibrasi skala.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Keselamatan Kerja Laboratorium Plasma</h2></summary>
<p><strong>Catatan:</strong> Prosedur perlindungan manusia dari empat bahaya utama: listrik, radiasi, gas, dan panas/vakum.</p>
  <details>
  <summary><h3>A. Bahaya Tegangan Tinggi DC, AC, dan RF</h3></summary>
  <p><strong>Catatan:</strong> Menjaga nol kecelakaan sengatan listrik mematikan di sekitar reaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip LOTO, grounding chassis, dan pemakaian satu tangan.</p>
  <h4>Poin bahasan</h4>
  <p>Arus AC 50/60 Hz sebesar 10–20 mA sudah berbahaya; kapasitor catu daya menyimpan muatan mematikan bahkan setelah sakelar dimatikan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Discharge stick (tongkat pentanah): alat berinsulasi untuk mengosongkan muatan kapasitor sisa sebelum disentuh [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Matikan sumber &amp; cabut steker. 2) Ground-kan kapasitor dengan discharge stick. 3) Verifikasi nol volt dengan voltmeter [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor 10 μF bermuatan 2.000 V menyimpan energi $E = \frac{1}{2} C V^2 = 0{,}5(10^{-5})(4\times 10^6) = 20$ J (sangat berbahaya!) [S1]. Latihan: hitung energi tersimpan bila $V$ naik ke 4.000 V (jawaban: 80 J, naik $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan standar sertifikasi kelistrikan resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib di semua eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka tutup catu daya segera setelah tombol mati ditekan.</p>
  </details>
  <details>
  <summary><h3>B. Perisai Radiasi RF, Mikrowave, dan Sinar UV</h3></summary>
  <p><strong>Catatan:</strong> Mencegah luka bakar RF, kerusakan mata UV, dan gangguan instrumen sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa sangkar Faraday logam dan kebocoran daya mikrowave.</p>
  <h4>Poin bahasan</h4>
  <p>Perisai logam memblokir emisi RF 13,56 MHz dan 2,45 GHz; kacamata polikarbonat memblokir UV-C dari jendela kuarsa [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RF leakage check: pemindaian celah pintu reaktor dengan alat ukur medan elektromagnetik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan pintu perisai logam rapat dan interlock aktif. 2) Gunakan kacamata UV di sekitar jendela kuarsa [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jendela kuarsa terbuka melepas UV-C tinggi sementara kacamata polikarbonat standar sudah meredam $&gt; 99\%$ UV [S1]. Latihan: sebutkan satu bahaya tersembunyi bila perisai logam RF dilepas (jawaban: luka bakar RF lokal dan gangguan elektronik sensitif di sekitar lab).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas paparan resmi mengacu regulasi otoritas setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan ke Bab 4.D dan 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintip plasma UV dari dekat lewat jendela kuarsa tanpa kacamata.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Implosi Ruang Vakum dan Tekanan Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan pecahan kaca dan penutup ruang saat vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali bahaya kaca datar biasa dan pentingnya perisai polikarbonat luar.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan atmosfer memberi gaya ~10 ton per meter persegi pada permukaan vakum; ruang kaca wajib diberi jaring/perisai pelindung luar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atmospheric force: $F = P_{\text{atm}} \cdot A \approx 101.325\,\text{N/m}^2 \cdot A$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung gaya atmosfer pada pelat/jendela. 2) Pasang pelindung luar anti-pecah di sekitar tabung kaca vakum [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jendela diameter 20 cm ($A = 0{,}0314\ \text{m}^2$) menanggung gaya $\approx 3.183$ N (~324 kgf!) [S1]. Latihan: hitung gaya pada jendela persegi $0{,}2 \times 0{,}2$ m (jawaban: $101.325 \times 0{,}04 = 4.053$ N ~413 kgf).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain mekanis flange CF/KF mengikuti katalog vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait ke Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan toples kaca tipis rumah tangga sebagai ruang vakum.</p>
  </details>
  <details>
  <summary><h3>D. Ventilasi, Gas Beracun, dan Manajemen Suhu Panas</h3></summary>
  <p><strong>Catatan:</strong> Melindungi paru-paru dan kulit dari asap, ozon, dan permukaan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan exhaust lokal serta prosedur darurat kebocoran gas.</p>
  <h4>Poin bahasan</h4>
  <p>Ozon dari DBD/arc, oksida nitrogen, dan uap logam panas; elektroda tetap panas beberapa menit setelah plasma padam [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cool-down period: waktu tunggu wajib sebelum membuka ruang panas atau menyentuh target [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan exhaust 5 menit sebelum mulai dan 5 menit setelah selesai. 2) Pakai sarung tangan tahan panas saat membongkar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah eksperimen arc 10 menit, elektroda tungsten tetap di atas 300 °C sehingga wajib menunggu dingin atau memakai penjepit [S1]. Latihan: sebutkan satu gas hasil lucutan udara yang berbau tajam dan mengiritasi paru-paru (jawaban: ozon / O₃).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup aspek K3 inti.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib pada Bab 2–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan kipas exhaust bersamaan dengan mematikan busur saat asap masih penuh.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pra-Operasi (5-Point Safety Gate)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi cepat 2 menit sebelum tombol HV/RF ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan disiplin aman bersama seluruh anggota tim lab.</p>
  <h4>Poin bahasan</h4>
  <p>1) Grounding &amp; interlock aktif? 2) Tekanan &amp; kebocoran lolos? 3) Exhaust menyala? 4) Kacamata/APD dipakai? 5) Teman jaga (buddy system) hadir? [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buddy system: larangan bekerja sendirian saat menguji tegangan tinggi mematikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda eksperimen jika salah satu dari 5 titik gagal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 pengecekan 30 detik menemukan kabel ground penutup logam terlepas → dipasang kembali sebelum menyalakan RF 500 W [S1]. Latihan: sebutkan alasan utama larangan eksperimen tegangan tinggi sendirian (jawaban: tidak ada orang yang dapat memutus daya darurat dan memanggil bantuan bila terjadi sengatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar wajib seluruh praktikum.</p>
  <h4>Kesalahan umum</h4>
  <p>Bekerja sendirian di lab malam hari saat menguji catu daya kV.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Perbandingan Lengkap Empat Jenis Plasma Lab</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks perbandingan glow, arc, RF (CCP/ICP), dan mikrowave.</p>
  <details>
  <summary><h3>A. Tabel Perbandingan Tekanan, Kerapatan, dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keempat rezim secara numerik berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan parameter khas tiap jenis plasma pada satu peta perbandingan.</p>
  <h4>Poin bahasan</h4>
  <p>Glow DC ($0{,}01$–$10$ Torr, $n_e\sim 10^9$–$10^{11}\ \text{cm}^{-3}$, non-LTE); Arc (~1 atm, $10^{16}$–$10^{18}$, LTE); RF ICP ($1$–$50$ mTorr, $10^{11}$–$10^{12}$, non-LTE); Mikrowave ECR ($&lt; 10$ mTorr, $10^{11}$–$10^{12}$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Comparison matrix: alat cepat memilih jenis sumber untuk eksperimen baru [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kebutuhan suhu gas ($T_g$ dingin vs panas). 2) Cek kebutuhan kerapatan $n_e$. 3) Cek ketersediaan pompa vakum [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk melapisi plastik sensitif panas ($T_g &lt; 100\ ^\circ$C), arc otomatis tercoret dan glow/RF/DBD terpilih [S1]. Latihan: jenis mana memiliki kerapatan elektron tertinggi (jawaban: arc discharge).</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang dapat beririsan pada variasi pulsa.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 3–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arc untuk eksperimen etsa permukaan polimer tipis.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Peralatan, Perawatan, dan Kerumitan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menilai trade-off anggaran lab pendidikan vs riset lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sumber paling terjangkau (glow/DBD) terhadap paling kompleks (ICP/ECR).</p>
  <h4>Poin bahasan</h4>
  <p>Glow DC &amp; DBD murah (tidak perlu matching network mahal); RF CCP/ICP butuh generator + matching box + pompa vakum baik; ECR butuh magnet kuat [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost-complexity ladder: urutan naik biaya dan keahlian operasi sumber plasma [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai lab pengajaran dari glow DC atau DBD udara sebelum berinvestasi ke RF ICP [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lab dasar dengan anggaran terbatas dapat membangun modul glow DC + jendela kaca + multimeter jauh di bawah harga 1 sistem ICP lengkap [S1]. Latihan: komponen mahal apa yang wajib ada pada plasma RF tetapi tidak dibutuhkan pada glow DC (jawaban: RF matching network dan generator 13,56 MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi biaya kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan perancangan lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli reaktor ICP tanpa anggaran pelatihan teknisi dan pompa cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Kecocokan Aplikasi: Bersih, Etsa, Deposisi, Pemanas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan satu aplikasi ke sumber plasma paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kandidat terbaik untuk 4 kebutuhan lab nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanas ekstrem → Arc; Demonstrasi/sputtering dasar → Glow DC; Etsa semikonduktor/wafer → RF ICP/CCP; Sterilisasi plastik kontinu → DBD atmosfer [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Application fit: kesesuaian sifat fisika plasma terhadap sasaran material [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan sifat benda kerja (konduktif vs isolator, tahan panas vs tidak). 2) Pilih sumber paling pas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wafer kaca isolator membutuhkan RF/DBD karena DC tidak bisa menembus isolator secara kontinu [S1]. Latihan: sumber mana paling tepat untuk melebur sampel logam kecil di atmosfer (jawaban: arc discharge).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian pulsa DC ada pada industri lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai glow DC kontinu untuk sampel kaca tanpa konduktor.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kemudahan Diagnosis dan Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Sumber mana yang paling mudah diukur pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai tingkat gangguan RF dan panas ekstrem terhadap probe dan OES.</p>
  <h4>Poin bahasan</h4>
  <p>Glow DC paling ramah bagi probe Langmuir pemula; Arc terlalu panas bagi kawat probe (gunakan OES!); RF butuh filter kompensasi; DBD terlalu sempit untuk probe fisik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostic accessibility: kemudahan mengambil data tanpa merusak alat ukur [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai Langmuir untuk glow DC/ICP terkompensasi. 2) Wajib pakai OES untuk arc dan DBD [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan kawat tungsten halus ke pusat arc 10.000 K akan langsung melelehkan ujung probe [S1]. Latihan: metode diagnosis utama mana yang paling aman untuk plasma busur (jawaban: spektroskopi emisi optik / OES).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu rencana praktikum.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan probe Langmuir DC biasa ke dalam nyala obor arc.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pohon Keputusan Memilih Sumber Plasma Lab</h3></summary>
  <p><strong>Catatan:</strong> Alur empat pertanyaan untuk menentukan jenis reaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan penyaringan cepat dari kebutuhan sampel ke jenis sumber.</p>
  <h4>Poin bahasan</h4>
  <p>1) Butuh panas ekstrem? → Arc. 2) Tanpa vakum? → DBD atmosfer. 3) Sampel isolator/kerapatan tinggi? → RF/Mikrowave. 4) Selain itu → Glow DC [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Source selection tree: panduan ringkas perencanaan eksperimen [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti keempat pertanyaan sebelum membeli komponen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen modifikasi film plastik di udara ruang → langkah 2 langsung memilih DBD atmosfer [S2]. Latihan: bila sampel logam tahan vakum dan ingin belajar kurva Paschen serta probe Langmuir dasar, mana pilihan terbaik (jawaban: glow discharge DC).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 2–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih reaktor canggih hanya karena tren riset.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Desain Eksperimen Praktikum Plasma Dasar</h2></summary>
<p><strong>Catatan:</strong> Tiga rancangan praktikum terstruktur bagi mahasiswa maupun penghobi riset berkeamanan tinggi.</p>
  <details>
  <summary><h3>A. Praktikum 1: Mengukur Kurva Paschen pada Tabung Udara/Argon</h3></summary>
  <p><strong>Catatan:</strong> Mengamati sendiri titik minimum tegangan breakdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil 8 titik tekanan dan memplot $V_B$ terhadap $p \cdot d$.</p>
  <h4>Poin bahasan</h4>
  <p>Peralatan: tabung kaca berperisai, pompa kasar, manometer, catu daya DC ber-ballast [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paschen curve plot: grafik log-log atau semi-log $V_B$ vs $pd$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan jarak $d$. 2) Atur tekanan bertahap. 3) Naikkan tegangan pelan hingga nyala dan catat $V_B$. 4) Ulangi 3 kali per titik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $d = 2$ cm, titik minimum muncul di sekitar $p = 0{,}28$ Torr untuk udara dengan $V_B \approx 330$ V [S1]. Latihan: mengapa eksperimen diulang 3 kali di tiap tekanan (jawaban: mengurangi variasi statistik waktu tunda breakdown).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib mematuhi checklist keselamatan Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan sangat cepat hingga melewati titik breakdown aktual.</p>
  </details>
  <details>
  <summary><h3>B. Praktikum 2: Pengukuran $T_e$ dan $n_e$ dengan Probe Langmuir</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data sapuan arus–tegangan menjadi dua parameter utama plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kurva I–V, menentukan $V_f$, $V_p$, $T_e$, dan $n_e$ pada glow argon.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan data 15–20 titik tegangan di sekitar daerah transisi eksponensial [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semi-log fit: regresi garis lurus $\ln(I_e)$ terhadap $V_B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat $I_{is}$ di bias negatif dalam. 2) Kurangkan dari $I$ total. 3) Hitung $T_e$ dari kebalikan kemiringan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih $\ln(I_e)$ naik $1{,}0$ saat $V_B$ naik $2{,}5$ V → $T_e = 2{,}5$ eV [S1]. Latihan: berapa $T_e$ jika $\ln(I_e)$ naik $2{,}0$ saat $V_B$ naik $4{,}0$ V (jawaban: $2{,}0$ eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Kunci keselamatan: gunakan resistor pembatas pada rangkaian probe.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengoreksi arus saturasi ion sebelum mengambil logaritma.</p>
  </details>
  <details>
  <summary><h3>C. Praktikum 3: Spektroskopi OES dan Deteksi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan spektrum argon murni dengan sedikit udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi munculnya garis nitrogen 337 nm sebagai indikator kebocoran.</p>
  <h4>Poin bahasan</h4>
  <p>Sengaja buka katup jarum udara sangat sedikit untuk melihat perubahan warna ungu → merah muda [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Purity monitoring: perbandingan rasio puncak kontaminan terhadap gas utama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekam spektrum argon bersih. 2) Tambah 1% udara. 3) Rekam ulang dan hitung rasio $I_{337}/I_{750}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rasio naik dari 0,02 (bersih) menjadi 0,45 (bocor 1% udara) — naik $&gt; 22\times$ lipat [S1]. Latihan: sebutkan warna visual yang bergeser ketika nitrogen mulai mendominasi plasma argon (jawaban: dari ungu-kebiruan menjadi merah muda/violet kemerahan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan jendela kuarsa bila mengamati UV dekat 300–350 nm.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh perubahan warna disebabkan perubahan suhu gas.</p>
  </details>
  <details>
  <summary><h3>D. Praktikum Tambahan: Aktivasi Permukaan Plastik (DBD/Glow)</h3></summary>
  <p><strong>Catatan:</strong> Melihat bukti nyata plasma mengubah sifat permukaan benda padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur sudut kontak tetesan air sebelum dan sesudah perlakuan.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel: keping polietilen/akrilik bersih; ukur foto tetesan air samping memakai ImageJ [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Wettability gain = $\theta_{\text{awal}} - \theta_{\text{akhir}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Foto tetesan air awal. 2) Beri paparan plasma 60 detik. 3) Foto tetesan baru dan bandingkan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut kontak turun dari $82^\circ$ ke $30^\circ$ → peningkatan keterbasahan $52^\circ$ [S2]. Latihan: jika tetesan air melebar hampir rata di permukaan ($&lt; 15^\circ$), apakah energi permukaan naik atau turun (jawaban: naik / makin hidrofilik).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika ke aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh permukaan yang baru selesai diolah dengan jari berminyak sebelum ditetesi air.</p>
  </details>
  <details>
  <summary><h3>E. Format Laporan Singkat dan Analisis Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menulis laporan eksperimen plasma yang jujur terhadap ralat alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan parameter operasi, ketidakpastian ukur, dan perbandingan teori.</p>
  <h4>Poin bahasan</h4>
  <p>Ralat pembacaan tekanan, offset multimeter, noise sinyal, dan deviasi dari model ideal [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Error bar: rentang ketidakpastian ukur pada setiap titik grafik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Laporkan nilai ± ralat. 2) Diskusikan sumber selisih terhadap literatur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran $T_e = 2{,}8 \pm 0{,}3$ eV (ralat ~11%) dinilai wajar bagi probe Langmuir dasar [S1]. Latihan: sebutkan satu sumber ralat terbesar pada pembacaan kurva Paschen di lab sederhana (jawaban: ketidakstabilan pembacaan tekanan atau kontaminasi permukaan katoda).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Kualitas ilmiah laporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka $T_e = 2{,}81739$ eV tanpa menyertakan batas ketidakpastian.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Troubleshooting Praktis Plasma Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Daftar pencarian cepat gejala umum di ruang reaksi menuju penyebab dan perbaikan pertama.</p>
  <details>
  <summary><h3>A. Plasma Gagal Menyala Meski Tegangan Sudah Naik</h3></summary>
  <p><strong>Catatan:</strong> Tiga pengecekan tercepat: Paschen, kontak listrik, dan interlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah breakdown gagal dalam urutan logis.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan terlalu rendah/tinggi di luar minimum Paschen, kabel HV putus, katoda tertutup isolator, atau interlock pintu belum rapat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Open-circuit vs pressure fault: membedakan masalah kabel dari masalah tekanan gas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek pembacaan tekanan. 2) Cek posisi $p \cdot d$ di kurva Paschen. 3) Cek tegangan terminal dan arus bocor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan 0,001 Torr pada celah 1 cm memberi $pd = 0{,}001$ Torr·cm (terlalu kiri!) → naikkan argon ke 0,3 Torr langsung menyala [S1]. Latihan: sebutkan satu alasan plasma gagal menyala jika tekanan terlalu tinggi (1 atm) pada sumber 1 kV (jawaban: butuh tegangan puluhan kV atau celah mikro agar medan cukup kuat).</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu matikan daya sebelum memeriksa kabel.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan tegangan tinggi sampai merusak insulator.</p>
  </details>
  <details>
  <summary><h3>B. Plasma Berkedip, Tidak Stabil, atau Berpindah ke Arc</h3></summary>
  <p><strong>Catatan:</strong> Menangani ketidakstabilan arus dan lonjakan panas lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi ballast resistor, aliran gas, dan titik kotor katoda.</p>
  <h4>Poin bahasan</h4>
  <p>Ballast terlalu kecil, gas berfluktuasi, ada sudut tajam/debu di katoda yang memicu hotspot emisi medan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Glow-to-arc instability: lonjakan arus tak terkendali akibat pemanasan titik lokal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan daya sementara. 2) Cek kebesaran ballast. 3) Bersihkan sudut tajam dan debu di permukaan katoda [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti ballast dari $2\ \text{k}\Omega$ ke $10\ \text{k}\Omega$ menghilangkan kedipan dan menjaga arus stabil 50 mA [S1]. Latihan: mengapa debu/serpihan tajam di katoda memicu percikan lokal (jawaban: memperkuat medan listrik lokal sehingga breakdown terjadi lebih dulu di titik itu).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan ke Bab 2.D dan 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keselamatan alat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan plasma berkedip liar sambil tetap merekam data.</p>
  </details>
  <details>
  <summary><h3>C. Warna Plasma Berubah Aneh atau Tampak Pucat</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kebocoran udara dan pengotor organik di ruang vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kontaminasi oksigen/nitrogen/air dari masalah catu daya.</p>
  <h4>Poin bahasan</h4>
  <p>Argon berubah merah muda = bocor N₂/udara; tampak pucat kehijauan/biru asing = uap oli pompa atau residu organik dinding [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Outgassing contamination: pelepasan uap air/minyak yang menempel di dinding ruang saat dipanaskan plasma [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan rate-of-rise test (Bab 7.C). 2) Rekam spektrum OES (Bab 10.B). 3) Bersihkan dinding dengan alkohol isopropil &amp; keringkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis $309$ nm (OH) yang kuat membuktikan ruang masih menyimpan kelembapan → lakukan pemanasan ringan (bake-out) dan pemompaan lebih lama [S1]. Latihan: jika warna argon kembali ungu cerah setelah mengencangkan klem flange, apa akar masalah sebelumnya (jawaban: kebocoran udara lewat seal flange).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi Bab 7 dan 10.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnosis cepat lab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah daya RF untuk 'memperbaiki' warna plasma yang bocor udara.</p>
  </details>
  <details>
  <summary><h3>D. Daya Pantul RF Tinggi di Matching Network</h3></summary>
  <p><strong>Catatan:</strong> Menjaga generator RF tidak trip atau rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan posisi kapasitor load dan tune secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi awal salah, perubahan tekanan/aliran gas, kabel koaksial longgar, atau plasma tiba-tiba padam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Impedance mismatch: ketidaksesuaian impedansi beban terhadap $50\ \Omega$ generator [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan daya ke level penyalaan rendah. 2) Setel tune dan load bergantian hingga $P_r &lt; 2\%\ P_f$. 3) Baru naikkan daya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P_r$ turun dari 40 W ke 2 W pada $P_f = 200$ W (dari 20% menjadi 1%) setelah penyetelan kapasitor [S1]. Latihan: berapa efisiensi transfer daya ke sistem pada $P_r = 1\%$ (jawaban: $99\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan langsung ke Bab 5.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerusakan generator.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan auto-matcher berburu tanpa memeriksa apakah gas sudah masuk.</p>
  </details>
  <details>
  <summary><h3>E. Sinyal Probe Langmuir Berisik atau Melayang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan data I–V dapat dipercaya secara ilmiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi gangguan RF, kontak ground loop, dan kotoran isolator.</p>
  <h4>Poin bahasan</h4>
  <p>Pelapisan ujung probe, kabel terlalu panjang tanpa perisai, atau pergeseran daya plasma selama sapuan lambat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hysteresis loop: perbedaan kurva saat tegangan disapu naik vs disapu turun akibat lapisan tipis di probe [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan kurva sapu naik dan turun. 2) Bersihkan ujung probe bila berhisteresis. 3) Perpendek kabel dan periksa filter RF [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva naik dan turun yang terpisah &gt; 2 V menandakan permukaan probe kotor sehingga wajib dibersihkan sebelum mengambil data [S1]. Latihan: sebutkan satu cara membersihkan tipis ujung kawat tungsten tanpa membongkar ruang vakum (jawaban: memberi bias ion bombardment negatif singkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata kurva berhisteresis parah tanpa membersihkan probe.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Glosarium Ringkas dan Rumus Inti Buku 30</h2></summary>
<p><strong>Catatan:</strong> Kumpulan rumus cepat dan kosakata bilingual fisika plasma laboratorium.</p>
  <details>
  <summary><h3>A. Ringkasan Rumus Hitung Cepat</h3></summary>
  <p><strong>Catatan:</strong> Satu halaman untuk $\lambda_D$, $f_{pe}$, $u_B$, Paschen, $n_e$, $\tau_{\text{res}}$, dan $NU$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan satuan SI/eV/Torr selalu tepat.</p>
  <h4>Poin bahasan</h4>
  <p>$\lambda_D$, $f_{pe}$, $\omega_{ce}$, $n_g$, $\lambda_m$, $u_B$, $V_p - V_f$, Child–Langmuir, $I_{is}$, $E = hc/\lambda$, dan $NU$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Unit alert: $T_e$ dalam eV untuk rumus praktis ($1\text{ eV} \approx 11.605$ K); $1\text{ Torr} = 133{,}32$ Pa [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah $n_e$ dalam $\text{cm}^{-3}$ atau $\text{m}^{-3}$ sebelum substitusi. 2) Cek orde hasil [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n_e = 10^{10}\ \text{cm}^{-3}$, $f_{pe} \approx 900$ MHz [S2]. Latihan: konversi $10^{10}\ \text{cm}^{-3}$ ke $\text{m}^{-3}$ (jawaban: $10^{16}\ \text{m}^{-3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus referensi cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Pegangan seluruh Bab 1–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $n_e$ satuan $\text{m}^{-3}$ ke rumus yang meminta $\text{cm}^{-3}$.</p>
  </details>
  <details>
  <summary><h3>B. Padanan Istilah Plasma Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa Indonesia dan Inggris jurnal/katalog alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami istilah teknis baku internasional.</p>
  <h4>Poin bahasan</h4>
  <p>Glow discharge, arc discharge, breakdown, cathode fall, negative glow, positive column, sheath, presheath, Bohm velocity, CCP/ICP, DBD, ECR, OES, actinometry, sputtering, RIE, PECVD [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standard terminology: menghindari salah tafsir saat membaca buku teks dan datasheet [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan istilah asli Inggris bila lebih lazim dalam literatur lab [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membedakan plasma non-termal (glow/DBD) dari plasma termal LTE (arc) [S2]. Latihan: apa padanan Inggris untuk 'lapisan muatan ruang di tepi dinding' (jawaban: plasma sheath).</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi Bab 1–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menggunakan istilah sputtering untuk etsa kimia murni.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Fisika Penting untuk Hitungan Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun konstanta dasar agar tidak salah pangkat sepuluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan nilai eksak konsisten sepanjang perhitungan.</p>
  <h4>Poin bahasan</h4>
  <p>$e = 1{,}602\times 10^{-19}$ C, $m_e = 9{,}109\times 10^{-31}$ kg, $k_B = 1{,}381\times 10^{-23}$ J/K, $\varepsilon_0 = 8{,}854\times 10^{-12}$ F/m, $1\text{ u} = 1{,}661\times 10^{-27}$ kg [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SI baseline: hindari mencampur konstanta Gaussian cgs dengan rumus SI [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa konsistensi sistem satuan sebelum mengevaluasi akar kuadrat [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa ion argon ($40$ u) $= 40 \times 1{,}661\times 10^{-27} = 6{,}644\times 10^{-26}$ kg [S1]. Latihan: hitung massa ion nitrogen atom ($14$ u) dalam kg (jawaban: $\approx 2{,}325\times 10^{-26}$ kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu nilai CODATA baku.</p>
  <h4>Keterkaitan</h4>
  <p>Pendukung latihan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur $m_e$ dalam gram dengan $e$ dalam coulomb.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Cepat: Buku 30 vs Buku 31</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan estafet bersih di dalam rumpun Fisika Plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui perpindahan skala dari tabung kaca ke bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 30: plasma lab, catu daya, vakum, pemrosesan, probe, OES; Buku 31: keseimbangan hidrostatik matahari, tekanan gas vs gravitasi, sintesis rumpun Plasma [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scale transition: dari cm tanpa gravitasi (lab) ke jutaan km dikuasai gravitasi (bintang) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konsep dasar $T, n, \lambda_D$ dari Buku 30 saat membaca studi matahari di Buku 31 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Buku 30 gaya gravitasi diabaikan penuh; di Buku 31 gravitasi adalah gaya penahan utama [S2]. Latihan: di buku mana keseimbangan tekanan gas vs gravitasi matahari dibahas (jawaban: Buku 31).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kerapian seri.</p>
  <h4>Keterkaitan</h4>
  <p>Estafet langsung ke Buku 31.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hukum gravitasi penting dalam desain tabung glow 10 cm.</p>
  </details>
  <details>
  <summary><h3>E. Tujuh Prinsip Aman dan Cerdas di Lab Plasma</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan sikap kerja peneliti plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga keselamatan dan mutu data di setiap sesi lab.</p>
  <h4>Poin bahasan</h4>
  <p>1) Cek ground &amp; interlock; 2) Gunakan ballast/matching; 3) Ukur base pressure &amp; leak; 4) Verifikasi $p\cdot d$; 5) Jangan percaya data sebelum cek ralat; 6) Gunakan OES untuk plasma panas; 7) Dokumentasikan setiap foto dan parameter [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lab ethos: keselamatan lebih dulu, baru akurasi data [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan tujuh prinsip ini di dekat panel daya reaktor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: disiplin mencatat parameter di setiap foto menghemat berjam-jam pengulangan eksperimen [S1]. Latihan: prinsip mana yang wajib dilakukan sebelum menyentuh kapasitor catu daya DC yang baru dimatikan (jawaban: discharge/grounding dan verifikasi nol volt).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati daftar cek karena eksperimen dianggap 'sudah biasa'.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Latihan Integratif Fisika Plasma Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Lima soal terhitung untuk menguji pemahaman lintas bab dari Debye hingga etsa.</p>
  <details>
  <summary><h3>A. Latihan 1: Panjang Debye dan Frekuensi Plasma</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah suatu gas terionisasi memenuhi syarat plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\lambda_D$ dan $f_{pe}$ dari $T_e$ dan $n_e$.</p>
  <h4>Poin bahasan</h4>
  <p>Plasma ICP: $n_e = 10^{11}\ \text{cm}^{-3}$, $T_e = 4$ eV, ukuran ruang $L = 20$ cm [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_D \approx 743\sqrt{T_e(\text{eV})/n_e(\text{cm}^{-3})}$ cm; $f_{pe} \approx 9000\sqrt{n_e}$ Hz [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai numerik lalu bandingkan $\lambda_D$ terhadap $L$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda_D \approx 743\sqrt{4\times 10^{-11}} \approx 0{,}0047\text{ cm} = 0{,}047$ mm ($\ll 200$ mm, sah plasma!). Latihan: hitung $f_{pe}$ dalam GHz (jawaban: $9000\sqrt{10^{11}} \approx 2{,}85\times 10^9$ Hz $\approx 2{,}85$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Bab 1.A dan 5.A.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penentuan rezim.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat sebelum mengalikan 7.430.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Tegangan Nyala Tabung Glow dengan Ballast</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus kerja dan daya resistor pembatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin resistor aman terhadap panas disipasi.</p>
  <h4>Poin bahasan</h4>
  <p>Catu daya 1.200 V DC, $V_{\text{plasma}} = 350$ V, $R_b = 17\ \text{k}\Omega$ [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I = (V_{\text{sumber}} - V_{\text{plasma}}) / R_b$; $P = I^2 R_b$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $I$ (mA) lalu hitung daya disipasi $P$ (W) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $I = (1200-350)/17.000 = 0{,}05$ A = 50 mA. Latihan: hitung daya panas di resistor ballast (jawaban: $0{,}05^2 \times 17.000 = 42{,}5$ W → pilih resistor min 100 W).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Desain rangkaian aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $V_{\text{sumber}}^2/R_b$ tanpa mengurangkan $V_{\text{plasma}}$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Kecepatan Bohm dan Potensial Mengambang</h3></summary>
  <p><strong>Catatan:</strong> Menaksir energi ion minimum di dinding isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $u_B$ dan $V_p - V_f$ untuk plasma argon.</p>
  <h4>Poin bahasan</h4>
  <p>Argon ($M_i = 6{,}64\times 10^{-26}$ kg), $T_e = 5$ eV [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$u_B = \sqrt{k_B T_e/M_i}$; $V_p - V_f \approx 4{,}7\,T_e(\text{eV})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah eV ke joule untuk $u_B$; langsung kalikan 4,7 untuk $V_p - V_f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $V_p - V_f \approx 4{,}7 \times 5 = 23{,}5$ V. Latihan: hitung $u_B$ (jawaban: $\sqrt{8{,}01\times 10^{-19} / 6{,}64\times 10^{-26}} \approx 3.473$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Bab 6.A–B.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar interaksi permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $T_e$ dalam eV langsung di dalam akar tanpa mengonversi ke joule.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Waktu Tinggal Gas dan Rate-of-Rise</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kualitas ruang vakum dan kecepatan pembaruan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\tau_{\text{res}}$ dan laju bocor $q_L$.</p>
  <h4>Poin bahasan</h4>
  <p>$V = 15$ L, $P = 0{,}2$ Torr, $Q = 30$ sccm ($\approx 0{,}38$ Torr·L/s); uji bocor: $\Delta P = 0{,}01$ Torr dalam 50 s [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_{\text{res}} = PV/Q$; $q_L = V\Delta P/\Delta t$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kedua besaran dengan satuan Torr·L dan detik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\tau_{\text{res}} = (0{,}2 \times 15)/0{,}38 \approx 7{,}9$ detik. Latihan: hitung laju bocor $q_L$ (jawaban: $15 \times 0{,}01 / 50 = 0{,}003$ Torr·L/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Bab 7.B–C.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan vakum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan mTorr dan Torr bersamaan tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Laju Etsa dan Selektivitas RIE</h3></summary>
  <p><strong>Catatan:</strong> Menilai mutu proses ukir semikonduktor dari data tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $ER$ target, $ER$ masker, dan rasio selektivitas.</p>
  <h4>Poin bahasan</h4>
  <p>Target terkikis 750 nm dalam 5 menit; masker terkikis 25 nm dalam waktu yang sama [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S = ER_{\text{target}} / ER_{\text{mask}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua laju lalu bagi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $ER_{\text{target}} = 750/5 = 150$ nm/mnt; $ER_{\text{mask}} = 25/5 = 5$ nm/mnt. Latihan: hitung rasio selektivitas $S$ (jawaban: $150/5 = 30:1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi nilai terbalik sehingga selektivitas tampak &lt; 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Tren Riset Modern dan Transisi ke Buku 31</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 30 dengan pandangan ke teknologi plasma terkini dan estafet menuju Matahari.</p>
  <details>
  <summary><h3>A. Plasma Medis dan Sterilisasi Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan radikal aktif plasma atmosfer dingin untuk kesehatan dan pangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali peran spesies reaktif oksigen dan nitrogen (RONS) tanpa membakar jaringan.</p>
  <h4>Poin bahasan</h4>
  <p>Plasma jet dingin atmosfer (helium/argon + sedikit udara) membunuh bakteri dan mempercepat penyembuhan luka [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold atmospheric plasma (CAP): jet DBD non-termal pada $T_g &lt; 40\ ^\circ$C [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga jarak nozzle aman. 2) Pastikan arus bocor listrik di bawah batas aman medis [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sterilisasi permukaan alat plastik sensitif panas memakai CAP selama 60 detik tanpa merusak bentuknya [S2]. Latihan: mengapa plasma termal (arc) tidak bisa dipakai langsung untuk sterilisasi kulit manusia (jawaban: suhu gas ribuan kelvin akan membakar jaringan secara fatal).</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek uji klinis berada di Bidang 05.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi modern [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plasma medis sama dengan pemotong plasma bengkel.</p>
  </details>
  <details>
  <summary><h3>B. Propulsi Plasma untuk Wahana Antariksa (Hall Thruster)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ion dipercepat sebagai pendorong ber-efisiensi sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa dorongan kecil ion sangat berguna di ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Hall thruster mengionisasi gas xenon/kripton dan mempercepat ion hingga puluhan km/s (gaya dorong mN namun berjalan berbulan-bulan) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Specific impulse ($I_{sp}$): ukuran efisiensi bahan bakar propulsi ($I_{sp}$ listrik bisa 1.500–3.000 s vs roket kimia ~300–450 s) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kebutuhan dorong kecil kontinu di orbit. 2) Pakai sumber daya panel surya untuk catu daya thruster [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: thruster berdaya 1,5 kW menghasilkan gaya ~90 mN selama ribuan jam untuk menggeser orbit satelit [S2]. Latihan: sebutkan alasan Hall thruster tidak dipakai untuk meluncur dari permukaan Bumi (jawaban: gaya dorongnya jauh lebih kecil daripada berat roket di gravitasi Bumi).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain satelit detail di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi antariksa [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan thruster ion kecil dengan mesin roket peluncur.</p>
  </details>
  <details>
  <summary><h3>C. Reaktor Plasma untuk Lingkungan dan Energi Hijau</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan polutan gas dan mendukung sintesis bahan bakar sintetis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui potensi DBD/microwave untuk merombak $\text{CO}_2$ atau VOC.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron panas mengaktifkan molekul stabil seperti $\text{CO}_2$ dan $\text{CH}_4$ pada suhu ruang tanpa memanaskan seluruh volume gas [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy efficiency: mol produk aktif per kWh energi listrik masuk [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur laju alir gas dan daya masuk. 2) Bandingkan energi per mol terhadap proses katalitik termal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plasma memecah uap pelarut organik (VOC) beracun menjadi $\text{CO}_2$ dan air pada aliran udara suhu ruang [S2]. Latihan: sebutkan satu keunggulan konversi plasma terhadap pemanasan tungku konvensional (jawaban: energi terfokus pada elektron panas tanpa memanaskan seluruh massa gas).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis kelayakan industri penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Wawasan riset terkini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebutuhan sumber listrik terbarukan saat menilai efisiensi hijau.</p>
  </details>
  <details>
  <summary><h3>D. Estafet Langsung ke Buku 31 (Mengapa Matahari Stabil)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah skala pengamatan dari sentimeter ke juta kilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan konsep Buku 30 yang tetap berlaku di bintang.</p>
  <h4>Poin bahasan</h4>
  <p>Quasi-netralitas, tekanan termal plasma, dan interaksi medan magnet tetap berlaku — namun kini ditambah gravitasi diri bintang raksasa [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scale jump: $n_e \sim 10^{10}\ \text{cm}^{-3}$ (lab) menuju inti matahari $n \sim 10^{26}\ \text{cm}^{-3}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa pemahaman tekanan gas $P = n k_B T$ ke Bab 1 Buku 31 untuk memahami keseimbangan hidrostatik [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan termal plasma inti matahari harus menahan beban gravitasi miliaran miliar ton lapisan di atasnya [S2]. Latihan: berapa orde kenaikan kerapatan partikel dari glow lab ($10^{10}\ \text{cm}^{-3}$) ke inti matahari ($10^{26}\ \text{cm}^{-3}$) (jawaban: 16 orde magnitudo / $10^{16}\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail fusi nuklir bintang ada di cabang Astrofisika.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung resmi ke Buku 31.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plasma matahari diatur oleh tegangan elektroda seperti tabung kaca.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Menguasai Cahaya Terkendali dengan Disiplin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pesan utama bahwa eksperimen plasma memadukan fisika, optik, dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengunci kerangka kerja ilmiah dari penyalaan hingga analisis.</p>
  <h4>Poin bahasan</h4>
  <p>Pahami tekanan &amp; Paschen, kendalikan daya &amp; vakum, ukur dengan probe/OES, dokumentasikan jujur, dan selalu prioritaskan keselamatan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Experimental rigor: perpaduan keberanian mengeksplorasi dan kehati-hatian terukur [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa Bab 12 dan rumus Bab 16 sebagai teman tetap di meja laboratorium [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu praktikum glow discharge argon yang tertib mengajarkan mekanika tumbukan, vakum, optik, dan analisis data sekaligus [S1]. Latihan: sebutkan dua instrumen diagnostik paling fundamental yang dipelajari di buku ini (jawaban: probe Langmuir dan spektroskopi emisi optik / OES).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 30 secara tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutamakan efek cahaya dramatis tanpa disiplin keselamatan dan pengukuran.</p>
  </details>
</details>
