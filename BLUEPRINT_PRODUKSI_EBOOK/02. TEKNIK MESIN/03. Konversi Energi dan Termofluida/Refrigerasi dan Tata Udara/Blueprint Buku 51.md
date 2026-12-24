<h1>Jantung Sistem: Kompresor Refrigerasi</h1>

<h2>Daftar Bab Buku 51</h2>

<p><strong>Batas Cakupan:</strong> Kompresor sebagai jantung sistem refrigerasi: konstruksi selubung (hermetik, semi-hermetik, <em>open drive</em>); efisiensi volumetrik, isentropik, dan mekanik; tipe <em>reciprocating</em> (<em>single/double acting</em>), <em>rotary</em> (<em>rolling piston</em>, <em>twin rotary</em>, <em>rotary vane</em>), <em>scroll</em> (<em>fixed Vi</em>, <em>vapor injection</em>), <em>screw</em> (<em>twin/single-screw</em>, <em>open/semi-hermetic</em>), dan sentrifugal bantalan magnetik bebas oli (<em>magnetic bearing</em>); karakteristik aliran vs tekanan dan peta operasi (<em>operating envelope</em>); pengendalian kapasitas (<em>on/off</em>, <em>unloader</em>, <em>hot-gas bypass</em>, <em>slide valve</em>, VFD, <em>digital scroll</em>); pelumasan dan <em>oil return</em>; proteksi (LPCO, HPCO, OPCO, PTC motor); <em>overheating</em> dan <em>liquid slugging</em>; pengujian AHRI Standard 540; serta perawatan dan diagnostik. TIDAK membahas kompresor industri umum dan kurva performa aerodinamika detail (milik Buku 79–80), termodinamika siklus lengkap (milik Buku 49 dan rumpun Termodinamika Teknik), sifat kimia/regulasi F-Gas lengkap (milik Buku 50), evaporator/kondensor/katup ekspansi rinci (milik Buku 52), maupun sistem VRF penuh (milik Buku 54).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> ASHRAE (2024), <em>ASHRAE Handbook — HVAC Systems and Equipment (SI Edition)</em>, Bab 38 (<em>Compressors</em>); AHRI Standard 540 (2020), <em>Performance Rating of Positive Displacement Refrigerant Compressors</em>; Danfoss (2024), <em>The Danfoss Turbocor Portfolio of Oil-Free Compressors</em>; Stoecker, W. F., &amp; Jones, J. W. (1982), <em>Refrigeration and Air Conditioning</em>; Cengel, Y. A., &amp; Boles, M. A. (2019), <em>Thermodynamics: An Engineering Approach</em>.</p>

<details>
<summary><h2>Bab 1: Peta Peran Kompresor dalam Siklus Refrigerasi dan Batas Cakupan Buku 51</h2></summary>

<p><strong>Catatan:</strong> Bab ini memposisikan kompresor sebagai jantung sirkulasi fluida kerja pada sistem refrigerasi kompresi uap, menjelaskan tugas ganda menaikkan tekanan dan memompa laju massa refrigeran, serta menegaskan batas cakupan Buku 51 terhadap Buku 49, Buku 50, Buku 52, Buku 54, dan Buku 79–80.</p>

  <details>
  <summary><h3>A. Fungsi utama kompresor dalam siklus kompresi uap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fungsi utama kompresor dalam siklus kompresi uap dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran kompresor untuk menghisap uap refrigeran bertekanan rendah dan menaikkannya ke tekanan kondensasi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan entalpi dan suhu uap ($h_1 \to h_2$); mempertahankan beda tekanan antara evaporator dan kondensor; menjaga laju aliran massa refrigeran ($\dot{m}_r$) sesuai beban pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya poros kompresor ($\dot{W}_c = \dot{m}_r (h_2 - h_1)$, kW); rasio tekanan ($r_p = p_2 / p_1$); laju massa refrigeran ($\dot{m}_r$, kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kerja kompresi ideal dari selisih entalpi buang dan isap dikalikan laju massa refrigeran, lalu periksa besarnya rasio tekanan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu siklus R134a mengalirkan $\dot{m}_r = 0{,}10\,\text{kg/s}$ dengan $h_1 = 398\,\text{kJ/kg}$ dan $h_2 = 435\,\text{kJ/kg}$, maka daya kompresi fluida adalah $\dot{W}_c = 0{,}10 \times (435 - 398) = 3{,}7\,\text{kW}$. Latihan: hitung daya bila laju massa meningkat menjadi $0{,}25\,\text{kg/s}$ dengan selisih entalpi tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan lengkap diagram $P$–$h$ seluruh siklus (milik Buku 49). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik masuk langsung dari siklus refrigerasi dasar Buku 49 menuju studi mesin kompresor.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresor berfungsi mendinginkan refrigeran secara langsung, padahal suhu buang justru meningkat tajam.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi berdasarkan prinsip kerja: positive displacement vs dinamik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada klasifikasi berdasarkan prinsip kerja: positive displacement vs dinamik dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kompresor perpindahan positif yang menjebak dan memperkecil volume uap dari kompresor dinamik yang mempercepat uap.</p>
  <h4>Poin bahasan</h4><p>Kelompok <em>positive displacement</em> (<em>reciprocating</em>, <em>rotary</em>, <em>scroll</em>, <em>screw</em>) dan kelompok dinamik (sentrifugal); pengaruh prinsip kerja terhadap rentang kapasitas dan tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume langkah ($V_d$, $\text{cm}^3$/putaran); rasio volume terpasang ($V_i = V_{\text{in}}/V_{\text{out}}$); kapasitas pendinginan nominal (kW atau RT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta kapasitas: pilih <em>rotary/scroll</em> untuk kapasitas kecil-menengah ($<100\,\text{kW}$), <em>reciprocating/screw</em> untuk menengah-besar ($50\text{–}1.500\,\text{kW}$), dan sentrifugal untuk beban besar ($>140\text{–}3.000+\,\text{kW}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah <em>chiller</em> gedung perkantoran berkapasitas $1.200\,\text{kW}$ ($\text{340 RT}$) lazim menggunakan kompresor <em>screw</em> ganda atau sentrifugal bantalan magnetik, bukan <em>rolling piston</em> tunggal. Latihan: sebutkan perbedaan cara pembentukan tekanan pada kompresor <em>scroll</em> dibanding sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kompresor refrigerasi; kompresor udara/gas industri umum dibahas di Buku 79–80. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1A menjadi peta navigasi ke Bab 4 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menentukan tipe kompresor semata-mata dari harga beli awal tanpa mencocokkan rasio tekanan dan kapasitas desain.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan rasio tekanan terhadap beban kerja dan suhu buang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada hubungan rasio tekanan terhadap beban kerja dan suhu buang dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana naiknya tekanan kondensasi atau turunnya tekanan evaporasi memperberat kerja kompresor.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu lingkungan tropis ($35\text{–}40^\circ\text{C}$) terhadap kenaikan $p_2$; pengaruh aplikasi <em>low-temp freezer</em> terhadap penurunan $p_1$; batas rasio tekanan kompresor satu tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tekanan ($r_p = p_{\text{dis,abs}} / p_{\text{suc,abs}}$); lift tekanan ($\Delta T_{\text{sat}} = T_{\text{cond}} - T_{\text{evap}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan tekanan absolut (bukan tekanan terukur/<em>gauge</em>) saat menghitung rasio tekanan $r_p = (p_{\text{dis,g}} + 1{,}013)/(p_{\text{suc,g}} + 1{,}013)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R134a, jika $p_{\text{evap}} = 2{,}0\,\text{bar abs}$ ($T_{\text{evap}} \approx -10^\circ\text{C}$) dan $p_{\text{cond}} = 13{,}2\,\text{bar abs}$ ($T_{\text{cond}} = 50^\circ\text{C}$), maka rasio tekanannya adalah $r_p = 13{,}2 / 2{,}0 = 6{,}6$. Latihan: hitung rasio tekanan baru jika $T_{\text{cond}}$ turun menjadi $40^\circ\text{C}$ ($p_{\text{cond}} = 10{,}2\,\text{bar abs}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi siklus bertingkat dua/kaskade lengkap (rujuk Buku 49). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1B dan menyiapkan perhitungan efisiensi volumetrik di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka tekanan <em>gauge</em> langsung ke rumus rasio tekanan sehingga hasilnya meleset jauh.</p>
  </details>
  <details>
  <summary><h3>D. Indikator kinerja ringkas: COP, EER, dan kebutuhan daya spesifik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada indikator kinerja ringkas: cop, eer, dan kebutuhan daya spesifik dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kinerja kompresor dari rasio kapasitas pendinginan terhadap daya listrik input total.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>Coefficient of Performance</em> (COP), <em>Energy Efficiency Ratio</em> (EER), dan <em>specific power</em> (kW/RT); perbedaan kondisi beban penuh dan beban parsial (IPLV).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP} = \dot{Q}_e / \dot{W}_{\text{in}}$ (W/W); $\text{EER} = 3{,}412 \times \text{COP}$ (Btu/h$\cdot$W); daya spesifik $= 3{,}517 / \text{COP}$ (kW/RT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kapasitas pendinginan evaporator ($\dot{Q}_e$, kW) dengan daya input listrik motor kompresor ($\dot{W}_{\text{in}}$, kW) pada kondisi suhu standar yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor yang menghasilkan kapasitas pendinginan $100\,\text{kW}$ dengan daya input listrik $25\,\text{kW}$ memiliki $\text{COP} = 4{,}0$, setara dengan $\text{EER} = 13{,}65$ atau daya spesifik $3{,}517/4{,}0 = 0{,}88\,\text{kW/RT}$. Latihan: hitung daya input listrik jika kapasitas $70\,\text{kW}$ dan $\text{COP} = 3{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Pemeringkatan IPLV sistem <em>chiller</em> utuh berada pada pedoman sistem; pengujian kompresor tunggal dibahas di Bab 15. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C ke evaluasi teknologi hemat energi pada Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan COP kompresor yang diuji pada $T_{\text{evap}} = +5^\circ\text{C}$ dengan kompresor lain yang diuji pada $T_{\text{evap}} = -20^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Kompatibilitas kompresor terhadap keluarga refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompatibilitas kompresor terhadap keluarga refrigeran dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana jenis refrigeran (HFC, HFO, hidrokarbon, amonia) memengaruhi desain material, pelumas, dan ukuran langkah kompresor.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian material elastomer/seal dan isolasi lilitan motor; kebutuhan pelumas POE untuk HFC/HFO vs mineral untuk HC/HCFC; bahaya amonia (R717) terhadap tembaga sehingga menuntut motor terpisah (<em>open drive</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas keselamatan ASHRAE 34 (A1, A2L, A3, B2L); kompatibilitas kimia tembaga/baja/oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tiga parameter sebelum mengganti refrigeran (<em>retrofit</em>): kompatibilitas kimia oli, batas tekanan desain casing, dan kelas mudah terbakar motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor hermetik dengan lilitan motor tembaga tidak dapat digunakan untuk amonia (R717) karena amonia mengkorosi tembaga saat terdapat jejak air; untuk itu sistem amonia menggunakan kompresor <em>open-drive</em> berbahan baja/besi cor. Latihan: sebutkan satu penyesuaian keamanan yang wajib ada bila kompresor memakai refrigeran A2L seperti R32.</p>
  <h4>Batas Cakupan</h4><p>Diskusi mendalam ODP, GWP, dan regulasi F-Gas berada di Buku 50. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 50 (<em>Refrigeran yang Aman</em>) dengan seleksi kompresor pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengganti refrigeran R134a langsung dengan R290 (propana, A3) pada kompresor ber-relay mekanik terbuka yang berpotensi memicu percikan api.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan Buku 51 terhadap buku tetangga di rumpun yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas cakupan buku 51 terhadap buku tetangga di rumpun yang sama dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan garis batas isi Buku 51 agar bebas tumpang tindih dengan buku refrigerasi dan kompresor industri lain.</p>
  <h4>Poin bahasan</h4><p>Cakupan Buku 51: tipe kompresor refrigerasi, karakteristik aliran-tekanan, kontrol kapasitas, proteksi, <em>overheating</em>, <em>liquid slugging</em>, efisiensi volumetrik; di luar cakupan: siklus kompresi uap dasar (Buku 49), sifat kimia refrigeran/GWP (Buku 50), evaporator/kondensor/katup ekspansi (Buku 52), sistem VRF penuh (Buku 54), serta kompresor udara/gas industri umum (Buku 79–80).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks batas cakupan 6 buku terkait (49, 50, 51, 52, 54, 79–80).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji dua langkah saat menyusun naskah: (1) apakah mesin dipakai dalam siklus refrigerasi? (2) apakah pembahasan berfokus pada unit kompresor dan proteksinya?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pembahasan <em>chiller</em> berpendingin air, kurva efisiensi volumetrik kompresor <em>screw</em> dibahas di Buku 51, sedangkan koefisien perpindahan kalor tabung kondensor dibahas di Buku 52 dan kendali distribusi banyak unit dalam VRF dibahas di Buku 54. Latihan: tentukan buku rujukan untuk analisis pompa udara pabrik bertekanan $8\,\text{bar}$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pedoman batas isi seluruh 18 bab Buku 51. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke arsitektur casing kompresor pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan aerodinamika kompresor aksial turbin gas atau perancangan pipa kondensor ke dalam Buku 51.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Klasifikasi Konstruksi: Hermetik, Semi-Hermetik, dan Terbuka (Open Drive)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga arsitektur selubung dan penggerak kompresor berdasarkan akses perawatan, pendinginan motor listrik, risiko kebocoran refrigeran pada poros, serta kecocokannya terhadap skala aplikasi.</p>

  <details>
  <summary><h3>A. Kompresor hermetik (welded shell): kompak dan kedap bocor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor hermetik (welded shell): kompak dan kedap bocor dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur kompresor dengan motor dan mekanisme kompresi tertutup rapat dalam satu cangkang baja las.</p>
  <h4>Poin bahasan</h4><p>Tidak ada segel poros keluar sehingga risiko kebocoran refrigeran sangat minim; motor didinginkan oleh uap refrigeran isap (<em>suction-gas cooled</em>); tidak dapat diservis secara mekanis di lapangan (ganti unit).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas tipikal ($<0{,}1\text{–}30\,\text{kW}$); jenis motor internal ($1\text{-fasa}$ atau $3\text{-fasa}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan pakai: pilih hermetik untuk kulkas, AC residensial, dan unit komersial kecil yang mengutamakan kebocoran nol dan biaya produksi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit AC split berkapasitas $5{,}3\,\text{kW}$ ($2\,\text{PK}$) menggunakan kompresor <em>rotary</em> atau <em>scroll</em> hermetik berlapis las agar mampu beroperasi $10\text{–}15\,\text{tahun}$ tanpa kebocoran segel poros. Latihan: sebutkan kerugian utama konstruksi hermetik apabila terjadi kegagalan mekanis bantalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengelasan shell produksi massal di pabrik. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1B ke perbandingan konstruksi semi-hermetik pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memotong dan mengelas ulang cangkang hermetik di lapangan tanpa peralatan pengujian kebocoran dan keseimbangan tekanan yang sah.</p>
  </details>
  <details>
  <summary><h3>B. Kompresor semi-hermetik (bolted accessible): servis di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor semi-hermetik (bolted accessible): servis di lapangan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan desain yang menyatukan motor dan kompresor dalam satu rumah baut yang dapat dibuka untuk perawatan.</p>
  <h4>Poin bahasan</h4><p>Pelat kepala silinder, katup buluh/pelat, ring piston, dan stator motor dapat dibongkar dan diperbaiki; tetap bebas segel poros keluar; pendinginan motor oleh uap isap atau udara eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kapasitas menengah-besar ($5\text{–}250\,\text{kW}$); rating daya motor terpasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jadwal perawatan dan ketersediaan suku cadang: pada <em>cold storage</em> komersial, kemampuan mengganti pelat katup tanpa mengganti seluruh blok motor menurunkan biaya daur hidup.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gudang beku ($-20^\circ\text{C}$) memakai kompresor torak semi-hermetik $30\,\text{kW}$. Saat katup isap patah, teknisi cukup membuka baut kepala silinder dan memasang pelat katup baru tanpa membuang seluruh unit. Latihan: bandingkan efisiensi pendinginan motor semi-hermetik berpendingin gas isap pada aplikasi suhu rendah ($-30^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Prosedur pembongkaran spesifik mengikuti buku manual pabrikan masing-masing. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2A dan menyiapkan bahasan kompresor terbuka pada Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebersihan dan kekeringan lingkungan saat membuka rumah semi-hermetik sehingga uap air masuk ke oli POE.</p>
  </details>
  <details>
  <summary><h3>C. Kompresor terbuka (open drive): fleksibilitas penggerak dan segel poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor terbuka (open drive): fleksibilitas penggerak dan segel poros dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konstruksi dengan poros penggerak menembus selubung kompresor menuju motor listrik eksternal atau mesin penggerak lain.</p>
  <h4>Poin bahasan</h4><p>Bisa digerakkan oleh motor listrik standar, mesin diesel (<em>transport refrigeration</em>), atau turbin; wajib menggunakan segel poros mekanis (<em>mechanical shaft seal</em>); panas lilitan motor tidak ikut memanaskan uap refrigeran isap.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebocoran segel poros ($\text{g/tahun}$); rugi mekanik kopling dan segel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan toleransi kelurusan poros (<em>shaft alignment</em>) saat pemasangan kopling dan jadwalkan inspeksi berkala terhadap pelumasan serta keausan permukaan segel poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem refrigerasi amonia (R717) skala industri $500\,\text{kW}$, digunakan kompresor <em>screw</em> terbuka agar motor listrik standar berada di luar sirkuit uap amonia yang korosif terhadap tembaga. Latihan: hitung kehilangan efisiensi bila kopling sabuk (<em>belt drive</em>) memiliki rugi $4\%$ dibanding kopling langsung ($1\%$).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis permukaan <em>mechanical seal</em> rinci dibahas pada elemen mesin (Bidang 02 lain). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2B dan menjadi dasar evaluasi perpindahan panas isap di Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memasang kompresor <em>open drive</em> tanpa pelindung kopling berputar atau membiarkan penyetelan kelurusan poros meleset sehingga bantalan cepat rusak.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan motor listrik oleh uap refrigeran isap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pendinginan motor listrik oleh uap refrigeran isap dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh letak motor di dalam sirkuit refrigeran terhadap kenaikan entalpi isap dan efisiensi siklus.</p>
  <h4>Poin bahasan</h4><p>Panas rugi listrik motor ($\dot{W}_{\text{loss}} = (1 - \eta_m) \dot{W}_{\text{in}}$) diserap oleh uap refrigeran sebelum masuk ruang kompresi; efek kenaikan volume spesifik dan suhu buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu gas isap ($\Delta T_{\text{motor}} = \frac{\dot{W}_{\text{loss}}}{\dot{m}_r c_p}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tambahan kalor dari rugi motor listrik pada konfigurasi hermetik/semi-hermetik dan pastikan suhu gas isap masuk silinder tidak melampaui batas pelumasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor $20\,\text{kW}$ dengan efisiensi $\eta_m = 0{,}90$ melepas rugi panas $2{,}0\,\text{kW}$. Jika laju massa refrigeran $\dot{m}_r = 0{,}15\,\text{kg/s}$ dan $c_p = 0{,}90\,\text{kJ/(kg}\cdot\text{K)}$, maka suhu gas isap naik sebesar $2{,}0/(0{,}15 \times 0{,}90) = 14{,}8^\circ\text{C}$! Latihan: berapa kenaikan suhu pada sistem <em>open drive</em> jika panas motor dibuang langsung ke udara ruang mesin?</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan seluruh rugi motor diserap gas isap tanpa pembuangan melalui selubung luar. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A–2C ke pembahasan <em>overheating</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan pemanasan lilitan motor saat suhu evaporasi sangat rendah karena kerapatan uap isap menurun drastis sehingga pendinginan motor melemah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan konstruksi selubung menurut skala dan risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada matriks pemilihan konstruksi selubung menurut skala dan risiko dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan praktis pemilihan hermetik, semi-hermetik, atau <em>open drive</em> berdasarkan kapasitas, kemudahan servis, dan toksisitas refrigeran.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kebocoran, biaya awal, kemampuan servis, efisiensi pendinginan motor, kebisingan, dan kompatibilitas refrigeran korosif/mudah terbakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: kapasitas (kW), akses suku cadang, toleransi kebocoran (kelas A1 vs A3/B2L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks penilaian berbobot sebelum menyusun spesifikasi teknis pengadaan unit kompresor untuk fasilitas komersial atau industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>supermarket rack</em> berbasis HFC/HFO berkapasitas $120\,\text{kW}$, semi-hermetik menjadi pilihan seimbang (minim bocor namun bisa diperbaiki); sedangkan untuk pabrik es amonia $600\,\text{kW}$, <em>open drive</em> adalah keharusan keselamatan dan material. Latihan: pilih konstruksi selubung paling sesuai untuk kulkas display berkapasitas $0{,}5\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis biaya perpajakan pengadaan aset. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar pembaca ke perhitungan efisiensi inti kompresor pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih unit <em>open drive</em> untuk AC apartemen kecil yang tidak memiliki teknisi pemeliharaan segel poros rutin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Efisiensi Volumetrik, Isentropik, dan Mekanik Kompresor</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan tiga indikator efisiensi utama kompresor refrigerasi—volumetrik, isentropik, dan mekanik-motor—serta menunjukkan bagaimana volume ruang sisa (clearance volume) dan rasio tekanan membatasi laju massa refrigeran aktual.</p>

  <details>
  <summary><h3>A. Volume langkah (displacement) dan efisiensi volumetrik teoretis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada volume langkah (displacement) dan efisiensi volumetrik teoretis dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh volume ruang sisa (<em>clearance volume</em>) dan ekspansi ulang uap terhadap kapasitas isap nyata.</p>
  <h4>Poin bahasan</h4><p>Definisi volume langkah ($V_d$), volume sisa ($V_c$), dan rasio <em>clearance</em> ($c = V_c / V_d$); ekspansi ulang uap sisa dari tekanan buang $p_2$ ke tekanan isap $p_1$ sebelum katup isap terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{v,\text{cl}} = 1 + c - c\left(\frac{p_2}{p_1}\right)^{1/n}$, dengan $n$ indeks politropik uap refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio tekanan absolut $p_2/p_1$, masukkan nilai $c$ (tipikal $3\text{–}6\%$ pada kompresor torak) dan $n$ (mis. $1{,}1\text{–}1{,}2$), lalu evaluasi penurunan kapasitas isap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor torak dengan rasio ruang sisa $c = 0{,}05$ ($5\%$), $n = 1{,}15$, dan rasio tekanan $r_p = 6{,}0$, maka $\eta_{v,\text{cl}} = 1 + 0{,}05 - 0{,}05 \times 6{,}0^{1/1{,}15} = 1{,}05 - 0{,}05 \times 4{,}75 = 0{,}813$ ($81{,}3\%$). Latihan: hitung $\eta_{v,\text{cl}}$ jika $r_p$ melonjak menjadi $10{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya memperhitungkan efek ruang sisa; rugi bocor dan pemanasan isap dibahas di Bab 3B. Sumber: Cengel & Boles (2019), Thermodynamics: An Engineering Approach; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1C ke faktor nyata laju aliran massa pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kapasitas isap kompresor konstan sepanjang tahun tanpa memedulikan perubahan tekanan kondensor dan evaporator.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi volumetrik aktual dan laju aliran massa refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi volumetrik aktual dan laju aliran massa refrigeran dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju massa refrigeran aktual ($\dot{m}_r$) yang dipompa kompresor dengan memperhitungkan seluruh kerugian nyata.</p>
  <h4>Poin bahasan</h4><p>Faktor penurun efisiensi volumetrik aktual: jatuh tekanan katup isap/buang, kebocoran balik (<em>blow-by</em>) melewati ring piston/celah rotor, dan pemanasan uap saat memasuki silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_r = \eta_{v,\text{act}} \cdot \frac{V_d \cdot N}{60 \cdot v_1}$ (kg/s), dengan $N$ putaran (rpm), $V_d$ ($\text{m}^3$/putaran), dan $v_1$ volume spesifik uap isap ($\text{m}^3$/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan volume spesifik $v_1$ dari tabel properti refrigeran pada kondisi tekanan dan suhu isap aktual, lalu kalikan laju volume teoretis dengan $\eta_{v,\text{act}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor bervolume langkah $V_d = 4\times 10^{-4}\,\text{m}^3/\text{putaran}$, berputar pada $N = 1.450\,\text{rpm}$, dengan $\eta_{v,\text{act}} = 0{,}75$ dan volume spesifik uap isap $v_1 = 0{,}07\,\text{m}^3/\text{kg}$ menghasilkan laju massa $\dot{m}_r = 0{,}75 \times (4\times 10^{-4} \times 1450 / 60) / 0{,}07 = 0{,}104\,\text{kg/s}$. Latihan: hitung $\dot{m}_r$ jika putaran naik ke $2.900\,\text{rpm}$ dengan kondisi lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Data efisiensi volumetrik aktual terbaik diperoleh dari peta kinerja pabrikan sesuai AHRI 540. Sumber: Cengel & Boles (2019), Thermodynamics: An Engineering Approach; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3A menuju analisis kerja isentropik pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\eta_{v,\text{cl}}$ teoretis sebagai nilai aktual sehingga kapasitas pendinginan rancangan menjadi terlalu optimistis.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi isentropik (adiabatik) dan suhu buang aktual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi isentropik (adiabatik) dan suhu buang aktual dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai seberapa dekat proses kompresi nyata terhadap proses kompresi ideal tanpa rugi gesekan dan entropi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kerja kompresi isentropik ($h_{2s} - h_1$) terhadap kerja aktual ($h_2 - h_1$); kenaikan suhu buang akibat ketidaksempurnaan kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_s = \frac{h_{2s} - h_1}{h_2 - h_1}$; maka entalpi buang aktual $h_2 = h_1 + \frac{h_{2s} - h_1}{\eta_s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $h_{2s}$ pada tekanan $p_2$ dan entropi konstan $s_2 = s_1$, bagi selisih entalpi ideal dengan $\eta_s$ (tipikal $0{,}65\text{–}0{,}85$), lalu baca suhu buang aktual $T_2$ pada ($p_2, h_2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $h_1 = 400\,\text{kJ/kg}$, $h_{2s} = 432\,\text{kJ/kg}$ (kerja ideal $32\,\text{kJ/kg}$), dan efisiensi isentropik $\eta_s = 0{,}75$, maka kerja aktual per kilogram adalah $32/0{,}75 = 42{,}7\,\text{kJ/kg}$, sehingga $h_2 = 442{,}7\,\text{kJ/kg}$. Latihan: hitung persentase tambahan energi kerja jika $\eta_s$ turun menjadi $0{,}65$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengabaikan perpindahan panas bersih ke casing luar selama proses kompresi. Sumber: Cengel & Boles (2019), Thermodynamics: An Engineering Approach; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B ke perhitungan daya input listrik pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan $\eta_s$ di pembilang bukan penyebut saat menghitung $h_2$, sehingga kerja aktual menjadi lebih kecil daripada ideal.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi mekanik, efisiensi motor, dan daya listrik terminal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi mekanik, efisiensi motor, dan daya listrik terminal dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai seluruh tahapan efisiensi dari kerja fluida internal hingga daya listrik nyata yang terbaca pada kWh meter.</p>
  <h4>Poin bahasan</h4><p>Rugi gesekan mekanik bantalan, piston, dan segel ($\eta_{\text{mech}}$); rugi tembaga dan inti motor listrik ($\eta_{\text{motor}}$); efisiensi keseluruhan kompresor ($\eta_{\text{ov}} = \eta_s \cdot \eta_{\text{mech}} \cdot \eta_{\text{motor}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{W}_{\text{elec}} = \frac{\dot{m}_r (h_{2s} - h_1)}{\eta_s \cdot \eta_{\text{mech}} \cdot \eta_{\text{motor}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan ketiga efisiensi secara berurutan untuk memperkirakan daya listrik terminal total dari daya isentropik fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk daya isentropik fluida $\dot{W}_s = 30\,\text{kW}$, jika $\eta_s = 0{,}78$, $\eta_{\text{mech}} = 0{,}94$, dan $\eta_{\text{motor}} = 0{,}92$, maka efisiensi keseluruhan adalah $0{,}675$ dan daya listrik terminal mencapai $30/0{,}675 = 44{,}4\,\text{kW}$. Latihan: hitung penghematan daya listrik (kW) bila motor diganti ke kelas efisiensi premium $\eta_{\text{motor}} = 0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Rugi inverter VFD dihitung terpisah bila digunakan kendali kecepatan variabel (Bab 10). Sumber: Cengel & Boles (2019), Thermodynamics: An Engineering Approach; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian efisiensi pada Bab 3A–3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya poros katalog sebagai daya listrik terminal saat menghitung ukuran kabel dan pemutus arus.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh superheat isap terhadap kapasitas dan efisiensi volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh superheat isap terhadap kapasitas dan efisiensi volumetrik dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dua efek berlawanan dari <em>suction superheat</em>: mencegah masuknya cairan versus menaikkan volume spesifik $v_1$.</p>
  <h4>Poin bahasan</h4><p><em>Useful superheat</em> di dalam evaporator vs <em>non-useful superheat</em> di pipa isap panas; kenaikan $v_1$ menurunkan $\dot{m}_r$ sekaligus menaikkan suhu buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaruh kerapatan: $\dot{m}_r \propto 1/v_1$; rentang aman tipikal $5\text{–}10\,\text{K}$ di katup isap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa penurunan $\dot{m}_r$ akibat kenaikan suhu isap berlebih ($>15\text{–}20\,\text{K}$) pada suhu evaporasi sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan berlebih di pipa isap sepanjang $15\,\text{m}$ tanpa isolasi yang menaikkan $T_1$ sebesar $12\,\text{K}$ dapat memperbesar volume spesifik $v_1$ sekitar $4\text{–}6\%$, sehingga kapasitas pendinginan turun dengan proporsi serupa dan suhu buang ikut naik lebih dari $15\,\text{K}$. Latihan: sebutkan mengapa isolasi pipa isap wajib utuh di daerah beriklim tropis.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan katup ekspansi termal (TXV/EXV) dibahas rinci pada Buku 52. Sumber: Cengel & Boles (2019), Thermodynamics: An Engineering Approach; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi jembatan ke pencegahan <em>overheating</em> (Bab 13) serta <em>slugging</em> (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa isap tidak terisolasi dengan alasan tidak berbahaya asalkan gas tetap berbentuk uap kering.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kompresor Reciprocating (Torak): Single-Acting dan Double-Acting</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konstruksi, mekanisme kerja katup isap/buang, variasi silinder tunggal/ganda, serta kelebihan dan keterbatasan kompresor torak dalam aplikasi refrigerasi komersial dan industri.</p>

  <details>
  <summary><h3>A. Mekanisme kerja empat tahap dan katup otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme kerja empat tahap dan katup otomatis dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan ekspansi ulang, pengisapan, kompresi, dan pembuangan pada satu putaran poros engkol kompresor torak.</p>
  <h4>Poin bahasan</h4><p>Komponen utama: silinder, piston, ring piston, batang penghubung (<em>connecting rod</em>), poros engkol, pelat katup (<em>valve plate</em>), serta katup buluh/cincin yang bekerja murni akibat beda tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja $360^\circ$ poros engkol; waktu buka/tutup katup dikendalikan $\Delta p$ melintasi pelat katup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri diagram $P$–$V$ indikator kompresor torak: identifikasi titik buka katup isap setelah uap sisa berekspansi, serta tonjolan tekanan akibat rugi katup saat buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rasio tekanan $r_p = 5$ dengan $c = 4\%$, sekitar $12\text{–}15\%$ langkah isap awal piston habis terpakai hanya untuk mengekspansi uap sisa sebelum tekanan silinder turun di bawah $p_1$ dan katup isap terbuka. Latihan: sebutkan akibat mekanis jika pegas katup buang patah sebagian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika batang penggerak motor bakar (lihat Buku 13–17). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Memulai pendalaman keluarga teknologi pertama setelah Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap katup kompresor torak digerakkan oleh poros nok (<em>camshaft</em>) seperti pada mesin pembakaran dalam.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi single-acting versus double-acting</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada konfigurasi single-acting versus double-acting dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompresor torak kerja tunggal yang umum pada refrigerasi komersial dari kerja ganda untuk skala industri besar.</p>
  <h4>Poin bahasan</h4><p><em>Single-acting</em> (kompresi hanya di sisi atas kepala piston, konstruksi sederhana dan ringkas); <em>double-acting</em> (kompresi di kedua sisi piston menggunakan batang piston dan <em>crosshead</em>, lazim pada sistem industri tekanan besar atau amonia besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Volume langkah <em>double-acting</em>: $V_{d,\text{DA}} = \frac{\pi}{4} (2 D^2 - d_{\text{rod}}^2) L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih volume langkah antara kedua desain untuk diameter silinder $D$ dan langkah $L$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder berdiameter $D = 0{,}10\,\text{m}$, langkah $L = 0{,}10\,\text{m}$, dan diameter batang piston $d_{\text{rod}} = 0{,}025\,\text{m}$ menghasilkan $V_d = 785\,\text{cm}^3$ pada <em>single-acting</em>, namun mencapai $1.522\,\text{cm}^3$ (hampir $2\times$) pada <em>double-acting</em>. Latihan: sebutkan satu keunggulan mekanis penambahan <em>crosshead</em> pada silinder besar.</p>
  <h4>Batas Cakupan</h4><p>Kompresor <em>double-acting</em> untuk proses gas petrokimia dibahas di Buku 79–80. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4A menuju susunan silinder majemuk di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengurangan luas penampang batang piston ($d_{\text{rod}}$) ketika menghitung volume sisi bawah kompresor <em>double-acting</em>.</p>
  </details>
  <details>
  <summary><h3>C. Susunan multi-silinder (inline, V, W) dan keseimbangan getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada susunan multi-silinder (inline, v, w) dan keseimbangan getaran dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kompresor torak berkapasitas besar memakai banyak silinder kecil untuk meratakan torsi dan menekan getaran.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi $2$, $4$, $6$, hingga $8$ silinder dalam tata letak <em>inline</em>, V, atau W; penurunan denyut aliran gas (<em>pulsation</em>) dan getaran mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi denyut buang ($f_{\text{pulse}} = z \cdot N / 60$, Hz), dengan $z$ jumlah silinder <em>single-acting</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan puncak torsi dan frekuensi denyut tekanan gas buang pada susunan $2$ silinder versus $6$ silinder untuk kapasitas total sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor $6$ silinder yang berputar pada $1.450\,\text{rpm}$ menghasilkan denyut pembuangan $6 \times 1450/60 = 145\,\text{Hz}$ dengan amplitudo tekanan per langkah jauh lebih lembut dibanding kompresor $1$ silinder ($24{,}2\,\text{Hz}$) bervolume total sama. Latihan: sebutkan fungsi <em>muffler</em> buang di dekat kompresor torak multi-silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis modal elemen hingga pondasi beton. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B dan menyiapkan pengendalian kapasitas <em>unloader</em> di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pipa tembaga kaku tanpa tekukan peredam getar (<em>vibration absorber</em>) tepat di saluran buang kompresor torak.</p>
  </details>
  <details>
  <summary><h3>D. Batas rasio tekanan dan aplikasi kompresi dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas rasio tekanan dan aplikasi kompresi dua tahap dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas aman operasi satu tahap pada kompresor torak dan kapan beralih ke kompresi bertingkat (<em>two-stage</em>).</p>
  <h4>Poin bahasan</h4><p>Dampak rasio tekanan tinggi ($r_p > 8\text{–}10$) terhadap anjloknya efisiensi volumetrik dan lonjakan suhu buang; keuntungan membagi rasio tekanan menjadi $r_{p,\text{tahap}} = \sqrt{r_{p,\text{tot}}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan antar-tahap optimal ($p_i = \sqrt{p_1 \cdot p_2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $r_p$ melebihi batas pabrikan ($\sim 8\text{–}10$ pada HFC/amonia), hitung tekanan antar-tahap optimal dan evaluasi pemakaian kompresor <em>compound</em> dua tahap dengan pendingin antara (<em>intercooler</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>blast freezer</em> pada $p_1 = 0{,}8\,\text{bar abs}$ dan $p_2 = 12{,}8\,\text{bar abs}$ ($r_p = 16$), kompresi dua tahap dengan $p_i = \sqrt{0{,}8 \times 12{,}8} = 3{,}2\,\text{bar abs}$ menurunkan rasio tekanan tiap tahap menjadi hanya $4{,}0$, sehingga efisiensi volumetrik melonjak dan suhu buang tetap aman. Latihan: hitung $p_i$ bila $p_1 = 1{,}0\,\text{bar abs}$ dan $p_2 = 9{,}0\,\text{bar abs}$.</p>
  <h4>Batas Cakupan</h4><p>Desain penukar kalor <em>intercooler</em> rinci dibahas pada Buku 49 dan 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3A ke solusi teknis nyata untuk aplikasi suhu sangat rendah.</p>
  <h4>Kesalahan umum</h4><p>Memaksa kompresor torak satu tahap bekerja pada rasio tekanan $15:1$ dengan alasan suhu ruang mesin masih dingin.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan, keterbatasan, dan tren penggantian oleh scroll/screw</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kelebihan, keterbatasan, dan tren penggantian oleh scroll/screw dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai posisi kompresor torak modern di tengah persaingan ketat dengan teknologi <em>scroll</em> dan <em>screw</em>.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: toleransi rasio tekanan fleksibel, harga terjangkau pada daya menengah, mudah diservis (semi-hermetik), baik untuk beban CO$_2$ transkritikal dan amonia; keterbatasan: getaran tinggi, banyak bagian bergerak (katup aus), dan rentan <em>liquid slugging</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah komponen bergerak (ring, katup, batang piston, engkol) dibanding <em>scroll</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar kriteria pemilihan: pilih torak untuk aplikasi suhu rendah/tinggi tekanan (CO$_2$, R717) atau kebutuhan perawatan modular lokal; pertimbangkan <em>scroll/screw</em> untuk kebisingan rendah dan efisiensi beban parsial.</p>
  <h4>Contoh &amp; latihan</h4><p>Di segmen AC komersial $10\text{–}70\,\text{kW}$, kompresor torak sebagian besar telah tergeser oleh <em>scroll</em> karena jumlah komponen bergeraknya turun jauh dan tingkat kebisingannya lebih senyap $5\text{–}10\,\text{dBA}$. Latihan: sebutkan satu aplikasi refrigerasi industri modern di mana kompresor torak tetap dominan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum beralih ke kompresor <em>rotary</em> di Bab 5. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Berpindah dari mekanisme gerak bolak-balik (Bab 4) ke gerak putar (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompresor torak sudah sepenuhnya usang tanpa mengenali perannya yang kuat pada sistem CO$_2$ dan <em>cold storage</em> semi-hermetik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kompresor Rotary: Rolling Piston dan Rotary Vane</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kompresor perpindahan positif tipe putar berkapasitas kecil-menengah—rolling piston dan rotary vane—yang mendominasi pasar AC split rumah tangga, dispenser, dan unit pendingin kompak.</p>

  <details>
  <summary><h3>A. Konstruksi dan prinsip kerja rolling piston</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada konstruksi dan prinsip kerja rolling piston dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana piston silinder eksentrik yang bergulir di dalam ruang silinder membentuk ruang isap dan kompresi secara kontinu.</p>
  <h4>Poin bahasan</h4><p>Komponen: poros eksentrik, <em>roller</em> silinder, sudu penyekat berpegas (<em>sliding vane</em>), serta lubang isap tanpa katup isap dan katup buang tunggal; keunggulan ukuran sangat kompak dan harga ekonomis.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume langkah: $V_d = \pi (R^2 - r^2) L$, dengan $R$ jari-jari silinder, $r$ jari-jari luar roller, dan $L$ panjang axial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri perubahan volume kedua ruang (isap dan kompresi) selama satu putaran $360^\circ$: penyedotan terjadi terus-menerus tanpa jeda langkah ekspansi ulang besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor <em>rolling piston</em> AC split dengan $R = 2{,}5\,\text{cm}$, $r = 2{,}0\,\text{cm}$, dan panjang $L = 3{,}0\,\text{cm}$ memiliki volume langkah $V_d = \pi (2{,}5^2 - 2{,}0^2) \times 3{,}0 = 21{,}2\,\text{cm}^3/\text{putaran}$. Latihan: hitung laju volume teoretis pada putaran $3.000\,\text{rpm}$ ($63{,}6\,\text{L/menit}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan pada konstruksi hermetik kecil-menengah; bukan untuk <em>chiller</em> ratusan kW. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4E ke desain <em>twin rotary</em> dan <em>rotary vane</em>.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>rolling piston</em> memiliki katup isap pelat seperti kompresor torak; penyekat utamanya dilakukan oleh sudu geser (<em>vane</em>).</p>
  </details>
  <details>
  <summary><h3>B. Kompresor twin rotary untuk menekan getaran dan torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor twin rotary untuk menekan getaran dan torsi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keuntungan menumpuk dua ruang <em>rolling piston</em> berlawanan fasa $180^\circ$ pada satu poros.</p>
  <h4>Poin bahasan</h4><p>Penyeimbangan gaya eksentrik dan fluktuasi torsi; kemampuan beroperasi stabil pada putaran inverter rendah maupun tinggi ($15\text{–}120\,\text{Hz}$); penurunan tingkat kebisingan dan getaran pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa ($180^\circ$); rentang rasio kapasitas inverter ($1:4$ hingga $1:6$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil puncak torsi kompresor tunggal terhadap <em>twin rotary</em> saat beroperasi pada beban parsial kecepatan rendah ($20\text{–}30\,\text{Hz}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan rendah inverter ($1.200\,\text{rpm}$), kompresor <em>single rotary</em> cenderung bergetar lebih kuat akibat torsi puncak tunggal per putaran. Arsitektur <em>twin rotary</em> membagi volume menjadi dua ruang $180^\circ$ terpisah sehingga torsi jauh lebih halus. Latihan: sebutkan satu alasan mengapa <em>twin rotary</em> populer pada AC split inverter hemat energi.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan modulasi inverter VFD dibahas terpadu pada Bab 10. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5A menuju perbandingan dengan <em>rotary vane</em> di Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penambahan satu ruang eksentrik membuat kebisingan menjadi dua kali lipat lebih keras.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi dan prinsip kerja rotary vane (sliding vane)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada konstruksi dan prinsip kerja rotary vane (sliding vane) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme kompresor multi-sudu yang meluncur radial di dalam alur rotor akibat gaya sentrifugal.</p>
  <h4>Poin bahasan</h4><p>Rotor eksentrik dengan $2$ hingga $8$ sudu geser (<em>sliding vanes</em>); beberapa kantong kompresi bekerja serentak sehingga aliran sangat rata; pelumasan dinding untuk menyegel ujung sudu terhadap stator.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah sudu ($z_v$); rugi gesekan ujung sudu pada stator ($P_{\text{fric}} \propto \mu N_v v$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keseimbangan jumlah sudu: semakin banyak sudu makin rata denyut tekanan, namun makin tinggi rugi gesek mekanik dan kebutuhan penyegelan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor <em>rotary vane</em> banyak dipakai pada sistem AC kendaraan (<em>automotive A/C</em>) dan pendingin portabel karena rasio kapasitas terhadap bobotnya kecil serta minim denyut gas. Latihan: sebutkan mengapa keausan ujung sudu sangat dipengaruhi oleh ketersediaan film oli pelumas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresor udara <em>rotary vane</em> industri umum (lihat Buku 79–80). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5B ke karakteristik ruang isap &amp; kebocoran di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresor <em>rotary vane</em> mampu bekerja kering tanpa oli di antara ujung sudu dan dinding stator.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan efisiensi volumetrik dan celah kebocoran internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keunggulan efisiensi volumetrik dan celah kebocoran internal dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa kompresor <em>rotary</em> memiliki volume ruang sisa kecil namun rentan terhadap kebocoran balik internal.</p>
  <h4>Poin bahasan</h4><p><em>Clearance volume</em> sangat rendah ($1\text{–}2\%$) menghasilkan $\eta_v$ tinggi ($85\text{–}90\%$); tidak ada katup isap mengurangi rugi tekanan masuk; celah mikro antara <em>roller</em>, pelat ujung, dan <em>vane</em> menentukan tingkat <em>internal leakage</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi celah aksial/radial tipikal ($5\text{–}20\,\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva efisiensi volumetrik kompresor <em>rotary</em> terhadap <em>reciprocating</em> saat rasio tekanan meningkat dari $r_p = 3$ ke $r_p = 6$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi AC tropis ($r_p \approx 3{,}5$), kompresor <em>rolling piston</em> dapat mencapai efisiensi volumetrik $>88\%$ karena nyaris tidak ada ruang mati ekspansi ulang. Namun bila toleransi celah aus menjadi $>40\,\mu\text{m}$, kebocoran balik panas langsung menjatuhkan kapasitas pendinginan. Latihan: sebutkan mengapa oli refrigeran berfungsi ganda sebagai penyegel celah pada kompresor <em>rotary</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail permesinan presisi mikron berada pada bidang Teknik Manufaktur. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3A–3B khusus untuk keluarga <em>rotary</em>.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran akurasi viskositas oli dalam menjaga kerapatan penyegelan celah internal kompresor putar.</p>
  </details>
  <details>
  <summary><h3>E. Kebutuhan akumulator isap terintegrasi dan batas kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kebutuhan akumulator isap terintegrasi dan batas kapasitas dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa hampir seluruh kompresor <em>rolling piston</em> dilengkapi tabung akumulator langsung di sisi isap.</p>
  <h4>Poin bahasan</h4><p>Fungsi <em>suction accumulator</em> eksternal pada shell: memisahkan tetesan cairan refrigeran agar tidak masuk langsung ke ruang putar; batas kapasitas ekonomis umumnya di bawah $15\text{–}20\,\text{kW}$ (sebelum beralih ke <em>scroll</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas khas AC rumah tangga ($2{,}5\text{–}10\,\text{kW}$ / $0{,}7\text{–}3\,\text{RT}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orientasi pemasangan tabung akumulator serta ketersediaan lubang pengembalian oli (<em>oil bleed hole</em>) di dasar pipa U di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir semua unit AC split $0{,}5\text{–}2{,}5\,\text{PK}$ menyertakan tabung vertikal silinder tepat di samping cangkang kompresor <em>rolling piston</em> sebagai akumulator isap untuk menangkap lonjakan refrigeran cair saat transisi katup 4-arah (<em>defrost</em> atau <em>start-up</em>). Latihan: sebutkan risiko jika lubang pengembalian oli di dasar akumulator tersumbat kotoran.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam <em>liquid slugging</em> dibahas khusus di Bab 14. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar pembaca ke teknologi kompresor <em>scroll</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melepas akumulator bawaan pabrik ketika mengganti kompresor <em>rolling piston</em> demi menghemat ruang pipa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kompresor Scroll: Geometri Involute dan Operasi Bebas Katup Isap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas prinsip kerja kompresor scroll (spiral), keuntungan kepatuhan radial/aksial untuk ketahanan terhadap tetesan cairan, rasio volume terpasang (fixed Vi), serta perannya di sistem komersial menengah.</p>

  <details>
  <summary><h3>A. Geometri sepasang spiral (fixed dan orbiting scroll)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada geometri sepasang spiral (fixed dan orbiting scroll) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana dua bilah involute membentuk kantong bulan sabit yang bergerak menyusut menuju lubang buang tengah.</p>
  <h4>Poin bahasan</h4><p>Satu spiral diam (<em>fixed scroll</em>) dan satu spiral mengorbit tanpa berputar pada porosnya sendiri (<em>orbiting scroll</em>) dijaga oleh <em>Oldham coupling</em>; beberapa pasang kantong mengisap, mengompresi, dan membuang secara serentak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah putaran spiral; eksentrisitas orbit ($e_o$, mm); tinggi bilah scroll ($h_s$, mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri tiga langkah siklus kontinu: kantong terluar terbuka mengisap uap, lalu terperangkap bergerak ke pusat sambil mengecil volumenya, dan dilepas melalui lubang buang pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena proses kompresi berlangsung terus-menerus selama $360^\circ$ melalui $2\text{–}3$ pasang kantong secara paralel, fluktuasi torsi puncak kompresor <em>scroll</em> jauh lebih halus dibanding torak satu silinder. Latihan: jelaskan fungsi cincin <em>Oldham coupling</em> agar spiral pengorbit tidak berputar bebas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan parametrik kurva involute CNC pabrik. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5E menuju fitur kepatuhan mekanik scroll pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira spiral pengorbit (<em>orbiting scroll</em>) berputar penuh pada sumbu pusatnya seperti rotor turbin.</p>
  </details>
  <details>
  <summary><h3>B. Kepatuhan radial dan aksial (compliance) untuk ketahanan cairan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kepatuhan radial dan aksial (compliance) untuk ketahanan cairan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa desain <em>compliant scroll</em> lebih tahan terhadap masuknya sedikit refrigeran cair dibanding kompresor torak.</p>
  <h4>Poin bahasan</h4><p>Kemampuan bilah scroll bergeser sedikit secara radial (<em>radial compliance</em>) dan aksial (<em>axial compliance</em>) saat menghadapi lonjakan tekanan cairan mendadak atau serpihan kecil; segel ujung bilah menggunakan tekanan balik gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak celah pengamanan aksial/radial mikro; gaya tekan balik segel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas toleransi: <em>compliance</em> membantu meredam percikan cairan ringan (<em>floodback</em> sesaat), tetapi bukan jaminan kebal terhadap banjir cairan penuh berkepanjangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sejumlah kecil cairan tak termampatkan masuk ke kantong kompresi <em>scroll</em>, spiral pengorbit dapat sedikit membuka celah radial untuk melepaskan lonjakan tekanan tanpa langsung mematahkan pelat katup seperti pada kompresor torak. Latihan: mengapa kompresor <em>scroll</em> tetap membutuhkan pengaturan <em>superheat</em> evaporator yang sehat?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyeluruh kerusakan <em>liquid slugging</em> dibahas di Bab 14. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A dan menyiapkan analisis rasio volume tetap pada Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Melepas kontrol <em>superheat</em> pada sistem <em>scroll</em> dengan anggapan kompresor ini $100\%$ kebal cairan.</p>
  </details>
  <details>
  <summary><h3>C. Rasio volume terpasang (fixed Vi) dan rugi over/under-compression</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rasio volume terpasang (fixed vi) dan rugi over/under-compression dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis konsekuensi geometri spiral yang memiliki rasio kompresi internal tetap ($V_i$) saat tekanan operasi berubah.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>under-compression</em> (tekanan kondensor sistem lebih tinggi daripada tekanan buang internal, gas mengalir balik ke kantong) dan <em>over-compression</em> (tekanan internal melampaui kondensor sehingga membuang kerja ekstra).</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{p,i} = V_i^k$, dengan $k = c_p/c_v$ eksponen isentropik refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio tekanan desain internal $r_{p,i}$ terhadap rasio tekanan sistem aktual $r_p = p_2/p_1$: kinerja puncak dicapai tepat ketika $r_p = r_{p,i}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor <em>scroll</em> AC komersial memiliki $V_i = 2{,}5$ untuk refrigeran dengan $k = 1{,}15$, sehingga $r_{p,i} = 2{,}5^{1{,}15} = 2{,}87$. Jika dipakai pada sistem suhu rendah dengan $r_p = 6{,}0$, terjadi <em>under-compression</em> berat dan konsumsi daya membengkak. Latihan: hitung $r_{p,i}$ bila $V_i = 3{,}2$ dan $k = 1{,}15$.</p>
  <h4>Batas Cakupan</h4><p>Katup buang <em>reed valve</em> opsional membantu mengurangi rugi <em>over-compression</em> tetapi tidak mengatasi <em>under-compression</em>. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A ke perilaku efisiensi <em>scroll</em> di luar titik desain.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kompresor <em>scroll</em> ber-<em>Vi</em> rendah khusus AC ($+5^\circ\text{C}$) pada ruang beku ($-25^\circ\text{C}$) tanpa penyesuaian desain.</p>
  </details>
  <details>
  <summary><h3>D. Injeksi uap (vapor injection / economizer) untuk suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada injeksi uap (vapor injection / economizer) untuk suhu rendah dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara port injeksi menengah (<em>vapor injection</em>) memperluas rentang operasi dan kapasitas <em>scroll</em> pada rasio tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Aliran sebagian refrigeran melalui penukar kalor subcooler (<em>economizer</em>) lalu disuntikkan langsung ke kantong tengah kompresi; menurunkan suhu buang dan meningkatkan kapasitas pendinginan/pemanasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan kapasitas ($+15\text{–}30\%$) dan penurunan suhu buang ($15\text{–}30\,\text{K}$) pada kondisi <em>lift</em> tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kebutuhan injeksi uap ketika kompresor <em>scroll</em> dipakai pada aplikasi <em>heat pump</em> musim dingin atau <em>cold storage</em> suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi evaporasi $-20^\circ\text{C}$ dan kondensasi $+45^\circ\text{C}$, penyuntikan uap bertekanan menengah langsung ke kantong kompresi mendinginkan uap yang sedang ditekan sehingga suhu buang tetap aman di bawah $115^\circ\text{C}$. Latihan: sebutkan manfaat tambahan peningkatan <em>subcooling</em> cairan di evaporator akibat rangkaian <em>economizer</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema sirkuit VRF multi-unit penuh (milik Buku 54). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6C ke pencegahan <em>overheating</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang port injeksi uap tanpa pengatur ekspansi tersendiri sehingga cairan berlebih masuk ke tengah ruang spiral.</p>
  </details>
  <details>
  <summary><h3>E. Posisi pasar scroll: AC komersial, heat pump, dan tandem rack</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada posisi pasar scroll: ac komersial, heat pump, dan tandem rack dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan komparatif kompresor <em>scroll</em> serta arsitektur pemasangan paralel (<em>tandem/trio</em>) untuk kapasitas lebih besar.</p>
  <h4>Poin bahasan</h4><p>Rentang kapasitas tunggal ($5\text{–}100+\,\text{kW}$); pemasangan tandem/trio pada satu jalur isap-buang umum dengan <em>oil equalization line</em>; batas arah putaran tiga fasa (tidak boleh berputar terbalik).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kapasitas tunggal vs tandem ($100\text{–}300\,\text{kW}$); fitur <em>reverse rotation protection</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasang relai pemantau urutan fasa (<em>phase sequence relay</em>) pada instalasi tiga fasa agar kompresor <em>scroll</em> tidak bekerja mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit <em>rooftop chiller</em> $180\,\text{kW}$, penggunaan tiga kompresor <em>scroll</em> $60\,\text{kW}$ secara paralel (<em>trio</em>) memungkinkan tahapan kapasitas $33\%\text{–}67\%\text{–}100\%$ secara mudah dan menjaga redundansi saat satu unit berhenti. Latihan: sebutkan gejala langsung apabila fasa listrik tiga fasa tertukar saat <em>commissioning</em> <em>scroll</em>.</p>
  <h4>Batas Cakupan</h4><p>Sistem VRF kapasitas variabel banyak ruangan dibahas lengkap di Buku 54. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar pembaca ke kompresor ulir (<em>screw</em>) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pipa penyeimbang oli (<em>oil equalization line</em>) saat menyusun kompresor <em>scroll</em> secara paralel tandem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kompresor Screw (Ulir): Twin-Screw dan Single-Screw</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kompresor perpindahan positif tipe ulir (rotary screw) berkapasitas menengah hingga besar (100–2.500+ kW), yang menjadi tulang punggung chiller industri dan cold storage modern.</p>

  <details>
  <summary><h3>A. Geometri twin-screw (rotor jantan dan betina) serta profil lobus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada geometri twin-screw (rotor jantan dan betina) serta profil lobus dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana putaran berpasangan rotor heliks menjebak uap dan menekannya secara aksial menuju ujung buang.</p>
  <h4>Poin bahasan</h4><p>Susunan lobus asimetris (umumnya $5$ lobus jantan dengan $6$ lekukan betina); pengurangan volume bertahap di sepanjang poros tanpa denyut besar; ketiadaan katup isap dan buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio lobus ($z_1 : z_2 = 5:6$); kecepatan putar nominal ($2.950\,\text{rpm}$ pada $50\,\text{Hz}$, lebih tinggi dengan VFD atau roda gigi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri arah aliran uap refrigeran dari sisi isap (volume maksimum) menyusuri celah heliks yang menyempit hingga terbuka ke lubang buang aksial/radial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada susunan $5:6$, satu putaran rotor jantan menggerakkan rotor betina sebesar $5/6$ putaran ($300^\circ$). Aliran buang kontinu meminimalkan getaran pipa dibanding kompresor torak seukuran $500\,\text{kW}$. Latihan: sebutkan satu keunggulan mekanis ketiadaan katup buang mekanis pada kompresor ulir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresor ulir industri bebas oli untuk udara pabrik (lihat Buku 79–80). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6E ke varian <em>single-screw</em> pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua rotor pada <em>twin-screw</em> berukuran dan berjumlah lobus sama persis.</p>
  </details>
  <details>
  <summary><h3>B. Kompresor single-screw dengan star wheel seimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor single-screw dengan star wheel seimbang dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur satu rotor utama berlekuk dengan dua roda bintang (<em>gate rotors</em>) simetris.</p>
  <h4>Poin bahasan</h4><p>Dua <em>gate rotor</em> berseberangan $180^\circ$ menyeimbangkan gaya beban radial dan aksial pada poros utama; umur bantalan teoretis sangat panjang; suara operasional rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetimbangan gaya radial ($F_{r,1} + F_{r,2} \approx 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan bantalan aksial/radial pada <em>single-screw</em> versus <em>twin-screw</em> saat beroperasi pada beda tekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor <em>twin-screw</em>, tekanan gas mendorong kedua rotor saling menjauh sehingga bantalan harus menanggung beban radial dan aksial besar; pada <em>single-screw</em>, beban tersebut saling meniadakan secara simetris di kedua sisi rotor utama. Latihan: sebutkan satu tantangan keausan utama pada <em>gate rotor</em> non-logam.</p>
  <h4>Batas Cakupan</h4><p>Detail manufaktur presisi profil <em>gate rotor</em> berada di luar cakupan Buku 51. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7A menuju peran krusial injeksi oli di Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua tipe <em>screw</em> bebas beban aksial tanpa memperhatikan desain bantalan dorong (<em>thrust bearing</em>).</p>
  </details>
  <details>
  <summary><h3>C. Peran injeksi oli: penyegelan, pendinginan, dan pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran injeksi oli: penyegelan, pendinginan, dan pelumasan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kompresor <em>screw</em> refrigerasi menginjeksikan oli dalam jumlah besar langsung ke ruang kompresi.</p>
  <h4>Poin bahasan</h4><p>Tiga fungsi simultan oli: (1) menyegel celah mikro antar-lobus agar efisiensi volumetrik tinggi; (2) menyerap sebagian besar panas kompresi sehingga suhu buang rendah ($70\text{–}95^\circ\text{C}$); (3) melumasi bantalan dan rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sirkulasi oli internal; suhu buang tipikal jauh di bawah kompresor torak kering ($<100^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang sistem pemisah oli (<em>oil separator</em>) efisien ($>99\text{–}99{,}9\%$) di hilir saluran buang serta pendingin oli (<em>oil cooler</em>) agar oli tidak terbawa masif ke evaporator.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa injeksi oli, suhu gas buang kompresi pada rasio tekanan $r_p = 8$ dapat melonjak melampaui $130^\circ\text{C}$. Berkat pendinginan langsung oleh oli, suhu buang kompresor <em>screw</em> terjaga di sekitar $80\text{–}90^\circ\text{C}$, sehingga memperpanjang umur pelumas dan motor. Latihan: sebutkan akibat jika <em>oil cooler</em> tersumbat sehingga suhu oli naik ke $110^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyeluruh kembalinya oli ke seluruh sirkuit sistem dibahas di Bab 11. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A–7B ke pengaturan <em>Vi</em> dan <em>slide valve</em> di Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan oli pada kompresor <em>screw</em> sebagai pelumas bantalan semata dan mengabaikan fungsi pendinginan utamanya.</p>
  </details>
  <details>
  <summary><h3>D. Slide valve untuk kendali kapasitas dan penyesuaian Vi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada slide valve untuk kendali kapasitas dan penyesuaian vi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme katup geser (<em>slide valve</em>) yang mengatur panjang efektif ruang kompresi untuk menyesuaikan kapasitas dari $25\%$ hingga $100\%$.</p>
  <h4>Poin bahasan</h4><p>Menggeser <em>slide valve</em> ke arah buang akan mengembalikan sebagian gas isap sebelum dikompresi (<em>bypass</em> internal); beberapa desain modern memakai <em>double slide valve</em> agar rasio volume $V_i$ ikut menyesuaikan tekanan musiman.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang modulasi kapasitas ($25\text{–}100\%$ kontinu); penyesuaian $V_i$ (biasanya $2{,}2\text{–}5{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kurva efisiensi beban parsial: <em>slide valve</em> tunggal cenderung turun efisiensinya di bawah $50\%$ beban karena rugi <em>bypass</em> dan ketidaksesuaian $V_i$; kombinasikan dengan VFD untuk efisiensi beban parsial terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban pendinginan <em>chiller</em> turun ke $40\%$, mengandalkan <em>slide valve</em> murni membuat konsumsi daya spesifik (kW/RT) membengkak dibanding menurunkan putaran poros melalui VFD. Latihan: sebutkan keuntungan menggabungkan <em>slide valve</em> dengan VFD pada kompresor <em>screw</em> industri.</p>
  <h4>Batas Cakupan</h4><p>Analisis pengendalian kapasitas lintas teknologi dirangkum terpadu pada Bab 10. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terbuka vs semi-hermetik pada Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <em>slide valve</em> terus bekerja di posisi minimum ($15\text{–}25\%$) berjam-jam tanpa mempertimbangkan alternatif VFD atau mematikan satu unit paralel.</p>
  </details>
  <details>
  <summary><h3>E. Kompresor screw terbuka versus semi-hermetik dan rentang kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor screw terbuka versus semi-hermetik dan rentang kapasitas dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penerapan <em>open-drive</em> dan <em>semi-hermetic screw</em> pada skala <em>chiller</em> gedung besar hingga pabrik es industri.</p>
  <h4>Poin bahasan</h4><p><em>Semi-hermetic screw</em> (kompak, bebas segel poros, dominan pada <em>chiller</em> HFC/HFO gedung komersial $150\text{–}1.500\,\text{kW}$); <em>open-drive screw</em> (wajib untuk amonia R717, mudah diganti motornya, kapasitas hingga $>3.000\,\text{kW}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kapasitas ($100\text{–}3.000+\,\text{kW}$); efisiensi beban penuh tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih <em>semi-hermetic</em> untuk refrigeran sintetis aman (A1/A2L) di gedung bertingkat; pilih <em>open-drive</em> untuk fasilitas industri amonia atau lokasi dengan kebutuhan akses motor terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik pengolahan makanan beku berkapasitas $2\,\text{MW}$ menggunakan dua kompresor <em>open-drive twin-screw</em> berbasis amonia (R717) $1\,\text{MW}$ lengkap dengan pemisah oli tiga tahap. Latihan: sebutkan dua keuntungan teknis <em>screw</em> dibanding <em>reciprocating</em> pada kapasitas $1\,\text{MW}$.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum beralih ke kompresor dinamik sentrifugal di Bab 8. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Berpindah dari keluarga perpindahan positif (Bab 4–7) ke kompresor dinamik (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor <em>screw</em> untuk beban sangat kecil ($<30\,\text{kW}$) di mana toleransi celah relatif menjadi terlalu besar dan biaya tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kompresor Sentrifugal dan Teknologi Bantalan Magnetik (Oil-Free)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kompresor dinamik sentrifugal untuk kapasitas pendinginan besar serta lompatan efisiensi melalui teknologi bantalan magnetik bebas oli (oil-free magnetic bearing centrifugal).</p>

  <details>
  <summary><h3>A. Prinsip kerja kompresor dinamik sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada prinsip kerja kompresor dinamik sentrifugal dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana energi kinetik impeler berputar cepat diubah menjadi tekanan statis di dalam <em>diffuser</em> dan <em>volute</em>.</p>
  <h4>Poin bahasan</h4><p>Peningkatan kecepatan tangensial uap melalui impeler radial; konversi kecepatan menjadi tekanan (persamaan Euler turbomachinery); rentang kapasitas besar ($140\text{–}10.000+\,\text{kW}$); operasi dua tahap untuk <em>lift</em> tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja spesifik Euler: $w = u_2 c_{u2} - u_1 c_{u1}$; kecepatan ujung impeler ($u_2 = \pi D N / 60$, m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan perubahan laju aliran sistem tidak memicu titik <em>surge</em> (aliran balik berosilasi) atau <em>choke</em> (batas kecepatan sonik di sudu).</p>
  <h4>Contoh &amp; latihan</h4><p>Impeler sentrifugal berdiameter $0{,}25\,\text{m}$ yang berputar pada $20.000\,\text{rpm}$ memiliki kecepatan ujung $u_2 = \pi \times 0{,}25 \times 20000 / 60 = 261{,}8\,\text{m/s}$, sanggup menghasilkan kenaikan tekanan besar dalam dua tahap kompak. Latihan: hitung kenaikan tekanan kerja secara kualitatif bila putaran impeler dinaikkan $20\%$ (hukum afinitas $\Delta p \propto N^2$).</p>
  <h4>Batas Cakupan</h4><p>Aerodinamika profil sudu impeler detail dan CFD dibahas pada Buku 79–80. Sumber: Danfoss (2024), Turbocor Oil-Free Compressors Portfolio; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7E menuju batasan operasi <em>surge</em> pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganalogikan kompresor sentrifugal seperti kompresor torak; pada sentrifugal, tekanan maksimum dibatasi langsung oleh kecepatan putar dan sifat berat molekul uap.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena surge, stonewall (choke), dan peta operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fenomena surge, stonewall (choke), dan peta operasi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua batas aliran kritis kompresor dinamik yang wajib dihindari oleh sistem kendali.</p>
  <h4>Poin bahasan</h4><p><em>Surge</em> (terjadi saat aliran terlalu kecil untuk melawan rasio tekanan tinggi sehingga gas berbalik arah dengan getaran keras dan bunyi berdenyut); <em>stonewall/choke</em> (batas aliran maksimum saat kecepatan gas mendekati Mach $1$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Surge margin</em> ($SM = \frac{\dot{m}_{\text{op}} - \dot{m}_{\text{surge}}}{\dot{m}_{\text{op}}} \times 100\%$); <em>inlet guide vanes</em> (IGV) dan <em>hot-gas bypass</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur kendali kecepatan (VFD) dan bukaan IGV agar titik kerja selalu berada di sisi kanan garis <em>surge</em> pada seluruh musim operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>chiller</em> gedung saat musim hujan malam hari (beban pendinginan turun ke $25\%$), jika suhu air kondensor tetap tinggi akibat menara pendingin kotor, rasio tekanan tetap tinggi sementara aliran kecil—kompresor sentrifugal konvensional berisiko masuk ke kondisi <em>surge</em>. Latihan: sebutkan satu tindakan pengendalian langsung yang mencegah <em>surge</em> saat beban sangat rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva aerodinamika kompresor industri multi-tahap (lihat Buku 79–80). Sumber: Danfoss (2024), Turbocor Oil-Free Compressors Portfolio; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A dan menyiapkan bahasan teknologi bebas oli di Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bunyi dengung bergetar keras saat beban rendah adalah suara normal kompresor sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi bantalan magnetik bebas oli (oil-free magnetic bearing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada teknologi bantalan magnetik bebas oli (oil-free magnetic bearing) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana levitasi magnetik aktif menggantikan bantalan oli hidrodinamik dan menghilangkan seluruh sistem manajemen oli.</p>
  <h4>Poin bahasan</h4><p>Motor magnet permanen kecepatan tinggi dengan VFD terintegrasi; poros melayang tanpa kontak mekanis sehingga gesekan mendekati nol; ketiadaan oli menghilangkan pelapisan oli di tabung evaporator/kondensor (<em>oil fouling</em>); penggunaan <em>touchdown bearings</em> saat mati listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas modul contoh industri (Danfoss Turbocor 2024): $140\text{–}1.600\,\text{kW}$ ($40\text{–}450\,\text{RT}$); bobot jauh lebih ringan (mis. $120\text{–}375\,\text{kg}$); tingkat suara $\sim 77\,\text{dBA}$ pada $1{,}5\,\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penghematan energi tahunan akibat hilangnya lapisan oli penurun koefisien perpindahan kalor ($4\%$ kontaminasi oli dapat menurunkan efisiensi penukar kalor hingga $\sim 9\text{–}10\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Berdasarkan dokumentasi pabrikan Danfoss (2024), penghilangan sistem oli memangkas biaya perawatan tahunan (tipikal ~USD $3.650$/tahun untuk manajemen oli <em>chiller</em> konvensional) serta memberi lonjakan efisiensi beban parsial (IPLV) sekitar $30\text{–}50\%$ dibanding <em>screw</em> kecepatan tetap. Latihan: sebutkan dua alasan mengapa <em>oil-free magnetic bearing</em> sangat diminati pada pusat data (<em>data center</em>).</p>
  <h4>Batas Cakupan</h4><p>Detail rangkaian elektronik pengendali levitasi magnetik berada di luar lingkup buku ini. Sumber: Danfoss (2024), Turbocor Oil-Free Compressors Portfolio; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8B dan menghubungkan ke tren efisiensi rendah GWP di Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresor bebas oli tidak membutuhkan bantalan cadangan mekanis saat terjadi pemadaman listrik mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Kompatibilitas refrigeran rendah GWP pada sentrifugal modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompatibilitas refrigeran rendah gwp pada sentrifugal modern dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami adaptasi kompresor sentrifugal bantalan magnetik terhadap refrigeran generasi baru ber-GWP sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Transisi dari R134a ke R513A, R515B, dan HFO R1234ze (kelas A1 non-flammable atau A2L) dengan bobot molekul besar yang ideal bagi impeler sentrifugal bertekanan sedang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian kecepatan sonik gas; batas <em>lift</em> tekanan per tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa peta operasi (<em>operating map</em>) model <em>low-lift</em> versus <em>high-lift</em> saat mengganti refrigeran ke HFO-1234ze agar kapasitas tetap tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Model kompresor bebas oli modern (seperti keluarga TTS/TGS/VTX) menawarkan fleksibilitas untuk memakai R513A, R515B, maupun R1234ze guna mematuhi regulasi pengurangan GWP global tanpa mengorbankan keandalan operasi $24/7$. Latihan: sebutkan alasan mengapa refrigeran bertekanan rendah dan bermassa molekul besar menguntungkan desain impeler sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Regulasi kuota F-Gas dan perhitungan GWP lengkap berada di Buku 50. Sumber: Danfoss (2024), Turbocor Oil-Free Compressors Portfolio; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8C dengan Buku 50 dan seleksi kompresor Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengganti refrigeran langsung (<em>drop-in</em>) pada kompresor sentrifugal lama tanpa memverifikasi kecepatan ujung impeler terhadap kecepatan sonik gas baru.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi beban parsial (IPLV) dan arus mula sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi beban parsial (iplv) dan arus mula sangat rendah dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keunggulan penggerak kecepatan variabel bawaan dan arus <em>soft start</em> pada kompresor sentrifugal magnetik.</p>
  <h4>Poin bahasan</h4><p>Arus mula sangat kecil (beberapa ampere saja vs $250\text{–}350\,\text{A}$ pada kompresor konvensional seukuran); nilai IPLV sangat tinggi karena dominasi operasi gedung pada beban $50\text{–}75\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembobotan IPLV AHRI: $0{,}01 A + 0{,}42 B + 0{,}45 C + 0{,}12 D$ (beban $100\%, 75\%, 50\%, 25\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai IPLV atau kW/RT rata-rata tertimbang menggunakan empat titik beban standar untuk membandingkan efisiensi musiman nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus pembandingan <em>chiller</em> $880\,\text{kW}$ ($250\,\text{RT}$) Danfoss (2024), IPLV kompresor sentrifugal magnetik tercatat $0{,}34\,\text{kW/RT}$ dibanding $0{,}49\,\text{kW/RT}$ pada <em>screw</em> eksisting—hemat sekitar $31\%$ listrik tahunan. Latihan: berapa persentase bobot waktu operasi gedung yang berada di beban $50\%$ dan $75\%$ menurut rumus IPLV ($87\%$)?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan IPLV sistem <em>chiller</em> lengkap mengikuti AHRI 550/590. Sumber: Danfoss (2024), Turbocor Oil-Free Compressors Portfolio; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar pembaca ke karakteristik aliran-tekanan lintas tipe pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi <em>chiller</em> gedung perkantoran hanya dari angka beban penuh $100\%$ (titik A), padahal $87\%$ waktunya berjalan di beban $50\text{–}75\%$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Karakteristik Aliran versus Tekanan dan Peta Operasi (Operating Envelope)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan kurva aliran terhadap tekanan antara kompresor perpindahan positif dan sentrifugal, serta mengajarkan cara membaca peta operasi (operating envelope) agar kompresor tidak beroperasi di luar batas amannya.</p>

  <details>
  <summary><h3>A. Kurva aliran vs tekanan: positive displacement vs sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kurva aliran vs tekanan: positive displacement vs sentrifugal dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan respon laju aliran kedua keluarga kompresor ketika tekanan kondensor berubah.</p>
  <h4>Poin bahasan</h4><p>Pada <em>positive displacement</em> (kurva curam mendekati vertikal: laju aliran volume hampir konstan meski tekanan naik, hingga batas torsi motor); pada sentrifugal (kurva landai: kenaikan tekanan sedikit saja dapat menurunkan aliran drastis menuju <em>surge</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan kurva $\partial \dot{V} / \partial p_2$ pada putaran tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva tekanan buang terhadap laju aliran untuk kedua tipe guna memperkirakan dampak kondensor kotor terhadap kapasitas pendinginan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan kondensasi naik $20\%$ akibat menara pendingin kotor, kompresor torak/<em>scroll</em> mempertahankan laju volume nyaris stabil (turun ringan karena $\eta_v$), sedangkan kompresor sentrifugal berkecepatan tetap mengalami penurunan laju aliran jauh lebih tajam. Latihan: sebutkan mengapa kompresor sentrifugal sangat diuntungkan oleh air kondensor yang lebih dingin di malam hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi refrigerasi; pembandingan kompresor proses gas industri berada di Buku 79–80. Sumber: AHRI Standard 540 (2020); ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4–8 dalam satu kerangka kurva kerja bersama.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan respon aliran kompresor torak untuk memprediksi perilaku kompresor sentrifugal saat katup buang dicekik.</p>
  </details>
  <details>
  <summary><h3>B. Membaca peta operasi (operating envelope) pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada membaca peta operasi (operating envelope) pabrikan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas suhu evaporasi ($T_{\text{evap}}$) dan kondensasi ($T_{\text{cond}}$) yang diizinkan pada diagram peta operasi.</p>
  <h4>Poin bahasan</h4><p>Empat sisi batas poligon: batas kiri ($T_{\text{evap,min}}$ — risiko vakum/suhu buang tinggi), batas kanan ($T_{\text{evap,max}}$ — risiko arus motor berlebih/<em>overload</em>), batas atas ($T_{\text{cond,max}}$ — batas tekanan casing &amp; rasio tekanan), batas bawah ($T_{\text{cond,min}}$ — cukup $\Delta p$ untuk katup ekspansi &amp; pelumasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang operasi diukur dalam $(T_{\text{evap}}, T_{\text{cond}})$ pada basis suhu jenuh refrigeran ($^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik beban desain puncak musim panas dan beban terendah musim hujan ke dalam diagram peta operasi pabrikan; pastikan keduanya berada nyaman di dalam poligon dengan margin minimal $3\text{–}5\,\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor <em>scroll</em> R410A memiliki batas atas $T_{\text{cond}} = 65^\circ\text{C}$ dan batas kanan $T_{\text{evap}} = +12^\circ\text{C}$. Bila sistem dipasang di atap bersuhu ambien $43^\circ\text{C}$ dengan kondensor kurang terawat, suhu kondensasi bisa menembus $68^\circ\text{C}$ sehingga melanggar amplop operasi. Latihan: apa risiko langsung jika titik kerja keluar melewati batas kanan amplop ($T_{\text{evap}}$ terlalu tinggi)?</p>
  <h4>Batas Cakupan</h4><p>Setiap refrigeran memiliki poligon peta operasi berbeda meskipun nomor model kompresornya sama. Sumber: AHRI Standard 540 (2020); ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9A ke analisis dampak penyimpangan tekanan di Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengira selama kompresor berputar di titik beban puncak desain, ia otomatis aman pada seluruh kondisi awal (<em>pull-down</em>) yang bersuhu evaporasi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Dampak kondisi start-up (pull-down) terhadap batas amplop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada dampak kondisi start-up (pull-down) terhadap batas amplop dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa ruang dingin yang baru dinyalakan dari suhu ruang ($30^\circ\text{C}$) memicu beban puncak arus motor.</p>
  <h4>Poin bahasan</h4><p>Tingginya tekanan isap dan kerapatan uap ($1/v_1$) saat <em>pull-down</em> menyebabkan lonjakan laju massa dan daya poros (<em>peak torque/amps</em>); peran katup pengatur tekanan karter (<em>crankcase pressure regulator</em>, CPR).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya puncak saat <em>pull-down</em> bisa $30\text{–}60\%$ lebih tinggi daripada beban desain stasioner.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa arus motor pada titik suhu evaporasi tertinggi yang mungkin terjadi selama <em>pull-down</em> awal sebelum memilih rating motor dan pemutus arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah <em>cold room</em> bersuhu desain $-18^\circ\text{C}$ baru diisi produk hangat sehingga $T_{\text{evap}}$ melonjak sementara ke $+5^\circ\text{C}$. Kerapatan uap isap yang berlipat ganda membebani arus kompresor melebihi arus kerja nominal (RLA) hingga memicu pengaman termal. Latihan: sebutkan fungsi katup CPR (<em>crankcase pressure regulator</em>) dalam kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan katup CPR di sisi pipa isap dirinci lebih lanjut di Buku 52. Sumber: AHRI Standard 540 (2020); ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9B menuju pencegahan proteksi trip pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas motor kompresor pas-pasan hanya untuk titik desain $-18^\circ\text{C}$ tanpa pengaman batas tekanan isap saat <em>pull-down</em>.</p>
  </details>
  <details>
  <summary><h3>D. Kurva kapasitas dan daya input berbasis polinomial AHRI 540</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kurva kapasitas dan daya input berbasis polinomial ahri 540 dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara menghitung kapasitas pendinginan dan daya listrik kompresor pada titik operasi mana pun menggunakan koefisien polinomial pabrikan.</p>
  <h4>Poin bahasan</h4><p>Model 10 koefisien polinomial AHRI 540 dalam fungsi suhu embun evaporasi ($T_e$) dan kondensasi ($T_c$); pemakaian untuk simulasi energi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>$Y = c_1 + c_2 T_e + c_3 T_c + c_4 T_e^2 + c_5 T_e T_c + c_6 T_c^2 + c_7 T_e^3 + c_8 T_e^2 T_c + c_9 T_e T_c^2 + c_{10} T_c^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan suhu jenuh evaporasi dan kondensasi yang valid (di dalam peta operasi) ke persamaan 10 koefisien pabrikan untuk memperoleh kapasitas $\dot{Q}_e$, daya $\dot{W}$, dan arus $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan 10 koefisien memungkinkan perangkat lunak desain menghitung kapasitas kompresor di titik $(T_e = 5^\circ\text{C}, T_c = 45^\circ\text{C})$ secara presisi dalam hitungan milidetik tanpa interpolasi tabel manual yang rawan salah. Latihan: mengapa koefisien polinomial tersebut dilarang diekstrapolasi di luar batas poligon amplop operasi?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal protokol uji dan syarat pelaporan AHRI 540 disajikan di Bab 15. Sumber: AHRI Standard 540 (2020); ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9B ke standar pemeringkatan kinerja Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi atau mengekstrapolasi polinomial kapasitas untuk jenis refrigeran yang berbeda dari lembar data aslinya.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu ambien tinggi (iklim tropis) terhadap amplop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh suhu ambien tinggi (iklim tropis) terhadap amplop dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tantangan khas sistem refrigerasi di Indonesia dengan suhu udara luar $32\text{–}38^\circ\text{C}$ dan kelembapan tinggi.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu kondensasi sebesar $5\text{–}8\,\text{K}$ memangkas kapasitas pendinginan dan menaikkan konsumsi listrik sekitar $2\text{–}3\%$ per Kelvin; risiko menyentuh batas HPCO dan suhu buang tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Condensing temperature approach</em> ($\Delta T_{\text{cond}} = T_{\text{cond}} - T_{\text{amb}}$, tipikal $10\text{–}15\,\text{K}$ untuk kondensor udara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan desain ukuran kondensor dan aliran udara cukup besar untuk menjaga $T_{\text{cond}}$ tidak melampaui $50\text{–}55^\circ\text{C}$ saat siang terik tropis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu sistem dirancang di negara subtropis ($T_{\text{amb}} = 25^\circ\text{C} \implies T_{\text{cond}} = 40^\circ\text{C}$) lalu dipasang tanpa penyesuaian di Jakarta ($T_{\text{amb}} = 36^\circ\text{C} \implies T_{\text{cond}} = 51^\circ\text{C}$), daya kompresor dapat naik $\sim 25\text{–}30\%$ sementara kapasitas pendinginannya justru menyusut! Latihan: sebutkan satu cara menekan $T_{\text{cond}}$ di daerah tropis lembap.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan laju perpindahan kalor sirip kondensor rinci berada di Buku 52. Sumber: AHRI Standard 540 (2020); ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar pembaca ke pengendalian kapasitas di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai katalog kapasitas kompresor pada kondisi ambien $25^\circ\text{C}$ sebagai kapasitas terjamin di iklim Indonesia $35^\circ\text{C}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengendalian Kapasitas: On/Off, Unloader, Slide Valve, dan VFD</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas enam metode pengendalian kapasitas kompresor refrigerasi agar keluaran pendinginan selalu cocok dengan fluktuasi beban termal tanpa memboroskan energi listrik.</p>

  <details>
  <summary><h3>A. Pengendalian on/off (siklus termostat) dan batas minimum run-time</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengendalian on/off (siklus termostat) dan batas minimum run-time dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode kendali paling sederhana serta risiko kegagalan motor akibat terlalu sering menyala-mati (<em>short cycling</em>).</p>
  <h4>Poin bahasan</h4><p>Pengaturan pita histeresis termostat ($\Delta T_{\text{diff}}$); lonjakan arus mula ($5\text{–}7\times$ arus nominal) memanaskan lilitan motor; batas maksimum <em>starts per hour</em> (tipikal $4\text{–}10\,\text{start/jam}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu siklus total $t_{\text{cyc}} = t_{\text{on}} + t_{\text{off}}$; batas <em>anti-short-cycle timer</em> ($3\text{–}5\,\text{menit}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur pewaktu jeda mati minimum dan kapasitas kompresor tidak terlalu besar (<em>oversized</em>) agar jumlah penyalaan per jam berada di bawah batas katalog pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu kompresor terlalu besar $2\times$ lipat dari beban ruang, ia akan mendinginkan ruang dalam $2\,\text{menit}$ lalu mati $3\,\text{menit}$ ($12\,\text{start/jam}$), sehingga lilitan motor cepat terbakar dan oli belum sempat kembali dari evaporator. Latihan: sebutkan dua dampak buruk <em>short cycling</em> terhadap keandalan kompresor.</p>
  <h4>Batas Cakupan</h4><p>Penerapan logika PID termostat digital rinci dibahas pada sistem kontrol HVAC. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9E ke metode bertahap di Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan <em>anti-short-cycle timer</em> dengan alasan agar suhu ruangan selalu stabil di satu titik desimal.</p>
  </details>
  <details>
  <summary><h3>B. Cylinder unloader pada kompresor torak multi-silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada cylinder unloader pada kompresor torak multi-silinder dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana menonaktifkan sebagian silinder (mengangkat katup isap) menurunkan kapasitas secara bertahap.</p>
  <h4>Poin bahasan</h4><p>Mekanisme <em>suction-valve lifting unloader</em> atau <em>blocked-suction unloader</em> pada kompresor torak $4, 6, 8$ silinder; langkah kapasitas diskrit (mis. $100\%\text{–}75\%\text{–}50\%\text{–}25\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi gesekan mekanik tetap berlangsung pada silinder yang di-<em>unload</em> sehingga COP beban parsial turun ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa agar setidaknya satu bank silinder selalu aktif dan suhu gas buang tidak melonjak akibat sirkulasi gas panas internal saat terlalu lama beroperasi pada kapasitas minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor torak $6$ silinder ($3$ bank), menonaktifkan dua bank menurunkan kapasitas ke $33\%$ sambil tetap mempertahankan tekanan isap stabil tanpa mematikan motor utama. Latihan: mengapa daya listrik tidak ikut turun tepat ke $33\%$ saat kapasitas diturunkan ke $33\%$ dengan <em>unloader</em>?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada kompresor torak multi-silinder semi-hermetik/terbuka. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A dan menyiapkan alternatif <em>hot-gas bypass</em> di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan terlalu banyak silinder sehingga pendinginan motor oleh uap refrigeran isap ikut melemah drastis.</p>
  </details>
  <details>
  <summary><h3>C. Hot-gas bypass dan keterbatasan efisiensi energinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada hot-gas bypass dan keterbatasan efisiensi energinya dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengalihan sebagian gas buang panas balik ke sisi isap untuk mencegah tekanan evaporasi terlalu rendah atau <em>freeze-up</em>.</p>
  <h4>Poin bahasan</h4><p>Menjaga kapasitas beban minimum buatan agar evaporator tidak membeku atau sentrifugal tidak masuk <em>surge</em>; metode ini tidak menghemat daya listrik karena kompresor tetap memompa massa gas penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi efisiensi langsung: daya input tetap tinggi meskipun kapasitas pendinginan bersih turun drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>hot-gas bypass</em> hanya sebagai katup pengaman beban ekstrem sementara ($<20\text{–}30\%$ beban), bukan sebagai metode kendali hemat energi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila beban pendinginan aktual turun ke $30\%$ dan sisa $70\%$ dikompensasi dengan menyuntikkan gas panas buang balik ke sisi isap, daya listrik kompresor tetap mendekati $100\%$! Selain boros, gas isap yang panas juga mempertinggi risiko <em>overheating</em>. Latihan: sebutkan alternatif modern yang jauh lebih hemat energi dibanding <em>hot-gas bypass</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail penyetelan pegas katup HGBP berada di Buku 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kontras jelas menuju <em>slide valve</em> dan VFD di Bab 10D–10E.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>hot-gas bypass</em> sebagai pengendali kapasitas utama harian dengan anggapan menghemat listrik.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan slide valve dan inlet guide vanes (IGV)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan slide valve dan inlet guide vanes (igv) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum penerapan kendali mekanis kontinu pada kompresor <em>screw</em> (<em>slide valve</em>) dan sentrifugal (IGV).</p>
  <h4>Poin bahasan</h4><p>Perbandingan rentang modulasi (<em>slide valve</em> $25\text{–}100\%$; IGV memutar arah masuk gas ke impeler agar aliran halus dan mencegah <em>surge</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan efisiensi pada beban sangat rendah akibat rugi <em>bypass</em> atau sudut serang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk kembali Bab 7D untuk mekanisme <em>slide valve</em> dan Bab 8B untuk IGV; kombinasikan dengan kontrol kecepatan putar bila profil beban tahunan dominan di bawah $60\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>chiller</em> sentrifugal konvensional, menutup IGV tanpa menurunkan putaran poros membantu menjaga kestabilan hingga sekitar $30\%$ beban, namun VFD tetap jauh lebih hemat energi pada rasio tekanan rendah. Latihan: sebutkan perbedaan cara kerja <em>slide valve</em> dibanding <em>hot-gas bypass</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian geometris Bab 7D dan 8B. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7–8 ke solusi kendali paling efisien saat ini: VFD (Bab 10E).</p>
  <h4>Kesalahan umum</h4><p>Mengira IGV pada kompresor sentrifugal mampu meningkatkan laju aliran melampaui batas <em>stonewall</em> impeler.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian kecepatan variabel (VFD / inverter) sekilas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengendalian kecepatan variabel (vfd / inverter) sekilas dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana mengubah frekuensi listrik motor mengatur kapasitas kompresor secara mulus dan hemat energi.</p>
  <h4>Poin bahasan</h4><p>Hubungan linear laju volume terhadap frekuensi putar ($\dot{V} \propto N$); penghapusan arus <em>inrush start</em>; pengurangan rugi <em>bypass</em> internal; rentang frekuensi aman (mis. $25\text{–}60/120\,\text{Hz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan hukum afinitas pada sentrifugal: $\dot{Q} \propto N$, $\Delta p \propto N^2$, $\dot{W} \propto N^3$ (jika batas tekanan memungkinkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai batas putaran minimum untuk memastikan pelumasan pompa oli poros serta pendinginan kipas motor tetap memadai, dan hindari pita frekuensi resonansi mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor <em>screw</em> atau sentrifugal berbeban parsial $60\%$, menurunkan kecepatan putar melalui VFD sekaligus memanfaatkan suhu kondensor malam yang lebih dingin dapat memangkas konsumsi daya hingga $35\text{–}50\%$ dibanding kendali katup cekik. Latihan: mengapa putaran minimum kompresor torak berpenggerak VFD tidak boleh diturunkan hingga $10\,\text{Hz}$?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan desain elektronika daya inverter PWM berada di bidang Kelistrikan (Bidang 04); kontrol VRF multi-unit ada di Buku 54. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan langsung ke pelumasan dan pengembalian oli pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan kompresor kecepatan tetap lama dengan VFD tanpa memeriksa kecukupan pelumasan pada putaran rendah dan batas isolasi lilitan motor.</p>
  </details>
  <details>
  <summary><h3>F. Digital scroll dan perbandingan efisiensi lintas metode kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada digital scroll dan perbandingan efisiensi lintas metode kendali dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan seluruh metode kendali kapasitas (on/off, unloader, hot-gas, slide valve, digital scroll, VFD) dalam satu matriks praktis.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>digital scroll</em> (modulasi lebar pulsa mekanis dengan memisahkan spiral aksial sesaat secara periodik tanpa VFD); perbandingan efisiensi beban parsial, biaya awal, dan kerumitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kapasitas <em>digital scroll</em> ($10\text{–}100\%$ via siklus <em>loaded/unloaded</em> berperiode $10\text{–}20\,\text{detik}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode kendali berdasarkan profil beban tahunan: jika beban stabil penuh pilih <em>on/off</em> atau multi-unit; jika beban berayun lebar $25\text{–}80\%$ sepanjang tahun pilih VFD atau <em>digital scroll</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit refrigerasi supermarket dengan beban berfluktuasi tajam mendapat penghematan listrik tinggi dengan VFD pada kompresor utama atau <em>digital scroll</em> tanpa perlu memikirkan interferensi harmonisa inverter besar. Latihan: urutkan empat metode kendali (hot-gas bypass, on/off, slide valve, VFD) dari yang paling boros hingga paling hemat pada beban $50\%$.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum beralih ke pelumasan dan proteksi sistem (Bab 11–14). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Berpindah dari pengendalian kapasitas ke perlindungan mekanis sistem oli di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan <em>digital scroll</em> menurunkan kecepatan putar motor; motor sebenarnya tetap berputar penuh pada kecepatan konstan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pelumasan, Kembalinya Oli (Oil Return), dan Pengelolaan Oli di Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan fungsi ganda oli refrigerasi, perbedaan sifat kelarutan oli mineral vs POE/PVE, penyebab oli terjebak di evaporator atau pipa vertikal (riser), serta perangkat penjamin kembalinya oli ke karter kompresor.</p>

  <details>
  <summary><h3>A. Jenis oli refrigerasi dan kompatibilitas miscibility</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada jenis oli refrigerasi dan kompatibilitas miscibility dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa setiap keluarga refrigeran menuntut pasangan pelumas yang tepat agar oli mampu bersirkulasi dan kembali ke kompresor.</p>
  <h4>Poin bahasan</h4><p>Oli mineral (MO) dan alkilbenzen (AB) untuk HCFC/HC/amonia; <em>Polyolester</em> (POE) dan <em>Polyvinyl Ether</em> (PVE) untuk HFC dan HFO; sifat kelarutan (<em>miscibility</em>) dan sifat sangat higroskopis oli POE.</p>
  <h4>Definisi &amp; notasi</h4><p>Viskositas kinematik (cSt pada $40^\circ\text{C}$); batas kadar air oli POE ($<50\,\text{ppm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan botol oli POE selalu tertutup rapat dan lakukan pemvakuman sistem ($<500\,\text{mikron}$) sebelum pengisian refrigeran untuk mencegah hidrolisis dan pembentukan asam.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti refrigeran R22 dengan R410A sambil mempertahankan oli mineral lama menyebabkan oli terpisah dan mengendap permanen di evaporator karena tidak larut dalam HFC, sehingga karter kompresor kehabisan oli dalam hitungan jam. Latihan: sebutkan mengapa oli POE lebih cepat rusak oleh uap air dibanding oli mineral.</p>
  <h4>Batas Cakupan</h4><p>Kimia detail aditif pelumas berada di luar lingkup Buku 51. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Meneruskan aspek injeksi oli Bab 7C dan menyiapkan mekanisme <em>oil return</em> pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kaleng oli POE terbuka di ruang lembap tropis selama berjam-jam sebelum menuangkannya ke kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan minimum gas isap untuk oil return pada pipa riser</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kecepatan minimum gas isap untuk oil return pada pipa riser dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan uap refrigeran minimum agar film oli terbawa naik kembali ke kompresor melalui pipa isap vertikal.</p>
  <h4>Poin bahasan</h4><p>Pengaruh diameter pipa isap dan penurunan kapasitas beban parsial (VFD/<em>unloader</em>) terhadap kecepatan gas ($v_g$); penggunaan <em>double suction riser</em> pada beban sangat berfluktuasi; kemiringan pipa horizontal ($1\text{–}2\%$) ke arah kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan gas minimum tipikal: pipa horizontal $v_{\min} \approx 3{,}8\,\text{m/s}$, pipa vertikal naik (<em>riser</em>) $v_{\min} \approx 7{,}6\,\text{m/s}$ (tergantung refrigeran dan kerapatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan aliran gas pada kapasitas beban minimum ($v_g = \frac{\dot{m}_r v_1}{A_{\text{pipe}}}$); bila turun di bawah batas, kecilkan diameter pipa vertikal atau pasang <em>double riser</em> dengan perangkap oli (<em>oil trap</em>) di dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pipa isap berdiameter dalam $35\,\text{mm}$ ($A = 9{,}62 \times 10^{-4}\,\text{m}^2$) mengalirkan uap R134a $\dot{m}_r = 0{,}08\,\text{kg/s}$ dengan $v_1 = 0{,}07\,\text{m}^3/\text{kg}$ sehingga $v_g = (0{,}08 \times 0{,}07)/9{,}62\times 10^{-4} = 5{,}8\,\text{m/s}$. Angka ini cukup untuk pipa horizontal ($>3{,}8\,\text{m/s}$), namun kurang untuk <em>riser</em> vertikal tinggi ($<7{,}6\,\text{m/s}$). Latihan: hitung $v_g$ bila diameter pipa diperkecil ke $28\,\text{mm}$ ($A = 6{,}16\times 10^{-4}\,\text{m}^2$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan jatuh tekanan (<em>pressure drop</em>) gesekan pipa rinci dibahas pada perpipaan Buku 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 11A dan langsung terkait dengan operasi kecepatan rendah VFD (Bab 10E).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar ukuran pipa isap secara berlebihan demi menekan jatuh tekanan, padahal justru membuat kecepatan gas terlalu lambat sehingga oli gagal naik.</p>
  </details>
  <details>
  <summary><h3>C. Pemisah oli (oil separator) dan perangkap oli (oil trap)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pemisah oli (oil separator) dan perangkap oli (oil trap) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perangkat utama untuk menahan oli agar tidak beredar terlalu jauh dan mengembalikannya langsung ke kompresor.</p>
  <h4>Poin bahasan</h4><p>Pemisah oli (tipe sentrifugal/coalescing/demister) di jalur buang sebelum kondensor, wajib pada sistem suhu rendah, <em>screw</em>, dan pipa sangat panjang; <em>oil trap</em> berbentuk huruf U pada dasar setiap pipa isap vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pemisah oli (<em>helical/coalescing</em>: $95\text{–}99{,}9\%$); jarak antar-<em>oil trap</em> pada riser tinggi (setiap $4{,}5\text{–}6\,\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jalur balik oli dari <em>oil separator</em> dilengkapi katup jarum/float dan saringan agar gas panas tidak mengalir terus-menerus ke karter saat katup macet terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem <em>screw</em> amonia atau <em>cold room</em> bersuhu $-30^\circ\text{C}$ dengan jarak kondensor $30\,\text{m}$, pemisah oli yang menangkap $99\%$ oli di saluran buang mencegah penumpukan lapisan oli di evaporator yang mengisolasi perpindahan panas. Latihan: mengapa terlalu banyak <em>oil trap</em> seri dapat memperburuk kinerja siklus?</p>
  <h4>Batas Cakupan</h4><p>Tata letak perpipaan lengkap dirinci pada panduan instalasi Buku 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11B menuju proteksi tekanan oli di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>oil separator</em> pada sistem tanpa pemanas karter atau tanpa katup pengembali otomatis sehingga oli justru tergenang di separator.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi tekanan oli diferensial (OPCO) dan crankcase heater</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada proteksi tekanan oli diferensial (opco) dan crankcase heater dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran pengaman tekanan oli pada kompresor berpelumasan pompa serta pemanas karter saat unit mati.</p>
  <h4>Poin bahasan</h4><p>Beda tekanan oli (<em>net oil pressure</em> = $p_{\text{oil}} - p_{\text{suction}}$); sakelar pengaman <em>Oil Pressure Safety Control</em> (OPCO) dengan pewaktu tunda ($60\text{–}120\,\text{detik}$ saat start); fungsi <em>crankcase heater</em> untuk mencegah migrasi refrigeran cair ke karter saat kompresor mati dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan oli bersih minimum tipikal ($1{,}0\text{–}2{,}0\,\text{bar}$ di atas tekanan isap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa fungsi pemanas karter sebelum menghidupkan kompresor pasca-pemadaman panjang (biasanya dinyalakan $12\text{–}24\,\text{jam}$ sebelumnya) untuk menguapkan refrigeran terlarut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan isap berada pada $2{,}5\,\text{bar}$ dan pengukur pompa oli membaca $4{,}2\,\text{bar}$, tekanan oli bersih (diferensial) adalah $4{,}2 - 2{,}5 = 1{,}7\,\text{bar}$. Jika nilai ini anjlok di bawah $1{,}0\,\text{bar}$ selama $>90\,\text{detik}$ akibat oli berbusa, sakelar OPCO harus mematikan kompresor. Latihan: jelaskan mengapa tekanan oli tidak cukup hanya dibaca dari nilai <em>gauge</em> absolut tanpa mengurangkan tekanan isap.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan untuk kompresor berpompa oli mekanis (umum pada torak semi-hermetik dan <em>screw</em>). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C ke sistem proteksi penuh di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Me-<em>reset</em> paksa sakelar OPCO berulang kali tanpa memeriksa penyebab rendahnya tekanan oli sehingga bantalan poros hancur (<em>seized</em>).</p>
  </details>
  <details>
  <summary><h3>E. Penyeimbangan oli pada sistem multi-kompresor paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada penyeimbangan oli pada sistem multi-kompresor paralel dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme pembagian oli merata ketika beberapa kompresor bekerja bersama pada satu rak isap dan buang.</p>
  <h4>Poin bahasan</h4><p>Risiko satu kompresor penuh oli sementara kompresor sebelahnya kering akibat perbedaan tekanan karter minor; penggunaan <em>oil equalization line</em> (sistem statis) atau <em>oil reservoir</em> + <em>oil level regulator</em> aktif (sistem rak supermarket).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan elevasi karter maksimum yang diizinkan (biasanya $<2\,\text{mm}$ untuk sistem equalizer pasif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh kompresor pada sistem paralel terpasang pada permukaan benar-benar rata (<em>level</em>) dan lakukan inspeksi visual kaca intip (<em>sight glass</em>) oli secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rak tiga kompresor <em>scroll</em> paralel, bila saluran <em>equalizer</em> tersumbat atau satu unit memiliki jatuh tekanan isap lebih besar sedikit, oli dapat tersedot mengumpul ke satu shell saja hingga dua unit lainnya mengalami keausan kering. Latihan: sebutkan perbedaan antara <em>equalizer line</em> pasif dan <em>oil level regulator</em> aktif.</p>
  <h4>Batas Cakupan</h4><p>Sistem kontrol oli pada jaringan VRF multi-cabang dibahas lengkap di Buku 54. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar pembaca ke proteksi tekanan serta motor di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa jumlah total oli yang cukup di dalam sistem otomatis menjamin setiap kompresor paralel terlumasi merata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Proteksi Tekanan: LPCO, HPCO, dan Pengaman Arus/Suhu Motor</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perangkat pengaman otomatis wajib yang melindungi kompresor dari kondisi kerja ekstrem di luar amplop operasi: sakelar tekanan rendah (LPCO), sakelar tekanan tinggi (HPCO), katup pelepas tekanan, serta proteksi arus lebih dan suhu lilitan motor.</p>

  <details>
  <summary><h3>A. Low Pressure Cut-Out (LPCO): fungsi dan pengaturan set-point</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada low pressure cut-out (lpco): fungsi dan pengaturan set-point dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran sakelar tekanan rendah dalam mencegah operasi vakum, pembekuan evaporator, dan kehilangan muatan refrigeran.</p>
  <h4>Poin bahasan</h4><p>Fungsi LPCO sebagai pengaman (<em>safety</em>) dan kadang pengendali siklus <em>pump-down</em>; bahaya operasi pada tekanan isap di bawah atmosfer (udara luar dan uap air tersedot masuk bila ada kebocoran).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cut-out</em> (titik mati) dan <em>cut-in</em> (titik hidup ulang); diferensial ($\Delta p = p_{\text{cut-in}} - p_{\text{cut-out}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur titik <em>cut-out</em> sedikit di bawah tekanan evaporasi kerja terendah yang diizinkan namun tetap aman di atas ambang beku koil air atau batas vakum sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem R410A AC kenyamanan dengan $T_{\text{evap}}$ normal $+4^\circ\text{C}$ ($p_1 \approx 8{,}0\,\text{bar g}$), LPCO umumnya diatur <em>cut-out</em> sekitar $3{,}5\text{–}4{,}5\,\text{bar g}$ agar kompresor segera berhenti saat filter udara buntu atau refrigeran bocor sebelum koil membeku tebal. Latihan: sebutkan risiko jika titik <em>cut-out</em> pada sistem R134a diatur di bawah $0\,\text{bar g}$ (vakum).</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengetesan kalibrasi lapangan mengikuti buku manual pabrik. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11D ke pengaman sisi tekanan tinggi di Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menjembatani (<em>bypass</em>) sakelar LPCO secara permanen saat sistem sering trip akibat kurang refrigeran.</p>
  </details>
  <details>
  <summary><h3>B. High Pressure Cut-Out (HPCO) dan katup pelepas tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada high pressure cut-out (hpco) dan katup pelepas tekanan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perlindungan terhadap lonjakan tekanan buang berbahaya akibat kondensor buntu, kipas mati, atau adanya udara tak terkondensasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsi HPCO (pengaman listrik <em>manual reset</em> agar teknisi wajib mencari akar masalah) dan <em>pressure relief valve</em> (PRV, pengaman mekanis terakhir mencegah ledakan bejana tekan).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas <em>cut-out</em> HPCO biasanya $85\text{–}90\%$ dari tekanan desain maksimum (<em>Max Working Pressure</em>, MWP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang HPCO dengan saluran penginderaan langsung pada pipa buang sebelum katup isolasi (<em>service valve</em>) agar tekanan tetap terdeteksi meski katup tertutup secara tidak sengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem R410A dengan tekanan desain casing $45\,\text{bar g}$, sakelar HPCO biasanya disetel mati pada sekitar $38\text{–}41\,\text{bar g}$ dengan fitur <em>manual reset</em>. Apabila sakelar gagal, katup pelepas tekanan mekanis akan membuka tepat sebelum $45\,\text{bar g}$. Latihan: mengapa HPCO wajib bertipe <em>manual reset</em>, bukan <em>auto reset</em>?</p>
  <h4>Batas Cakupan</h4><p>Persyaratan pipa pembuangan PRV mengikuti kode keselamatan ASHRAE 15 / EN 378. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12A dan menyiapkan pembahasan proteksi arus/termal motor di Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memasang HPCO di hilir katup servis buang sehingga jika teknisi lupa membuka katup servis saat <em>start-up</em>, HPCO tidak membaca lonjakan tekanan mematikan.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi arus lebih (overload) dan suhu lilitan motor (PTC/thermostat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada proteksi arus lebih (overload) dan suhu lilitan motor (ptc/thermostat) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja pengaman internal maupun eksternal motor kompresor terhadap kenaikan arus dan suhu berlebih.</p>
  <h4>Poin bahasan</h4><p><em>Internal line-break overload</em> pada hermetik kecil; sensor termistor PTC tertanam di lilitan motor pada semi-hermetik/<em>screw</em> terhubung ke modul proteksi (seperti INT69); perbedaan arus kerja penuh (RLA) dan arus rotor terkunci (LRA).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rotor terkunci (LRA $\approx 5\text{–}7 \times \text{RLA}$); kelas isolasi lilitan motor (umumnya kelas B/F, batas $130\text{–}155^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kurva trip pengaman arus eksternal cocok dengan arus nominal RLA dan toleransi <em>inrush</em> saat mulai tanpa memutus terlalu dini maupun terlambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika poros kompresor macet (<em>locked rotor</em>) dan menarik arus $LRA = 180\,\text{A}$ (dibanding $RLA = 30\,\text{A}$), panas Joule ($I^2 R$) melonjak $36\times$ lipat! Pengaman termal/PTC wajib memutus arus dalam hitungan detik sebelum lapisan email lilitan meleleh. Latihan: sebutkan penyebab umum mengapa modul proteksi PTC motor tetap trip padahal arus terbaca normal.</p>
  <h4>Batas Cakupan</h4><p>Desain panel starter bintang-segitiga atau <em>soft starter</em> berada di bidang Kelistrikan (Bidang 04). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 12B menuju proteksi fasa listrik di Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengganti modul proteksi motor PTC dengan sekering lambat atau jumper kawat hanya karena kompresor sering mati saat beban puncak.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi urutan fasa, kehilangan fasa, dan ketidakseimbangan tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada proteksi urutan fasa, kehilangan fasa, dan ketidakseimbangan tegangan dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bahaya gangguan suplai listrik tiga fasa terhadap lilitan motor dan arah putar kompresor.</p>
  <h4>Poin bahasan</h4><p>Risiko kehilangan satu fasa (<em>single-phasing</em>) yang menaikkan arus dua fasa lainnya drastis; risiko putaran terbalik pada kompresor <em>scroll</em> dan <em>screw</em>; ketidakseimbangan tegangan antarfasa $>2\%$ memicu panas motor tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase ketidakseimbangan tegangan: $\%V_{\text{unb}} = \frac{\max|V_i - V_{\text{avg}}|}{V_{\text{avg}}} \times 100\%$; batas aman $\le 2\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan ketiga fasa pada terminal kompresor saat beban penuh, hitung persentase ketidakseimbangan, dan pastikan relai urutan fasa (<em>phase monitor</em>) aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiga fasa terbaca $390\,\text{V}$, $400\,\text{V}$, dan $410\,\text{V}$ ($V_{\text{avg}} = 400\,\text{V}$), ketidakseimbangan tegangan adalah $10/400 = 2{,}5\%$ (sudah melewati batas aman $2\%$, yang dapat menaikkan rugi panas motor hingga belasan persen). Latihan: hitung $\%V_{\text{unb}}$ jika tegangan terbaca $380\,\text{V}$, $382\,\text{V}$, dan $381\,\text{V}$.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan proteksi trafo distribusi gedung berada di luar cakupan Buku 51. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12C dan menghubungkannya dengan keselamatan <em>scroll</em> di Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor tiga fasa akan langsung berhenti aman saat satu fasa putus; motor bisa tetap berdengung berputar hingga dua lilitan terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Sakelar suhu buang tinggi dan logika shutdown berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sakelar suhu buang tinggi dan logika shutdown berjenjang dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum integrasi seluruh sensor pengaman menjadi satu rantai penghentian darurat yang jelas dan mudah dilacak.</p>
  <h4>Poin bahasan</h4><p>Sensor suhu pipa buang (<em>discharge line thermostat</em>, batas tipikal $120\text{–}135^\circ\text{C}$ untuk HFC/POE); pencatatan kode kesalahan (<em>fault log</em>) untuk mempercepat pelacakan akar masalah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu buang ($T_{2,\max}$); perbedaan <em>alarm</em> peringatan dini vs <em>trip</em> pemutus keras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun diagram rantai pengaman (<em>safety chain</em>) seri: LPCO $\to$ HPCO $\to$ OPCO $\to$ PTC Motor $\to$ <em>Phase Monitor</em> $\to$ <em>Discharge Temp Cut-out</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menetapkan <em>warning alarm</em> suhu buang di $115^\circ\text{C}$ dan <em>hard trip</em> di $130^\circ\text{C}$, operator gedung memperoleh waktu untuk membersihkan kondensor yang kotor sebelum kompresor mati mendadak dan menghentikan pendinginan ruang server. Latihan: urutkan prioritas pemeriksaan bila lampu indikator <em>safety chain</em> padam secara acak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 tanpa membahas pemrograman PLC pengaman eksternal secara rinci. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; AHRI Standard 540 (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh pengaman Bab 12A–12D ke analisis mendalam <em>overheating</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan semua sakelar pengaman tanpa indikator terpisah sehingga teknisi kesulitan mengetahui pengaman mana yang sebenarnya bekerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Overheating, Suhu Buang Tinggi, dan Degradasi Pelumas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas akar penyebab fisik naiknya suhu buang (discharge temperature) melampaui batas aman, reaksi degradasi kimia minyak pelumas (coking & acid formation), serta strategi pendinginan tambahan pada kompresor.</p>

  <details>
  <summary><h3>A. Penyebab utama lonjakan suhu buang kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada penyebab utama lonjakan suhu buang kompresor dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat pemicu terbesar kenaikan suhu buang ($T_2$) pada sistem refrigerasi nyata.</p>
  <h4>Poin bahasan</h4><p>(1) Rasio tekanan $r_p$ terlalu tinggi (kondensor kotor/kurang udara atau evaporasi terlalu rendah); (2) <em>superheat</em> gas isap terlalu tinggi (isolasi pipa rusak atau kekurangan refrigeran); (3) kebocoran balik gas panas di dalam katup buang (<em>re-compression</em>); (4) kompresi uap bertipe eksponen adiabatik tinggi seperti amonia/R32.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan suhu buang ideal: $T_2 = T_1 \left(\frac{p_2}{p_1}\right)^{(k-1)/k}$ (dalam Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $T_1$, $p_1$, $p_2$, dan $T_2$ aktual di lapangan; jika $T_2$ jauh di atas nilai teoretis isentropik wajar ($>15\text{–}25\,\text{K}$ di atas perhitungan), curigai kebocoran pelat katup atau efisiensi isentropik yang anjlok.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gas ideal dengan $k = 1{,}15$, jika $T_1 = 283\,\text{K}$ ($10^\circ\text{C}$) dan $r_p = 8$, maka $T_{2s} = 283 \times 8^{0{,}15/1{,}15} = 371{,}3\,\text{K}$ ($98{,}2^\circ\text{C}$). Jika $T_1$ naik $20\,\text{K}$ ke $303\,\text{K}$ ($30^\circ\text{C}$), maka $T_{2s}$ melonjak ke $397{,}5\,\text{K}$ ($124{,}4^\circ\text{C}$)—kenaikan $26{,}2\,\text{K}$ di buang hanya dari $20\,\text{K}$ di isap! Latihan: hitung $T_{2s}$ bila $r_p = 4$ dan $T_1 = 283\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan presisi properti refrigeran nyata menggunakan tabel/perangkat lunak NIST REFPROP atau CoolProp. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Cengel & Boles (2019).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3E dan Bab 12E menuju dampak kimia suhu tinggi pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suhu buang karena hanya fokus memantau tekanan kerja pada <em>manifold gauge</em>.</p>
  </details>
  <details>
  <summary><h3>B. Dampak suhu buang tinggi: karbonisasi oli dan copper plating</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada dampak suhu buang tinggi: karbonisasi oli dan copper plating dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kerusakan berantai kimiawi yang terjadi di dalam kompresor ketika suhu permukaan katup buang terlalu panas.</p>
  <h4>Poin bahasan</h4><p>Pemecahan termal pelumas (<em>coking/carbonization</em>) menghasilkan kerak karbon keras di pelat katup buang; pembentukan asam yang melarutkan tembaga lilitan motor dan mengendapkannya pada permukaan baja bantalan panas (<em>copper plating</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu minyak/pelat katup buang: umumnya suhu pipa buang luar dijaga $<120^\circ\text{C}$ (suhu internal katup bisa $20\text{–}30\,\text{K}$ lebih panas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji keasaman oli (<em>acid test kit</em>) segera jika kompresor diketahui pernah bekerja lama pada suhu pipa buang $>125^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kerak karbon keras akibat <em>coking</em> menahan katup buang sedikit terbuka sehingga gas buang panas bocor balik dan dikompresi ulang berkali-kali—memicu siklus umpan balik panas yang berakhir pada terbakarnya motor. Latihan: sebutkan dua gejala visual saat membongkar kepala silinder kompresor yang mengalami <em>overheating</em> berat.</p>
  <h4>Batas Cakupan</h4><p>Analisis kimia laboratorium spektrometri oli berada di luar cakupan Buku 51. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Cengel & Boles (2019).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 13A dan menjelaskan batasan suhu di Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti katup buang yang patah/berkerak tanpa mengganti oli asam dan <em>filter drier</em> di seluruh sirkuit.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh refrigeran ber-eksponen k tinggi (R32 dan amonia)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh refrigeran ber-eksponen k tinggi (r32 dan amonia) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa refrigeran modern ramah lingkungan seperti R32 dan R717 (amonia) menghasilkan suhu buang jauh lebih tinggi dibanding R410A atau R134a.</p>
  <h4>Poin bahasan</h4><p>Nilai eksponen adiabatik $k$ R32/R717 lebih tinggi sehingga kemiringan garis isentropik pada diagram $P$–$h$ lebih landai; kebutuhan membatasi <em>superheat</em> isap dan memakai pendinginan tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan suhu buang tipikal pada kondisi sama: R32 bisa $15\text{–}25\,\text{K}$ lebih panas dari R410A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang sistem R32 atau R717, wajib periksa proyeksi suhu buang maksimum pada titik amplop terjauh ($T_{\text{evap,min}}, T_{\text{cond,max}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Peralihan dari R410A ke R32 dengan tekanan kondensasi $50^\circ\text{C}$ dapat mendorong suhu buang melewati $115\text{–}125^\circ\text{C}$ pada kompresor kecil apabila pipa isap tidak terisolasi baik atau sistem mengalami kekurangan refrigeran ringan. Latihan: mengapa sistem amonia (R717) industri sering memakai jaket air pendingin pada kepala silinder kompresor torak?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan sifat kimia GWP/ODP lengkap dirujuk ke Buku 50. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Cengel & Boles (2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1E dan Bab 13A dengan regulasi refrigeran modern.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengisian refrigeran R32 memakai prosedur dan ambang batas suhu pipa buang sistem R134a.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan tambahan: kipas kepala silinder dan liquid injection</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pendinginan tambahan: kipas kepala silinder dan liquid injection dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas metode rekayasa untuk menahan suhu buang tetap aman pada aplikasi suhu rendah atau rasio tekanan ekstrem.</p>
  <h4>Poin bahasan</h4><p>Kipas pendingin eksternal (<em>head cooling fan</em>) pada semi-hermetik; injeksi refrigeran cair terukur (<em>liquid injection</em>) ke ruang kompresi atau saluran isap untuk menyerap panas melalui kalor laten penguapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju injeksi cairan pendingin kecil ($\dot{m}_{\text{inj}} \approx \frac{\dot{m}_r c_p \Delta T_{\text{drop}}}{h_{fg}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan laju massa injeksi cairan minimum agar suhu buang turun $\Delta T_{\text{drop}}$ tanpa membiarkan sisa cairan membanjiri ruang kompresi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aliran massa $\dot{m}_r = 0{,}10\,\text{kg/s}$ ($c_p = 1{,}0\,\text{kJ/(kg}\cdot\text{K)}$) perlu diturunkan suhu buangnya sebesar $20\,\text{K}$ ($2{,}0\,\text{kW}$) dengan refrigeran berkalor laten $h_{fg} = 200\,\text{kJ/kg}$, diperlukan injeksi cairan sekitar $2{,}0/200 = 0{,}010\,\text{kg/s}$ ($10\%$ dari aliran). Latihan: sebutkan perbedaan antara <em>liquid injection</em> (pendinginan) dan <em>vapor injection</em> (Bab 6D).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan katup injeksi cairan elektronik dibahas pada pedoman komponen Buku 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Cengel & Boles (2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13A–13C dan mengantar kontras ke bahaya kelebihan cairan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan katup injeksi cairan tanpa sensor suhu buang otomatis sehingga cairan berlebih masuk saat beban rendah.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pemeriksaan cepat untuk mengatasi suhu buang tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada prosedur pemeriksaan cepat untuk mengatasi suhu buang tinggi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur diagnostik berurutan bagi teknisi lapangan saat suhu buang melampaui $110\text{–}120^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: cek kebersihan kondensor &amp; kipas/menara pendingin; Langkah 2: cek <em>superheat</em> isap &amp; muatan refrigeran; Langkah 3: cek kondisi isolasi pipa isap; Langkah 4: cek integritas katup buang internal dan pendingin oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 4 langkah terukur dengan target: $T_2 < 115^\circ\text{C}$, <em>superheat</em> isap $5\text{–}10\,\text{K}$, <em>approach</em> kondensor normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa kondisi sisi luar (kondensor dan aliran udara) sebelum membongkar kepala silinder kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus <em>cold storage</em> bersuhu buang $132^\circ\text{C}$, pemeriksaan pertama menemukan koil kondensor tersumbat debu sehingga $T_{\text{cond}}$ melonjak ke $62^\circ\text{C}$. Setelah dibersihkan, $T_{\text{cond}}$ turun ke $44^\circ\text{C}$ dan suhu buang langsung normal kembali ke $94^\circ\text{C}$. Latihan: jika $T_{\text{cond}}$ dan <em>superheat</em> normal tetapi suhu buang tetap melonjak, komponen internal mana yang patut dicurigai?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 dan beralih ke bahaya kebalikannya—kelebihan cairan—pada Bab 14. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Cengel & Boles (2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13A–13D ke diagnostik perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambahkan refrigeran saat suhu buang tinggi tanpa memeriksa apakah penyebab utamanya adalah kondensor kotor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Liquid Floodback, Liquid Slugging, dan Akumulator Isap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis tiga ancaman utama akibat refrigeran cair memasuki kompresor—liquid floodback, refrigerant migration, dan liquid slugging—beserta perangkat pencegahannya agar kerusakan mekanis fatal dapat dihindari.</p>

  <details>
  <summary><h3>A. Membedakan floodback, migration, dan liquid slugging</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada membedakan floodback, migration, dan liquid slugging dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan tiga fenomena masuknya cairan ke dalam kompresor berdasarkan waktu kejadian dan mekanisme kerusakannya.</p>
  <h4>Poin bahasan</h4><p><em>Liquid floodback</em> (tetesan cairan terus-menerus masuk saat kompresor sedang berjalan, mengencerkan oli); <em>refrigerant migration</em> (cairan berkumpul di karter saat kompresor mati dingin, menyebabkan <em>flooded start</em>); <em>liquid slugging</em> (kantong cairan masuk mendadak saat start atau operasi sehingga tidak termampatkan).</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda lapangan: pipa isap membeku tebal sampai rumah kompresor; suara ketukan logam keras; <em>oil foaming</em> pada kaca intip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kapan kerusakan terjadi (saat baru menyala vs saat sudah beroperasi stabil) untuk membedakan masalah <em>migration/crankcase heater</em> dari masalah <em>superheat/TXV</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor torak, jika segelas cairan refrigeran tak termampatkan masuk tiba-tiba saat piston naik menuju titik mati atas (<em>liquid slugging</em>), tekanan seketika dapat mematahkan batang penghubung atau meretakkan pelat katup dalam satu putaran saja. Latihan: sebutkan perbedaan cara kerusakan utama antara <em>floodback</em> berkepanjangan dan <em>slugging</em> mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamik aliran dua fasa di evaporator (lihat Buku 52). Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3E dan kontras dengan Bab 13 (<em>overheating</em>).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua kasus kerusakan akibat cairan sebagai 'slugging' tanpa membedakan penyebab saat mesin mati vs saat mesin beroperasi.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme pengenceran oli dan flooded start</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme pengenceran oli dan flooded start dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pencampuran refrigeran cair di dalam karter menghancurkan kemampuan pelumasan bantalan.</p>
  <h4>Poin bahasan</h4><p>Saat kompresor mulai menyala pasca-<em>migration</em>, tekanan karter turun mendadak sehingga refrigeran terlarut mendidih hebat (<em>violent foaming</em>); pompa oli hanya menghisap busa gas alih-alih oli cair sehingga bantalan aus tanpa pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan viskositas oli secara drastis saat terencerkan refrigeran cair ($>20\text{–}30\%$ fraksi massa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan siklus <em>pump-down</em> otomatis dan <em>crankcase heater</em> untuk mencegah refrigeran cair menggenang di karter selama periode mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sebuah AC gedung dimatikan semalaman pada ruangan dingin dan pemanas karter putus, refrigeran bermigrasi ke karter yang lebih dingin. Saat dinyalakan pagi hari, oli berbusa putih tebal tampak memenuhi seluruh kaca intip dan tekanan oli bersih jatuh mendekati nol. Latihan: mengapa siklus <em>pump-down</em> efektif mencegah <em>flooded start</em>?</p>
  <h4>Batas Cakupan</h4><p>Kinerja kelarutan oli-refrigeran spesifik mengikuti data pabrikan pelumas. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke peran <em>crankcase heater</em> dan OPCO di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mematikan listrik utama gedung (MCB) setiap malam pada sistem yang bergantung pada <em>crankcase heater</em> sehingga cairan kembali bermigrasi ke karter.</p>
  </details>
  <details>
  <summary><h3>C. Penyebab operasional floodback dari sisi evaporator dan TXV</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada penyebab operasional floodback dari sisi evaporator dan txv dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri penyebab paling umum masuknya refrigeran cair ke saluran isap selama kompresor berjalan.</p>
  <h4>Poin bahasan</h4><p>Katup ekspansi (TXV/EXV) kebesaran (<em>oversized</em>) atau sensor bola peraba (<em>sensing bulb</em>) terlepas; filter udara evaporator sangat kotor atau kipas mati (beban termal turun drastis sehingga refrigeran gagal menguap penuh); pengisian refrigeran berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Gejala kunci: <em>suction superheat</em> mendekati $0\,\text{K}$ pada pengukur tekanan-suhu isap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji <em>superheat</em> langsung di dekat katup isap kompresor dan periksa apakah bola peraba TXV terikat kuat serta terisolasi baik pada pipa isap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bola peraba TXV terlepas dari pipa isap lalu menggantung di udara ruang mesin bersuhu $30^\circ\text{C}$, katup akan membuka lebar terus-menerus membanjiri evaporator dan mengirimkan cairan langsung ke kompresor. Latihan: sebutkan dampak penumpukan es tebal pada sirip evaporator terhadap risiko <em>floodback</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail kalibrasi pegas TXV dan algoritma superheat EXV berada di Buku 52. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14A–14B dan menyiapkan pemilihan akumulator di Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan setelan <em>superheat</em> katup ekspansi hingga $0\text{–}1\,\text{K}$ demi mengejar kapasitas evaporator maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Desain dan fungsi akumulator isap (suction accumulator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada desain dan fungsi akumulator isap (suction accumulator) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip kerja tabung pemisah cairan di jalur isap sebelum masuk ke kompresor sebagai garis pertahanan terakhir.</p>
  <h4>Poin bahasan</h4><p>Prinsip gravitasi: gas mengalir keluar melalui bagian atas pipa U sementara cairan tertampung di dasar tabung; lubang pengembalian oli terukur (<em>oil metering orifice</em>) di dasar pipa U menguapkan kembali cairan secara perlahan bersama oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas tampung aman akumulator (tipikal mampu menampung $50\text{–}100\%$ muatan refrigeran aktif evaporator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pipa U di dalam akumulator memiliki lubang <em>bleed hole</em> yang tepat ukuran dan tidak tersumbat serpihan las; tambahkan pita pemanas bila dipasang di ruangan dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit <em>heat pump</em> dan sistem <em>defrost</em> gas panas wajib dilengkapi akumulator isap karena setiap kali katup 4-arah berbalik arah, sejumlah besar refrigeran cair terdorong keluar menuju jalur isap kompresor. Latihan: sebutkan bahaya jika lubang <em>bleed hole</em> akumulator diperbesar terlalu lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi katup ekspansi yang disetel benar. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5E untuk seluruh tipe kompresor perpindahan positif.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemasangan akumulator besar membolehkan teknisi mengabaikan pengaturan <em>superheat</em> dan isolasi evaporator.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda bahaya dan perbandingan overheating vs floodback</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan tanda bahaya dan perbandingan overheating vs floodback dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan komparasi cepat untuk membedakan masalah panas berlebih dari masalah banjir cairan di lapangan.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan: <em>superheat</em> isap (tinggi $>15\,\text{K}$ vs rendah $<3\,\text{K}$), suhu buang ($>115^\circ\text{C}$ vs rendah mendekati jenuh), penampakan pipa isap (hangat/kering vs dingin berembun/membeku), dan kondisi karter (panas/gelap vs berbusa/dingin).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang operasi seimbang: <em>superheat</em> $5\text{–}10\,\text{K}$, $T_2$ sekitar $65\text{–}105^\circ\text{C}$ (tergantung refrigeran), kaca intip oli jernih dan tenang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data simultan suhu isap, tekanan isap, suhu buang, dan arus listrik sebelum mengambil tindakan koreksi apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor dengan suhu buang sangat rendah ($48^\circ\text{C}$ saat tekanan kondensasi $42^\circ\text{C}$) bukanlah tanda kompresor bekerja 'sehat dan sejuk', melainkan indikator serius bahwa refrigeran cair sedang masuk dan melarutkan oli! Latihan: identifikasi kondisi operasi bila <em>superheat</em> terbaca $1\,\text{K}$, pipa isap membeku, dan suara kompresor terdengar teredam berat.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian proteksi (Bab 11–14) dan membuka pembahasan pengujian standar AHRI 540 di Bab 15. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menyatukan pelajaran Bab 13 dan Bab 14 sebagai rujukan diagnostik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Berupaya mendinginkan suhu kompresor dengan membiarkan pipa isap terus-menerus tertutup es tebal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengujian dan Pemeringkatan Kinerja Menurut AHRI Standard 540</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan standar pengujian dan pemeringkatan kinerja kompresor perpindahan positif (AHRI 540-2020) agar lembar data antar-pabrikan dapat dibandingkan secara adil, transparan, dan akurat.</p>

  <details>
  <summary><h3>A. Cakupan dan tujuan AHRI Standard 540-2020</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada cakupan dan tujuan ahri standard 540-2020 dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami jenis kompresor yang dicakup oleh AHRI 540 beserta standar acuan alternatif untuk kompresor amonia dan sentrifugal.</p>
  <h4>Poin bahasan</h4><p>AHRI 540-2020 berlaku bagi kompresor refrigeran perpindahan positif (<em>reciprocating</em>, <em>rotary</em>, <em>scroll</em>, <em>screw</em>) operasi subkritis berkecepatan tetap; pengecualian untuk kompresor amonia dan kompresor sentrifugal (mengikuti AHRI 550/590 pada tingkat <em>chiller</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter wajib terpublikasi: kapasitas pendinginan ($\dot{Q}_e$), daya input listrik ($\dot{W}$), laju massa ($\dot{m}_r$), arus ($I$), dan faktor kinerja (COP/EER).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa versi standar pada katalog pabrikan sebelum membandingkan dua kompresor merek berbeda agar tidak tertukar antara edisi lama (2015) dan terbaru (2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua katalog kompresor <em>scroll</em> mencantumkan kapasitas $30\,\text{kW}$, satu memakai syarat <em>return gas</em> $20^\circ\text{C}$ (standar Eropa EN 12900) dan satu memakai $18{,}3^\circ\text{C}$ (AHRI 540), keduanya tidak dapat dibandingkan mentah tanpa koreksi. Latihan: sebutkan jenis refrigeran industri yang dikecualikan dari AHRI 540.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode konstruksi bangku uji kalorimeter pabrik. Sumber: AHRI Standard 540 (2020), Positive Displacement Refrigerant Compressors; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Meneruskan bahasan model polinomial Bab 9D menuju kondisi acuan standar di Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kapasitas kompresor dari katalog pabrikan yang berbeda tanpa menyamakan suhu ambien dan <em>superheat/subcooling</em> referensi.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi referensi standar: return gas, ambient, dan subcooling</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kondisi referensi standar: return gas, ambient, dan subcooling dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan syarat baku lingkungan uji kompresor sesuai AHRI 540 untuk menjamin keterulangan data.</p>
  <h4>Poin bahasan</h4><p>Suhu lingkungan standar di sekitar kompresor: $35{,}0^\circ\text{C}$ ($95{,}0^\circ\text{F}$); tegangan dan frekuensi sesuai pelat nama (<em>nameplate</em>); penetapan standar <em>return gas temperature</em> dan <em>subcooling</em> cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik rating acuan: AC ($T_e = 7{,}2^\circ\text{C}, T_c = 54{,}4^\circ\text{C}$), Medium-Temp ($T_e = -6{,}7^\circ\text{C}, T_c = 48{,}9^\circ\text{C}$), Low-Temp ($T_e = -31{,}7^\circ\text{C}, T_c = 40{,}6^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konversikan data katalog ke titik desain nyata proyek (misalnya di Indonesia $T_c = 45\text{–}50^\circ\text{C}$) sebelum memilih kapasitas akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor yang diberi label $5\,\text{HP}$ pada aplikasi AC ($T_e = +7{,}2^\circ\text{C}$) memiliki kapasitas pendinginan sekitar $17\,\text{kW}$, namun jika dioperasikan pada <em>Low-Temp</em> ($T_e = -31{,}7^\circ\text{C}$), kapasitasnya anjlok jauh di bawah $5\,\text{kW}$ karena kerapatan uap isap menurun tajam. Latihan: sebutkan suhu lingkungan standar di sekitar kompresor menurut AHRI 540.</p>
  <h4>Batas Cakupan</h4><p>Nilai konversi bergantung pada perangkat lunak seleksi pabrikan. Sumber: AHRI Standard 540 (2020), Positive Displacement Refrigerant Compressors; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15A dan menyiapkan pemahaman toleransi uji di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kompresor hanya berdasarkan angka tenaga kuda (HP) nominal motor, bukan kapasitas pendinginan aktual (kW) pada titik suhu desain.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi keabsahan data dan verifikasi pelat nama (nameplate)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada toleransi keabsahan data dan verifikasi pelat nama (nameplate) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas toleransi statistik performa pabrikan serta membaca informasi krusial pada pelat nama kompresor.</p>
  <h4>Poin bahasan</h4><p>Persyaratan kesesuaian: kapasitas dan faktor kinerja terukur tidak boleh menyimpang jauh dari rating terpublikasi (umumnya batas toleransi $\pm 5\%$ pada pengujian verifikasi); pembacaan kode model, RLA, LRA, tegangan, fasa, refrigeran, dan jenis oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Informasi wajib <em>nameplate</em>: MWP sisi tinggi/rendah, RLA/MCC, LRA, volume oli awal, dan standar sertifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pencatatan foto <em>nameplate</em> saat <em>commissioning</em> untuk dimasukkan ke log pemeliharaan sehingga tidak salah saat pengisian ulang oli atau penyetelan pemutus arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat nama yang mencantumkan `RLA: 24,5 A`, `LRA: 145 A`, dan `MWP High: 45 bar` memberi teknisi batas langsung untuk menyetel <em>overload relay</em> dan sakelar HPCO ($\sim 39\text{–}40\,\text{bar g}$). Latihan: hitung rasio LRA/RLA pada contoh tersebut ($5{,}9\times$).</p>
  <h4>Batas Cakupan</h4><p>Persyaratan penandaan hukum impor mengikuti regulasi SNI/perdagangan setempat. Sumber: AHRI Standard 540 (2020), Positive Displacement Refrigerant Compressors; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pabrikan ke penyetelan pengaman Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan MCC (<em>Maximum Continuous Current</em>) dari RLA (<em>Rated Load Amps</em>) saat menghitung ukuran kabel.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi pengaruh superheat tidak berguna (non-useful superheat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada koreksi pengaruh superheat tidak berguna (non-useful superheat) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana perangkat lunak seleksi mengoreksi kapasitas bila suhu gas isap aktual berbeda dari nilai standar uji.</p>
  <h4>Poin bahasan</h4><p>Perbedaan <em>useful superheat</em> (menambah efek pendinginan di evaporator) vs <em>non-useful superheat</em> (terjadi di pipa isap di luar ruang dingin, hanya memperbesar volume spesifik dan kerja kompresi).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi laju massa: $\dot{m}_{r,\text{act}} / \dot{m}_{r,\text{std}} \approx v_{1,\text{std}} / v_{1,\text{act}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan lokasi terjadinya pemanasan gas isap: jika di dalam evaporator (berguna), hitung pada $\Delta h_e$; jika di pipa ruang mesin (tidak berguna), koreksi penurunan $\dot{m}_r$ tanpa menambah efek pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan gas isap $10\,\text{K}$ di dalam ruang mesin yang tidak berisolasi menurunkan kerapatan gas sekitar $3{,}5\%$, sehingga kapasitas evaporator ikut menyusut $\sim 3{,}5\%$ sementara suhu buang naik lebih dari $12\,\text{K}$. Latihan: sebutkan mengapa <em>subcooling</em> cairan di kondensor justru meningkatkan kapasitas tanpa memperberat kerja kompresor.</p>
  <h4>Batas Cakupan</h4><p>Model termodinamika lengkap tercantum pada standar AHRI 540 Lampiran koreksi. Sumber: AHRI Standard 540 (2020), Positive Displacement Refrigerant Compressors; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E dan Bab 9D dalam praktik seleksi riil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kenaikan <em>superheat</em> gas isap otomatis menaikkan kapasitas pendinginan ruang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan AHRI 540 versus EN 12900</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan perbandingan ahri 540 versus en 12900 dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu insinyur Indonesia yang sering menemui produk merek Amerika (AHRI) dan Eropa (EN 12900) pada satu proyek yang sama.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kondisi uji <em>subcooling</em> ($8{,}3\,\text{K}$ pada AHRI AC vs $0\,\text{K}$ pada EN 12900) dan suhu <em>return gas</em> ($18{,}3^\circ\text{C}$ vs $20^\circ\text{C}$); perbedaan angka kapasitas nominal yang tampak berbeda padahal unitnya sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai konversi standar: selalu normalkan kedua kandidat ke suhu evaporasi, kondensasi, <em>superheat</em>, dan <em>subcooling</em> yang identik sebelum membandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah membandingkan brosur berstandar AHRI langsung dengan brosur berstandar EN 12900; masukkan keduanya ke perangkat lunak pabrikan pada kondisi operasi proyek yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor yang sama tampak memiliki kapasitas pendinginan $6\text{–}8\%$ lebih besar di katalog AHRI dibanding katalog EN 12900 murni karena adanya kredit <em>subcooling</em> $8{,}3\,\text{K}$ pada standar AHRI. Latihan: sebutkan akibat komersial jika panitia tender membandingkan angka katalog mentah dari dua standar berbeda.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar pembaca ke proses pemilihan terpadu di Bab 16. Sumber: AHRI Standard 540 (2020), Positive Displacement Refrigerant Compressors; ASHRAE (2024), Bab 38.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan objektif pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu merek kompresor lebih unggul $7\%$ padahal seluruh selisihnya hanya berasal dari perbedaan syarat uji <em>subcooling</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pemilihan Kompresor Berdasarkan Aplikasi dan Refrigeran Rendah GWP</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum panduan praktis pemilihan tipe kompresor dan konstruksi selubung untuk lima kelompok aplikasi utama (residensial, komersial AC, cold storage, industri, data center) dengan kesiapan transisi refrigeran rendah GWP.</p>

  <details>
  <summary><h3>A. Matriks seleksi kompresor untuk 5 segmen aplikasi utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada matriks seleksi kompresor untuk 5 segmen aplikasi utama dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan kebutuhan kapasitas, suhu evaporasi, tingkat kebisingan, dan kemudahan perawatan dengan tipe kompresor yang paling tepat.</p>
  <h4>Poin bahasan</h4><p>(1) AC residensial ($2\text{–}10\,\text{kW}$): <em>rotary/twin rotary</em>; (2) AC komersial &amp; <em>rooftop</em> ($10\text{–}150\,\text{kW}$): <em>scroll</em>; (3) <em>cold storage</em>/supermarket ($5\text{–}300\,\text{kW}$): semi-hermetik torak atau <em>scroll</em> dengan <em>vapor injection</em>; (4) industri besar ($300\text{–}3.000\,\text{kW}$): <em>screw</em> terbuka/semi-hermetik; (5) <em>chiller</em> gedung/data center ($200\text{–}5.000+\,\text{kW}$): sentrifugal bantalan magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembobot seleksi: kapasitas (kW), rasio tekanan, profil beban (IPLV), suara (dBA), dan biaya siklus hidup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan seleksi berurutan: saring kapasitas dan rasio tekanan terlebih dahulu, lalu saring jenis refrigeran dan kebisingan, baru bandingkan efisiensi beban parsial.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gedung perkantoran di Surabaya membutuhkan <em>chiller</em> $1.400\,\text{kW}$ ($400\,\text{RT}$) berbeban dominan $50\text{–}75\%$ sepanjang tahun: kompresor sentrifugal bantalan magnetik memberikan biaya operasi jauh lebih rendah dibanding dua kompresor torak besar kecepatan tetap. Latihan: pilih tipe kompresor paling sesuai untuk unit <em>blast freezer</em> $-35^\circ\text{C}$ berkapasitas $80\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian aliran pipa dan perancangan ruang mesin lengkap. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan seluruh karakteristik tipe kompresor dari Bab 4–8.</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor berdasarkan satu kriteria tunggal (harga beli terendah) dan melupakan biaya listrik operasi selama $15\,\text{tahun}$.</p>
  </details>
  <details>
  <summary><h3>B. Adaptasi kompresor untuk refrigeran A2L (R32, R1234ze, R454B)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada adaptasi kompresor untuk refrigeran a2l (r32, r1234ze, r454b) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyesuaian mekanis dan elektrikal saat kompresor bekerja dengan refrigeran rendah GWP bersifat sedikit mudah terbakar (A2L).</p>
  <h4>Poin bahasan</h4><p>Komponen listrik bebas percikan api (<em>sealed relays/contactors</em>), pembatasan suhu permukaan dan suhu buang (khususnya R32), penyesuaian katup dan <em>lubricant</em> POE tahan hidrolisis, serta sertifikasi keselamatan kelistrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas keselamatan ASHRAE 34: A2L (<em>mildly flammable</em>, kecepatan bakar rendah $<10\,\text{cm/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh komponen pendukung di sekitar kompresor (HPCO/LPCO, kotak terminal, pemanas karter) telah tersertifikasi kompatibel untuk kelas A2L.</p>
  <h4>Contoh &amp; latihan</h4><p>Transisi dari R410A (GWP $\sim 2.088$) ke R32 (GWP $675$) atau R454B (GWP $466$) menuntut kompresor dengan toleransi suhu buang lebih tinggi serta perlindungan terminal listrik tertutup untuk mencegah sumber penyulutan jika terjadi kebocoran. Latihan: sebutkan mengapa komponen sakelar tekanan terbuka model lama tidak boleh dipasang langsung pada sistem A2L.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan batas konsentrasi muatan ruangan (LFL) berada pada regulasi keselamatan Buku 50. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 50 ke spesifikasi pengadaan kompresor modern.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran A2L ke dalam kompresor tua yang tidak memiliki sertifikasi kelistrikan dan material untuk fluida tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Tantangan kompresor untuk CO2 transkritikal (R744)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tantangan kompresor untuk co2 transkritikal (r744) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tuntutan tekanan kerja sangat tinggi pada kompresor refrigerasi berbasis CO$_2$ alami.</p>
  <h4>Poin bahasan</h4><p>Tekanan kerja sisi buang CO$_2$ transkritikal bisa menembus $90\text{–}120\,\text{bar}$ (jauh melampaui HFC $25\text{–}40\,\text{bar}$); dominasi kompresor torak semi-hermetik berdinding tebal bervolume langkah kecil dengan pendinginan oli terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kritis CO$_2$ ($p_{\text{crit}} = 73{,}8\,\text{bar}$, $T_{\text{crit}} = 31{,}0^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib verifikasi rating tekanan kerja maksimum (MWP), kekuatan katup pelepas tekanan, serta ketebalan pipa baja tahan karat/tembaga khusus tekanan tinggi (K65).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena suhu lingkungan Indonesia sering melampaui suhu kritis CO$_2$ ($31^\circ\text{C}$), sistem CO$_2$ beroperasi di rezim transkritikal dengan tekanan buang di atas $85\text{–}105\,\text{bar}$, sehingga membutuhkan kompresor torak khusus CO$_2$ yang berbeda total dari kompresor HFC standar. Latihan: sebutkan keunggulan lingkungan utama CO$_2$ ($\text{GWP} = 1$, $\text{ODP} = 0$).</p>
  <h4>Batas Cakupan</h4><p>Siklus booster transkritikal CO$_2$ lengkap dibahas di Buku 49 dan Buku 50. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pengecualian teknologi kompresor modern di luar HFC/HFO.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen manifold, segel, dan selang servis HFC biasa aman dipakai untuk mengukur sistem CO$_2$.</p>
  </details>
  <details>
  <summary><h3>D. Kompresor untuk aplikasi pendinginan pusat data (data center)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor untuk aplikasi pendinginan pusat data (data center) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pusat data modern memprioritaskan keandalan $24/7$, arus mula rendah, dan efisiensi tinggi di beban parsial.</p>
  <h4>Poin bahasan</h4><p>Pola operasi konstan sepanjang tahun pada suhu air dingin lebih tinggi ($12\text{–}20^\circ\text{C}$ dibanding $6\text{–}7^\circ\text{C}$ di gedung kantor); kecocokan ideal dengan kompresor sentrifugal bantalan magnetik bebas oli (Danfoss Turbocor, rendah perawatan, cepat hidup ulang pasca-mati listrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator utama efisiensi pusat data: PUE (<em>Power Usage Effectiveness</em>); ketersediaan ($99{,}99\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan suhu evaporasi yang lebih tinggi untuk menurunkan rasio tekanan $r_p$, sehingga COP kompresor meningkat signifikan dan risiko kondensasi berlebih berkurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurut spesifikasi Danfoss (2024), kompresor sentrifugal magnetik dengan arus mula sangat rendah memungkinkan pemulihan pendinginan pusat data secara cepat pasca-pemindahan ke genset cadangan tanpa memicu lonjakan arus besar. Latihan: hitung pengaruh kenaikan $T_{\text{evap}}$ dari $6^\circ\text{C}$ ke $15^\circ\text{C}$ terhadap rasio tekanan $r_p$ kompresor.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur tata udara ruang server (<em>hot/cold aisle</em>) berada di Buku 53. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8C–8E pada salah satu pasar pertumbuhan terbesar kompresor modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan setelan suhu air dingin standar kantor ($6^\circ\text{C}$) pada pusat data padahal perangkat server modern mengizinkan air jauh lebih hangat sehingga memboroskan daya kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi total biaya kepemilikan (TCO) kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada evaluasi total biaya kepemilikan (tco) kompresor dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan biaya awal pembelian terhadap total biaya energi listrik dan perawatan selama $15\text{–}20\,\text{tahun}$.</p>
  <h4>Poin bahasan</h4><p>Komposisi biaya siklus hidup kompresor komersial/industri: biaya listrik biasanya mendominasi $80\text{–}90\%$, sementara harga beli awal hanya $5\text{–}12\%$, dan perawatan $5\text{–}8\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TCO} = C_{\text{cap}} + \sum_{t=1}^{N} \frac{C_{\text{elec},t} + C_{\text{maint},t}}{(1+r)^t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua kandidat kompresor (mis. <em>screw</em> murah kecepatan tetap vs sentrifugal magnetik ber-VFD) selama $15\,\text{tahun}$ operasi untuk menghitung waktu balik modal (<em>payback period</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>chiller</em> beroperasi $5.820\,\text{jam/tahun}$ (contoh studi kasus Danfoss 2024 pada kapasitas $880\,\text{kW}$), selisih konsumsi listrik tahunan sebesar $270.630\,\text{kWh}$ pada tarif USD $0{,}10/\text{kWh}$ menghemat USD $27.063$/tahun (atau $>\text{USD }400.000$ selama $15\,\text{tahun}$!). Latihan: hitung <em>simple payback</em> jika harga beli awal unit efisien lebih mahal USD $60.000$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi pajak korporasi dan depresiasi akuntansi. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar pembaca ke perawatan serta diagnostik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor berharga lebih murah $15\%$ namun mengonsumsi listrik $25\%$ lebih tinggi setiap tahun selama $15\,\text{tahun}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perawatan Preventif, Getaran, Kebisingan, dan Diagnostik Kerusakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan panduan praktis pemantauan kondisi kompresor di lapangan: manajemen getaran dan kebisingan, pembacaan oli dan uji keasaman, inspeksi kelistrikan motor, serta alur diagnostik kerusakan paling sering terjadi.</p>

  <details>
  <summary><h3>A. Pengendalian getaran pipa dan peredam kebisingan akustik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengendalian getaran pipa dan peredam kebisingan akustik dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kelelahan logam pipa (<em>fatigue cracking</em>) dan keluhan kebisingan akibat denyut gas serta getaran mekanis kompresor.</p>
  <h4>Poin bahasan</h4><p>Pemasangan <em>rubber/spring mount</em> di bawah kaki kompresor; penggunaan sambungan fleksibel (<em>vibration eliminator</em>) pada jalur isap dan buang; sumber kebisingan utama: pulsasi gas buang (torak), dengung motor/bantalan, dan suara aliran (sentrifugal).</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat suara tipikal (mis. $50\text{–}60\,\text{dBA}$ AC rumah tangga, $70\text{–}80+\,\text{dBA}$ <em>screw</em>/sentrifugal di ruang mesin pada $1{,}5\,\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah getaran meningkat tajam pada rentang kecepatan VFD tertentu (resonansi mekanis); kunci keluar (<em>skip frequency</em>) pita frekuensi tersebut pada parameter inverter.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang selongsong fleksibel baja tahan karat secara sejajar dengan arah getaran poros mengurangi tegangan tekuk berulang yang kerap meretakkan lasan pipa buang kompresor torak dalam hitungan bulan. Latihan: sebutkan mengapa baut pengiriman (<em>shipping bolts</em>) pada pegas kompresor wajib dilepas saat instalasi selesai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan akustik insulasi dinding ruang mesin. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4C dan Bab 8C ke pemeliharaan keandalan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk klem pipa kaku tepat di leher kompresor dengan alasan agar pipa tidak bergoyang, padahal justru memicu retak lelah di sambungan las.</p>
  </details>
  <details>
  <summary><h3>B. Analisis oli berkala dan uji keasaman (acid test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada analisis oli berkala dan uji keasaman (acid test) dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kondisi oli sebagai 'hasil tes darah' untuk mendeteksi masalah keausan, kontaminasi air, dan <em>overheating</em> sejak dini.</p>
  <h4>Poin bahasan</h4><p>Pengambilan sampel oli tahunan pada kompresor semi-hermetik/<em>screw</em> besar; indikator warna (gelap = terbakar/<em>coking</em>), uji keasaman (<em>Total Acid Number</em>, TAN), kandungan air (ppm), serta serpihan logam (besi, tembaga, aluminium).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keasaman oli POE (biasanya $<0{,}10\text{–}0{,}15\,\text{mg KOH/g}$); batas kadar air ($<50\,\text{ppm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji keasaman segera setiap kali terjadi kebakaran motor (<em>burnout</em>) atau riwayat suhu buang tinggi berkepanjangan sebelum memasang kompresor pengganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit kompresor sentrifugal magnetik bebas oli, biaya analisis oli tahunan ($\sim\text{USD }50$) dan seluruh risiko kontaminasi oli tidak ada; namun pada <em>screw</em> beroli, kenaikan kandungan tembaga di laporan analisis oli menjadi peringatan dini adanya keausan bantalan atau asam merusak lilitan motor. Latihan: sebutkan tindakan wajib pada seluruh pipa sirkuit setelah terjadi <em>motor burnout</em> parah.</p>
  <h4>Batas Cakupan</h4><p>Pengujian spektrometri dilakukan di laboratorium pelumas tersertifikasi. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11A dan Bab 13B ke perawatan prediktif.</p>
  <h4>Kesalahan umum</h4><p>Memasang kompresor baru pada sistem bekas <em>burnout</em> tanpa membilas sirkuit (<em>flushing</em>) dan memasang <em>suction line burnout filter-drier</em>.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi kelistrikan motor: Megger, resistansi lilitan, dan arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada inspeksi kelistrikan motor: megger, resistansi lilitan, dan arus dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengujian kesehatan isolasi listrik dan keseimbangan fasa motor kompresor secara aman sebelum maupun selama operasi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran resistansi isolasi ke tanah memakai <em>Megohmmeter</em> (Megger, tegangan uji $500\text{–}1.000\,\text{V}_{\text{DC}}$); pengukuran resistansi lilitan antarfasa (cek keseimbangan $\pm 2\text{–}3\%$); pembacaan <em>clamp meter</em> arus RLA.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas resistansi isolasi aman: umumnya $>10\,\text{M}\Omega$ (kering/sehat), $<2\,\text{M}\Omega$ tanda bahaya lembap/isolasi menua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji Megger hanya saat kompresor dalam kondisi dingin, tanpa tekanan vakum (uji di vakum dalam bisa memicu loncatan bunga api gas!), dan pastikan pasokan daya utama sudah dikunci (LOTO).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan resistansi isolasi motor $0{,}3\,\text{M}\Omega$ ke tanah pada kompresor semi-hermetik menunjukkan lilitan telah terkontaminasi kelembapan atau kerusakan isolasi sehingga tidak boleh dihidupkan paksa sebelum dikeringkan/digulung ulang. Latihan: mengapa pengujian Megger dilarang dilakukan ketika kompresor berada di bawah kondisi vakum dalam?</p>
  <h4>Batas Cakupan</h4><p>Standar pengujian listrik mengacu pada IEEE 43 / pedoman pabrikan motor. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12C–12D dengan metode pengukuran lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan ulang pemutus arus (MCB) berulang kali saat kompresor trip listrik tanpa mengukur resistansi isolasi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik sistematis 5 kerusakan tersering kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada diagnostik sistematis 5 kerusakan tersering kompresor dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon keputusan cepat untuk membedakan akar kegagalan mekanis vs elektrikal dari gejala lapangan.</p>
  <h4>Poin bahasan</h4><p>Lima kerusakan utama: (1) <em>flooded start / slugging</em> (batang piston patah/pelat katup retak); (2) <em>overheating / coking</em> (oli hitam, katup buang berkerak); (3) kurang oli / <em>oil loss</em> (bantalan macet/<em>seized</em>); (4) kegagalan listrik (lilitan terbakar/hubung singkat); (5) kontaminasi asam &amp; air (<em>copper plating</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip utama: kegagalan kompresor $80\text{–}90\%$ disebabkan oleh masalah sistem luar (kondensor, ekspansi, perpipaan, kelistrikan), bukan cacat pabrikan kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung menyalahkan kompresor; telusuri urutan: (a) riwayat kode error &amp; arus; (b) tekanan isap/buang &amp; <em>superheat/subcooling</em>; (c) tampilan oli; (d) kondisi pipa dan kondensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila kompresor baru mati terbakar hanya $3\,\text{minggu}$ setelah penggantian unit lama, kemungkinan besar akar masalah sistem (seperti <em>filter drier</em> jenuh asam, TXV macet terbuka, atau ketidakseimbangan tegangan $4\%$) belum pernah diselesaikan. Latihan: sebutkan satu cara membedakan kerusakan akibat <em>single-phasing</em> listrik dari kerusakan akibat <em>overheating</em> umum saat melihat pola terbakarnya tiga lilitan motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis forensik pabrik untuk klaim garansi resmi. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi diagnostik dari Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti kompresor rusak dengan unit baru secara berulang (<em>swap and pray</em>) tanpa menyelidiki akar penyebab kegagalan sistem.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemeliharaan preventif musiman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada daftar periksa pemeliharaan preventif musiman dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan jadwal pemeriksaan berkala yang praktis bagi teknisi gedung dan pabrik.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan harian/mingguan (suhu isap/buang, tekanan, kaca intip oli, arus); bulanan (pembersihan kondensor, cek <em>superheat</em>, cek kebocoran); tahunan (uji keasaman oli, uji Megger, kalibrasi LPCO/HPCO/OPCO, cek kencang baut terminal).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan pencatatan tren (<em>baseline logging</em>) saat unit masih baru beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka bulanan terhadap data dasar saat <em>commissioning</em>: kenaikan arus $+10\%$ atau kenaikan <em>approach</em> kondensor $+3\,\text{K}$ sudah menjadi sinyal perawatan dini sebelum terjadi trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan koil kondensor secara rutin setiap $3\,\text{bulan}$ di lingkungan kota berdebu menjaga tekanan kondensasi turun $3\text{–}5\,\text{K}$, memangkas konsumsi listrik kompresor hingga $8\text{–}12\%$ sekaligus memperpanjang umur oli dan lilitan motor. Latihan: sebutkan tiga data utama yang wajib dicatat dalam <em>log sheet</em> harian ruang mesin kompresor.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 dan membuka rangkuman akhir serta transisi ke Buku 52 di Bab 18. Sumber: ASHRAE (2024), Handbook — HVAC Systems and Equipment, Bab 38; Stoecker & Jones (1982).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan preventif ke umur panjang operasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat suhu ruangan dingin di <em>log sheet</em> tanpa merekam parameter tekanan isap, buang, suhu buang, dan arus listrik kompresor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Tren Teknologi Kompresor Modern dan Transisi ke Buku 52</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini meninjau arah perkembangan teknologi kompresor refrigerasi ke depan—bebas oli, kecepatan variabel pintar, refrigeran alami, dan pemantauan prediktif IoT—serta menghubungkan seluruh bahasan Buku 51 ke komponen penukar kalor dan katup ekspansi di Buku 52.</p>

  <details>
  <summary><h3>A. Ekspansi kompresor bebas oli dan VFD terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ekspansi kompresor bebas oli dan vfd terintegrasi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana penurunan biaya elektronika daya dan bantalan magnetik/gas memperluas pemakaian kompresor tanpa oli.</p>
  <h4>Poin bahasan</h4><p>Pengurangan kerugian akibat <em>oil fouling</em> di evaporator/kondensor; kemudahan perawatan; efisiensi beban parsial (IPLV) semakin tinggi berkat VFD permanen magnet terpadu; perluasan skala ke kapasitas lebih kecil dan aplikasi industri menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan konsumsi energi tahunan $30\text{–}50\%$ dibanding sistem kecepatan tetap lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketersediaan teknisi lokal dan biaya investasi awal sebelum memilih teknologi bantalan magnetik untuk fasilitas terpencil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>chiller</em> komersial baru di segmen $140\text{–}1.600\,\text{kW}$, dominasi kompresor bebas oli meningkat tajam khususnya pada proyek gedung hijau (LEED/Greenship) dan pusat data. Latihan: sebutkan dua keuntungan utama tidak adanya oli di dalam jalur refrigeran terhadap kinerja evaporator dan kondensor (Buku 52).</p>
  <h4>Batas Cakupan</h4><p>Uraian tren bersifat indikatif berbasis publikasi 2024–2025. Sumber: ASHRAE (2024), Bab 38; AHRI Standard 540 (2020); Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8C–8E dan Bab 16D menuju visi masa depan industri.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kompresor <em>oil-free</em> sudah berharga sama murahnya dengan kompresor torak standar di segmen rumah tangga.</p>
  </details>
  <details>
  <summary><h3>B. Kompresor pintar berbasis IoT dan pemeliharaan prediktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kompresor pintar berbasis iot dan pemeliharaan prediktif dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran sensor terpadu dan analitik awan dalam mendeteksi keausan atau penyimpangan operasi sebelum terjadi kerusakan mendadak.</p>
  <h4>Poin bahasan</h4><p>Pemantauan <em>real-time</em>: arus, suhu lilitan, getaran, suhu buang, dan posisi dalam amplop operasi; prediksi dini <em>fouling</em> kondensor, kebocoran refrigeran lambat, atau anomali katup; integrasi dengan sistem manajemen gedung (BMS).</p>
  <h4>Definisi &amp; notasi</h4><p>Peralihan strategi dari <em>reactive maintenance</em> (perbaiki saat rusak) $\to$ <em>preventive</em> $\to$ <em>predictive maintenance</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ambang anomali berbasis tren (mis. laju kenaikan suhu buang terhadap rasio tekanan) untuk menjadwalkan servis sebelum sistem trip di tengah jam kerja puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Algoritma analitik dapat mendeteksi penurunan efisiensi volumetrik bertahap $5\%$ akibat kebocoran kecil pelat katup beberapa minggu lebih awal dari lonjakan suhu buang yang memicu trip, sehingga jadwal perbaikan bisa direncanakan saat akhir pekan. Latihan: sebutkan dua parameter sensor penting untuk mendeteksi awal risiko <em>liquid floodback</em> secara otomatis.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat lunak AI dan komputasi awan berada di bidang Ilmu Komputer (Bidang 08). Sumber: ASHRAE (2024), Bab 38; AHRI Standard 540 (2020); Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17E dengan otomatisasi pemantauan modern.</p>
  <h4>Kesalahan umum</h4><p>Memasang ratusan sensor IoT pada ruang mesin namun tidak pernah menindaklanjuti peringatan dini (<em>alarm fatigue</em>).</p>
  </details>
  <details>
  <summary><h3>C. Kesiapan kompresor terhadap regulasi refrigeran rendah GWP global</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kesiapan kompresor terhadap regulasi refrigeran rendah gwp global dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum implikasi jadwal pengurangan HFC (Amandemen Kigali dan F-Gas) terhadap desain dan penggantian kompresor di masa depan.</p>
  <h4>Poin bahasan</h4><p>Pergeseran jangka panjang ke HFO (A1/A2L), hidrokarbon (R290/R600a, A3), amonia (R717), dan CO$_2$ (R744); kewajiban memeriksa kompatibilitas material elastomer, oli, dan kelas keselamatan elektrikal saat mengganti refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah GWP menuju $<150$ hingga $<10$ pada berbagai segmen refrigerasi komersial dan industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kompresor yang tersertifikasi mendukung lebih dari satu refrigeran (<em>multi-refrigerant ready</em>, mis. R134a/R513A/R1234ze) agar aset tetap aman menghadapi perubahan regulasi $10\text{–}15\,\text{tahun}$ ke depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Beberapa lini kompresor sentrifugal dan <em>scroll</em> modern telah menyediakan opsi kompatibilitas ganda (HFC sekaligus HFO rendah GWP) sehingga pemilik gedung tidak perlu mengganti seluruh blok mesin saat kuota refrigeran lama diperketat. Latihan: sebutkan satu risiko utama bila melakukan <em>retrofit</em> refrigeran tanpa mengecek kesesuaian segel dan oli kompresor.</p>
  <h4>Batas Cakupan</h4><p>Rincian jadwal hukum F-Gas dan Kigali dibahas lengkap pada Buku 50. Sumber: ASHRAE (2024), Bab 38; AHRI Standard 540 (2020); Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 50 dan Bab 16B–16C ke keputusan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Memasang kompresor baru hari ini yang hanya kompatibel dengan refrigeran ber-GWP sangat tinggi ($>2.000$) tanpa rencana transisi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi rujukan primer dan standar utama Buku 51</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada verifikasi rujukan primer dan standar utama buku 51 dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan daftar rujukan resmi yang menjadi landasan seluruh rumus, definisi, peringkat kinerja, dan rekomendasi teknis Buku 51.</p>
  <h4>Poin bahasan</h4><p>Buku pegangan dan standar industri: ASHRAE (2024), <em>Handbook — HVAC Systems and Equipment (SI)</em>, Bab 38 (<em>Compressors</em>); AHRI Standard 540 (2020), <em>Performance Rating of Positive Displacement Refrigerant Compressors</em>; dokumentasi pabrikan: Danfoss (2024), <em>The Danfoss Turbocor Portfolio of Oil-Free Compressors</em>; buku teks klasik: Stoecker &amp; Jones (1982) serta Cengel &amp; Boles (2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga lapis rujukan: standar resmi (AHRI), buku pegangan profesi (ASHRAE), dan literatur termodinamika akademik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap angka rasio tekanan, suhu uji acuan, dan rumus efisiensi merujuk jelas ke dokumen sumbernya dan perbarui edisi standar saat edisi terbaru terbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh syarat kondisi rating suhu ambien $35^\circ\text{C}$ dan model polinomial 10 koefisien dalam buku ini mengacu konsisten pada AHRI Standard 540 (2020), sementara spesifikasi rentang $140\text{–}1.600\,\text{kW}$ bebas oli merujuk langsung pada lembar data Danfoss (2024). Latihan: sebutkan sumber rujukan utama bila Anda perlu memverifikasi batas keselamatan pembuangan katup pelepas tekanan.</p>
  <h4>Batas Cakupan</h4><p>Seluruh sumber bersifat publik dan otoritatif di bidang HVAC-R. Sumber: ASHRAE (2024), Bab 38; AHRI Standard 540 (2020); Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar pustaka terpadu bagi penulis naskah Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka kapasitas atau batas suhu operasi tanpa mencantumkan standar pengujian atau tahun katalog yang dirujuk.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju Buku 52: Evaporator, Kondensor, dan Katup Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada transisi menuju buku 52: evaporator, kondensor, dan katup ekspansi dalam lingkup kompresor sistem refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 51 dengan memetakan hubungan kerja langsung antara kompresor dan tiga komponen utama lain di dalam siklus refrigerasi.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi kompetensi Buku 51 (memilih tipe/konstruksi kompresor, menghitung efisiensi volumetrik/isentropik, mengatur kapasitas, dan mencegah kegagalan oli/cairan/panas); jembatan langsung menuju Buku 52 (<em>Evaporator, Kondensor, dan Katup Ekspansi</em>) yang menjaga kondisi isap dan buang sehat bagi kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesinambungan rumpun: Buku 49 (Siklus) $\to$ Buku 50 (Refrigeran) $\to$ Buku 51 (Kompresor) $\to$ Buku 52 (Evaporator, Kondensor &amp; Katup Ekspansi) $\to$ Buku 53 (Psikrometri) $\to$ Buku 54 (VRF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kondisi antarmuka (laju massa $\dot{m}_r$, <em>superheat</em> isap, <em>subcooling</em> cair, dan suhu kondensasi) dari kompresor Buku 51 menjadi input rancangan penukar kalor dan katup ekspansi di Buku 52.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai penutup praktis, hampir semua kegagalan prematur kompresor (suhu buang tinggi akibat kondensor kotor, <em>floodback</em> akibat TXV gagal, dan <em>oil loss</em> akibat pipa evaporator salah ukuran) sebenarnya berakar dari ketiga komponen yang dibahas di Buku 52. Latihan: sebutkan satu parameter dari Buku 52 yang paling menentukan efisiensi volumetrik kompresor di Buku 51.</p>
  <h4>Batas Cakupan</h4><p>Menutup penuh Blueprint Buku 51 sesuai batas cakupan yang ditetapkan. Sumber: ASHRAE (2024), Bab 38; AHRI Standard 540 (2020); Danfoss (2024), Turbocor Portfolio.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 51 dan penghubung ke Buku 52.</p>
  <h4>Kesalahan umum</h4><p>Mendesain kompresor terisolasi tanpa menyelaraskan kapasitas dan jatuh tekanannya dengan evaporator, kondensor, serta katup ekspansi.</p>
  </details>

</details>
