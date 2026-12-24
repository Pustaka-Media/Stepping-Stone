<h1>Evaporator, Kondensor, dan Katup Ekspansi</h1>

<h2>Identitas dan Batas Cakupan Buku 52</h2>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 03. Konversi Energi dan Termofluida | <strong>Rumpun:</strong> Refrigerasi dan Tata Udara</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas komponen sisi penukar panas dan ekspansi sistem refrigerasi kompresi uap: evaporator (<em>finned coil DX</em>, <em>flooded</em>, <em>bare-tube</em>, <em>shell-and-tube chiller</em>, dan <em>brazed plate</em>); kondensor (<em>air-cooled</em>, <em>water-cooled shell-and-tube &amp; plate</em>, dan <em>evaporative</em>); perangkat ekspansi (<em>fixed capillary</em>, <em>fixed orifice</em>, TXV, EEV, dan <em>float valve</em>); peran <em>superheat</em> dan <em>subcooling</em> dalam desain serta pemilihan TXV/EEV; dan distribusi refrigeran beserta perpipaan (<em>suction line</em>, <em>discharge line</em>, dan <em>liquid line</em>). Buku ini <strong>TIDAK</strong> membahas mekanisme <em>boiling</em> dan kondensasi fundamental (milik Buku 40), metode desain penukar panas LMTD/NTU, <em>overall U</em>, dan <em>fouling</em> (milik Buku 42), kontrol sistem VRF/VRV penuh (milik Buku 54), diagnosis dan prosedur <em>charging</em> (milik Buku 58), maupun <em>maintenance</em> detail (milik Buku 59).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> ASHRAE (2024). <em>ASHRAE Handbook—HVAC Systems and Equipment</em> (SI Edition). Peachtree Corners, GA: ASHRAE. (ISBN 978-1-955516-84-6; Bab 39: Condensers, Bab 42: Liquid Coolers, Bab 46: Valves, Bab 48: Unitary Equipment).</li>
  <li><strong>[S2]</strong> ASHRAE (2022). <em>ASHRAE Handbook—Refrigeration</em> (SI Edition). Peachtree Corners, GA: ASHRAE. (ISBN 978-1-955516-08-2; Bab 1–2: sifat refrigeran, pemilihan katup ekspansi, dan perancangan perpipaan refrigeran).</li>
  <li><strong>[S3]</strong> Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). McGraw-Hill Education. (ISBN 978-1-259-82267-4; Bab 11: Vapor-Compression Refrigeration Cycle).</li>
  <li><strong>[S4]</strong> Dossat, R. J. (1991). <em>Principles of Refrigeration</em> (3rd ed.). Prentice Hall. (ISBN 978-0-13-717687-8; konstruksi evaporator, kondensor, pipa kapiler, TXV, <em>float valve</em>, dan perpipaan).</li>
</ul>

<h2>Daftar Bab Buku 52</h2>
<ol>
  <li>Bab 1: Peran Komponen Sisi Penukar Panas dan Peta Buku (6 subbab)</li>
  <li>Bab 2: Evaporator Ekspansi Langsung (DX) dan Koil Bersirip (5 subbab)</li>
  <li>Bab 3: Evaporator Flooded, Bare-Tube, dan Shell-and-Tube Chiller (5 subbab)</li>
  <li>Bab 4: Peran Subcooling dan Desain Kondensor Air-Cooled (5 subbab)</li>
  <li>Bab 5: Kondensor Berpendingin Air dan Kondensor Evaporatif (5 subbab)</li>
  <li>Bab 6: Ekspansi Isentalpik dan Perangkat Ekspansi Tetap (Kapiler & Orifice) (5 subbab)</li>
  <li>Bab 7: Thermostatic Expansion Valve (TXV): Konstruksi dan Prinsip Kerja (5 subbab)</li>
  <li>Bab 8: Electronic Expansion Valve (EEV): Teknologi dan Kontrol Digital (6 subbab)</li>
  <li>Bab 9: Float Valve dan Kontrol Level untuk Evaporator Flooded (5 subbab)</li>
  <li>Bab 10: Peran Subcooling dan Superheat dalam Pemilihan TXV/EEV (5 subbab)</li>
  <li>Bab 11: Distribusi Refrigeran pada Multi-Sirkuit Evaporator (5 subbab)</li>
  <li>Bab 12: Perpipaan Refrigeran: Suction Line dan Discharge Line (5 subbab)</li>
  <li>Bab 13: Liquid Line dan Aksesori Pengaman Sirkuit (5 subbab)</li>
  <li>Bab 14: Studi Kasus Perancangan Komponen Terintegrasi (5 subbab)</li>
  <li>Bab 15: Instrumentasi, Pembacaan Parameter, dan Uji Fungsi Awal (5 subbab)</li>
  <li>Bab 16: Lokakarya Latihan Perhitungan dan Seleksi Komponen (5 subbab)</li>
  <li>Bab 17: Efisiensi Energi, Refrigeran Rendah GWP, dan Tren Modern (5 subbab)</li>
  <li>Bab 18: Sintesis Desain Komponen dan Peta Belajar Lanjutan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peran Komponen Sisi Penukar Panas dan Peta Buku</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan tiga komponen non-kompresor utama siklus kompresi uap—evaporator, kondensor, dan katup ekspansi—beserta batas cakupan buku terhadap buku tetangga.</p>

  <details>
  <summary><h3>A. Posisi Evaporator, Kondensor, dan Katup Ekspansi dalam Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aliran refrigeran dari sisi tekanan tinggi ke sisi tekanan rendah melalui ketiga komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan titik keadaan siklus kompresi uap (1–2–3–4) ke masing-masing komponen fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Kompresor menaikkan tekanan dari $p_{\text{evap}}$ ke $p_{\text{kond}}$; kondensor membuang kalor $Q_H$ hingga cair jenuh/*subcooled* (titik 3); katup ekspansi menurunkan tekanan secara isentalpik ($h_3 = h_4$); evaporator menyerap kalor $Q_L$ hingga uap jenuh/*superheated* (titik 1). Rujukan inti: [S3] (Bab 11), [S4] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi spesifik $h_1, h_2, h_3, h_4$ (kJ/kg), laju aliran massa $\dot{m}$ (kg/s), kapasitas pendinginan $Q_L$, kalor buangan $Q_H$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_L = \dot{m}(h_1 - h_4)$ dan $Q_H = \dot{m}(h_2 - h_3)$ dengan ekspansi isentalpik $h_4 = h_3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pendingin R134a mengalirkan $\dot{m} = 0{,}10\,\text{kg/s}$ dengan $h_1 = 400\,\text{kJ/kg}$, $h_2 = 435\,\text{kJ/kg}$, dan $h_3 = h_4 = 250\,\text{kJ/kg}$ → hasil: $Q_L = 15{,}0\,\text{kW}$, $Q_H = 18{,}5\,\text{kW}$, dan kerja kompresor $3{,}5\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis siklus ideal tanpa rugi tekanan pipa; detail desain kompresor berada di buku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka dasar seluruh Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira katup ekspansi membuang kalor seperti kondensor, padahal prosesnya adiabatik isentalpik.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan Kapasitas Pendinginan dengan Selisih Entalpi dan Laju Massa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kapasitas evaporasi nominal menentukan ukuran seluruh komponen lain dan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju massa refrigeran yang diperlukan dari kapasitas nominal ($\text{kW}$ atau $\text{TR}$) dan efek refrigerasi bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Satu ton refrigerasi (TR) setara dengan $3{,}517\,\text{kW}$. Efek refrigerasi $q_r = h_1 - h_4$ menentukan debit massa $\dot{m} = Q_L / q_r$ yang harus dilayani evaporator, katup ekspansi, dan kondensor. Rujukan inti: [S3] (Bab 11), [S4] (Bab 6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek refrigerasi $q_r = h_1 - h_4$ (kJ/kg), konversi $1\,\text{TR} = 3{,}517\,\text{kW}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m} = \frac{Q_L}{h_1 - h_4}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller berkapasitas $10\,\text{TR}$ ($35{,}17\,\text{kW}$) dengan efek refrigerasi $q_r = 160\,\text{kJ/kg}$ → hasil: membutuhkan laju aliran massa $\dot{m} = 35{,}17 / 160 = 0{,}220\,\text{kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan pada kondisi beban desain tunak.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk penentuan kapasitas TXV/EEV (Bab 7, 8, dan 10) dan ukuran pipa (Bab 12–13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kapasitas pendinginan evaporator ($Q_L$) langsung sebagai kapasitas buang kalor kondensor ($Q_H$).</p>
  </details>

  <details>
  <summary><h3>C. Konsep Rasio Penolakan Kalor (HRR) pada Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kondensor selalu lebih besar daripada evaporator sebesar kerja kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung beban kalor kondensor $Q_H$ dari kapasitas pendinginan $Q_L$ dan nilai COP sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Berdasarkan hukum pertama termodinamika, seluruh daya listrik yang masuk ke motor kompresor (tipe hermetik/semi-hermetik) pada akhirnya berubah menjadi panas yang harus dibuang di kondensor. Rujukan inti: [S1] (Bab 39), [S3] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penolakan kalor $HRR = Q_H / Q_L = 1 + 1/\text{COP}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_H = Q_L \left(1 + \frac{1}{\text{COP}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pendingin memiliki $Q_L = 20\,\text{kW}$ dan $\text{COP} = 4{,}0$ → hasil: $HRR = 1{,}25$ dan beban kondensor $Q_H = 25{,}0\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kompresor tipe terbuka (*open-drive*), panas motor tidak ikut dibuang oleh refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan ukuran kondensor pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan ukuran kondensor sama dengan evaporator sehingga terjadi *head pressure* terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Peran Temperatur Saturasi Evaporasi dan Kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana perbedaan temperatur ($\Delta T$) antara refrigeran dan udara/air memengaruhi COP dan ukuran koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi dampak kenaikan $T_{\text{evap}}$ atau penurunan $T_{\text{kond}}$ terhadap efisiensi energi.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap penurunan $T_{\text{kond}}$ sebesar $1^\circ\text{C}$ atau kenaikan $T_{\text{evap}}$ sebesar $1^\circ\text{C}$ umumnya meningkatkan COP sekitar $2\text{–}4\%$ karena rasio tekanan kompresor turun. Rujukan inti: [S1] (Bab 39), [S4] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur evaporasi $T_{\text{evap}}$, temperatur kondensasi $T_{\text{kond}}$, *lift* temperatur $\Delta T_{\text{lift}} = T_{\text{kond}} - T_{\text{evap}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{COP}_{\text{Carnot}} = \frac{T_{\text{evap,K}}}{T_{\text{kond,K}} - T_{\text{evap,K}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang sejuk pada $T_{\text{evap}} = 0^\circ\text{C}$ ($273{,}15\,\text{K}$) dengan $T_{\text{kond}} = 45^\circ\text{C}$ ($318{,}15\,\text{K}$) → hasil: $\text{COP}_{\text{Carnot}} = 273{,}15 / 45 = 6{,}07$; jika $T_{\text{kond}}$ turun ke $35^\circ\text{C}$, $\text{COP}_{\text{Carnot}}$ melonjak ke $7{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ideal Carnot dipakai untuk perbandingan sensitivitas relatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan *water-cooled* dan *evaporative condenser* di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\text{COP}_{\text{Carnot}}$ menggunakan derajat Celcius tanpa mengonversi ke kelvin.</p>
  </details>

  <details>
  <summary><h3>E. Sifat Refrigeran Relevan untuk Komponen Penukar Panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali peran *glide* temperatur refrigeran zeotropik, tekanan kerja, serta kompatibilitas oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan dampak *temperature glide* pada refrigeran campuran (seperti R407C) terhadap pemilihan titik jenuh *superheat/subcooling*.</p>
  <h4>Poin bahasan</h4>
  <p>Refrigeran murni (R134a, R717) dan azeotropik (R410A) mendidih pada temperatur konstan; refrigeran zeotropik (R407C, R448A) memiliki *glide* di mana *dew point* lebih tinggi dari *bubble point*. Rujukan inti: [S2] (Bab 1), [S4] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur *bubble point* $T_b$, temperatur *dew point* $T_d$, *temperature glide* $\Delta T_g = T_d - T_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk refrigeran zeotropik: hitung *superheat* dari $T_d$ (uap) dan *subcooling* dari $T_b$ (cair).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R407C pada tekanan tertentu memiliki $T_b = 0^\circ\text{C}$ dan $T_d = 5{,}5^\circ\text{C}$ ($\Delta T_g = 5{,}5\,\text{K}$); jika suhu keluar evaporator terukur $10{,}5^\circ\text{C}$ → hasil: *superheat* aktual adalah $10{,}5 - 5{,}5 = 5{,}0\,\text{K}$ (bukan $10{,}5\,\text{K}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis toksisitas/flamabilitas penuh refrigeran A2L/A3.</p>
  <h4>Keterkaitan</h4>
  <p>Krusial untuk penyetelan TXV dan EEV di Bab 7, 8, dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur *superheat* R407C menggunakan tabel *bubble point* sehingga katup menyetel terlalu kering.</p>
  </details>

  <details>
  <summary><h3>F. Batas Cakupan Buku terhadap Buku 40, 42, 54, 58, dan 59</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pemisahan materi yang tegas agar tidak terjadi tumpang tindih dengan lima buku terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merujuk buku yang tepat ketika memerlukan mekanisme *boiling*, desain LMTD/NTU, kontrol VRF, *charging*, atau perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Buku ini berfokus pada konstruksi, fungsi, pemilihan komponen, peran *superheat/subcooling* pada desain TXV/EEV, dan distribusi/perpipaan refrigeran. Mekanisme *boiling*/kondensasi berada di Buku 40; metode LMTD/NTU, nilai $U$, dan *fouling* di Buku 42; kontrol VRF/VRV penuh di Buku 54; diagnosis dan *charging* di Buku 58; *maintenance* detail di Buku 59. Rujukan inti: [S1] (Bab 39, 42), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan pemilihan & perpipaan komponen vs desain perpindahan kalor termal & pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta rujukan: teori fasa $\to$ Buku 40; LMTD/NTU $\to$ Buku 42; VRF $\to$ Buku 54; *charging* $\to$ Buku 58; servis $\to$ Buku 59.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemilihan kapasitas katup TXV untuk koil DX masuk buku ini; sedangkan perhitungan luas permukaan pipa menggunakan korelasi *overall $U$* dan *LMTD* dikerjakan di Buku 42.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku konsisten untuk seluruh 18 bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali dengan Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan langkah perbaikan kebocoran atau prosedur vakum penuh yang merupakan cakupan Buku 58/59.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Evaporator Ekspansi Langsung (DX) dan Koil Bersirip</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas jenis evaporator paling umum pada tata udara dan ruang dingin: *finned-tube direct expansion* (DX).</p>

  <details>
  <summary><h3>A. Prinsip Kerja Evaporator Direct Expansion (DX)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana refrigeran masuk sebagai campuran cair-uap dan keluar sebagai uap *superheated*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan zona dua fasa dan zona uap *superheated* di sepanjang panjang pipa koil DX.</p>
  <h4>Poin bahasan</h4>
  <p>Pada evaporator DX, aliran refrigeran diatur agar seluruh cairan menguap sebelum mencapai ujung keluaran (*header* isap), menyisakan sekitar $10\text{–}20\%$ panjang pipa terakhir untuk membentuk *superheat* pengaman kompresor. Rujukan inti: [S2] (Bab 1), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas uap masuk $x_4$ (umumnya $0{,}15\text{–}0{,}30$), *superheat* keluaran $\Delta T_{\text{sh}}$ (umumnya $4\text{–}8\,\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $T_{\text{keluar}} = 12^\circ\text{C}$ dan $T_{\text{evap}} = 6^\circ\text{C}$, maka $\Delta T_{\text{sh}} = 12 - 6 = 6\,\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koil DX $10\,\text{m}$ memiliki $8{,}5\,\text{m}$ zona evaporasi efektif dan $1{,}5\,\text{m}$ zona *superheat* → hasil: $85\%$ panjang koil berada pada suhu tetap $T_{\text{evap}}$, sedangkan $15\%$ sisanya menaikkan suhu uap $+6\,\text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme nukleasi gelembung mikro di dalam pipa dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi evaporator *flooded* (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan *superheat* mendekati $0\,\text{K}$ pada koil DX sehingga memicu *liquid floodback* ke kompresor.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Pipa Tembaga dan Sirip Aluminium (Finned Coil)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan penggunaan sirip (*fins*) di sisi udara untuk mengimbangi koefisien konveksi udara yang rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih kerapatan sirip (*fins per inch*, FPI) sesuai aplikasi tata udara versus ruang beku.</p>
  <h4>Poin bahasan</h4>
  <p>Air/udara memiliki tahanan termal konveksi jauh lebih besar dari refrigeran yang mendidih. Penambahan sirip aluminium memperluas area kontak udara $10\text{–}20\times$. Kerapatan $12\text{–}14\,\text{FPI}$ lazim untuk AC; ruang beku memakai $4\text{–}6\,\text{FPI}$ agar tidak cepat tersumbat bunga es (*frost*). Rujukan inti: [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan sirip (FPI), jarak antar-sirip $s_f$ (mm), tebal sirip (tipikal $0{,}10\text{–}0{,}15\,\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$s_f \approx \frac{25{,}4}{\text{FPI}}$ (mm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koil AC dengan $12\,\text{FPI}$ memiliki jarak sirip $\approx 2{,}12\,\text{mm}$; ruang beku $-20^\circ\text{C}$ memakai $4\,\text{FPI}$ → hasil: jarak sirip melebar menjadi $6{,}35\,\text{mm}$ sehingga tahan penyumbatan es lebih lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung efisiensi sirip maupun metode NTU (milik Buku 42).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri fisik ke masalah *defrost* dan *airflow* di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang koil AC $14\,\text{FPI}$ di dalam *blast freezer* sehingga aliran udara mampet oleh es dalam hitungan jam.</p>
  </details>

  <details>
  <summary><h3>C. Aliran Udara Counterflow vs Crossflow pada Koil Multibaris</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengaruh tata letak jumlah baris pipa (*rows*) dan arah aliran refrigeran terhadap kinerja koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan susunan sirkuit *counterflow* agar suhu udara keluar lebih dekat ke suhu evaporasi.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan mengumpankan refrigeran dingin di baris keluar udara dan mengambil uap *superheated* di baris masuk udara (*counter-crossflow*), selisih temperatur efektif terjaga baik di sepanjang koil. Rujukan inti: [S1] (Bab 42), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah baris (*rows*: 2, 4, 6, 8), kecepatan muka udara (*face velocity*, tipikal $2{,}0\text{–}2{,}5\,\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kecepatan muka udara: $v_f \le 2{,}5\,\text{m/s}$ agar tetesan kondensat tidak ikut terbawa (*carryover*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koil berkapasitas aliran udara $Q_a = 2{,}0\,\text{m}^3/\text{s}$ dibatasi $v_f = 2{,}2\,\text{m/s}$ → hasil: luas muka minimum koil $A_f = 2{,}0 / 2{,}2 = 0{,}91\,\text{m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pedoman seleksi fisik sisi udara, bukan desain hidronik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam pemilihan kipas dan wadah kondensat (*drain pan*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan udara hingga $4\,\text{m/s}$ untuk mengecilkan koil sehingga air embun terlempar ke saluran udara.</p>
  </details>

  <details>
  <summary><h3>D. Pembentukan Bunga Es (*Frost*) dan Konsekuensi Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan permukaan koil membentuk *frost* ($T_{\text{permukaan}} \lt 0^\circ\text{C}$) dan dampak penyumbatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang strategi pemilihan jarak sirip dan kebutuhan siklus *defrost*.</p>
  <h4>Poin bahasan</h4>
  <p>Bila suhu permukaan koil di bawah titik beku air dan titik embun udara berada di atasnya, uap air langsung mengkristal menjadi bunga es yang bertindak sebagai isolator sekaligus penghambat aliran udara. Rujukan inti: [S2] (Bab 1), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik embun udara $T_{\text{dp}}$, suhu sirip $T_s$, siklus *defrost* (listrik, gas panas, air).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat *frosting*: $T_s \lt 0^\circ\text{C}$ dan $T_s \lt T_{\text{dp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang dingin bersuhu udara $2^\circ\text{C}$ dengan $T_{\text{evap}} = -6^\circ\text{C}$ dan $T_{\text{dp}} = -1^\circ\text{C}$ → hasil: karena $T_s \lt 0^\circ\text{C}$, koil wajib dilengkapi *defrost* (off-cycle atau heater).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata cara perbaikan timer/sensor *defrost* di lapangan (Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pemilihan FPI pada Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang dingin bersuhu $+2^\circ\text{C}$ tidak pernah mengalami *frosting* pada koil.</p>
  </details>

  <details>
  <summary><h3>E. Penurunan Tekanan Internal dan Pembagian Sirkuit (*Circuiting*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pipa evaporator panjang wajib dipecah menjadi beberapa sirkuit paralel melalui distributor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih jumlah sirkuit paralel agar rugi tekan tetap dalam batas aman ($\Delta T_{\text{sat}} \le 1\text{–}2\,\text{K}$).</p>
  <h4>Poin bahasan</h4>
  <p>Satu pipa tunggal yang terlalu panjang menyebabkan penurunan tekanan besar sehingga suhu penguapan turun di ujung dan kapasitas kompresor merosot. Memecahnya ke $N$ sirkuit paralel menjaga kecepatan cukup untuk membawa oli tanpa rugi tekan berlebih. Rujukan inti: [S2] (Bab 1), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sirkuit paralel $N$, setara penurunan suhu saturasi $\Delta T_{\text{sat}}$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target desain rugi tekan refrigeran di koil DX: $\Delta T_{\text{sat}} \approx 1{,}0\text{–}2{,}0\,\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaporator $30\,\text{kW}$ memakai 1 sirkuit tunggal menghasilkan rugi tekan setara $5{,}5\,\text{K}$; setelah dibagi ke $N = 6$ sirkuit paralel → hasil: rugi tekan turun drastis hingga setara $\approx 1{,}2\,\text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi aliran antar-sirkuit terbagi merata melalui distributor (dibahas di Bab 11.A).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan distributor refrigeran di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi terlalu banyak sirkuit sehingga kecepatan uap turun terlalu rendah dan oli tertahan di dalam koil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Evaporator Flooded, Bare-Tube, dan Shell-and-Tube Chiller</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evaporator industri dan *chiller* berkapasitas besar di luar tipe *finned coil* DX.</p>

  <details>
  <summary><h3>A. Prinsip dan Keunggulan Evaporator Flooded (Terendam)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa seluruh permukaan dalam pipa yang basah oleh cairan meningkatkan efisiensi transfer panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan evaporator *flooded* dengan DX dari sisi *superheat*, muatan refrigeran, dan kapasitas.</p>
  <h4>Poin bahasan</h4>
  <p>Pada evaporator *flooded*, bagian dalam pipa (atau luar pipa dalam cangkang) selalu terendam penuh oleh refrigeran cair mendidih. Tingkat cairan dikendalikan katup pelampung (*float valve*), bukan oleh *superheat*. Rujukan inti: [S1] (Bab 42), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan refrigeran tinggi, pemisah cairan (*surge drum*), tidak memerlukan *superheat* tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan pendekatan: DX menggunakan $\Delta T_{\text{sh}} \approx 5\text{–}8\,\text{K}$; *flooded* beroperasi mendekati $\Delta T_{\text{sh}} \approx 0{,}5\text{–}1\,\text{K}$ (*approach* sangat kecil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller *flooded* menghasilkan air dingin $7^\circ\text{C}$ dengan $T_{\text{evap}} = 4{,}5^\circ\text{C}$ (*approach* $2{,}5\,\text{K}$), sedangkan DX umumnya memerlukan $T_{\text{evap}} = 2^\circ\text{C}$ → hasil: kenaikan $T_{\text{evap}}$ sebesar $2{,}5\,\text{K}$ meningkatkan COP chiller sekitar $6\text{–}8\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme pengembalian oli pada sistem *flooded* dibahas secara ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan *float valve* di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain evaporator *flooded* di lokasi sempit tanpa ruang *surge drum* pemisah tetesan cair.</p>
  </details>

  <details>
  <summary><h3>B. Evaporator Bare-Tube (Pipa Telanjang) untuk Aplikasi Khusus</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penggunaan koil tanpa sirip pada *milk cooler*, tangki es (*ice bank*), dan ruang penyimpanan sangat dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan kapan pipa telanjang lebih unggul daripada pipa bersirip.</p>
  <h4>Poin bahasan</h4>
  <p>Koil *bare-tube* memiliki permukaan luar rata tanpa celah sirip sehingga mudah dibersihkan (*sanitary*), tahan pencucian kimia, dan es yang terbentuk di sekelilingnya bisa dilepas atau dimanfaatkan (*ice bank*). Rujukan inti: [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan luar halus, mudah dicuci, luas permukaan per meter lebih kecil dari *finned coil*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok untuk laju perpindahan kalor rendah–menengah dengan risiko *fouling*/pembekuan tinggi atau kontak cairan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki *ice bank* memakai koil pipa baja telanjang $D = 25\,\text{mm}$ terendam air; es setebal $25\,\text{mm}$ dibentuk di sekeliling pipa di malam hari saat tarif listrik rendah → hasil: energi laten es dimanfaatkan pada beban puncak siang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ketebalan pertumbuhan es transien.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi varian evaporator dari Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti pipa telanjang terendam air limbah dengan koil bersirip rapat yang tidak mungkin dibersihkan.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi Shell-and-Tube untuk Liquid Chiller (DX vs Flooded)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tata letak *refrigerant-in-tube* (DX) dan *refrigerant-in-shell* (*flooded*) pada pendingin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih konfigurasi *shell-and-tube* berdasarkan kapasitas chiller dan kemudahan perawatan sisi air.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tipe DX *shell-and-tube*, refrigeran mengalir di dalam pipa dan air melewati *baffle* di cangkang. Pada tipe *flooded shell-and-tube*, air mengalir di dalam pipa (mudah disikat secara mekanis) dan refrigeran mendidih di cangkang. Rujukan inti: [S1] (Bab 42).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas chiller tipikal (DX: $10\text{–}200\,\text{TR}$; *flooded*: $100\text{–}2000+\,\text{TR}$), *baffle spacing*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang laju aliran air standar dalam pipa *chiller*: $v_w \approx 1{,}0\text{–}2{,}5\,\text{m/s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller air dingin $Q_L = 100\,\text{kW}$ dengan beda suhu air masuk-keluar $\Delta T_w = 5\,\text{K}$ ($c_p = 4{,}18\,\text{kJ/kg}\cdot\text{K}$) → hasil: debit air yang harus dipompa $\dot{m}_w = 100 / (4{,}18\times 5) = 4{,}78\,\text{kg/s}$ ($4{,}78\,\text{L/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode LMTD, *overall $U$*, dan *fouling factor* penuh dibahas di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan sisi dingin dari kondensor *shell-and-tube* di Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan air mengalir terlalu pelan ($\lt 0{,}5\,\text{m/s}$) sehingga kotoran mengendap dan berisiko beku lokal.</p>
  </details>

  <details>
  <summary><h3>D. Brazed Plate Heat Exchanger (BPHE) sebagai Evaporator Kompak</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pelat baja tahan karat yang dipatri sebagai alternatif kompak pengganti *shell-and-tube*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kelebihan volume refrigeran rendah dan keterbatasan saringan (*strainer*) pada BPHE.</p>
  <h4>Poin bahasan</h4>
  <p>BPHE memiliki efisiensi tinggi dan ukuran hingga $5\text{–}8\times$ lebih kecil dari *shell-and-tube* serta menahan muatan refrigeran sangat sedikit. Namun celah pelatnya sempit ($2\text{–}4\,\text{mm}$) sehingga wajib dilindungi *strainer* halus dan proteksi anti-beku. Rujukan inti: [S1] (Bab 42), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelat bergelombang (*chevron*), ukuran *mesh strainer* (umumnya $20\text{–}40\,\text{mesh}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persyaratan proteksi BPHE: *flow switch* + sensor anti-beku + *Y-strainer* wajib di sisi air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah BPHE $50\,\text{kW}$ mengalami penyumbatan sebagian akibat tidak adanya *strainer* → hasil: suhu air turun lokal di bawah $0^\circ\text{C}$, air membeku, dan pelat pecah permanen karena tidak bisa dibuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aspek konstruksi dan pemilihan aplikasi, bukan korelasi perpindahan panas pelat.</p>
  <h4>Keterkaitan</h4>
  <p>Juga dipakai sebagai kondensor *water-cooled* di Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan BPHE pada air menara pendingin terbuka tanpa filter atau bahan kimia pengolah air.</p>
  </details>

  <details>
  <summary><h3>E. Perlindungan Anti-Beku dan Pemilihan Material Evaporator</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria ketahanan korosi material (tembaga, baja tahan karat, baja karbon untuk amonia).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih material pipa evaporator yang kompatibel dengan refrigeran dan fluida sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Amonia (R717) sangat korosif terhadap tembaga dan kuningan sehingga wajib memakai baja karbon atau *stainless steel*. Refrigeran halokarbon (R134a, R410A, R32) kompatibel dengan tembaga. Air laut memerlukan paduan *Cu-Ni 90/10* atau titanium. Rujukan inti: [S2] (Bab 1, 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompatibilitas material: R717 $\to$ baja; air laut $\to$ Cu-Ni/Ti; halokarbon $\to$ tembaga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas beku: untuk fluida sekunder air murni, jaga $T_{\text{evap}} \ge +2^\circ\text{C}$ atau gunakan campuran glikol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu proses membutuhkan pendinginan larutan pada $-10^\circ\text{C}$ → hasil: air murni akan membeku di dalam evaporator sehingga wajib memakai larutan etilena/propilena glikol $30\%$ atau garam (*brine*).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup hitungan viskositas glikol detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan evaporator sebelum beralih ke kondensor di Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa evaporator tembaga standar pada sistem refrigerasi industri berbahan amonia (R717).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Peran Subcooling dan Desain Kondensor Air-Cooled</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai pembahasan sisi pembuangan kalor: kondensor berpendingin udara (*air-cooled condenser*) yang dominan di sistem AC dan komersial.</p>

  <details>
  <summary><h3>A. Tiga Zona Proses di dalam Kondensor: Desuperheating, Kondensasi, Subcooling</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan temperatur refrigeran dari gas panas keluar kompresor hingga cairan di bawah suhu jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi porsi panjang pipa dan beban kalor pada masing-masing zona kondensor.</p>
  <h4>Poin bahasan</h4>
  <p>Sekitar $15\text{–}20\%$ kalor dibuang saat *desuperheating* (sensibel), $75\text{–}80\%$ saat kondensasi (laten pada suhu konstan), dan $3\text{–}7\%$ saat *subcooling* (sensibel cairan). Rujukan inti: [S1] (Bab 39), [S3] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu keluar kompresor $T_2$ ($70\text{–}100^\circ\text{C}$), suhu kondensasi $T_k$, suhu cair keluar $T_3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Derajat *subcooling* $\Delta T_{\text{sc}} = T_k - T_3$ (tipikal desain $3\text{–}8\,\text{K}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R410A terkondensasi pada $T_k = 45^\circ\text{C}$ dan keluar kondensor pada $T_3 = 39^\circ\text{C}$ → hasil: *subcooling* sebesar $6\,\text{K}$, yang menjamin tidak ada gelembung gas (*flash gas*) memasuki katup ekspansi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan fasa kondensasi mikro ada di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat menentukan kinerja katup TXV/EEV pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebagian besar panas kondensor dibuang saat menurunkan suhu gas panas $85^\circ\text{C} \to 45^\circ\text{C}$.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Kondensor Air-Cooled: Finned-Tube vs Microchannel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pipa bundar bersirip konvensional (*RTPF*) dengan penukar panas aluminium *microchannel* (*MCHE*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kelebihan muatan refrigeran rendah dan tantangan pembersihan pada *microchannel*.</p>
  <h4>Poin bahasan</h4>
  <p>Koil *microchannel* all-aluminium memiliki berat lebih ringan, laju perpindahan kalor lebih kompak, dan memangkas muatan refrigeran hingga $30\text{–}50\%$, namun sensitif terhadap korosi galvanik di pesisir dan penyumbatan debu berminyak. Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RTPF (*round tube plate fin*), MCHE (*microchannel heat exchanger*), lapisan anti-korosi (*e-coat*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertimbangan pilih: area pesisir/dapur berminyak $\to$ RTPF berlapis epoksi; unit *rooftop* bersih berstandar efisiensi tinggi $\to$ MCHE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor $20\,\text{kW}$ memakai RTPF butuh muatan $4{,}5\,\text{kg}$ refrigeran; beralih ke MCHE → hasil: muatan turun ke sekitar $2{,}7\,\text{kg}$ ($-40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan konstruksi fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan tren pengurangan muatan refrigeran GWP rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyemprot *microchannel* dengan pembersih asam kuat yang melubangi saluran aluminium tipis.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Temperatur Ambien, Condensing Approach, dan Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu kondensasi desain dari suhu udara ambien puncak ($T_{\text{amb}}$) dan beda suhu pendekatan (*TD*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menaksir suhu kondensasi operasi di iklim tropis dibandingkan iklim sedang.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensor berpendingin udara dirancang bekerja dengan beda suhu ($TD = T_k - T_{\text{amb}}$) sebesar $10\text{–}15\,\text{K}$. Di Indonesia ($T_{\text{amb}} \approx 35^\circ\text{C}$), suhu kondensasi dapat mencapai $45\text{–}50^\circ\text{C}$. Rujukan inti: [S1] (Bab 39), [S4] (Bab 13).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu ambien desain $T_{\text{amb}}$ ($^\circ\text{C}$), *condensing temperature difference* $TD$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_k = T_{\text{amb}} + TD$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu udara luar $T_{\text{amb}} = 35^\circ\text{C}$, kondensor ekonomis dirancang dengan $TD = 15\,\text{K}$ ($T_k = 50^\circ\text{C}$), sedangkan kondensor berefisiensi tinggi $TD = 10\,\text{K}$ → hasil: $T_k = 45^\circ\text{C}$ (daya kompresor lebih hemat sekitar $12\text{–}15\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup efek radiasi matahari langsung ke rangka unit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak ventilasi buruk pada ruang mesin terhadap *head pressure*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spesifikasi kapasitas katalog AC berbasis $T_{\text{amb}} = 27^\circ\text{C}$ tanpa *derating* untuk lokasi $38^\circ\text{C}$.</p>
  </details>

  <details>
  <summary><h3>D. Kebutuhan Aliran Udara dan Daya Kipas Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung debit udara pendingin kondensor dari beban $Q_H$ dan kenaikan suhu udara $\Delta T_a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju aliran udara volumetrik $Q_a$ yang harus dipasok kipas kondensor.</p>
  <h4>Poin bahasan</h4>
  <p>Karena udara memiliki kalor jenis rendah ($c_{pa} \approx 1{,}005\,\text{kJ/kg}\cdot\text{K}$), kondensor udara membutuhkan debit udara sangat besar agar kenaikan suhu udara $\Delta T_a$ cukup kecil ($8\text{–}12\,\text{K}$). Rujukan inti: [S1] (Bab 39), [S4] (Bab 13).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa jenis udara $\rho_a \approx 1{,}15\,\text{kg/m}^3$ ($35^\circ\text{C}$), kenaikan suhu $\Delta T_a$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_a = \frac{Q_H}{\rho_a c_{pa} \Delta T_a}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor $Q_H = 30\,\text{kW}$ dirancang dengan $\Delta T_a = 10\,\text{K}$ → hasil: $Q_a = 30 / (1{,}15 \times 1{,}005 \times 10) = 2{,}60\,\text{m}^3/\text{s}$ ($9345\,\text{m}^3/\text{h}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kerugian statis saluran udara (*ducting*).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menentukan tata letak penempatan unit luar ruangan (Bab 4.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kipas kondensor di ruang tertutup sempit sehingga udara panas kembali terhisap (*recirculation*).</p>
  </details>

  <details>
  <summary><h3>E. Kontrol Head Pressure dan Pencegahan Resirkulasi Udara Panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah penempatan unit luar dan cara menjaga tekanan kondensasi saat suhu luar turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menetapkan jarak bebas minimal unit dan memilih metode kontrol kecepatan kipas (*fan cycling/VFD*).</p>
  <h4>Poin bahasan</h4>
  <p>Saat udara luar terlalu dingin, tekanan kondensasi turun terlalu rendah sehingga selisih tekanan ($\Delta p$) melintasi TXV tidak cukup untuk mengalirkan refrigeran. Solusinya meliputi *fan cycling*, VFD kipas, atau *flooded condenser damper*. Rujukan inti: [S1] (Bab 39), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak bebas masuk-keluar udara, tekanan kondensasi minimum operasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak bebas minimum tipikal: sisi hisap $\ge 0{,}6\text{–}1{,}0\,\text{m}$, sisi buang atas bebas hambatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua kondensor berhadap-hadapan dengan jarak hanya $0{,}5\,\text{m}$ sehingga udara buangan $45^\circ\text{C}$ masuk ke sisi hisap unit sebelahnya → hasil: $T_k$ melonjak $10\,\text{K}$ dan memicu trip *high pressure switch*.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pedoman pemasangan fisik & kontrol kipas dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan syarat selisih tekanan katup ekspansi di Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tekanan kondensasi jatuh bebas di malam dingin tanpa pengatur kipas sehingga evaporator kekurangan refrigeran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kondensor Berpendingin Air dan Kondensor Evaporatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas opsi pembuangan kalor untuk sistem berkapasitas menengah hingga besar yang menuntut efisiensi tinggi.</p>

  <details>
  <summary><h3>A. Kondensor Shell-and-Tube Berpendingin Air</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tata letak air di dalam pipa dan kondensasi refrigeran di dalam cangkang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung debit air pendingin yang dibutuhkan dari beban $Q_H$ dan kenaikan suhu air $\Delta T_w$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kondensor *shell-and-tube*, air menara pendingin mengalir melalui pipa agar kerak lumpur/kalsium mudah disikat (*rodding*), sementara uap refrigeran panas masuk bagian atas cangkang dan terkondensasi menetes ke bagian bawah yang berfungsi sebagai penampung (*receiver*). Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit air kondensor $\dot{m}_w$, kenaikan suhu air standar $\Delta T_w \approx 5\,\text{K}$ (mis. $30^\circ\text{C} \to 35^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m}_w = \frac{Q_H}{c_{pw} \Delta T_w}$ ($c_{pw} \approx 4{,}18\,\text{kJ/kg}\cdot\text{K}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor chiller berbeban $Q_H = 250\,\text{kW}$ dengan air masuk $30^\circ\text{C}$ dan keluar $35^\circ\text{C}$ → hasil: $\dot{m}_w = 250 / (4{,}18 \times 5) = 11{,}96\,\text{kg/s}$ ($12{,}0\,\text{L/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain *overall $U$* dan *fouling resistance* rinci ada di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan *cooling tower* yang dibahas singkat di Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira air pendingin boleh dilewatkan di sisi cangkang pada sistem terbuka sehingga cangkang berkarat dan tersumbat lumpur.</p>
  </details>

  <details>
  <summary><h3>B. Kondensor Pelat (Plate Heat Exchanger) Berpendingin Air</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penerapan BPHE pada sisi pembuangan kalor *water-cooled* untuk ruang mesin sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan kondensor pelat dengan *shell-and-tube* dari sisi ukuran, biaya, dan risiko kerak.</p>
  <h4>Poin bahasan</h4>
  <p>Kondensor pelat memberikan nilai pendekatan temperatur sangat kecil ($2\text{–}3\,\text{K}$), tetapi membutuhkan sistem air pendingin bersih (tertutup atau berfilter baik) karena tipe *brazed* tidak bisa dibuka untuk pembersihan kerak keras. Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tipe *gasketed PHE* (bisa dibongkar) vs *brazed PHE* (permanen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pemilihan: *cooling tower* terbuka dengan air keras $\to$ *gasketed PHE* atau *shell-and-tube*; loop air bersih $\to$ *brazed PHE*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan beban sama $Q_H = 250\,\text{kW}$, kondensor *brazed plate* memiliki volume sekitar $15\text{–}20\%$ dari volume *shell-and-tube* setara → hasil: menghemat ruang lantai dan memangkas berat pondasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung penurunan tekanan sisi air rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan sisi panas dari evaporator BPHE di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai *brazed plate* langsung pada air sumur berkandungan kapur tinggi tanpa *water softener*.</p>
  </details>

  <details>
  <summary><h3>C. Kondensor Evaporatif (Evaporative Condenser)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggabungan fungsi kondensor dan menara pendingin dalam satu unit tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan batas suhu kondensasi unit evaporatif (mendekati bola basah $T_{\text{wb}}$) terhadap *air-cooled* ($T_{\text{db}}$).</p>
  <h4>Poin bahasan</h4>
  <p>Pipa berisi refrigeran disemprot air sambil ditiup udara. Penguapan sebagian kecil air mengambil kalor laten besar sehingga suhu kondensasi bisa mendekati suhu bola basah udara ($T_{\text{wb}}$), jauh lebih rendah daripada suhu bola kering ($T_{\text{db}}$). Rujukan inti: [S1] (Bab 39), [S4] (Bab 13).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu bola basah $T_{\text{wb}}$, suhu bola kering $T_{\text{db}}$, penguapan air (*make-up water*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_k \approx T_{\text{wb}} + 8\text{–}10\,\text{K}$ (jauh lebih rendah daripada $T_{\text{db}} + 10\text{–}15\,\text{K}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di kota pesisir dengan $T_{\text{db}} = 35^\circ\text{C}$ dan $T_{\text{wb}} = 27^\circ\text{C}$ → hasil: *air-cooled* bekerja di $T_k \approx 48^\circ\text{C}$, sedangkan *evaporative condenser* mampu bekerja di $T_k \approx 36^\circ\text{C}$ (penghematan daya kompresor signifikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen pengolahan air (*blowdown*, biokida Legionella) dibatasi pada kesadaran pemilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Dominan pada pabrik es, *cold storage* amonia besar, dan industri makanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kondensor evaporatif tanpa pasokan air *make-up* stabil atau sistem kontrol kerak mineral.</p>
  </details>

  <details>
  <summary><h3>D. Matriks Pemilihan: Air-Cooled vs Water-Cooled vs Evaporative</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan komprehensif ketiga tipe kondensor berdasarkan kapasitas, energi, air, dan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memutuskan jenis kondensor paling tepat untuk proyek AC gedung atau gudang dingin.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan pemilihan mempertimbangkan konsumsi air, biaya listrik, ketersediaan lahan atap, dan kompleksitas pemeliharaan *water treatment*. Rujukan inti: [S1] (Bab 39), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria: *CAPEX*, *OPEX* listrik, konsumsi air, luas lahan, *ambient ceiling*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: $\lt 50\,\text{TR}$ umumnya *air-cooled*; $50\text{–}200\,\text{TR}$ tergantung ketersediaan air; $\gt 200\,\text{TR}$ didominasi *water-cooled*/*evaporative*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik pengolahan ikan $400\,\text{TR}$ di daerah berair cukup memilih *evaporative condenser* alih-alih *air-cooled* → hasil: memangkas daya listrik kompresor lebih dari $20\%$ sepanjang tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi finansial NPV penuh berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan kondensor sebelum beralih ke penukar panas tambahan dan katup ekspansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih *water-cooled* untuk proyek terpencil di daerah sulit air bersih tanpa memperhitungkan biaya *make-up water*.</p>
  </details>

  <details>
  <summary><h3>E. Tangki Penampung Cairan (Liquid Receiver) dan Pipa Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran *receiver* untuk menampung variasi muatan refrigeran dan menjaga pipa cairan tetap penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kapasitas volume *liquid receiver* minimum agar tidak penuh $100\%$ saat *pump-down*.</p>
  <h4>Poin bahasan</h4>
  <p>Bila sistem memakai TXV/EEV dan memerlukan prosedur *pump-down* saat perawatan atau perubahan beban, *receiver* menampung refrigeran cair ekstra. Demi keselamatan ekspansi termal cairan, volume *receiver* tidak boleh terisi melebihi $80\text{–}90\%$. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume muatan total $V_{\text{muatan}}$, batas isi maksimum $80\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\text{receiver,min}} = \frac{m_{\text{total}}}{0{,}80 \cdot \rho_l}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem dengan muatan total $m_{\text{total}} = 24\,\text{kg}$ R134a ($\rho_l \approx 1180\,\text{kg/m}^3$ pada $30^\circ\text{C}$) → hasil: $V_{\text{receiver,min}} = 24 / (0{,}80 \times 1180) = 0{,}0254\,\text{m}^3$ ($25{,}4\,\text{L}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dilengkapi katup pelepas tekanan (*pressure relief valve*).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pengaman sebelum masuk ke perangkat ekspansi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi *receiver* hingga $100\%$ cair sehingga kenaikan suhu ruang $5\,\text{K}$ saja memecahkan tangki akibat ekspansi hidrostatik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ekspansi Isentalpik dan Perangkat Ekspansi Tetap (Kapiler & Orifice)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar penurunan tekanan refrigeran serta alat ekspansi paling sederhana: pipa kapiler dan *fixed orifice*.</p>

  <details>
  <summary><h3>A. Termodinamika Ekspansi Isentalpik ($h_3 = h_4$) dan Flash Gas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan uap kilat (*flash gas*) secara instan ketika tekanan refrigeran cair turun tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung fraksi kualitas uap keluar katup ekspansi ($x_4$) dari tabel entalpi.</p>
  <h4>Poin bahasan</h4>
  <p>Saat cairan bertekanan tinggi melewati celah sempit, sebagian cairan menguap seketika untuk mendinginkan sisa cairan ke suhu $T_{\text{evap}}$. Fraksi uap inilah yang disebut *flash gas*. Rujukan inti: [S3] (Bab 11), [S4] (Bab 6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi cair jenuh $h_f$ dan uap jenuh $h_g$ pada $p_{\text{evap}}$, kualitas uap $x_4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$x_4 = \frac{h_3 - h_{f4}}{h_{g4} - h_{f4}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R134a masuk katup dengan $h_3 = 250\,\text{kJ/kg}$; pada $T_{\text{evap}} = 0^\circ\text{C}$ ($h_f = 200\,\text{kJ/kg}$, $h_g = 398{,}6\,\text{kJ/kg}$) → hasil: $x_4 = (250 - 200)/198{,}6 = 0{,}252$ ($25{,}2\%$ sudah berupa uap sebelum masuk evaporator).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan proses adiabatik dan perubahan energi kinetik kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa *subcooling* (menurunkan $h_3$) mengurangi *flash gas* dan menaikkan kapasitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh $100\%$ refrigeran masuk ke evaporator dalam kondisi cair murni.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi dan Prinsip Pipa Kapiler (*Fixed Capillary Tube*)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana panjang ($L$) dan diameter dalam ($d$) pipa tembaga halus menciptakan rugi gesekan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan kelebihan (murah, tanpa bagian bergerak, menyamakan tekanan saat mati) dan kelemahan pipa kapiler.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa kapiler memiliki diameter dalam sangat kecil ($0{,}7\text{–}2{,}0\,\text{mm}$) dan panjang $1\text{–}4\,\text{m}$. Saat kompresor berhenti, tekanan sisi tinggi dan rendah menyeimbang sendiri sehingga motor kompresor ber-torsi awal rendah (*RSIR*) dapat menyala ulang. Rujukan inti: [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter dalam $d_c$ (mm), panjang $L_c$ (m), *capillary tube-suction line heat exchanger*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman sensitivitas: memperkecil diameter atau menambah panjang menaikkan tahanan aliran dan menurunkan laju massa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kulkas rumah tangga $180\,\text{W}$ menggunakan pipa kapiler $d_c = 0{,}8\,\text{mm}$ sepanjang $2{,}5\,\text{m}$ yang disolder menempel ke *suction line* → hasil: cairan didinginkan lebih lanjut (*subcooling*) sehingga *flash gas* turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel ukuran kapiler empiris per merek refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada kulkas, *freezer* kecil, dan AC jendela/split kapasitas rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa kapiler pada sistem komersial berbeban berubah-ubah ekstrem yang membutuhkan kontrol *superheat* aktif.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan Pipa Kapiler Saat Beban atau Suhu Luar Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pipa kapiler hanya optimum pada satu titik kondisi desain (*balance point*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi risiko *floodback* (saat dingin) dan *starvation* (saat sangat panas) pada kapiler.</p>
  <h4>Poin bahasan</h4>
  <p>Karena lubangnya tidak dapat mengecil atau membesar secara aktif, kenaikan suhu luar menaikkan $\Delta p$ dan memaksa refrigeran masuk berlebihan; sebaliknya penurunan beban membuat evaporator rentan banjir cairan jika muatan tidak ditakar sangat presisi. Rujukan inti: [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik seimbang (*balance point*), sensitivitas muatan kritis (*critical charge*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem pipa kapiler <strong>tidak</strong> memakai *liquid receiver* besar karena muatannya ditakar tepat pada titik desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah unit AC split pipa kapiler beroperasi pada ruang server dingin $16^\circ\text{C}$ → hasil: tekanan kondensasi turun dan kapiler kekurangan dorongan tekanan untuk mengisi evaporator secara optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar keterbatasan desain sebelum beralih ke TXV di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa sistem *chiller* dan ruang dingin memakai TXV/EEV.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan *liquid receiver* ke sistem pipa kapiler tanpa mengubah desain katup.</p>
  </details>

  <details>
  <summary><h3>D. Fixed Orifice / Piston pada Sistem Split Unitary</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cakram berlubang presisi (*short-tube restrictor*) yang sering digunakan pada unit AC paket dan *heat pump*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan keunggulan *fixed orifice* terhadap variasi panjang pipa dibanding kapiler.</p>
  <h4>Poin bahasan</h4>
  <p>*Short-tube restrictor* atau piston memiliki bentuk pendek dan berlubang kecil sehingga tidak sensitif terhadap lekukan instalasi. Pada *heat pump*, piston bergerak memblokir atau membuka jalur *bypass* sesuai arah aliran. Rujukan inti: [S1] (Bab 48), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter lubang *orifice* (mm), arah aliran *bidirectional*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju massa mendekati $C_d A_o \sqrt{2\rho_l \Delta p}$ pada aliran cairan subcooled.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah *short-tube orifice* AC $3\,\text{TR}$ tersumbat parsial oleh serpihan oksida tembaga → hasil: laju massa turun, *superheat* melonjak tinggi, dan koil evaporator membeku sebagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penggantian dan pembersihan *orifice* berada di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif murah TXV pada AC *split* residensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang piston *fixed orifice* terbalik pada mode *heat pump* sehingga laju aliran menjadi salah.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar Penukar Panas Cairan-Isap (Liquid-Suction Heat Exchanger)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana menukar panas antara cairan hangat dari kondensor dan uap dingin dari evaporator meningkatkan *subcooling*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan keuntungan termal dan risiko suhu buang kompresor naik akibat *suction superheating*.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan memindahkan kalor dari *liquid line* ke *suction line*, *subcooling* bertambah (mencegah *flash gas* di kapiler/TXV) sekaligus menguapkan sisa tetesan cair di jalur isap. Namun suhu isap kompresor ikut naik sehingga suhu *discharge* harus diawasi. Rujukan inti: [S2] (Bab 2), [S4] (Bab 15).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu gas isap $\Delta T_{\text{slhx}}$, penurunan suhu cairan $\Delta T_{\text{sc,extra}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan energi: $\dot{m} c_{pl} \Delta T_l = \dot{m} c_{pv} \Delta T_v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $c_{pl} \approx 1{,}4\,\text{kJ/kg}\cdot\text{K}$ dan $c_{pv} \approx 0{,}9\,\text{kJ/kg}\cdot\text{K}$, menurunkan suhu cairan $5\,\text{K}$ → hasil: menaikkan suhu uap isap sekitar $7{,}8\,\text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi perlindungan ekspansi.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat lazim pada sistem refrigeran R404A/R448A dan pipa kapiler kulkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang SLHX pada sistem amonia (R717) atau suhu *discharge* yang sudah mendekati batas oli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Thermostatic Expansion Valve (TXV): Konstruksi dan Prinsip Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah katup ekspansi termostatik (TXV), perangkat mekanis paling luas untuk mengendalikan *superheat* secara otomatis.</p>

  <details>
  <summary><h3>A. Tiga Gaya Keseimbangan pada Diafragma TXV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keseimbangan gaya antara tekanan *sensing bulb* ($P_b$), tekanan evaporator ($P_e$), dan pegas *superheat* ($P_s$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan persamaan keseimbangan gaya diafragma TXV dan memprediksi gerak katup saat beban naik/turun.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan *bulb* di atas diafragma berusaha membuka katup; tekanan evaporator dan pegas di bawah diafragma berusaha menutup katup. Keseimbangan tercapai tepat pada nilai *superheat* setelan. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan *sensing bulb* $P_b$, tekanan evaporator $P_e$, gaya ekuivalen pegas $P_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Membuka jika $P_b \gt P_e + P_s$; menutup jika $P_b \lt P_e + P_s$; setimbang pada $P_b = P_e + P_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika beban ruang dingin naik sehingga suhu keluar evaporator naik $+4\,\text{K}$ → hasil: $P_b$ naik di atas $P_e + P_s$, katup membuka lebih lebar, laju refrigeran meningkat hingga *superheat* kembali ke setelan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada mekanisme operasional; penyesuaian lapangan dibahas di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan TXV *internal* vs *external equalizer* di Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TXV mengendalikan suhu udara ruangan secara langsung, padahal yang dikendalikan adalah *superheat* keluar evaporator.</p>
  </details>

  <details>
  <summary><h3>B. Internal Equalizer versus External Equalizer</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan TXV wajib memakai pipa kecil penyeimbang luar (*external equalizer line*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung dampak penurunan tekanan evaporator terhadap *superheat* aktual pada TXV *internal equalizer*.</p>
  <h4>Poin bahasan</h4>
  <p>Pada evaporator kecil dengan rugi tekan rendah ($\Delta T_{\text{sat}} \lt 1\,\text{K}$), TXV *internal* sudah memadai. Bila koil berkapasitas besar atau memakai *distributor* (rugi tekan tinggi), TXV *external equalizer* wajib dipasang setelah *bulb* agar rugi tekan tidak memicu *superheat* berlebih. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekan evaporator $\Delta p_{\text{evap}}$, setara kenaikan suhu saturasi $\Delta T_{\text{drop}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: bila $\Delta p_{\text{evap}}$ setara $\ge 1{,}0\text{–}1{,}5\,\text{K}$ atau koil memakai distributor $\to$ <strong>wajib external equalizer</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah TXV ber-setelan pegas $5\,\text{K}$ dipasang dengan *internal equalizer* pada koil yang memiliki rugi tekan setara $4\,\text{K}$ → hasil: *superheat* aktual melonjak ke $5 + 4 = 9\,\text{K}$ (evaporator kekurangan refrigeran).</p>
  <h4>Batas Cakupan</h4>
  <p>Lokasi sambungan pipa *external equalizer* adalah tepat setelah *sensing bulb* pada pipa isap horizontal.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan distributor di Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa *external equalizer* di sisi hulu *sensing bulb* atau menyumbatnya dengan sisa patri.</p>
  </details>

  <details>
  <summary><h3>C. Jenis Muatan Sensing Bulb (Gas, Cair, Cross-Charge, dan MOP)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakteristik pengisian *bulb* agar tidak terjadi perpindahan muatan (*charge migration*) atau beban kompresor berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih TXV berfitur *Maximum Operating Pressure* (MOP) untuk melindungi motor kompresor saat *pull-down*.</p>
  <h4>Poin bahasan</h4>
  <p>Muatan gas/MOP akan berhenti meningkatkan tekanan di atas suhu batas tertentu (mis. $T_{\text{MOP}} = +10^\circ\text{C}$ untuk aplikasi pendingin sedang), sehingga kompresor tidak kelebihan arus listrik saat ruang masih sangat panas. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Static superheat* (SS), *opening superheat* (OS), *Maximum Operating Pressure* (MOP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta T_{\text{sh,operasi}} = \text{SS} + \text{OS}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>TXV ber-SS $4\,\text{K}$ dan OS $3\,\text{K}$ pada beban penuh bekerja pada *operating superheat* → hasil: $7\,\text{K}$; sedangkan pada beban sangat rendah ($10\%$), katup mendekati batas SS ($4\,\text{K}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan katalog komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas mengapa posisi *bulb* di tempat dingin bisa mengganggu TXV bermuatan gas biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang TXV tanpa MOP pada *freezer* besar yang sering dibuka sehingga kompresor *trip overload* saat *pull-down*.</p>
  </details>

  <details>
  <summary><h3>D. Aturan Pemasangan Sensing Bulb pada Pipa Isap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi jam (4 atau 8 untuk pipa besar), isolasi termal, dan kontak logam yang wajib dipenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kesalahan pemasangan *bulb* yang sering menyebabkan *hunting* atau *floodback*.</p>
  <h4>Poin bahasan</h4>
  <p>*Bulb* harus terikat kencang pada pipa tembaga horizontal bersih di antara ujung evaporator dan titik sambungan *external equalizer*, diisolasi rapat dari udara hangat ruangan, dan diletakkan di posisi jam 4 atau 8 agar tidak tergenang oli maupun terpengaruh panas luar. Rujukan inti: [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi melingkar jam 4/8 (pipa $\ge 22\,\text{mm}$), jam 12 (pipa kecil), jarak dari *trap* oli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang pada pipa horizontal di hilir *header* evaporator dan hulu titik *external equalizer*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila *sensing bulb* terlepas isolasinya di ruang mesin bersuhu $40^\circ\text{C}$ → hasil: *bulb* membaca suhu terlalu panas palsu, katup membuka penuh, dan cairan membanjiri kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis lapangan lanjutan dibahas di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menentukan kestabilan *hunting* pada Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan *sensing bulb* pada pipa vertikal yang memiliki jebakan oli di bagian bawahnya.</p>
  </details>

  <details>
  <summary><h3>E. Fenomena Hunting (Osilasi) dan Pemilihan Ukuran Orifice TXV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa TXV *oversized* menyebabkan katup terus membuka-menutup tak stabil (*hunting*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahaya *oversizing* TXV dan batas turndown minimum katup mekanis.</p>
  <h4>Poin bahasan</h4>
  <p>TXV mekanis umumnya hanya stabil di rentang beban $50\text{–}100\%$ dari kapasitas nominalnya. Memilih TXV $2\times$ terlalu besar membuat sedikit bukaan saja membanjiri evaporator sehingga katup berosilasi. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Oversizing*, batas kapasitas minimum (*turndown*), fenomena *hunting*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih TXV pada kisaran $70\text{–}100\%$ kapasitas nominal beban puncak (koreksi untuk *subcooling* dan $\Delta p$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koil $10\,\text{kW}$ memakai TXV $25\,\text{kW}$: pada beban parsial $5\,\text{kW}$ ($20\%$ rating katup) → hasil: katup berosilasi hebat (*hunting*) yang membahayakan kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip seleksi; detail koreksi *subcooling* ada di Bab 10.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan industri beralih ke EEV pada sistem berbeban variabel (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Sengaja memilih TXV jauh lebih besar 'untuk cadangan masa depan'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Electronic Expansion Valve (EEV): Teknologi dan Kontrol Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas katup ekspansi elektronik (EEV) yang menggantikan pegas mekanis dengan motor *stepper* atau PWM.</p>

  <details>
  <summary><h3>A. Konstruksi EEV Tipe Stepper Motor vs Pulse-Width Modulated (PWM)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gerakan kontinu jarum *stepper* terhadap bukaan berkala solenoid PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih antara EEV *stepper* dan PWM berdasarkan keandalan, kebisingan, dan ukuran sistem.</p>
  <h4>Poin bahasan</h4>
  <p>EEV *stepper* memutar jarum secara bertahap halus (umumnya $500$ hingga $4000$ langkah) sehingga aliran tenang tanpa getaran. EEV PWM membuka-menutup cepat dengan siklus tugas (*duty cycle*) $0\text{–}100\%$. Rujukan inti: [S1] (Bab 46), [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi langkah (*steps*), siklus tugas PWM (*duty cycle*), koil solenoid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persentase bukaan PWM setara rasio waktu buka: $D = t_{\text{on}} / (t_{\text{on}} + t_{\text{off}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem berkapasitas $50\%$ beban puncak, EEV *stepper* 500-langkah menahan jarum tenang di langkah ke-$250$, sedangkan PWM dengan periode $6\,\text{s}$ → hasil: membuka $3\,\text{s}$ dan menutup $3\,\text{s}$ (bisa menimbulkan pulsa tekanan ringan di pipa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian penggerak elektronik internal katup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen standar pada *chiller* modern dan sistem inverter.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang EEV tanpa mengetahui apakah pengendali kompatibel dengan jenis motor *unipolar* atau *bipolar*.</p>
  </details>

  <details>
  <summary><h3>B. Sensor Wajib EEV: Transduser Tekanan dan Sensor Suhu Pipa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pengendali EEV menghitung *superheat* secara digital dari dua pembacaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung *superheat* digital yang dipakai algoritma PID pengendali EEV.</p>
  <h4>Poin bahasan</h4>
  <p>Pengendali membaca tekanan isap $p_s$ dari transduser, mengonversinya menjadi temperatur saturasi $T_{\text{sat}}(p_s)$ melalui tabel refrigeran internal, lalu mengurangkannya dari pembacaan termistor pipa isap $T_{\text{pipe}}$. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transduser tekanan (mis. $4\text{–}20\,\text{mA}$ atau $0{,}5\text{–}4{,}5\,\text{V}$), termistor NTC/PT1000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta T_{\text{sh,dig}} = T_{\text{pipe}} - T_{\text{sat}}(p_s)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika transduser membaca tekanan R410A yang setara $T_{\text{sat}} = 5{,}2^\circ\text{C}$ dan termistor membaca $T_{\text{pipe}} = 9{,}7^\circ\text{C}$ → hasil: *superheat* digital adalah $4{,}5\,\text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan kabel sinyal sensor dibahas pada buku instrumentasi.</p>
  <h4>Keterkaitan</h4>
  <p>Kontrol penuh sistem VRF/VRV lintas banyak unit dibahas di Buku 54.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tipe refrigeran yang salah di menu pengendali sehingga kurva $T_{\text{sat}}(p)$ keliru total.</p>
  </details>

  <details>
  <summary><h3>C. Keunggulan EEV: Rentang Turndown Lebar dan Floating Head Pressure</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana EEV menghemat energi saat beban rendah dan saat suhu luar sedang dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan penghematan COP dari kombinasi EEV dan *floating head pressure*.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari TXV yang sulit turun di bawah $50\%$ beban, EEV stabil hingga $10\text{–}20\%$ beban dan mampu membuka penuh pada selisih tekanan ($\Delta p$) sangat kecil. Ini memungkinkan suhu kondensasi turun bebas (*floating*) di malam hari untuk menghemat listrik kompresor. Rujukan inti: [S1] (Bab 39, 46).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio *turndown* ($10:1$ tipikal), *floating head pressure*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan energi tipikal *floating head pressure* bersama EEV: $15\text{–}25\%$ pada musim dingin/malam hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pendingin ruang server berbeban berubah-ubah memakai kompresor inverter + EEV → hasil: mampu menahan *superheat* ketat $3\text{–}4\,\text{K}$ pada beban $15\%$ hingga $100\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghematan aktual bergantung pada profil iklim lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan langsung keterbatasan TXV pada Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti TXV dengan EEV tetapi tetap mengunci setelan kipas kondensor pada *head pressure* tinggi sepanjang waktu.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi Tutup Rapat (Positive Shut-Off) dan Pengaman Saat Mati Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan EEV yang bisa menutup penuh saat kompresor berhenti untuk mencegah migrasi cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan kebutuhan *solenoid valve* tambahan pada TXV versus EEV.</p>
  <h4>Poin bahasan</h4>
  <p>Banyak TXV standar sedikit merembes saat mati sehingga perlu *liquid line solenoid valve* (LLSV) terpisah. EEV *stepper* dengan baterai cadangan/*supercapacitor* dapat langsung menutup ke langkah $0$ saat listrik padam untuk mencegah *liquid migration*. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Positive shut-off*, modul *backup* daya (UPS kecil/*supercap*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keamanan: gunakan modul penutup darurat otomatis bila kehilangan listrik rawan membanjiri kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat terjadi pemadaman listrik $5\,\text{detik}$ pada chiller berkapasitas besar, modul *supercap* pada EEV memaksa jarum turun ke langkah $0$ dalam $3\,\text{detik}$ → hasil: kompresor aman dari *slugging* saat menyala ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman *firmware* kontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan perbandingan TXV vs EEV sebelum masuk ke metodologi pemilihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan EEV *stepper* terbuka di posisi terakhir saat listrik padam tanpa modul *backup* penutup.</p>
  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan: Kapiler vs Fixed Orifice vs TXV vs EEV</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel keputusan seleksi perangkat ekspansi berdasarkan skala kapasitas, variasi beban, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan perangkat ekspansi yang paling ekonomis dan andal untuk suatu sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan mempertimbangkan stabilitas beban, ketersediaan sumber daya listrik kontrol, *turndown* kompresor, dan batas anggaran proyek. Rujukan inti: [S1] (Bab 48), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria seleksi: rentang kapasitas, efisiensi musiman, biaya awal, sensitivitas muatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ringkas: kulkas/AC kecil tetap $\to$ kapiler/orifice; komersial beban moderat $\to$ TXV; inverter/*chiller* presisi $\to$ EEV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek *cold room* daging $15\,\text{kW}$ ber-kompresor *fixed speed* memilih TXV *external equalizer* → hasil: biaya seimbang, bebas pemrograman sensor kompleks, dan aman terhadap variasi beban buka-tutup pintu.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup katup pelampung untuk sistem *flooded* (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6–8 sebelum masuk ke *float valve* di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang EEV canggih pada kulkas mini $120\,\text{W}$ tanpa manfaat efisiensi yang sepadan dengan biaya.</p>
  </details>

  <details>
  <summary><h3>F. Peran Komunikasi Digital Controller EEV (Modbus/BACnet) — Sekilas</h3></summary>
  <p><strong>Catatan:</strong> Mengenal manfaat integrasi pemantauan *superheat* dan bukaan EEV (%) ke panel BMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan sinyal persentase bukaan EEV untuk deteksi awal penyumbatan atau kekurangan muatan.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai bukaan EEV ($0\text{–}100\%$) yang terus naik ke $95\text{–}100\%$ sementara *superheat* tetap tinggi adalah indikator kuat bahwa *filter drier* mampet atau muatan refrigeran kurang. Rujukan inti: [S1] (Bab 46).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator `% opening` EEV, status *alarm low/high superheat*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang bukaan sehat pada beban desain nominal: $40\text{–}75\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller mencatat bukaan EEV mendadak bertahan di $98\%$ dan *superheat* $14\,\text{K}$ pada beban normal → hasil: sinyal diagnostik awal adanya hambatan suplai cairan (tindak lanjut servis di Buku 58).</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas pemanfaatan data komponen; pemetaan kontrol gedung penuh berada di Buku 54.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain komponen ke kemudahan operasional modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tren bukaan katup mencapai $100\%$ sebagai peringatan dini masalah pasokan cairan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Float Valve dan Kontrol Level untuk Evaporator Flooded</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat ekspansi pengendali ketinggian cairan pada evaporator *flooded* industri berkapasitas besar.</p>

  <details>
  <summary><h3>A. Low-Side Float Valve pada Evaporator Flooded</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja katup pelampung yang langsung merespons permukaan cairan di dalam evaporator atau *surge drum*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana pelampung menjaga level cairan konstan tanpa memantau *superheat*.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika cairan refrigeran menguap, permukaan turun, pelampung ikut turun, lalu katup membuka untuk memasukkan cairan pengganti. Tipe ini memungkinkan banyak evaporator *flooded* bekerja paralel dari satu kompresor. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola pelampung (*float ball*), ketinggian cairan (*liquid level*), *surge drum*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip proporsional: bukaan katup $\propto (L_{\text{set}} - L_{\text{aktual}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem amonia *cold storage* berkapasitas $300\,\text{kW}$ dengan 3 evaporator *flooded*, masing-masing ruang memiliki *low-side float valve* sendiri → hasil: tiap evaporator terisi penuh sesuai beban ruang masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme mekanis dan level switch elektronik dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung dari evaporator *flooded* pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang *low-side float* di zona cairan mendidih sangat turbulen sehingga pelampung bergetar hebat.</p>
  </details>

  <details>
  <summary><h3>B. High-Side Float Valve untuk Sistem Evaporator Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pelampung sisi bertekanan tinggi yang selalu mengalirkan cairan begitu terbentuk di kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa *high-side float* hanya cocok untuk sistem evaporator tunggal bermuatan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>*High-side float valve* diletakkan di sisi keluaran kondensor. Begitu uap mengembun menjadi cairan dan naik levelnya, katup membuka dan mengirimnya ke evaporator sehingga hampir seluruh muatan sistem berada di sisi evaporator. Rujukan inti: [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang pelampung tekanan tinggi, batas muatan kritis (*critical charge*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem tidak membutuhkan *liquid receiver* terpisah; muatan berlebih langsung membanjiri kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller sentrifugal kecil evaporator tunggal memakai *high-side float* → hasil: biaya rendah dan sederhana tanpa risiko kekurangan cairan di kondensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarang dipakai pada sistem multi-evaporator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi varian kontrol level Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah refrigeran berlebih ke sistem *high-side float* hingga meluap masuk ke saluran isap kompresor.</p>
  </details>

  <details>
  <summary><h3>C. Sensor Level Elektronik dan Motorized Expansion Valve</h3></summary>
  <p><strong>Catatan:</strong> Mengulas solusi modern pengganti bola pelampung mekanis menggunakan sensor kapasitif/ultrasonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan keunggulan pengatur level elektronik pada *chiller* *flooded* besar.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor level elektronik membaca tinggi cairan secara kontinu tanpa engsel mekanis yang rawan macet akibat oli atau serpihan, lalu memerintahkan katup bermotor menjaga level optimal di segala beban. Rujukan inti: [S1] (Bab 42), [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transmitter level kapasitif/magnetostrictive, *actuator* bermotor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal kontrol $4\text{–}20\,\text{mA}$ menjaga variasi level dalam rentang $\pm 5\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller *flooded* $1000\,\text{TR}$ beralih dari pelampung mekanis ke sensor level elektronik → hasil: kestabilan level meningkat dan perawatan tahunan engsel katup hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail kalibrasi elektronik di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel dengan evolusi TXV menuju EEV pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor level elektronik di dekat saluran masuk semburan dua fasa tanpa tabung penenang (*stilling well*).</p>
  </details>

  <details>
  <summary><h3>D. Kebutuhan Pipa Vent/Balance dan Pemisah Tetesan (*Mist Eliminator*)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana uap bebas cairan dipisahkan sebelum kembali ke kompresor pada sistem *flooded*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan fungsi pipa penyeimbang tekanan dan *demister pad* di *surge drum*.</p>
  <h4>Poin bahasan</h4>
  <p>Agar pelampung bekerja akurat dan uap tidak membawa tetesan cairan (*carryover*), *surge drum* dirancang dengan kecepatan uap naik sangat rendah dan dilengkapi saringan penangkap kabut (*mist eliminator*). Rujukan inti: [S2] (Bab 2), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan uap pemisah $v_{\text{sep}}$, efisiensi pemisahan kabut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kecepatan naik uap vertikal tipikal: $v_{\text{sep}} \le 0{,}5\text{–}1{,}0\,\text{m/s}$ (sesuai massa jenis refrigeran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada *surge drum* berdiameter $0{,}6\,\text{m}$ ($A = 0{,}283\,\text{m}^2$), jika laju volumetrik uap mencapai $0{,}20\,\text{m}^3/\text{s}$ → hasil: kecepatan naik uap $0{,}71\,\text{m/s}$ (aman dari *carryover* besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya prinsip dasar pemisahan fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Penting bagi keamanan kompresor pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecilkan diameter *surge drum* demi hemat biaya sehingga tetesan cairan ikut tersedot ke kompresor.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Perbedaan Strategi Kontrol DX vs Flooded</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan paradigma kendali: *superheat* (DX) vs *liquid level* (*flooded*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merangkum keunggulan, komponen pendukung, dan batas penerapan kedua keluarga sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem DX memakai TXV/EEV untuk menjaga *superheat* dan mengembalikan oli dengan kecepatan uap; sistem *flooded* memakai *float valve*/sensor level untuk membasahi seluruh pipa dan menuntut *oil return* khusus. Rujukan inti: [S1] (Bab 42), [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kendali utama: $\Delta T_{\text{sh}}$ (DX) vs tinggi cairan $L$ (*flooded*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta pilih: sistem kecil–menengah fleksibel $\to$ DX; *chiller*/industri skala sangat besar $\to$ *flooded*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gudang dingin $50\,\text{kW}$ memilih DX + TXV karena muatan refrigeran jauh lebih kecil dan instalasi lebih murah; pabrik es $1500\,\text{kW}$ memilih *flooded* + *float valve* → hasil: efisiensi energi tahunan maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup paruh pertama buku sebelum masuk ke analisis pemilihan katup ekspansi & perpipaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2–3 dan Bab 6–9 menjadi satu kesatuan utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasang TXV sensor *superheat* untuk mengendalikan tangki *flooded*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Peran Subcooling dan Superheat dalam Pemilihan TXV/EEV</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada perhitungan koreksi katalog pemilihan katup ekspansi akibat variasi *subcooling*, *superheat*, dan beda tekanan kerja.</p>

  <details>
  <summary><h3>A. Pengaruh Subcooling terhadap Kapasitas Nominal Katup Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana *subcooling* berlebih memperbesar kapasitas alir katup ekspansi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan faktor koreksi *subcooling* ($K_{\text{sc}}$) saat memilih ukuran TXV/EEV dari katalog pabrikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas katalog TXV/EEV umumnya dirating pada *subcooling* standar $4\,\text{K}$ (atau $2\,\text{K}$). Karena refrigeran lebih dingin memiliki massa jenis cairan sedikit lebih tinggi dan menghasilkan lebih sedikit *flash gas*, kapasitas nyata naik sekitar $1\text{–}1{,}5\%$ per kenaikan $1\,\text{K}$ *subcooling*. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor koreksi *subcooling* $K_{\text{sc}}$, *subcooling* desain $\Delta T_{\text{sc}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_{\text{katup,akt}} = Q_{\text{katalog}} \times K_{\text{sc}} \times K_{\Delta p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah TXV berkapasitas katalog $20\,\text{kW}$ (rating $\Delta T_{\text{sc}} = 4\,\text{K}$) bekerja dengan *subcooling* aktual $10\,\text{K}$ ($K_{\text{sc}} \approx 1{,}07$) → hasil: kapasitas katup aktual meningkat menjadi $21{,}4\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis penyebab hilangnya *subcooling* di lapangan berada di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam prosedur seleksi TXV pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan *subcooling* tinggi ($15\,\text{K}$ dari SLHX) sehingga memilih katup terlalu besar (*oversized*).</p>
  </details>

  <details>
  <summary><h3>B. Dampak Beda Tekanan Aktual ($\Delta p$) Melintasi Orifice Katup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penurunan tekanan kondensasi atau rugi tekan pipa cairan memangkas kapasitas katup ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rasio kapasitas katup menggunakan akar beda tekanan $\sqrt{\Delta p_{\text{akt}}/\Delta p_{\text{std}}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Laju aliran fluida cairan melewati *orifice* sebanding dengan $\sqrt{\Delta p}$. Oleh sebab itu, *liquid line* yang terlalu panjang atau naik vertikal (rugi hidrostatis) menurunkan $\Delta p$ dan mengecilkan kapasitas efektif katup. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan masuk katup $p_{\text{in}} = p_k - \Delta p_{\text{pipa}}$, tekanan evaporasi $p_e$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p_{\text{akt}} = p_k - \Delta p_{\text{pipa}} - p_e$ dan $K_{\Delta p} \approx \sqrt{\frac{\Delta p_{\text{akt}}}{\Delta p_{\text{std}}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>TXV dirating pada $\Delta p_{\text{std}} = 10\,\text{bar}$, namun pada kondisi malam dingin $\Delta p_{\text{akt}} = 6{,}4\,\text{bar}$ → hasil: $K_{\Delta p} = \sqrt{0{,}64} = 0{,}80$ (kapasitas katup turun $20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan akar berlaku bila cairan masuk bebas dari *flash gas*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa kontrol *head pressure* (Bab 4.E) penting bagi TXV.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $p_k$ kondensor langsung sebagai $p_{\text{in}}$ tanpa mengurangkan rugi *filter drier* dan *riser* cairan.</p>
  </details>

  <details>
  <summary><h3>C. Mencegah Flash Gas Sebelum Katup Ekspansi Akibat Rugi Tekan Cairan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung apakah *subcooling* tersedia cukup untuk menutupi penurunan tekanan pipa vertikal dan aksesori *liquid line*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi margin *subcooling* minimum untuk pipa cairan yang naik ke lantai atas.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kenaikan vertikal pipa cairan sebesar $10\,\text{m}$ menurunkan tekanan hidrostatis sekitar $\rho_l g h$. Bila tekanan turun di bawah tekanan jenuh suhu cairan tersebut, *flash gas* akan muncul di depan katup dan mengacaukan kapasitasnya. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi naik vertikal $h$ (m), rugi tekan aksesoris $\Delta p_{\text{aks}}$ (kPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p_{\text{total,liq}} = \rho_l g h + \Delta p_{\text{gesek}} + \Delta p_{\text{drier/solenoid}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R134a cair ($\rho_l = 1180\,\text{kg/m}^3$) naik vertikal $12\,\text{m}$ ke evaporator di lantai atas → hasil: kehilangan tekanan hidrostatis saja $1180(9{,}81)(12) = 138{,}9\,\text{kPa}$ ($1{,}39\,\text{bar}$), setara sekitar $4{,}5\,\text{K}$ *subcooling* wajib sebelum naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hitungan khusus pipa cairan naik (*liquid riser*).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan tata letak perpipaan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kondensor di lantai dasar dan evaporator di lantai 5 tanpa menambah *subcooling* memadai.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur Lima Langkah Memilih Ukuran TXV/EEV dari Katalog</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur seleksi sistematis dari data beban hingga pemilihan kode *orifice* aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengikuti urutan pemilihan TXV/EEV tanpa melewatkan satu pun faktor koreksi.</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah: (1) tentukan jenis refrigeran dan kapasitas evaporator $Q_L$, (2) tetapkan $T_{\text{evap}}$ dan $T_{\text{kond}}$, (3) hitung $\Delta p_{\text{akt}}$ bersih setelah rugi *liquid line*, (4) perhitungkan *subcooling* di depan katup, (5) pilih ukuran *orifice* sehingga $Q_L$ berada di kisaran $70\text{–}95\%$ kapasitas ter-koreksi katup. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor beban aman (*load factor*: $0{,}70\text{–}0{,}95$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_{\text{katalog,perlu}} = \frac{Q_L}{K_{\text{sc}} \cdot K_{\Delta p}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koil $Q_L = 18\,\text{kW}$ dengan $K_{\text{sc}} = 1{,}05$ dan $K_{\Delta p} = 0{,}85$ → hasil: perlu memilih katup berkapasitas katalog $\approx 18 / (1{,}05\times 0{,}85) = 20{,}2\,\text{kW}$ (bukan $18\,\text{kW}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi seleksi umum lintas pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Diuji kembali dalam latihan berangka Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih katup berdasarkan nama nominal AC (mis. 'TXV 5 TR') tanpa mencocokkan suhu kerja dan beda tekanannya.</p>
  </details>

  <details>
  <summary><h3>E. Superheat Total versus Superheat Evaporator</h3></summary>
  <p><strong>Catatan:</strong> Membedakan *evaporator superheat* (yang dibaca TXV/EEV) dari *total/compressor superheat* di pintu masuk kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kenaikan suhu tambahan di sepanjang *suction line* dan dampaknya terhadap kompresor.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan suhu di *suction line* tidak meningkatkan kapasitas pendinginan berguna ruangan, tetapi langsung menaikkan suhu isap dan suhu buang kompresor serta menurunkan laju massa (volume spesifik gas membesar). Rujukan inti: [S3] (Bab 11), [S4] (Bab 15).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Evaporator superheat* $\Delta T_{\text{sh,evap}}$ ($4\text{–}7\,\text{K}$), *suction line heat gain* $\Delta T_{\text{sl}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta T_{\text{sh,total}} = \Delta T_{\text{sh,evap}} + \Delta T_{\text{sl}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika *evaporator superheat* di ujung koil adalah $5\,\text{K}$ dan pipa isap sepanjang $15\,\text{m}$ menyerap panas ruangan sehingga suhu naik $7\,\text{K}$ → hasil: *total superheat* di kompresor menjadi $12\,\text{K}$ (batas aman umumnya $\le 15\text{–}20\,\text{K}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian *oil return* di ruang mesin (Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis isolasi *suction line* di Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira isolasi *suction line* tipis tidak masalah selama katup ekspansi sudah menyetel *superheat* evaporator dengan benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Distribusi Refrigeran pada Multi-Sirkuit Evaporator</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara memastikan pembagian refrigeran dua fasa yang merata ke seluruh sirkuit paralel koil.</p>

  <details>
  <summary><h3>A. Fungsi dan Konstruksi Distributor Refrigeran (Venturi vs Nozzle)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana campuran cair-uap diaduk menjadi kabut homogen sebelum dibagi ke pipa *feeder*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa pipa *header* lurus tidak cocok untuk membagi campuran dua fasa setelah katup ekspansi.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah melewati TXV/EEV, aliran berupa campuran dua fasa (cair dan *flash gas*). Gravitasi akan memisahkan cairan ke bawah bila masuk *header* mendatar. Distributor mempercepat aliran melalui *orifice/venturi* untuk menyeragamkan pembagian ke tiap pipa *feeder*. Rujukan inti: [S2] (Bab 2), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Distributor body*, *nozzle/orifice*, pipa *feeder* (*capillary leads*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi tekan tipikal pada *distributor* + *feeder*: $1{,}0\text{–}1{,}7\,\text{bar}$ (selalu wajib diiringi *external equalizer* TXV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah evaporator $6$-sirkuit memakai distributor venturi berdiameter *orifice* sesuai beban $30\,\text{kW}$ → hasil: tiap sirkuit menerima tepat $5{,}0\,\text{kW}$ campuran homogen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemasangan pipa keluar TXV langsung ke distributor harus sependek mungkin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan syarat *external equalizer* pada Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung keluaran TXV dengan belokan panjang mendatar sebelum masuk distributor sehingga cairan dan gas terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Panjang dan Geometri Pipa Feeder</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pentingnya kesamaan panjang dan rugi tekan di semua pipa cabang distributor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang pemasangan pipa *feeder* agar tidak terjadi *maldistribution*.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh pipa *feeder* yang keluar dari distributor menuju sirkuit koil harus memiliki diameter <strong>sama</strong> dan panjang <strong>sama</strong> (kelebihan panjang digulung rapi bila perlu) agar rugi gesekan seimbang. Rujukan inti: [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang pipa *feeder* $L_f$ (tipikal $0{,}5\text{–}1{,}2\,\text{m}$), diameter luar (umumnya $3/16$ atau $1/4\,\text{inci}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keseimbangan: $L_{f1} = L_{f2} = \dots = L_{fN}$ dan dipasang simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada koil 8-sirkuit, 2 pipa *feeder* dipotong pendek $0{,}4\,\text{m}$ sementara 6 lainnya $1{,}0\,\text{m}$ → hasil: dua sirkuit pendek kebanjiran cairan, sementara 6 sirkuit lainnya kelaparan (*starved*) sehingga kapasitas koil turun tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya prinsip tata letak pipa cabang evaporator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan desain koil DX di Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong pipa *feeder* sependek mungkin per posisi baris sehingga panjangnya tidak seragam.</p>
  </details>

  <details>
  <summary><h3>C. Orientasi Pemasangan Distributor dan Risiko Maldistribusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemasangan vertikal ke atas/bawah lebih baik daripada horizontal untuk keseragaman cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi risiko *maldistribution* akibat gravitasi pada instalasi distributor horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan distributor secara vertikal (mengarah langsung ke atas atau ke bawah) menjaga efek gravitasi seragam di sekeliling lubang keluar *feeder*. Pada instalasi horizontal, lubang bawah cenderung mendapat cairan lebih banyak daripada lubang atas. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi sumbu distributor (vertikal vs horizontal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas orientasi: vertikal penuh paling seragam; jika terpaksa horizontal, pastikan kecepatan aliran tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Distributor 4-sirkuit dipasang mendatar pada beban parsial rendah ($30\%$) → hasil: 2 sirkuit bawah mengalami *flooding* (berpotensi membasahi *sensing bulb*), sedangkan 2 sirkuit atas membeku sebagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pengoperasian pada sistem berbeban variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan beberapa pabrikan memakai EEV terpisah per sirkuit besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sambungan TXV ke distributor melalui siku tajam $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Dampak Maldistribusi Aliran Udara terhadap Keseimbangan Sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa distribusi udara yang tidak merata juga dapat merusak keseimbangan penguapan antar-sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana *dead spot* udara pada satu sisi koil memicu sinyal *superheat* menyesatkan.</p>
  <h4>Poin bahasan</h4>
  <p>Bila kecepatan udara di sisi bawah koil jauh lebih rendah dari atas, cairan di sirkuit bawah tidak habis menguap sementara sirkuit atas menjadi sangat *superheated*. Gabungan keduanya di *header* isap bisa menipu *sensing bulb* TXV. Rujukan inti: [S1] (Bab 42), [S4] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kecepatan muka udara ($\pm 15\%$ batas toleransi baik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi: pasang *baffle* perata udara atau transisi *ducting* landai di depan koil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu sisi koil DX terhalang separuh oleh filter kotor, sirkuit yang tertutup mengirim cairan ke *header* sementara sirkuit terbuka panas → hasil: pembacaan *superheat* rata-rata tampak normal, namun kompresor tetap menerima tetesan cair.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pembersihan filter dibahas di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sisi udara Bab 2.C dengan sisi refrigeran Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kalibrasi TXV saat masalah sebenarnya adalah aliran udara tidak merata di permukaan koil.</p>
  </details>

  <details>
  <summary><h3>E. Header Isap (Suction Header) untuk Sirkuit Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengulas desain pengumpulan kembali uap *superheated* dari semua sirkuit menuju satu *suction line* utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih tata letak *header* keluar yang memudahkan pengembalian oli ke kompresor.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh keluaran sirkuit harus bertemu di *header* isap dengan kemiringan dan ukuran yang mencegah terkumpulnya genangan oli di bagian bawah *header*. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa pengumpul (*suction header*), sambungan keluar di sisi bawah/tengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Desain *header*: kecepatan aliran di ujung pengumpul tetap cukup membawa kabut oli ke pipa isap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada koil besar dengan dua *manifold* vertikal, menghubungkan keluaran dari atas langsung ke bawah lewat *trap* terlalu dalam → hasil: oli menumpuk dan terhisap mendadak dalam jumlah besar (*oil slug*).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlanjut ke perancangan jalur pipa utama di Bab 12–13.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 12 (*Suction Line* dan *Oil Return*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan *sensing bulb* TXV hanya pada salah satu cabang pipa sirkuit alih-alih di pipa utama setelah *header*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Perpipaan Refrigeran: Suction Line dan Discharge Line</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada aturan perancangan ukuran pipa, batas rugi tekan, dan kecepatan minimum pengembalian oli pada *suction line* dan *discharge line*.</p>

  <details>
  <summary><h3>A. Fungsi dan Batas Rugi Tekan pada Suction Line</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa rugi tekan sekecil $1\,\text{bar}$ di *suction line* jauh lebih merusak COP daripada di *liquid line*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan batas rugi tekan desain standar untuk pipa isap (setara $\Delta T_{\text{sat}} \le 1\text{–}2\,\text{K}$).</p>
  <h4>Poin bahasan</h4>
  <p>Uap di *suction line* bertekanan rendah dan bervolume spesifik besar. Penurunan tekanan sekecil apa pun langsung menurunkan massa jenis uap yang masuk kompresor, memangkas kapasitas sistem, dan menaikkan daya per TR. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang ekuivalen pipa $L_{\text{eq}}$ (termasuk katup & *elbow*), penurunan suhu saturasi ekuivalen $\Delta T_{\text{sat}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar desain *suction line* (halokarbon): $\Delta T_{\text{sat}} \le 1{,}0\text{–}1{,}5\,\text{K}$ (sekitar $0{,}2\text{–}0{,}3\,\text{bar}$ pada AC R410A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rugi tekan *suction line* naik setara $3\,\text{K}$ akibat pipa terlalu kecil/panjang → hasil: kapasitas pendinginan kompresor turun sekitar $8\text{–}10\%$ sementara rasio tekanan naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel gesekan Darcy-Weisbach penuh per ukuran inci (ada di handbook ASHRAE).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keseimbangan antara rugi tekan dan kecepatan oli di Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung pipa isap menggunakan diameter lebih kecil dari *stub* kompresor pada jalur panjang.</p>
  </details>

  <details>
  <summary><h3>B. Kecepatan Minimum Pengembalian Oli (Oil Return Velocity)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bawah kecepatan gas di pipa horizontal dan vertikal naik (*suction riser*) agar oli kembali ke kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah pipa yang sudah memenuhi batas rugi tekan masih aman membawa oli pada beban minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Oli pelumas ikut bersirkulasi bersama refrigeran. Pada pipa horizontal, gas cukup bergerak $\ge 3{,}8\,\text{m/s}$; pada *suction riser* vertikal naik melawan gravitasi, gas wajib mencapai $\ge 7{,}6\,\text{m/s}$ (tipikal halokarbon). Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan uap minimum horizontal ($v_{h,\min} \approx 3{,}8\,\text{m/s}$), vertikal naik ($v_{v,\min} \approx 7{,}6\,\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kecepatan: $v = \frac{\dot{m}}{\rho_v A}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa isap vertikal dipilih besar demi rugi tekan rendah sehingga kecepatannya hanya $4{,}0\,\text{m/s}$ saat beban penuh → hasil: gagal menarik oli naik ke kompresor; wajib diperkecil satu ukuran atau memakai *double suction riser*.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk refrigeran *miscible oil* (halokarbon); amonia tidak larut oli sehingga butuh *oil pot* pemisah.</p>
  <h4>Keterkaitan</h4>
  <p>Kritsal untuk sistem dengan kompresor *variable speed*/*unloading*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain ukuran pipa hanya dari beban $100\%$ tanpa mengecek apakah oli masih terbawa pada beban minimum $30\%$.</p>
  </details>

  <details>
  <summary><h3>C. Desain P-Trap dan Double Suction Riser untuk Beban Variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja dua pipa paralel vertikal yang menjaga kecepatan gas naik saat beban turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggambar konsep kerja *P-trap* dan *double suction riser* pada kondensor di atap.</p>
  <h4>Poin bahasan</h4>
  <p>Pada *double suction riser*, pipa kecil (ukuran beban minimum) selalu aktif; pipa besar dilengkapi *P-trap* di bawah. Saat beban rendah, oli menggenang menutup *trap* pipa besar sehingga seluruh uap mengalir cepat melewati pipa kecil dan membawa oli naik. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*P-trap* oli (setiap kenaikan $4\text{–}6\,\text{m}$), pipa kecil (*minimum load riser*), pipa besar (*full load riser*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan *suction line* horizontal: turun $5\text{–}10\,\text{mm/m}$ ($0{,}5\text{–}1\%$) menuju kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit split dengan evaporator $10\,\text{m}$ di bawah kompresor memiliki 2 *P-trap* (tiap $5\,\text{m}$) dan *riser* ganda → hasil: oli kembali lancar bahkan saat kompresor turun ke $30\%$ beban.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinggi *trap* dijaga serendah mungkin agar tidak menampung terlalu banyak oli.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan prinsip *oil return* Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat *P-trap* terlalu dalam di ruang mesin sehingga menampung literan oli yang mengosongkan karter kompresor.</p>
  </details>

  <details>
  <summary><h3>D. Isolasi Termal Suction Line dan Pencegahan Kondensasi Luar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi ganda isolasi pipa isap: mencegah tetesan air (*sweating*) dan membatasi *superheat* tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih ketebalan isolasi busa elastomerik sel tertutup untuk jalur *suction line*.</p>
  <h4>Poin bahasan</h4>
  <p>Karena suhu permukaan luar *suction line* jauh di bawah titik embun udara ruang, isolasi sel tertutup (*closed-cell elastomeric foam*) dengan *vapor barrier* rapat wajib dipasang dari ujung evaporator hingga kompresor. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal isolasi (umumnya $13\text{–}25\,\text{mm}$ untuk AC; $25\text{–}50\,\text{mm}$ untuk *freezer*), konduktivitas $\lambda \approx 0{,}034\text{–}0{,}038\,\text{W/m}\cdot\text{K}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh sambungan, katup, dan *flange* tertutup rapat tanpa celah uap air (*vapor seal*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa isap AC bersuhu $8^\circ\text{C}$ melintasi plafon lembap bersuhu $32^\circ\text{C}$ ($T_{\text{dp}} = 26^\circ\text{C}$) tanpa isolasi → hasil: air kondensat menetes terus merusak plafon dan menaikkan *total superheat*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ketebalan isolasi anti-kondensasi penuh (terkait konduksi silinder).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bahasan *total superheat* Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai isolasi sel terbuka (*open-cell*) yang menyerap kelembapan dan kehilangan daya sekatnya.</p>
  </details>

  <details>
  <summary><h3>E. Discharge Line: Rugi Tekan, Vibrasi, dan Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran *discharge line* (gas panas bertekanan tinggi), peredaman getaran, dan *oil separator*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan batas rugi tekan *discharge line* dan keperluan *muffler/vibration eliminator*.</p>
  <h4>Poin bahasan</h4>
  <p>*Discharge line* membawa gas panas ($70\text{–}100^\circ\text{C}$). Batas rugi tekannya setara $\Delta T_{\text{sat}} \le 1\text{–}2\,\text{K}$. Pipa ini harus memakai *U-loop* atau *vibration eliminator* fleksibel agar getaran kompresor tidak meretakkan sambungan patri di kondensor. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu *discharge* $T_2$, kecepatan gas *discharge* (tipikal $5\text{–}15\,\text{m/s}$), *discharge muffler*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pipa *discharge* tidak boleh diisolasi kecuali untuk perlindungan luka bakar (*personnel protection*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor ditempatkan di atap $8\,\text{m}$ di atas kompresor → hasil: wajib pasang *check valve* di dekat kondensor dan *oil trap* di pangkal *discharge riser* agar cairan tidak mengalir balik ke kepala kompresor saat mati.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis getaran harmonik penuh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan perpipaan refrigeran utama sebelum masuk ke *liquid line* dan aksesori.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung *discharge line* kaku tanpa lengkungan ekspansi termal atau pengaman getaran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Liquid Line dan Aksesori Pengaman Sirkuit</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi jalur ketiga perpipaan—*liquid line*—beserta aksesori penting seperti *filter drier*, *sight glass*, dan katup solenoid.</p>

  <details>
  <summary><h3>A. Sizing Liquid Line untuk Kecepatan Rendah dan Bebas Flash Gas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas kecepatan cairan agar tidak terjadi *water hammer* atau kebisingan saat katup solenoid menutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa kecepatan aliran cairan pada *liquid line* ($0{,}5\text{–}1{,}5\,\text{m/s}$).</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari *suction line*, kecepatan cairan di *liquid line* justru dijaga rendah ($\le 1{,}5\,\text{m/s}$) untuk meminimalkan rugi tekan dan mencegah kejut hidrolik ketika *solenoid valve* menutup mendadak. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan cairan desain $v_l \approx 0{,}5\text{–}1{,}5\,\text{m/s}$, rugi tekan setara $\Delta T_{\text{sat}} \le 0{,}5\text{–}1{,}0\,\text{K}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_l = \frac{\dot{m}}{\rho_l A}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aliran R134a cair $\dot{m} = 0{,}25\,\text{kg/s}$ ($\rho_l = 1180\,\text{kg/m}^3$) melalui pipa ID $16\,\text{mm}$ ($A = 2{,}01\times 10^{-4}\,\text{m}^2$) → hasil: $v_l = 1{,}05\,\text{m/s}$ (berada di zona desain aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung transien gelombang *water hammer* penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi hitungan *subcooling margin* Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecilkan pipa cairan secara ekstrem karena menganggap pompa tidak terpengaruh sehingga memicu *flash gas* sebelum TXV.</p>
  </details>

  <details>
  <summary><h3>B. Filter Drier pada Liquid Line: Kapasitas Air dan Asam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran *molecular sieve* dan *activated alumina* dalam melindungi lubang sempit TXV/EEV dari kelembapan dan serpihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih ukuran *filter drier* berdasarkan kapasitas pendinginan dan batas rugi tekan bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Kelembapan sisa yang membeku di dalam *orifice* TXV/EEV langsung menyumbat aliran refrigeran; asam hasil reaksi panas merusak lilitan motor hermetik. *Filter drier* tipe *core* (bisa diganti) dipakai untuk sistem besar. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyerap uap air (*molecular sieve*), penyerap asam (*activated alumina*), ukuran filtrasi ($20\text{–}40\,\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas rugi tekan awal *filter drier* bersih: $\Delta p \le 0{,}1\text{–}0{,}2\,\text{bar}$ (ganti bila $\Delta p \ge 0{,}5\,\text{bar}$ atau muncul gelembung).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah *filter drier* di *liquid line* terasa dingin di sisi keluar dibanding sisi masuknya → hasil: indikasi kuat terjadi penyumbatan parsial dan ekspansi prematur di dalam *drier*.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penggantian *drier* pasca *burnout* kompresor dibahas di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi komponen ekspansi Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang *filter drier* terbalik melawan arah panah aliran sehingga butiran pengering pecah masuk ke katup.</p>
  </details>

  <details>
  <summary><h3>C. Sight Glass dan Indikator Kelembapan (Moisture Indicator)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca kaca pengintai tepat di hulu katup ekspansi untuk memastikan pasokan cairan jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan arti gelembung pada *sight glass* dan perubahan warna indikator kelembapan.</p>
  <h4>Poin bahasan</h4>
  <p>*Sight glass* dipasang sesudah *filter drier* dan sedekat mungkin dengan katup ekspansi. Indikator warna (umumnya hijau = kering, kuning = basah) memantau kadar air (ppm) dalam refrigeran. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status cairan jernih (*clear column*) vs gelembung (*flash gas*), warna indikator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi dasar: gelembung muncul terus-menerus = *subcooling* hilang / kurang muatan / *drier* mampet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gelembung singkat yang muncul selama $3\text{–}5\,\text{detik}$ saat kompresor baru menyala atau suhu luar turun cepat → hasil: kondisi transien normal, bukan otomatis kekurangan refrigeran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pemeriksaan *subcooling* kuantitatif (Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi visual pasokan cairan ke TXV/EEV.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menambah refrigeran setiap kali melihat satu gelembung di *sight glass* tanpa mengukur tekanan dan *subcooling*.</p>
  </details>

  <details>
  <summary><h3>D. Liquid Line Solenoid Valve (LLSV) dan Sistem Pump-Down</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penggunaan katup solenoid tepat sebelum TXV untuk mencegah perpindahan cairan saat kompresor mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan urutan kerja *pump-down* otomatis pada sistem ruang dingin komersial.</p>
  <h4>Poin bahasan</h4>
  <p>Saat termostat ruang dingin tercapai, listrik ke LLSV diputus sehingga aliran cairan ke evaporator berhenti; kompresor tetap menyala beberapa detik menyedot sisa uap di evaporator hingga *low pressure switch* memutus arus kompresor. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LLSV (*normally closed*), sakelar tekanan rendah (*LPS*), katup *receiver*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang LLSV sedekat mungkin ke katup ekspansi agar sisa volume cairan terjebak seminimal mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang dingin $-18^\circ\text{C}$ memakai LLSV + *pump-down* otomatis → hasil: evaporator kosong dari cairan saat mati sehingga kompresor aman dari *liquid slugging* saat *start-up* berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkabelan listrik kontrol *pump-down* ada di buku kelistrikan HVAC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peran *receiver* pada Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang LLSV jauh di ruang mesin di pangkal *liquid line* sehingga sisa cairan sepanjang $20\,\text{m}$ tetap merembes ke evaporator.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Aturan Tata Letak Tiga Jalur Pipa Refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sasaran teknis masing-masing jalur (*suction*, *discharge*, *liquid*) dalam satu daftar periksa desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengulas cepat satu skema pemipaan refrigeran terhadap batas kecepatan, rugi tekan, isolasi, dan kemiringan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiga jalur memiliki prioritas berbeda: *liquid line* (cepat rendah, bebas *flash gas*), *suction line* (rugi tekan rendah, kecepatan oli cukup, berisolasi penuh), dan *discharge line* (tahan getaran, aman dari arus balik cairan). Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 3 jalur: *liquid*, *suction*, *discharge*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan audit cepat: cek $\Delta T_{\text{sat}}$, $v_{\min}$, isolasi, *trap* oli, dan dukungan klem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skema ruang dingin mencantumkan isolasi penuh pada *discharge line* tetapi melupakan *P-trap* pada *suction riser* $8\,\text{m}$ → hasil: <strong>revisi</strong> (lepas isolasi *discharge*, tambahkan *P-trap* pada *suction*).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup bahasan perpipaan sebelum studi kasus Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan pipa *suction* berisolasi rapat menempel langsung ke pipa *discharge* panas tanpa jarak pemisah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Perancangan Komponen Terintegrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca melalui tiga skenario seleksi evaporator, kondensor, katup ekspansi, dan pipa secara terpadu.</p>

  <details>
  <summary><h3>A. Kasus 1: Ruang Dingin Sayur $15\,\text{kW}$ (Air-Cooled + TXV)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun spesifikasi lengkap sisi penukar panas dan katup ekspansi untuk ruang dingin $+2^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kapasitas kondensor, laju massa, pemilihan FPI koil, dan ukuran TXV.</p>
  <h4>Poin bahasan</h4>
  <p>Data: $Q_L = 15\,\text{kW}$, $T_{\text{evap}} = -4^\circ\text{C}$, $T_{\text{kond}} = 45^\circ\text{C}$, R448A/R134a setara $\text{COP} = 3{,}0$, $T_{\text{amb}} = 35^\circ\text{C}$, *subcooling* $6\,\text{K}$. Rujukan inti: [S1] (Bab 39), [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter hasil: $Q_H$, $Q_a$, FPI koil, tipe TXV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_H = Q_L(1 + 1/\text{COP})$ dan $Q_a = Q_H / (\rho_a c_{pa} \Delta T_a)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beban kondensor $Q_H = 15(1 + 1/3) = 20{,}0\,\text{kW}$; dengan $\Delta T_a = 10\,\text{K}$ → hasil: butuh debit udara kondensor $Q_a = 1{,}73\,\text{m}^3/\text{s}$, evaporator *finned coil* $6\,\text{FPI}$ ber-*heater defrost*, serta TXV *external equalizer*.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan nomor seri kompresor di luar cakupan kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1.C, 2.B, 4.D, dan 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koil AC $12\,\text{FPI}$ tanpa *defrost* untuk ruang dingin $+2^\circ\text{C}$ ($T_{\text{evap}} = -4^\circ\text{C}$).</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Chiller Perkantoran $350\,\text{kW}$ (Water-Cooled + EEV)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tipe penukar panas, debit air dingin dan air kondensor, serta *controller* EEV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju aliran air evaporator dan kondensor untuk *chiller* $100\,\text{TR}$.</p>
  <h4>Poin bahasan</h4>
  <p>Data: $Q_L = 350\,\text{kW}$, $\text{COP} = 5{,}0$, $\Delta T_w = 5\,\text{K}$ di evaporator ($12^\circ\text{C} \to 7^\circ\text{C}$) maupun kondensor ($30^\circ\text{C} \to 35^\circ\text{C}$). Rujukan inti: [S1] (Bab 39, 42).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit air evaporator $\dot{m}_{w,e}$, debit air kondensor $\dot{m}_{w,c}$, beban $Q_H$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_H = Q_L(1 + 1/\text{COP})$ dan $\dot{m}_w = Q / (4{,}18 \Delta T_w)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil hitung: $\dot{m}_{w,e} = 350 / 20{,}9 = 16{,}75\,\text{L/s}$; beban kondensor $Q_H = 350(1{,}2) = 420\,\text{kW}$ → hasil: debit air menara pendingin $\dot{m}_{w,c} = 420 / 20{,}9 = 20{,}10\,\text{L/s}$, menggunakan *shell-and-tube* + EEV *stepper* dengan sensor tekanan/suhu digital.</p>
  <h4>Batas Cakupan</h4>
  <p>Kapasitas pompa dan rugi gesek pipa air dibahas di bidang hidrolika/Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.C, 5.A, dan 8.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan debit air pompa yang sama antara evaporator dan kondensor tanpa memperhitungkan $20\%$ tambahan panas kompresor.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Pipa Vertikal Jarak Jauh Gedung Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kebutuhan *subcooling* tambahan pada *liquid riser* $18\,\text{m}$ dan *double suction riser*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi penurunan tekanan hidrostatis dan margin *subcooling* pada instalasi bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Unit kondensor R134a di lantai dasar memompa cairan setinggi $h = 18\,\text{m}$ ke koil lantai 6. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa jenis cairan $\rho_l = 1180\,\text{kg/m}^3$, rugi aksesoris $\Delta p_{\text{aks}} = 30\,\text{kPa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p_{\text{liq}} = \rho_l g h + \Delta p_{\text{aks}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan tekanan hidrostatis $1180(9{,}81)(18) = 208{,}4\,\text{kPa}$ ditambah aksesori $30\,\text{kPa}$ → hasil: total rugi $238{,}4\,\text{kPa}$ ($2{,}38\,\text{bar}$), memerlukan *subcooling* minimum $\ge 7\text{–}8\,\text{K}$ di keluaran kondensor agar bebas *flash gas*.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol sistem VRF penuh untuk banyak *indoor unit* berada di Buku 54.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10.C dan Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menambah *subcooling* sebesar $2\,\text{K}$ sehingga cairan mendidih di tengah pipa naik sebelum mencapai lantai 6.</p>
  </details>

  <details>
  <summary><h3>D. Validasi Energi dan Neraca Massa Lintas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi hitungan ketiga studi kasus menggunakan uji hukum pertama dan kewajaran COP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah angka $Q_L$, $W_{\text{komp}}$, dan $Q_H$ saling menutup sempurna.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap desain yang valid wajib memenuhi $Q_H = Q_L + W_{\text{komp}}$ serta laju aliran massa refrigeran yang konsisten di ketiga komponen (kecuali ada ekstraksi *economizer*). Rujukan inti: [S3] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan neraca energi (target $0\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_H - (Q_L + W_{\text{komp}}) = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kasus 2, $Q_L = 350\,\text{kW}$, daya kompresor $W = 70\,\text{kW}$, maka $Q_H$ wajib tepat $420\,\text{kW}$ → hasil: jika brosur kondensor mencantumkan kapasitas buang hanya $380\,\text{kW}$, spesifikasi ditolak (<strong>revisi</strong>).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji keseimbangan dasar pada kondisi tunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi disiplin verifikasi sebelum masuk ke bab pengukuran dan latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka kapasitas evaporator dan kondensor dari dua kondisi uji berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Desain Sisi Penukar Panas dan Katup</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist 8 parameter wajib sebelum menandatangani daftar komponen proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaudit kelengkapan desain evaporator, kondensor, TXV/EEV, dan pipa secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan parameter: (1) FPI sesuai risiko *frost*, (2) kapasitas kondensor memakai $Q_H = Q_L + W$, (3) kapasitas *receiver* cukup ($\le 80\%$ penuh), (4) tipe *equalizer* TXV sesuai rugi tekan, (5) margin *subcooling* mengatasi *liquid riser*, (6) panjang *feeder* seragam, (7) kecepatan *suction* cukup untuk oli, (8) isolasi *suction* rapat. Rujukan inti: [S1] (Bab 39, 42), [S2] (Bab 2), [S3] (Bab 11), [S4] (Bab 12, 14, 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status lolos/revisi tiap butir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rilis: seluruh $8/8$ parameter wajib terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meninjau proyek ruang dingin dan menemukan butir (4) belum terpenuhi (koil ber-distributor masih memakai TXV *internal equalizer*) → hasil: tahan pesanan hingga diganti ke *external equalizer*.</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist seleksi desain, bukan checklist servis lapangan (Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian studi kasus sebelum bab instrumentasi dan latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi *receiver* dan margin *subcooling* saat memesan komponen terpisah (*split component*).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Instrumentasi, Pembacaan Parameter, dan Uji Fungsi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas titik pengukuran dasar untuk memastikan evaporator, kondensor, dan katup ekspansi bekerja sesuai rancangan saat uji awal.</p>

  <details>
  <summary><h3>A. Titik Ukur Tekanan dan Suhu Kritis untuk Superheat/Subcooling</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lokasi pemasangan *pressure port* dan *temperature clamp* yang benar di dekat komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi empat titik ukur minimal untuk memverifikasi kinerja katup ekspansi dan kondensor.</p>
  <h4>Poin bahasan</h4>
  <p>Empat titik wajib: (1) tekanan isap dekat keluaran evaporator, (2) suhu pipa isap di posisi *sensing bulb*, (3) tekanan cair dekat keluaran kondensor, (4) suhu pipa cairan sebelum katup ekspansi. Rujukan inti: [S2] (Bab 2), [S4] (Bab 18).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manifold gage digital, sensor suhu pipa tipe *pipe-clamp*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta T_{\text{sh}} = T_1 - T_{\text{sat}}(p_1)$ dan $\Delta T_{\text{sc}} = T_{\text{sat}}(p_3) - T_3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembacaan R134a menunjukkan $p_1$ setara $T_{\text{sat}} = 4{,}0^\circ\text{C}$, $T_1 = 9{,}5^\circ\text{C}$, $p_3$ setara $44{,}0^\circ\text{C}$, dan $T_3 = 38{,}0^\circ\text{C}$ → hasil: *superheat* $5{,}5\,\text{K}$ dan *subcooling* $6{,}0\,\text{K}$ (sesuai desain).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata cara perbaikan kebocoran atau *charging* penuh (milik Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan validasi antara teori Bab 10 dan pengujian lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu *suction line* langsung di sebelah katup *service* kompresor untuk mengestimasi *superheat* evaporator.</p>
  </details>

  <details>
  <summary><h3>B. Menghindari Galat Pembacaan Sensor Suhu Pipa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh pasta termal, isolasi sementara, dan ketelitian termokopel terhadap hasil *superheat*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menekan galat pengukuran suhu pipa hingga di bawah $\pm 0{,}5\,\text{K}$.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor yang dijepit ke pipa tembaga kotor atau tanpa selubung isolasi akan terpengaruh suhu udara sekitar sehingga membaca terlalu tinggi pada pipa dingin atau terlalu rendah pada pipa cairan hangat. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian sensor ($\pm 0{,}2\text{–}0{,}5\,\text{K}$), pasta konduktif (*thermal grease*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan oksida tembaga $\to$ oles pasta termal $\to$ jepit kuat $\to$ bungkus isolasi busa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ujung termokopel yang terbuka tanpa isolasi di ruang mesin $38^\circ\text{C}$ membaca suhu pipa isap $13^\circ\text{C}$ alih-alih $9^\circ\text{C}$ → hasil: *superheat* tampak $9\,\text{K}$ padahal aslinya $5\,\text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur dasar pengukuran parameter.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berpengaruh pada kalibrasi EEV (Bab 8.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca suhu menggunakan termometer inframerah ke permukaan pipa tembaga mengkilap (emisivitas rendah menyebabkan galat besar).</p>
  </details>

  <details>
  <summary><h3>C. Uji Selisih Temperatur Udara/Air (Delta-T) Lintas Koil</h3></summary>
  <p><strong>Catatan:</strong> Mengukur $\Delta T$ sisi fluida sekunder sebagai verifikasi cepat kinerja evaporator dan kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kewajaran *airflow* evaporator dan kondensor dari rentang $\Delta T$ tipikal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sistem AC koil DX, selisih suhu udara masuk-keluar normal berkisar $8\text{–}12\,\text{K}$; pada *chiller* air dingin standar berkisar $4\text{–}6\,\text{K}$. Nilai terlalu besar mengindikasikan aliran udara/air terlalu kecil. Rujukan inti: [S1] (Bab 39, 42).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\text{udara}} = T_{\text{in}} - T_{\text{out}}$, $\Delta T_{\text{air}} = T_{w,\text{in}} - T_{w,\text{out}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji silang: $\dot{m}_w = Q / (4{,}18 \Delta T_w)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller $350\,\text{kW}$ dirancang dengan $\Delta T_w = 5\,\text{K}$, tetapi terukur $\Delta T_w = 8\,\text{K}$ → hasil: indikasi kuat debit pompa air kurang dari $65\%$ desain (kemungkinan *strainer* kotor atau katup tertutup sebagian).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas diagnostik awal; penyelesaian perawatan detail ada di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi desain Bab 14.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu udara keluar koil hanya di satu sudut kecil grille.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Kestabilan Operasi TXV/EEV Saat Perubahan Beban</h3></summary>
  <p><strong>Catatan:</strong> Mengamati grafik tren *superheat* selama 15–30 menit untuk memastikan tidak ada *hunting* berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan fluktuasi normal $\pm 0{,}5\text{–}1\,\text{K}$ dari *hunting* destruktif $\pm 4\text{–}6\,\text{K}$.</p>
  <h4>Poin bahasan</h4>
  <p>Katup yang dipilih dengan ukuran tepat akan segera meredam gangguan (seperti buka pintu ruang dingin) dan kembali tenang dalam beberapa menit. Osilasi terus-menerus menandakan katup *oversized* atau *sensing bulb* longgar. Rujukan inti: [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo osilasi *superheat* ($\Delta T_{\text{pp}}$), periode osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria sehat: fluktuasi *superheat* kondisi tunak $\le \pm 1{,}0\,\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data *logger* memperlihatkan *superheat* berayun dari $1\,\text{K}$ ke $11\,\text{K}$ setiap $90\,\text{detik}$ tanpa perubahan beban → hasil: gejala *hunting* berat; periksa posisi *bulb* dan kecocokan ukuran *orifice*.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji penerimaan awal komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pemahaman Bab 7.E secara praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap katup baik-baik saja hanya karena rata-rata *superheat* selama $10\,\text{menit}$ bernilai $6\,\text{K}$, padahal sempat turun ke $0\,\text{K}$.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi Lembar Komisioning Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format pencatatan baseline agar pemeliharaan di masa depan memiliki acuan perbandingan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun log *baseline* suhu, tekanan, *superheat*, *subcooling*, dan debit fluida.</p>
  <h4>Poin bahasan</h4>
  <p>Mencatat kondisi saat unit baru dan bersih mempermudah tim perawatan (Buku 59) mendeteksi *fouling* kondensor, penyumbatan *filter drier*, atau penurunan debit pompa sejak dini. Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar *baseline* komisioning: $T_{\text{amb}}, p_k, T_3, \Delta T_{\text{sc}}, p_e, T_1, \Delta T_{\text{sh}}, \Delta T_{\text{air/udara}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan data operasi berkala terhadap *baseline* pada suhu ambien setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika *baseline* mencatat *condensing approach* $11\,\text{K}$ namun setahun kemudian naik menjadi $18\,\text{K}$ pada suhu luar sama → hasil: indikasi kuat koil kondensor kotor atau *non-condensable gas*.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan preventif penuh dibahas di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian verifikasi sebelum lokakarya soal Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan unit baru ke pemilik tanpa menyimpan satu lembar pun catatan parameter *baseline*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Lokakarya Latihan Perhitungan dan Seleksi Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji penguasaan seluruh konsep siklus, kondensor, katup ekspansi, dan perpipaan melalui latihan bertingkat ber-kunci.</p>

  <details>
  <summary><h3>A. Level 1: Beban Kondensor (HRR) dan Laju Aliran Massa</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan $Q_L$, $Q_H$, dan debit refrigeran dari data entalpi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kapasitas kondensor dan laju massa refrigeran dengan benar.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan keseimbangan entalpi standar tanpa mencampur kapasitas evaporator dan kondensor. Rujukan inti: [S3] (Bab 11), [S4] (Bab 6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran $(Q_L, h_1, h_2, h_3, \text{COP})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m} = Q_L / (h_1 - h_4)$ dan $Q_H = Q_L(1 + 1/\text{COP})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pendingin $Q_L = 40\,\text{kW}$ dengan $\text{COP} = 4{,}0$ → hasil: $Q_H = 50\,\text{kW}$. Latihan mandiri: jika $h_1 = 410\,\text{kJ/kg}$ dan $h_3 = h_4 = 250\,\text{kJ/kg}$, hitung laju aliran massa $\dot{m}$ → kunci: $40 / 160 = 0{,}25\,\text{kg/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran tunak adiabatik di katup ekspansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih entalpi $h_2 - h_3$ untuk menghitung kapasitas pendinginan evaporator.</p>
  </details>

  <details>
  <summary><h3>B. Level 2: Kualitas Flash Gas dan Efek Subcooling</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan fraksi uap kilat keluar katup ekspansi dan dampak penambahan *subcooling*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan secara kuantitatif penurunan *flash gas* ketika cairan didinginkan lebih lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan kualitas uap $x_4$ sebelum dan sesudah penambahan *subcooling* $5\,\text{K}$. Rujukan inti: [S3] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi cair jenuh $h_{f4}$, uap jenuh $h_{g4}$, entalpi masuk katup $h_3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$x_4 = (h_3 - h_{f4})/(h_{g4} - h_{f4})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $h_{f4} = 200\,\text{kJ/kg}$, $h_{g4} = 400\,\text{kJ/kg}$, $h_3 = 260\,\text{kJ/kg}$ → hasil: $x_4 = 0{,}30$ ($30\%$). Latihan mandiri: jika *subcooling* menurunkan $h_3$ menjadi $250\,\text{kJ/kg}$, berapa fraksi *flash gas* barunya? → kunci: $(250 - 200)/200 = 0{,}25$ ($25\%$, efek refrigerasi naik $5\,\text{kW}$ per $0{,}5\,\text{kg/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat termodinamika disederhanakan untuk latihan hitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka *flash gas* baru terbentuk setelah refrigeran masuk cukup jauh ke dalam evaporator.</p>
  </details>

  <details>
  <summary><h3>C. Level 3: Debit Udara dan Air Pendingin Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan aliran fluida sekunder pada kondensor *air-cooled* maupun *water-cooled*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung debit udara ($\text{m}^3/\text{s}$) dan air ($\text{L/s}$) secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal paralel menggunakan kalor jenis udara ($1{,}005\,\text{kJ/kg}\cdot\text{K}$) dan air ($4{,}18\,\text{kJ/kg}\cdot\text{K}$). Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban kondensor $Q_H$, kenaikan suhu $\Delta T_a, \Delta T_w$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_a = Q_H / (\rho_a c_{pa} \Delta T_a)$ dan $\dot{m}_w = Q_H / (c_{pw} \Delta T_w)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensor *water-cooled* $Q_H = 125\,\text{kW}$ dengan $\Delta T_w = 5\,\text{K}$ → hasil: $\dot{m}_w = 5{,}98\,\text{L/s}$. Latihan mandiri: hitung debit udara untuk kondensor *air-cooled* $Q_H = 23\,\text{kW}$ dengan $\rho_a = 1{,}15\,\text{kg/m}^3$ dan $\Delta T_a = 10\,\text{K}$ → kunci: $23 / 11{,}56 = 1{,}99\,\text{m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan sedikit pengaruh kelembapan pada $c_{pa}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4.D dan Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai kalor jenis air untuk menghitung aliran udara.</p>
  </details>

  <details>
  <summary><h3>D. Level 4: Koreksi Seleksi Kapasitas TXV/EEV</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan faktor koreksi *subcooling* dan beda tekanan ($K_{\Delta p}$) pada pemilihan ukuran katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ukuran kapasitas katalog minimum yang harus dipilih agar tidak *undersized*.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi koreksi $\Delta p$ turun dan *subcooling* aktual dari Bab 10. Rujukan inti: [S2] (Bab 2), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas beban $Q_L$, faktor $K_{\text{sc}}$ dan $K_{\Delta p}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q_{\text{katalog,perlu}} = Q_L / (K_{\text{sc}} K_{\Delta p})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beban $Q_L = 12\,\text{kW}$, $K_{\text{sc}} = 1{,}00$, $\Delta p_{\text{akt}} = 8{,}1\,\text{bar}$ terhadap $\Delta p_{\text{std}} = 10\,\text{bar}$ → hasil: $K_{\Delta p} = 0{,}90$, perlu katup $13{,}3\,\text{kW}$. Latihan mandiri: bila $K_{\text{sc}}$ naik menjadi $1{,}08$ karena SLHX, berapa kapasitas katalog yang diperlukan? → kunci: $12 / (1{,}08\times 0{,}90) = 12{,}35\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi aliran bebas gelembung di depan katup.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 10.A–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $Q_L$ dengan $K_{\Delta p}$ alih-alih membaginya saat mencari ukuran katalog yang diperlukan.</p>
  </details>

  <details>
  <summary><h3>E. Level 5: Hitungan Volume Liquid Receiver dan Liquid Riser</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan keamanan *receiver* ($80\%$) dan kehilangan tekanan hidrostatis pipa naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi volume tangki dan margin *subcooling* pipa bertingkat secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <p>Dua hitungan praktis keamanan mekanis dan kestabilan ekspansi. Rujukan inti: [S2] (Bab 2), [S4] (Bab 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan $m_{\text{total}}$, massa jenis $\rho_l$, tinggi naik $h$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\text{rec,min}} = m_{\text{total}}/(0{,}80 \rho_l)$ dan $\Delta p = \rho_l g h$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Muatan $m = 40\,\text{kg}$ R410A ($\rho_l \approx 1040\,\text{kg/m}^3$) → hasil: $V_{\text{rec,min}} = 48{,}1\,\text{L}$. Latihan mandiri: hitung penurunan tekanan hidrostatis R410A tersebut saat naik vertikal $h = 15\,\text{m}$ → kunci: $1040(9{,}81)(15) = 153{,}0\,\text{kPa}$ ($1{,}53\,\text{bar}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan rugi gesek siku dan *filter drier*.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5.E dan Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli *liquid receiver* yang hanya pas $100\%$ volume muatan cair tanpa ruang aman $20\%$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Efisiensi Energi, Refrigeran Rendah GWP, dan Tren Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan pemilihan evaporator, kondensor, dan katup ekspansi dengan transisi refrigeran ramah iklim dan target efisiensi energi modern.</p>

  <details>
  <summary><h3>A. Pengurangan Muatan Refrigeran dengan MCHE dan BPHE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak langsung volume internal kecil terhadap jejak karbon dan batas aman refrigeran mudah terbakar (A2L/A3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa koil *microchannel* dan penukar panas pelat semakin mendominasi desain baru.</p>
  <h4>Poin bahasan</h4>
  <p>Standar keselamatan membatasi jumlah muatan refrigeran mudah terbakar (*A2L/A3* seperti R32 dan R290) dalam satu ruang. Memakai MCHE dan BPHE dapat memangkas muatan $35\text{–}50\%$ tanpa mengurangi kapasitas. Rujukan inti: [S1] (Bab 39, 42).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Refrigeran A2L (R32, R454B), A3 (R290), reduksi muatan internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kapasitas per kilogram muatan ($\text{kW/kg}$ refrigeran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem chiller R290 ($100\,\text{kW}$) memakai *shell-and-tube* membutuhkan $12\,\text{kg}$ muatan; beralih ke kondensor MCHE dan evaporator BPHE → hasil: muatan turun menjadi sekitar $6{,}5\,\text{kg}$ sehingga lebih mudah memenuhi batas aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar perhitungan LFL ruangan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung perbandingan konstruksi Bab 3.D dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan desain *shell-and-tube* besar untuk refrigeran propana (R290) di area terbatas.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Temperature Glide Refrigeran HFO/HFC Baru pada Desain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyesuaian pengaturan *superheat*, *subcooling*, dan arah aliran koil untuk refrigeran pengganti R404A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan aturan *counterflow* wajib pada refrigeran zeotropik ber-*glide* tinggi (seperti R448A/R449A).</p>
  <h4>Poin bahasan</h4>
  <p>Refrigeran pengganti R404A umumnya memiliki *glide* $4\text{–}6\,\text{K}$. Arah aliran silang-berlawanan (*counterflow*) menjadi sangat penting agar beda suhu efektif di sepanjang pipa tetap seragam. Rujukan inti: [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Temperature glide* tinggi ($\Delta T_g \ge 4\,\text{K}$), *dew point* vs *bubble point*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: rujuk *dew point* untuk *superheat* dan *bubble point* untuk *subcooling*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem R448A dengan *glide* $5\,\text{K}$, *retrofit* koil lama tanpa memperbarui tabel refrigeran pada kontroler EEV → hasil: katup akan membaca *superheat* meleset $5\,\text{K}$ dan membuat performa merosot.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aspek aplikasi komponen, bukan kimia formulasi refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep *glide* di Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai temperatur titik tengah (*midpoint*) untuk mengontrol *superheat* katup ekspansi.</p>
  </details>

  <details>
  <summary><h3>C. Desain Evaporator dan Kondensor untuk Sistem Transkritikal CO2 (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan perbedaan fundamental *gas cooler* pada CO2 (R744) yang bekerja di atas titik kritis ($31^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa sistem CO2 di iklim panas tidak memiliki fase kondensasi tetap di *gas cooler*.</p>
  <h4>Poin bahasan</h4>
  <p>Karena suhu kritis CO2 sangat rendah ($31^\circ\text{C}$), di iklim tropis sisi pembuangan kalor bekerja secara superkritis sebagai *gas cooler* (tekanan sangat tinggi $80\text{–}100\,\text{bar}$) tanpa perubahan fasa cairan konstan. Rujukan inti: [S2] (Bab 1, 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis CO2 ($31{,}1^\circ\text{C}, 73{,}8\,\text{bar}$), *gas cooler*, katup *high-pressure control*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Katup ekspansi utama CO2 transkritikal mengendalikan tekanan *gas cooler*, bukan *superheat*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu luar $35^\circ\text{C}$, sistem CO2 membutuhkan *gas cooler* berbahan pipa baja/CuFe2P bertekanan kerja tinggi $\ge 120\,\text{bar}$ → hasil: tidak dapat memakai pipa tembaga lunak AC standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan tingkat konsep; desain penuh sistem CO2 berada di literatur refrigerasi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan arah perkembangan komponen ramah iklim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan prinsip kontrol *subcooling* standar pada *gas cooler* transkritikal.</p>
  </details>

  <details>
  <summary><h3>D. Kontrol Adaptif Kipas dan EEV Berbasis Kecerdasan Buatan (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bagaimana optimasi titik setel *head pressure* dan *superheat* secara waktu nyata menekan biaya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan manfaat algoritma pencarian *minimum stable superheat* (MSS).</p>
  <h4>Poin bahasan</h4>
  <p>Pengendali EEV modern mencari titik *superheat* stabil terendah secara otomatis ($2\text{–}4\,\text{K}$) sehingga lebih banyak bagian pipa evaporator terbasahi cairan dan COP naik tanpa memicu *floodback*. Rujukan inti: [S1] (Bab 46).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Minimum stable superheat* (MSS), *adaptive PID tuning*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menaikkan $T_{\text{evap}}$ sebesar $1{,}5\,\text{K}$ melalui penurunan *superheat* aman menghemat energi kompresor sekitar $3\text{–}5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada *cold room* supermarket, peralihan dari TXV statis $7\,\text{K}$ ke EEV adaptif MSS $3{,}5\,\text{K}$ → hasil: meningkatkan pemanfaatan luas koil aktif dan memangkas jam kerja kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konsep efisiensi komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan EEV (Bab 8) ke masa depan otomasi HVAC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel *superheat* adaptif terlalu agresif pada koil ber-distribusi udara buruk.</p>
  </details>

  <details>
  <summary><h3>E. Pemanfaatan Panas Buang Kondensor (Heat Recovery / Desuperheater)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana zona *desuperheating* kondensor dapat dipakai memanaskan air sanitasi secara gratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan penempatan *heat recovery heat exchanger* di hulu kondensor utama.</p>
  <h4>Poin bahasan</h4>
  <p>Gas panas keluar kompresor ($75\text{–}95^\circ\text{C}$) dilewatkan melalui penukar panas pelat kecil sebelum masuk kondensor untuk memanaskan air panas domestik hingga $50\text{–}60^\circ\text{C}$, sekaligus meringankan beban kipas kondensor utama. Rujukan inti: [S1] (Bab 39).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Desuperheater*, suhu air panas keluar ($50\text{–}60^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalor terpulihkan tipikal: $15\text{–}20\%$ dari beban $Q_H$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Chiller hotel berkapasitas $Q_H = 200\,\text{kW}$ memasang *desuperheater* → hasil: memulihkan sekitar $30\text{–}35\,\text{kW}$ panas gratis untuk air mandi hotel.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konfigurasi komponen di sisi refrigeran.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan efisiensi sebelum sintesis Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kondensor utama sepenuhnya dan hanya mengandalkan pemanas air yang bebannya tidak stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Desain Komponen dan Peta Belajar Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum prinsip emas perancangan sisi penukar panas dan katup ekspansi serta mengarahkan pembaca ke buku-buku lanjutan di cabang ini.</p>

  <details>
  <summary><h3>A. Sepuluh Prinsip Emas Pemilihan Evaporator, Kondensor, dan Katup</h3></summary>
  <p><strong>Catatan:</strong> Mengemas intisari 17 bab ke dalam sepuluh kaidah praktis siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi cepat spesifikasi sebuah sistem pendingin baru dengan sepuluh prinsip.</p>
  <h4>Poin bahasan</h4>
  <p>Intisari: (1) kondensor selalu dihitung dari $Q_H = Q_L + W$, (2) sesuaikan FPI dengan risiko *frost*, (3) gunakan *counterflow* terutama untuk refrigeran ber-*glide*, (4) lindungi BPHE dengan *strainer*, (5) batasi isi *receiver* $\le 80\%$, (6) wajib *external equalizer* bila ada distributor, (7) cek margin *subcooling* pada *liquid riser*, (8) pastikan *feeder* sama panjang, (9) cek kecepatan *oil return* pada beban minimum, (10) isolasi penuh *suction line*. Rujukan inti: [S1] (Bab 39, 42), [S2] (Bab 2), [S3] (Bab 11), [S4] (Bab 12, 14, 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit desain 10/10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan peninjauan sepuluh prinsip sebelum penerbitan *purchase order* komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meninjau instalasi gudang dingin yang tidak memiliki *strainer* sebelum BPHE → hasil: melanggar prinsip (4) dan rawan beku pecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan lintas seluruh isi buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih komponen secara terpisah satu per satu tanpa memeriksa interaksi antar-komponen.</p>
  </details>

  <details>
  <summary><h3>B. Panduan Keputusan Cepat Masalah Umum dari Sisi Desain</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima gejala kronis lapangan kembali ke kekeliruan desain komponen atau perpipaan awalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kapan masalah kronis bersumber dari salah ukuran komponen, bukan sekadar kurang gas.</p>
  <h4>Poin bahasan</h4>
  <p>Lima contoh: *hunting* terus-menerus (TXV *oversized*), *oil starvation* (pipa vertikal kebesaran), *flash gas* kronis (*subcooling* kurang untuk *riser*), *high head* di iklim panas (kondensor *TD* terlalu besar), dan *coil icing* cepat (FPI terlalu rapat). Rujukan inti: [S2] (Bab 2), [S4] (Bab 14, 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks gejala kronis $\to$ akar masalah desain awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa data *baseline* komisioning (Bab 15.E) untuk membedakan cacat desain dari kerusakan perawatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor baru sering *trip* kekurangan oli meski sudah diisi oli tambahan → hasil: curigai kecepatan *suction riser* terlalu rendah pada beban parsial (Bab 12.B).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar analisis akar masalah desain; *troubleshooting* lapangan ada di Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori desain ke kenyataan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menerus mengisi ulang refrigeran atau oli tanpa memperbaiki cacat ukuran pipa/katup.</p>
  </details>

  <details>
  <summary><h3>C. Peta Keterkaitan dengan Buku 40 (Boiling/Kondensasi) dan Buku 42 (LMTD/NTU)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur pendalaman teori perpindahan panas bagi pembaca yang ingin merancang dimensi koil dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan kapan harus beralih ke Buku 40 atau Buku 42.</p>
  <h4>Poin bahasan</h4>
  <p>Buku ini menjawab *tipe komponen apa yang dipilih* dan *bagaimana cara merangkainya*. Bila ingin menghitung koefisien perpindahan panas dua fasa, buka Buku 40; bila ingin menghitung luas permukaan $A$ memakai metode LMTD/NTU, nilai $U$, dan *fouling factor*, buka Buku 42. Rujukan inti: [S1] (Bab 39, 42), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan silang: Buku 40 (mekanisme fasa), Buku 42 (desain termal penukar panas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan belajar: Buku 40 $\to$ Buku 42 $\to$ Buku 52 (integrasi komponen HVAC).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Insinyur yang diminta menghitung ulang jumlah baris pipa kondensor kustom untuk fluida baru → hasil: wajib menerapkan metode LMTD/NTU dan faktor *fouling* dari Buku 42.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan kurikulum cabang Konversi Energi dan Termofluida.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan batas dengan Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merancang luas penukar panas kustom hanya menggunakan rasio empiris tanpa verifikasi *overall $U$*.</p>
  </details>

  <details>
  <summary><h3>D. Peta Lanjutan ke Buku 54 (Kontrol VRF/VRV), Buku 58 (Charging), dan Buku 59 (Maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca pada tiga buku terapan selanjutnya di rumpun Refrigerasi dan Tata Udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengetahui buku kelanjutan sesuai peran kerjanya (perancang kontrol vs teknisi komisioning/servis).</p>
  <h4>Poin bahasan</h4>
  <p>Perancang gedung modern berlanjut ke Buku 54 (*Kontrol Sistem VRF/VRV*), teknisi *commissioning* berlanjut ke Buku 58 (*Diagnosis & Prosedur Charging*), dan manajer fasilitas berlanjut ke Buku 59 (*Maintenance Detail*). Rujukan inti: [S1] (Bab 48), [S2] (Bab 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur karier perancang vs *commissioning* vs *maintenance*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta lanjutan: Buku 52 $\to$ Buku 54 (kontrol banyak unit) / Buku 58 (diagnosis & *charging*) / Buku 59 (servis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembaca yang sudah menguasai arti *superheat* dan *subcooling* dari Bab 10 siap langsung mempraktikkan prosedur *charging* akurat di Buku 58.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi kurikulum rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi orientasi belajar pasca-Buku 52.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan *charging* refrigeran sistem besar tanpa memahami perbedaan antara *superheat* dan *subcooling*.</p>
  </details>

  <details>
  <summary><h3>E. Penegasan Akhir Batas Cakupan Buku</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan mengingatkan kembali lingkup desain komponen vs pekerjaan operasi dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami batas tanggung jawab teknis rancangan buku ini dalam siklus hidup peralatan HVAC.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh uraian buku ini berlaku pada tahap pemilihan, perancangan dasar, dan peninjauan tata letak evaporator, kondensor, katup ekspansi, dan tiga jalur pipa refrigeran. Untuk pekerjaan bertekanan tinggi, keselamatan kelistrikan, dan penanganan refrigeran wajib selalu mematuhi standar keselamatan lokal dan SOP manufaktur. Rujukan inti: [S1] (Bab 39, 42), [S2] (Bab 1–2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keselamatan bejana tekan dan kepatuhan regulasi penanganan refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu rujuk lembar data resmi (*engineering submittal*) pabrikan sebelum fabrikasi dan uji tekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penetapan ukuran *safety relief valve* dan *test pressure* akhir wajib merujuk ke *code* bejana tekan yang berlaku (ASME/EN) serta manual resmi pabrikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi batas cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali secara utuh ke Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan pedoman umum buku teks sebagai pengganti spesifikasi dan batas keselamatan resmi pabrikan.</p>
  </details>

</details>
