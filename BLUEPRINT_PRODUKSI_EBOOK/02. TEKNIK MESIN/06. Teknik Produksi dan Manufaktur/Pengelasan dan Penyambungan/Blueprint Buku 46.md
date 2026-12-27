<h1>Las Laser dan Sinar-Elektron: Kepala Pengelasan Modern</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengelasan berkas energi tinggi modern: fisika <em>keyhole</em> vs konduksi, evolusi sumber laser (CO₂, fiber, disk, biru/hijau, dioda langsung, dan <em>beam shaping ring-core</em>), kualitas berkas BPP/M² serta perhitungan fokus dan panjang Rayleigh, kepala las tetap, <em>wobbling</em>, gas pelindung, dan kawat pengisi, fisika serta perangkat <em>electron beam welding</em> (EBW) vakum tinggi/medium/non-vakum, persiapan tepi dan demagnetisasi wajib, arsitektur <em>remote laser welding</em> (RLW) dan <em>hybrid laser-arc</em> (HLAW), metalurgi baja, aluminium, titanium, dan material tak sejenis, otomasi robotik/CNC dan chiller, aplikasi industri (otomotif, kedirgantaraan, baterai EV, medis, nuklir), diagnosis cacat, K3 radiasi laser/sinar-X, standar ISO 13919-1:2019 dan AWS C7, ekonomi investasi, digitalisasi/OCT, hingga proyek terpadu. Pengelasan busur listrik (SMAW, GMAW, GTAW, FCAW, SAW) merujuk Buku 41–44, sedangkan las resistansi dibahas pada Buku 45.</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>American Welding Society (AWS). (2026). <em>AWS C7.1M/C7.1:2026 — Recommended Practices for Electron Beam Welding and Allied Processes</em>. <a href="https://www.aws.org/about/get-involved/committees/c7-committee-on-high-energy-beam-welding-and-cutting/">aws.org</a></li>

  <li>American Welding Society (AWS). (2016). <em>AWS C7.3:2016 — Process Specification for Electron Beam Welding</em>. ISBN 978-0-87171-877-8.</li>

  <li>American Welding Society (AWS). (2017, Amendment). <em>AWS C7.4/C7.4M:2017-AMD1 — Process Specification and Operator Qualification for Laser Beam Welding</em>.</li>

  <li>ISO. (2019). <em>ISO 13919-1:2019 — Electron and laser-beam welded joints — Requirements and recommendations on quality levels for imperfections — Part 1: Steel, nickel, titanium and their alloys</em>.</li>

</ul>

<details>
<summary><h2>Bab 1: Fisika Sinar Energi Tinggi: Keyhole vs Konduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan dasar fisika kerapatan daya tinggi pada laser beam welding (LBW) dan electron beam welding (EBW), perbedaan rezim konduksi dan keyhole, serta neraca energi.</p>

  <details>
  <summary><h3>A. Kerapatan daya dan ambang pembentukan keyhole</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kerapatan daya dan ambang pembentukan keyhole secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rezim pengelasan konduksi (&lt; 10⁵ W/cm²) dan rezim keyhole/penetrasi dalam (&gt; 10⁶ W/cm²) berdasarkan kepadatan energi di titik fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan rezim pengelasan konduksi (&lt; 10⁵ W/cm²) dan rezim keyhole/penetrasi dalam (&gt; 10⁶ W/cm²) berdasarkan kepadatan energi di titik fokus.</li>

    <li>Parameter dan konsep kunci: Kerapatan daya I_d = P / (π·r_f²) (W/cm²); daya sinar P (W); jari-jari titik fokus r_f (mm).</li>

    <li>Prosedur penerapan dan validasi: Hitung kerapatan daya dari daya optik/elektron dan diameter fokus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan daya I_d = P / (π·r_f²) (W/cm²); daya sinar P (W); jari-jari titik fokus r_f (mm); tekanan rekoil uap logam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kerapatan daya dari daya optik/elektron dan diameter fokus; pastikan I_d melampaui ambang 10⁶ W/cm² bila menargetkan rasio penetrasi terhadap lebar &gt; 3:1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar laser fiber 4 kW dengan diameter fokus 0,20 mm (r_f = 0,01 cm) menghasilkan kerapatan daya I_d = 4000 / (π × 0,0001) ≈ 1,27×10⁷ W/cm² (jauh di dalam rezim keyhole). Latihan: hitung I_d bila titik fokus melebar menjadi 0,60 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika osilasi plasma mikro-detik dibahas pada literatur fisika plasma lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembandingan laser fiber vs CO₂ (Bab 2A) dan penetrasi vakum EBW (Bab 5A) sesuai AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya watt tinggi otomatis menghasilkan penetrasi dalam tanpa memperhitungkan ukuran diameter titik fokus optik.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme penyerapan Fresnel dan multiple reflections di keyhole</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas mekanisme penyerapan fresnel dan multiple reflections di keyhole secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penetrasi lubang kunci mampu menyerap 80%–95% energi sinar walaupun permukaan logam reflektif hanya menyerap sebagian kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa penetrasi lubang kunci mampu menyerap 80%–95% energi sinar walaupun permukaan logam reflektif hanya menyerap sebagian kecil.</li>

    <li>Parameter dan konsep kunci: Absorptivitas Fresnel A(θ); pantulan berganda (multiple reflection); koefisien serap baja cair vs aluminium vs tembaga.</li>

    <li>Prosedur penerapan dan validasi: Optimalkan sudut datang dan fokus sedikit di bawah permukaan atas agar sinar memantul berulang di sepanjang dinding kapiler cair sebelum keluar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absorptivitas Fresnel A(θ); pantulan berganda (multiple reflection); koefisien serap baja cair vs aluminium vs tembaga; sudut dinding keyhole.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Optimalkan sudut datang dan fokus sedikit di bawah permukaan atas agar sinar memantul berulang di sepanjang dinding kapiler cair sebelum keluar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tembaga padat hanya menyerap ~5% sinar laser inframerah 1070 nm pada suhu kamar, tetapi setelah keyhole terbentuk melalui daya tinggi atau laser hijau/biru, absorptivitas efektif melonjak melampaui 70%. Latihan: jelaskan efek panjang gelombang lebih pendek terhadap absorpsi tembaga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi dispersi optik kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari strategi pemilihan panjang gelombang untuk logam reflektif pada Bab 8B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan laser inframerah kontinu berdaya rendah pada lembaran tembaga mengilap sehingga sinar memantul balik merusak optik.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan mode konduksi, transisi, dan keyhole dalam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perbedaan mode konduksi, transisi, dan keyhole dalam secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rezim yang tepat berdasarkan tuntutan profil manik kosmetik halus (konduksi) versus rasio kedalaman-lebar ekstrem (keyhole).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memilih rezim yang tepat berdasarkan tuntutan profil manik kosmetik halus (konduksi) versus rasio kedalaman-lebar ekstrem (keyhole).</li>

    <li>Parameter dan konsep kunci: Rasio aspek P/W (konduksi ≤ 0,5; keyhole 2–10+); masukan panas spesifik (J/mm).</li>

    <li>Prosedur penerapan dan validasi: Gunakan mode konduksi pada penyegelan komponen elektronik/medis tipis bebas percikan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek P/W (konduksi ≤ 0,5; keyhole 2–10+); masukan panas spesifik (J/mm); risiko porositas akar (keyhole collapse).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode konduksi pada penyegelan komponen elektronik/medis tipis bebas percikan; gunakan keyhole pada sambungan struktural tebal untuk kecepatan tinggi dan distorsi minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja 316L tebal 1,0 mm, mode konduksi 1,5 kW menghasilkan manik mulus berbentuk setengah lingkaran (P/W = 0,45), sedangkan mode keyhole menembus pelat 6 mm pada 4 kW dengan lebar hanya 1,4 mm (P/W = 4,3). Latihan: tentukan rezim untuk penyegelan baterai pacu jantung.</p>

  <h4>Batas Cakupan</h4>
  <p>Cacat runtuhnya keyhole dibahas khusus pada Bab 11A.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter daya/kecepatan terhadap profil geometri menurut ISO 13919-1:2019. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan parameter di daerah transisi tidak stabil yang memicu fluktuasi kedalaman penetrasi naik-turun sepanjang alur.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi suhu sempit, masukan panas rendah, dan distorsi minimal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas distribusi suhu sempit, masukan panas rendah, dan distorsi minimal secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung masukan panas linier E = P/v pada LBW/EBW dan membandingkannya terhadap las busur (GMAW/SAW) untuk menunjukkan reduksi distorsi hingga 5×–10×.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung masukan panas linier E = P/v pada LBW/EBW dan membandingkannya terhadap las busur (GMAW/SAW) untuk menunjukkan reduksi distorsi hingga 5×–10×.</li>

    <li>Parameter dan konsep kunci: Heat input spesifik E = P / v (J/mm); kecepatan las tinggi v (2–10 m/min); lebar HAZ sangat sempit (&lt; 0,5–1,5 mm)..</li>

    <li>Prosedur penerapan dan validasi: Hitung energi linier per milimeter sambungan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heat input spesifik E = P / v (J/mm); kecepatan las tinggi v (2–10 m/min); lebar HAZ sangat sempit (&lt; 0,5–1,5 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi linier per milimeter sambungan; manfaatkan kecepatan tinggi untuk menjaga gradien suhu curam dan meminimalkan penyusutan melintang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan pelat baja 6 mm dengan laser 4 kW pada v = 2,4 m/min (40 mm/s) hanya memasukkan E = 100 J/mm dibanding GMAW yang mencapai ~600–900 J/mm, memangkas distorsi sudut sebesar &gt; 80%. Latihan: hitung rasio efisiensi energi terhadap las TIG.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi tegangan sisa elemen hingga 3D dibahas di literatur mekanika terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan utama LBW/EBW pada komponen presisi roda gigi dan otomotif (Bab 10A) menurut AWS C7.3:2016. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya sembari memperlambat kecepatan jalan sehingga kelebihan panas merusak keunggulan utama distorsi rendah proses sinar tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan fisika LBW terhadap EBW dan las busur konvensional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perbandingan fisika lbw terhadap ebw dan las busur konvensional secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks keunggulan/keterbatasan: kebutuhan ruang vakum, radiasi sinar-X, akses udara bebas, serta biaya modal investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun matriks keunggulan/keterbatasan: kebutuhan ruang vakum, radiasi sinar-X, akses udara bebas, serta biaya modal investasi.</li>

    <li>Parameter dan konsep kunci: Kebutuhan atmosfer (udara/gas pelindung vs vakum); kecepatan; kedalaman penetrasi maks. (LBW ~20–25 mm vs EBW &gt; 100 mm).</li>

    <li>Prosedur penerapan dan validasi: Pilih LBW untuk produksi volume tinggi cepat di udara terbuka.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan atmosfer (udara/gas pelindung vs vakum); kecepatan; kedalaman penetrasi maks. (LBW ~20–25 mm vs EBW &gt; 100 mm); proteksi radiasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih LBW untuk produksi volume tinggi cepat di udara terbuka; pilih EBW untuk pelat sangat tebal, paduan reaktif (Ti, Zr, Nb), dan sambungan ruang angkasa bebas kontaminasi gas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sambungan casing turbin titanium setebal 45 mm dikerjakan dengan EBW satu lintasan dalam ruang vakum tinggi 10⁻⁴ mbar tanpa risiko oksidasi, sesuatu yang tidak mungkin dicapai LBW udara bebas secara ekonomis. Latihan: evaluasi pemilihan LBW vs EBW untuk 4 kasus industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan las busur GMAW/SAW merujuk kembali pada Blueprint Buku 43 dan 44.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjaga batas cakupan antara rumpun Buku 46 dan buku sebelumnya. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertimbangkan EBW untuk produksi massal pintu mobil yang menuntut waktu siklus pemompaan vakum lama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknologi Sumber Laser: Solid-State, Fiber, Disk, dan CO₂</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas prinsip pembangkitan dan perkembangan teknologi laser industri dari era gas CO₂ menuju solid-state, disk, fiber, serta laser biru/hijau.</p>

  <details>
  <summary><h3>A. Evolusi laser gas CO₂ (10,6 μm) dan keterbatasan optik cermin</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas evolusi laser gas co₂ (10,6 μm) dan keterbatasan optik cermin secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sejarah peran laser CO₂ dalam industri awal, media gas CO₂-N₂-He, pengiriman berkas via cermin tetap, serta penyebab pergeserannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan sejarah peran laser CO₂ dalam industri awal, media gas CO₂-N₂-He, pengiriman berkas via cermin tetap, serta penyebab pergeserannya.</li>

    <li>Parameter dan konsep kunci: Panjang gelombang λ = 10,6 μm; efisiensi wall-plug rendah (8%–12%); media optik cermin tembaga/ZnSe.</li>

    <li>Prosedur penerapan dan validasi: Evaluasi kelayakan pemeliharaan sistem CO₂ eksisting: jaga kebersihan cermin jalur optik dan gas laser murni.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang λ = 10,6 μm; efisiensi wall-plug rendah (8%–12%); media optik cermin tembaga/ZnSe; penyerapan tinggi oleh plasma uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kelayakan pemeliharaan sistem CO₂ eksisting: jaga kebersihan cermin jalur optik dan gas laser murni; pertimbangkan upgrade ke fiber bila biaya listrik dan perawatan cermin terus meningkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser CO₂ 6 kW menghasilkan plume plasma terionisasi tebal di atas permukaan baja yang menghamburkan sebagian berkas (inverse bremsstrahlung), sehingga membutuhkan gas pelindung helium mahal. Latihan: bandingkan efisiensi energi dinding 10 kW CO₂ vs fiber.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia pelepasan gas lucutan listrik tabung laser.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks historis sebelum pengenalan fiber/disk pada Bab 2B sesuai AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan serat optik silika standar untuk sinar CO₂ 10,6 μm yang tidak dapat mentransmisikan panjang gelombang inframerah jauh.</p>

  </details>

  <details>
  <summary><h3>B. Laser Fiber (1070 nm) dan Laser Disk (1030 nm)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas laser fiber (1070 nm) dan laser disk (1030 nm) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis media aktif serat optik ter-doping Ytterbium (Yb) dan kristal cakram tipis yang memungkinkan pengiriman fleksibel lewat kabel serat optik ke robot.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis media aktif serat optik ter-doping Ytterbium (Yb) dan kristal cakram tipis yang memungkinkan pengiriman fleksibel lewat kabel serat optik ke robot.</li>

    <li>Parameter dan konsep kunci: Panjang gelombang ~1 μm; efisiensi wall-plug tinggi (35%–45%); bebas perawatan alignment cermin.</li>

    <li>Prosedur penerapan dan validasi: Gunakan BPP rendah (beam parameter product) untuk fokus tajam dan penetrasi dalam jarak jauh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang ~1 μm; efisiensi wall-plug tinggi (35%–45%); bebas perawatan alignment cermin; produk parameter berkas (BPP).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan BPP rendah (beam parameter product) untuk fokus tajam dan penetrasi dalam jarak jauh; pasangkan laser fiber dengan switch optik guna berbagi satu sumber daya ke beberapa sel robot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumber laser fiber 6 kW mengonsumsi daya listrik total ~15 kW (40% efisiensi) dibanding CO₂ 6 kW yang menyedot ~60 kW, memangkas beban chiller pendingin hingga 75%. Latihan: hitung penghematan listrik per tahun untuk 4000 jam kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika pompa dioda semikonduktor tingkat kuantum tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong aplikasi remote laser welding (Bab 7B) dan pengiriman serat robotik (Bab 4B). <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan persyaratan pendinginan air deionisasi murni pada modul resonator fiber sehingga korosi internal merusak dioda.</p>

  </details>

  <details>
  <summary><h3>C. Laser biru (450 nm) dan hijau (515 nm) untuk tembaga dan emas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas laser biru (450 nm) dan hijau (515 nm) untuk tembaga dan emas secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi terobosan panjang gelombang tampak yang meningkatkan absorpsi pada logam reflektif hingga 6×–10× dibanding laser inframerah 1070 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi terobosan panjang gelombang tampak yang meningkatkan absorpsi pada logam reflektif hingga 6×–10× dibanding laser inframerah 1070 nm.</li>

    <li>Parameter dan konsep kunci: Absorpsi Cu pada 450 nm (~65%) vs 1070 nm (~5%); reduksi spatter drastis; pengelasan hairpin motor EV dan baterai..</li>

    <li>Prosedur penerapan dan validasi: Pilih laser hijau/biru untuk penyambungan foil tembaga tipis (&lt; 0,5 mm) dan konektor elektronik bebas percikan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absorpsi Cu pada 450 nm (~65%) vs 1070 nm (~5%); reduksi spatter drastis; pengelasan hairpin motor EV dan baterai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih laser hijau/biru untuk penyambungan foil tembaga tipis (&lt; 0,5 mm) dan konektor elektronik bebas percikan; pada tembaga tebal, gunakan mode ring-beam IR berdaya tinggi atau hibrida.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan tab tembaga 0,2 mm dengan laser biru 1,5 kW berlangsung dalam mode konduksi stabil bebas letupan spatter, sedangkan laser IR konvensional sering gagal akibat pantulan awal tidak stabil. Latihan: pilih panjang gelombang optimal untuk aluminium, tembaga, dan baja karbon.</p>

  <h4>Batas Cakupan</h4>
  <p>Laser ultrashort-pulse (femtosecond/picosecond) khusus pemotongan mikro berada di luar cakupan las fusi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi baterai EV pada Bab 10C. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penetrasi keyhole sangat dalam (&gt; 6 mm) dari laser biru berdaya rendah saat ini yang masih terbatas oleh batas daya modul.</p>

  </details>

  <details>
  <summary><h3>D. Laser dioda langsung (DDL) untuk pengelasan konduksi dan cladding</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas laser dioda langsung (ddl) untuk pengelasan konduksi dan cladding secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laser dioda langsung berprofil titik lebih lebar (top-hat) terhadap laser fiber Gaussian untuk sambungan brazing kosmetik dan pengerasan permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan laser dioda langsung berprofil titik lebih lebar (top-hat) terhadap laser fiber Gaussian untuk sambungan brazing kosmetik dan pengerasan permukaan.</li>

    <li>Parameter dan konsep kunci: Profil intensitas top-hat vs Gaussian; efisiensi listrik tertinggi (&gt; 45%–50%); ukuran spot persegi panjang.</li>

    <li>Prosedur penerapan dan validasi: Gunakan DDL ketika kebutuhan utama adalah pelebaran merata (laser brazing atap mobil, cladding aus) dibanding penetrasi sempit dalam.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil intensitas top-hat vs Gaussian; efisiensi listrik tertinggi (&gt; 45%–50%); ukuran spot persegi panjang; biaya per watt rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan DDL ketika kebutuhan utama adalah pelebaran merata (laser brazing atap mobil, cladding aus) dibanding penetrasi sempit dalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penyambungan atap-ke-sisi bodi mobil (laser brazing CuSi₃), DDL 4 kW dengan spot bundar/persegi 3 mm membentuk alur halus mulus tanpa memerlukan pendempulan sebelum cat. Latihan: bedakan penggunaan BPP rendah vs BPP tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses cladding serbuk metalurgi lanjutan dibahas di rumpun Manufaktur Aditif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan teknologi sumber laser pada Bab 2B menurut AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan laser dioda ber-BPP besar untuk aplikasi remote laser penetrasi dalam yang membutuhkan fokus sangat kecil.</p>

  </details>

  <details>
  <summary><h3>E. Teknologi pembentukan berkas (beam shaping) dan mode ring-core</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas teknologi pembentukan berkas (beam shaping) dan mode ring-core secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas penggunaan serat inti ganda (core-ring fiber) untuk menstabilkan lubang keyhole, membuang gelembung gas, dan menekan percikan pada aluminium serta baja galvanis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas penggunaan serat inti ganda (core-ring fiber) untuk menstabilkan lubang keyhole, membuang gelembung gas, dan menekan percikan pada aluminium serta baja galvanis.</li>

    <li>Parameter dan konsep kunci: Inti tengah (core, penetrasi) + cincin luar (ring, pra-pemanas &amp; stabilisator kolam); rasio daya core/ring; pengurangan spatter &gt; 80%..</li>

    <li>Prosedur penerapan dan validasi: Atur rasio daya antara berkas tengah dan cincin luar: naikkan porsi cincin luar saat mengelas baja berpori atau aluminium untuk memperlebar mulut keyhole agar gas uap keluar mulus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inti tengah (core, penetrasi) + cincin luar (ring, pra-pemanas &amp; stabilisator kolam); rasio daya core/ring; pengurangan spatter &gt; 80%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur rasio daya antara berkas tengah dan cincin luar: naikkan porsi cincin luar saat mengelas baja berpori atau aluminium untuk memperlebar mulut keyhole agar gas uap keluar mulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan serat adjustable ring mode (ARM) pada pengelasan hairpin tembaga motor listrik memangkas jumlah percikan (spatter) hingga 90% dan menurunkan porositas akar menjadi &lt; 1%. Latihan: jelaskan efek fisik cincin luar terhadap pendinginan dinding keyhole.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian desain prisma refraktif khusus dibahas di rumpun Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan terhubung langsung dengan strategi mitigasi porositas Bab 11A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan pengaturan daya core-ring untuk seluruh jenis logam tanpa uji coba rasio optimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kualitas Berkas, Optik Pemfokus, dan Perhitungan Fokus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas parameter optik penting: Beam Parameter Product (BPP), faktor M², panjang Rayleigh, serta pemilihan lensa fokus dan kolimator.</p>

  <details>
  <summary><h3>A. Parameter kualitas berkas: BPP dan faktor M²</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas parameter kualitas berkas: bpp dan faktor m² secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kualitas penyebaran sinar laser agar perancang mampu memprediksi diameter titik fokus minimum dan jarak kerja maksimum yang dapat dicapai.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kualitas penyebaran sinar laser agar perancang mampu memprediksi diameter titik fokus minimum dan jarak kerja maksimum yang dapat dicapai.</li>

    <li>Parameter dan konsep kunci: BPP = w_0 · θ (mm·mrad); faktor kualitas M² = (π · BPP) / λ; sudut divergensi setengah θ (rad).</li>

    <li>Prosedur penerapan dan validasi: Gunakan rumus BPP untuk membandingkan fokusabilitas dua sumber laser berbeda panjang gelombang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BPP = w_0 · θ (mm·mrad); faktor kualitas M² = (π · BPP) / λ; sudut divergensi setengah θ (rad); jari-jari pinggang w_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus BPP untuk membandingkan fokusabilitas dua sumber laser berbeda panjang gelombang; makin kecil BPP/M², makin tajam fokus dan makin jauh jarak kerja yang tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser fiber satu mode (single-mode) memiliki M² ≈ 1,1 (BPP ≈ 0,37 mm·mrad pada 1070 nm), sedangkan laser fiber multi-mode 4 kW memiliki BPP ≈ 2,0–4,0 mm·mrad. Latihan: hitung nilai M² untuk laser λ = 1070 nm dengan BPP = 2,5 mm·mrad.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan gelombang paraksial Gaussian tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung perhitungan diameter titik fokus Bab 3B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih sumber laser M² besar ketika target aplikasi adalah pengelasan jarak jauh (scanner 500 mm) dengan fokus kecil.</p>

  </details>

  <details>
  <summary><h3>B. Rasio kolimator–pemfokus dan ukuran diameter fokus d_f</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas rasio kolimator–pemfokus dan ukuran diameter fokus d_f secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung diameter titik fokus akhir di benda kerja berdasarkan diameter inti serat optik (d_c), panjang fokus kolimator (f_col), dan lensa fokus (f_foc).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung diameter titik fokus akhir di benda kerja berdasarkan diameter inti serat optik (d_c), panjang fokus kolimator (f_col), dan lensa fokus (f_foc).</li>

    <li>Parameter dan konsep kunci: Diameter inti serat d_c (μm); perbesaran optik M = f_foc / f_col; diameter fokus d_f = d_c · (f_foc / f_col)..</li>

    <li>Prosedur penerapan dan validasi: Sesuaikan rasio f_foc/f_col untuk mendapatkan kompromi ideal antara ukuran spot kecil (kerapatan daya tinggi) dan jarak kerja bebas percikan (stand-off distance).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter inti serat d_c (μm); perbesaran optik M = f_foc / f_col; diameter fokus d_f = d_c · (f_foc / f_col).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan rasio f_foc/f_col untuk mendapatkan kompromi ideal antara ukuran spot kecil (kerapatan daya tinggi) dan jarak kerja bebas percikan (stand-off distance).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat berdiameter d_c = 100 μm dipasangkan pada kolimator f_col = 150 mm dan lensa fokus f_foc = 250 mm menghasilkan d_f = 100 × (250/150) = 167 μm (0,167 mm). Latihan: hitung d_f bila lensa fokus diganti f_foc = 300 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain lapisan anti-refleksi lensa optik dibahas di literatur optika.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kerapatan daya pada Bab 1A menurut AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai lensa fokus sangat pendek demi spot ultra-kecil hingga jarak kerja terlalu dekat dan kaca pelindung cepat rusak terkena percikan.</p>

  </details>

  <details>
  <summary><h3>C. Panjang Rayleigh (Z_R) dan toleransi posisi fokus (depth of focus)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas panjang rayleigh (z_r) dan toleransi posisi fokus (depth of focus) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kedalaman ruang fokus efektif untuk memastikan penetrasi tetap stabil walau tinggi permukaan pelat naik-turun selama pengelasan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kedalaman ruang fokus efektif untuk memastikan penetrasi tetap stabil walau tinggi permukaan pelat naik-turun selama pengelasan.</li>

    <li>Parameter dan konsep kunci: Panjang Rayleigh Z_R = (π · w_0²) / (M² · λ) = w_0 / θ (mm); depth of focus (± Z_R atau 2·Z_R)..</li>

    <li>Prosedur penerapan dan validasi: Pastikan variasi kerataan permukaan benda kerja berada di dalam jendela toleransi ± 0,5·Z_R hingga ± Z_R.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang Rayleigh Z_R = (π · w_0²) / (M² · λ) = w_0 / θ (mm); depth of focus (± Z_R atau 2·Z_R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan variasi kerataan permukaan benda kerja berada di dalam jendela toleransi ± 0,5·Z_R hingga ± Z_R; gunakan fokus panjang (f_foc besar) bila toleransi tinggi komponen cukup lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan d_f = 0,20 mm (w_0 = 0,10 mm) dan sudut divergensi setengah 50 mrad, diperoleh Z_R = 0,10 / 0,050 = 2,0 mm (depth of focus ~4,0 mm). Latihan: evaluasi risiko kehilangan penetrasi bila tinggi pelat meleset 3 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pergeseran fokus dinamis akibat pemanasan lensa dibahas pada Bab 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas optik dengan desain toleransi fixture pada Bab 9B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan jalan tanpa mengompensasi penyimpangan posisi fokus akibat kelengkungan pelat tipis.</p>

  </details>

  <details>
  <summary><h3>D. Thermal lensing dan perawatan kaca pelindung (cover slide)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas thermal lensing dan perawatan kaca pelindung (cover slide) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pergeseran titik fokus (focal shift) akibat penyerapan panas oleh debu/asap yang menempel di kaca pelindung optik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi pergeseran titik fokus (focal shift) akibat penyerapan panas oleh debu/asap yang menempel di kaca pelindung optik.</li>

    <li>Parameter dan konsep kunci: Focal shift (mm); suhu kaca pelindung; cross-jet udara tekan (air knife).</li>

    <li>Prosedur penerapan dan validasi: Periksa dan ganti cover slide secara berkala sebelum timbul noda hangus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Focal shift (mm); suhu kaca pelindung; cross-jet udara tekan (air knife); laju transmisi optik (&gt; 99,5%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dan ganti cover slide secara berkala sebelum timbul noda hangus; pastikan tekanan dan kemurnian udara kering pada cross-jet agar asap uap logam tidak mencapai kaca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Noda debu tipis pada cover slide laser 6 kW menyerap hanya 3% daya (180 W), tetapi cukup memanaskan kaca hingga titik fokus bergeser naik 2,8 mm dan menurunkan penetrasi sebesar 40%. Latihan: susun SOP harian inspeksi optik kepala las.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur pembongkaran ruang bersih modul cermin internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin stabilitas operasional jangka panjang pada Bab 4A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membersihkan kaca pelindung menggunakan kain lap bengkel biasa yang meninggalkan goresan halus dan memicu thermal lensing.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran profil berkas (beam profiler) dan verifikasi fokus</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran profil berkas (beam profiler) dan verifikasi fokus secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan metode verifikasi langsung titik fokus nol (Z = 0) dan distribusi energi menggunakan beam analyzer atau uji garis fokus miring (focus ramp test).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan metode verifikasi langsung titik fokus nol (Z = 0) dan distribusi energi menggunakan beam analyzer atau uji garis fokus miring (focus ramp test).</li>

    <li>Parameter dan konsep kunci: Uji pelat miring (ramp test); posisi fokus optimal (negatif = di bawah permukaan); profil energi kamera CMOS..</li>

    <li>Prosedur penerapan dan validasi: Lakukan focus ramp test (pengelasan garis lurus sepanjang pelat miring 10°–15°) setiap kali mengganti serat atau kepala las untuk mengunci titik penetrasi terdalam aktual.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji pelat miring (ramp test); posisi fokus optimal (negatif = di bawah permukaan); profil energi kamera CMOS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan focus ramp test (pengelasan garis lurus sepanjang pelat miring 10°–15°) setiap kali mengganti serat atau kepala las untuk mengunci titik penetrasi terdalam aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil ramp test menunjukkan penetrasi maksimum (5,8 mm) tercapai pada posisi defokus negatif −1,5 mm (di dalam pelat), bukan tepat di permukaan atas (Z = 0) yang hanya menembus 4,6 mm. Latihan: tafsirkan bentuk jejak penetrasi dari uji pelat miring.</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi instrumen optik laboratorium mengacu ISO 11146.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menyambung ke kalibrasi kepala las Bab 4A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan skala milimeter di kepala optik tanpa memverifikasi ulang titik fokus aktual dengan uji ramp test.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kepala Pengelasan Laser, Optik Scanner, dan Gas Pelindung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras kepala las tetap (fixed optics), scanner galvo jarak jauh, sistem pemantauan koaksial, serta manajemen gas pelindung dan cross-jet.</p>

  <details>
  <summary><h3>A. Arsitektur kepala las tetap (fixed optics) dan sambungan serat QBH</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur kepala las tetap (fixed optics) dan sambungan serat qbh secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan susunan konektor serat optik standar QBH/QD, lensa kolimator, cermin dikroik untuk kamera/sensor, serta lensa pemfokus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan susunan konektor serat optik standar QBH/QD, lensa kolimator, cermin dikroik untuk kamera/sensor, serta lensa pemfokus.</li>

    <li>Parameter dan konsep kunci: Konektor QBH/QD berpendingin air; rasio col/foc; cermin dikroik.</li>

    <li>Prosedur penerapan dan validasi: Pastikan lingkungan bebas debu saat memasang konektor serat optik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konektor QBH/QD berpendingin air; rasio col/foc; cermin dikroik; perlindungan sensor termal internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan lingkungan bebas debu saat memasang konektor serat optik; sambungkan saluran pendingin air dan periksa indikator suhu bodi kepala sebelum menembakkan sinar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kepala las tetap bermotor fokus otomatis memungkinkan perubahan posisi Z hingga ±10 mm dalam hitungan milidetik saat beralih antara sambungan pelat tipis dan tebal di satu komponen. Latihan: identifikasi lima fungsi utama dalam blok diagram kepala las tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanis CNC rumah kepala las tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil perhitungan lensa Bab 3B sesuai AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tutup konektor serat optik di udara terbuka pabrik yang berdebu sehingga partikel mikron membakar ujung kuarsa serat.</p>

  </details>

  <details>
  <summary><h3>B. Pengelasan bergetar (wobbling / beam oscillation) untuk gap bridging</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengelasan bergetar (wobbling / beam oscillation) untuk gap bridging secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan cermin osilasi 2-sumbu internal untuk menggerakkan berkas dalam pola lingkaran, angka delapan, atau garis guna melebarkan kolam las dan mengusir porositas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memanfaatkan cermin osilasi 2-sumbu internal untuk menggerakkan berkas dalam pola lingkaran, angka delapan, atau garis guna melebarkan kolam las dan mengusir porositas.</li>

    <li>Parameter dan konsep kunci: Frekuensi osilasi f_w (50–500 Hz); amplitudo a_w (0,2–2,0 mm); pola lingkaran/infinity.</li>

    <li>Prosedur penerapan dan validasi: Atur amplitudo sesuai lebar celah (gap) dan frekuensi tinggi untuk mencampur kolam las cair secara homogen, sangat berguna pada sambungan celah tak seragam atau aluminium.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi osilasi f_w (50–500 Hz); amplitudo a_w (0,2–2,0 mm); pola lingkaran/infinity; toleransi celah melebar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur amplitudo sesuai lebar celah (gap) dan frekuensi tinggi untuk mencampur kolam las cair secara homogen, sangat berguna pada sambungan celah tak seragam atau aluminium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan sambungan tumpul pelat baja 3 mm dengan celah 0,5 mm gagal total pada sinar diam (keyhole jatuh ke celah), tetapi pola osilasi lingkaran f = 200 Hz, a = 0,8 mm menyatukan kedua sisi mulus bebas keropos. Latihan: pilih pola wobbling untuk sambungan fillet T-joint.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pemrograman path scanner galvo lanjutan dibahas di Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi kelemahan fit-up sempit yang menjadi batas utama LBW (Bab 9A). <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai amplitudo terlalu besar pada daya tetap sehingga kerapatan daya turun ke rezim konduksi dan penetrasi akar hilang.</p>

  </details>

  <details>
  <summary><h3>C. Peran gas pelindung (Argon, Nitrogen, Helium) dan nozel koaksial</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas peran gas pelindung (argon, nitrogen, helium) dan nozel koaksial secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi fungsi ganda gas pelindung: mencegah oksidasi kolam las cair dan menekan plume uap logam (khususnya pada baja tahan karat dan titanium).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi fungsi ganda gas pelindung: mencegah oksidasi kolam las cair dan menekan plume uap logam (khususnya pada baja tahan karat dan titanium).</li>

    <li>Parameter dan konsep kunci: Argon (umum, berat, terjangkau); Nitrogen (baja tahan karat austenitik); Helium (menekan plasma CO₂).</li>

    <li>Prosedur penerapan dan validasi: Gunakan nozel samping miring (side-jet) untuk meniup plume uap menjauh dari jalur sinar pada pengelasan penetrasi dalam.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Argon (umum, berat, terjangkau); Nitrogen (baja tahan karat austenitik); Helium (menekan plasma CO₂); laju alir 15–30 L/min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nozel samping miring (side-jet) untuk meniup plume uap menjauh dari jalur sinar pada pengelasan penetrasi dalam; gunakan aliran terlalu deras (&gt; 35 L/min) hanya jika tidak mengacaukan turbulensi udara luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan pipa stainless 304L dengan laser fiber 4 kW, gas pelindung Nitrogen 20 L/min menekan oksidasi warna temper sekaligus menstabilkan pembentukan fasa austenit yang tahan korosi. Latihan: tentukan pilihan gas untuk titanium, tembaga, dan baja karbon.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemasangan backing gas purge di dalam pipa tertutup merujuk pada praktik umum pengelasan presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan pencegahan porositas (Bab 11A) sesuai ISO 13919-1:2019. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyemprotkan gas pelindung langsung tegak lurus ke dalam mulut keyhole dengan kecepatan tinggi sehingga mengaduk udara luar masuk ke kolam cair.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi pemotong debu asap (fume extraction) dan air knife</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas integrasi pemotong debu asap (fume extraction) dan air knife secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang keseimbangan antara kecepatan isap ekstraksi asap beracun dan perlindungan agar aliran udara luar tidak menarik gas pelindung pergi dari kolam cair.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang keseimbangan antara kecepatan isap ekstraksi asap beracun dan perlindungan agar aliran udara luar tidak menarik gas pelindung pergi dari kolam cair.</li>

    <li>Parameter dan konsep kunci: Cross-jet udara kering bebas oli (4–6 bar); laju hisap fume extractor; filter HEPA/karbon aktif..</li>

    <li>Prosedur penerapan dan validasi: Posisikan saluran ekstraksi di sisi seberang cross-jet sehingga aliran asap terbawa rapi menjauhi zona pengelasan tanpa mengganggu selimut gas pelindung.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cross-jet udara kering bebas oli (4–6 bar); laju hisap fume extractor; filter HEPA/karbon aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Posisikan saluran ekstraksi di sisi seberang cross-jet sehingga aliran asap terbawa rapi menjauhi zona pengelasan tanpa mengganggu selimut gas pelindung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian sistem udara bengkel lembap pada cross-jet ke udara kering tersaring kelas 1.4.1 (ISO 8573-1) melipatgandakan umur pakai cover slide dari 1 shift menjadi &gt; 2 minggu penuh. Latihan: gambar sketsa tata letak nozel gas, air knife, dan hisap asap.</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan emisi udara lingkungan pabrik mengacu regulasi K3/lingkungan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keandalan perawatan kaca pelindung pada Bab 3D. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan semprotan cross-jet beroli sehingga uap minyak menempel hangus di permukaan lensa dalam hitungan menit.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi kawat pengisi otomatis (cold/hot wire LBW)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas integrasi kawat pengisi otomatis (cold/hot wire lbw) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan diperlukan kawat pengisi (filler wire) untuk menjembatani celah fit-up lebar atau menyesuaikan komposisi metalurgi zona las.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan kapan diperlukan kawat pengisi (filler wire) untuk menjembatani celah fit-up lebar atau menyesuaikan komposisi metalurgi zona las.</li>

    <li>Parameter dan konsep kunci: Diameter kawat pengisi (0,8–1,2 mm); sudut umpan kawat (30°–45°); posisi umpan leading vs trailing.</li>

    <li>Prosedur penerapan dan validasi: Arahkan ujung kawat tepat ke tepi depan kolam las cair (leading feed) sehingga berkas laser meleburkan kawat bersamaan dengan logam dasar tanpa memotong lintasan sinar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter kawat pengisi (0,8–1,2 mm); sudut umpan kawat (30°–45°); posisi umpan leading vs trailing; ketepatan posisi (± 0,1 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan ujung kawat tepat ke tepi depan kolam las cair (leading feed) sehingga berkas laser meleburkan kawat bersamaan dengan logam dasar tanpa memotong lintasan sinar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan kawat pengisi ER308L Ø 1,0 mm pada pengelasan baja tahan karat 6 mm berjarak renggang 0,6 mm mengisi penuh alur tanpa cekungan atas (undercut/underfill). Latihan: diagnosis masalah kawat pengisi menempel di tepi pelat padat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan Laser-Hybrid (kombinasi busur GMAW penuh) dibahas khusus pada Bab 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan melengkapi solusi celah fit-up Bab 9A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai wire feeder biasa berakurasi rendah sehingga ujung kawat bergoyang keluar dari diameter fokus laser 0,3 mm.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fisika dan Perangkat Electron Beam Welding (EBW)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembangkitan berkas elektron berkecepatan tinggi di dalam ruang vakum, sistem optik elektromagnetik, serta mekanisme penetrasi terdalam di dunia pengelasan.</p>

  <details>
  <summary><h3>A. Prinsip emisi termionik katoda dan percepatan tegangan tinggi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas prinsip emisi termionik katoda dan percepatan tegangan tinggi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara elektron dibebaskan dari filamen tungsten/pita tantalum panas, dipercepat oleh beda potensial 60–150 kV, lalu difokuskan menuju benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan cara elektron dibebaskan dari filamen tungsten/pita tantalum panas, dipercepat oleh beda potensial 60–150 kV, lalu difokuskan menuju benda kerja.</li>

    <li>Parameter dan konsep kunci: Tegangan akselerasi V_a (kV: tegangan rendah 30–60 kV vs tinggi 100–150 kV); arus berkas I_b (mA); daya berkas P = V_a · I_b (kW)..</li>

    <li>Prosedur penerapan dan validasi: Hitung daya berkas total sebagai hasil kali tegangan dan arus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan akselerasi V_a (kV: tegangan rendah 30–60 kV vs tinggi 100–150 kV); arus berkas I_b (mA); daya berkas P = V_a · I_b (kW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung daya berkas total sebagai hasil kali tegangan dan arus; perhatikan bahwa tegangan tinggi menghasilkan berkas lebih ramping dan penetrasi lebih dalam dengan arus lebih rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin EBW 150 kV / 100 mA menghasilkan daya 15 kW yang mampu menembus pelat baja tahan karat setebal 35–40 mm dalam satu lintasan tunggal pada kecepatan 1,0 m/min. Latihan: hitung arus berkas yang dibutuhkan untuk 12 kW pada 60 kV.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail desain catu daya transformator tegangan ultra-tinggi dibahas pada Teknik Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh spesifikasi standar AWS C7.3:2016 dan AWS C7.1M/C7.1:2026. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan masa pakai filamen katoda yang berubah karakteristik emisinya setelah jam operasi tinggi tanpa pemantauan rutin.</p>

  </details>

  <details>
  <summary><h3>B. Lensa elektromagnetik pemfokus dan koil defleksi berkas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas lensa elektromagnetik pemfokus dan koil defleksi berkas secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan peran koil magnetik untuk memfokuskan berkas elektron dan membelokkannya (deflection) guna melakukan osilasi atau pemindaian alur.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan peran koil magnetik untuk memfokuskan berkas elektron dan membelokkannya (deflection) guna melakukan osilasi atau pemindaian alur.</li>

    <li>Parameter dan konsep kunci: Arus koil fokus (mA); working distance (mm); frekuensi defleksi (hingga puluhan kHz).</li>

    <li>Prosedur penerapan dan validasi: Gunakan koil defleksi berkecepatan tinggi untuk menyapu pola lingkaran/multi-beam (hingga membentuk beberapa kolam cair sekaligus) guna mengendalikan ketangguhan atau mengurangi porositas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus koil fokus (mA); working distance (mm); frekuensi defleksi (hingga puluhan kHz); pemindaian citra elektron balik (seam finding).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koil defleksi berkecepatan tinggi untuk menyapu pola lingkaran/multi-beam (hingga membentuk beberapa kolam cair sekaligus) guna mengendalikan ketangguhan atau mengurangi porositas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pola pemindaian gambar elektron balik (backscattered electron imaging) menemukan lokasi tepat garis sambungan benda kerja dengan akurasi ±0,02 mm sebelum daya penuh ditembakkan. Latihan: bandingkan keunggulan lensa magnetik EBW vs lensa kaca LBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan lintasan relativistik Lorentz dibahas di Fisika Lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan teknologi pembelokan elektronik terhadap wobbling optik pada Bab 4B. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan benda kerja feromagnetik bermagnet sisa kuat di dalam ruang EBW yang akan membelokkan lintasan berkas elektron keluar dari sumbu alur.</p>

  </details>

  <details>
  <summary><h3>C. Sistem vakum: High Vacuum (HV), Medium Vacuum (MV), dan Non-Vacuum</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sistem vakum: high vacuum (hv), medium vacuum (mv), dan non-vacuum secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tingkat tekanan vakum (10⁻⁴ mbar hingga atmosfer) terhadap hamburan elektron, kebutuhan waktu pemompaan, serta ukuran komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan tingkat tekanan vakum (10⁻⁴ mbar hingga atmosfer) terhadap hamburan elektron, kebutuhan waktu pemompaan, serta ukuran komponen.</li>

    <li>Parameter dan konsep kunci: High Vacuum (10⁻⁴–10⁻⁵ mbar, penetrasi maks.); Medium Vacuum (10⁻² mbar, siklus cepat otomotif); Non-Vacuum (jarak kerja sangat pendek &lt; 20 mm)..</li>

    <li>Prosedur penerapan dan validasi: Pilih High Vacuum untuk komponen kedirgantaraan/paduan reaktif (Ti, Zr) yang membutuhkan kemurnian ekstrem.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>High Vacuum (10⁻⁴–10⁻⁵ mbar, penetrasi maks.); Medium Vacuum (10⁻² mbar, siklus cepat otomotif); Non-Vacuum (jarak kerja sangat pendek &lt; 20 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih High Vacuum untuk komponen kedirgantaraan/paduan reaktif (Ti, Zr) yang membutuhkan kemurnian ekstrem; pilih Medium Vacuum dengan ruang airlock untuk produksi massal roda gigi transmisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit EBW ruang vakum kecil tipe airlock mampu memompa turun tekanan ke 10⁻² mbar hanya dalam 12 detik, memungkinkan produksi 200 komponen roda gigi otomotif per jam. Latihan: identifikasi tiga alasan mengapa berkas elektron menghambur di udara bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain katup mekanis dan pompa turbomolekular dibahas dalam teknologi vakum.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada kategori vakum dalam AWS C7.3:2016 (Process Specification for Electron Beam Welding). <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan komponen yang masih lembap oli atau residu pembersih ke dalam ruang vakum yang menghambat pemompaan dan memicu loncatan busur di dalam gun (arc-out).</p>

  </details>

  <details>
  <summary><h3>D. Mekanisme penetrasi ultra-dalam dan fenomena spiking akar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas mekanisme penetrasi ultra-dalam dan fenomena spiking akar secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis rasio kedalaman-terhadap-lebar ekstrem (10:1 hingga 40:1) pada EBW serta ketidakstabilan ujung akar penetrasi sebagian (partial penetration).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis rasio kedalaman-terhadap-lebar ekstrem (10:1 hingga 40:1) pada EBW serta ketidakstabilan ujung akar penetrasi sebagian (partial penetration).</li>

    <li>Parameter dan konsep kunci: Rasio aspek hingga 40:1; spiking akar (root spiking); cold shut.</li>

    <li>Prosedur penerapan dan validasi: Hindari menghentikan penetrasi parsial di zona kritis beban fatik tanpa uji ultrasonik atau gunakan backing bar lepas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek hingga 40:1; spiking akar (root spiking); cold shut; osilasi keruntuhan kapiler vakum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari menghentikan penetrasi parsial di zona kritis beban fatik tanpa uji ultrasonik atau gunakan backing bar lepas; terapkan osilasi berkas melingkar untuk meratakan ujung akar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja 60 mm yang dilas EBW penetrasi parsial sedalam 40 mm, osilasi sinar 300 Hz menurunkan fluktuasi spiking akar dari 3,5 mm menjadi &lt; 0,8 mm sehingga distribusi tegangan lebih merata. Latihan: jelaskan bahaya cold shut tersembunyi di ujung akar EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mekanika retakan akar untuk desain bejana nuklir dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kriteria mutu ISO 13919-1:2019 untuk sambungan sinar elektron. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kedalaman penetrasi EBW selalu rata sempurna sepanjang garis sambungan tanpa memverifikasi ujung akar secara NDT.</p>

  </details>

  <details>
  <summary><h3>E. Bahaya radiasi sinar-X (Bremsstrahlung) dan perisai timbal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas bahaya radiasi sinar-x (bremsstrahlung) dan perisai timbal secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas mekanisme terbentuknya radiasi sinar-X saat elektron berenergi tinggi menumbuk target logam serta persyaratan tebal dinding timbal pelindung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas mekanisme terbentuknya radiasi sinar-X saat elektron berenergi tinggi menumbuk target logam serta persyaratan tebal dinding timbal pelindung.</li>

    <li>Parameter dan konsep kunci: Radiasi Bremsstrahlung; tegangan ambang (semua EBW &gt; 30 kV menghasilkan sinar-X); dinding baja/Pb.</li>

    <li>Prosedur penerapan dan validasi: Pastikan seluruh dinding ruang vakum dan jendela intip kaca bertimbal (lead glass) tersertifikasi dan diuji kebocoran radiasinya secara berkala sesuai izin badan pengawas nuklir/tenaga atom setempat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radiasi Bremsstrahlung; tegangan ambang (semua EBW &gt; 30 kV menghasilkan sinar-X); dinding baja/Pb; dosimeter personal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh dinding ruang vakum dan jendela intip kaca bertimbal (lead glass) tersertifikasi dan diuji kebocoran radiasinya secara berkala sesuai izin badan pengawas nuklir/tenaga atom setempat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin EBW tegangan tinggi 150 kV menggunakan pelat timbal tebal 6–10 mm pada dinding ruangnya agar laju dosis radiasi di luar permukaan luar tetap di bawah batas aman latar belakang (&lt; 1 μSv/jam). Latihan: bandingkan bahaya radiasi LBW vs EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Regulasi perizinan spesifik tenaga nuklir merujuk otoritas nasional (mis. BAPETEN di Indonesia).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan melengkapi pembahasan keselamatan penuh pada Bab 12. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan modifikasi jendela atau segel pintu vakum tanpa verifikasi ulang kebocoran radiasi sinar-X pasca-perbaikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Persiapan Sambungan, Demagnetisasi, dan Penjajaran (Fit-up)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa presisi persiapan mekanis merupakan prasyarat mutlak keberhasilan LBW/EBW karena diameter berkasnya hanya sepersepuluh milimeter.</p>

  <details>
  <summary><h3>A. Toleransi celah (gap) dan ketidaksejajaran vertikal (mismatch)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas toleransi celah (gap) dan ketidaksejajaran vertikal (mismatch) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas ketat celah akar (umumnya ≤ 5%–10% tebal pelat atau maks. 0,1–0,2 mm untuk las autogen) agar sinar tidak lolos menembus celah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan batas ketat celah akar (umumnya ≤ 5%–10% tebal pelat atau maks. 0,1–0,2 mm untuk las autogen) agar sinar tidak lolos menembus celah.</li>

    <li>Parameter dan konsep kunci: Celah akar izin g (mm); mismatch vertikal h (mm); proses potong laser/milling tepi.</li>

    <li>Prosedur penerapan dan validasi: Lakukan pemesinan milling halus atau pemotongan laser presisi tinggi pada tepi sambung.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah akar izin g (mm); mismatch vertikal h (mm); proses potong laser/milling tepi; autogenous welding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemesinan milling halus atau pemotongan laser presisi tinggi pada tepi sambung; bila celah melebihi batas, terapkan beam wobbling (Bab 4B) atau tambah kawat pengisi (Bab 4E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar laser berdiameter 0,25 mm yang melewati sambungan tumpul berjarak renggang 0,4 mm sebagian besar jatuh langsung ke bawah tanpa melebur kedua tepi pelat, memicu kegagalan fusi total. Latihan: tentukan batas celah maksimum untuk pelat 2,0 mm las autogen.</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi pemotongan plasma kasar tidak memenuhi syarat untuk LBW autogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kebutuhan presisi fixture pada Bab 6C menurut AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengelas tepi hasil potongan gunting hidrolik yang berombak dan bergerigi dengan berkas laser tanpa perataan awal.</p>

  </details>

  <details>
  <summary><h3>B. Pembersihan permukaan dari oli, oksida, dan lapisan korosi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pembersihan permukaan dari oli, oksida, dan lapisan korosi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur degreasing bebas residu (aseton/alkohol/laser cleaning) guna mencegah porositas gas dan keracunan ruang vakum EBW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan prosedur degreasing bebas residu (aseton/alkohol/laser cleaning) guna mencegah porositas gas dan keracunan ruang vakum EBW.</li>

    <li>Parameter dan konsep kunci: Degreasing ultrasonik; laser ablation cleaning; penghilangan oksida aluminium (Al₂O₃).</li>

    <li>Prosedur penerapan dan validasi: Bersihkan area minimal 20 mm di kanan-kiri alur sebelum penjepitan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Degreasing ultrasonik; laser ablation cleaning; penghilangan oksida aluminium (Al₂O₃); residu bebas silikon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan area minimal 20 mm di kanan-kiri alur sebelum penjepitan; keringkan tuntas sebelum masuk ke ruang vakum EBW agar uap air tidak merusak kualitas pompa atau menaikkan risiko arc-out.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini produksi transmisi otomotif memasang pembersih laser otomatis (laser cleaning) tepat 5 detik sebelum pengelasan EBW/LBW untuk menghapus sisa oli permesinan, menekan porositas hingga di bawah 0,5%. Latihan: buat SOP pembersihan komponen pra-las EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kimia pelarut ramah lingkungan dibahas di bidang Teknik Kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi stabilitas fokus dan kaca optik (Bab 3D) serta pompa vakum (Bab 5C). <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh area sambungan titanium dengan tangan telanjang setelah pembersihan sehingga minyak jari memicu kerapuhan oksigen.</p>

  </details>

  <details>
  <summary><h3>C. Prosedur demagnetisasi wajib sebelum Electron Beam Welding</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas prosedur demagnetisasi wajib sebelum electron beam welding secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pembelokan tak terduga lintasan berkas elektron oleh medan magnet sisa pada baja hasil pemesinan, pengangkatan magnet, atau chuck.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mencegah pembelokan tak terduga lintasan berkas elektron oleh medan magnet sisa pada baja hasil pemesinan, pengangkatan magnet, atau chuck.</li>

    <li>Parameter dan konsep kunci: Gaussmeter; ambang batas aman medan sisa (umumnya &lt; 2–5 Gauss); demagnetizer coil AC..</li>

    <li>Prosedur penerapan dan validasi: Ukur kerapatan fluks magnet tepat di sepanjang garis sambungan sebelum masuk ruang vakum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaussmeter; ambang batas aman medan sisa (umumnya &lt; 2–5 Gauss); demagnetizer coil AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur kerapatan fluks magnet tepat di sepanjang garis sambungan sebelum masuk ruang vakum; bila terbaca di atas batas aman, lewatkan komponen melalui koil degaussing hingga nilai mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros baja paduan yang terangkat oleh lifting magnet pabrik menyimpan magnet sisa 28 Gauss, membelokkan berkas EBW sejauh 1,2 mm dari garis fusi dan merusak komponen. Demagnetisasi menurunkannya ke &lt; 1,5 Gauss. Latihan: identifikasi tiga sumber magnetisasi tak sengaja di bengkel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak diperlukan untuk laser beam welding (LBW) karena foton tidak bermuatan listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat defleksi elektromagnetik pada Bab 5B sesuai AWS C7.3:2016. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pengelasan titik tack memakai arus DC besar sebelum EBW tanpa mendemagnetisasi ulang benda kerja.</p>

  </details>

  <details>
  <summary><h3>D. Perancangan fixture presisi, clamping, dan proteksi backing</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perancangan fixture presisi, clamping, dan proteksi backing secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang ragum penjepit kaku yang menahan pergeseran mikro komponen tanpa menghalangi jalur sinar laser/elektron atau pantulan gas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang ragum penjepit kaku yang menahan pergeseran mikro komponen tanpa menghalangi jalur sinar laser/elektron atau pantulan gas.</li>

    <li>Parameter dan konsep kunci: Datum referensi A-B-C; klem hidrolik/pneumatik seragam; jarak bebas sinar (clearance angle).</li>

    <li>Prosedur penerapan dan validasi: Gunakan bahan tembaga pada pelat dasar di belakang sambungan (tanpa menyentuh jalur celah langsung) untuk menyerap kelebihan energi saat penetrasi penuh dan mencegah kerusakan meja mesin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datum referensi A-B-C; klem hidrolik/pneumatik seragam; jarak bebas sinar (clearance angle); tembaga penahan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bahan tembaga pada pelat dasar di belakang sambungan (tanpa menyentuh jalur celah langsung) untuk menyerap kelebihan energi saat penetrasi penuh dan mencegah kerusakan meja mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klem penjepit berbentuk jari paralel sepanjang jalur sambungan tipis 0,8 mm berhasil menekan celah pegas dari 0,5 mm menjadi &lt; 0,05 mm di seluruh panjang 400 mm. Latihan: audit gambar fixture untuk kemungkinan pantulan sinar laser ke permukaan logam mengilap.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis defleksi klem elemen hingga berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pencapaian panjang Rayleigh (Bab 3C) sepanjang keseluruhan alur. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai material aluminium mengilap di bawah celah sambungan yang memantulkan sinar tembus balik ke komponen optik.</p>

  </details>

  <details>
  <summary><h3>E. Pelacakan alur optik (seam tracking) dan kalibrasi koordinat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pelacakan alur optik (seam tracking) dan kalibrasi koordinat secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan jalur gerak robot/CNC tepat pada sumbu sambungan sempit melalui kamera visi laser 3D atau pemindaian elektron balik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyelaraskan jalur gerak robot/CNC tepat pada sumbu sambungan sempit melalui kamera visi laser 3D atau pemindaian elektron balik.</li>

    <li>Parameter dan konsep kunci: Akurasi posisi robot (±0,1–0,3 mm) vs kebutuhan beam (±0,05 mm); sensor triangulasi laser; kalibrasi Tool Center Point (TCP)..</li>

    <li>Prosedur penerapan dan validasi: Jalankan pelacakan alur waktu nyata tepat di depan titik fokus agar pergeseran pemuaian termal dan variasi produksi massal terkompensasi otomatis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi posisi robot (±0,1–0,3 mm) vs kebutuhan beam (±0,05 mm); sensor triangulasi laser; kalibrasi Tool Center Point (TCP).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pelacakan alur waktu nyata tepat di depan titik fokus agar pergeseran pemuaian termal dan variasi produksi massal terkompensasi otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor optik koaksial pada pengelasan kaleng baja tipis melacak garis sambungan dengan toleransi ±0,03 mm pada kecepatan 6 m/min, meniadakan kegagalan akibat melesetnya jalur. Latihan: jelaskan keterbatasan akurasi absolut robot industri tanpa bantuan sensor seam tracking.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pengolahan citra digital mendalam dibahas di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menjamin kesiapan eksekusi aplikasi presisi pada Bab 7. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan program teach-pendant robot semata untuk sambungan las laser tanpa fitur koreksi posisi otomatis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Arsitektur Pengelasan Modern: Remote Laser &amp; Laser-Hybrid</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sistem pengelasan generasi baru: remote laser scanner jarak jauh untuk body-in-white serta penggabungan laser-arc hybrid untuk pelat tebal.</p>

  <details>
  <summary><h3>A. Sistem pengelasan laser jarak jauh (Remote Laser Welding / RLW)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sistem pengelasan laser jarak jauh (remote laser welding / rlw) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kepala scanner cermin galvo mengarahkan sinar melompat antar-titik las dalam hitungan milidetik dari jarak 0,5–1,2 meter.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana kepala scanner cermin galvo mengarahkan sinar melompat antar-titik las dalam hitungan milidetik dari jarak 0,5–1,2 meter.</li>

    <li>Parameter dan konsep kunci: Jarak kerja (500–1200 mm); waktu lompat (jump time &lt; 50 ms); bidang scan.</li>

    <li>Prosedur penerapan dan validasi: Terapkan RLW pada komponen bodi kendaraan dengan puluhan garis pendek (C-stitch/S-stitch) yang membutuhkan akses satu sisi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak kerja (500–1200 mm); waktu lompat (jump time &lt; 50 ms); bidang scan; integrasi robot flying-optics.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan RLW pada komponen bodi kendaraan dengan puluhan garis pendek (C-stitch/S-stitch) yang membutuhkan akses satu sisi; pastikan seluruh zona kerja tertutup rapat oleh dinding pengaman laser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan satu lini perakitan rangka pintu mobil dari las titik RSW ke sistem Remote Laser Welding memotong waktu siklus per pintu dari 48 detik menjadi 16 detik sekaligus menghemat 2,2 kg berat flensa. Latihan: bandingkan keunggulan akses satu sisi RLW terhadap RSW.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain enclosure pengaman radiasi laser Kelas 1 dibahas khusus pada Bab 12A.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan BPP rendah (Bab 3A) dan integrasi sel robotik otomatis. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sistem RLW pada komponen berjarak celah lebar (&gt; 0,3 mm) tanpa bantuan klem tekan yang rapat.</p>

  </details>

  <details>
  <summary><h3>B. Laser-on-the-Fly (flying optics) terintegrasi robot</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas laser-on-the-fly (flying optics) terintegrasi robot secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan pergerakan translasi lengan robot 6-sumbu kontinu dengan pemindaian cepat cermin galvo di udara secara serentak tanpa berhenti di tiap titik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggabungkan pergerakan translasi lengan robot 6-sumbu kontinu dengan pemindaian cepat cermin galvo di udara secara serentak tanpa berhenti di tiap titik.</li>

    <li>Parameter dan konsep kunci: Sinkronisasi kontroler robot–scanner; pengurangan waktu siklus mati (dead time); stabilitas kecepatan resultan..</li>

    <li>Prosedur penerapan dan validasi: Program lintasan robot mengalir halus melintasi panel besar sembari scanner memfokuskan dan menembakkan jahitan las di bawahnya secara kontinu.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinkronisasi kontroler robot–scanner; pengurangan waktu siklus mati (dead time); stabilitas kecepatan resultan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Program lintasan robot mengalir halus melintasi panel besar sembari scanner memfokuskan dan menembakkan jahitan las di bawahnya secara kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Integrasi laser-on-the-fly pada jok kendaraan memangkas waktu henti gerak hingga 70% dan menyelesaikan 40 sambungan pendek dalam waktu total 6 detik per rangka. Latihan: jelaskan tantangan kalibrasi ruang koordinat antara robot dan cermin galvo.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian protokol komunikasi EtherCAT waktu nyata tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep RLW pada Bab 7A sesuai perkembangan manufaktur otomotif. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jeda latensi komunikasi antara robot dan scanner sehingga lokasi jahitan bergeser saat kecepatan gerak dinaikkan.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip dasar Hybrid Laser-Arc Welding (HLAW)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas prinsip dasar hybrid laser-arc welding (hlaw) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan penetrasi dalam sinar laser dengan kemampuan isi celah (gap bridging) dan modifikasi metalurgi dari busur listrik GMAW dalam satu kolam las tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memadukan penetrasi dalam sinar laser dengan kemampuan isi celah (gap bridging) dan modifikasi metalurgi dari busur listrik GMAW dalam satu kolam las tunggal.</li>

    <li>Parameter dan konsep kunci: Jarak laser ke kawat busur (2–4 mm); posisi laser leading vs arc leading; daya laser (4–12 kW).</li>

    <li>Prosedur penerapan dan validasi: Atur jarak fokus laser tepat di depan (atau di belakang) titik busur GMAW agar energi keduanya menyatu membentuk satu kolam cair tunggal yang dalam namun lebar dan toleran terhadap celah 1–2 mm.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak laser ke kawat busur (2–4 mm); posisi laser leading vs arc leading; daya laser (4–12 kW); efisiensi sinergis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur jarak fokus laser tepat di depan (atau di belakang) titik busur GMAW agar energi keduanya menyatu membentuk satu kolam cair tunggal yang dalam namun lebar dan toleran terhadap celah 1–2 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penyambungan pelat kapal baja AH36 tebal 12 mm dengan celah potong plasma 1,2 mm, HLAW (8 kW laser + GMAW 280 A) menuntaskan sambungan satu lintasan penuh pada 1,8 m/min—3× lebih cepat dibanding GMAW murni. Latihan: identifikasi keuntungan metalurgi kawat pengisi pada HLAW.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan GMAW mandiri merujuk pada Blueprint Buku 43.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan keunggulan SAW/GMAW dengan laser penetrasi dalam menurut standar AWS C7. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik laser dan titik busur terlalu jauh (&gt; 8 mm) sehingga terbentuk dua kolam terpisah yang kehilangan manfaat sinergis.</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan dan batas toleransi celah pada Laser-Hybrid pelat tebal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas keunggulan dan batas toleransi celah pada laser-hybrid pelat tebal secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peningkatan kekuatan lelah, pengurangan distorsi panel kapal, serta penanganan ketidaksesuaian potongan plasma industri berat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi peningkatan kekuatan lelah, pengurangan distorsi panel kapal, serta penanganan ketidaksesuaian potongan plasma industri berat.</li>

    <li>Parameter dan konsep kunci: Toleransi gap hingga 1,5–2,0 mm; reduksi masukan panas 50%–70% vs arc murni; pengurangan jumlah lintasan..</li>

    <li>Prosedur penerapan dan validasi: Gunakan HLAW sebagai jembatan ekonomis untuk pelat 8–25 mm ketika pemesinan tepi presisi untuk laser murni terlalu mahal, namun pengelasan busur multi-pass terlalu lambat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi gap hingga 1,5–2,0 mm; reduksi masukan panas 50%–70% vs arc murni; pengurangan jumlah lintasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan HLAW sebagai jembatan ekonomis untuk pelat 8–25 mm ketika pemesinan tepi presisi untuk laser murni terlalu mahal, namun pengelasan busur multi-pass terlalu lambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Galangan kapal Eropa yang mengadopsi HLAW pada panel dek memangkas pekerjaan pelurusan pelat akibat distorsi (flame straightening) hingga 65%. Latihan: buat diagram perbandingan biaya persiapan tepi vs kecepatan antara LBW, HLAW, dan SAW.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan SAW multi-kawat tetap diulas penuh pada Blueprint Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis ekonomi komparatif terhadap SAW pada Buku 44 Bab 16E. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penyetelan sudut dorong obor GMAW sehingga percikan busur menghujani kaca pelindung kepala laser.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan arsitektur kepala: Fixed vs Scanner vs Hybrid vs EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan arsitektur kepala: fixed vs scanner vs hybrid vs ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan komprehensif memilih satu di antara empat arsitektur pengelasan energi tinggi berdasarkan ketebalan, celah, material, dan volume.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun panduan komprehensif memilih satu di antara empat arsitektur pengelasan energi tinggi berdasarkan ketebalan, celah, material, dan volume.</li>

    <li>Parameter dan konsep kunci: Matriks seleksi: ketebalan, toleransi celah, kecepatan, vakum, akses sisi, dan biaya modal..</li>

    <li>Prosedur penerapan dan validasi: Nilai setiap proyek baru terhadap 5 parameter kunci sebelum memilih investasi kepala las agar tidak terjadi kelebihan spesifikasi maupun kegagalan teknis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks seleksi: ketebalan, toleransi celah, kecepatan, vakum, akses sisi, dan biaya modal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai setiap proyek baru terhadap 5 parameter kunci sebelum memilih investasi kepala las agar tidak terjadi kelebihan spesifikasi maupun kegagalan teknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk casing aluminium baterai 2 mm bervolume 1 juta unit/tahun, laser fiber dengan scanner wobbling memberi keseimbangan optimal. Untuk poros turbin tebal 50 mm titanium, EBW vakum tinggi adalah satu-satunya pilihan. Latihan: klasifikasikan 4 produk rekayasa nyata ke arsitektur yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan pengembalian modal finansial penuh dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi panduan strategis bagi pembaca rekayasa manufaktur. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli sistem hibrida rumit ketika produk hanya memerlukan pengelasan konduksi sederhana berdaya rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Aplikasi Material Rekayasa: Baja, Aluminium, Titanium, dan Tembaga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi metalurgi dan parameter pengelasan energi tinggi untuk kelas logam utama mulai dari baja struktural hingga paduan reaktif kedirgantaraan.</p>

  <details>
  <summary><h3>A. Baja karbon, baja paduan rendah, dan risiko pengerasan martensit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas baja karbon, baja paduan rendah, dan risiko pengerasan martensit secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi laju pendinginan sangat cepat LBW/EBW yang mudah mendorong kekerasan zona las melampaui 350–450 HV pada baja berkadar karbon &gt; 0,15%.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi laju pendinginan sangat cepat LBW/EBW yang mudah mendorong kekerasan zona las melampaui 350–450 HV pada baja berkadar karbon &gt; 0,15%.</li>

    <li>Parameter dan konsep kunci: Karbon ekuivalen (CE); kekerasan puncak martensit; pemanasan awal (preheat) untuk baja karbon menengah.</li>

    <li>Prosedur penerapan dan validasi: Hitung CE dari sertifikat baja.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karbon ekuivalen (CE); kekerasan puncak martensit; pemanasan awal (preheat) untuk baja karbon menengah; pemilihan kawat pengisi rendah C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung CE dari sertifikat baja; bila CE &gt; 0,40% pada sambungan terkekang, terapkan preheat ringan (100–200 °C) atau pakai laser-hybrid dengan kawat pengisi rendah karbon agar keuletan terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan roda gigi baja paduan rendah 0,22% C dengan LBW autogen menghasilkan kekerasan 480 HV dan retak dingin setelah pendinginan; pemberian preheat induksi 180 °C langsung menurunkan puncak kekerasan ke ~320 HV bebas retak. Latihan: analisis risiko las autogen pada baja 4140.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian diagram CCT baja khusus merujuk pada lembar data pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan kriteria metalurgi dan retak pada AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelas baja karbon tinggi secara autogen dengan kecepatan ekstrem lalu langsung membebaninya tanpa pemeriksaan retak tunda.</p>

  </details>

  <details>
  <summary><h3>B. Pengelasan baja tahan karat (304L, 316L) dan paduan nikel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengelasan baja tahan karat (304l, 316l) dan paduan nikel secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan rasio pembekuan cepat serta stabilitas gas pelindung untuk menjaga ketahanan korosi pitting dan mencegah retak panas.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan rasio pembekuan cepat serta stabilitas gas pelindung untuk menjaga ketahanan korosi pitting dan mencegah retak panas.</li>

    <li>Parameter dan konsep kunci: Perubahan mode pembekuan A vs AF; gas Nitrogen/Argon; warna oksida permukaan.</li>

    <li>Prosedur penerapan dan validasi: Jaga perlindungan gas murni di sisi atas dan akar sambungan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan mode pembekuan A vs AF; gas Nitrogen/Argon; warna oksida permukaan; paduan Inconel 625/718.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga perlindungan gas murni di sisi atas dan akar sambungan; untuk Inconel, kendalikan masukan panas serendah mungkin untuk meminimalkan microfissuring di HAZ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen turbin Inconel 718 yang dilas EBW vakum tinggi menghasilkan zona HAZ kurang dari 0,3 mm tanpa oksidasi dan lulus uji kelelahan suhu tinggi. Latihan: jelaskan efek kecepatan las ekstrem terhadap pembentukan delta-ferit pada baja 316L.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendalian korosi kimia jangka panjang dibahas dalam buku Korosi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pemenuhan kelas kualitas B pada ISO 13919-1:2019. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gas pelindung belakang (root shielding) saat mengelas tembus pipa stainless sehingga sisi dalam mengeras teroksidasi.</p>

  </details>

  <details>
  <summary><h3>C. Aluminium (seri 5xxx/6xxx): penguapan Mg dan porositas hidrogen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas aluminium (seri 5xxx/6xxx): penguapan mg dan porositas hidrogen secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi kerentanan porositas hidrogen yang sangat tinggi, retak pembekuan (hot cracking) seri 6xxx, serta volatilitas unsur magnesium pada seri 5xxx.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi kerentanan porositas hidrogen yang sangat tinggi, retak pembekuan (hot cracking) seri 6xxx, serta volatilitas unsur magnesium pada seri 5xxx.</li>

    <li>Parameter dan konsep kunci: Batas kelarutan hidrogen cair vs padat; penguapan Mg (seri 5083/5182); kawat pengisi 4047/5356.</li>

    <li>Prosedur penerapan dan validasi: Bersihkan oksida permukaan secara tuntas sebelum pengelasan, gunakan mode osilasi sinar (wobbling) atau ring-core untuk melepaskan gelembung gas dari keyhole, dan gunakan kawat pengisi silikon/magnesium bila rawan retak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas kelarutan hidrogen cair vs padat; penguapan Mg (seri 5083/5182); kawat pengisi 4047/5356; laser ring-core/wobbling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan oksida permukaan secara tuntas sebelum pengelasan, gunakan mode osilasi sinar (wobbling) atau ring-core untuk melepaskan gelembung gas dari keyhole, dan gunakan kawat pengisi silikon/magnesium bila rawan retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada casing baterai aluminium 6061 tebal 2,5 mm, peralihan dari laser spot tunggal ke serat ring-core (ARM) memotong porositas internal dari 8% area menjadi &lt; 0,8%, memenuhi syarat kekedapan cairan. Latihan: identifikasi fungsi unsur Si dalam kawat 4047.</p>

  <h4>Batas Cakupan</h4>
  <p>Las gesek aduk (FSW) aluminium dibahas pada Blueprint Buku 47.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan teknologi beam shaping Bab 2E dan wobbling Bab 4B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelas paduan aluminium 6061 secara autogen tanpa filler sehingga hampir pasti muncul retak garis tengah sepanjang alur.</p>

  </details>

  <details>
  <summary><h3>D. Titanium dan paduan reaktif (Ti-6Al-4V) di udara vs vakum</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas titanium dan paduan reaktif (ti-6al-4v) di udara vs vakum secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kemurnian atmosfer ekstrem pada suhu di atas 400 °C guna mencegah kerapuhan akibat serapan oksigen, nitrogen, dan hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjaga kemurnian atmosfer ekstrem pada suhu di atas 400 °C guna mencegah kerapuhan akibat serapan oksigen, nitrogen, dan hidrogen.</li>

    <li>Parameter dan konsep kunci: Ambang serap gas (&gt; 400 °C); warna inspeksi oksida (perak = baik, biru/putih = tolak); keunggulan vakum mutlak EBW..</li>

    <li>Prosedur penerapan dan validasi: Wajibkan EBW vakum tinggi untuk komponen kedirgantaraan kritis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang serap gas (&gt; 400 °C); warna inspeksi oksida (perak = baik, biru/putih = tolak); keunggulan vakum mutlak EBW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan EBW vakum tinggi untuk komponen kedirgantaraan kritis; jika memakai LBW udara, pasang trailing shield argon panjang menyeluruh beserta purging internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen struktural pesawat Ti-6Al-4V tebal 20 mm yang disambung dengan EBW pada 10⁻⁵ mbar mempertahankan warna kilap perak asli dan kekuatan tarik penuh 100% setara logam dasar. Latihan: tafsirkan arti warna biru tua pada permukaan las titanium.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur medis biokompatibilitas dibahas pada literatur kesehatan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada kualifikasi kedirgantaraan Kelas A AWS C7.3:2016. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan nozel argon bulat kecil biasa untuk mengelas titanium sehingga ekor kolam cair mendingin di udara terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Pengelasan material tak sejenis (Cu-Al, baja-Ti) dan kendali intermetalik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengelasan material tak sejenis (cu-al, baja-ti) dan kendali intermetalik secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kecepatan tinggi, offset posisi berkas, dan pulsa terkendali untuk membatasi tebal lapisan intermetalik rapuh (IMC) di bawah ambang kritis (&lt; 5–10 μm).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan kecepatan tinggi, offset posisi berkas, dan pulsa terkendali untuk membatasi tebal lapisan intermetalik rapuh (IMC) di bawah ambang kritis (&lt; 5–10 μm).</li>

    <li>Parameter dan konsep kunci: Lapisan intermetalik (IMC, mis. Al₂Cu, Fe₂Al₅); offset sinar ke sisi logam tertentu; batas tebal IMC agar tetap konduktif dan kuat..</li>

    <li>Prosedur penerapan dan validasi: Geser titik fokus sinar lebih condong ke arah logam dengan titik lebur lebih tinggi atau konduktivitas lebih besar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan intermetalik (IMC, mis. Al₂Cu, Fe₂Al₅); offset sinar ke sisi logam tertentu; batas tebal IMC agar tetap konduktif dan kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser titik fokus sinar lebih condong ke arah logam dengan titik lebur lebih tinggi atau konduktivitas lebih besar; minimalkan waktu kontak cairan logam dengan menaikkan kecepatan atau memakai laser osilasi cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sambungan busbar baterai Al ke Cu menggunakan laser fiber mode osilasi kecepatan tinggi berhasil membatasi tebal lapisan intermetalik Al-Cu di kisaran 3–5 μm, menjaga resistansi listrik rendah dan lolos uji getar. Latihan: prediksi akibat bila sinar diletakkan tepat di tengah antarmuka Fe-Al.</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi bimetallic ledakan (explosion bonding) dibahas di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan membuka jalan ke aplikasi baterai EV pada Bab 10C. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpahkan energi laser berlebihan pada sambungan tembaga–aluminium yang menghasilkan lapisan intermetalik getas seperti kaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Otomatisasi Robotik, Manipulator CNC, dan Toleransi Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas sistem mekanis pemindah kepala las dan benda kerja untuk menjaga ketepatan lintasan mikron di kecepatan meter per menit.</p>

  <details>
  <summary><h3>A. Sistem CNC portal/gantry vs robot artikulasi 6-sumbu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sistem cnc portal/gantry vs robot artikulasi 6-sumbu secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi jalur absolut dan pengulangan (repeatability) antara mesin gantry kaku untuk presisi mikron dengan robot fleksibel untuk komponen 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan akurasi jalur absolut dan pengulangan (repeatability) antara mesin gantry kaku untuk presisi mikron dengan robot fleksibel untuk komponen 3D.</li>

    <li>Parameter dan konsep kunci: Akurasi gantry (±0,01–0,03 mm); repeatability robot (±0,03–0,05 mm); kekakuan getaran.</li>

    <li>Prosedur penerapan dan validasi: Pilih mesin gantry/CNC untuk sambungan presisi tinggi tanpa sensor pelacakan (mis. rotor listrik, komponen vakum).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi gantry (±0,01–0,03 mm); repeatability robot (±0,03–0,05 mm); kekakuan getaran; ruang jangkauan kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih mesin gantry/CNC untuk sambungan presisi tinggi tanpa sensor pelacakan (mis. rotor listrik, komponen vakum); pilih robot 6-sumbu yang dilengkapi sensor seam tracking untuk bodi otomotif 3D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini pembuatan motor listrik menggunakan mesin gantry meja XY kecepatan tinggi dengan akurasi ±0,015 mm untuk mengelas inti stator tipis tanpa getaran lengan. Latihan: bandingkan investasi dan fleksibilitas gantry vs robot untuk 2 lini produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis modal rangka mesin perkakas dibahas di rumpun Pemesinan CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan toleransi fit-up ketat pada Bab 6A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai robot lengan panjang tua yang mengalami backlash roda gigi untuk mengelas celah tipis 0,1 mm tanpa bantuan kamera pelacak.</p>

  </details>

  <details>
  <summary><h3>B. Desain meja putar dan pengendalian konsistensi kecepatan sudut</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas desain meja putar dan pengendalian konsistensi kecepatan sudut secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung toleransi run-out aksial dan radial pada chuck penjepit sambungan melingkar (pipa/roda gigi/sensor) agar titik fokus tidak berpindah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung toleransi run-out aksial dan radial pada chuck penjepit sambungan melingkar (pipa/roda gigi/sensor) agar titik fokus tidak berpindah.</li>

    <li>Parameter dan konsep kunci: Run-out radial/aksial (≤ 0,05 mm); kecepatan linier konstan v = π·D·ω; sinkronisasi encoder gerak dengan modulasi daya laser..</li>

    <li>Prosedur penerapan dan validasi: Kalibrasi run-out setiap pergantian fixture.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Run-out radial/aksial (≤ 0,05 mm); kecepatan linier konstan v = π·D·ω; sinkronisasi encoder gerak dengan modulasi daya laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi run-out setiap pergantian fixture; gunakan kontrol ramp-up/ramp-down daya sinkron dengan sudut putar agar zona awal dan akhir tumpang tindih (overlap) bebas lubang kawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan tutup tabung sensor baja Ø 30 mm pada 60 mm/s, penyetelan downslope daya selama sudut overlap 20° terakhir melenyapkan cacat lubang jarum penutup (keyhole exit pore). Latihan: hitung rpm untuk Ø 80 mm dengan v = 2,4 m/min.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain bantalan presisi berkecepatan ultra-tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan pengaturan depth of focus Bab 3C. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan daya laser seketika di akhir lingkaran penuh tanpa ramp-down sehingga meninggalkan kawah dalam di titik temu.</p>

  </details>

  <details>
  <summary><h3>C. Penghindaran tabrakan dan ruang isolasi optik (beam enclosure)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penghindaran tabrakan dan ruang isolasi optik (beam enclosure) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang rumah pelindung robot/CNC kedap cahaya (light-tight) sesuai standar keselamatan laser kelas 1 agar pekerja luar tidak memerlukan kacamata khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang rumah pelindung robot/CNC kedap cahaya (light-tight) sesuai standar keselamatan laser kelas 1 agar pekerja luar tidak memerlukan kacamata khusus.</li>

    <li>Parameter dan konsep kunci: Enclosure laser Kelas 1; sakelar interlock pintu pengaman; bahan penyerap sinar (anodized matte black).</li>

    <li>Prosedur penerapan dan validasi: Verifikasi seluruh celah sambungan dinding enclosure dengan uji kebocoran cahaya serta pastikan sistem interlock langsung memutus shutter laser dalam &lt; 50 ms bila pintu dibuka.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enclosure laser Kelas 1; sakelar interlock pintu pengaman; bahan penyerap sinar (anodized matte black); tirai laser khusus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi seluruh celah sambungan dinding enclosure dengan uji kebocoran cahaya serta pastikan sistem interlock langsung memutus shutter laser dalam &lt; 50 ms bila pintu dibuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sel robotik pengelasan atap mobil dikelilingi enclosure baja ganda lengkap dengan kamera pemantau tertutup, memungkinkan operator memuat komponen di luar ruang tanpa kacamata pelindung khusus. Latihan: sebutkan 3 komponen wajib pada sistem interlock keselamatan sel laser.</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan detail hukum sertifikasi ANSI Z136 / IEC 60825 diulas pada Bab 12A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan integrasi mesin Bab 9A dengan keselamatan kerja Bab 12. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang jendela kaca akrilik bening biasa pada dinding sel laser fiber 1070 nm yang tembus radiasi berbahaya langsung ke mata.</p>

  </details>

  <details>
  <summary><h3>D. Sistem pendingin chiller dual-circuit untuk resonator dan optik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas sistem pendingin chiller dual-circuit untuk resonator dan optik secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola suhu dan kemurnian air deionisasi (DI water) pada dua jalur terpisah (resonator daya vs lensa kepala optik) untuk mencegah kondensasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengelola suhu dan kemurnian air deionisasi (DI water) pada dua jalur terpisah (resonator daya vs lensa kepala optik) untuk mencegah kondensasi.</li>

    <li>Parameter dan konsep kunci: Konduktivitas air DI (&lt; 5–10 μS/cm); suhu resonator (~22 °C) vs optik (~25–28 °C); pencegahan titik embun (dew point)..</li>

    <li>Prosedur penerapan dan validasi: Atur suhu sirkuit pendingin optik sedikit di atas titik embun udara ruang kerja pabrik (terutama di iklim tropis lembap) agar embun air tidak pernah mengendap di permukaan lensa dalam.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas air DI (&lt; 5–10 μS/cm); suhu resonator (~22 °C) vs optik (~25–28 °C); pencegahan titik embun (dew point).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur suhu sirkuit pendingin optik sedikit di atas titik embun udara ruang kerja pabrik (terutama di iklim tropis lembap) agar embun air tidak pernah mengendap di permukaan lensa dalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di bengkel bersuhu 32 °C dan kelembapan 80% RH (titik embun ~28 °C), penyetelan air optik di 20 °C menimbulkan kondensasi di dalam kepala las yang meretakkan lensa saat laser ditembakkan. Menaikkan suhu optik ke 30 °C menyelesaikan masalah. Latihan: cek tabel titik embun untuk suhu 30 °C, 75% RH.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian termodinamika siklus kompresor chiller berada di disiplin Termofluida.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keawetan optik pada Bab 3D dan Bab 4A. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi tangki chiller laser fiber dengan air keran biasa yang mengandung mineral konduktif hingga merusak modul elektronik.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi pemeliharaan prediktif sel laser/EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas integrasi pemeliharaan prediktif sel laser/ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadwalkan pemantauan jam operasi serat, tekanan pompa vakum, kualitas air DI, dan kalibrasi daya berkas aktual memakai power meter.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjadwalkan pemantauan jam operasi serat, tekanan pompa vakum, kualitas air DI, dan kalibrasi daya berkas aktual memakai power meter.</li>

    <li>Parameter dan konsep kunci: Laser power meter (puck calorimeter); laju kebocoran ruang vakum (leak rate mbar·L/s); MTBF komponen utama..</li>

    <li>Prosedur penerapan dan validasi: Ukur daya aktual sinar laser langsung di bawah kepala optik setiap bulan menggunakan calorimeter portabel.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser power meter (puck calorimeter); laju kebocoran ruang vakum (leak rate mbar·L/s); MTBF komponen utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur daya aktual sinar laser langsung di bawah kepala optik setiap bulan menggunakan calorimeter portabel; bandingkan nilai terukur terhadap tampilan layar kontroler untuk menangkap penurunan daya tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan calorimeter rutin menunjukkan daya keluar turun 14% dari nilai layar akibat lensa kolimator kotor yang mulai terdegradasi. Penggantian terencana menyelamatkan lini dari cacat kurang penetrasi massal. Latihan: susun daftar periksa pemeliharaan mingguan dan bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem CMMS manajemen perawatan dibahas pada rumpun Perawatan Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mendukung kesiapan operasional industri. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu mesin gagal memotong atau menembus pelat sebelum memeriksa kesesuaian daya aktual dengan setpoint.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Industri: Otomotif, Kedirgantaraan, Baterai EV, dan Medis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan studi penerapan LBW dan EBW di empat sektor industri berteknologi tinggi yang menjadi motor utama inovasi pengelasan modern.</p>

  <details>
  <summary><h3>A. Body-in-White (BiW) dan Tailor Welded Blanks (TWB) otomotif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas body-in-white (biw) dan tailor welded blanks (twb) otomotif secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penyambungan pelat berbeda ketebalan dan kekuatan sebelum proses pencetakan press (TWB) serta penyambungan atap dan rangka pintu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan penyambungan pelat berbeda ketebalan dan kekuatan sebelum proses pencetakan press (TWB) serta penyambungan atap dan rangka pintu.</li>

    <li>Parameter dan konsep kunci: Tailor Welded Blanks (TWB); laser brazing atap mobil (CuSi₃); reduksi bobot rangka.</li>

    <li>Prosedur penerapan dan validasi: Gunakan TWB untuk menggabungkan pelat tipis di area non-kritis dan pelat tebal di zona beban tinggi dalam satu lembaran utuh yang lebih ringan namun aman saat tabrakan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tailor Welded Blanks (TWB); laser brazing atap mobil (CuSi₃); reduksi bobot rangka; kecepatan 4–8 m/min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan TWB untuk menggabungkan pelat tipis di area non-kritis dan pelat tebal di zona beban tinggi dalam satu lembaran utuh yang lebih ringan namun aman saat tabrakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan laser brazing pada sambungan atap mobil menghasilkan sambungan kedap air yang mulus tanpa memerlukan strip penutup plastik, sekaligus memangkas langkah pengerjaan di lini pengecatan. Latihan: identifikasi keuntungan TWB dibanding menumpuk pelat penguat.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif las titik RSW bodi dibahas lengkap pada Blueprint Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan remote laser welding (Bab 7A) dan optik scanner. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih celah sambung terlalu renggang pada brazing atap yang menyebabkan manik tembaga-silikon putus-putus.</p>

  </details>

  <details>
  <summary><h3>B. Kedirgantaraan, turbin jet, dan ruang bakar roket (EBW/LBW)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kedirgantaraan, turbin jet, dan ruang bakar roket (ebw/lbw) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis tuntutan keandalan ekstrem Kelas A (tanpa kegagalan diizinkan) pada komponen paduan nikel, titanium, dan aluminium-litium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis tuntutan keandalan ekstrem Kelas A (tanpa kegagalan diizinkan) pada komponen paduan nikel, titanium, dan aluminium-litium.</li>

    <li>Parameter dan konsep kunci: AWS C7.3 Class A; inspeksi NDT 100% (RT/FPI/UT); ketertelusuran penuh.</li>

    <li>Prosedur penerapan dan validasi: Terapkan kualifikasi prosedur dan operator paling ketat dengan inspeksi volumetrik menyeluruh serta dokumentasi parameter digital per komponen.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AWS C7.3 Class A; inspeksi NDT 100% (RT/FPI/UT); ketertelusuran penuh; pengelasan vakum bebas oksida.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kualifikasi prosedur dan operator paling ketat dengan inspeksi volumetrik menyeluruh serta dokumentasi parameter digital per komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompresor mesin pesawat berbahan Ti-6Al-4V disambung dengan EBW vakum tinggi menghasilkan efisiensi aerodinamika puncak tanpa beban baut pengencang yang menambah bobot turbin. Latihan: jelaskan perbedaan persyaratan Kelas A, B, dan C pada AWS C7.3:2016.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan sertifikasi kelaikudaraan FAA/EASA dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada AWS C7.3:2016 (Process Specification for Electron Beam Welding). <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan riwayat pemompaan vakum dan parameter berkas selama pengelasan komponen penerbangan.</p>

  </details>

  <details>
  <summary><h3>C. Paket baterai kendaraan listrik (EV) dan motor listrik (hairpin)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas paket baterai kendaraan listrik (ev) dan motor listrik (hairpin) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan aplikasi volume terbesar laser modern: penyegelan kaleng sel baterai aluminium, busbar Cu-Al, dan ujung kawat tembaga stator motor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan aplikasi volume terbesar laser modern: penyegelan kaleng sel baterai aluminium, busbar Cu-Al, dan ujung kawat tembaga stator motor.</li>

    <li>Parameter dan konsep kunci: Hairpin stator welding; can-to-cap sealing (3–6 m/s); busbar Cu-Al.</li>

    <li>Prosedur penerapan dan validasi: Gunakan laser single-mode atau ring-mode berkecepatan tinggi guna membatasi kenaikan suhu sel baterai di bawah batas aman (&lt; 60 °C) dan menghindari masuknya partikel tembaga ke dalam isolator.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hairpin stator welding; can-to-cap sealing (3–6 m/s); busbar Cu-Al; deteksi porositas &amp; percikan nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan laser single-mode atau ring-mode berkecepatan tinggi guna membatasi kenaikan suhu sel baterai di bawah batas aman (&lt; 60 °C) dan menghindari masuknya partikel tembaga ke dalam isolator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini pembuatan motor EV menyelesaikan 96 pasangan sambungan hairpin tembaga dalam waktu kurang dari 45 detik memakai scanner galvo dengan tingkat kegagalan di bawah 0,05%. Latihan: identifikasi alasan mengapa spatter tidak boleh terjadi di dalam kotak baterai.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan mikro baterai memakai pulsa CD dibahas pada Blueprint Buku 45 Bab 16A.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan laser hijau/biru (Bab 2C), beam shaping (Bab 2E), dan sambungan tak sejenis (Bab 8E). <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan daya terlalu tinggi pada penyegelan tutup sel baterai sehingga uap logam meledak atau membakar pembatas plastik internal.</p>

  </details>

  <details>
  <summary><h3>D. Perangkat medis, sensor industri, dan kapsulasi kedap (hermetic)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perangkat medis, sensor industri, dan kapsulasi kedap (hermetic) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas pengelasan mikro presisi tinggi berdaya rendah (&lt; 100–500 W) untuk alat pacu jantung, kateter, dan sensor tekanan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas pengelasan mikro presisi tinggi berdaya rendah (&lt; 100–500 W) untuk alat pacu jantung, kateter, dan sensor tekanan industri.</li>

    <li>Parameter dan konsep kunci: Hermetic sealing; uji kebocoran helium (≤ 10⁻⁹ mbar·L/s); paduan 316L/Ti/Nitinol.</li>

    <li>Prosedur penerapan dan validasi: Gunakan laser pulsa presisi atau mode konduksi stabil dalam selubung argon murni agar permukaan luar tetap mengilap bebas retak mikro yang dapat menampung bakteri.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hermetic sealing; uji kebocoran helium (≤ 10⁻⁹ mbar·L/s); paduan 316L/Ti/Nitinol; zona panas mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan laser pulsa presisi atau mode konduksi stabil dalam selubung argon murni agar permukaan luar tetap mengilap bebas retak mikro yang dapat menampung bakteri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyegelan casing titanium alat pacu jantung menggunakan laser fiber pulsa memastikan perlindungan total terhadap cairan tubuh selama lebih dari 10 tahun operasi dengan panas dalam tetap aman bagi sirkuit elektronik. Latihan: jelaskan fungsi uji kebocoran helium mass spectrometer.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar uji biokompatibilitas ISO 10993 berada di bidang Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan rezim konduksi (Bab 1C) untuk benda bernilai tinggi. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan benda kerja medis di lingkungan berdebu bengkel biasa yang mengontaminasi sambungan.</p>

  </details>

  <details>
  <summary><h3>E. Energi nuklir dan peralatan penelitian fisika partikel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas energi nuklir dan peralatan penelitian fisika partikel secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau penerapan EBW pelat super tebal (50–150 mm) untuk penyambungan wadah limbah nuklir tembaga/baja tahan karat serta ruang vakum akselerator.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau penerapan EBW pelat super tebal (50–150 mm) untuk penyambungan wadah limbah nuklir tembaga/baja tahan karat serta ruang vakum akselerator.</li>

    <li>Parameter dan konsep kunci: Tebal pelat ekstrem (&gt; 50 mm satu lintasan); kemurnian tinggi; pengelasan jarak jauh.</li>

    <li>Prosedur penerapan dan validasi: Gunakan sistem EBW tegangan sangat tinggi (150 kV) dengan verifikasi ultrasonik otomatis berlapis guna memastikan tidak ada cacat cold shut maupun rongga mikro.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal pelat ekstrem (&gt; 50 mm satu lintasan); kemurnian tinggi; pengelasan jarak jauh; ketahanan radiasi jangka panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sistem EBW tegangan sangat tinggi (150 kV) dengan verifikasi ultrasonik otomatis berlapis guna memastikan tidak ada cacat cold shut maupun rongga mikro.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabung kontainer tembaga murni setebal 50 mm untuk penyimpanan bahan bakar nuklir bekas disegel dalam satu putaran penuh EBW tanpa bahan pengisi guna menjamin ketahanan korosi ribuan tahun. Latihan: jelaskan mengapa metode busur biasa sulit menggantikan EBW di sini.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan radiasi bahan nuklir berada di ranah Teknik Nuklir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan melengkapi spektrum aplikasi EBW dari mikro hingga super berat. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengujian keselarasan panjang berkas sebelum menyalakan daya ratusan kilovolt pada pelat super tebal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Diagnosis dan Pencegahan Cacat Khas LBW dan EBW</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan cacat internal dan permukaan spesifik pada pengelasan sinar energi tinggi, mekanisme pembentukannya, serta cara koreksinya.</p>

  <details>
  <summary><h3>A. Porositas keyhole (root/gas porosity) akibat runtuhnya kapiler</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas porositas keyhole (root/gas porosity) akibat runtuhnya kapiler secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme terperangkapnya gelembung uap logam atau gas pelindung di ujung bawah lubang kunci saat pengelasan kecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis mekanisme terperangkapnya gelembung uap logam atau gas pelindung di ujung bawah lubang kunci saat pengelasan kecepatan tinggi.</li>

    <li>Parameter dan konsep kunci: Porositas memanjang di akar; keyhole collapse; gelembung uap seng (baja galvanis).</li>

    <li>Prosedur penerapan dan validasi: Untuk mencegah porositas: (1) bersihkan permukaan tuntas, (2) optimalkan posisi defokus dan kecepatan, (3) aktifkan wobbling atau beam shaping ring-core, dan (4) beri celah mikro 0,05–0,1 mm khusus pada baja galvanis berlapis tumpuk (lap joint).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porositas memanjang di akar; keyhole collapse; gelembung uap seng (baja galvanis); efek wobbling/ring-mode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencegah porositas: (1) bersihkan permukaan tuntas, (2) optimalkan posisi defokus dan kecepatan, (3) aktifkan wobbling atau beam shaping ring-core, dan (4) beri celah mikro 0,05–0,1 mm khusus pada baja galvanis berlapis tumpuk (lap joint).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan lap-joint baja galvanis 1,0 mm, penguapan seng (titik didih 907 °C) di bawah baja cair (1538 °C) memicu lubang ledakan di seluruh jalur. Penambahan jarak tonjolan (dimple) 0,1 mm memberi jalan keluar gas seng dan menghilangkan porositas 95%. Latihan: diagnosis porositas acak vs porositas garis akar.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ukuran dan persentase porositas izin merujuk pada ISO 13919-1:2019 (Bab 13A).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika keyhole (Bab 1A) dengan solusi beam shaping (Bab 2E). <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan dua pelat baja galvanis rapat sempurna nol celah saat lap-joint laser sehingga uap seng terjebak meledak melalui kolam cair.</p>

  </details>

  <details>
  <summary><h3>B. Retak pembekuan garis tengah (solidification/centerline cracking)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas retak pembekuan garis tengah (solidification/centerline cracking) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pengaruh bentuk kolam las sempit tinggi (rasio aspek ekstrem) dan unsur pengotor S/P atau paduan peka retak (Al 6xxx).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi pengaruh bentuk kolam las sempit tinggi (rasio aspek ekstrem) dan unsur pengotor S/P atau paduan peka retak (Al 6xxx).</li>

    <li>Parameter dan konsep kunci: Centerline cracking; tegangan susut transversal; rasio P/W ekstrem.</li>

    <li>Prosedur penerapan dan validasi: Kurangi kecepatan jalan atau sedikit perlebar titik fokus agar kolam las tidak terlalu runcing.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Centerline cracking; tegangan susut transversal; rasio P/W ekstrem; kecepatan pendinginan curam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi kecepatan jalan atau sedikit perlebar titik fokus agar kolam las tidak terlalu runcing; gunakan kawat pengisi yang memodifikasi komposisi logam las bila mengelas baja karbon tinggi atau aluminium seri 6xxx.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sambungan tumpul baja karbon dengan 0,25% C pada kecepatan 4 m/min memicu retak memanjang sepanjang pusat manik. Penurunan kecepatan ke 2,2 m/min dan sedikit pemanasan awal menuntaskan masalah. Latihan: identifikasi penyebab retak pada las autogen paduan Al 6061.</p>

  <h4>Batas Cakupan</h4>
  <p>Fraktografi mikroskop elektron (SEM) dibahas pada literatur Metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kontrol laju pendinginan pada Bab 8A dan 8C. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan jalan terus-menerus untuk mengejar target output tanpa memantau munculnya retak garis tengah.</p>

  </details>

  <details>
  <summary><h3>C. Humping (gundukan periodik) dan underfill/sagging</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas humping (gundukan periodik) dan underfill/sagging secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi ketidakstabilan aliran cairan logam akibat kecepatan ekstrem (humping) atau gaya gravitasi melebihi tegangan permukaan (sagging/drop-through).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi ketidakstabilan aliran cairan logam akibat kecepatan ekstrem (humping) atau gaya gravitasi melebihi tegangan permukaan (sagging/drop-through).</li>

    <li>Parameter dan konsep kunci: Humping bead; underfill permukaan atas; sagging sisi bawah.</li>

    <li>Prosedur penerapan dan validasi: Turunkan kecepatan jalan ke di bawah ambang kritis humping atau gunakan teknik dua sinar/ring-core guna memperpanjang kolam cair.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Humping bead; underfill permukaan atas; sagging sisi bawah; batas kecepatan kritis (&gt; 5–10 m/min).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan kecepatan jalan ke di bawah ambang kritis humping atau gunakan teknik dua sinar/ring-core guna memperpanjang kolam cair; tambahkan kawat pengisi bila terjadi underfill akibat celah fit-up.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan lembaran baja 1,5 mm pada kecepatan 11 m/min menghasilkan gundukan tetesan logam periodik (humping). Penurunan kecepatan ke 7 m/min dengan rasio daya ring 30% menghasilkan permukaan halus rata sempurna. Latihan: bedakan gejala underfill akibat celah vs penguapan logam.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi CFD dinamika gelombang permukaan cair tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter daya dan kecepatan Bab 1D dengan batas kualitas ISO 13919-1:2019. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan daya otomatis mengatasi humping padahal justru memperparah momentum semburan uap logam cair.</p>

  </details>

  <details>
  <summary><h3>D. Percikan (spatter) dan kehilangan massa logam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas percikan (spatter) dan kehilangan massa logam secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab percikan halus/kasar akibat tekanan rekoil uap berlebih, permukaan berkarat/oli, atau celah tumpukan buruk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan penyebab percikan halus/kasar akibat tekanan rekoil uap berlebih, permukaan berkarat/oli, atau celah tumpukan buruk.</li>

    <li>Parameter dan konsep kunci: Kehilangan massa logam las; kerusakan lensa pelindung; efek kosmetik permukaan.</li>

    <li>Prosedur penerapan dan validasi: Bersihkan kontaminasi oli/karat, kurangi lonjakan puncak daya awal melalui power ramping, dan terapkan laser ring-core atau wobbling untuk menenangkan mulut lubang kunci.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan massa logam las; kerusakan lensa pelindung; efek kosmetik permukaan; batas emisi partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan kontaminasi oli/karat, kurangi lonjakan puncak daya awal melalui power ramping, dan terapkan laser ring-core atau wobbling untuk menenangkan mulut lubang kunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penyambungan hairpin tembaga motor listrik, percikan bola logam kecil yang jatuh ke kawat email merusak isolasi tegangan tinggi. Transisi ke mode ring-core menurunkan percikan hingga nol dan meloloskan uji hi-pot 100%. Latihan: buat daftar periksa 4 sumber penyebab spatter.</p>

  <h4>Batas Cakupan</h4>
  <p>Kualitas udara ruang kerja terkait asap spatter dibahas pada Bab 12C.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan perawatan cover slide Bab 3D. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menebalkan layar pelindung spatter tanpa mencari penyebab dasar mengapa kolam las terus memercik.</p>

  </details>

  <details>
  <summary><h3>E. Missed joint (salah sasaran) dan kurang fusi dinding samping</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas missed joint (salah sasaran) dan kurang fusi dinding samping secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kegagalan paling berbahaya pada pengelasan sinar sangat sempit: jalur sinar meleset 0,3 mm di samping celah sambungan meski permukaan tampak mulus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mendiagnosis kegagalan paling berbahaya pada pengelasan sinar sangat sempit: jalur sinar meleset 0,3 mm di samping celah sambungan meski permukaan tampak mulus.</li>

    <li>Parameter dan konsep kunci: Beam-to-joint offset; incomplete penetration; kurang fusi dinding samping.</li>

    <li>Prosedur penerapan dan validasi: Pastikan kalibrasi TCP/sensor optik sebelum shift dimulai, verifikasi ketepatan posisi kawat/celah, dan gunakan pemindaian NDT/UT atau uji makro awal shift untuk menjamin lebur tepat di tengah sambungan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beam-to-joint offset; incomplete penetration; kurang fusi dinding samping; kesalahan TCP robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kalibrasi TCP/sensor optik sebelum shift dimulai, verifikasi ketepatan posisi kawat/celah, dan gunakan pemindaian NDT/UT atau uji makro awal shift untuk menjamin lebur tepat di tengah sambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi makro menunjukkan manik laser 4 kW mulus di permukaan tetapi menyimpang 0,6 mm ke kiri sehingga celah sambungan sebenarnya tidak melebur sama sekali. Kalibrasi ulang kamera seam tracking menyelesaikan masalah. Latihan: mengapa cacat missed joint sangat sulit dilihat dengan inspeksi visual biasa?</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor optik deteksi plasma waktu nyata dibahas pada Bab 13D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menegaskan pentingnya sistem pelacakan alur Bab 6E. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan inspeksi visual permukaan luar untuk menyimpulkan penetrasi penuh pada las laser/EBW sempit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keselamatan Kerja (K3): Radiasi Laser, Sinar-X, dan Asap Nanopartikel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bahaya unik pengelasan energi tinggi: kerusakan mata permanen akibat sinar inframerah tak tampak, radiasi sinar-X vakum, dan asap halus logam.</p>

  <details>
  <summary><h3>A. Bahaya radiasi laser Kelas 4 dan standar ANSI Z136 / IEC 60825</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas bahaya radiasi laser kelas 4 dan standar ansi z136 / iec 60825 secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa laser fiber 1070 nm sangat berbahaya bagi retina mata bahkan dari pantulan menyebar (diffuse reflection) karena tidak memicu refleks kedip alami.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa laser fiber 1070 nm sangat berbahaya bagi retina mata bahkan dari pantulan menyebar (diffuse reflection) karena tidak memicu refleks kedip alami.</li>

    <li>Parameter dan konsep kunci: Laser Kelas 4; Nominal Ocular Hazard Distance (NOHD); Laser Safety Officer (LSO).</li>

    <li>Prosedur penerapan dan validasi: Kurung seluruh sel pengelasan dalam enclosure Kelas 1 terkunci interlock.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser Kelas 4; Nominal Ocular Hazard Distance (NOHD); Laser Safety Officer (LSO); Optical Density (OD) kacamata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurung seluruh sel pengelasan dalam enclosure Kelas 1 terkunci interlock; saat pengujian/penyetelan terbuka wajib menunjuk LSO, memasang rambu bahaya, dan memakai kacamata pelindung khusus sesuai panjang gelombang dan OD terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinar laser fiber 1070 nm berdaya 4 kW memiliki NOHD puluhan meter bahkan dari pantulan tembok kasar. Kacamata las busur biasa (shade 10) tidak menjamin proteksi 1070 nm; wajib memakai kacamata bersertifikat OD 6+ khusus 1064–1080 nm. Latihan: identifikasi bahaya saat mengganti lensa di ruang terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail nilai MPE (Maximum Permissible Exposure) mengacu langsung ke IEC 60825-1 / ANSI Z136.1.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan perancangan enclosure pada Bab 9C dan standar AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kacamata pengaman polikarbonat bening biasa atau kacamata las CO₂ (10,6 μm) saat mengoperasikan laser fiber 1 μm.</p>

  </details>

  <details>
  <summary><h3>B. Keselamatan radiasi pengion sinar-X dan izin EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas keselamatan radiasi pengion sinar-x dan izin ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan protokol perlindungan pekerja dari radiasi sinar-X (Bremsstrahlung), pengujian kebocoran dinding berkala, dan pemantauan dosimeter.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan protokol perlindungan pekerja dari radiasi sinar-X (Bremsstrahlung), pengujian kebocoran dinding berkala, dan pemantauan dosimeter.</li>

    <li>Parameter dan konsep kunci: Batas dosis tahunan pekerja radiasi; survei meter Geiger/ion chamber; jendela kaca timbal.</li>

    <li>Prosedur penerapan dan validasi: Lakukan survei kebocoran radiasi menyeluruh setiap kali ada perawatan mekanis pintu/jendela atau secara tahunan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas dosis tahunan pekerja radiasi; survei meter Geiger/ion chamber; jendela kaca timbal; interlock tegangan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan survei kebocoran radiasi menyeluruh setiap kali ada perawatan mekanis pintu/jendela atau secara tahunan; pastikan tidak ada pekerja masuk atau meletakkan alat di dekat sambungan pintu saat HV aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pintu ruang vakum EBW yang segelnya aus tetap kedap cahaya namun memerlukan pemeriksaan survei meter untuk memastikan tidak ada kebocoran sinar-X sekunder di celah engsel. Latihan: buat daftar periksa kesiapan radiasi harian unit EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan izin resmi operasi perangkat radiasi merujuk otoritas tenaga atom nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan fisika Bremsstrahlung pada Bab 5E sesuai AWS C7.3:2016. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi tahunan survei meter radiasi atau menonaktifkan interlock tegangan tinggi pintu vakum.</p>

  </details>

  <details>
  <summary><h3>C. Asap pengelasan berpartikel ultra-halus (nanopartikel) dan ventilasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas asap pengelasan berpartikel ultra-halus (nanopartikel) dan ventilasi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan risiko inhalasi uap oksida logam ultra-halus (Cr(VI), Ni, Mn, Zn, Al) yang terbentuk akibat penguapan lokal suhu ekstrem laser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan risiko inhalasi uap oksida logam ultra-halus (Cr(VI), Ni, Mn, Zn, Al) yang terbentuk akibat penguapan lokal suhu ekstrem laser.</li>

    <li>Parameter dan konsep kunci: Fume extraction rate; filter HEPA H13/H14; nilai ambang batas (NAB) Cr(VI)/Ni.</li>

    <li>Prosedur penerapan dan validasi: Pasang ekstraktor asap lokal tepat di atas titik kerja dilengkapi filter berstandar tinggi dan sistem pembersih debu basah atau anti-ledak khusus saat mengelas serbuk/uap aluminium dan titanium.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fume extraction rate; filter HEPA H13/H14; nilai ambang batas (NAB) Cr(VI)/Ni; bahaya debu mudah meledak (Al/Ti).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang ekstraktor asap lokal tepat di atas titik kerja dilengkapi filter berstandar tinggi dan sistem pembersih debu basah atau anti-ledak khusus saat mengelas serbuk/uap aluminium dan titanium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran partikel di udara menunjukkan asap las laser memiliki ukuran median lebih kecil (&lt; 0,1 μm) dibanding las busur biasa sehingga lebih mudah masuk ke paru-paru bila filter HEPA tidak memadai. Latihan: jelaskan risiko kebakaran filter kering pada pemrosesan aluminium.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyakit paru kerja ditangani oleh bidang Kedokteran Kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong desain air knife dan hisap asap pada Bab 4D. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang asap pengelasan baja tahan karat atau titanium langsung ke dalam ruangan kerja bengkel tanpa penyaringan.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya listrik tegangan tinggi dan gas inert di ruang tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas bahaya listrik tegangan tinggi dan gas inert di ruang tertutup secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola bahaya tegangan puluhan kilovolt pada EBW, tegangan penggerak robot, serta risiko kekurangan oksigen (asfiksia) akibat kebocoran gas pelindung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengelola bahaya tegangan puluhan kilovolt pada EBW, tegangan penggerak robot, serta risiko kekurangan oksigen (asfiksia) akibat kebocoran gas pelindung.</li>

    <li>Parameter dan konsep kunci: Lock-Out Tag-Out (LOTO); discharge grounding rod; sensor kadar oksigen (ambang aman ≥ 19,5%).</li>

    <li>Prosedur penerapan dan validasi: Terapkan LOTO dan pentanahan manual (earthing stick) saat membuka kabinet HV mesin EBW.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lock-Out Tag-Out (LOTO); discharge grounding rod; sensor kadar oksigen (ambang aman ≥ 19,5%); bahaya ruang terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan LOTO dan pentanahan manual (earthing stick) saat membuka kabinet HV mesin EBW; pasang sensor kadar oksigen otomatis di sekitar tangki atau ruang tertutup yang memakai purging Argon/Nitrogen masif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemakaian gas Argon untuk purging bagian dalam pipa baja besar berpotensi menggeser oksigen di dasar parit. Detektor oksigen berbunyi peringatan saat kadar turun di bawah 19,5%. Latihan: susun prosedur LOTO sebelum pembersihan gun EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian desain pemutus arus gardu utama berada di disiplin Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keselamatan umum pengoperasian sel otomatis pada Bab 9. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka penutup kompartemen tegangan tinggi EBW segera setelah tombol daya mati tanpa menunggu pembuangan muatan kapasitor.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan kebakaran akibat pantulan sinar nyasar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pencegahan kebakaran akibat pantulan sinar nyasar secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi material mudah terbakar (karton, plastik, selang oli, tirai PVC) yang dapat tersulut dalam sekejap oleh sinar laser nyasar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi material mudah terbakar (karton, plastik, selang oli, tirai PVC) yang dapat tersulut dalam sekejap oleh sinar laser nyasar.</li>

    <li>Parameter dan konsep kunci: Zone clearance area laser; tirai pelindung logam tahan api; alat pemadam api ringan (APAR CO₂/ABC).</li>

    <li>Prosedur penerapan dan validasi: Jauhkan seluruh kemasan kardus, kain berminyak, dan tabung gas mudah terbakar dari lintasan pandang langsung sinar laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zone clearance area laser; tirai pelindung logam tahan api; alat pemadam api ringan (APAR CO₂/ABC); sensor api optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jauhkan seluruh kemasan kardus, kain berminyak, dan tabung gas mudah terbakar dari lintasan pandang langsung sinar laser; gunakan dinding logam atau pelindung khusus tahan laser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pantulan tak sengaja sinar laser 3 kW dari penjepit logam mengilap berhasil membakar selang udara plastik berjarak 2 meter dalam waktu 3 detik. Penggantian ke selubung baja tahan api meniadakan risiko tersebut. Latihan: audit potensi bahaya kebakaran di sekitar stasiun laser.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem proteksi pemadam otomatis gedung pabrik mengikuti kode bangunan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mendukung kepatuhan K3 pabrik secara utuh. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan kabel listrik biasa atau botol pelarut pembersih di dalam ruang enclosure sel laser selama pengelasan berlangsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Inspeksi, Standar Kualitas ISO 13919-1, dan Pemantauan Daring</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas batas toleransi cacat resmi (ISO 13919-1:2019), pengujian NDT khusus sambungan sempit, serta sensor pemantauan optik/akustik waktu nyata.</p>

  <details>
  <summary><h3>A. Tingkat kualitas B, C, dan D pada ISO 13919-1:2019</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas tingkat kualitas b, c, dan d pada iso 13919-1:2019 secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan ambang batas porositas, retak, undercut, deviasi penetrasi, dan ketidaksejajaran untuk baja, nikel, titanium, serta paduannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengklasifikasikan ambang batas porositas, retak, undercut, deviasi penetrasi, dan ketidaksejajaran untuk baja, nikel, titanium, serta paduannya.</li>

    <li>Parameter dan konsep kunci: Quality Level B (paling ketat/kritis), C (menengah), D (umum); tebal t ≥ 0,5 mm; simbol d, f, h, h_1, s, β..</li>

    <li>Prosedur penerapan dan validasi: Tentukan tingkat kualitas (B/C/D) pada kontrak sebelum produksi dimulai.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quality Level B (paling ketat/kritis), C (menengah), D (umum); tebal t ≥ 0,5 mm; simbol d, f, h, h_1, s, β.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tingkat kualitas (B/C/D) pada kontrak sebelum produksi dimulai; ukur cacat visual dan penampang makro terhadap tabel batas dimensi resmi (mis. untuk porositas tunggal maupun kelompok).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengelasan struktural kedirgantaraan/bejana kritis setebal 5 mm, Tingkat Kualitas B melarang setiap retak (nol toleransi) dan membatasi luas proyeksi porositas jauh lebih ketat daripada Tingkat D. Latihan: tafsirkan parameter simbol s, b, dan h_1 pada ISO 13919-1:2019.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek metalurgi seperti ukuran butir dan kekerasan tidak diatur dalam ISO 13919-1 dan harus dirujuk pada standar spesifikasi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan baku seluruh pemeriksaan cacat Bab 11 sesuai ISO 13919-1:2019. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan standar penerimaan las busur umum (ISO 5817) untuk menilai sambungan las sinar energi tinggi tanpa penyesuaian.</p>

  </details>

  <details>
  <summary><h3>B. Pengujian tak merusak (NDT): RT, UT/PAUT, dan Eddy Current</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengujian tak merusak (ndt): rt, ut/paut, dan eddy current secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode NDT yang paling sensitif terhadap geometri sempit dan orientasi tegak lurus cacat khas LBW/EBW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memilih metode NDT yang paling sensitif terhadap geometri sempit dan orientasi tegak lurus cacat khas LBW/EBW.</li>

    <li>Parameter dan konsep kunci: Ultrasonic Testing (UT/PAUT); Radiografi digital (DR/CT); Dye Penetrant (PT).</li>

    <li>Prosedur penerapan dan validasi: Prioritaskan UT sudut atau PAUT untuk mendeteksi lack of fusion/missed joint tegak lurus di celah sempit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ultrasonic Testing (UT/PAUT); Radiografi digital (DR/CT); Dye Penetrant (PT); Eddy Current (EC) permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan UT sudut atau PAUT untuk mendeteksi lack of fusion/missed joint tegak lurus di celah sempit; gunakan CT/RT untuk pemetaan distribusi porositas akar 3D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemindaian PAUT otomatis pada sambungan roda gigi EBW mendeteksi cacat lack of fusion sepanjang 2 mm di kedalaman 8 mm yang tidak tampak pada pemeriksaan PT permukaan maupun radiografi konvensional. Latihan: pilih metode NDT optimal untuk tabung baterai tipis vs pelat turbin 40 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengoperasian CT scan industri resolusi mikron dibahas pada literatur metrologi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menangani keterbatasan inspeksi visual yang dijelaskan pada Bab 11E. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan uji penetrant (PT) permukaan saja untuk menjamin tidak adanya porositas akar maupun missed joint internal.</p>

  </details>

  <details>
  <summary><h3>C. Uji destruktif: penampang makro, tarik melintang, dan uji fatik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas uji destruktif: penampang makro, tarik melintang, dan uji fatik secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan pemotongan sampel awal/akhir shift guna memverifikasi penetrasi penuh, rasio P/W, dan tidak adanya porositas tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Melaksanakan pemotongan sampel awal/akhir shift guna memverifikasi penetrasi penuh, rasio P/W, dan tidak adanya porositas tersembunyi.</li>

    <li>Parameter dan konsep kunci: Makro-etsa (nital/Keller); uji kupas/chisel khusus las overlap; uji tarik melintang.</li>

    <li>Prosedur penerapan dan validasi: Ambil kupon produksi representatif, potong melintang tepat di awal, tengah, dan ujung akhir las, poles dan etsa, lalu ukur lebar atas, penetrasi, undercut, dan luas pori dengan mikroskop digital.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makro-etsa (nital/Keller); uji kupas/chisel khusus las overlap; uji tarik melintang; uji kekerasan HV0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil kupon produksi representatif, potong melintang tepat di awal, tengah, dan ujung akhir las, poles dan etsa, lalu ukur lebar atas, penetrasi, undercut, dan luas pori dengan mikroskop digital.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi makro pada sampel awal shift mengungkap penurunan penetrasi dari 4,0 mm menjadi 3,2 mm akibat kotoran tipis di cover slide; pembersihan segera mengembalikan penetrasi penuh. Latihan: tentukan titik potong makro paling representatif pada sambungan melingkar.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar mesin uji tarik servo-hidrolik berada di rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi kestabilan fokus (Bab 3E) dan kualitas prosedur AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji tarik hanya sampel yang mulus tanpa memotong penampang melintang di titik mulai/berhenti yang paling rawan cacat.</p>

  </details>

  <details>
  <summary><h3>D. Pemantauan daring waktu nyata (fotodioda, OCT, dan kamera termal)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemantauan daring waktu nyata (fotodioda, oct, dan kamera termal) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sensor optik koaksial yang menangkap cahaya plasma, refleksi balik sinar, dan kedalaman keyhole secara langsung (Optical Coherence Tomography).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan sensor optik koaksial yang menangkap cahaya plasma, refleksi balik sinar, dan kedalaman keyhole secara langsung (Optical Coherence Tomography).</li>

    <li>Parameter dan konsep kunci: Sensor fotodioda (IR/UV/back-reflection); OCT (pengukuran kedalaman keyhole real-time); ambang batas OK/NOK otomatis..</li>

    <li>Prosedur penerapan dan validasi: Rekam sinyal golden curve dari kupon lulus uji.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor fotodioda (IR/UV/back-reflection); OCT (pengukuran kedalaman keyhole real-time); ambang batas OK/NOK otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam sinyal golden curve dari kupon lulus uji; atur kontroler kualitas untuk menandai komponen sebagai NOK secara instan bila sinyal plasma jatuh atau kedalaman OCT menyimpang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan sensor OCT koaksial pada pengelasan hairpin motor EV mengukur kedalaman penetrasi aktual setiap milidetik, memangkas kebutuhan pengujian destruktif acak hingga 70%. Latihan: bedakan perubahan sinyal fotodioda akibat celah lebar vs lensa kotor.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan algoritma kecerdasan buatan klasifikasi cacat dibahas di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah deteksi dini cacat missed joint Bab 11E. <strong>Sumber:</strong> ISO 13919-1:2019 (Quality levels for electron and laser-beam welds).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan sensor pemantauan optik tanpa kalibrasi ulang setelah mengganti tipe logam atau kaca pelindung baru.</p>

  </details>

  <details>
  <summary><h3>E. Kualifikasi prosedur (WPS/PQR) dan kualifikasi operator (AWS C7)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kualifikasi prosedur (wps/pqr) dan kualifikasi operator (aws c7) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun paket dokumen kualifikasi resmi menurut AWS C7.3 (EBW), AWS C7.4 (LBW), atau ISO 15614-11 untuk menjamin legalitas kualitas produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun paket dokumen kualifikasi resmi menurut AWS C7.3 (EBW), AWS C7.4 (LBW), atau ISO 15614-11 untuk menjamin legalitas kualitas produksi.</li>

    <li>Parameter dan konsep kunci: Variabel esensial (daya, kecepatan, posisi fokus, tingkat vakum, gas, material); kualifikasi operator berkala; arsip MDR..</li>

    <li>Prosedur penerapan dan validasi: Dokumentasikan seluruh parameter utama serta toleransi izinnya dalam WPS, jalankan uji kupon PQR dan pengujian mekanis/NDT lengkap, serta perbarui catatan kontinuitas operator.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel esensial (daya, kecepatan, posisi fokus, tingkat vakum, gas, material); kualifikasi operator berkala; arsip MDR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan seluruh parameter utama serta toleransi izinnya dalam WPS, jalankan uji kupon PQR dan pengujian mekanis/NDT lengkap, serta perbarui catatan kontinuitas operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kualifikasi ulang WPS dilakukan setiap kali daya laser berubah di luar toleransi (±10%) atau ketika merek/jenis lensa fokus berubah secara drastis hingga mengubah diameter fokus. Latihan: susun daftar parameter wajib pada WPS LBW dan EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi sistem mutu korporasi (AS9100/IATF 16949) dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengacu langsung pada AWS C7.3:2016 serta AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai kecepatan jalan atau posisi defokus di lapangan produksi tanpa menerbitkan revisi atau pengujian ulang PQR.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Ekonomi Investasi, Biaya per Meter, dan Studi Kelayakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi total biaya kepemilikan (TCO), titik impas investasi modal tinggi (capex) LBW/EBW, serta perbandingan ekonomi terhadap proses busur.</p>

  <details>
  <summary><h3>A. Struktur biaya modal (capex) dan operasional (opex) LBW vs EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas struktur biaya modal (capex) dan operasional (opex) lbw vs ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan anggaran awal sumber daya, manipulator, enclosure pengaman/ruang vakum, chiller, serta biaya listrik dan pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan kebutuhan anggaran awal sumber daya, manipulator, enclosure pengaman/ruang vakum, chiller, serta biaya listrik dan pemeliharaan.</li>

    <li>Parameter dan konsep kunci: Capex (resonator/gun, CNC/robot, enclosure/chamber, chiller); opex (listrik, gas, cover slide, filamen, servis)..</li>

    <li>Prosedur penerapan dan validasi: Hitung biaya per jam operasi (mesin + energi + tenaga kerja + perawatan) lalu bagi dengan kecepatan pengelasan efektif (m/jam) guna memperoleh biaya murni per meter sambungan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Capex (resonator/gun, CNC/robot, enclosure/chamber, chiller); opex (listrik, gas, cover slide, filamen, servis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya per jam operasi (mesin + energi + tenaga kerja + perawatan) lalu bagi dengan kecepatan pengelasan efektif (m/jam) guna memperoleh biaya murni per meter sambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun harga investasi laser fiber 4 kW lengkap (~Rp2–3,5 miliar) jauh di atas mesin GMAW otomatis, efisiensi dinding tinggi dan kecepatan 4×–6× lipat memangkas biaya per meter sambungan hingga 40% pada volume tinggi. Latihan: bandingkan opex utama antara LBW dan EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema pembiayaan leasing atau pajak depresiasi berada di ranah Akuntansi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan efisiensi wall-plug Bab 2B dengan kelayakan bisnis produksi. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga sumber laser saja tanpa menghitung biaya wajib enclosure pengaman Kelas 1, chiller, dan ekstraktor asap.</p>

  </details>

  <details>
  <summary><h3>B. Analisis titik impas (break-even) terhadap GMAW dan SAW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas analisis titik impas (break-even) terhadap gmaw dan saw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung volume produksi minimum per tahun yang diperlukan agar penghematan kecepatan dan perbaikan distorsi LBW/HLAW melampaui biaya modal awal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung volume produksi minimum per tahun yang diperlukan agar penghematan kecepatan dan perbaikan distorsi LBW/HLAW melampaui biaya modal awal.</li>

    <li>Parameter dan konsep kunci: Volume impas (unit/tahun atau m/tahun); penghematan pekerjaan pasca-las (straightening/grinding); payback period..</li>

    <li>Prosedur penerapan dan validasi: Masukkan penghematan sekunder: penghapusan biaya kawat/fluks, pengurangan waktu kerja pelurusan distorsi, dan penurunan beban ruang lantai pabrik dalam perhitungan titik impas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume impas (unit/tahun atau m/tahun); penghematan pekerjaan pasca-las (straightening/grinding); payback period.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan penghematan sekunder: penghapusan biaya kawat/fluks, pengurangan waktu kerja pelurusan distorsi, dan penurunan beban ruang lantai pabrik dalam perhitungan titik impas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik panel kapal yang beralih dari GMAW ke HLAW mencatat penghematan pelurusan pelat sebesar Rp450 juta/tahun selain lonjakan kecepatan 3× lipat, mempercepat payback period dari 4,5 tahun menjadi 2,1 tahun. Latihan: hitung sensitivitas payback saat utilisasi pabrik 50% vs 90%.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis NPV/IRR lintas suku bunga dibahas pada Ekonomi Teknik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan proses Bab 1E dan Bab 7D dengan strategi investasi. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengadopsi sistem laser mahal untuk bengkel job-shop bervolume rendah dan variasi komponen terlalu tinggi sehingga mesin sering menganggur.</p>

  </details>

  <details>
  <summary><h3>C. Biaya tersembunyi persiapan tepi (fit-up) dan pemeliharaan optik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas biaya tersembunyi persiapan tepi (fit-up) dan pemeliharaan optik secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi dampak kenaikan biaya pemesinan tepi presisi serta frekuensi penggantian lensa/cover slide akibat pengelolaan kualitas udara yang buruk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengkuantifikasi dampak kenaikan biaya pemesinan tepi presisi serta frekuensi penggantian lensa/cover slide akibat pengelolaan kualitas udara yang buruk.</li>

    <li>Parameter dan konsep kunci: Biaya milling/laser cutting tepi; biaya penggantian cover slide/lensa; downtime kalibrasi dan perawatan..</li>

    <li>Prosedur penerapan dan validasi: Bandingkan biaya tambahan persiapan tepi presisi terhadap penghematan logam pengisi dan waktu pengelasan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya milling/laser cutting tepi; biaya penggantian cover slide/lensa; downtime kalibrasi dan perawatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya tambahan persiapan tepi presisi terhadap penghematan logam pengisi dan waktu pengelasan; terapkan SOP air knife/enclosure bersih untuk menekan biaya suku cadang optik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan biaya perawatan optik tercapai sebesar 60% per tahun setelah pabrik memasang pengering udara terkompresi khusus untuk cross-jet sehingga cover slide tidak lagi hangus setiap shift. Latihan: estimasi selisih biaya tepi plasma vs milling untuk pelat 10 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis rantai pasok komponen semikonduktor laser.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan toleransi celah Bab 6A dan perawatan kaca pelindung Bab 3D. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan biaya pemesinan persiapan celah sempit yang terkadang melampaui biaya pengelasan itu sendiri.</p>

  </details>

  <details>
  <summary><h3>D. Optimalisasi utilisasi sumber laser lewat beam switching (time-sharing)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas optimalisasi utilisasi sumber laser lewat beam switching (time-sharing) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan pengembalian investasi dengan menghubungkan satu sumber laser mahal ke dua hingga empat sel robotik secara bergantian lewat optical switch.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meningkatkan pengembalian investasi dengan menghubungkan satu sumber laser mahal ke dua hingga empat sel robotik secara bergantian lewat optical switch.</li>

    <li>Parameter dan konsep kunci: Optical beam switch (waktu alih &lt; 50 ms); time-sharing vs power-sharing; faktor utilisasi sumber laser (&gt; 80%)..</li>

    <li>Prosedur penerapan dan validasi: Pasangkan sel A (sedang bongkar-muat benda kerja) dengan sel B (sedang mengelas) pada satu resonator fiber sehingga laser terus menghasilkan nilai tambah sepanjang shift.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical beam switch (waktu alih &lt; 50 ms); time-sharing vs power-sharing; faktor utilisasi sumber laser (&gt; 80%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan sel A (sedang bongkar-muat benda kerja) dengan sel B (sedang mengelas) pada satu resonator fiber sehingga laser terus menghasilkan nilai tambah sepanjang shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sumber laser fiber 6 kW yang melayani 2 sel robot bergantian (via fiber switch) memangkas biaya modal per stasiun sebesar 35% dan menaikkan utilisasi jam tembak laser dari 38% ke 76%. Latihan: buat sketsa diagram alir siklus time-sharing 2 stasiun.</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi kabel serat multi-jalur mengikuti batasan panjang pabrikan laser.</p>

  <h4>Keterkaitan</h4>
  <p>Memaksimalkan efisiensi investasi laser fiber pada Bab 2B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu sumber daya untuk dua sel yang waktu bongkar-muatnya sangat pendek sehingga salah satu robot terus menunggu antrean sinar.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keberlanjutan: pengurangan energi dan limbah konsumsi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas evaluasi keberlanjutan: pengurangan energi dan limbah konsumsi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai dampak lingkungan positif pengelasan sinar energi tinggi: efisiensi listrik tinggi, pengurangan logam las/gas, dan penghapusan fluks/terak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menilai dampak lingkungan positif pengelasan sinar energi tinggi: efisiensi listrik tinggi, pengurangan logam las/gas, dan penghapusan fluks/terak.</li>

    <li>Parameter dan konsep kunci: Konsumsi energi per meter (kWh/m); jejak karbon manufaktur; nol limbah terak.</li>

    <li>Prosedur penerapan dan validasi: Hitung total energi listrik per meter sambungan (daya mesin total ÷ kecepatan las efektif) untuk membandingkan kinerja lingkungan lini produksi baru terhadap metode busur lama.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi energi per meter (kWh/m); jejak karbon manufaktur; nol limbah terak; efisiensi material tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total energi listrik per meter sambungan (daya mesin total ÷ kecepatan las efektif) untuk membandingkan kinerja lingkungan lini produksi baru terhadap metode busur lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan pengelasan struktural ringan ke laser fiber berdaya tinggi memangkas konsumsi energi listrik per meter las sebesar ~55% dan menghilangkan limbah kawat serta asap logam berat secara signifikan. Latihan: susun ringkasan efisiensi hijau untuk laporan keberlanjutan pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi Life Cycle Assessment (LCA) ISO 14040 penuh berada di bidang Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan memperkuat keputusan transisi teknologi modern. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyoroti energi keluaran optik tanpa memasukkan daya chiller, ekstraktor asap, dan pompa vakum dalam perhitungan karbon.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Otomasi Cerdas, Pemrosesan Digital, dan Integrasi Pabrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas digitalisasi parameter las modern, integrasi sensor ke dalam sistem eksekusi manufaktur (MES), serta arah inovasi kecerdasan buatan.</p>

  <details>
  <summary><h3>A. Rekam jejak data parameter digital (traceability per komponen)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas rekam jejak data parameter digital (traceability per komponen) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan data daya laser/EBW, kecepatan, aliran gas, posisi fokus, tekanan vakum, dan sinyal sensor fotodioda terikat pada kode barcode/QR tiap produk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyimpan data daya laser/EBW, kecepatan, aliran gas, posisi fokus, tekanan vakum, dan sinyal sensor fotodioda terikat pada kode barcode/QR tiap produk.</li>

    <li>Parameter dan konsep kunci: Unique Part ID; stempel waktu sinkron; format data terstruktur (JSON/CSV).</li>

    <li>Prosedur penerapan dan validasi: Hubungkan sistem kontroler laser/EBW ke basis data pusat melalui protokol OPC-UA/MQTT.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unique Part ID; stempel waktu sinkron; format data terstruktur (JSON/CSV); retensi arsip audit panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan sistem kontroler laser/EBW ke basis data pusat melalui protokol OPC-UA/MQTT; tandai setiap penyimpangan langsung di nomor seri produk untuk mencegah pengiriman unit cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik modul baterai EV menyimpan paket data digital lengkap bagi setiap sel yang disegel, memungkinkan pelacakan balik akar masalah dalam hitungan detik bila terjadi penarikan produk. Latihan: tentukan 6 data wajib yang harus direkam per sambungan EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain keamanan jaringan siber enterprise dibahas pada bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penerapan monitoring daring Bab 13D ke tingkat pabrik. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan arsip data lokal di PC mesin tanpa backup terpusat sehingga riwayat mutu lenyap saat perangkat keras rusak.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi posisi &amp; daya tertutup (closed-loop adaptive control)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas koreksi posisi &amp; daya tertutup (closed-loop adaptive control) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan umpan balik optik/OCT waktu nyata untuk menggeser titik fokus Z, jalur X-Y, atau menyesuaikan daya laser saat tebal celah berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggunakan umpan balik optik/OCT waktu nyata untuk menggeser titik fokus Z, jalur X-Y, atau menyesuaikan daya laser saat tebal celah berubah.</li>

    <li>Parameter dan konsep kunci: Closed-loop feedback; latency (&lt; 1–10 ms); kontrol stabilitas kedalaman keyhole.</li>

    <li>Prosedur penerapan dan validasi: Aktifkan penyesuaian tertutup setelah model perilaku normal tervalidasi di rentang operasi aman.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop feedback; latency (&lt; 1–10 ms); kontrol stabilitas kedalaman keyhole; kompensasi pantulan awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan penyesuaian tertutup setelah model perilaku normal tervalidasi di rentang operasi aman; pasang batas alarm keras (hard limit) apabila penyimpangan fisik melampaui kapasitas koreksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan kontrol tertutup OCT pada pengelasan kaleng aluminium tipis mempertahankan kedalaman penetrasi stabil pada 1,2 ± 0,08 mm meskipun ketebalan tutup bervariasi ±0,15 mm. Latihan: evaluasi risiko over-compensation pada kontrol tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kontrol otomatis PID/MPC mendalam dibahas di cabang Kontrol &amp; Robotika.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemantauan pasif Bab 13D. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan kontrol tertutup tanpa batas atas daya yang berpotensi membakar tembus komponen tipis ketika sensor terhalang asap.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi pemodelan simulasi pra-produksi (Digital Twin)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas integrasi pemodelan simulasi pra-produksi (digital twin) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan simulasi lintasan robot bebas tabrakan, simulasi penyebaran panas, serta prediksi distorsi sebelum satu pun komponen logam dipotong.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memanfaatkan simulasi lintasan robot bebas tabrakan, simulasi penyebaran panas, serta prediksi distorsi sebelum satu pun komponen logam dipotong.</li>

    <li>Parameter dan konsep kunci: Offline Programming (OLP); prediksi distorsi termomekanis; simulasi jangkauan scanner &amp; bayangan fixture..</li>

    <li>Prosedur penerapan dan validasi: Validasi jangkauan sudut kepala las, potensi pantulan balik berbahaya, dan urutan las optimal di lingkungan virtual guna memangkas waktu komisioning lantai pabrik secara drastis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Offline Programming (OLP); prediksi distorsi termomekanis; simulasi jangkauan scanner &amp; bayangan fixture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi jangkauan sudut kepala las, potensi pantulan balik berbahaya, dan urutan las optimal di lingkungan virtual guna memangkas waktu komisioning lantai pabrik secara drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan OLP dan simulasi bayangan laser pada proyek rangka bodi mobil berhasil memotong waktu pemrograman dan uji tabrak di lantai pabrik dari 3 minggu menjadi hanya 4 hari kerja. Latihan: sebutkan 3 manfaat utama simulasi sebelum pembelian fixture.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak CAD/CAM komersial tertentu tidak mengikat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat desain fixture (Bab 6D) dan integrasi sel robot (Bab 9A). <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai sepenuhnya simulasi virtual tanpa verifikasi fisik posisi fokus aktual melalui ramp test (Bab 3E).</p>

  </details>

  <details>
  <summary><h3>D. Peran visi komputer dan klasifikasi cacat otomatis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas peran visi komputer dan klasifikasi cacat otomatis secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas pemanfaatan kamera berkecepatan tinggi dan analisis pola otomatis untuk membedakan las sehat, porositas permukaan, dan undercut secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas pemanfaatan kamera berkecepatan tinggi dan analisis pola otomatis untuk membedakan las sehat, porositas permukaan, dan undercut secara langsung.</li>

    <li>Parameter dan konsep kunci: Inspeksi visual otomatis (AOI); tingkat deteksi palsu (false call rate); ambang akurasi klasifikasi.</li>

    <li>Prosedur penerapan dan validasi: Kumpulkan citra sampel cacat nyata dalam jumlah memadai untuk memvalidasi algoritma inspeksi otomatis sebelum menonaktifkan pemeriksaan manusia manual.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi visual otomatis (AOI); tingkat deteksi palsu (false call rate); ambang akurasi klasifikasi; umpan balik lini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan citra sampel cacat nyata dalam jumlah memadai untuk memvalidasi algoritma inspeksi otomatis sebelum menonaktifkan pemeriksaan manusia manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun AOI berbasis kamera garis 3D di akhir jalur pengelasan tutup baterai memeriksa 100% permukaan segel dalam 0,4 detik per unit dengan tingkat lolos cacat kritis mendekati nol. Latihan: jelaskan perbedaan antara false positive dan false negative dalam AOI.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur pelatihan neural network mendalam berada di ranah Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi inspeksi NDT Bab 13B pada produksi massal berkecepatan ekstrem. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melatih sistem inspeksi otomatis hanya dari foto las sempurna tanpa contoh variasi warna normal baja sehingga memicu alarm palsu beruntun.</p>

  </details>

  <details>
  <summary><h3>E. Kesiapan masa depan: laser daya ultra-tinggi &amp; EBW portabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kesiapan masa depan: laser daya ultra-tinggi &amp; ebw portabel secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau perkembangan terkini laser fiber 30–100 kW untuk industri berat, laser tampak berdaya tinggi, dan konsep unit EBW vakum lokal portabel.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau perkembangan terkini laser fiber 30–100 kW untuk industri berat, laser tampak berdaya tinggi, dan konsep unit EBW vakum lokal portabel.</li>

    <li>Parameter dan konsep kunci: Laser multi-puluh kW; local-vacuum EBW (kotak vakum bergerak di atas pelat raksasa); efisiensi energi terbarukan..</li>

    <li>Prosedur penerapan dan validasi: Pantau perkembangan standar AWS C7/ISO terkini setiap beberapa tahun saat memutakhirkan peta jalan teknologi pabrik agar investasi selalu selaras dengan praktik terbaik global.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser multi-puluh kW; local-vacuum EBW (kotak vakum bergerak di atas pelat raksasa); efisiensi energi terbarukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau perkembangan standar AWS C7/ISO terkini setiap beberapa tahun saat memutakhirkan peta jalan teknologi pabrik agar investasi selalu selaras dengan praktik terbaik global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknologi local-vacuum EBW memungkinkan pengelasan pelat menara angin tebal 60 mm satu lintasan di atas pelat terbuka tanpa membangun ruang vakum raksasa seukuran gedung. Latihan: evaluasi sektor mana di Indonesia yang paling diuntungkan oleh teknologi ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Spekulasi pasar jangka panjang di luar cakupan teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi jembatan menuju studi kasus serta proyek terpadu. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda perencanaan pembaruan standar K3 saat kapasitas daya laser fasilitas meningkat drastis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Integrasi: LBW, Hybrid, dan EBW di Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan langkah diagnosis dan optimasi terpadu pada tiga kasus industri nyata lengkap dengan parameter terukur dan pelajaran kunci.</p>

  <details>
  <summary><h3>A. Studi kasus A: Penyegelan laser baterai aluminium seri 3003/6061</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas studi kasus a: penyegelan laser baterai aluminium seri 3003/6061 secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi tingkat porositas tinggi dan kebocoran mikro pada proses penyegelan tutup sel baterai EV berkecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi tingkat porositas tinggi dan kebocoran mikro pada proses penyegelan tutup sel baterai EV berkecepatan tinggi.</li>

    <li>Parameter dan konsep kunci: Material Al 1,0–1,5 mm; daya 2–3 kW ring-mode; kecepatan 300 mm/s.</li>

    <li>Prosedur penerapan dan validasi: Bersihkan tepi tutup menggunakan pembersihan laser pra-las, terapkan mode berkas core-ring (rasio daya 60:40), dan tambahkan sensor fotodioda koaksial untuk pemantauan langsung.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Material Al 1,0–1,5 mm; daya 2–3 kW ring-mode; kecepatan 300 mm/s; gas Argon/Nitrogen; uji kebocoran helium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan tepi tutup menggunakan pembersihan laser pra-las, terapkan mode berkas core-ring (rasio daya 60:40), dan tambahkan sensor fotodioda koaksial untuk pemantauan langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan dari laser fiber konvensional ke serat core-ring disertai pembersihan awal memangkas angka kebocoran pada uji helium dari 2,1% menjadi 0,04% sekaligus menghilangkan percikan di atas kutub baterai. Latihan: urutkan langkah verifikasi saat kebocoran kembali naik.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail kimia elektrolit internal baterai berada di bidang Teknik Kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2E, Bab 6B, Bab 8C, dan Bab 10C. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah daya puncak semata tanpa membersihkan oksida dan oli sehingga porositas justru bertambah parah.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus B: Pengelasan Laser-Hybrid panel baja kapal 14 mm</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas studi kasus b: pengelasan laser-hybrid panel baja kapal 14 mm secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kualitas, kecepatan, dan distorsi sambungan tumpul satu sisi baja kapal AH36 antara GMAW 4-pass dan HLAW 1-pass.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan kualitas, kecepatan, dan distorsi sambungan tumpul satu sisi baja kapal AH36 antara GMAW 4-pass dan HLAW 1-pass.</li>

    <li>Parameter dan konsep kunci: Pelat AH36 14 mm; celah plasma 1,0 mm; laser 10 kW + GMAW 300 A.</li>

    <li>Prosedur penerapan dan validasi: Pastikan jarak laser ke titik busur tetap terkunci 3 mm dengan posisi laser di depan (leading), jaga celah root tidak melampaui 1,8 mm, serta lakukan inspeksi UT 100%.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelat AH36 14 mm; celah plasma 1,0 mm; laser 10 kW + GMAW 300 A; kecepatan 1,6 m/min; uji UT &amp; Charpy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak laser ke titik busur tetap terkunci 3 mm dengan posisi laser di depan (leading), jaga celah root tidak melampaui 1,8 mm, serta lakukan inspeksi UT 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>HLAW menuntaskan sambungan 14 mm dalam 1 lintasan pada 1,6 m/min dengan distorsi sudut hanya 0,8°, dibanding 4 lintasan GMAW dengan distorsi 4,2°. Hasil uji Charpy −20 °C melampaui 65 J. Latihan: evaluasi kapan GMAW tetap lebih unggul dari HLAW.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan biro klasifikasi kapal spesifik dirujuk pada standar terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan keunggulan Bab 7C–7D dengan kontrol cacat Bab 11. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perawatan kaca pelindung akibat percikan busur GMAW sehingga penetrasi akar HLAW menurun bertahap.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus C: Sambungan roda gigi transmisi otomotif via EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas studi kasus c: sambungan roda gigi transmisi otomotif via ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang proses penyambungan cincin roda gigi baja paduan keras ke hub poros dalam ruang vakum medium dengan distorsi mendekati nol.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang proses penyambungan cincin roda gigi baja paduan keras ke hub poros dalam ruang vakum medium dengan distorsi mendekati nol.</li>

    <li>Parameter dan konsep kunci: Baja 20MnCr5 carburized; EBW 60 kV / 80 mA; vakum 10⁻² mbar.</li>

    <li>Prosedur penerapan dan validasi: Pastikan proses pembersihan oli dan demagnetisasi dilakukan sebelum masuk airlock.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja 20MnCr5 carburized; EBW 60 kV / 80 mA; vakum 10⁻² mbar; demagnetisasi wajib (&lt; 2 Gauss); uji UT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan proses pembersihan oli dan demagnetisasi dilakukan sebelum masuk airlock; terapkan pemindaian elektron balik untuk memverifikasi posisi celah, lalu jalankan las satu putaran penuh dengan ramp-down 20°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil produksi mencatat distorsi run-out roda gigi pasca-las di bawah 0,03 mm (tidak memerlukan penggerindaan ulang pasca-las) dengan siklus total 22 detik per komponen. Latihan: identifikasi penyebab retak mikro pada zona carburized.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses perlakuan panas karburasi dibahas terpisah di rumpun Metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5A–5C, Bab 6C, dan Bab 10B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan komponen baru hasil penggerindaan magnetik langsung ke ruang EBW tanpa demagnetisasi.</p>

  </details>

  <details>
  <summary><h3>D. Analisis akar masalah (RCA) penurunan penetrasi berkala</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas analisis akar masalah (rca) penurunan penetrasi berkala secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan investigasi sistematis menggunakan data log mesin, inspeksi optik, dan power meter untuk memulihkan kedalaman penetrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Melaksanakan investigasi sistematis menggunakan data log mesin, inspeksi optik, dan power meter untuk memulihkan kedalaman penetrasi.</li>

    <li>Parameter dan konsep kunci: Power meter aktual; kondisi cover slide; focal shift.</li>

    <li>Prosedur penerapan dan validasi: Jalankan langkah urut 5-Why terukur: (1) uji daya aktual dengan calorimeter, (2) periksa kebersihan cover slide &amp; cross-jet, (3) verifikasi titik fokus melalui ramp test, dan (4) cek posisi klem benda kerja.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Power meter aktual; kondisi cover slide; focal shift; arus air pendingin; posisi Z benda kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan langkah urut 5-Why terukur: (1) uji daya aktual dengan calorimeter, (2) periksa kebersihan cover slide &amp; cross-jet, (3) verifikasi titik fokus melalui ramp test, dan (4) cek posisi klem benda kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Investigasi mengungkap bahwa pergeseran penurunan penetrasi 25% tiap jam keempat disebabkan oleh filter dryer udara cross-jet yang jenuh uap air sehingga mengembun di kaca pelindung. Penggantian filter menuntaskan masalah. Latihan: susun diagram tulang ikan untuk cacat penetrasi dangkal.</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi RCA umum dibahas pada rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3D–3E, Bab 9D–9E, dan Bab 11E. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan setpoint daya laser dari 4 kW ke 5 kW di kontroler tanpa menyelidiki penurunan daya optik aktual.</p>

  </details>

  <details>
  <summary><h3>E. Perancangan standar kerja visual (OPL) operator sel laser/EBW</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perancangan standar kerja visual (opl) operator sel laser/ebw secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar panduan visual satu halaman untuk disiplin harian: pemeriksaan kaca pelindung, uji daya cepat, dan prosedur interlock darurat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun lembar panduan visual satu halaman untuk disiplin harian: pemeriksaan kaca pelindung, uji daya cepat, dan prosedur interlock darurat.</li>

    <li>Parameter dan konsep kunci: One-Point Lesson (OPL); foto lensa bersih vs hangus; checklist K3 kelas 4/sinar-X.</li>

    <li>Prosedur penerapan dan validasi: Pasang panduan visual di pintu luar enclosure setiap stasiun agar operator dapat melakukan pemeriksaan pra-shift dalam waktu kurang dari 5 menit secara konsisten.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>One-Point Lesson (OPL); foto lensa bersih vs hangus; checklist K3 kelas 4/sinar-X; batas eskalasi teknisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang panduan visual di pintu luar enclosure setiap stasiun agar operator dapat melakukan pemeriksaan pra-shift dalam waktu kurang dari 5 menit secara konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Implementasi OPL visual di lima sel laser pabrik menurunkan angka kerusakan lensa fokus hingga 75% dalam 6 bulan pertama operasi. Latihan: rancang 1 OPL pemeriksaan keamanan pintu interlock.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen pelatihan SDM berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum menyusun proyek perancangan terpadu pada Bab 17–18. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan manual optik pabrikan tebal ratusan halaman di laci tertutup tanpa ringkasan perawatan praktis di dekat mesin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Standar, Kepatuhan, dan Dokumen Rekayasa (AWS C7 &amp; ISO)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pemetaan dokumen hukum, standar pengujian, spesifikasi kualifikasi, dan audit kesiapan lingkungan agar instalasi sah secara global.</p>

  <details>
  <summary><h3>A. Peta standar utama AWS C7 (C7.1, C7.3, C7.4) dan ISO 13919-1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas peta standar utama aws c7 (c7.1, c7.3, c7.4) dan iso 13919-1 secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran masing-masing dokumen standar untuk pemilihan spesifikasi proses, praktik rekomendasi, dan tingkat keberterimaan cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan peran masing-masing dokumen standar untuk pemilihan spesifikasi proses, praktik rekomendasi, dan tingkat keberterimaan cacat.</li>

    <li>Parameter dan konsep kunci: AWS C7.1M/C7.1:2026 (praktik EBW); AWS C7.3:2016 (spesifikasi EBW); AWS C7.4/C7.4M:2017-AMD1 (spesifikasi LBW).</li>

    <li>Prosedur penerapan dan validasi: Gunakan AWS C7.3 / C7.4 sebagai acuan kontrak kualifikasi prosedur dan operator, serta ISO 13919-1:2019 sebagai panduan teknis ukuran toleransi cacat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AWS C7.1M/C7.1:2026 (praktik EBW); AWS C7.3:2016 (spesifikasi EBW); AWS C7.4/C7.4M:2017-AMD1 (spesifikasi LBW); ISO 13919-1:2019.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan AWS C7.3 / C7.4 sebagai acuan kontrak kualifikasi prosedur dan operator, serta ISO 13919-1:2019 sebagai panduan teknis ukuran toleransi cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek penyambungan katup baja tahan karat kedirgantaraan mensyaratkan kepatuhan terhadap AWS C7.3 Kelas A untuk kualifikasi prosedur EBW serta pemeriksaan radiografi menyeluruh bebas retak. Latihan: cocokkan 4 proyek berbeda dengan kode standar yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar laser medis dan militer khusus mengacu dokumen masing-masing badan pengatur.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan keterlacakan pustaka dari Bab 1 hingga Bab 16. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas penerimaan cacat dari standar las busur SMAW/GMAW ke dalam gambar kerja las laser/elektron.</p>

  </details>

  <details>
  <summary><h3>B. Kepatuhan keselamatan radiasi: ANSI Z136.1, IEC 60825, dan BAPETEN</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kepatuhan keselamatan radiasi: ansi z136.1, iec 60825, dan bapeten secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun berkas audit keselamatan kerja lengkap mencakup klasifikasi laser, penunjukan LSO, dan perizinan radiasi pengion sinar-X EBW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun berkas audit keselamatan kerja lengkap mencakup klasifikasi laser, penunjukan LSO, dan perizinan radiasi pengion sinar-X EBW.</li>

    <li>Parameter dan konsep kunci: Sertifikasi enclosure Kelas 1; dokumen evaluasi NOHD/MPE; surat penunjukan LSO.</li>

    <li>Prosedur penerapan dan validasi: Lakukan audit keselamatan bersama petugas K3 tersertifikasi sebelum menyalakan mesin untuk pertama kali (commissioning) dan perbarui inspeksi kebocoran radiasi setiap tahun.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikasi enclosure Kelas 1; dokumen evaluasi NOHD/MPE; surat penunjukan LSO; izin pemanfaatan tenaga nuklir/sinar-X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit keselamatan bersama petugas K3 tersertifikasi sebelum menyalakan mesin untuk pertama kali (commissioning) dan perbarui inspeksi kebocoran radiasi setiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit K3 pra-operasi mengidentifikasi celah 5 mm pada sambungan kabel belakang enclosure laser yang berpotensi memancarkan pantulan sinar keluar; penutupan dengan pelat logam tersegel meloloskan mesin ke tahap produksi. Latihan: susun checklist audit keselamatan pra-komisioning.</p>

  <h4>Batas Cakupan</h4>
  <p>Perizinan resmi pemerintah disesuaikan dengan yurisdiksi hukum masing-masing negara.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti rincian teknis K3 Bab 12A–12B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan sel laser terbuka tanpa memasang pembatas permanen maupun penunjukan petugas keselamatan laser resmi.</p>

  </details>

  <details>
  <summary><h3>C. Manajemen kalibrasi peralatan dan ketertelusuran metrologi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas manajemen kalibrasi peralatan dan ketertelusuran metrologi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan interval dan bukti kalibrasi tahunan untuk alat pengukur daya laser (calorimeter), Gaussmeter, pengukur vakum, dan load cell penjepit.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan interval dan bukti kalibrasi tahunan untuk alat pengukur daya laser (calorimeter), Gaussmeter, pengukur vakum, dan load cell penjepit.</li>

    <li>Parameter dan konsep kunci: Sertifikat kalibrasi terakreditasi; batas ketidakpastian ukur; label masa berlaku kalibrasi di tiap alat..</li>

    <li>Prosedur penerapan dan validasi: Buat daftar inventaris instrumen ukur kritis, tandai dengan stiker status aktif, dan lakukan kalibrasi ulang sebelum tanggal kedaluwarsa guna menjaga keabsahan audit ISO/AS9100.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat kalibrasi terakreditasi; batas ketidakpastian ukur; label masa berlaku kalibrasi di tiap alat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar inventaris instrumen ukur kritis, tandai dengan stiker status aktif, dan lakukan kalibrasi ulang sebelum tanggal kedaluwarsa guna menjaga keabsahan audit ISO/AS9100.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit eksternal klien penerbangan menolak hasil pengujian demagnetisasi karena sertifikat kalibrasi Gaussmeter telah kedaluwarsa 2 bulan. Sistem peringatan kalibrasi otomatis mencegah kejadian serupa. Latihan: tentukan interval kalibrasi untuk 4 instrumen utama LBW/EBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur ketidakpastian pengukuran metrologi penuh dibahas di rumpun Metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan data inspeksi pada Bab 13A–13E. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan power meter yang pernah terjatuh atau tidak terkalibrasi untuk memvalidasi kesehatan resonator laser.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan dokumen perubahan teknis (Engineering Change Control)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pengelolaan dokumen perubahan teknis (engineering change control) secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan perubahan parameter, merek lensa, gas pelindung, atau pemasok material agar tidak merusak kualitas tanpa persetujuan formal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan perubahan parameter, merek lensa, gas pelindung, atau pemasok material agar tidak merusak kualitas tanpa persetujuan formal.</li>

    <li>Parameter dan konsep kunci: Engineering Change Notice (ECN); penilaian dampak pada WPS/PQR; persetujuan insinyur las dan klien..</li>

    <li>Prosedur penerapan dan validasi: Setiap usulan perubahan di lantai produksi wajib melewati evaluasi apakah memengaruhi variabel esensial standar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Engineering Change Notice (ECN); penilaian dampak pada WPS/PQR; persetujuan insinyur las dan klien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap usulan perubahan di lantai produksi wajib melewati evaluasi apakah memengaruhi variabel esensial standar; jika ya, uji kupon PQR ulang sebelum diterapkan massal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Usulan pergantian gas pelindung dari Argon ke Nitrogen pada pengelasan baja tahan karat harus melewati pengujian korosi dan persetujuan ECN resmi sebelum diterapkan di lini. Latihan: buat diagram alir persetujuan ECN untuk sel LBW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata kelola dokumen sistem manajemen mutu umum berada di luar cakupan teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin pengendalian prosedur Bab 13E. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter lensa atau fokus secara diam-diam di shift malam tanpa mencatatnya dalam log perubahan.</p>

  </details>

  <details>
  <summary><h3>E. Etika teknis dan pelaporan transparan deviasi kualitas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas etika teknis dan pelaporan transparan deviasi kualitas secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menanamkan budaya pelaporan jujur saat ditemukan anomali penetrasi, retak, atau alarm radiasi demi mencegah kegagalan produk kritis di masyarakat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menanamkan budaya pelaporan jujur saat ditemukan anomali penetrasi, retak, atau alarm radiasi demi mencegah kegagalan produk kritis di masyarakat.</li>

    <li>Parameter dan konsep kunci: Register ketidakpatuhan (NCR); prosedur karantina batch (hold &amp; quarantine); investigasi objektif non-punitive..</li>

    <li>Prosedur penerapan dan validasi: Terapkan aturan henti jalur otomatis (stop-work authority) bagi operator mana pun yang melihat indikasi cacat serius atau gangguan pengaman tanpa rasa takut disalahkan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Register ketidakpatuhan (NCR); prosedur karantina batch (hold &amp; quarantine); investigasi objektif non-punitive.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan henti jalur otomatis (stop-work authority) bagi operator mana pun yang melihat indikasi cacat serius atau gangguan pengaman tanpa rasa takut disalahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan kebijakan stop-work memungkinkan operator menghentikan lini segera saat melihat warna biru pada las titanium (indikasi kebocoran udara pada gas pelindung), menyelamatkan ratusan komponen mahal sebelum dirakit. Latihan: susun prosedur respons cepat NCR 3 langkah.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek hukum gugatan produk berada di luar ruang lingkup rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai pondasi integritas menuju proyek terpadu Bab 18. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan penyimpangan sinyal fotodioda NOK agar target volume shift tercapai namun meninggalkan risiko kegagalan fatal di lapangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Terpadu: Perancangan Sistem LBW/EBW dari Konsep ke Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu pembaca merangkai seluruh prinsip fisika, optik, perangkat keras, keselamatan, ekonomi, dan standar menjadi satu rencana instalasi lengkap siap operasi.</p>

  <details>
  <summary><h3>A. Analisis kebutuhan komponen dan pemilihan proses final</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas analisis kebutuhan komponen dan pemilihan proses final secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan gambar teknik, material, ketebalan, toleransi celah, dan volume produksi tahunan ke dalam keputusan akhir antara LBW tetap, RLW, HLAW, atau EBW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerjemahkan gambar teknik, material, ketebalan, toleransi celah, dan volume produksi tahunan ke dalam keputusan akhir antara LBW tetap, RLW, HLAW, atau EBW.</li>

    <li>Parameter dan konsep kunci: Spesifikasi teknis sambungan; target waktu siklus (takt time); tingkat kualitas ISO 13919-1.</li>

    <li>Prosedur penerapan dan validasi: Gunakan matriks keputusan terbobot dari Bab 1E dan Bab 7E untuk menetapkan satu arsitektur proses paling tepat secara teknis maupun finansial.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi teknis sambungan; target waktu siklus (takt time); tingkat kualitas ISO 13919-1; anggaran indikatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks keputusan terbobot dari Bab 1E dan Bab 7E untuk menetapkan satu arsitektur proses paling tepat secara teknis maupun finansial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk casing baja tahan karat thickness 2,0 mm bervolume 150.000 unit/tahun dengan akses satu sisi dan toleransi fit-up 0,1 mm, pilihan jatuh pada laser fiber 3 kW dengan kepala wobbling di dalam sel enclosure Kelas 1. Latihan: buat kajian pemilihan proses untuk 1 komponen pilihan sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan bentuk luar struktur mekanis komponen dilakukan oleh insinyur desain produk.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1, Bab 2, Bab 7, dan Bab 8. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih teknologi berdasarkan tren pemasaran tanpa mengecek kesesuaian toleransi persiapan celah dan anggaran.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan parameter optik/berkas dan desain fixture awal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perhitungan parameter optik/berkas dan desain fixture awal secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung diameter fokus, panjang Rayleigh, kerapatan daya, serta merancang skema penjepitan presisi dan jalur pelindung gas/vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung diameter fokus, panjang Rayleigh, kerapatan daya, serta merancang skema penjepitan presisi dan jalur pelindung gas/vakum.</li>

    <li>Parameter dan konsep kunci: Rasio kolimator–pemfokus; target I_d (&gt; 10⁶ W/cm²); toleransi celah fixture.</li>

    <li>Prosedur penerapan dan validasi: Lakukan perhitungan optik lengkap (Bab 3A–3C) dan verifikasi bahwa variasi ketinggian benda kerja berada dalam batas ±0,5·Z_R.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kolimator–pemfokus; target I_d (&gt; 10⁶ W/cm²); toleransi celah fixture; skema pendinginan chiller.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan optik lengkap (Bab 3A–3C) dan verifikasi bahwa variasi ketinggian benda kerja berada dalam batas ±0,5·Z_R; lengkapi desain ruang bebas sinar di gambar fixture.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan serat 100 μm, col 150 mm, dan foc 250 mm, diperoleh d_f = 167 μm, I_d &gt; 10⁷ W/cm² pada 3 kW, dan Z_R ≈ 1,8 mm sehingga fixture wajib menjaga kerataan pelat di dalam ±0,9 mm. Latihan: hitung ulang bila diganti lensa fokus 200 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambar manufaktur detail fixture CNC diselesaikan oleh tim perancang perkakas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Bab 1A, Bab 3B–3C, dan Bab 6D secara terpadu. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panjang fokus dan toleransi tinggi komponen sehingga kedalaman penetrasi naik-turun sepanjang alur.</p>

  </details>

  <details>
  <summary><h3>C. Penyusunan rencana K3, enclosure, dan pembuangan asap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas penyusunan rencana k3, enclosure, dan pembuangan asap secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dokumen layout keselamatan ruang kerja: dinding enclosure Kelas 1 / perisai timbal, sakelar interlock, ekstraktor asap HEPA, dan protokol LSO.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun dokumen layout keselamatan ruang kerja: dinding enclosure Kelas 1 / perisai timbal, sakelar interlock, ekstraktor asap HEPA, dan protokol LSO.</li>

    <li>Parameter dan konsep kunci: Gambar tata letak keselamatan; spesifikasi filter HEPA; posisi tombol E-stop.</li>

    <li>Prosedur penerapan dan validasi: Lakukan tinjauan bahaya (HAZOP/risk assessment) untuk setiap skenario interaksi operator, pemeliharaan lensa, kebocoran gas, dan potensi pantulan sinar berbahaya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gambar tata letak keselamatan; spesifikasi filter HEPA; posisi tombol E-stop; dokumen izin radiasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan bahaya (HAZOP/risk assessment) untuk setiap skenario interaksi operator, pemeliharaan lensa, kebocoran gas, dan potensi pantulan sinar berbahaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Layout ruang mencantumkan enclosure baja tertutup rapat, jendela kaca aman khusus 1070 nm bersertifikat OD 6+, interlock pintu terhubung PLC keselamatan, serta sistem cross-jet berudara kering. Latihan: buat peta zona bahaya di sekitar sel laser baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain struktur sipil lantai dan pemadam gedung mengikuti regulasi lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan seluruh persyaratan keselamatan Bab 12 dan Bab 17B. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sel laser tepat di depan jendela kaca gedung atau koridor lalu lintas pekerja tanpa perlindungan penuh.</p>

  </details>

  <details>
  <summary><h3>D. Kualifikasi awal (FAT/SAT), ramp test, dan penerbitan WPS/PQR</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kualifikasi awal (fat/sat), ramp test, dan penerbitan wps/pqr secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan uji terima pabrik (FAT), uji terima lokasi (SAT), verifikasi fokus aktual, serta penerbitan paket kualifikasi WPS/PQR resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjalankan uji terima pabrik (FAT), uji terima lokasi (SAT), verifikasi fokus aktual, serta penerbitan paket kualifikasi WPS/PQR resmi.</li>

    <li>Parameter dan konsep kunci: Factory/Site Acceptance Test; hasil focus ramp test; foto makro &amp; hasil NDT/tarik kupon PQR.</li>

    <li>Prosedur penerapan dan validasi: Uji daya aktual dengan calorimeter, kunci fokus optimal lewat ramp test, las kupon uji pada kecepatan target penuh, dan selesaikan uji laboratorium untuk menerbitkan WPS sah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Factory/Site Acceptance Test; hasil focus ramp test; foto makro &amp; hasil NDT/tarik kupon PQR; dokumen WPS final.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji daya aktual dengan calorimeter, kunci fokus optimal lewat ramp test, las kupon uji pada kecepatan target penuh, dan selesaikan uji laboratorium untuk menerbitkan WPS sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji SAT berhasil mencapai penetrasi 2,8 mm stabil pada 3 kW / 4 m/min, lolos uji tarik putus di logam dasar, serta memenuhi batas porositas Tingkat B ISO 13919-1:2019. Latihan: susun daftar kriteria lulus SAT untuk sel LBW baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Klausul denda keterlambatan kontrak vendor berada di luar cakupan teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3E, Bab 13A–13E, dan AWS C7.4/C7.4M:2017-AMD1. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui pembayaran akhir dan serah terima mesin sebelum pengujian kualifikasi kupon nyata berhasil lulus.</p>

  </details>

  <details>
  <summary><h3>E. Audit release gate, pelatihan operator, dan rilis produksi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas audit release gate, pelatihan operator, dan rilis produksi secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup tahap pembangunan dengan pengujian kecepatan penuh (run-at-rate), sertifikasi operator, pemasangan OPL, dan pengaktifan data logging.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menutup tahap pembangunan dengan pengujian kecepatan penuh (run-at-rate), sertifikasi operator, pemasangan OPL, dan pengaktifan data logging.</li>

    <li>Parameter dan konsep kunci: Release gate produksi; sertifikat operator; OPL terpasang di stasiun.</li>

    <li>Prosedur penerapan dan validasi: Pastikan seluruh item kritis terpenuhi: (1) WPS/PQR terbit, (2) sensor pemantau OK/NOK aktif, (3) sistem keselamatan lolos uji interlock, dan (4) operator terlatih.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Release gate produksi; sertifikat operator; OPL terpasang di stasiun; koneksi arsip data digital aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh item kritis terpenuhi: (1) WPS/PQR terbit, (2) sensor pemantau OK/NOK aktif, (3) sistem keselamatan lolos uji interlock, dan (4) operator terlatih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji run-at-rate 300 unit berturut-turut mencatat first-pass yield 99,4% dengan zero incident K3, sehingga lini secara resmi dilepas menuju produksi komersial penuh. Latihan: buat checklist release gate 1 halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelolaan logistik pengiriman produk akhir dibahas pada Manajemen Operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup integrasi pelaksanaan Bab 18A–18D sebelum evaluasi berkelanjutan pada Bab 18F. <strong>Sumber:</strong> AWS C7.4/C7.4M:2017-AMD1 (Laser Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan produksi komersial dengan sistem pencatatan data atau sensor optik masih dalam kondisi belum terkalibrasi.</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi kinerja 90 hari dan perbaikan berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas evaluasi kinerja 90 hari dan perbaikan berkelanjutan secara operasional untuk mendukung desain, pengoperasian, dan penjaminan mutu las laser serta sinar-elektron.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan data aktual biaya per meter, umur pakai optik, tingkat cacat, dan OEE setelah 3 bulan operasi untuk menyempurnakan standar perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengumpulkan data aktual biaya per meter, umur pakai optik, tingkat cacat, dan OEE setelah 3 bulan operasi untuk menyempurnakan standar perusahaan.</li>

    <li>Parameter dan konsep kunci: Biaya aktual vs anggaran; tren OEE dan FPY; umur rata-rata cover slide/filamen.</li>

    <li>Prosedur penerapan dan validasi: Bandingkan metrik lapangan aktual terhadap asumsi awal kelayakan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya aktual vs anggaran; tren OEE dan FPY; umur rata-rata cover slide/filamen; laporan lessons learned.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan metrik lapangan aktual terhadap asumsi awal kelayakan; lakukan penyesuaian interval perawatan preventif dan perbarui katalog parameter standar untuk proyek berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi 90 hari menunjukkan efisiensi biaya per meter tercapai 8% lebih baik dari prediksi awal berkat optimalisasi udara kering cross-jet yang memperpanjang umur kaca pelindung dua kali lipat. Latihan: susun ringkasan eksekutif hasil evaluasi 90 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit keuangan tahunan perusahaan berada di luar cakupan rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 46 sesuai standar AWS C7.3:2016, AWS C7.4/C7.4M:2017-AMD1, dan ISO 13919-1:2019. <strong>Sumber:</strong> AWS C7.3:2016 &amp; AWS C7.1M/C7.1:2026 (Electron Beam Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan evaluasi data 90 hari pertama sehingga potensi penghematan biaya suku cadang optik dan peningkatan kecepatan produksi terabaikan.</p>

  </details>

</details>
