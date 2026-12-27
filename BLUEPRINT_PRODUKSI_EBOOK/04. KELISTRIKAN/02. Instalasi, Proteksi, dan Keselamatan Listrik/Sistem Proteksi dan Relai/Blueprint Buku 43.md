<h1>Rele Buchholz: Proteksi Transformator dari Gas</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 02. Instalasi, Proteksi, dan Keselamatan Listrik · Rumpun Sistem Proteksi dan Relai · Buku 43 (<code>Blueprint Buku 43.md</code>).</p>

<p><strong>Tujuan Buku:</strong> Menyediakan cetak biru struktur buku teknis yang komprehensif dan berbasis standar internasional untuk memahami prinsip kerja mekanis-hidraulik, tata letak pipa, analisis gas terlarut (DGA), pengujian komisioning, troubleshooting, dan koordinasi rele Buchholz (ANSI 63B/96) pada transformator daya berendam minyak.</p>

<p><strong>Audiens &amp; Prasyarat:</strong> Mahasiswa teknik elektro, operator gardu induk, teknisi pemeliharaan transformator, dan insinyur proteksi yang memahami dasar kerja transformator tenaga dan sistem kendali arus searah (DC) gardu induk.</p>

<p><strong>Batas Cakupan:</strong> Buchholz relay (gas dari fault internal); alarm dan trip; akumulasi gas; instalasi di antara tank dan conservator. TIDAK membahas suhu relay (dibahas di bidang 04 KELISTRIKAN, rumpun Sistem Proteksi dan Relai).</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
  <li>EN 50216-2:2002 &amp; EN 50216-3:2002, <em>Power transformer and reactor fittings — Gas and oil actuated relay &amp; protective relay for hermetically sealed transformers</em>.</li>
  <li>IEC 60076-22-1:2019, IEC 60076-18:2012, IEC 60076-7:2018, &amp; IEC 60076-1, <em>Power transformers — Protective devices, frequency response, loading guide, and general requirements</em>.</li>
  <li>IEC 60214-1:2014, <em>Tap-changers — Performance requirements and test methods</em>.</li>
  <li>IEC 60255-187-1:2021, IEC 60255-26:2013, &amp; IEC 60255-27:2013, <em>Measuring relays — Differential requirements, EMC, and product safety</em>.</li>
  <li>IEEE Std C37.91-2021, <em>IEEE Guide for Protecting Power Transformers</em>.</li>
  <li>IEEE Std C37.102-2006 &amp; IEEE Std C37.109-2006, <em>IEEE Guides for AC Generator and Shunt Reactor Protection</em>.</li>
  <li>IEEE Std C37.111-2013, <em>Common Format for Transient Data Exchange (COMTRADE) for Power Systems</em>.</li>
  <li>IEEE Std C57.104-2019, <em>IEEE Guide for the Interpretation of Gases Generated in Mineral Oil-Immersed Transformers</em>.</li>
  <li>IEEE Std C57.149-2012, <em>IEEE Guide for the Application and Interpretation of Frequency Response Analysis</em>.</li>
  <li>IEEE Std C57.152-2013, <em>IEEE Guide for Diagnostic Field Testing of Fluid-Filled Power Transformers, Regulators, and Reactors</em>.</li>
  <li>IEEE Std C57.155-2014, <em>IEEE Guide for Interpretation of Gases Generated in Natural Ester and Synthetic Ester-Immersed Transformers</em>.</li>
  <li>IEC 60599:2022, <em>Mineral oil-filled electrical equipment in service — Guidance on the interpretation of dissolved and free gases analysis</em>.</li>
  <li>IEC 60567:2023 &amp; ASTM D3612, <em>Oil-filled electrical equipment — Sampling of gases and analysis of free and dissolved gases</em>.</li>
  <li>NFPA 850, <em>Recommended Practice for Fire Protection for Electric Generating Plants and High Voltage Direct Current Converter Stations</em>.</li>
  <li>PUIL 2020 (Persyaratan Umum Instalasi Listrik) &amp; K3 Ruang Terbatas Indonesia.</li>
  <li>CIGRE Technical Brochure 771 (2019) &amp; Technical Brochure 342 (2008).</li>
  <li>EMB Elektromotoren und Gerätebau Barleben, <em>Catalogue Buchholz Relay</em> (https://www.emb-online.net/fileadmin/Downloads/nach_Themen/Kataloge/Buchholzrelais/Catalogue_Buchholz_Relay_EN.pdf).</li>
  <li>Jurnal Polinema IJFTE, analisis DGA transformator (https://jurnal.polinema.ac.id/index.php/IJFTE/article/download/3215/3071/15730).</li>
</ul>

<h2>Daftar Bab Buku 43</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Proteksi Gas pada Transformator Daya Berendam Minyak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan alasan transformator berendam minyak menghasilkan gas saat gangguan internal dan peran historis serta fungsional rele Buchholz sebagai proteksi primer berbasis aliran dan akumulasi gas.</p>
  <details>
  <summary><h3>A. Mekanisme Pembentukan Gas dari Dekomposisi Minyak Isolasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana busur listrik dan pemanasan lokal menguraikan molekul hidrokarbon minyak transformator menjadi gas mudah terbakar dan non-terbakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minyak transformator mineral terdiri atas senyawa hidrokarbon rantai parafinik, naftenik, dan aromatik yang terurai ketika mengalami stres termal atau elektrik. (Sumber: IEEE Std C57.104-2019, Klausul 4)</li>
    <li>Gangguan berenergi rendah seperti partial discharge menghasilkan dominan hidrogen (H₂) dan metana (CH₄), sedangkan busur listrik berenergi tinggi menghasilkan asetilena (C₂H₂). (Sumber: IEC 60599:2022)</li>
    <li>Pada transformator tenaga tertutup, gas hasil dekomposisi naik menuju tangki konservator melalui pipa penghubung dan tertangkap oleh ruang pengumpul rele Buchholz. (Sumber: EN 50216-2:2002 / IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DGA = Dissolved Gas Analysis; H₂ = hidrogen; CH₄ = metana; C₂H₆ = etana; C₂H₄ = etilena; C₂H₂ = asetilena; CO/CO₂ = karbon monoksida/dioksida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan tingkat keparahan termal/elektrik (naik): PD → H₂ dominan (~100–300 °C) → pemanasan sedang menghasilkan CH₄ dan C₂H₆ (~300–500 °C) → panas tinggi menghasilkan C₂H₄ (> 500 °C) → busur listrik menghasilkan C₂H₂ (> 700 °C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 150/20 kV, 60 MVA memiliki suhu hotspot lokal 620 °C pada sambungan tap changer sehingga kadar C₂H₄ melonjak dari 18 ppm menjadi 145 ppm dalam 30 hari sementara C₂H₂ tetap di bawah 2 ppm. Ini mengindikasikan gangguan termal berat belum menjadi busur listrik. Latihan: Identifikasi jenis gangguan dominan apabila sampel gas menunjukkan lonjakan H₂ sebesar 400 ppm dan C₂H₂ sebesar 85 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguraikan pembentukan gas pada minyak mineral dan ester; tidak membahas deteksi gas pada transformator tipe kering (dry-type).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman fisis kerja pelampung alarm dan flap trip pada Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua gelembung gas yang terkumpul di rele Buchholz pasti berasal dari busur listrik, padahal udara terjebak saat pengisian minyak juga dapat memicu alarm.</p>
  </details>
  <details>
  <summary><h3>B. Peran Rele Buchholz dalam Hierarki Proteksi Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi rele Buchholz (ANSI 63B / 96) dibandingkan proteksi diferensial (87T), REF (64REF), dan rele suhu minyak/belitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz mendeteksi gangguan internal transformator yang belum cukup besar arus gangguannya untuk memicu rele diferensial (87T), seperti hubung singkat antar-lilitan awal atau pemanasan inti besi. (Sumber: IEEE Std C37.91-2021, Klausul 5.4)</li>
    <li>Karena bersifat non-elektrik (mekanis-hidraulik), rele Buchholz tetap dapat bekerja secara andal meskipun terjadi kegagalan rasio CT atau saturasi inti CT. (Sumber: EN 50216-2:2002)</li>
    <li>Sebaliknya, rele Buchholz tidak mampu mendeteksi gangguan eksternal di bushing sisi luar maupun gangguan di luar tangki utama. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ANSI 63 / 96 = kode fungsi proteksi gas/tekanan aliran minyak transformator; 87T = diferensial transformator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi komplementer: gangguan insipien/lambat → alarm Buchholz; gangguan hubung singkat internal berenergi besar → trip cepat Buchholz (surge) paralel dengan 87T; gangguan suhu beban → ditangani rele termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hubung singkat 1 lilitan pada belitan primer 150 kV (total 800 lilitan) menghasilkan arus sirkulasi lilitan tinggi namun arus terminal luar hanya naik sekitar 1,2%, jauh di bawah ambang pickup 87T sebesar 25%. Dekomposisi minyak menghasilkan 300 cm³ gas dalam 2 menit dan memicu alarm Buchholz jauh sebelum belitan terbakar total. Latihan: Mengapa rele Buchholz tetap wajib dipasang berdampingan dengan rele diferensial 87T?</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas prinsip kerja rele suhu minyak (OTI) maupun suhu belitan (WTI) karena dibahas pada buku terpisah di rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peran Buchholz dengan kebutuhan desain tangki konservator pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rele Buchholz mampu melindungi transformator dari hubung singkat busbar sekunder 20 kV atau flashover bushing luar.</p>
  </details>
  <details>
  <summary><h3>C. Prasyarat Konstruksi Transformator untuk Penerapan Rele Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tipe transformator yang dapat dan tidak dapat dipasangi rele Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz wajib dipasang pada transformator berendam minyak yang dilengkapi tangki konservator terbuka atau bermembran (breathing/conservator tank). (Sumber: IEC 60076-22-1:2019, Klausul 4)</li>
    <li>Transformator jenis sealed tank (hermetically sealed tanpa konservator) tidak menggunakan rele Buchholz melainkan rele tekanan mendadak (Sudden Pressure Relay / SPR) atau katup pelepas tekanan (PRV). (Sumber: IEEE Std C37.91-2021, Klausul 5.4.2)</li>
    <li>Posisi pipa penghubung antara tangki utama dan konservator wajib memiliki kemiringan menanjak agar gelembung gas terdorong alami menuju ruang Buchholz. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konservator = tangki ekspansi minyak di atas tangki utama; PRV = Pressure Relief Valve; SPR = Sudden Pressure Relay.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kelayakan: Ada pipa tunggal konservator + ekspansi minyak melalui udara/karet kantung → pasang Buchholz; tanpa konservator (bantalan nitrogen/hermetik penuh) → gunakan SPR/DGPT2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator distribusi 20 kV/400 V berkapasitas 1.000 kVA bertipe hermetically sealed dilengkapi DGPT2 (gas, tekanan, dan suhu terpadu) dan tidak memiliki tangki konservator maupun pipa miring sehingga secara fisik tidak dapat dipasangi rele Buchholz standar. Latihan: Sebutkan 2 alasan mengapa transformator tenaga 60 MVA PLN umumnya memakai konservator bermembran dan rele Buchholz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi mekanik internal PRV atau rele tekanan tangki DGPT2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat tata letak mekanis untuk pemasangan pipa di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasang rele Buchholz pada tangki transformator hermetis atau membiarkan ruang di bawah tutup tangki memiliki kantung gas mati (dead pocket).</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Jenis Gangguan yang Memicu Alarm vs Trip Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan karakteristik gangguan lambat penghasil akumulasi gas dari gangguan berat penghasil gelombang lonjakan minyak (oil surge).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (Alarm) aktif ketika volume gas terkumpul mencapai ambang pengamatan (umumnya 200–300 cm³) atau saat permukaan minyak turun perlahan hingga pelampung atas miring. (Sumber: EN 50216-2:2002)</li>
    <li>Tahap 2 (Trip) aktif apabila lonjakan aliran minyak mendadak dari tangki utama ke konservator melampaui kecepatan batas (biasanya 0,65–1,5 m/s atau 1,0–2,0 m/s sesuai ukuran pipa). (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Waktu operasi mekanis Tahap 2 saat terjadi busur internal besar dapat mencapai 50–100 ms untuk membenturkan flap dan menutup kontak trip. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v_surge = kecepatan aliran lonjakan minyak pemicu flap trip (m/s); V_gas,alarm = volume gas pemicu kontak alarm (cm³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi respons: (1) Gas terakumulasi perlahan tanpa lonjakan → Alarm (tindak lanjut uji gas & DGA); (2) Gelombang minyak v_oil ≥ v_surge → Trip instan; (3) Kebocoran minyak lambat hingga di bawah batas bawah → Alarm lalu Trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah rele Buchholz tipe ukuran nominal DN 80 memiliki setelan alarm V_gas,alarm = 250 cm³ dan setelan surge v_surge = 1,0 m/s ±15%. Gangguan korona internal menghasilkan 15 cm³ gas/hari sehingga alarm berbunyi pada hari ke-17 tanpa trip. Latihan: Jika gangguan hubung singkat antar-fasa di dalam tangki membangkitkan aliran 2,4 m/s, kontak mana yang segera aktif dan apa risikonya jika kontak tersebut disambung ke alarm saja?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diferensiasi respons Tahap 1 dan Tahap 2 secara umum; kalibrasi aliran pipa dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori dekomposisi minyak Subbab 1A ke mekanisme dua pelampung Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pemadaman darurat setelah alarm Buchholz muncul berulang kali tanpa mengambil sampel gas dan menguji mudah terbakarnya gas.</p>
  </details>
  <details>
  <summary><h3>E. Standar Internasional dan Regulasi Acuan Rele Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum standar teknis utama yang mengatur dimensi, pengujian aliran, dan keselamatan instalasi rele Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar Eropa EN 50216-2 menetapkan spesifikasi desain, dimensi flensa (DN 25, DN 50, DN 80), kinerja hidraulik, dan pengujian rutin rele Buchholz. (Sumber: EN 50216-2:2002)</li>
    <li>IEC 60076-22-1 mengadopsi persyaratan aksesori dan perangkat proteksi transformator daya termasuk kategori aliran minyak dan derajat proteksi enklosur IP65. (Sumber: IEC 60076-22-1:2019)</li>
    <li>IEEE Std C37.91 memberikan panduan aplikasi sistem proteksi transformator serta koordinasi antara rele Buchholz, diferensial, dan perangkat proteksi tekanan. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DN = Diameter Nominal pipa penghubung (mm); IP65 = tingkat perlindungan terhadap debu dan semprotan air.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan ukuran DN standar EN 50216-2 tipikal: trafo daya hingga ~10 MVA memakai DN 25; ~10–40 MVA memakai DN 50; di atas ~40 MVA memakai DN 80.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator interbus 500/150 kV, 500 MVA menggunakan pipa konservator berflensa DN 80 dengan rele Buchholz sesuai EN 50216-2 dan IP65 untuk menghadapi hujan tropis luar ruangan. Latihan: Mengapa rele Buchholz yang terpasang pada gardu induk terbuka wajib memenuhi minimum IP65 dan ketahanan korosi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengujian dielektrik tegangan tinggi transformator secara keseluruhan (IEC 60076-3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan normatif bagi seluruh bab mekanika, pengujian, dan pemeliharaan Buku 43.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti unit Buchholz rusak dengan ukuran DN lebih kecil memakai reducer tanpa mengevaluasi perubahan kecepatan aliran v_surge.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi Internal dan Prinsip Kerja Mekanis Rele Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen utama di dalam rumah aluminium cor rele Buchholz: pelampung atas (alarm), pelampung/baffle bawah (trip), kontak reed magnetik vs merkuri, dan katup uji.</p>
  <details>
  <summary><h3>A. Arsitektur Ruang Gas, Pelampung Atas, dan Mekanisme Alarm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan geometri ruang atas rele tempat gas terperangkap dan gaya apung yang memicu kontak alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian atas rumah rele berbentuk ruang tertutup kedap gas tempat gelembung yang naik melalui pipa terkumpul dan perlahan menekan permukaan minyak ke bawah. (Sumber: EN 50216-2:2002)</li>
    <li>Saat permukaan minyak turun melewati pelampung atas (upper float), gaya apung berkurang sehingga pelampung turun mengikuti gravitasi dan menggerakkan magnet permanen di dekat sakelar reed. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Jendela kaca pengamatan (inspection glass) bergradasi volume di sisi samping memungkinkan operator memperkirakan volume gas terkumpul dalam cm³ serta warna gas. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_b = gaya apung = ρ_oil · g · V_disp (N); V_disp = volume minyak yang dipindahkan pelampung (m³); ρ_oil = massa jenis minyak (~870–895 kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat volume gas V_gas ≥ V_gas,alarm (misal 250 cm³), tinggi permukaan minyak turun Δh hingga torsi berat pelampung melampaui torsi apung dan menutup kontak alarm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada minyak bermassa jenis ρ_oil = 880 kg/m³ dan volume pelampung atas V_disp = 0,00025 m³ (250 cm³), gaya apung penuh mencapai 880 × 9,81 × 0,00025 = 2,16 N. Ketika 250 cm³ gas mengisi ruang atas, tinggi minyak turun menyingkap separuh pelampung sehingga gaya apung turun di bawah berat pelampung dan kontak alarm menutup. Latihan: Apa akibat apabila pelampung atas bocor dan terisi minyak transformator?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan desain cetakan pengecoran aluminium bodi rele.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme Tahap 1 sebelum beralih ke flap lonjakan minyak Tahap 2 pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan pelampung atau mengisi minyak terlalu tinggi melalui katup ventilasi atas sehingga gas uji belum keluar sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Flap/Baffle Bawah dan Respons Lonjakan Minyak (Oil Surge)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan interaksi gaya drag hidraulik aliran minyak dengan pelat baffle bawah yang memicu pemutusan cepat (trip).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen bawah berupa pelampung sekunder yang dipadukan dengan pelat baffle (flap) yang menggantung tegak lurus terhadap arah aliran minyak dari tangki ke konservator. (Sumber: EN 50216-2:2002)</li>
    <li>Ketika terjadi hubung singkat internal, tekanan ekspansi gas menembakkan gelombang minyak berkecepatan tinggi yang mendorong flap berputar dan menutup kontak trip. (Sumber: IEEE Std C37.91-2021, Klausul 5.4)</li>
    <li>Pada kebocoran minyak parah yang membuat tangki hampir kosong, hilangnya daya apung pelampung bawah turut menurunkan elemen bawah dan mengaktifkan trip keamanan. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_drag = gaya dorong aliran minyak pada baffle = ½ · C_d · ρ_oil · A · v² (N); C_d = koefisien seret pelat; A = luas proyeksi baffle (m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi trip dinamis: torsi hidraulik τ_drag = F_drag · L_arm melampaui torsi balik pegas/pemberat kalibrasi sehingga sudut rotasi baffle menutup sakelar reed trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah flap berluas A = 0,0025 m² dengan koefisien drag C_d = 1,2 terendam minyak ρ_oil = 880 kg/m³. Pada kecepatan lonjakan minyak v = 1,2 m/s, gaya dorong hidraulik mencapai F_drag = 0,5 × 1,2 × 880 × 0,0025 × 1,2² = 1,90 N. Jika kecepatan naik dua kali lipat menjadi 2,4 m/s, gaya dorong melonjak empat kali menjadi 7,60 N. Latihan: Hitung F_drag pada ambang minimum v = 0,65 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan analisis gaya aliran satu dimensi; simulasi CFD 3D tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gaya hidraulik dengan pemilihan ukuran DN pipa di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang rele Buchholz terbalik 180° (panah arah konservator menghadap tangki) sehingga aliran surge mendorong flap ke arah dinding pembatas bukan ke sakelar trip.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi Kontak Sakelar: Reed Switch Magnetik vs Sakelar Merkuri Lama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keandalan, ketahanan getaran, dan aspek lingkungan antara sakelar reed modern dan sakelar merkuri generasi lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz generasi lama menggunakan tabung kaca berisi merkuri cair (mercury tilt switch) yang rawan memicu trip palsu akibat getaran mekanis atau gempa bumi. (Sumber: EN 50216-2:2002)</li>
    <li>Rele modern memakai magnetic reed switch hermetis berdaya tahan tinggi terhadap getaran seismik, tidak beracun, serta memiliki waktu pantulan kontak (bounce) jauh lebih rendah. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Banyak rele modern menyediakan konfigurasi dua kontak independen per tahap (misal 1 NO + 1 NO atau 1 changeover) untuk redundansi alarm SCADA dan sirkuit trip. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NO = Normally Open; NC = Normally Closed; Reed switch = sakelar buluh kaca yang terpicu medan magnet permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan kontak DC: pastikan rating pemutusan induktif (L/R = 40 ms) pada 110 VDC atau 220 VDC memenuhi arus koil trip (biasanya minimal 1–2 A kontinyu atau melalui rele bantu trip cepat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gardu induk di wilayah rawan gempa, penggantian rele Buchholz merkuri ke reed switch meningkatkan ketahanan akselerasi getaran dari sekitar 0,3 g menjadi di atas 2 g tanpa maloperasi selama gempa sedang. Latihan: Mengapa kontak reed Buchholz sebaiknya menggerakkan rele trip bantu (trip relay) berkapasitas besar alih-alih langsung memutus arus koil trip PMT induktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi limbah merkuri lintas negara secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan perangkat keras dengan skema pengawatan DC di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating pemutusan arus searah (DC breaking capacity) kontak reed sehingga kontak las/lengket saat memutus koil induktif.</p>
  </details>
  <details>
  <summary><h3>D. Katup Pembuang Gas (Vent Cock), Katup Uji, dan Tombol Uji Mekanis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi mekanis seluruh katup luar dan tombol uji untuk keperluan komisioning, pengambilan sampel, serta reset alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Katup pembuang gas (gas release/bleed valve) di puncak tutup rele digunakan untuk mengeluarkan udara terjebak pasca-pengisian minyak atau mengambil sampel gas menuju botol uji / jarum suntik. (Sumber: EN 50216-2:2002)</li>
    <li>Tombol uji mekanis (test button) memungkinkan penguji menekan pelampung atas dan baffle bawah secara manual dari luar tanpa membuka bodi rele untuk memeriksa pengawatan alarm dan trip. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Sambungan uji pneumatik (air injection valve) memungkinkan pemompaan udara bersih untuk menguji penurunan pelampung atas secara presisi. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bleed valve = katup ventilasi pelepas gas di bagian atas tutup; Test button = tuas/tombol tekan uji mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pelepasan gas setelah alarm: (1) pastikan izin kerja/keamanan aktif, (2) sambung selang ke botol/syringe sampel gas, (3) buka katup perlahan hingga minyak bersih keluar, (4) tutup rapat kembali dan periksa tidak ada rembesan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pengujian rutin tahunan, injeksi 250 cm³ udara melalui katup uji mengaktifkan alarm pada layar SCADA dalam waktu 1 detik. Selanjutnya penekanan penuh tombol uji menguji jalur trip hingga indikator rele bantu 86T bekerja. Latihan: Apa bahaya meninggalkan katup pembuang gas sedikit terbuka pasca-pengambilan sampel?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur detail pengujian sampel gas kromatografi (GC) diuraikan pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat prosedur komisioning pada Bab 14 dan pemeliharaan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh gas hasil alarm ke udara bebas sebelum menampungnya untuk analisis komposisi dan uji kemudahan terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Terminal Kotak Hubung (Terminal Box) dan Proteksi Lingkungan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami spesifikasi kotak terminal, kelenjar kabel (cable gland), serta ketahanan terhadap kelembapan dan kondensasi luar ruangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kotak terminal rele Buchholz harus memiliki tingkat proteksi minimal IP65 menurut IEC 60529 untuk mencegah masuknya air hujan dan serangga. (Sumber: EN 50216-2:2002)</li>
    <li>Kabel kontrol luar ruangan wajib memakai kelenjar kabel (cable gland) kedap air serta diletakkan membentuk lengkungan tetes (drip loop) sebelum masuk ke kotak terminal. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Lubang pernapasan bawah kecil atau desiccant opsional mencegah terjadinya kondensasi air di dalam kotak terminal akibat perbedaan suhu siang-malam tropis. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IP65 = proteksi penuh terhadap debu dan semprotan air bertekanan rendah; Drip loop = lekukan kabel ke bawah sebelum masuk gland.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kotak terminal: (1) kondisi gasket tutup karet, (2) kekencangan baut kelenjar kabel, (3) penomoran ferrule kabel alarm/trip jelas, (4) nilai resistansi isolasi kabel kontrol ke tanah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 150 kV mengalami alarm palsu Buchholz setiap hujan lebat. Pemeriksaan menemukan gasket tutup terminal getas dan kabel masuk dari atas tanpa drip loop sehingga air merembes masuk memendekkan terminal alarm 110 VDC. Latihan: Sebutkan minimal 2 tindakan preventif agar kotak terminal bebas kondensasi di daerah lembap seperti Indonesia.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar desain panel marshalling kiosk utama gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pengenalan konstruksi internal sebelum masuk ke rekayasa instalasi pipa di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kelenjar kabel menghadap ke atas pada tutup atas kotak terminal sehingga air hujan menumpuk tepat di sambungan segel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tata Letak Pipa dan Pemasangan Rele Buchholz antara Tangki dan Konservator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ketentuan geometris pemasangan rele Buchholz agar aliran gas alami lancar, bebas kantung udara mati, dan terhindar dari getaran pompa pendingin.</p>
  <details>
  <summary><h3>A. Kemiringan Pipa Penghubung Tangki Utama ke Konservator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sudut kemiringan pipa penghubung dan orientasi horizontal rele untuk memastikan pengumpulan gas optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa penghubung dari tutup tangki utama menuju tangki konservator wajib memiliki kemiringan menanjak sebesar 2° hingga 5° (tipikal 3°–4° atau sekitar 3,5%–8,7%). (Sumber: EN 50216-2:2002; IEC 60076-22-1:2019)</li>
    <li>Bodi rele Buchholz sendiri harus terpasang tepat horizontal atau sedikit menanjak searah aliran (0° hingga maksimum 5° sesuai spesifikasi pabrikan) agar kalibrasi pelampung tetap akurat. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Apabila kemiringan pipa datar atau menurun di salah satu segmen, gelembung gas dapat tertahan membentuk kantung gas dan tidak pernah mencapai ruang alarm rele. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ_pipe = sudut kemiringan pipa terhadap garis horizontal (derajat); Δh_pipe = selisih tinggi ujung konservator terhadap ujung tangki (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δh_pipe = L_pipe · tan(θ_pipe). Untuk rentang standar 2°–5°: Δh_pipe berada di antara 0,035·L_pipe hingga 0,087·L_pipe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panjang horizontal pipa penghubung antara titik keluar tangki utama dan konservator adalah L_pipe = 2.400 mm. Agar memenuhi kemiringan ideal 3,5°, elevasi ujung konservator harus lebih tinggi Δh_pipe = 2.400 × tan(3,5°) = 146,8 mm (sekitar 147 mm). Latihan: Hitung rentang minimum dan maksimum Δh_pipe (mm) untuk panjang pipa 1.800 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kekuatan struktur rangka penyangga konservator.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan persyaratan fisik pengumpulan gas Bab 1–2 terpenuhi di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa melengkung membentuk huruf U (trap) di dekat bushing yang menahan gas dan minyak.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Lurus Pipa di Depan dan Belakang Rele (Straight Pipe Run)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan panjang segmen pipa lurus bebas belokan sebelum dan sesudah flensa rele agar aliran lonjakan minyak stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pabrikan merekomendasikan panjang pipa lurus minimum sekitar 5×DN di sisi hulu (arah tangki) dan 3×DN di sisi hilir (arah konservator) untuk menghindari turbulensi palsu. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Belokan siku tajam tepat di depan flensa masuk rele dapat menimbulkan aliran berputar (swirl) dan menggeser kecepatan trip aktual baffle bawah. (Sumber: EN 50216-2:2002)</li>
    <li>Pipa fleksibel pendek (bellows/kompensator getaran) yang dipasang harus tetap memiliki penampang dalam seragam tanpa penyempitan aliran. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_up = panjang pipa lurus di sisi tangki (mm); L_down = panjang pipa lurus di sisi konservator (mm); DN = diameter nominal (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemasangan tipikal: L_up ≥ 5 × DN dan L_down ≥ 3 × DN. Pada pipa DN 80: L_up ≥ 400 mm dan L_down ≥ 240 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada transformator 60 MVA yang memakai rele DN 80, panjang pipa lurus sisi tangki dirancang 500 mm (melebihi syarat 400 mm) dan sisi konservator 300 mm (melebihi syarat 240 mm) sebelum memasuki elbow 45°. Latihan: Hitung panjang lurus minimum hulu dan hilir untuk rele Buchholz DN 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada hidraulik pipa sederhana; tidak membahas perhitungan rugi gesek Darcy-Weisbach penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri pipa dengan akurasi kalibrasi kecepatan surge Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang katup kupu-kupu (butterfly valve) terbuka sebagian tepat 5 cm di depan mulut masuk rele Buchholz.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Katup Isolasi (Shut-Off Valves) dan Kemudahan Pemeliharaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan katup isolasi di kedua sisi rele agar penggantian atau pemeriksaan dapat dilakukan tanpa menguras minyak tangki utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua katup isolasi tipe full-bore (gate valve atau butterfly valve berpenampang penuh) dipasang di sisi tangki dan sisi konservator untuk mengisolasi rele saat servis. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Dalam kondisi transformator beroperasi normal, kedua katup isolasi wajib dikunci dalam posisi TERBUKA PENUH (fully open) agar gas dan lonjakan minyak tidak terhalang. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Jika katup isolasi tertutup saat transformator dienergisasi, ekspansi termal minyak dan gas gangguan tidak dapat masuk ke konservator sehingga berisiko memecahkan tangki utama. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Full-bore valve = katup yang diameter bukaannya sama dengan diameter dalam pipa DN sehingga tidak menghambat aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur wajib pasca-pemeliharaan: (1) pastikan tuas katup pada indikator OPEN 100%, (2) gembok/segel tuas katup terbuka, (3) verifikasi pernapasan silica gel dan level minyak konservator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada saat komisioning ulang trafo 30 MVA, tim pemeliharaan memeriksa ulang kedua katup isolasi DN 50, memverifikasi posisi terbuka penuh dengan segel kuning, lalu membuang udara sisa melalui bleed valve hingga keluar minyak jernih. Latihan: Apa konsekuensi fatal jika katup sisi tangki lupa dibuka setelah penggantian rele Buchholz?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sistem isolasi minyak pompa pendingin utama (OFAF/OFWF).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan titik kerja aman untuk pemeliharaan dan penggantian unit di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan katup berdiameter lebih kecil (reduced-bore) yang mencekik lonjakan aliran dan mengacaukan ambang trip.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Pipa Pengumpulan Gas dari Turret Bushing dan OLTC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kantung gas mati pada leher bushing (bushing turret) maupun pipa ekualisasi lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transformator tegangan tinggi, leher bushing (bushing turret) yang menjulang di atas tutup tangki dapat memerangkap gas jika tidak dihubungkan dengan pipa gas tipis menuju pipa utama Buchholz. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pipa pengumpul gas dari turret disambungkan di sisi hulu rele Buchholz (sebelum masuk ruang atas) agar setiap gas dari isolasi sekitar bushing tetap terdeteksi. (Sumber: EN 50216-2:2002)</li>
    <li>Kompartemen On-Load Tap Changer (OLTC) memiliki tangki minyak terpisah sehingga WAJIB memakai konservator dan rele proteksi aliran minyak terpisah (RS 2001 / oil flow relay), bukan digabung ke Buchholz utama. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turret = leher silinder penopang bushing pada tutup tangki; OLTC = pengubah sadapan berbeban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungan gas turret: pipa tembaga/baja kecil (DN 15–25) dengan kemiringan menanjak konstan menuju sisi tangki sebelum flensa masuk rele Buchholz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 150/20 kV memiliki tiga turret bushing HV yang masing-masing dipasangi pipa vent 1 inci menanjak menuju manifold kolektor di hulu rele Buchholz DN 80. Gangguan partial discharge di pangkal bushing R tetap berhasil menaikkan gelembung gas ke jendela Buchholz. Latihan: Mengapa tangki OLTC tidak boleh dihubungkan ke tangki konservator utama melalui rele Buchholz yang sama?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi diverter switch OLTC maupun rele aliran minyak khusus OLTC secara mendalam (dibahas terpisah di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin seluruh volume tutup tangki utama tercakup dalam cakupan deteksi Buchholz.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pipa vent turret bushing langsung ke sisi konservator (di hilir rele Buchholz) sehingga gas dari bushing melewati rele tanpa terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Relatif terhadap Getaran Pompa Pendingin dan Radiator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari trip palsu akibat gelombang start pompa minyak paksa (OFAF) dan getaran mekanik radiator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat pompa minyak pendingin (oil pump) dinyalakan secara mendadak, lonjakan tekanan sementara dapat menggetarkan flap bawah apabila rele dipasang terlalu dekat dengan manifold pompa. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemasangan bantalan peredam getaran dan tata letak pipa yang terpisah secara hidraulik dari saluran sirkulasi pompa menjaga stabilitas pembacaan flap. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Jika minyak memiliki kandungan udara terlarut berlebih saat pompa beroperasi pada beban penuh, pelepasan gelembung udara (cavitation/degassing) dapat memicu alarm palsu. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OFAF = Oil Forced Air Forced; ONAN = Oil Natural Air Natural.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi saat komisioning: jalankan seluruh grup pompa pendingin dari kondisi diam ke hidup (start serentak) dan amati tidak ada pergerakan flap bawah maupun alarm palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 100 MVA OFAF sering mengalami trip Buchholz tepat 2 detik setelah pompa grup 2 aktif. Audit menemukan pipa ekspansi konservator tersambung terlalu dekat dengan header hisap pompa sehingga kavitasi dan gelombang tekan menghantam baffle. Relokasi pipa sambungan ke titik paling tenang di tengah tutup tangki menghilangkan trip palsu. Latihan: Mengapa udara terlarut lebih mudah terlepas sebagai gelembung saat minyak mengalami penurunan tekanan mendadak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan daya pompa sirkulasi maupun laju alir radiator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rekayasa pemasangan pipa sebelum beralih ke dinamika akumulasi gas di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang trip surge lebih tinggi dari spesifikasi pabrikan hanya untuk menutupi getaran pipa yang tidak terpasang kaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dinamika Akumulasi Gas, Volume Alarm, dan Pengaruh Perubahan Suhu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis proses pengumpulan gas insipien, perhitungan volume gas terhadap suhu/tekanan atmosfer, serta cara membedakan gas gangguan dari ekspansi termal normal.</p>
  <details>
  <summary><h3>A. Pengaruh Suhu Beban dan Ekspansi Minyak terhadap Level Konservator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan volume minyak akibat fluktuasi suhu operasi dan memverifikasi tidak terjadinya penurunan level minyak palsu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien ekspansi termal volumetrik minyak transformator mineral adalah sekitar β = 0,00075 hingga 0,00080 per °C. (Sumber: IEEE Std C57.104-2019; IEC 60076-7:2018)</li>
    <li>Selama kenaikan atau penurunan suhu beban normal, permukaan minyak naik-turun di dalam tangki konservator sehingga ruang rele Buchholz tetap terisi penuh minyak. (Sumber: EN 50216-2:2002)</li>
    <li>Penurunan volume minyak drastis pada suhu lingkungan dingin (ketika konservator terlalu kecil) dapat membuat pelampung atas terbuka ke udara dan memicu alarm palsu. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV = perubahan volume minyak (liter atau m³); β = koefisien muai volume minyak (~0,00078 /°C); V_0 = volume minyak awal pada T_0 (liter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ΔV = V_0 · β · (T_max − T_min).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 60 MVA berisi V_0 = 22.000 liter minyak mineral. Saat beban turun dari suhu rata-rata 75 °C ke suhu malam hari 25 °C (ΔT = −50 °C), penyusutan volume minyak mencapai ΔV = 22.000 × 0,00078 × (−50) = −858 liter. Tangki konservator harus dirancang mampu menampung fluktuasi tersebut tanpa mengosongkan pipa Buchholz. Latihan: Hitung ekspansi volume minyak bila suhu naik dari 30 °C ke 90 °C pada trafo berisi 15.000 liter minyak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran mekanik breather silica gel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan antara alarm level minyak rendah dan alarm akumulasi gas di Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kebutuhan minyak cadangan konservator menggunakan koefisien muai air (~0,0002/°C) yang hampir empat kali lebih kecil dari minyak trafo.</p>
  </details>
  <details>
  <summary><h3>B. Laju Akumulasi Gas (Gas Generation Rate) dan Korelasi Keparahan Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju pertambahan volume gas dalam cm³/jam atau cm³/hari guna menentukan urgensi pemadaman transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume gas alarm tipikal 200–300 cm³ dapat terisi dalam hitungan hari untuk korona ringan, namun dapat terisi dalam hitungan detik untuk hubung singkat antar-lilitan aktif. (Sumber: IEC 60599:2022)</li>
    <li>Pencatatan interval waktu antara alarm pertama dan alarm berulang pasca-bleeding memberikan indikator objektif laju evolusi gangguan. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Peningkatan laju pembentukan gas secara eksponensial menandakan transisi dari gangguan termal stabil menuju kondisi kegagalan dielektrik kritis. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r_gas = laju akumulasi gas (cm³/jam atau cm³/hari); V_gas = volume gas terbaca di jendela Buchholz (cm³); Δt = selang waktu pengamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>r_gas = V_gas / Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah alarm pertama dibuang (t = 0), alarm kedua sebesar 250 cm³ muncul kembali setelah 120 jam (r_gas = 2,08 cm³/jam). Dua hari kemudian alarm ketiga muncul hanya dalam 25 jam (r_gas = 10,0 cm³/jam — naik hampir 5 kali lipat). Kenaikan tajam ini mewajibkan pelepasan beban segera. Latihan: Jika rele terisi 280 cm³ dalam 40 menit, berapa laju pembentukan gas dalam cm³/jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan laju dekomposisi kimia kinetika Arrhenius.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan volume visual dengan jadwal pengambilan sampel DGA di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu jadwal pemeliharaan tahunan ketika alarm Buchholz sudah berulang kali berbunyi dengan interval yang semakin pendek.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Volume Gas terhadap Suhu dan Tekanan (Hukum Gas Ideal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetarakan volume gas yang terbaca pada jendela Buchholz ke kondisi standar STP untuk membandingkan tren antar-musim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume gas yang terperangkap di ruang Buchholz berubah secara proporsional terhadap suhu absolut Kelvin dan berbanding terbalik dengan tekanan hidrostatik total. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Standarisasi volume ke kondisi STP (T_0 = 273,15 K, P_0 = 101,325 kPa) memastikan tren gas tidak bias oleh perbedaan tinggi kolom minyak konservator atau suhu siang-malam. (Sumber: IEC 60599:2022)</li>
    <li>Tekanan total gas di dalam ruang Buchholz sama dengan tekanan atmosfer ditambah tekanan kolom minyak di atas rele (ρ · g · h_cons). (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_STP = volume gas pada kondisi standar (cm³); P_tot = P_atm + ρ_oil · g · h_cons (kPa); T_K = T_°C + 273,15 (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V_STP = V_meas × (P_tot / 101,325) × (273,15 / T_K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jendela Buchholz menunjukkan V_meas = 260 cm³ pada suhu minyak atas 65 °C (338,15 K) dengan tinggi kolom minyak konservator h_cons = 1,5 m (ρ = 880 kg/m³ → tekanan kolom = 12,95 kPa, sehingga P_tot = 101,33 + 12,95 = 114,28 kPa). Maka V_STP = 260 × (114,28 / 101,33) × (273,15 / 338,15) = 236,9 cm³. Latihan: Hitung V_STP apabila suhu minyak turun menjadi 30 °C dengan volume terukur 230 cm³.</p>
  <h4>Batas Cakupan</h4>
  <p>Menganggap gas hasil dekomposisi berkelakuan sebagai gas ideal pada tekanan rendah dekat atmosfer.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung akurasi komparasi volume sampel pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan suhu derajat Celsius (°C) langsung di rumus gas ideal alih-alih mengonversinya ke Kelvin (K).</p>
  </details>
  <details>
  <summary><h3>D. Udara Terjebak vs Gas Mudah Terbakar (Kualitatif Lapangan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penyebab non-gangguan berupa udara terjebak dari gas hasil dekomposisi isolasi melalui sifat fisik dan warna awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gas hasil pemanasan minyak dan kertas isolasi umumnya berwarna abu-abu hingga kekuningan/kehitaman serta berbau tajam (terbakar/asetilena) dan dapat menyala saat diuji api secara aman. (Sumber: IEEE Std C37.91-2021; EN 50216-2)</li>
    <li>Udara yang terjebak pasca-filtrasi minyak atau masuk melalui kebocoran gasket umumnya tidak berwarna, tidak berbau, dan tidak dapat menyala. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pengamatan warna saja tidak pernah cukup untuk menyatakan aman; verifikasi laboratorium DGA tetap wajib untuk setiap kejadian alarm Buchholz pada transformator daya. (Sumber: IEC 60599:2022)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syringe = alat suntik kaca kedap gas untuk pengambilan sampel tanpa kontaminasi udara luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi indikasi awal lapangan: Tidak berwarna + tidak berbau + tidak terbakar → kemungkinan udara (tetap pantau DGA); Kuning/putih + bau kertas terbakar → gangguan isolasi selulosa; Gelap/abu + sangat mudah terbakar → busur listrik minyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua hari setelah pengisian minyak vakum dan energisasi trafo 30 MVA, alarm Buchholz berbunyi dengan volume 220 cm³ gas bening tidak berbau. Uji nyala menunjukkan gas memadamkan api kecil (udara terperangkap). Setelah dibuang (bled), alarm tidak pernah muncul kembali selama 6 bulan. Latihan: Mengapa uji nyala api terbuka di dekat tangki konservator dilarang keras dilakukan tanpa prosedur pemindahan sampel aman?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan pemeriksaan visual awal; identifikasi kimia presisi dibahas di Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda fisik ruang gas dengan protokol pengambilan sampel Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan pemantik api tepat di atas mulut katup bleed valve tangki transformator.</p>
  </details>
  <details>
  <summary><h3>E. Efek Kelarutan Gas dalam Minyak dan Penurunan Tekanan Mendadak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gas terlarut di dalam minyak dapat berubah menjadi gelembung bebas ketika suhu atau tekanan berubah cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurut hukum Henry, kelarutan gas dalam minyak transformator bergantung pada tekanan parsial dan suhu serta jenis gas (C₂H₂ dan CO₂ lebih larut dibanding H₂ dan N₂). (Sumber: IEEE Std C57.104-2019)</li>
    <li>Hidrogen (H₂) memiliki kelarutan rendah sehingga paling cepat membentuk gelembung bebas dan mencapai ruang atas Buchholz pada tahap awal gangguan listrik. (Sumber: IEC 60599:2022)</li>
    <li>Pada transformator yang baru selesai mengalami gangguan internal berat, gas yang masih terlarut terus bermigrasi keluar membentuk gelembung susulan selama beberapa jam pasca-trip. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ostwald solubility coefficient (k_i) = rasio volume gas terlarut dalam minyak terhadap volume gas bebas di atasnya pada kesetimbangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena kelarutan gas N₂/O₂ udara menurun jika terjadi goncangan atau penurunan tekanan, kebocoran kecil pada sisi hisap pompa minyak berisiko menyedot udara masuk lalu melepaskannya sebagai gelembung di rele Buchholz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu 25 °C, koefisien kelarutan Ostwald H₂ dalam minyak mineral sangat rendah (~0,05–0,06), sedangkan C₂H₂ jauh lebih tinggi (~1,0–1,2). Artinya apabila gangguan menghasilkan volume H₂ dan C₂H₂ yang sama, hampir seluruh H₂ segera lepas menjadi gelembung pemicu Buchholz sementara sebagian besar C₂H₂ tetap larut di minyak dan baru terbaca di uji DGA. Latihan: Apa implikasinya apabila seorang insinyur hanya menganalisis gas bebas di Buchholz tanpa melakukan DGA minyak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi vakum gas terlarut (headspace vs stripping) di laboratorium kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman hubungan antara gas bebas (Buchholz) dan gas terlarut (DGA) pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak adanya gelembung gas baru di Buchholz berarti minyak transformator sepenuhnya bebas dari gas gangguan terlarut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penentuan Ukuran Flensa, Ambang Aliran Minyak, dan Koordinasi Pipa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan ukuran nominal rele (DN 25/50/80), rentang kalibrasi kecepatan lonjakan minyak, dan pencegahan salah operasi akibat aliran transien.</p>
  <details>
  <summary><h3>A. Korelasi Kapasitas Transformator (MVA) dengan Ukuran Nominal DN</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih diameter nominal pipa penghubung dan rele Buchholz yang seimbang dengan volume minyak dan ekspansi termal transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pabrikan dan standar EN 50216-2 membagi ukuran nominal flensa rele Buchholz terutama menjadi DN 25 (1 inci), DN 50 (2 inci), dan DN 80 (3 inci). (Sumber: EN 50216-2:2002)</li>
    <li>Panduan pemilihan umum berdasarkan rating daya: hingga sekitar 10 MVA memakai DN 25, sekitar 10–40 MVA memakai DN 50, dan di atas 40 MVA memakai DN 80. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Pemilihan ukuran terlalu besar untuk trafo kecil menurunkan sensitivitas flap trip terhadap gangguan internal sedang, sedangkan terlalu kecil menghambat aliran ekspansi minyak. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DN = Diameter Nominal (mm); A_pipe = luas penampang dalam pipa = π · (D/2)² (m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Debit lonjakan ambang trip Q_trip = A_pipe × v_surge.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah rele DN 80 (D ≈ 0,08 m) memiliki luas penampang A_pipe = π × (0,04)² = 0,00503 m². Pada setelan ambang kecepatan v_surge = 1,0 m/s, debit aliran minyak pemicu trip adalah Q_trip = 0,00503 m³/s = 5,03 liter/detik. Bandingkan dengan DN 50 (A_pipe = 0,00196 m²) yang hanya memerlukan 1,96 liter/detik untuk kecepatan yang sama. Latihan: Hitung Q_trip dalam liter/detik untuk DN 25 pada v_surge = 1,0 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan akhir tetap wajib mengacu pada lembar desain pabrikan transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran mekanis pipa Bab 3 dengan kepekaan aliran Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rele DN 25 pada transformator 150 kV, 100 MVA hanya karena ketersediaan stok gudang.</p>
  </details>
  <details>
  <summary><h3>B. Kelas Kalibrasi Kecepatan Aliran Trip (0,65 / 1,0 / 1,5 / 2,0 m/s)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami toleransi dan penerapan masing-masing kelas kecepatan trip sesuai standar EN 50216-2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz tersedia dalam beberapa kelas setelan kecepatan aliran minyak (umumnya 0,65 m/s, 1,0 m/s, 1,5 m/s, dan 2,0 m/s) dengan toleransi ±15%. (Sumber: EN 50216-2:2002)</li>
    <li>Setelan rendah (0,65–1,0 m/s) dipilih untuk transformator berpipa panjang atau desain konservator rendah yang menginginkan sensitivitas tinggi. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Setelan lebih tinggi (1,5–2,0 m/s) digunakan pada transformator besar dengan pompa sirkulasi kuat atau risiko getaran seismik guna mencegah trip palsu. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v_surge,min / max = batas toleransi kecepatan trip (±15% dari nilai nominal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang kerja nyata untuk setelan v_set: v_actual ∈ [0,85 · v_set, 1,15 · v_set].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rele Buchholz dengan kelas nominal 1,0 m/s wajib dipastikan tidak trip pada kecepatan aliran tenang 0,85 m/s dan harus pasti trip pada kecepatan di atas 1,15 m/s. Untuk trafo 60 MVA di daerah rawan gempa ringan, pabrikan dapat menaikkan kelas menjadi 1,5 m/s (rentang trip 1,275–1,725 m/s). Latihan: Tentukan rentang toleransi kecepatan trip ±15% untuk rele kelas 2,0 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian aliran fluida menggunakan rig pompa uji pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan toleransi uji komisioning pabrik (FAT) dan spesifikasi pengadaan suku cadang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan kelas kecepatan trip (m/s) saat mengganti rele rusak dengan unit baru berdiameter DN sama.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Viskositas Minyak pada Suhu Rendah terhadap Flap Trip</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana perubahan viskositas minyak dingin meningkatkan gaya seret dan menurunkan kecepatan trip efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Viskositas kinematik minyak transformator meningkat tajam saat suhu turun dari 60 °C menuju 0 °C (dapat naik lebih dari 10 kali lipat). (Sumber: IEEE Std C57.104-2019)</li>
    <li>Kenaikan viskositas memperbesar koefisien gesek dan gaya seret fluida pada pelat baffle sehingga flap cenderung lebih mudah terdorong pada debit minyak dingin. (Sumber: EN 50216-2:2002)</li>
    <li>Di iklim tropis Indonesia (suhu lingkungan 22–38 °C), variasi viskositas relatif kecil namun tetap relevan saat energisasi dingin pasca-pemadaman panjang. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ν = viskositas kinematik minyak (mm²/s atau cSt); Re = bilangan Reynolds aliran dalam pipa = (v · D) / ν.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu lebih rendah, ν membesar → bilangan Reynolds Re mengecil → karakteristik lapisan batas menebal dan memperbesar gaya drag awal pada flap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Minyak mineral standar memiliki ν ≈ 9–11 cSt pada 40 °C namun melonjak menjadi ~50 cSt pada 0 °C. Pada aliran DN 80 dengan v = 1,0 m/s, bilangan Reynolds turun dari (1,0 × 0,08) / 10×10⁻⁶ = 8.000 (transisi-turbulen) pada 40 °C menjadi 1.600 (laminar) pada 0 °C. Latihan: Jelaskan mengapa kondisi dingin tidak begitu ekstrem memengaruhi setting Buchholz di Aceh dibandingkan di negara bersalju.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dampak kualitatif/semi-kuantitatif viskositas; tidak membahas reologi fluida non-Newtonian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi sensitivitas mekanik Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji karakteristik kalibrasi cairan di laboratorium dengan air murni (ν ≈ 1 cSt) tanpa konversi koreksi viskositas terhadap minyak transformator.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Transien Non-Internal: Melalui Arus (Through-Fault) & Inrush</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah arus tembus eksternal atau arus inrush magnetisasi mampu memicu salah trip pada rele Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus hubung singkat eksternal (through-fault) menimbulkan gaya elektromagnetik besar yang menggetarkan belitan dan tangki, terkadang menghasilkan gelombang tekan kecil pada minyak. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada transformator tua atau baut inti kendor, getaran mekanik hebat dapat memindahkan gelembung gas yang terperangkap di celah isolasi menuju rele Buchholz. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Arus inrush energisasi normal tidak menghasilkan gas baru, sehingga alarm Buchholz tepat saat energisasi umumnya berasal dari udara terjebak pasca-servis atau getaran pipa. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Through-fault = gangguan eksternal di sisi sekunder yang arusnya melewati belitan transformator; Inrush = arus magnetisasi transien saat penutupan PMT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pasca-alarm through-fault: (1) catat arus gangguan rekaman, (2) ambil sampel gas bebas dari Buchholz, (3) lakukan uji DGA minyak segera untuk membedakan pelepasan udara lama dari kerusakan isolasi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah gangguan hubung singkat 20 kV eksternal berarus 18 kA berhasil diputus rele 51, alarm Buchholz berbunyi 3 menit kemudian. Uji DGA menunjukkan tidak ada kenaikan C₂H₂ atau C₂H₄ namun kadar udara terlarut (O₂/N₂) tinggi, menandakan getaran mekanik melepas kantung udara tua di bawah tutup tangki. Latihan: Apa langkah selanjutnya jika pasca-through-fault justru terdeteksi kenaikan C₂H₂ sebesar 40 ppm?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan gaya mekanik hubung singkat radial dan aksial belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembedaan akar masalah gangguan di Bab 12 (Troubleshooting).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung me-reset dan mengenergisasi ulang transformator yang trip oleh Buchholz Tahap 2 saat terjadi through-fault tanpa pemeriksaan DGA dan tahanan isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Mekanis dengan Pressure Relief Valve (PRV) dan Sudden Pressure Relay</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kerja sama proteksi mekanis berlapis antara Buchholz, SPR, dan PRV untuk mencegah ledakan tangki transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PRV adalah katup mekanis pegas di tutup tangki yang membuka ke atmosfer pada tekanan berlebih (~55–70 kPa) guna mencegah pecahnya tangki utama. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Rele Buchholz mendeteksi gelombang aliran pada pipa konservator sebelum tekanan puncak tangki mencapai batas pembukaan PRV pada mayoritas gangguan sedang-berat. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Untuk gangguan busur listrik ekstrem di dalam minyak yang sangat dekat dengan dinding tangki, PRV dan SPR (ANSI 63P) bertindak sebagai pengaman cepat tambahan bersama rele diferensial 87T. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PRV = Pressure Relief Valve (katup pelepas tekanan); SPR = Sudden Pressure Relay (pendeteksi laju naik tekanan dP/dt).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perlindungan berlapis internal: Gas mikro/lambat → Alarm Buchholz → Surge sedang/besar → Trip Buchholz & 87T → Lonjakan tekanan tangki ekstrem → SPR trip & pembukaan PRV mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 150 kV, 60 MVA dipasang PRV dengan setelan buka 60 kPa (sekitar 0,6 bar) yang terhubung ke kontak trip 86T, serta rele Buchholz DN 80 (1,0 m/s) di pipa konservator. Kedua perangkat bekerja independen tanpa saling menggantikan. Latihan: Mengapa keluaran sinyal PRV wajib dihubungkan ke trip lockout (86T) bukan sekadar alarm?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pipa pembuangan minyak PRV menuju pit penampungan tahan api.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rekayasa mekanis-hidraulik Bab 1–5 sebelum beralih ke rangkaian elektrik dan proteksi DC pada Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup atau mengecat bagian pegas indikator PRV sehingga macet dan gagal membuka saat terjadi ledakan gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rangkaian Alarm, Indikasi Visual, dan Pengawatan DC Proteksi Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perancangan rangkaian pengawatan sekunder DC dari kotak terminal rele Buchholz menuju panel marshalling kiosk, rele bantu trip, dan sistem SCADA.</p>
  <details>
  <summary><h3>A. Arsitektur Catu Daya DC untuk Alarm dan Trip Lockout (ANSI 86T)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang skema pengawatan terpisah antara jalur indikasi alarm Tahap 1 dan jalur trip pengunci Tahap 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak Alarm (Tahap 1) terhubung ke annunciator panel dan RTU/SCADA melalui MCB proteksi DC terpisah agar gangguan di jalur indikasi tidak mematikan fungsi trip. (Sumber: IEEE Std C37.91-2021, Klausul 6.3)</li>
    <li>Kontak Trip (Tahap 2) memicu rele bantu trip cepat berjenis latching (Master Trip / Lockout Relay ANSI 86T) yang memutus seluruh PMT sisi tegangan tinggi, menengah, dan rendah transformator sekaligus. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Koil trip PMT tidak boleh hanya dipicu langsung oleh sakelar reed tanpa penguatan kontak rele bantu guna menjaga umur pakai kontak dan memfasilitasi reset terkendali. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>86T = Transformer Lockout Relay (rele pengunci trip manual reset); Annunciator = panel indikator alarm suara/cahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur sinyal trip: Kontak Reed Trip (Buchholz) → Koil 86T → (1) Trip PMT HV, (2) Trip PMT LV, (3) Blokir Auto-Reclose, (4) Sinyal Trip SCADA/SOE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada transformator 150/20 kV, 60 MVA (110 VDC), kontak Buchholz Trip berarus rating 2 A menggerakkan koil rele bantu 86T yang hanya menarik arus 0,15 A (kurang dari 10% kapasitas kontak). Selanjutnya kontak berat 86T (rating 10 A) menembakkan tiga koil trip PMT sekaligus. Latihan: Mengapa rele 86T wajib bertipe manual reset (harus diputar/ditekan langsung oleh operator di panel)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan sistem baterai 110 VDC / charger gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perangkat mekanis Bab 2 dengan logika proteksi panel gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan sekering/MCB jalur alarm Buchholz dan jalur trip 86T sehingga hubung singkat kabel annunciator melumpuhkan proteksi trip transformator.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Interferensi Elektromagnetik dan Tegangan Induksi Kabel Panjang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi rangkaian biner DC Buchholz dari pemicuan palsu akibat lonjakan induksi switching atau kabel paralel panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kabel kontrol dari trafo di switchyard menuju ruang kontrol sering melintang sepanjang 50–150 meter berdampingan dengan jalur arus besar. (Sumber: IEC 60255-26:2013)</li>
    <li>Lonjakan tegangan kopling kapasitif saat pemisah (DS) dibuka dapat memicu input optocoupler berambang tegangan rendah apabila tidak memakai rele bantu berbeban arus cukup (high-burden trip relay). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Standar keandalan gardu umumnya memakai kabel berpelindung (shielded twisted cable) yang ditanahkan satu sisi dan pemilihan tegangan ambang pickup biner minimal sekitar 60%–70% nominal DC. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EMI = Electromagnetic Interference; High-burden relay = rele bantu trip yang membutuhkan daya/arus pemicu tinggi (misal > 20–50 W) agar kebal terhadap induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan resistansi/daya koil rele bantu: P_coil = V_DC² / R_coil. Contoh standar proteksi utilitas mensyaratkan arus pickup DC ≥ 50–100 mA untuk mencegah false trip akibat DC earth fault kapasitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel Buchholz sepanjang 110 m dari switchyard menuju ruang rele memiliki kapasitansi ke tanah sekitar 25 nF. Saat gangguan tanah DC terjadi di panel lain, muatan kapasitansi kabel dapat melepaskan pulsa sesaat. Pemasangan rele bantu tipe anti-surge dengan tunda 10–15 ms dan daya koil 35 W (pada 110 VDC ≈ 318 mA) sepenuhnya mencegah trip palsu. Latihan: Mengapa pentanahan shield kabel kontrol pada kedua ujung justru dapat memperburuk masalah tegangan induksi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar uji kompatibilitas elektromagnetik laboratorium IEC 61000-4.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keamanan rangkaian pengawatan Subbab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan langsung kontak Buchholz ke input digital PLC/RTU berdaya sangat kecil (2 mA) untuk fungsi pemutusan PMT.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Kesinambungan, Resistansi Isolasi, dan Deteksi Gangguan Tanah DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan isolasi kabel kontrol Buchholz untuk menghindari salah trip akibat kebocoran isolasi air hujan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebocoran air ke dalam kotak terminal atau isolasi kabel terkupas dapat menimbulkan DC ground fault yang langsung mengalirkan arus ke koil trip 86T tanpa aktivasi kontak Buchholz. (Sumber: EN 50216-2:2002)</li>
    <li>Pengukuran resistansi isolasi kabel kontrol menggunakan insulation tester 500 VDC atau 1.000 VDC wajib menghasilkan nilai minimal 10 MΩ pada kabel baru (umumnya > 2 MΩ untuk kabel tua beroperasi). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemantauan tegangan positif-ke-tanah (+DC/E) dan negatif-ke-tanah (−DC/E) di sistem DC ungrounded mendeteksi dini adanya satu titik bocor sebelum berkembang menjadi double earth fault. (Sumber: IEC 60255-27:2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_iso = resistansi isolasi konduktor terhadap tanah (MΩ); Double earth fault = dua titik bocor tanah berbeda polaritas yang mem-bypass kontak sakelar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pengujian aman: lepas seluruh koneksi ke elektronik rele/optocoupler sebelum menembakkan tegangan uji 500 VDC pada inti kabel kontrol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem baterai mengambang 110 VDC, pembacaan normal adalah +55 V ke tanah dan −55 V ke tanah. Saat kotak terminal Buchholz kemasukan air di terminal positif trip, pembacaan berubah menjadi +4 V ke tanah dan −106 V ke tanah, memicu alarm DC Earth Fault sebelum terjadi bocor titik kedua. Latihan: Apa bahaya terbesar jika alarm DC Earth Fault pertama dibiarkan tanpa perbaikan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail instrumen pelacak gangguan tanah DC online.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan fisik kotak terminal Bab 2E ke protokol pemeliharaan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji isolasi kabel kontrol dengan megger 5.000 V sehingga merusak isolasi sakelar reed magnetik dan optocoupler panel.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan SOE, Stempel Waktu, dan Integrasi ke RTU/SCADA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan sinyal alarm dan trip Buchholz terekam secara kronologis bersama proteksi elektrik 87T dan status PMT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan stempel waktu beresolusi 1 ms pada Sequence of Events (SOE) memungkinkan insinyur memastikan apakah Buchholz trip mendahului atau menyusul trip diferensial 87T. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Informasi alarm Buchholz Tahap 1 harus tampil dengan prioritas tinggi pada layar SCADA operator agar pengambilan keputusan inspeksi tidak tertunda. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Perekaman waktu kejadian turut mempermudah audit apakah alarm muncul tepat saat manuver pompa pendingin atau saat sambaran petir sistem. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SOE = Sequence of Events; GPS/NTP/PTP = protokol sinkronisasi waktu gardu induk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format daftar sinyal minimal SCADA: (1) Buchholz Alarm (Stage 1), (2) Buchholz Trip (Stage 2), (3) Trafo Lockout 86T Operated, (4) OLTC Surge Trip, (5) PRV Operated.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman SOE gangguan internal 150 kV menunjukkan: t = 00,000 s (87T Start), t = 00,024 s (87T Trip), t = 00,068 s (Buchholz Stage 2 Trip), t = 00,076 s (PMT HV Open). Data ini mengonfirmasi gangguan berupa hubung singkat internal berenergi tinggi yang memicu kedua proteksi hampir serentak. Latihan: Apa interpretasi teknis apabila Buchholz Stage 1 muncul 4 jam sebelum 87T Trip?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan protokol komunikasi IEC 61850 GOOSE atau DNP3 tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani sinyal lapangan dengan analisis investigasi pasca-gangguan di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh sinyal proteksi mekanis (Buchholz, PRV, OLTC, suhu) menjadi satu kanal digital 'Mechanical Trip' sehingga penyebab spesifik tidak teridentifikasi di SCADA.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi Kontak dan Skema Trip Dua Saluran pada Trafo Kritis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pemisahan kontak NO1/NO2 untuk menjaga keandalan trip sekaligus ketersediaan alarm pada transformator berkapasitas besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator interbus 500/150 kV dan generator step-up (GSU) umumnya memanfaatkan dua kontak trip independen dari rele Buchholz menuju dua sistem proteksi DC terpisah (DC System 1 dan DC System 2). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemisahan catu daya dan jalur kabel mencegah satu kegagalan tunggal (single point of failure) melumpuhkan seluruh proteksi gas transformator. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Beberapa utilitas juga menerapkan skema kontak ganda seri atau pemantauan kontinuitas jalur (wire-break supervision) untuk menekan risiko false trip di pembangkit utama. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DC1/DC2 = dua bank baterai dan distribusi DC independen; Single point of failure = komponen tunggal yang kegagalannya menghentikan fungsi sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konfigurasi redundansi 1-out-of-2 (1oo2) memprioritaskan dependability (selalu trip saat gangguan internal nyata), sedangkan konfigurasi 2-out-of-2 (2oo2) memprioritaskan security (mencegah trip salah pada unit GSU sangat besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator GSU 400 MVA memakai rele Buchholz dua kontak trip: Kontak A terhubung ke Main 1 DC1 (86T-A) dan Kontak B terhubung ke Main 2 DC2 (86T-B). Bila MCB DC1 sedang padam karena gangguan, Kontak B tetap mampu memutus unit dalam waktu kurang dari 80 ms. Latihan: Jelaskan trade-off keandalan antara skema 1oo2 dan 2oo2 untuk kontak trip Buchholz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain penuh sistem proteksi unit generator besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek pengawatan DC sebelum masuk ke analisis kimia gas (DGA) pada Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua kontak trip redundan dari rele yang sama ke terminal MCB DC tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengambilan Sampel Gas Bebas dan Keselamatan Kerja Pasca-Alarm</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan protokol operasional saat alarm Buchholz aktif, teknik pengambilan sampel gas dari katup uji tanpa kontaminasi, dan persiapan analisis laboratorium.</p>
  <details>
  <summary><h3>A. Prosedur Tanggap Darurat Operator Saat Alarm Buchholz Aktif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan langkah operasional terstruktur sejak alarm Tahap 1 muncul hingga keputusan pengurangan beban atau pemadaman transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika alarm Buchholz Tahap 1 aktif, operator wajib segera memeriksa indikator level minyak konservator, beban, suhu, serta ada-tidaknya gelembung gas melalui jendela kaca rele secara aman. (Sumber: IEEE Std C37.91-2021; EN 50216-2)</li>
    <li>Apabila volume gas tampak terus bertambah cepat, berwarna gelap, atau diikuti suara dengung tidak wajar dari tangki, transformator wajib segera dipadamkan melalui prosedur darurat. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Dilarang membuang gas tanpa mengambil sampel terlebih dahulu kecuali untuk menjaga keamanan operasional setelah sampel diamankan. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>APD = Alat Pelindung Diri; LOTO = Lockout/Tagout; Jendela inspeksi = kaca ukur volume gas pada sisi bodi rele.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan cepat: (1) Gas penuh & terus naik cepat → Padamkan segera; (2) Gas stabil penuh, minyak normal → Ambil sampel gas & DGA minyak segera; (3) Tidak ada gas, level minyak rendah → Periksa kebocoran tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pukul 02:15 WIB alarm Buchholz Tahap 1 trafo 60 MVA berbunyi. Operator memeriksa jendela pengamatan dari jarak aman, mencatat volume gas 240 cm³ berwarna agak kuning dan level minyak konservator normal. Beban segera dialihkan ke trafo paralel dan tim pemeliharaan dipanggil untuk mengambil sampel gas pagi itu juga. Latihan: Mengapa operator dilarang langsung membuang gas sebelum mencatat warna dan volumenya?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur respons teknis; tidak menggantikan SOP lokal milik pengelola jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan alarm visual Bab 4 dengan teknik sampling steril di Subbab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan alarm Buchholz sebagai 'sinyal hantu' dan me-reset alarm SCADA berulang kali tanpa inspeksi lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Pengambilan Sampel Gas Menggunakan Gas Sampling Device & Syringe</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengambil sampel gas bebas dari katup atas Buchholz tanpa masuknya udara atmosfer atau hilangnya gas ringan seperti hidrogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar IEC 60567 dan ASTM D3612 mengatur penggunaan alat suntik kaca kedap gas (glass syringe) atau tabung kaca keran ganda untuk menjaga integritas gas terperangkap. (Sumber: IEC 60567:2023)</li>
    <li>Selang penghubung pendek dari bahan fleksibel kedap gas (misal Tygon/PTFE/Vitton — hindari karet silikon biasa yang permeabel terhadap hidrogen) harus dibilas (flushed) terlebih dahulu. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Banyak rele Buchholz modern dilengkapi pipa ekstensi sampling turun setinggi bahu (gas sampling device) sehingga operator tidak perlu memanjat ke atas tutup tangki bertegangan tinggi. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Glass syringe = alat suntik kaca berpresisi tinggi dengan katup 3 arah; Permeasi H₂ = kebocoran difusi hidrogen melewati dinding selang plastik/karet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sampling: (1) sambung selang kedap ke katup sampling, (2) buka katup perlahan hingga seluruh udara di selang tergantikan oleh gas/minyak uji, (3) arahkan aliran ke glass syringe hingga terisi 30–50 mL, (4) kunci katup tiga arah dan beri label identitas trafo, tanggal, serta volume awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengambilan sampel dengan syringe 50 mL melalui gas sampling device di permukaan tanah memakan waktu kurang dari 5 menit tanpa pemadaman. Sampel ditutup rapat, diletakkan dalam kotak terlindung cahaya, dan dikirim ke laboratorium DGA dalam waktu kurang dari 24 jam. Latihan: Mengapa selang karet silikon biasa tidak disarankan untuk pengambilan sampel gas Buchholz?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi gas terlarut dari sampel botol minyak (sampling dasar tangki).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi masukan kimia bagi metode interpretasi DGA di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan botol plastik air mineral sebagai penampung sementara sampel gas sehingga seluruh H₂ lenyap sebelum tiba di laboratorium.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kemudahan Terbakar (Combustibility Test) yang Aman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan uji kualitatif mudah terbakarnya gas di lokasi aman jauh dari tangki transformator guna membedakan udara dari gas gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji nyala api dilakukan hanya pada sebagian kecil sampel gas yang telah dipindahkan ke dalam tabung/syringe terpisah dan dibawa menjauh minimal 10 meter dari tangki transformator. (Sumber: IEEE Std C37.91-2021; EN 50216-2)</li>
    <li>Gas yang mudah menyala (api biru pucat/kuning/berasap) menandakan kandungan hidrokarbon dan hidrogen hasil dekomposisi minyak atau isolasi kertas. (Sumber: IEC 60599:2022)</li>
    <li>Alat uji gas portabel modern (perak nitrat / kertas uji / detektor gas elektrokimia H₂-CO) jauh lebih aman dan objektif daripada api terbuka. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LFL = Lower Flammability Limit (batas bawah konsentrasi gas untuk menyala, misal ~4% untuk H₂ dan ~2,5% untuk C₂H₂ di udara).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian gas terpisah: apabila detektor H₂ portabel menunjukkan pembacaan > 500 ppm pada ruang gas, perlakukan sebagai indikasi gangguan aktif dan kirim segera untuk uji gas kromatografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam uji gas terpisah di area terbuka, semburan kecil gas dari syringe menyala dengan warna api kekuningan disertai bunyi letupan halus (menandakan campuran H₂ dan hidrokarbon ringan). Berdasarkan hasil ini, transformator tidak diperbolehkan kembali berbeban sebelum pemeriksaan listrik lengkap. Latihan: Mengapa H₂ dengan konsentrasi hanya 5% di udara sudah sangat berbahaya saat diuji api?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada protokol keselamatan lapangan; tidak menggantikan standar uji kimia kuantitatif ASTM/IEC.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi identifikasi awal Subbab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka katup ventilasi Buchholz di atas tangki dan langsung mendekatkan korek api ke ujung pipa pembuangan.</p>
  </details>
  <details>
  <summary><h3>D. Pengambilan Sampel Minyak Pendamping untuk DGA Lengkap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan titik pengambilan sampel minyak yang tepat untuk dikombinasikan dengan hasil analisis gas bebas Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis gas bebas Buchholz saja kurang lengkap tanpa sampel minyak dari katup bawah tangki utama karena gas berat seperti C₂H₂ dan C₂H₄ sebagian besar tetap terlarut di minyak. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Volume sampel minyak yang diambil melalui botol kaca kedap udara atau glass syringe umumnya 500 mL–1.000 mL (botol) atau 30–50 mL (syringe). (Sumber: IEC 60567:2023)</li>
    <li>Hindari pengambilan sampel minyak saat hujan lebat atau kelembapan ekstrem guna mencegah masuknya uap air yang merusak data kadar air (moisture content). (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Headspace = ruang udara di atas minyak (wajib nol/tanpa gelembung pada sampling minyak DGA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan informasi: Gas bebas Buchholz sensitif terhadap H₂, N₂, O₂, CH₄; sedangkan DGA minyak menangkap seluruh spektrum termasuk C₂H₄, C₂H₂, CO, dan CO₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil gas bebas menunjukkan 60% N₂, 15% O₂, 20% H₂, dan 5% CH₄ tanpa jejak C₂H₂. Ketika dilakukan DGA minyak pendamping dari katup bawah, terdeteksi 18 ppm C₂H₂ yang menandakan busur listrik lokal mulai terjadi. Latihan: Mengapa tidak boleh ada gelembung udara di dalam botol sampel minyak DGA?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kualitas dielektrik minyak lain seperti tegangan tembus (BDV) atau tan delta minyak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan wajib untuk seluruh metode diagnostik Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel minyak dari katup atas yang stagnan tanpa membuang minyak mati di dalam pipa keran terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Rantai Pengiriman (Chain of Custody) dan Pelabelan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin data sampel tertelusur akurat dari lokasi gardu induk hingga laporan akhir laboratorium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label botol/syringe wajib memuat ID aset transformator, tegangan/MVA, tanggal dan jam sampling, suhu minyak atas (top oil temperature), beban (MW/MVA), serta lokasi titik ambil. (Sumber: IEC 60567:2023)</li>
    <li>Suhu minyak atas saat pengambilan sampel sangat penting untuk mengonversi kadar gas dan kadar air relatif secara presisi. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Waktu penyimpanan sampel dalam syringe kaca tidak disarankan melampaui 7 hari sebelum diinjeksikan ke gas chromatograph (GC) untuk meminimalkan kehilangan gas ringan. (Sumber: ASTM D3612)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Chain of Custody = catatan riwayat perpindahan sampel; GC = Gas Chromatograph.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Data minimum formulir laboratorium: No. Seri Trafo | T_oil (°C) | Beban (%) | Volume gas Buchholz (cm³) | Status alarm berulang | Tanggal terima lab.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua sampel gas dari Gardu Induk A (Trafo #1 dan Trafo #2) dikirim bersama namun salah satu label tidak mencantumkan suhu minyak maupun volume gas Buchholz awal. Laboratorium tetap mengeluarkan angka ppm, tetapi insinyur kesulitan menghitung laju kenaikan gas per hari dibandingkan riwayat sebelumnya. Latihan: Sebutkan 3 data operasi transformator yang wajib dicatat bersamaan dengan pengambilan sampel pasca-alarm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem manajemen mutu laboratorium ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup prosedur lapangan sebelum masuk ke interpretasi kimia DGA pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan syringe gas di bagasi mobil panas berminggu-minggu sebelum diserahkan ke laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Analisis Gas Terlarut (DGA) Pasca-Alarm Buchholz menurut IEEE C57.104 dan IEC 60599</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca konsentrasi gas gangguan utama, menentukan batas status normal vs waspada/kritis, serta menerapkan metode rasio untuk mendiagnosis jenis kerusakan internal.</p>
  <details>
  <summary><h3>A. Gas Kunci (Key Gases) dan Korelasinya dengan Jenis Gangguan Internal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan masing-masing gas terlarut dengan sumber energi termal, elektrik, maupun degradasi isolasi kertas selulosa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelepasan sebagian (Partial Discharge) terutama membentuk hidrogen (H₂) dalam proporsi dominan (~80%–90% dari total gas terbakar). (Sumber: IEEE Std C57.104-2019, Klausul 5)</li>
    <li>Pemanasan berlebih pada minyak (thermal fault) menghasilkan etana (C₂H₆) pada suhu rendah-menengah dan etilena (C₂H₄) dalam jumlah besar di atas 500–700 °C. (Sumber: IEC 60599:2022)</li>
    <li>Busur listrik berenergi tinggi (arcing) ditandai oleh kemunculan asetilena (C₂H₂) disertai H₂; sedangkan pemanasan kertas selulosa menghasilkan karbon monoksida (CO) dan karbon dioksida (CO₂). (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TDCG = Total Dissolved Combustible Gas = H₂ + CH₄ + C₂H₆ + C₂H₄ + C₂H₂ + CO (dalam ppm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio CO₂ / CO sebagai indikator kertas selulosa: nilai normal umumnya antara 3 hingga 10; nilai di bawah 3 (atau CO₂/CO > 10 disertai CO tinggi) menandakan degradasi kertas serius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil DGA minyak trafo 60 MVA menunjukkan H₂ = 620 ppm, CH₄ = 140 ppm, C₂H₆ = 35 ppm, C₂H₄ = 190 ppm, C₂H₂ = 145 ppm, dan CO = 210 ppm. Total TDCG = 1.340 ppm. Kemunculan C₂H₂ tinggi (145 ppm) bersama H₂ (620 ppm) segera mengonfirmasi adanya busur listrik internal aktif. Latihan: Tentukan jenis gangguan dominan jika H₂ = 90 ppm, CH₄ = 280 ppm, C₂H₆ = 120 ppm, C₂H₄ = 540 ppm, C₂H₂ = 1 ppm, dan CO = 180 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi senyawa furan (2-FAL) untuk penentuan derajat polimerisasi kertas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penerapan rasio Rogers dan segitiga Duval pada Subbab 8C–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan transformator aman hanya karena nilai TDCG rendah padahal konsentrasi C₂H₂ sudah puluhan ppm.</p>
  </details>
  <details>
  <summary><h3>B. Ambang Batas Status Kondisi IEEE C57.104-2019 (Status 1, 2, dan 3)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan tabel batas konsentrasi 90th dan 95th percentile untuk mengklasifikasikan tingkat keparahan gangguan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEEE C57.104-2019 menggantikan batas lama dengan pendekatan statistik berbasis populasi trafo (persentil ke-90 dan ke-95) sesuai usia dan rasio O₂/N₂ minyak. (Sumber: IEEE Std C57.104-2019, Tabel 1–2)</li>
    <li>Status 1 menandakan kondisi normal operasi, Status 2 menandakan kehati-hatian (perlu pemantauan lebih sering dan diagnostik lanjutan), dan Status 3 menandakan indikasi gangguan aktif kritis. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Selain nilai mutlak (ppm), laju kenaikan harian/bulanan (delta ppm per bulan) menjadi indikator penentu utama pada trafo yang telah beroperasi lama. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>O₂ / N₂ ≤ 0,2 = kondisi minyak miskin oksigen (hermetis/bermembran); O₂ / N₂ > 0,2 = kondisi minyak kaya oksigen (open breather).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan umum IEEE C57.104-2019 untuk gas kritis C₂H₂ (persentil ke-90/95 pada O₂/N₂ ≤ 0,2, usia normal): di bawah 1–2 ppm termasuk normal (Status 1), kenaikan cepat menuju 7–20 ppm menuntut kewaspadaan tinggi/investigasi segera.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator bermembran (O₂/N₂ = 0,08) berusia 15 tahun mencatat lonjakan H₂ dari 45 ppm menjadi 320 ppm dalam 14 hari (laju naik ≈ 19,6 ppm/hari). Meskipun beberapa rasio masih sedang, laju kenaikan tajam memindahkannya ke zona investigasi darurat. Latihan: Mengapa rasio O₂/N₂ mempengaruhi nilai ambang batas CO dan CO₂ pada tabel IEEE C57.104-2019?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip klasifikasi status; angka tabel lengkap persentil wajib dirujuk langsung dari IEEE C57.104-2019.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data laju akumulasi gas Bab 4B ke klasifikasi risiko operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Masih menggunakan batas tetap IEEE C57.104 edisi 2008 tanpa memeriksa perbedaan klasifikasi rasio O₂/N₂ dan umur aset.</p>
  </details>
  <details>
  <summary><h3>C. Metode Rasio Rogers dan IEC 60599 untuk Diagnosis Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tiga rasio utama pasangan gas hidrokarbon untuk membedakan partial discharge, gangguan termal, dan busur listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode IEC 60599 memakai tiga rasio utama: C₂H₂/C₂H₄, CH₄/H₂, dan C₂H₄/C₂H₆. (Sumber: IEC 60599:2022, Tabel 1)</li>
    <li>Gangguan termal suhu tinggi (> 700 °C, kode T3) umumnya menunjukkan C₂H₂/C₂H₄ kurang dari 0,1, CH₄/H₂ > 1,0, dan C₂H₄/C₂H₆ > 4. (Sumber: IEC 60599:2022)</li>
    <li>Metode rasio hanya boleh diterapkan apabila minimal salah satu konsentrasi gas gangguan sudah melampaui batas normal/sensitivitas analitis agar pembagian dengan angka sangat kecil tidak menyesatkan. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R₁ = C₂H₂ / C₂H₄; R₂ = CH₄ / H₂; R₃ = C₂H₄ / C₂H₆.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi ringkas IEC 60599: PD → R₁ tak tentu/kecil, R₂ < 0,1; D1 (discharge rendah) → R₁ > 1, R₂ 0,1–0,5; D2 (discharge tinggi/arcing) → R₁ 0,6–2,5, R₃ > 2; T3 (termal > 700 °C) → R₁ < 0,2, R₃ > 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan data H₂ = 620, CH₄ = 140, C₂H₆ = 35, C₂H₄ = 190, dan C₂H₂ = 145 ppm, dihitung R₁ = 145/190 = 0,763; R₂ = 140/620 = 0,226; dan R₃ = 190/35 = 5,429. Kombinasi ini tepat mengarah pada kode D2 (High-Energy Discharge / Arcing). Latihan: Hitung ketiga rasio IEC 60599 untuk sampel H₂ = 80, CH₄ = 260, C₂H₆ = 50, C₂H₄ = 350, dan C₂H₂ = 4 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi penuh Rasio Doernenburg 4-rasio.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat diagnosis awal sebelum divalidasi secara grafis oleh Segitiga Duval di Subbab 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio C₂H₂/C₂H₄ ketika keduanya bernilai 0,5 ppm atau mendekati nol sehingga menghasilkan interpretasi gangguan palsu.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Grafis Segitiga Duval 1 (Duval Triangle 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan persentase relatif CH₄, C₂H₄, dan C₂H₂ pada koordinat terner Segitiga Duval untuk memastikan tipe gangguan internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segitiga Duval 1 menggunakan tiga gas utama (CH₄, C₂H₄, dan C₂H₂) yang selalu terjumlah menjadi 100% sehingga tidak pernah menghasilkan kasus 'tidak terklasifikasi'. (Sumber: IEC 60599:2022; Duval, M., 2002)</li>
    <li>Tujuh zona pada Segitiga Duval 1 meliputi: PD, T1 (< 300 °C), T2 (300–700 °C), T3 (> 700 °C), D1 (energi rendah), D2 (energi tinggi), dan DT (campuran termal dan elektrik). (Sumber: IEEE Std C57.104-2019, Lampiran D)</li>
    <li>Untuk gangguan yang melibatkan kertas selulosa atau kasus batas zona DT, insinyur dapat melengkapi analisis dengan Segitiga Duval 4/5 atau Pentagon Duval. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>%CH₄ = [CH₄ / (CH₄ + C₂H₄ + C₂H₂)] × 100%; demikian pula untuk %C₂H₄ dan %C₂H₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah plot: (1) pastikan total konsentrasi gas cukup di atas ambang normal, (2) hitung ketiga persentase hingga jumlahnya 100%, (3) tarik garis sejajar masing-masing sisi segitiga untuk menemukan titik temu di salah satu zona PD/T1/T2/T3/D1/D2/DT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari sampel DGA (CH₄ = 140, C₂H₄ = 190, C₂H₂ = 145 ppm), jumlah ketiganya = 475 ppm. Persentase relatif: %CH₄ = 29,5%, %C₂H₄ = 40,0%, dan %C₂H₂ = 30,5%. Titik ini jatuh tegas di dalam zona D2 (High-Energy Arcing), konsisten dengan hasil IEC 60599. Latihan: Hitung ketiga persentase Segitiga Duval untuk sampel CH₄ = 260, C₂H₄ = 350, dan C₂H₂ = 4 ppm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Segitiga Duval 1 untuk minyak mineral; transformator ester sintetis memakai tabel modifikasi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode konfirmasi utama sebelum menentukan jadwal uji elektrik offline pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Segitiga Duval untuk menilai apakah transformator 'normal' padahal segitiga ini dirancang hanya untuk mengklasifikasikan jenis gangguan setelah DGA melewati ambang abnormal.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi Komposisi Gas Bebas Buchholz dengan Gas Terlarut Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan proporsi gas di ruang Buchholz dengan hasil DGA minyak menggunakan koefisien kesetimbangan Ostwald.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan terjadi, gas ringan (H₂) terpisah cepat ke ruang bebas Buchholz sementara gas lebih berat (C₂H₄, C₂H₂) cenderung tertahan dalam fase cair minyak. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Jika perbandingan antara gas bebas dan gas terlarut sesuai dengan rasio Ostwald pada suhu operasi, gangguan kemungkinan besar berlangsung lambat dan mencapai kesetimbangan. (Sumber: IEC 60599:2022)</li>
    <li>Jika gas bebas Buchholz menunjukkan lonjakan gas gangguan jauh lebih besar dari prediksi kesetimbangan minyak, hal itu menandakan kejadian busur mendadak baru saja berlangsung dekat jalur pipa. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_gas = konsentrasi gas bebas (%); C_oil = konsentrasi gas terlarut dalam minyak (ppm v/v); k_i = koefisien kelarutan Ostwald.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi kesetimbangan ideal, konsentrasi teoretis gas di ruang bebas sebanding dengan C_oil / k_i (dengan koreksi rasio volume).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel minyak tercatat H₂ = 200 ppm (k ≈ 0,05) dan C₂H₄ = 200 ppm (k ≈ 1,8). Di ruang bebas Buchholz secara alami rasio H₂ terhadap C₂H₄ jauh lebih tinggi (~36 kali lipat rasio konsentrasi terlarutnya) meskipun keduanya diproduksi dalam volume sama. Latihan: Jelaskan mengapa hasil gas bebas yang didominasi N₂/O₂ tanpa H₂ cenderung mengarah ke kebocoran udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi difusi multi-fase dinamis di dalam belitan transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian kimia analitik Bab 7–8 sebelum beralih ke gangguan spesifik transformator pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung persen gas bebas Buchholz dengan persen gas terlarut minyak tanpa memperhitungkan perbedaan kelarutan masing-masing gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Deteksi Gangguan Internal Spesifik oleh Rele Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tanda khas (signature) berbagai kerusakan internal transformator yang ditangkap rele Buchholz: hubung singkat antar-lilitan, panas inti besi, sambungan kendor, dan kegagalan isolasi.</p>
  <details>
  <summary><h3>A. Hubung Singkat Antar-Lilitan (Turn-to-Turn Fault)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rele Buchholz lebih peka daripada rele diferensial 87T pada tahap awal hubung singkat antar-lilitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubung singkat satu atau beberapa lilitan menciptakan arus loop tertutup sangat besar secara lokal, tetapi perubahan arus primer pada terminal bushing mungkin hanya 1%–5%. (Sumber: IEEE Std C37.91-2021, Klausul 5.4)</li>
    <li>Karena panas dan busur lokal langsung menguraikan minyak dan isolasi kertas pembungkus lilitan, gelembung gas segera mengalir ke Buchholz jauh sebelum 87T bereaksi. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Bila tidak segera dipadamkan, gangguan antar-lilitan dapat berkembang cepat dalam hitungan detik menjadi busur antar-fasa yang memicu trip Buchholz Tahap 2 bersamaan dengan 87T. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turn-to-turn fault = hubung singkat antar-kawat belitan pada fasa yang sama; N_sc / N_tot = fraksi lilitan terhubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya panas lokal hubung singkat proporsional terhadap kuadrat arus loop lokal (I_loop² · R_turn); arus terminal luar kira-kira hanya meningkat sebanding dengan fraksi lilitan terhubung singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Belitan HV 150 kV memiliki 1.000 lilitan. Apabila 5 lilitan (0,5%) mengalami hubung singkat karena penuaan kertas, arus lokal dapat mencapai ribuan ampere yang segera menghasilkan ratusan cm³ gas C₂H₂/CO/H₂ dan memicu alarm Buchholz dalam beberapa menit, sementara arus luar belum melampaui pickup 87T sebesar 25%. Latihan: Gas kunci apa yang mengonfirmasi isolasi kertas pembungkus lilitan ikut terbakar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan induktansi bocor hubung singkat antar-lilitan secara rinci (FEM).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keunggulan Buchholz Bab 1B dengan pengujian lilitan SFRA/TTR pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka tidak beroperasinya rele diferensial 87T saat alarm Buchholz berbunyi berarti tidak ada gangguan belitan.</p>
  </details>
  <details>
  <summary><h3>B. Gangguan Inti Besi, Baut Kendor, dan Arus Sirkulasi (Core Faults)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri pemanasan lokal inti besi dan kegagalan isolasi baut inti dari pola alarm gas Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubung singkat antara inti besi laminasi dan tangki utama (multiple core grounds) membentuk loop arus pusar lokal yang memanaskan minyak di sekitar inti tanpa menaikkan arus beban. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Ciri khas DGA pada gangguan inti besi adalah kenaikan gas hidrokarbon termal (CH₄, C₂H₆, C₂H₄) yang stabil tanpa diikuti lonjakan besar CO/CO₂ kertas selulosa. (Sumber: IEC 60599:2022)</li>
    <li>Rele Buchholz dapat memberikan alarm berulang dengan selang waktu berminggu-minggu sebelum panas tersebut merusak isolasi belitan utama di dekat inti. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiple core ground = adanya lebih dari satu titik pentanahan pada laminasi inti besi transformator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konfirmasi utama: ukur arus tanah inti besi pada bushing pembumian inti (core ground link) saat operasi; arus normal umumnya < 0,1 A hingga beberapa ratus mA, sedangkan gangguan inti dapat mencapai puluhan ampere.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 150 kV, 60 MVA mengalami alarm Buchholz setiap 20 hari dengan DGA menunjukkan C₂H₄ = 420 ppm, CH₄ = 180 ppm, C₂H₂ < 1 ppm, dan CO tetap rendah. Pemeriksaan nilai tahanan isolasi core-to-tank menemukan hanya 2 Ω (seharusnya > 100 MΩ) akibat serpihan logam menjembatani inti ke tangki. Latihan: Mengapa kadar CO tetap rendah pada kasus gangguan inti besi murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pembongkaran inti besi di bengkel pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi identifikasi jenis gangguan DGA Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melepaskan pentanahan inti besi permanen saat operasi agar arus sirkulasi hilang, yang justru memicu percikan listrik elektrostatik di inti.</p>
  </details>
  <details>
  <summary><h3>C. Panas Berlebih pada Sambungan Konduktor dan Lead Belitan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi sambungan baut atau crimping lead kendor di dalam tangki minyak melalui gejala gas termal bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan kendor atau oksidasi pada terminal sadapan (tap lead) menaikkan resistansi kontak R_c sehingga menimbulkan kerugian panas lokal I²·R_c yang tinggi saat beban puncak. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Laju akumulasi gas pada Buchholz meningkat seiring kenaikan arus beban harian dan cenderung melambat pada malam hari saat beban rendah. (Sumber: IEC 60599:2022)</li>
    <li>Uji tahanan DC belitan (Winding Resistance Test) menggunakan jembatan Kelvin/mikro-ohmmeter merupakan alat verifikasi primer untuk menemukan fasa yang sambungannya memburuk. (Sumber: IEEE Std C57.152-2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_c = resistansi kontak sambungan (μΩ atau mΩ); Deviasi tahanan antar-fasa normal umumnya ≤ 1%–2%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan panas lokal P_loss = I_load² · R_c. Pada beban dua kali lipat, daya panas di titik sambungan kendor melonjak menjadi empat kali lipat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji tahanan belitan HV trafo 30 MVA menunjukkan fasa R = 0,412 Ω, fasa S = 0,413 Ω, dan fasa T = 0,449 Ω (+8,9% lebih tinggi). Ketidakseimbangan ini terkonfirmasi sebagai penyebab gas C₂H₄ tinggi di Buchholz akibat baut penghubung lead fasa T kendur. Latihan: Berapa persen kenaikan daya panas titik sambungan jika arus beban naik dari 60% menjadi 100% rating?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode perbaikan pengelasan brazing tembaga internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda gas termal ke prosedur diagnostik listrik di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan pengujian tahanan isolasi (megger) saja untuk mencari sambungan baut lead yang kendor, padahal megger tidak sensitif terhadap kenaikan resistansi kontak seri.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Busur Listrik Energi Tinggi dan Risiko Pecah Tangki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dinamika gelombang tekanan cepat akibat hubung singkat internal berenergi besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Busur listrik langsung di dalam minyak membangkitkan suhu plasma ribuan derajat yang menguapkan minyak secara eksplosif dalam beberapa milidetik. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Tekanan transien melaju dengan kecepatan suara di dalam minyak (~1.300–1.400 m/s) dan menembakkan gelombang minyak ke arah pipa konservator untuk menjatuhkan flap trip Buchholz. (Sumber: EN 50216-2:2002)</li>
    <li>Energi busur E_arc sebanding dengan V_arc · I_fault · t_clear sehingga pemutusan cepat oleh kombinasi Buchholz, 87T, dan SPR adalah kunci mencegah kebakaran transformator. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_arc = energi busur internal (kJ atau MJ); v_sound,oil ≈ 1.400 m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_arc ≈ V_arc · I_fault · t_clear. Penurunan waktu pembersihan dari 300 ms ke 60 ms memangkas energi ledakan menjadi seperlima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busur listrik internal dengan tegangan jatuh V_arc = 1.500 V dan arus I_fault = 12 kA yang diputus dalam t_clear = 0,08 s menghasilkan energi E_arc = 1.500 × 12.000 × 0,08 = 1.440 kJ (1,44 MJ), memicu lonjakan minyak berat dan pembukaan PRV sekaligus. Latihan: Hitung energi busur jika pemutusan terlambat menjadi 0,40 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan analisis ledakan struktur dinding tangki elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya pemeliharaan keandalan jalur trip 86T di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan kebocoran kecil pada gasket tutup tangki yang menjadi titik lemah saat terjadi lonjakan tekanan gangguan.</p>
  </details>
  <details>
  <summary><h3>E. Penurunan Level Minyak Akibat Kebocoran Tangki atau Radiator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan urutan kerja pelampung atas (alarm) dan pelampung bawah (trip) saat terjadi kehilangan minyak perlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebocoran katup kuras, gasket radiator, atau bushing yang tidak tertangani perlahan mengosongkan tangki konservator lalu mengosongkan ruang rele Buchholz. (Sumber: EN 50216-2:2002)</li>
    <li>Ketika minyak turun melewati pelampung atas, kontak alarm aktif terlebih dahulu sehingga operator memiliki waktu untuk menghentikan unit sebelum belitan terbuka ke udara. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Jika kebocoran berlanjut sampai ruang bawah rele kosong, pelampung bawah kehilangan gaya apung dan memicu trip darurat untuk mencegah flashover dielektrik di dalam tangki. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δh_leak = laju penurunan tinggi minyak (mm/hari); Low oil alarm = alarm level rendah konservator (umumnya mendahului alarm Buchholz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pengamanan kehilangan minyak: Level minyak konservator turun → Alarm Magnetic Oil Gauge (MOG) → Ruang Buchholz terisi udara → Alarm Buchholz Tahap 1 → Pelampung bawah turun → Trip Buchholz Tahap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Retaknya sambungan flensa radiator menyebabkan kebocoran 15 liter/jam. Tangki konservator 1.200 liter habis dalam sekitar 80 jam; alarm MOG aktif pada jam ke-65, diikuti alarm Buchholz pada jam ke-81 yang menghentikan unit secara aman sebelum belitan HV terekspos udara. Latihan: Mengapa pemeriksaan visual jendela Buchholz penting untuk membedakan kebocoran minyak dari akumulasi gas gangguan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengelasan perbaikan kebocoran dinding radiator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis gangguan internal sebelum beralih ke gangguan non-standar dan troubleshooting Bab 10–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan minyak sembarangan secara terus-menerus untuk membungkam alarm Buchholz tanpa menemukan titik kebocoran atau melakukan uji kadar air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rele Aliran Minyak OLTC (Oil Surge Relay) dan Pembanding Proteksi Gas Lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan rele Buchholz tangki utama dengan rele aliran minyak khusus kompartemen OLTC, Sudden Pressure Relay (SPR), dan perangkat DGPT2.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Rele Aliran Minyak (Oil Flow Relay) pada OLTC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kompartemen On-Load Tap Changer memerlukan rele aliran minyak khusus tanpa fungsi akumulasi gas alarm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompartemen diverter switch OLTC secara normal menghasilkan busur listrik kecil setiap kali berpindah posisi sadapan (tap), sehingga memproduksi gas dekomposisi secara kontinu. (Sumber: IEC 60214-1:2014)</li>
    <li>Karena gas normal selalu terbentuk, memasang fungsi alarm akumulasi gas seperti Buchholz tangki utama pada OLTC akan memicu alarm palsu terus-menerus. (Sumber: IEEE Std C37.91-2021, Klausul 5.4.3)</li>
    <li>Oleh karena itu OLTC memakai Oil Flow / Surge Relay (misal tipe RS 2001) yang hanya memiliki satu tahap TRIP cepat saat terjadi lonjakan aliran minyak abnormal akibat hubung singkat di dalam diverter. (Sumber: EMB Catalogue, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OLTC = On-Load Tap Changer; RS 2001 / Protective Relay = rele aliran minyak satu tahap khusus OLTC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan fungsional: Buchholz utama = Alarm gas + Trip surge; Oil Flow Relay OLTC = HANYA Trip surge (tanpa ruang pengumpul gas alarm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 150/20 kV beroperasi dengan rata-rata 40 kali perpindahan tap OLTC per hari. Gas normal dibuang ke atmosfer melalui pipa breather konservator OLTC tersendiri, sementara Oil Flow Relay DN 25 pada pipa OLTC disetel trip pada lonjakan 1,0 m/s dan langsung terhubung ke lockout 86T. Latihan: Apa bahaya jika seorang teknisi mengganti Oil Flow Relay OLTC dengan jumper bypass karena sering trip saat perpindahan tap?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pemeliharaan kontak diverter switch OLTC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pemisahan jalur konservator Bab 3D secara fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan keluaran kontak trip Oil Flow Relay OLTC ke kanal alarm saja sehingga ledakan di kompartemen OLTC tidak memutus daya transformator.</p>
  </details>
  <details>
  <summary><h3>B. Sudden Pressure Relay (SPR / ANSI 63P) untuk Transformator Besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip diafragma penyetimbang tekanan (equalizer orifice) pada SPR yang mendeteksi laju perubahan tekanan mendadak dP/dt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SPR (Rapid Pressure Rise Relay) dipasang pada dinding atau tutup tangki transformator untuk mendeteksi lonjakan laju kenaikan tekanan dP/dt akibat busur internal. (Sumber: IEEE Std C37.91-2021, Klausul 5.4.2)</li>
    <li>Lubang equalizer kecil menyamakan tekanan perlahan saat terjadi perubahan suhu beban normal sehingga SPR kebal terhadap ekspansi termal lambat. (Sumber: Qualitrol / IEEE C37.91 Guide)</li>
    <li>Pada transformator sealed tank tanpa konservator, SPR menjadi proteksi mekanis primer pengganti rele Buchholz. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>dP/dt = laju perubahan tekanan minyak atau gas dalam ruang pengaman (kPa/s atau psi/s); Seal-in relay = rele bantu pengunci kontak SPR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karakteristik tipikal SPR: tidak bekerja untuk kenaikan lambat (dP/dt kecil), namun trip dalam 10–30 ms ketika dP/dt melampaui ambang (misal 1,4–3,5 kPa/s atau ~0,2–0,5 psi/s pada minyak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan beban penuh menaikkan tekanan tangki secara perlahan sebesar 10 kPa selama 120 menit (dP/dt ≈ 0,0014 kPa/s), jauh di bawah ambang SPR sehingga aman. Sebaliknya, busur listrik dalam minyak menaikkan tekanan 30 kPa dalam 20 ms (dP/dt = 1.500 kPa/s) dan langsung memicu SPR trip. Latihan: Sebutkan satu keunggulan SPR dibandingkan rele Buchholz pada transformator 500 MVA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail kalibrasi pabrik diafragma SPR.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi hierarki proteksi mekanis Bab 5E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap SPR mampu mendeteksi kebocoran gas lambat insipien atau penurunan level minyak perlahan seperti Buchholz.</p>
  </details>
  <details>
  <summary><h3>C. Perangkat DGPT2 dan DMCR pada Transformator Distribusi Tertutup</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami integrasi deteksi gas, tekanan, dan dua tingkat suhu pada transformator hermetically sealed 20 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DGPT2 (Detection of Gas, Pressure, and Temperature) dipasang langsung di atas tutup transformator distribusi tersegel penuh tanpa tangki konservator. (Sumber: EN 50216-3:2002)</li>
    <li>Berbeda dari Buchholz, DGPT2 memantau tekanan statis ruang ekspansi hermetis, akumulasi gas pelampung tunggal, serta dua ambang suhu minyak (alarm dan trip). (Sumber: IEC 60076-22-1:2019)</li>
    <li>Karena kapasitasnya terbatas untuk transformator distribusi skala kecil-menengah (umumnya ≤ 2,5–3,15 MVA), DGPT2 tidak menggantikan Buchholz pada transformator transmisi 150 kV atau 500 kV. (Sumber: EN 50216-2/3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DGPT2 = perangkat terpadu gas, tekanan, dan 2 level suhu untuk trafo distribusi hermetis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi terintegrasi: (1) kontak akumulasi gas/kehilangan minyak, (2) kontak tekanan lebih tangki, (3) kontak suhu alarm, (4) kontak suhu trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator distribusi 20 kV/400 V, 1.600 kVA berpendingin minyak hermetis di ruang basement gedung menggunakan DGPT2 sebagai proteksi mekanis utamanya dengan alarm suhu 90 °C, trip suhu 100 °C, dan batas tekanan lebih 0,25 bar. Latihan: Mengapa DGPT2 tidak memiliki flap lonjakan aliran minyak seperti Buchholz DN 80?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain gardu beton distribusi 20 kV.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas penerapan rele Buchholz Bab 1C pada spektrum kapasitas trafo.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasang DGPT2 pada transformator tenaga 60 MVA berkonservator untuk menggantikan rele Buchholz dan rele suhu.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kepekaan Deteksi: Buchholz vs DGA Online vs 87T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan respons, jenis gangguan terdeteksi, dan biaya implementasi ketiga metode perlindungan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele diferensial (87T) sangat cepat (15–30 ms) untuk hubung singkat elektrik besar namun tidak sensitif terhadap panas lokal awal, degradasi inti, atau hubung singkat 1–2 lilitan. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rele Buchholz peka terhadap gangguan insipien penghasil gelembung gas maupun lonjakan minyak besar tanpa bergantung pada akurasi CT. (Sumber: EN 50216-2:2002)</li>
    <li>Monitor DGA online terus-menerus mendeteksi gas terlarut pada level ppm jauh sebelum gelembung bebas terbentuk, sehingga menjadi sistem peringatan dini terbaik bagi transformator kritis. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DGA online = pemantauan gas terlarut otomatis secara real-time di lokasi gardu induk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tingkat kecepatan deteksi (cepat ke lambat): 87T (15–30 ms) → SPR (15–30 ms) → Buchholz Surge (50–100 ms) → Buchholz Alarm (jam–hari) → DGA Online (dini pada ppm rendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada transformator interbus 500/150 kV, monitor DGA online mendeteksi kenaikan H₂ dari 20 ppm ke 85 ppm tiga minggu sebelum jumlah gas bebas mencukupi untuk memicu alarm Buchholz. Kombinasi ketiga lapis (87T + Buchholz + DGA online) memberikan perlindungan terbaik. Latihan: Lengkapi alasan mengapa monitor DGA online tidak dapat menggantikan fungsi trip cepat Buchholz Tahap 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis biaya siklus hidup (LCC) sensor DGA online.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan posisi komplementer proteksi gas di dalam ekosistem proteksi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutus fungsi trip Buchholz karena menganggap transformator sudah dipasangi monitor DGA online berbiaya mahal.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Rele Buchholz pada Reaktor Shunt Berendam Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip proteksi gas Buchholz pada reaktor shunt (shunt reactor) 150 kV dan 500 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaktor shunt berendam minyak memiliki tangki konservator dan konstruksi pipa miring yang serupa dengan transformator daya sehingga turut memakai rele Buchholz. (Sumber: IEEE Std C37.109-2006)</li>
    <li>Karena arus listrik reaktor shunt sangat induktif dan hubung singkat antar-lilitan hanya mengubah impedansi sedikit, rele Buchholz menjadi proteksi utama yang sangat vital bagi reaktor. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Getaran magnetik kontinu (100 Hz pada sistem 50 Hz) pada celah udara inti reaktor menuntut pemasangan rele Buchholz reed switch berketahanan getaran tinggi. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shunt reactor = reaktor kompensasi daya reaktif induktif pada saluran transmisi tegangan tinggi/ekstra tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan instalasi reaktor: gunakan kemiringan pipa 3°–5°, DN sesuai kapasitas MVAR (umumnya DN 50–80), dan dudukan anti-getaran guna mencegah maloperasi kontak reed.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reaktor shunt 500 kV, 100 MVAR dilengkapi rele Buchholz DN 80 reed switch dengan ambang surge 1,5 m/s (lebih tahan getaran dibanding 1,0 m/s) serta dipadukan dengan proteksi diferensial 87R dan proteksi arus urutan nol. Latihan: Mengapa rele Buchholz sangat diandalkan pada gangguan antar-lilitan reaktor shunt?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan proteksi diferensial reaktor (87R).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup spektrum aplikasi peralatan berendam minyak sebelum masuk ke pengujian & troubleshooting di Bab 11–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rele Buchholz sakelar merkuri lama pada reaktor shunt bergetaran tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengujian Komisioning dan Uji Fungsi Rele Buchholz Sebelum Energisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur verifikasi fisik, injeksi udara ruang gas, penekanan flap mekanis, dan pemeriksaan kontinuitas kontak menuju SCADA dan 86T.</p>
  <details>
  <summary><h3>A. Inspeksi Mekanis Awal, Orientasi Panah, dan Pembersihan Pipa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rele Buchholz terpasang benar secara mekanis tanpa kotoran sisa pengelasan maupun sumbatan pelampung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panah arah aliran pada bagian atas bodi rele WAJIB menunjuk ke arah tangki konservator bukan ke arah tangki utama. (Sumber: EN 50216-2:2002)</li>
    <li>Kunci pengaman transportasi internal (transit pin / locking screw) wajib dilepas dan diverifikasi sebelum transformator diisi minyak penuh. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Seluruh serpihan logam atau residu las dari pemasangan pipa konservator harus dibersihkan agar tidak mengganjal gerak pelampung maupun baffle. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transit pin = baut/pengunci mekanis sementara selama pengiriman agar pelampung tidak patah akibat guncangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist inspeksi awal: (1) ukuran DN sesuai desain, (2) panah arah menuju konservator, (3) kemiringan pipa 2°–5°, (4) kedua katup isolasi terbuka penuh, (5) transit pin terlepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat komisioning trafo 30 MVA baru, uji injeksi udara gagal menggerakkan pelampung alarm. Pemeriksaan tutup kaca menemukan pengunci plastik transportasi pabrik belum dilepas oleh kontraktor instalasi. Latihan: Apa dampak jika transit pin dibiarkan terpasang saat transformator mulai dienergisasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian aliran minyak di rig pabrik pembuat rele (FAT).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat instalasi Bab 3 dengan verifikasi awal lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan jendela kaca setelah pengisian minyak vakum sehingga kantung udara besar tetap terjebak di atas pelampung.</p>
  </details>
  <details>
  <summary><h3>B. Uji Akumulasi Gas (Air Injection Test) untuk Verifikasi Alarm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginjeksi volume udara bersih terukur ke katup uji atas untuk memvalidasi volume pemicu kontak alarm Tahap 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian pneumatik menggunakan pompa tangan atau syringe besar berkapasitas 100–500 cm³ untuk mendorong udara bersih ke ruang atas rele secara bertahap. (Sumber: EN 50216-2:2002)</li>
    <li>Volume udara saat kontak alarm menutup wajib dicatat dan dibandingkan terhadap nilai referensi pabrikan (umumnya 200–300 cm³). (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Setelah kontak alarm terbukti bekerja dan tampil di annunciator serta SCADA, seluruh udara uji wajib dibuang sempurna hingga minyak keluar tanpa gelembung. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_alarm,meas = volume udara terukur saat kontak alarm menutup (cm³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas verifikasi: pastikan V_alarm,meas berada di dalam rentang spesifikasi nameplate/katalog rele (misal 250 cm³ ±50 cm³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 150/20 kV, teknisi menyuntikkan udara perlahan dengan syringe 500 cm³; kontak alarm menutup tepat pada angka 245 cm³ dan indikator annunciator 'Buchholz Stage 1' menyala dalam 0,5 s. Udara kemudian dibuang hingga minyak jernih keluar dari bleed valve. Latihan: Mengapa pengujian udara tidak boleh memakai kompresor bertekanan tinggi langsung tanpa regulator?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji komposisi kimia gas.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi mekanisme pelampung atas Bab 2A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuang kembali udara hasil pengujian injeksi sehingga beberapa jam pasca-energisasi alarm langsung berbunyi lagi.</p>
  </details>
  <details>
  <summary><h3>C. Uji Mekanis Trip (Test Button / Pin) dan Uji Simulasi Pengosongan Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kontak trip Tahap 2 bekerja andal hingga menggerakkan lockout 86T dan membuka seluruh pemutus tenaga transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penekanan tombol uji mekanis (test button) secara penuh menekan baffle/pelampung bawah untuk menutup kontak trip Tahap 2. (Sumber: EN 50216-2:2002)</li>
    <li>Uji fungsi harus dilakukan ujung-ke-ujung (end-to-end trip test) sampai koil 86T bekerja, seluruh PMT HV/LV terbuka, dan sinyal alarm SCADA tercatat di SOE. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Saat pemeliharaan besar dengan izin pengurasan terbatas, penurunan minyak di dalam bodi rele memverifikasi bahwa pelampung bawah jatuh bebas tanpa macet. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>End-to-end test = uji fungsional lengkap dari pemicu mekanis sensor sampai pembukaan fisik PMT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan uji aman: (1) pastikan PMT bebas beban dan terisolasi dari bus bertegangan sesuai PTW, (2) tekan test button hingga 86T latch, (3) verifikasi kontak PMT HV dan LV benar terbuka, (4) reset 86T setelah indikasi dicatat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian tahunan trafo 60 MVA menemukan tombol uji Buchholz berhasil menggerakkan 86T dan membuka PMT 20 kV, namun PMT 150 kV gagal membuka. Pemeriksaan menemukan satu kawat keluaran kontak 86T menuju koil trip 150 kV kendor di terminal blok. Latihan: Apa bahaya jika pengujian hanya memeriksa bunyi klik sakelar reed menggunakan multimeter di kotak terminal rele?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji waktu mekanis PMT (breaker timing).</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi penuh skema pengawatan DC dan lockout 86T Bab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji tombol trip dengan cara men-jumper terminal kotak hubung tanpa pernah menguji gerak mekanis pelampung dan sakelar reed internalnya.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Kestabilan saat Start Pompa Pendingin (OFAF Circulation Test)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan aliran minyak sirkulasi paksa pompa pendingin pada kondisi operasi maksimum tidak memicu trip palsu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh grup pompa pendingin minyak (OFAF) dinyalakan satu per satu maupun serentak ketika minyak masih bersuhu ambien (viskositas lebih tinggi). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pengujian dingin ini merupakan kondisi paling berat (worst case) karena gaya seret viskositas pada flap trip berada di titik maksimum. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Tidak boleh muncul kontak alarm atau trip selama minimal 30 menit operasi sirkulasi penuh sebelum transformator diizinkan berbeban. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Worst-case cold start = pengaktifan pompa minyak paksa pada suhu minyak rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator lulus: tidak ada gelembung udara masuk ke ruang Buchholz, tidak ada getaran pipa berlebihan, dan nol sinyal false pickup pada kontak reed.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah proses oil treatment selesai pada trafo 100 MVA OFAF, seluruh 4 pompa dijalankan serentak selama 1 jam pada suhu minyak 30 °C. Jendela Buchholz tetap penuh tanpa gelembung dan log SOE mencatat nol kejadian alarm. Latihan: Mengapa uji start pompa pada suhu minyak dingin lebih ketat daripada pada suhu operasi 70 °C?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran debit aliran radiator dengan flow meter ultrasonik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji secara langsung kekebalan terhadap efek viskositas Bab 5C dan getaran Bab 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan komisioning tanpa menguji skenario start serentak pompa pendingin pasca-penggantian rele.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pelepasan Komisioning (Pre-Energization Checklist)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun formulir persetujuan akhir kesiapan proteksi Buchholz sebelum penutupan PMT pertama kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulir pelepasan komisioning memastikan tidak ada jumper uji tertinggal, isolasi kabel > 10 MΩ, katup isolasi terbuka penuh, dan seluruh udara uji telah dibuang. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemeriksaan silang antara tim mekanik trafo, tim proteksi sekunder, dan operator SCADA meminimalkan risiko kesalahan manusia saat energisasi. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Dokumen bertanda tangan disimpan bersama berkas baseline DGA minyak awal (fingerprinting sebelum energisasi). (Sumber: IEC 60567:2023)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-energization = tahap verifikasi akhir sebelum tegangan tinggi pertama kali diberikan; Baseline DGA = sampel nol awal minyak baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>5 Poin Wajib Verifikasi Akhir: (1) Katup isolasi Open & tersegel, (2) Bleed valve tertutup rapat tanpa rembesan, (3) Terminal box IP65 tertutup kencang, (4) Resistansi isolasi DC lulus, (5) Trip 86T & SCADA normal tanpa alarm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tahap finalisasi, insinyur menemukan satu jumper uji pada terminal alarm Buchholz masih terpasang di panel marshalling kiosk sehingga status alarm tidak akan pernah masuk ke SCADA. Daftar periksa menangkap kesalahan tersebut sebelum energisasi. Latihan: Sebutkan 2 alasan penting mengapa sampel minyak DGA awal (zero baseline) wajib diambil sebelum transformator baru dienergisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen aset tingkat korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup prosedur komisioning sebelum masuk ke analisis gangguan & troubleshooting di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas kunci gembok pengaman tanpa mengembalikan sakelar MCB DC proteksi mekanis ke posisi ON.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Troubleshooting Alarm dan Trip Palsu Rele Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan matriks diagnosis sistematis untuk membedakan gangguan internal nyata dari pemicu palsu seperti udara terjebak, kebocoran DC, gempa bumi, dan kerusakan kontak.</p>
  <details>
  <summary><h3>A. Matriks Keputusan Pasca-Trip Buchholz Tahap 2 (Larangan Energisasi Ulang)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan tegas mengapa transformator yang trip oleh Buchholz Tahap 2 dilarang dienergisasi ulang sebelum investigasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari saluran transmisi udara (SUTT) yang gangguannya mayoritas temporer, gangguan internal transformator bersifat permanen dan destruktif. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Energisasi ulang transformator pasca-trip Buchholz tanpa pengujian dapat memicu ledakan tangki, kebakaran minyak, dan kerusakan total inti/belitan. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Pemeriksaan wajib sebelum keputusan lanjut meliputi: cek gas bebas & DGA minyak, tahanan isolasi (IR/PI), rasio lilitan (TTR), tahanan DC belitan, dan pemeriksaan visual bodi tangki/PRV. (Sumber: IEEE Std C57.152-2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PI = Polarization Index (R_10min / R_1min); TTR = Transformer Turns Ratio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur tegas pasca-trip Stage 2: Kunci 86T → JANGAN re-energize → Periksa visual PRV & jendela gas → Ambil sampel gas & DGA → Uji listrik offline (IR, TTR, WR, SFRA) → Evaluasi tim proteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah trafo 30 MVA trip oleh Buchholz Tahap 2 pukul 14:00 WIB. Operator menahan diri untuk tidak mencoba re-close. Uji gas menemukan C₂H₂ = 210 ppm dan uji TTR menemukan deviasi 4,8% pada fasa S. Keputusan menahan energisasi mencegah ledakan besar. Latihan: Mengapa fitur Auto-Reclose (79) selalu wajib diblokir total oleh lockout 86T transformator?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pemadaman kebakaran minyak transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan keselamatan paling fundamental dalam investigasi operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap trip Buchholz sebagai gangguan sementara akibat getaran lalu segera menormalisasi 86T dan menutup PMT kembali.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Alarm Palsu Pasca-Oil Filtration atau Penggantian Bushing</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan menghilangkan kantung udara sisa yang keluar bertahap setelah pekerjaan perawatan minyak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasca-filtrasi minyak, penggantian bushing, atau perbaikan radiator, kantung udara mikro sering terperangkap di lekukan sirip radiator maupun celah kertas belitan. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Saat transformator mulai panas berbeban, udara yang terperangkap memuai dan naik ke ruang Buchholz sehingga memicu alarm Tahap 1 dalam 24–72 jam pertama. (Sumber: EN 50216-2:2002)</li>
    <li>Verifikasi sifat gas (tidak berwarna, tidak berbau, dominan N₂/O₂ tanpa gas hidrokarbon gangguan) diperlukan sebelum menyatakan alarm berasal dari udara sisa. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vacuum oil filling = pengisian minyak di bawah tekanan vakum untuk mencegah kantung udara terperangkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola khas udara sisa: volume gas menurun drastis pada setiap kejadian alarm berikutnya hingga berhenti sama sekali setelah 2–3 kali bleeding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 60 MVA selesai menjalani rekondisi oli. Pada hari ke-1 terkumpul 250 cm³ gas bening (N₂ 78%, O₂ 21%, H₂ < 5 ppm). Hari ke-2 terkumpul 180 cm³ gas sama. Hari ke-5 hanya 30 cm³, lalu berhenti total. Latihan: Tindakan apa yang wajib dilakukan jika pada hari ke-5 laju gas justru naik menjadi 250 cm³ per 6 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoperasian mesin purifier vakum minyak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat kelarutan gas Bab 4E dengan praktik pasca-pemeliharaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung me-reset dan membuang gas tanpa melakukan uji DGA minyak pasca-rekondisi untuk memastikan tidak ada gangguan baru.</p>
  </details>
  <details>
  <summary><h3>C. Trip Palsu Akibat Getaran Seismik (Gempa Bumi) dan Korosi Kontak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh percepatan tanah gempa serta kerusakan mekanis reed/merkuri terhadap false trip Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gempa bumi menghasilkan gelombang percepatan horizontal dan vertikal yang sanggup mengguncang minyak dan memiringkan sakelar merkuri lama hingga menutup kontak trip. (Sumber: EN 50216-2:2002)</li>
    <li>Pergantian ke tipe magnetic reed switch modern dengan orientasi pegas penahan dan kelas aliran 1,5 m/s secara signifikan menekan angka trip palsu seismik. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Pada kontak merkuri atau reed tua yang kemasukan kelembapan, jembatan oksidasi/karat di terminal juga dapat menimbulkan alarm palsu atau kegagalan menutup. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PGA = Peak Ground Acceleration (percepatan tanah puncak saat gempa, satuan g).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pasca-gempa: (1) pastikan tidak ada kebocoran bushing/flensa, (2) cek tidak ada gas di jendela Buchholz, (3) pastikan tidak ada relay elektrik (87T/64REF) yang ikut aktif, (4) lakukan DGA minyak cepat bila gempa cukup kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gempa berkekuatan sedang mengguncang wilayah gardu induk sehingga dua transformator tua bersakelar merkuri trip serentak oleh Buchholz Stage 2, sementara tiga transformator baru bersakelar reed switch tetap beroperasi normal tanpa trip. Latihan: Apa dua keuntungan teknis mengganti rele merkuri tua menjadi rele reed switch pada wilayah rawan gempa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain fondasi tahan gempa (seismic base isolation) transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemilihan teknologi kontak Bab 2C dengan mitigasi risiko geografis Indonesia.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan trip saat gempa pasti 'false trip' tanpa terlebih dahulu memeriksa integritas bushing, kebocoran minyak, dan keberadaan gas gangguan.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Kebocoran Air Kotak Terminal dan Hubung Singkat Kabel DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan trip elektrik akibat kabel kontrol rusak dari aktivasi mekanis pelampung Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda khas trip akibat hubung singkat air di kotak terminal adalah munculnya indikator 'Buchholz Trip' di annunciator padahal jendela kaca penuh minyak jernih dan 87T tidak aktif. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pengukuran resistansi isolasi inti kabel kontrol terhadap tanah langsung menunjukkan penurunan tajam (< 0,1 MΩ) saat terjadi peresapan air hujan. (Sumber: IEC 60255-27:2013)</li>
    <li>Penggunaan kelenjar kabel IP65 yang kencang, gasket silikon utuh, dan pemanas anti-kondensasi (bila perlu di marshalling kiosk) mencegah terulangnya kejadian. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Moisture ingress = masuknya air atau uap lembap ke ruang terminal kelistrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) ukur tegangan +DC/E dan −DC/E, (2) lepas kabel dari terminal Buchholz dan uji isolasi 500 VDC, (3) periksa fisik blok terminal dari bekas percikan atau lumut air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah hujan deras disertai angin, trafo 150 kV trip dengan indikasi Buchholz Stage 2. Inspeksi visual menunjukkan bodi rele penuh minyak jernih tanpa gas dan tidak ada bau terbakar. Membuka kotak terminal menemukan genangan air 2 cm akibat karet seal hilang dan resistansi isolasi terminal trip turun menjadi 45 kΩ. Latihan: Mengapa kebocoran air lebih mudah memicu trip pada sistem DC yang sudah memiliki satu titik earth fault di panel lain?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar desain penangkal petir gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemeliharaan kotak terminal Bab 2E dengan evaluasi lapangan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengeringkan kotak terminal dengan hair dryer tanpa mengganti gasket yang sudah getas atau meluruskan kabel tanpa drip loop.</p>
  </details>
  <details>
  <summary><h3>E. Alur Sistematis Root Cause Analysis (RCA) Gangguan Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pohon logika investigasi dari indikasi awal hingga penentuan tindakan perbaikan permanen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RCA menggabungkan bukti mekanis (jendela gas, PRV, katup), bukti kimia (gas bebas, DGA minyak), bukti elektrik (SOE, 87T, IR/TTR/WR/SFRA), dan riwayat operasi (beban, petir, pompa). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Penyusunan kronologi kejadian per milidetik hingga per hari mencegah bias kesimpulan prematur akibat faktor tunggal yang kebetulan muncul bersamaan. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Hasil RCA didokumentasikan ke basis data keandalan aset untuk memperbarui jadwal pemeliharaan dan spesifikasi pengadaan unit pengganti. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RCA = Root Cause Analysis (analisis akar masalah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan RCA: (1) Amankan unit & data awal, (2) Pisahkan penyebab mekanis/DC vs gangguan internal nyata, (3) Verifikasi dengan data DGA dan uji elektrik, (4) Rumuskan tindakan korektif & preventif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator mencatat 3 kali alarm dalam 2 bulan. RCA mengungkap: jendela gas terisi 250 cm³ gas bening, DGA menunjukkan N₂/O₂ naik tajam tanpa H₂/C₂H₂, dan pompa pendingin #1 menunjukkan rembesan kecil pada mechanical seal sisi hisap. Akar masalah adalah udara terhisap ke sistem oli melalui seal pompa yang aus. Latihan: Buat urutan 4 langkah pemeriksaan pertama jika terjadi alarm Buchholz disertai bau menyengat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format investigasi hukum atau klaim asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar keputusan perbaikan dan pengujian listrik lanjutan di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan investigasi begitu gejala hilang sementara tanpa menggali akar penyebab masuknya udara atau sumber panas lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Listrik Pendamping Pasca-Indikasi Rele Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rangkaian uji listrik offline (IR/PI, TTR, Winding Resistance, Tan Delta, SFRA) yang digunakan untuk mengonfirmasi lokasi dan tingkat kerusakan internal setelah alarm atau trip Buchholz.</p>
  <details>
  <summary><h3>A. Pengujian Tahanan Isolasi (IR), Indeks Polarisasi (PI), dan Tan Delta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesehatan dielektrik utama belitan terhadap inti/tangki serta tingkat penuaan dan kelembapan isolasi kertas-minyak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tahanan isolasi (Insulation Resistance / IR) menggunakan tegangan DC (umumnya 5 kV untuk belitan HV dan 2,5 kV/1 kV untuk LV) mendeteksi jembatan karbon, kebocoran kelembapan, atau kontak langsung ke tanah. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Nilai Polarization Index (PI = R_10min / R_1min) di bawah 1,3–1,5 pada transformator minyak mengindikasikan isolasi basah atau terkontaminasi produk degradasi. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Pengukuran Capacitance dan Tan Delta (Power Factor / Dissipation Factor) pada 10 kV AC lebih sensitif terhadap degradasi termal menyeluruh maupun kerusakan kertas lokal dibandingkan megger DC. (Sumber: IEC 60076-18)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IR = Insulation Resistance (MΩ atau GΩ); PI = R_10min / R_1min; tan δ = faktor disipasi dielektrik (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria umum: tan δ isolasi minyak-kertas sehat baru biasanya ≤ 0,5% pada 20 °C; nilai > 1,0%–1,5% memerlukan evaluasi lanjutan dan koreksi suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah trip Buchholz, uji IR sisi HV-E hanya terbaca 120 MΩ dengan PI = 1,05 (sebelumnya 4.500 MΩ dan PI = 2,1). Ditambah tan δ CH naik menjadi 2,8%, data ini memastikan isolasi belitan utama mengalami kerusakan berat atau basah terkontaminasi. Latihan: Mengapa nilai IR wajib dikoreksi terhadap suhu minyak saat pengukuran dibandingkan dengan data komisioning awal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ketahanan tegangan impuls petir di pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji saringan awal paling cepat pasca-trip Buchholz.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil megger tinggi otomatis menjamin tidak adanya hubung singkat antar-lilitan di dalam fasa yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Uji Rasio Transformasi (TTR) dan Arus Eksitasi (Excitation Current)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi hubung singkat antar-lilitan dan kelainan magnetik inti besi melalui pengukuran rasio tegangan dan arus tanpa beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji TTR (Transformer Turns Ratio) membandingkan rasio tegangan terukur terhadap rasio nameplate pada setiap posisi tap; batas deviasi maksimum IEEE C57.152 adalah ±0,5%. (Sumber: IEEE Std C57.152-2013, Klausul 7.2)</li>
    <li>Uji Arus Eksitasi (Excitation Current) satu fasa pada tegangan uji 10 kV (atau lebih rendah) sangat peka mendeteksi hubung singkat 1–2 lilitan maupun gangguan inti besi yang memicu gas Buchholz. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Pada transformator tiga fasa inti tiga kaki (three-legged core), fasa tengah (S/B) secara alami memiliki arus eksitasi lebih rendah daripada dua fasa tepi (R dan T) karena jalur fluks magnetik lebih pendek. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TTR_err = [(TTR_meas − TTR_nameplate) / TTR_nameplate] × 100%; pola tipikal arus eksitasi: Tinggi–Rendah–Tinggi (R ≈ T > S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pola berubah menjadi Rendah–Tinggi–Tinggi atau salah satu fasa melonjak tajam dibandingkan dua fasa lain maupun data historis, curigai hubung singkat lilitan atau kerusakan inti pada fasa tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 150/20 kV, arus eksitasi fasa R = 24,5 mA, fasa S = 17,2 mA, dan fasa T = 98,4 mA (normalnya ≈ 24,8 mA). Bersamaan dengan deviasi TTR fasa T sebesar +1,2% dan gas C₂H₂ tinggi di Buchholz, fasa T terkonfirmasi mengalami hubung singkat antar-lilitan. Latihan: Apa pola normal arus eksitasi untuk tiga kaki inti transformator tiga fasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi diagnostik pasca-Buchholz; tidak membahas protokol kalibrasi alat uji TTR.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelemahan uji megger terhadap gangguan hubung singkat internal fasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai arus eksitasi fasa tengah yang lebih kecil sebagai tanda gangguan karena mengharapkan ketiga fasa bernilai sama persis.</p>
  </details>
  <details>
  <summary><h3>C. Uji Tahanan DC Belitan (Winding Resistance) untuk Sambungan Panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sambungan lead kendur, oksidasi kontak OLTC, atau kawat putus yang memicu pembentukan gas termal di Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tahanan DC menggunakan metode injeksi arus searah stabil (metode jembatan/Kelvin 4-wire) untuk mengukur resistansi belitan secara presisi hingga mikro-ohm. (Sumber: IEEE Std C57.152-2013, Klausul 7.1)</li>
    <li>Karena resistansi tembaga berubah terhadap suhu, seluruh nilai terukur harus dikonversi ke suhu referensi 75 °C sebelum dibandingkan antar-fasa maupun data pabrik. (Sumber: IEC 60076-1)</li>
    <li>Perbedaan tahanan antar-fasa normal umumnya tidak melebihi 1%–2%; penyimpangan di atas 3%–5% sangat kuat mengindikasikan kontak tap atau sambungan baut kendor. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_75 = R_meas × [(235 + 75) / (235 + T_meas)] untuk belitan tembaga (konstanta 225 untuk aluminium).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deviasi antar-fasa (%) = [(R_max − R_min) / R_avg] × 100%. Lakukan pengujian pada seluruh posisi tap jika dicurigai masalah kontak OLTC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran tahanan belitan tembaga HV pada suhu minyak 35 °C memberi hasil fasa R = 0,400 Ω, S = 0,401 Ω, dan T = 0,425 Ω. Dikonversi ke 75 °C: R_75(R) = 0,400 × (310/270) = 0,459 Ω; R_75(T) = 0,425 × (310/270) = 0,488 Ω (deviasi +6,2%). Kontak sadapan fasa T menjadi titik panas utama penyebab gas etilena Buchholz. Latihan: Konversikan nilai terukur 0,320 Ω pada suhu 30 °C ke suhu referensi 75 °C untuk belitan tembaga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail demagnetisasi inti pasca-injeksi arus searah (yang wajib dilakukan sebelum uji SFRA atau energisasi).</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi diagnosis gangguan termal Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan uji Sweep Frequency Response Analysis (SFRA) tepat sesudah uji Winding Resistance tanpa mendemagnetisasi inti besi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Sweep Frequency Response Analysis (SFRA) untuk Deformasi Mekanis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi pergeseran geometri belitan atau kerusakan inti akibat lonjakan arus hubung singkat yang menyertai alarm Buchholz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SFRA membandingkan respons transfer frekuensi (20 Hz hingga 2 MHz) belitan transformator saat ini terhadap sidik jari (fingerprint) awal atau antar-fasa serupa. (Sumber: IEC 60076-18:2012)</li>
    <li>Pergeseran puncak resonansi pada frekuensi rendah (20 Hz–2 kHz) biasanya mengindikasikan masalah inti besi atau hubung singkat lilitan; frekuensi menengah-tinggi (20 kHz–500 kHz) mengindikasikan deformasi mekanis belitan. (Sumber: CIGRE Technical Brochure 342, 2008)</li>
    <li>SFRA bersifat sangat sensitif namun tidak bersifat destruktif sehingga menjadi pilihan utama sebelum memutuskan pembukaan tutup tangki (untanking). (Sumber: IEEE Std C57.149-2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SFRA = Sweep Frequency Response Analysis; Fungsi transfer (dB) = 20 · log₁₀(V_out / V_in).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip evaluasi komparasi: (1) time-based (bandingkan terhadap data komisioning trafo sama), (2) phase-based (bandingkan R, S, T), (3) type-based (bandingkan unit kembar sejenis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasca-trip Buchholz akibat through-fault besar, kurva SFRA fasa S pada rentang 40–200 kHz bergeser turun 6 dB dibandingkan fingerprint komisioning. Ini mengonfirmasi adanya pergeseran aksial kumparan yang membutuhkan inspeksi fisik internal. Latihan: Mengapa pengujian SFRA selalu dijalankan dalam kondisi inti bebas magnetisasi sisa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan rangkaian ekivalen RLC terdistribusi belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi mekanis pasca-gangguan through-fault Bab 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kurva SFRA trafo dengan posisi tap berbeda atau tanpa menghubungkan pentanahan kabel koaksial sependek mungkin ke flensa bushing.</p>
  </details>
  <details>
  <summary><h3>E. Keputusan Inspeksi Internal (Untanking) vs Pemulihan Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kriteria keputusan teknis dan keselamatan sebelum membuka tutup tangki transformator di lapangan atau bengkel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan membuka tutup tangki (internal inspection / untanking) diambil hanya apabila bukti gabungan DGA dan uji elektrik memastikan adanya kerusakan fisik lokal yang tidak dapat diatasi dengan purifikasi minyak. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Sebelum personel memasuki tangki transformator yang dikuras, wajib dilakukan pengujian gas berbahaya (CO, H₂, O₂ minimum 19,5%) sesuai prosedur ruang terbatas (confined space). (Sumber: PUIL 2020 / K3 Ruang Terbatas)</li>
    <li>Bila kerusakan berada di belitan utama, inti, atau isolasi internal yang parah, transformator umumnya harus dikirim ke bengkel pembuat (workshop) untuk rewinding dan oven pengeringan vakum. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untanking = pembukaan tutup tangki atau pengangkatan inti-belitan keluar dari tangki; Confined space = ruang terbatas berpotensi bahaya atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks tindakan akhir: DGA udara saja + uji listrik normal → purifikasi & monitor; DGA termal ringan + WR normal → monitor intensif & batasi beban; DGA C₂H₂ tinggi + TTR/SFRA/WR gagal → untanking/kirim bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator 60 MVA menunjukkan deviasi WR +6,2% pada fasa T dan DGA T3 namun SFRA dan IR normal. Keputusan untanking terarah di lokasi berhasil menemukan baut tap lead fasa T yang kendur, dikencangkan ulang, diberi minyak kering, dan kembali beroperasi normal. Latihan: Sebutkan 2 syarat keselamatan atmosfer wajib sebelum teknisi boleh masuk ke dalam tangki transformator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian biaya perbaikan workshop atau analisis penggantian aset.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian investigasi teknis sebelum beralih ke pemeliharaan preventif Bab 14–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka tutup tangki transformator di bawah cuaca hujan atau kelembapan tinggi tanpa tenda pelindung sehingga isolasi kertas menyerap uap air bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemeliharaan Preventif dan Inspeksi Berkala Rele Buchholz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan jadwal pemeliharaan rutin, pembersihan jendela kaca, pencegahan kebocoran gasket, dan kriteria penggantian unit rele Buchholz.</p>
  <details>
  <summary><h3>A. Jadwal Inspeksi Visual Rutin (Harian, Bulanan, dan Tahunan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist pemeriksaan fisik rele Buchholz tanpa memadamkan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan visual mingguan/bulanan mencakup: ketinggian minyak di jendela kaca (harus penuh tanpa gelembung), warna kaca, tanda rembesan minyak pada flensa, serta kondisi gasket kotak terminal. (Sumber: EN 50216-2:2002)</li>
    <li>Jendela pengamatan yang tertutup debu tebal atau lumut dibersihkan dengan kain lembap non-pelarut agar pembacaan volume gas tetap jelas saat kondisi darurat. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pengujian fungsi mekanis (tombol uji & injeksi udara) serta verifikasi rangkaian trip 86T umumnya dilakukan bersamaan dengan jadwal pemadaman tahunan atau dua tahunan transformator. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Online inspection = pemeriksaan tanpa padam; Offline maintenance = pemeriksaan dan uji trip saat unit padam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwal tipikal: Bulanan (visual jendela & kebocoran) | Tahunan (uji tombol trip/alarm, cek kekencangan terminal & resistansi isolasi DC) | 5 Tahunan (inspeksi menyeluruh gasket, penggantian unit bila korosi parah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama inspeksi bulanan rutin, teknisi melihat setitik gelembung 5 cm³ muncul di sudut atas jendela Buchholz yang belum memicu alarm. Pemantauan diperketat menjadi mingguan dan sampel DGA ekstra dijadwalkan untuk melacak potensi gangguan sangat dini. Latihan: Mengapa pemeriksaan visual jendela Buchholz tetap penting walaupun tidak ada alarm muncul di SCADA?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jadwal pemeliharaan radiator atau kipas pendingin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketersediaan operasional rele sepanjang umur transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan jendela kaca akrilik/kaca dengan cairan pelarut kuat (thinner/aseton) yang membuat kaca buram dan retak rambut.</p>
  </details>
  <details>
  <summary><h3>B. Penggantian Gasket, Seal Flensa, dan Pencegahan Rembesan Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih material karet seal tahan minyak panas dan prosedur pengencangan baut flensa merata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gasket flensa dan tutup kotak terminal rele Buchholz wajib menggunakan elastomer tahan minyak mineral panas (seperti NBR/Nitrile atau Viton/FKM), bukan karet alam biasa. (Sumber: EN 50216-2:2002)</li>
    <li>Seiring penuaan termal (sekitar 8–12 tahun operasi tropis), gasket NBR dapat mengeras dan menyebabkan rembesan minyak halus atau kebocoran udara masuk. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pengencangan baut flensa dilakukan secara menyilang (cross-torque) bertahap guna mencegah distorsi bodi aluminium cor dan retaknya kaca pengamatan. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NBR = Nitrile Butadiene Rubber (tahan minyak mineral ~100 °C); FKM/Viton = fluoroelastomer (tahan minyak ester & suhu lebih tinggi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat penggantian gasket: tutup kedua katup isolasi pipa, kuras sedikit minyak lokal di bodi rele, bersihkan permukaan flensa hingga bebas sisa karet lama, pasang gasket baru, buka katup perlahan, dan buang udara lewat bleed valve.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator ester sintetis (Midél 7131) yang memakai gasket karet EPDM salah spesifikasi mengalami pembengkakan seal dalam 6 bulan dan memicu rembesan. Penggantian dengan gasket Viton (FKM) sepenuhnya mengatasi kebocoran tersebut. Latihan: Mengapa baut flensa tidak boleh dikencangkan secara melingkar berurutan dengan torsi maksimum sekaligus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar spesifikasi torsi baja struktur menara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeliharaan pencegahan kebocoran minyak Bab 9E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoleskan lem silikon bangunan biasa pada gasket flensa minyak yang mudah rontok masuk ke aliran minyak dan menyumbat pelampung.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan Rele Buchholz Lama (Retrofit Merkuri ke Reed Switch)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merencanakan transisi penggantian rele merkuri tua menuju rele reed switch modern tanpa mengubah struktur pipa utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak unit transformator berusia di atas 20 tahun masih menggunakan rele Buchholz sakelar merkuri yang rentan trip seismik dan sulit diperoleh suku cadangnya. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Rele Buchholz reed switch modern tersedia dengan dimensi panjang face-to-face flensa standar EN 50216-2 sehingga dapat dipasang sebagai pengganti langsung (drop-in replacement). (Sumber: EN 50216-2:2002)</li>
    <li>Penggantian unit lama memberikan peluang memperbaiki pengawatan terminal box, menambah gas sampling device setinggi bahu, dan memisahkan jalur kontak alarm-trip ganda. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Drop-in replacement = penggantian langsung dengan dimensi flensa dan jarak baut identik tanpa modifikasi pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter wajib cocok saat retrofit: (1) ukuran DN, (2) jarak face-to-face flensa (misal 195 mm untuk DN 50/80), (3) kelas kecepatan surge (m/s), (4) konfigurasi kontak NO/NC dan rating DC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemeliharaan besar trafo 150/20 kV buatan tahun 1998, rele merkuri DN 80 lama dilepas sesuai penanganan limbah B3 merkuri, lalu diganti unit reed switch DN 80 (1,0 m/s, 2×NO per tahap) dengan panjang flensa identik sehingga tidak diperlukan pemotongan atau pengelasan pipa. Latihan: Sebutkan 3 data fisik yang harus diukur sebelum memesan unit pengganti drop-in.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengelolaan limbah berbahaya (B3) merkuri secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan keandalan gempa Bab 12C dengan pengadaan suku cadang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tabung kaca merkuri bekas dari rele lama ke tempat sampah biasa tanpa penanganan limbah B3.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Suku Cadang (Spare Parts) dan Penyimpanan Aman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan standar penyimpanan rele Buchholz cadangan agar siap pakai ketika penggantian darurat dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz cadangan wajib disimpan di ruangan kering, bebas debu, terlindung dari getaran ekstrem, dan tetap terpasang transit pin pabriknya. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
    <li>Flensa masuk dan keluar ditutup penutup pelindung plastik guna mencegah masuknya serangga, debu, atau kelembapan ke ruang pelampung. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Sediakan setidaknya satu unit cadangan untuk setiap ukuran DN dan kelas kecepatan trip utama yang digunakan di gardu induk kritis. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transit pin = pengunci transportasi internal; Shelf life = masa simpan sebelum elastisitas gasket menurun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan stok tahunan: pastikan bodi bebas korosi, kaca utuh, transit pin masih terpasang, serta simpan gasket cadangan di plastik kedap cahaya pada suhu ruang sejuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit utilitas yang mengelola 12 transformator 60 MVA (DN 80, 1,0 m/s) dan 8 transformator 30 MVA (DN 50, 1,0 m/s) menyimpan 1 unit spare DN 80 dan 1 unit spare DN 50 beserta set gasket Viton dan kabel gland IP65. Latihan: Mengapa transit pin harus tetap terpasang selama penyimpanan di gudang tetapi wajib dilepas saat pemasangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pengadaan ERP/logistik perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga waktu pemulihan (MTTR) gardu induk saat terjadi kerusakan mekanis rele.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan rele cadangan tanpa tutup flensa di rak luar ruangan hingga sarang serangga menyumbat katup dan celah pelampung.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Rekaman Sejarah (Asset Health Record) Rele Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh riwayat alarm, hasil bleeding, DGA terkait, dan uji fungsional untuk mendukung pemeliharaan prediktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku riwayat aset mencatat setiap tanggal alarm Buchholz, volume/warna gas, hasil uji kemudahan terbakar, hasil DGA minyak, serta nama pelaksana tindakan. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Tren kumulatif volume gas per tahun menjadi indikator kesehatan transformator yang sangat bernilai saat menyusun prioritas peremajaan aset (asset replacement). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Rekaman uji tombol trip tahunan membuktikan kepatuhan keselamatan dan membantu audit internal pasca-gangguan jaringan. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Asset Health Index (AHI) = indeks kesehatan komposit transformator dari data DGA, uji listrik, dan riwayat proteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom log buku riwayat minimal: Tanggal/Jam | Jenis Kejadian (Alarm/Trip/Uji) | Volume Gas (cm³) | Warna Gas | Tindakan | Hasil DGA Pendamping | Status Unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peninjauan log 5 tahun menunjukkan Trafo #2 pernah mengalami 6 kali alarm ringan akibat kebocoran seal pompa sebelum perbaikan pada tahun ke-3, dan nol alarm dalam 2 tahun terakhir dengan DGA stabil. Sebaliknya Trafo #4 mengalami 4 kali alarm dengan kenaikan gas H₂/C₂H₄ beruntun dalam 6 bulan sehingga diprioritaskan untuk inspeksi internal segera. Latihan: Sebutkan 2 keputusan manajerial yang didukung oleh catatan riwayat volume gas Buchholz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak analitik Asset Performance Management (APM) komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian pemeliharaan sebelum beralih ke studi kasus terapan pada Bab 15–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang catatan volume gas setelah masalah dianggap selesai sehingga kehilangan data tren jangka panjang transformator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi Rele Buchholz dengan Proteksi Elektrik 87T dan 64REF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinasi operasional, pencocokan kronologi sinyal, serta perbedaan cakupan gangguan antara rele Buchholz (mekanis) dan rele diferensial/REF (elektrik).</p>
  <details>
  <summary><h3>A. Matriks Cakupan Gangguan: Buchholz vs 87T vs 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan jenis gangguan internal dan eksternal transformator untuk melihat area saling melengkapi ketiga proteksi utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele Buchholz mendeteksi gangguan gas/aliran di dalam tangki minyak utama termasuk hubung singkat antar-lilitan kecil dan panas inti besi yang lolos dari 87T dan 64REF. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rele 64REF (Restricted Earth Fault) sangat peka mendeteksi gangguan satu fasa ke tanah dekat titik netral belitan bintang yang tegangannya rendah dan arus gas awalnya kecil. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Rele diferensial 87T melindungi bushing hingga belitan dalam waktu sangat cepat (~15–30 ms) untuk hubung singkat fasa-fasa maupun tanah berarus besar termasuk area di luar pipa Buchholz. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87T = proteksi diferensial transformator; 64REF = proteksi gangguan tanah terbatas pada belitan bintang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cakupan kolektif: Gangguan luar bushing → 87T saja; gangguan lilitan awal / inti panas → Buchholz saja; gangguan tanah dekat netral → 64REF & 87T; busur fasa besar di tangki → 87T + Buchholz + SPR serentak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flashover di porselen bushing sisi 150 kV (di luar tangki minyak) memicu 87T trip dalam 22 ms sementara Buchholz tetap diam tanpa gas maupun lonjakan minyak. Sebaliknya, panas lokal baut inti memicu alarm Buchholz berulang kali tanpa sedikit pun sinyal start dari 87T. Latihan: Mengapa ketiganya tetap wajib dipasang bersamaan pada transformator 150/20 kV, 60 MVA?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan setting rasio dan slope 87T maupun 64REF (dibahas pada Buku 44).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 43 dengan Buku 44 (Diferensial dan REF) dalam satu rumpun Sistem Proteksi dan Relai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap salah satu dari 87T atau Buchholz sudah cukup untuk menggantikan fungsi satu sama lain pada transformator daya.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Urutan Kerja (Trip Sequence) pada Gangguan Internal Berat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca perbedaan jeda waktu milidetik antara sinyal 87T dan Buchholz Tahap 2 saat terjadi hubung singkat besar di dalam tangki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena sinyal listrik merambat mendekati kecepatan cahaya sedangkan gelombang tekanan minyak merambat sekitar 1.300–1.400 m/s dan harus menggerakkan baffle mekanis, 87T biasanya trip 20–60 ms lebih awal dari Buchholz Stage 2. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Meskipun 87T lebih dulu memutus arus, kemunculan sinyal Buchholz Stage 2 beberapa puluh milidetik kemudian memberikan konfirmasi fisik kuat bahwa gangguan benar berada di dalam tangki minyak bukan maloperasi CT. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Apabila hanya 87T yang trip tanpa Buchholz maupun DGA abnormal, tim investigasi wajib segera mencurigai area bushing luar, kabel daya antara CT dan trafo, atau kesalahan pengawatan CT. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δt_seq = t_Buchholz_trip − t_87T_trip (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi SOE: 87T + Buchholz aktif (Δt_seq ≈ 20–80 ms) → gangguan internal tangki pasti; 87T saja tanpa gas/Buchholz → periksa zona antara CT dan bushing atau uji maloperasi CT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak dari pusat belitan ke pipa Buchholz sepanjang 3,5 m ditempuh gelombang tekan minyak dalam ~2,5 ms ditambah inersia gerak baffle ~45 ms. Saat hubung singkat internal terjadi, 87T trip pada t = 24 ms dan Buchholz Stage 2 aktif pada t = 58 ms (Δt_seq = 34 ms), mengonfirmasi gangguan di dalam tangki. Latihan: Apa dugaan pertama apabila SOE menunjukkan Buchholz Stage 2 trip sendirian sementara 87T tidak aktif pada gangguan berenergi besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis gelombang transien akustik (acoustic emission) di dinding tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembacaan SOE Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keterlambatan 30–50 ms sinyal Buchholz dibandingkan 87T sebagai tanda bahwa baffle Buchholz rusak atau macet.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Kontak Trip ke Master Lockout 86T dan Pemutusan Multi-Sisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan bahwa operasi Buchholz Stage 2 memutus seluruh sumber tegangan di semua sisi belitan transformator sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transformator tiga belitan (HV/MV/LV) atau auto-transformator dengan belitan tersier, sinyal Buchholz wajib memutus ketiga sisi PMT secara serentak untuk memadamkan suplai energi busur. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Selain memutus PMT, kontak lockout 86T juga memblokir seluruh perintah penutupan ulang otomatis (Auto-Reclose) dan perintah penutupan jarak jauh SCADA. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pada transformator generator step-up (GSU), trip Buchholz turut mengirim sinyal trip ke pemutus eksitasi generator (field breaker) dan turbin untuk memutus arus backfeed. (Sumber: IEEE Std C37.102-2006)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>86T = Transformer Master Lockout Relay; Multi-terminal tripping = pemutusan serentak seluruh sisi sumber energi trafo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Output wajib 86T: (1) Trip PMT HV (Main & Backup coil), (2) Trip PMT MV/LV, (3) Trip Interbus/Coupler bila relevan, (4) Blokir Close Circuit & AR, (5) Sinyal Trip SCADA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 150/70/20 kV, kegagalan memutus PMT sisi 20 kV saat Buchholz Stage 2 trip memungkinkan backfeed dari pembangkit tersebar (DG) terus menyuplai busur internal di dalam tangki. Oleh karena itu setiap sisi pembangkitan aktif wajib tercakup di matriks trip 86T. Latihan: Mengapa memutus PMT sisi HV saja tidak cukup menghentikan busur internal jika sisi LV terhubung paralel dengan transformator lain?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika bus transfer / coupler pada gardu induk dua busbar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat perancangan sirkuit DC Bab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan trip Buchholz hanya ke PMT sisi tegangan tinggi (HV) dan lupa memasukkan PMT sisi sekunder (LV) ke matriks 86T.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Terhadap Kebakaran: Integrasi dengan Sistem Pemadam (SERGI/Mulsifyre)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami syarat interlock keamanan antara rele Buchholz, diferensial 87T, dan aktivasi sistem pencegah ledakan atau water-spray transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem pemadam otomatis minyak transformator (seperti deluge water-spray atau nitrogen injection fire prevention system / NIFPS) menggunakan sinyal logika AND dari minimal dua proteksi independen guna mencegah semprotan palsu. (Sumber: NFPA 850 / IEEE Std C37.91-2021)</li>
    <li>Kombinasi aktivasi tipikal NIFPS adalah: (87T Trip OR Buchholz Stage 2 Trip) AND (PRV Operated) AND (PMT HV/LV Open). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Verifikasi status PMT sudah terbuka sebelum penyemprotan nitrogen/air mencegah risiko flashover eksternal saat transformator masih bertegangan. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NIFPS = Nitrogen Injection Fire Prevention System; Deluge = sistem semprotan kabut air pemadam kebakaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika interlock tipikal: Release_Fire_System = (Buchholz_Trip OR 87T_Trip) AND PRV_Operated AND CB_All_Open (atau suhu tinggi detektor api/linear heat detector).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika gempa bumi memicu Buchholz Stage 2 palsu tanpa pembukaan PRV dan tanpa aktivasi detektor panas/87T, logika AND menahan aktivasi penyemprotan air/nitrogen sehingga transformator tidak ikut rusak akibat sistem pemadam. Latihan: Mengapa syarat interlock 'CB_All_Open' sangat kritis sebelum menginjeksikan air deluge ke transformator?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan hidraulik pompa pemadam maupun volume tabung nitrogen NIFPS.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran Buchholz dalam keselamatan kebakaran gardu induk modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Memicu langsung sistem pemadam banjir air hanya dari satu kontak Buchholz tanpa interlock konfirmasi proteksi kedua.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Data Proteksi Terpadu pada Transformator Tua (Retrofit Strategi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan prioritas peningkatan proteksi gas dan elektrik bagi armada transformator yang berusia di atas 25 tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator tua mengalami penurunan kekuatan mekanis kertas isolasi (derajat polimerisasi DP menurun) sehingga lebih rentan mengalami hubung singkat antar-lilitan saat through-fault. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Kombinasi retrofit paling efektif mencakup penggantian rele Buchholz merkuri ke reed switch, pemasangan gas sampling device setinggi bahu, dan penambahan sensor DGA online. (Sumber: EN 50216-2:2002)</li>
    <li>Langkah ini memperpanjang masa pakai aman transformator tanpa langsung menanggung biaya penggantian unit utama. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DP = Degree of Polymerization kertas isolasi (baru ~1.000–1.200; kritis ~200–250).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas retrofit berdasar risiko: (1) Ganti merkuri → reed switch di area rawan gempa, (2) Pisahkan kontak alarm/trip ke DC ganda, (3) Pasang DGA online pada trafo beban kritis/tanpa cadangan N-1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi 10 transformator 150/20 kV menunjukkan 3 unit berusia 28 tahun memiliki kadar H₂ tren naik dan masih memakai Buchholz merkuri. Unit-unit tersebut diprioritaskan untuk retrofit reed switch, perbaikan terminal box IP65, dan monitor DGA online H₂ kontinu. Latihan: Sebutkan 2 alasan mengapa pemasangan gas sampling device di permukaan tanah meningkatkan keselamatan operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kajian finansial NPV penggantian transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman teknis menuju dua studi kasus lapangan di Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah DGA online berbiaya tinggi namun membiarkan kabel kontrol Buchholz keropos dengan isolasi di bawah 0,1 MΩ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Investigasi Alarm Buchholz Berulang pada Transformator 150/20 kV</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan simulasi kasus lengkap dari kemunculan alarm Tahap 1 hingga pengambilan sampel, interpretasi DGA, uji listrik offline, dan perbaikan akhir.</p>
  <details>
  <summary><h3>A. Kronologi Kejadian dan Data Papan Nama Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun profil teknis aset transformator dan urutan kemunculan alarm Buchholz Tahap 1 sebelum tindakan pemadaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator kasus: 150/20 kV, 60 MVA, YNd5, pendingin ONAN/ONAF, konservator bermembran, berisi 24.000 liter minyak mineral, dipasangi Buchholz DN 80 (1,0 m/s, alarm 250 cm³). (Sumber: IEEE Std C57.104-2019)</li>
    <li>Alarm pertama muncul pada hari ke-1 (240 cm³ gas bening kekuningan), di-bleed; alarm kedua muncul hari ke-14 (255 cm³); alarm ketiga muncul hari ke-21 (250 cm³ — interval memendek separuh). (Sumber: EN 50216-2:2002)</li>
    <li>Selama kejadian, tidak ada sinyal pickup dari rele diferensial 87T maupun arus lebih 51, dan beban rata-rata berkisar 70%–85% rating. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju gas periode 1 = 240/14 = 17,1 cm³/hari (14 hari pasca-bleeding pertama); periode 2 = 250/7 = 35,7 cm³/hari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis tren awal: pemendekan interval dari 14 hari menjadi 7 hari menunjukkan laju pembentukan gas naik 2,08 kali lipat dalam tiga minggu sehingga wajib segera diselidiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hari ke-21 operator segera mengonfirmasi level minyak konservator normal (posisi jarum MOG 55%) sehingga kemungkinan kebocoran minyak rendah disingkirkan, dan sampel gas + minyak segera diambil. Latihan: Mengapa operator harus tetap mengambil sampel minyak bawah tangki selain sampel gas bebas dari Buchholz?</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis data operasional tipikal gardu induk 150 kV Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prosedur Bab 4B dan Bab 7A secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang gas alarm hari ke-14 tanpa mencatat volume dan tanggal sehingga tren pemendekan interval tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Hasil Analisis Gas Bebas Buchholz dan Uji DGA Minyak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio IEC 60599 dan persentase Segitiga Duval dari hasil laboratorium kasus transformator 60 MVA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil laboratorium DGA minyak (ppm): H₂ = 95, CH₄ = 310, C₂H₆ = 85, C₂H₄ = 620, C₂H₂ = 4, CO = 190, CO₂ = 1.450 (rasio O₂/N₂ = 0,09). (Sumber: IEEE Std C57.104-2019)</li>
    <li>Nilai TDCG = 95 + 310 + 85 + 620 + 4 + 190 = 1.304 ppm dengan dominasi gas etilena (C₂H₄) yang tinggi dibandingkan asetilena (C₂H₂ sangat rendah). (Sumber: IEC 60599:2022)</li>
    <li>Pola gas tersebut dengan jelas menyingkirkan kemungkinan udara terjebak maupun busur listrik energi tinggi (arcing) dan mengarah ke gangguan termal suhu tinggi. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R₁ = C₂H₂/C₂H₄; R₂ = CH₄/H₂; R₃ = C₂H₄/C₂H₆.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R₁ = 4/620 = 0,006 (< 0,1); R₂ = 310/95 = 3,26 (> 1,0); R₃ = 620/85 = 7,29 (> 4,0) → Kode IEC 60599: T3 (Thermal fault > 700 °C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji Segitiga Duval 1 dari CH₄ = 310, C₂H₄ = 620, C₂H₂ = 4 (total = 934 ppm): %CH₄ = 33,2%, %C₂H₄ = 66,4%, dan %C₂H₂ = 0,4%. Titik koordinat jatuh tegas di dalam zona T3 (gangguan termal > 700 °C di minyak). Latihan: Mengapa rasio CO₂/CO = 1.450 / 190 = 7,63 mengindikasikan gangguan kemungkinan besar belum membakar isolasi kertas selulosa dalam skala luas?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi data laboratorium kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus Bab 8C–8D pada studi kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap C₂H₂ = 4 ppm berarti situasi aman padahal C₂H₄ sudah melonjak hingga 620 ppm dan memicu alarm gas berulang.</p>
  </details>
  <details>
  <summary><h3>C. Pelaksanaan Pengujian Listrik Offline untuk Lokalisasi Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi hasil uji IR/PI, TTR, Winding Resistance, dan arus tanah inti untuk menemukan lokasi pasti titik panas > 700 °C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji IR sisi HV-E = 3.200 MΩ (PI = 1,9), TTR seluruh fasa deviasi < 0,1%, dan Winding Resistance HV serta LV seimbang antar-fasa (< 0,8%) → belitan utama dan kontak OLTC sehat. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Pemeriksaan jalur pentanahan inti besi (core ground link) menunjukkan resistansi inti-ke-tangki hanya 1,4 Ω (seharusnya > 100 MΩ saat tautan bumi dilepas). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Hasil ini memastikan terjadinya gangguan hubung singkat inti-ke-tangki (multiple core ground) yang menghasilkan panas tinggi di minyak tanpa melibatkan kertas belitan. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Core-to-tank insulation resistance = tahanan isolasi laminasi inti besi terhadap bodi tangki saat link pembumian dilepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi sistematis: IR normal + TTR normal + WR normal + CO₂/CO normal + inti-ke-tangki 1,4 Ω → terlokalisasi kuat pada sistem isolasi inti besi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran menggunakan mikro-ohmmeter dan megger 1 kV pada terminal core ground bushing segera mengungkap hubung singkat logam antara klem inti bawah dan tangki. Latihan: Mengapa gangguan multiple core ground jarang memicu kenaikan CO/CO₂ secara drastis?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian pemanasan inframerah eksternal tangki.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh metode pengujian Bab 13A–13C ke dalam satu alur diagnosis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membongkar OLTC atau menyuntik arus tinggi berulang tanpa terlebih dahulu memeriksa tahanan isolasi inti besi di bushing pembumian eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Perbaikan, Inspeksi Internal, dan Uji Ulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan perbaikan terkendali pada titik hubung singkat inti serta memverifikasi tidak ada sisa kerusakan sebelum energisasi ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelah izin ruang terbatas (confined space) dipenuhi dan minyak diturunkan sebagian secara kering di bawah tenda ber-AC/dehumidifier, inspeksi visual menemukan baut klem pelindung inti menyentuh dinding tangki. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Pelat isolasi pressboard baru dipasang, serpihan logam dibersihkan, dan uji megger inti-ke-tangki naik kembali melampaui 500 MΩ. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Transformator diisi kembali dengan minyak hasil purifikasi vakum, seluruh udara dibuang lewat bleed valve Buchholz, dan uji fungsi alarm/trip dilakukan ulang. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Degassing = penghilangan gas terlarut lama di minyak melalui mesin purifier vakum agar tren gas baru pasca-perbaikan mudah dipantau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan pemulihan: Perbaiki gangguan inti → Cek core-to-tank > 100 MΩ → Vacuum oil fill & degassing → Bleed Buchholz → Uji tombol alarm/trip → Energisasi tanpa beban 24 jam → Ambil sampel DGA baseline baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum energisasi ulang, uji DGA pasca-purifikasi memastikan seluruh gas gangguan turun (H₂ < 10 ppm, C₂H₄ < 15 ppm, C₂H₂ = 0 ppm). Pemantauan 3 bulan berikutnya menunjukkan nol alarm Buchholz dan tidak ada kenaikan gas baru. Latihan: Mengapa degassing minyak setelah perbaikan sangat penting dilakukan?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian keputusan lapangan; tidak membahas detail spesifikasi pressboard kelas termal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 13E dan Bab 11E dalam penutupan kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan proses degassing pasca-perbaikan sehingga residual 620 ppm C₂H₄ lama terus terbaca di laporan DGA berikutnya dan mengaburkan tren baru.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Jangka Panjang dan Pencegahan Kejadian Serupa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasang monitor gas online dan menetapkan interval evaluasi ulang pada armada transformator sejenis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasca-perbaikan, jadwal pengambilan sampel DGA diperketat (hari ke-7, ke-30, ke-90, lalu tiap 6 bulan) hingga kestabilan gas terkonfirmasi penuh. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Pengukuran berkala arus pentanahan inti besi (core ground current) dimasukkan ke dalam jadwal inspeksi tahunan trafo 60 MVA serupa di gardu induk tersebut. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Seluruh dokumen kasus disimpan di buku riwayat aset untuk mempercepat RCA bila gejala serupa muncul di masa depan. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Post-repair baseline = kurva acuan gas baru sesudah perbaikan dan purifikasi minyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target verifikasi 6 bulan: laju akumulasi gas Buchholz = 0 cm³/bulan; kenaikan C₂H₄ < 5 ppm/bulan; arus core ground < 0,1 A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enam bulan pasca-perbaikan, arus tanah inti terukur stabil 32 mA dan laju kenaikan C₂H₄ tercatat hanya 1,2 ppm selama 180 hari. Trafo dinyatakan pulih penuh ke operasi normal. Latihan: Sebutkan 2 langkah pencegahan agar unit sejenis buatan pabrikan yang sama tidak mengalami kejadian baut inti serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klaim garansi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1 sebelum beralih ke Studi Kasus 2 (Trip Tahap 2) di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemantauan DGA tepat setelah perbaikan tanpa melewati fase verifikasi 30–90 hari pertama.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Pelajaran Utama Studi Kasus 1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum alur diagnosis dari alarm awal hingga pemulihan penuh ke dalam lembar kerja referensi cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan tren interval alarm (14 hari → 7 hari) jauh lebih informatif daripada melihat satu kejadian tunggal. (Sumber: EN 50216-2:2002)</li>
    <li>Kombinasi rasio IEC 60599, Segitiga Duval 1, dan uji listrik terarah menghemat waktu padam serta mencegah pembongkaran salah sasaran. (Sumber: IEC 60599:2022)</li>
    <li>Setiap perbaikan gangguan internal wajib diakhiri dengan degassing minyak, uji komisioning ulang Buchholz, dan baseline DGA baru. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pilar diagnostik: Mekanis (Buchholz) + Kimia (DGA) + Elektrik (IR/TTR/WR/Core Ground).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lembar ringkas keputusan: Alarm berulang makin cepat → Sampling Gas & DGA → Klasifikasi T3 → Uji Listrik → Deteksi Multiple Core Ground → Perbaikan → Baseline Baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memakai lembar kerja tiga pilar ini, tim pemeliharaan berhasil melokalisasi gangguan dalam waktu 36 jam pemadaman terjadwal dan mencegah kegagalan besar yang berpotensi memadamkan trafo berbulan-bulan. Latihan: Buat satu daftar periksa singkat 5 baris berdasarkan alur Studi Kasus 1 untuk dipasang di ruang panel operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku spesifik untuk transformator berendam minyak mineral dengan konservator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi studi kasus darurat trip Tahap 2 di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan laporan kasus tanpa menyimpan data baseline DGA akhir pasca-purifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Analisis Trip Buchholz Tahap 2 dan Koordinasi dengan 87T</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus trip instan transformator akibat gangguan busur listrik energi tinggi di dalam tangki minyak utama, mulai dari rekaman SOE hingga keputusan penggantian unit.</p>
  <details>
  <summary><h3>A. Kronologi Trip Simultan 87T, Buchholz Stage 2, dan PRV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca stempel waktu milidetik SOE dan memeriksa kondisi fisik awal transformator pasca-trip darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator interbus 150/70 kV, 100 MVA trip mendadak saat beban 78% tanpa adanya cuaca petir maupun gangguan saluran luar. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rekaman SOE: t = 0 ms (87T Start) → t = 22 ms (87T Trip / 86T Latch) → t = 54 ms (Buchholz Stage 2 Trip) → t = 68 ms (PRV Operated) → t = 74 ms (PMT 150 kV & 70 kV Open). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Inspeksi luar menemukan percikan minyak tipis di sekitar saluran pembuangan PRV dan ruang kaca Buchholz terisi penuh gas abu-abu gelap berbau hangus tajam. (Sumber: EN 50216-2:2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δt_clear = waktu pembersihan total (74 ms); PRV = Pressure Relief Valve.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cepat: Aktivasi berurutan 87T → Buchholz Stage 2 → PRV dalam 68 ms membuktikan gangguan busur listrik energi tinggi di dalam tangki minyak utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator segera mengunci 86T, memasang tanda bahaya 'DO NOT ENERGIZE', dan mengamankan rekaman COMTRADE rele 87T beserta sampel gas Buchholz sebelum tim ahli tiba di lokasi. Latihan: Mengapa munculnya PRV 14 ms setelah Buchholz Stage 2 masih tergolong normal pada gangguan busur besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis skenario gangguan internal berenergi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan secara nyata konsep Bab 6D, Bab 9D, dan Bab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengembalikan daya trafo ke sistem hanya karena beban 70 kV mendadak padam.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Rekaman Gangguan Elektrik 87T dan Besar Arus Busur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan energi busur internal berdasarkan besar arus gangguan dan waktu pembersihan total PMT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekaman COMTRADE rele 87T menunjukkan lonjakan arus gangguan fasa R primer sebesar 8,4 kA RMS sementara fasa S dan T hanya sekitar 1,2 kA (gangguan fasa R ke tanah/bodi internal). (Sumber: IEEE Std C37.111-2013)</li>
    <li>Dengan tegangan busur internal minyak tipikal V_arc ≈ 1,8 kV dan durasi pemutusan t_clear = 0,074 s, energi busur mencapai sekitar 1,12 MJ. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Pemutusan cepat 74 ms mencegah terjadinya perobekan dinding tangki utama meskipun PRV sempat terbuka melepaskan tekanan puncak. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E_arc = V_arc · I_fault · t_clear (MJ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E_arc = 1.800 V × 8.400 A × 0,074 s = 1.118.880 J ≈ 1,12 MJ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila rele 87T gagal bekerja dan sistem hanya mengandalkan backup arus lebih waktu (tunda 0,5 s), energi busur akan melonjak menjadi 1.800 × 8.400 × 0,50 = 7,56 MJ (6,75 kali lipat) yang hampir pasti memecahkan tangki dan memicu kebakaran minyak besar. Latihan: Hitung energi busur apabila waktu buka PMT lambat menjadi 120 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan energi busur bersifat estimasi pendekatan untuk analisis investigasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya keandalan kecepatan trip Bab 9D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyepelekan peran keterlambatan buka PMT 30–50 ms pada kalkulasi energi ledakan tangki minyak.</p>
  </details>
  <details>
  <summary><h3>C. Hasil Uji Gas Bebas Buchholz dan DGA Minyak Darurat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca tanda kerusakan dielektrik parah melalui konsentrasi asetilena dan hidrogen ekstrem pasca-trip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji laboratorium minyak mencatat: H₂ = 2.850 ppm, CH₄ = 920 ppm, C₂H₆ = 110 ppm, C₂H₄ = 1.380 ppm, C₂H₂ = 1.940 ppm, CO = 860 ppm, dan CO₂ = 3.200 ppm. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Rasio IEC 60599: R₁ = 1.940 / 1.380 = 1,41; R₂ = 920 / 2.850 = 0,32; R₃ = 1.380 / 110 = 12,55 → Kode D2 (High-Energy Arcing). (Sumber: IEC 60599:2022)</li>
    <li>Kadar CO yang melonjak tinggi bersama C₂H₂ (rasio CO₂/CO = 3,72) membuktikan busur listrik langsung membakar isolasi kertas selulosa belitan. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total Dissolved Combustible Gas (TDCG) = 2.850 + 920 + 110 + 1.380 + 1.940 + 860 = 8.060 ppm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Segitiga Duval 1: CH₄ + C₂H₄ + C₂H₂ = 4.240 ppm → %CH₄ = 21,7%, %C₂H₄ = 32,5%, %C₂H₂ = 45,8% → Zona D2 (busur listrik energi tinggi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Warna gas di jendela Buchholz yang hitam pekat dan bau asetilena tajam langsung selaras dengan temuan 1.940 ppm C₂H₂ di laboratorium. Latihan: Mengapa angka C₂H₂ sebesar 1.940 ppm langsung menyingkirkan kemungkinan perbaikan sederhana lewat purifikasi minyak?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi DGA pasca-gangguan berat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan korelasi kuat antara SOE Bab 17A dan bukti kimia laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu uji DGA laboratorium selesai tanpa mengamankan sampel seketika sehingga gas ringan cepat menguap melalui katup PRV yang sempat membuka.</p>
  </details>
  <details>
  <summary><h3>D. Hasil Pengujian Elektrik Offline dan Konfirmasi Kerusakan Belitan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kegagalan uji IR, TTR, dan SFRA untuk menetapkan tingkat kerusakan fisik internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji IR sisi HV-E jatuh menjadi 1,8 MΩ (turun drastis dari 3.800 MΩ) menandakan jalur karbon pekat atau kontak langsung tembaga ke tangki/inti pada fasa R. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Uji TTR fasa R gagal seimbang dengan deviasi +14,2% (sementara fasa S dan T masih dalam batas ±0,2%), menegaskan belitan fasa R terhubung singkat berat. (Sumber: IEEE Std C57.152-2013)</li>
    <li>Kurva SFRA fasa R berubah ekstrem di seluruh pita frekuensi 20 Hz hingga 500 kHz akibat deformasi kumparan hebat oleh gaya elektromagnetik busur. (Sumber: IEC 60076-18:2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi TTR batas normal = ±0,5%; hasil terukur fasa R = +14,2% (Gagal Berat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan mutlak: unit dinyatakan rusak berat internal (heavy internal fault), tidak layak uji tegangan maupun energisasi di lokasi, dan wajib dijadwalkan pengurasan serta pengiriman ke bengkel rewinding/penggantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian listrik offline singkat dalam 4 jam pasca-gangguan sudah memberikan kepastian 100% bagi manajemen sistem untuk segera memindahkan beban permanen ke transformator mobile/cadangan. Latihan: Sebutkan 3 bukti kuantitatif dari kasus ini yang mengonfirmasi kerusakan berada pada fasa R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kompensasi asuransi peralatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi diagnostik Studi Kasus 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji tegangan tinggi AC (Hi-Pot) pada transformator yang IR-nya sudah jatuh ke 1,8 MΩ sehingga memperparah kerusakan isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Keberhasilan Proteksi Berlapis dan Tindak Lanjut Sistem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai performa koordinasi 87T, Buchholz, PRV, dan 86T serta pelajaran perbaikan keandalan gardu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi kerja cepat 87T (22 ms) + Buchholz Stage 2 (54 ms) + PRV (68 ms) berhasil melokalisasi ledakan sehingga tidak timbul kebakaran minyak maupun cedera personel. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rekaman SOE lengkap mempermudah verifikasi klaim teknis, perencanaan pergantian unit cadangan, dan inspeksi preventif pada unit kembar satu batch pabrikan. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Evaluasi catatan DGA 1 tahun sebelumnya direkomendasikan guna mengecek apakah gejala kenaikan awal H₂/C₂H₄ sempat terlewat sebelum kejadian trip. (Sumber: IEEE Std C57.104-2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>KPI Keberhasilan Proteksi: pemutusan cepat (< 100 ms), tidak ada kegagalan PMT, nol korban jiwa, dan nol kerusakan aset sekitar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lanjutan armada: (1) periksa seluruh data DGA historis trafo sejenis, (2) pertimbangkan pemasangan monitor DGA online pada trafo interbus tanpa cadangan N-1, (3) verifikasi uji tahunan tombol Buchholz & interlock 86T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit riwayat DGA 100 MVA menemukan C₂H₂ pernah naik dari 0 menjadi 3 ppm setahun sebelumnya tanpa tindak lanjut khusus. Penurunan ambang peringatan dini di masa depan mencegah kejadian serupa berkembang tak terpantau. Latihan: Sebutkan satu alasan mengapa proteksi 87T dan Buchholz dinilai 'berhasil sempurna' walaupun transformator akhirnya rusak total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian prosedur lelang pengadaan transformator baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rangkuman akhir praktik terbaik Buku 43 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan proteksi karena unit mengalami kerusakan padahal fungsi proteksi adalah membatasi kerusakan sekunder dan menjaga keselamatan jiwa.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Langsung Studi Kasus 1 (Alarm T3) vs Studi Kasus 2 (Trip D2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyandingkan pola indikator mekanis, kimia, dan elektrik dari gangguan bertahap versus gangguan mendadak destruktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Studi Kasus 1 (Multiple Core Ground, T3) ditandai alarm gas bertahap tanpa 87T/PRV, dominan C₂H₄, dan dapat diperbaiki lokal tanpa rewinding. (Sumber: IEC 60599:2022)</li>
    <li>Studi Kasus 2 (Turn-to-Ground Arcing, D2) ditandai trip serentak 87T + Buchholz Stage 2 + PRV, dominan C₂H₂ + H₂ + CO, IR jatuh tajam, dan memerlukan rewinding/penggantian unit. (Sumber: IEEE Std C57.104-2019)</li>
    <li>Pemahaman kontras kedua pola ini melatih insinyur mengambil keputusan tepat di menit-menit pertama pasca-gangguan di gardu induk. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T3 = Thermal Fault > 700 °C; D2 = High-Energy Discharge / Arcing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel kontras ringkas: Alarm/Trip (Stage 1 bertahap vs Stage 2 instan); 87T/PRV (Diam vs Aktif); Gas kunci (C₂H₄ vs C₂H₂/H₂); Uji IR (Normal vs Jatuh ekstrem); Keputusan (Perbaikan lokal vs Bengkel/Ganti).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator yang mengenali kontras kedua kasus langsung mengetahui kapan boleh menjadwalkan pemadaman terencana (alarm stabil) versus kapan wajib langsung mengisolasi aset darurat (trip Stage 2 + PRV). Latihan: Buat satu aturan keputusan cepat apabila di lapangan muncul C₂H₂ = 120 ppm disertai alarm Buchholz Tahap 1 tanpa trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis dua studi kasus utama dalam Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke bab penutup standar spesifikasi dan panduan ringkas di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan perlakuan perbaikan ringan yang sama pada kasus D2 ber-C₂H₂ tinggi seolah-olah hanya berupa gangguan udara atau termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Spesifikasi Pengadaan, Standar Keselamatan, dan Panduan Lapangan Ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum parameter spesifikasi pengadaan rele Buchholz, kepatuhan K3 gardu induk, dan lembar referensi cepat bagi insinyur proteksi serta operator.</p>
  <details>
  <summary><h3>A. Parameter Wajib pada Lembar Spesifikasi Teknis Pengadaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist teknis saat menentukan spesifikasi pengadaan rele Buchholz baru atau suku cadang pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi pengadaan wajib mencantumkan: standar acuan (EN 50216-2 / IEC 60076-22-1), ukuran flensa DN (25/50/80), panjang face-to-face, kelas kecepatan surge (0,65/1,0/1,5/2,0 m/s), dan volume alarm (cm³). (Sumber: EN 50216-2:2002)</li>
    <li>Untuk ketahanan operasional gardu Indonesia, wajib disyaratkan tipe kontak magnetic reed switch (bebas merkuri), minimal 2 kontak independen per tahap (NO/changeover), dan rating DC induktif 110/220 VDC. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Tambahan fitur yang sangat direkomendasikan meliputi enklosur IP65, gasket elastomer sesuai jenis minyak (NBR untuk mineral / FKM untuk ester), dan pipa ekstensi gas sampling setinggi bahu. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Face-to-face = jarak antar-permukaan flensa masuk dan keluar (mm); NBR/FKM = jenis elastomer gasket tahan minyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format spesifikasi minimum: DN | Face-to-Face (mm) | V_alarm (cm³) | v_surge (m/s ±15%) | Jenis Kontak (Reed) | Rating DC | Gasket | Proteksi IP65.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Spesifikasi pengadaan trafo 60 MVA PLN menetapkan: Buchholz EN 50216-2, DN 80, panjang 195 mm, alarm 250 cm³ ±50 cm³, surge 1,0 m/s ±15%, reed switch 2×NO alarm + 2×NO trip (rating 2 A / 110 VDC L/R 40 ms), IP65, plus gas sampling device. Latihan: Mengapa jenis minyak transformator (mineral vs ester sintetis) wajib dicantumkan di lembar spesifikasi gasket?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur lelang komersial atau garansi purnajual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh parameter desain Bab 2, Bab 3, Bab 5, dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan suku cadang hanya menyebut 'Rele Buchholz 60 MVA' tanpa mencantumkan ukuran DN, panjang flensa, maupun ambang kecepatan surge.</p>
  </details>
  <details>
  <summary><h3>B. Standar Keselamatan Kerja (K3) Saat Inspeksi dan Pengambilan Sampel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh pekerjaan lapangan di dekat transformator bertegangan tinggi mematuhi prinsip jarak aman dan LOTO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pekerjaan di atas tutup tangki transformator wajib dilakukan dalam kondisi padam, di-grounding, dan memiliki izin kerja (PTW) lengkap karena jarak terhadap bushing HV bertegangan sangat sempit. (Sumber: PUIL 2020; IEEE Std C37.91-2021)</li>
    <li>Penggunaan pipa gas sampling device turun ke permukaan tanah mengeliminasi kebutuhan bekerja di ketinggian maupun di dekat bagian bertegangan saat mengambil sampel pasca-alarm. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Ketersediaan sarung tangan tahan minyak, kacamata pelindung, APD listrik, serta alat pemadam api ringan (APAR) dekat area kerja menjadi standar keselamatan dasar. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PTW = Permit to Work (izin kerja); LOTO = Lockout/Tagout; APAR = Alat Pemadam Api Ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan K3 mutlak: (1) Jangan panjat tutup tangki saat bertegangan, (2) Jangan nyalakan api di sekitar katup ventilasi Buchholz, (3) Pastikan selang & wadah kaca kedap gas saat sampling, (4) Gunakan platform/tangga aman terisolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memasang gas sampling device setinggi 1,5 m di samping tangki trafo 150 kV, operator dapat mengambil sampel gas dengan aman dalam 3 menit memakai sarung tangan nitril dan kacamata pelindung tanpa harus memadamkan transformator. Latihan: Sebutkan 3 bahaya fisik utama jika teknisi memanjat tutup tangki trafo 150 kV yang sedang beroperasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan regulasi keselamatan ketenagalistrikan nasional atau SOP K3 perusahaan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keselamatan operasional Bab 7 dengan budaya kerja gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa korek api terbuka atau ponsel non-intrinsically safe di atas area ventilasi minyak saat gas hidrogen aktif keluar.</p>
  </details>
  <details>
  <summary><h3>C. Adaptasi Rele Buchholz pada Minyak Ester Alami dan Ester Sintetis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami penyesuaian material gasket, viskositas, dan interpretasi DGA saat transformator menggunakan cairan isolasi ramah lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minyak ester alami (FR3) dan ester sintetis (Midel 7131) memiliki titik nyala jauh lebih tinggi (> 300 °C) namun viskositas sedikit lebih tinggi daripada minyak mineral pada suhu ruang. (Sumber: IEEE Std C57.155-2014)</li>
    <li>Viskositas yang lebih tinggi memperbesar gaya seret fluida pada flap sehingga kelas kecepatan surge Buchholz perlu diverifikasi langsung bersama pabrikan transformator. (Sumber: EN 50216-2:2002)</li>
    <li>Interpretasi DGA untuk minyak ester menggunakan panduan khusus IEEE C57.155 dan IEC 60599 revisi ester karena minyak ester dapat menghasilkan etana (C₂H₆) akibat stray gassing alami pada suhu normal. (Sumber: IEEE Std C57.155-2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stray gassing = pembentukan gas ringan (seperti H₂ atau C₂H₆) tanpa adanya gangguan internal listrik/termal nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist kompatibilitas ester: (1) gunakan gasket FKM/Viton (hindari karet EPDM/butyl biasa), (2) verifikasi kalibrasi surge pabrikan, (3) terapkan tabel ambang DGA khusus cairan ester.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator distribusi/daya berisi minyak ester alami menunjukkan 120 ppm C₂H₆ stabil tanpa kenaikan C₂H₂ atau C₂H₄. Berdasarkan panduan IEEE C57.155, fenomena tersebut dikenali sebagai stray gassing khas ester alami sehingga unit tetap beroperasi aman. Latihan: Mengapa insinyur tidak boleh menerapkan mentah-mentah batas ppm minyak mineral pada transformator berisi ester alami?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat biodegradabilitas atau desain pemadam kebakaran minyak ester.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan relevansi Buku 43 terhadap teknologi transformator modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti minyak mineral ke minyak ester (retrofilling) tanpa memeriksa kompatibilitas material gasket bodi rele Buchholz.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Penerimaan Barang Baru (Factory Acceptance & Site Acceptance Test)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan dokumen uji pabrik dan kondisi fisik saat unit rele Buchholz tiba di lokasi gardu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap unit rele baru harus dilengkapi sertifikat uji rutin pabrik (FAT) yang mencantumkan volume aktivasi alarm, kecepatan aliran surge aktual, serta uji kebocoran tekanan (pressure tightness test). (Sumber: EN 50216-2:2002)</li>
    <li>Uji penerimaan lokasi (SAT) memeriksa integritas kaca pengamatan, status transit pin, kekencangan tutup kotak terminal, dan uji kontinuitas sakelar reed dengan multimeter saat tuas ditekan manual. (Sumber: IEC 60076-22-1:2019)</li>
    <li>Unit dengan kaca retak, indikasi rembesan uji pabrik gagal, atau kontak reed tidak menutup stabil wajib ditolak sebelum pemasangan. (Sumber: EMB Catalogue Buchholz Relay, EN 50216-2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FAT = Factory Acceptance Test; SAT = Site Acceptance Test.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi SAT cepat: (1) cocokkan nameplate dengan pesanan (DN, m/s, cm³), (2) periksa tidak ada retak kaca & bodi, (3) ukur tahanan kontak reed saat terbuka (∞) dan tertutup (< 1 Ω).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SAT gudang, satu dari tiga unit rele DN 80 baru menunjukkan tahanan kontak alarm saat tertekan sebesar 18 Ω (tidak stabil) karena kerusakan magnet internal akibat benturan ekspedisi. Unit langsung ditolak dan diganti sebelum masuk jadwal pemadaman trafo. Latihan: Dokumen penting apa yang wajib disertakan di dalam kardus rele Buchholz baru dari pabrikan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian getaran seismik tipe laboratorium (type test).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengelolaan suku cadang Bab 14D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang rele baru ke pipa transformator tanpa memeriksa kontinuitas kontak reed saat tombol uji ditekan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Lembar Saku Operator dan Teknisi (Quick Reference Card)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan ringkasan aturan emas operasional satu halaman bagi petugas piket gardu induk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Emas 1: Alarm Buchholz Tahap 1 = Periksa level minyak & jendela gas → Ambil sampel gas & DGA segera → Pantau laju kenaikan volume. (Sumber: EN 50216-2:2002)</li>
    <li>Aturan Emas 2: Trip Buchholz Tahap 2 = Kunci 86T → DILARANG energisasi ulang → Lakukan investigasi gas, DGA, dan uji listrik penuh. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Aturan Emas 3: Katup isolasi pipa = WAJIB terbuka penuh dan tersegel saat trafo beroperasi; panah arah aliran selalu menunjuk ke tangki konservator. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>QRC = Quick Reference Card (kartu panduan cepat ruang kontrol).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga nomor/rentang hafalan penting: Kemiringan pipa = 2°–5° | Volume alarm tipikal = 200–300 cm³ | Toleransi kecepatan trip = ±15%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang kartu QRC tahan air ini di dalam pintu panel proteksi transformator membantu operator baru di shift malam menjalankan urutan tindakan tanggap darurat secara tepat tanpa panik. Latihan: Lengkapi kalimat panduan berikut: 'Apabila gas di jendela Buchholz berwarna hitam dan berbau tajam setelah trip Tahap 2, langkah yang dilarang keras adalah ...'.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti buku panduan pemeliharaan pabrikan transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kaidah operasional praktis Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan SOP tanggap darurat hanya di dalam komputer terkunci sehingga operator tidak dapat merujuknya saat sistem SCADA padam.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Audit Keseluruhan Sistem Proteksi Buchholz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan instrumen evaluasi mandiri akhir untuk menilai kesiapan teknis proteksi gas transformator daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit menyeluruh menilai empat domain utama: instalasi mekanis pipa (kemiringan, katup, turret), perangkat keras rele (reed/IP65/gasket), rangkaian elektrik DC (86T/isolasi/SOE), dan kesiapan diagnostik DGA. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Setiap temuan ketidaksesuaian diberi tingkat prioritas (Kritis: wajib diperbaiki segera; Sedang: jadwalkan pada pemadaman terdekat; Ringan: pantau rutin). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Hasil audit berkala memastikan keandalan berlapis bersama rele diferensial 87T dan REF 64REF tetap terjaga sepanjang masa operasi transformator. (Sumber: IEC 60076-22-1:2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor Kepatuhan Audit = (Jumlah Poin Lulus / Total Poin Verifikasi) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>10 Poin Audit Kritis: (1) Panah benar, (2) Kemiringan 2°–5°, (3) Katup full-bore terbuka & segel, (4) Transit pin lepas, (5) Kontak reed bebas merkuri, (6) Terminal IP65 kering, (7) MCB alarm/trip terpisah, (8) Trip menggerakkan 86T semua sisi, (9) Uji tahunan terdokumentasi, (10) Baseline DGA tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit terhadap 10 transformator di satu gardu induk memperoleh skor rata-rata 90%, dengan temuan berulang berupa belum tersedianya gas sampling device setinggi bahu pada 4 unit lama dan 1 gasket terminal box retak. Kedua temuan langsung masuk program pemeliharaan triwulan berikutnya. Latihan: Tentukan prioritas perbaikan tertinggi apabila dari 10 poin audit, poin ke-3 (katup isolasi tertutup setengah) ditemukan saat operasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian 18 bab Blueprint Rele Buchholz.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup menuju Buku 44 (Rele Diferensial dan Restricted Earth Fault).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sistem proteksi gas 'patuh 100%' hanya berdasarkan dokumen lama tanpa inspeksi fisik langsung di transformator.</p>
  </details>
</details>
