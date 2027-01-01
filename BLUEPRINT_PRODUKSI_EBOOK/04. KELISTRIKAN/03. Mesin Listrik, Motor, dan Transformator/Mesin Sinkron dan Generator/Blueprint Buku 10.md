<h1>Eksitasi dan Regulasi Tegangan</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 03. Mesin Listrik, Motor, dan Transformator · Rumpun Mesin Sinkron dan Generator · Buku 10 (No. 103).</p>
<p><strong>Batas Cakupan:</strong> DC exciter (commutator); brushless exciter (rotating diode); AVR (automatic voltage regulator); manual vs automatic; ceiling voltage. TIDAK membahas exciter di alternator kecil (belum dialokasikan — kandidat buku baru).</p>

<h2>Sumber Acuan Utama</h2>
<ul>
  <li>[S1] IEEE Std 421.1-2020 &amp; IEEE Std 421.2-2014. <em>IEEE Standard Definitions for Excitation Systems for Synchronous Machines; Guide for Identification, Testing, and Evaluation of Dynamic Performance</em>. IEEE.</li>
  <li>[S2] IEEE Std 421.5-2016. <em>IEEE Recommended Practice for Excitation System Models for Power System Stability Studies</em>. IEEE.</li>
  <li>[S3] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (Edisi ke-5). McGraw-Hill.</li>
  <li>[S4] Pyrhönen, J., Jokinen, T., &amp; Hrabovcová, V. (2014). <em>Design of Rotating Electrical Machines</em> (Edisi ke-2). Wiley.</li>
  <li>[S5] IEEE Std 421.4-2014 &amp; IEEE Std 43-2013. <em>Guide for the Preparation of Excitation System Specifications; Recommended Practice for Testing Insulation Resistance of Electric Machinery</em>. IEEE.</li>
  <li>[S6] IEEE Std C37.102-2006 &amp; IEEE Std C50.13-2014. <em>Guide for AC Generator Protection; Standard for Cylindrical-Rotor 50 Hz and 60 Hz Synchronous Generators</em>. IEEE.</li>
  <li>[S7] Mohan, N., Undeland, T. M., &amp; Robbins, W. P. (2003). <em>Power Electronics: Converters, Applications, and Design</em> (Edisi ke-3). Wiley.</li>
  <li>[S8] NERC Standard MOD-026-1. <em>Verification of Models and Data for Generator Excitation Control System or Plant Volt/Var Control Functions</em>. NERC.</li>
</ul>

<h2>Daftar Bab Buku 10</h2>
<ul>
  <li>Bab 1: Peran Sistem Eksitasi dan Regulasi Tegangan pada Generator Sinkron (5 subbab)</li>
  <li>Bab 2: Klasifikasi Sistem Eksitasi menurut Sumber Daya dan Topologi (IEEE 421.5) (5 subbab)</li>
  <li>Bab 3: DC Exciter (Komutator): Prinsip Kerja, Rangkaian, dan Karakteristik (5 subbab)</li>
  <li>Bab 4: Arsitektur Brushless Exciter (Inverted AC Generator dan Rotating Diode) (5 subbab)</li>
  <li>Bab 5: Jembatan Dioda Berputar (Rotating Rectifier): Rating, Proteksi, dan Diagnostik (5 subbab)</li>
  <li>Bab 6: Sistem Eksitasi Statis Berbasis Thyristor sebagai Pembanding Kinerja (5 subbab)</li>
  <li>Bab 7: Prinsip Kerja Automatic Voltage Regulator (AVR) dan Loop Kendali Tertutup (6 subbab)</li>
  <li>Bab 8: Mode Operasi Manual (MVR/FCR) vs Automatic (AVR) (5 subbab)</li>
  <li>Bab 9: Ceiling Voltage, Excitation Response Ratio (ERR), dan High Initial Response (5 subbab)</li>
  <li>Bab 10: Regulasi Tegangan Generator pada Beban Lagging, Unity, dan Leading (6 subbab)</li>
  <li>Bab 11: Transien Pelepasan Beban (Load Rejection) dan De-Eksitasi Cepat (5 subbab)</li>
  <li>Bab 12: Pembatas Eksitasi dan Fungsi Protektif di Dalam AVR Modern (5 subbab)</li>
  <li>Bab 13: Operasi Paralel Generator: Berbagi Daya Reaktif, Mode VAR, dan Power Factor (5 subbab)</li>
  <li>Bab 14: Pemodelan Dinamis Sistem Eksitasi menurut IEEE Std 421.5 (5 subbab)</li>
  <li>Bab 15: Dampak Sistem Eksitasi pada Kestabilan Tegangan dan Koordinasi Proteksi (6 subbab)</li>
  <li>Bab 16: Pengujian, Komisioning, dan Validasi Respons Step Sistem Eksitasi (IEEE Std 421.2) (5 subbab)</li>
  <li>Bab 17: Troubleshooting, Pemeliharaan, dan Diagnosis Gangguan Sistem Eksitasi (DC, Brushless, Static) (5 subbab)</li>
  <li>Bab 18: Studi Kasus Terpadu Perbandingan Tiga Topologi (DC1A vs AC1A vs ST1A) (5 subbab)</li>
  <li>Bab 19: Sintesis Perancangan, Audit Kepatuhan Spesifikasi (IEEE 421.4), dan Batas Cakupan Buku (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Peran Sistem Eksitasi dan Regulasi Tegangan pada Generator Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan fungsi inti sistem eksitasi dalam membangkitkan fluks rotor, menjaga tegangan terminal, dan mengatur aliran daya reaktif generator sinkron.</p>
  <details>
  <summary><h3>A. Fungsi utama sistem eksitasi dalam menjaga tegangan dan daya reaktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis fungsi utama sistem eksitasi dalam menjaga tegangan dan daya reaktif pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua tugas pokok sistem eksitasi: menyediakan arus searah medan rotor dan mengendalikan tegangan terminal melalui pengaturan fluks magnetik.</p>
  <h4>Poin bahasan</h4><p>Sistem eksitasi memasok arus searah (DC) ke lilitan medan rotor untuk membentuk fluks magnetik utama yang memotong belitan stator saat rotor berputar sinkron. Perubahan arus medan menggeser GGL induksi internal sehingga mengatur pembagian daya reaktif (MVAR) ketika terhubung ke bus jaringan [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f adalah arus medan rotor (A), E_fd atau V_f adalah tegangan medan (V), E_a adalah GGL internal per fasa (V), V_t adalah tegangan terminal per fasa (V), X_s adalah reaktansi sinkron (Ω/fasa), dan δ adalah sudut daya (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk generator silinder tanpa rugi jangkar yang terhubung ke bus tak terhingga: P = 3·(E_a·V_t / X_s)·sin δ dan Q = 3·[(E_a·V_t / X_s)·cos δ − V_t² / X_s].</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 13,8 kV (V_φ = 7967.4 V) memiliki X_s = 1,2 Ω/fasa, beroperasi pada E_a = 1,15·V_φ dan δ = 25°. Daya reaktif tiga fasa yang dikirim ke bus adalah Q = 3×[(1,15×7967.4²/1,2)×cos 25° − 7967.4²/1,2] = 6.71 MVAR (lagging). Latihan: hitung Q apabila E_a dinaikkan menjadi 1,25·V_φ pada sudut daya yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan diagram fasor lengkap generator kutub menonjol maupun pengaruh saturasi inti magnetik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi Bab 2 (klasifikasi sistem eksitasi) dan Bab 7 (loop kendali AVR).</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem eksitasi mengatur pembagian daya aktif (MW); pada jaringan besar, MW ditentukan oleh governor penggerak mula, sedangkan eksitasi mengatur tegangan dan MVAR.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan fluks magnetik, kecepatan rotor, dan GGL internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis hubungan fluks magnetik, kecepatan rotor, dan ggl internal pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ketergantungan tegangan tanpa beban generator pada arus medan dan frekuensi putaran rotor.</p>
  <h4>Poin bahasan</h4><p>Menurut hukum induksi Faraday, tegangan efektif stator sebanding dengan jumlah lilitan, frekuensi listrik, dan fluks per kutub [S3] [S4]. Pada kecepatan sinkron konstan, fluks hanya bergantung pada arus medan I_f melalui kurva magnetisasi inti (OCC).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ adalah fluks per kutub (Wb), f adalah frekuensi listrik (Hz), N_s adalah lilitan seri per fasa, dan k_w adalah faktor belitan stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_a = 4,44 · f · N_s · k_w · Φ. Dalam daerah linear sebelum saturasi, E_a ≈ K_g · ω_m · I_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator 50 Hz yang menghasilkan E_a = 10,5 kV tanpa beban pada I_f = 210 A, konstanta proporsional linearnya sebesar 10.500 / 210 = 50,0 V/A. Jika kecepatan turun menjadi 47,5 Hz (95%) tanpa koreksi arus medan, tegangan tanpa beban merosot menjadi 0,95 × 10,5 = 9,98 kV. Latihan: tentukan I_f yang diperlukan agar E_a kembali 10,5 kV pada 47,5 Hz (abaikan saturasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan faktor distribusi dan faktor pitch belitan stator secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mendasari pengujian Open-Circuit Characteristic (OCC) pada Bab 16.B dan pembatas V/Hz pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hubungan E_a terhadap I_f tetap linear di atas 1,0 pu; saturasi inti membuat kenaikan arus medan makin tidak efisien pada tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Dampak sistem eksitasi terhadap stabilitas transien dan tegangan sistem tenaga</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak sistem eksitasi terhadap stabilitas transien dan tegangan sistem tenaga pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana respons cepat sistem eksitasi meningkatkan torsi sinkronisasi dan menahan penurunan tegangan saat gangguan.</p>
  <h4>Poin bahasan</h4><p>Saat hubung singkat terjadi di jaringan, tegangan terminal merosot dan daya keluaran turun drastis. Sistem eksitasi berespons tinggi segera memaksa tegangan medan naik ke nilai ceiling untuk memulihkan fluks dan memperkuat torsi sinkronisasi [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Synchronizing torque adalah komponen torsi yang bekerja mengembalikan rotor ke posisi keseimbangan setelah gangguan sudut. Field forcing adalah penerapan tegangan medan jauh di atas nilai nominal secara sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya sinkronisasi meningkat mengikuti ∂P/∂δ = (E'_a·V_t / X'_d)·cos δ. Kenaikan cepat E'_a mempertahankan kemampuan pemindahan daya saat tegangan bus mulai pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hubung singkat jauh menurunkan tegangan bus ke 0,70 pu dan eksiter mampu menaikkan E'_a dari 1,10 pu menjadi 1,35 pu sebelum pemutusan gangguan, maka faktor perkalian E'_a·V_t pulih dari 0,77 pu menjadi 0,945 pu (naik 22,7%). Latihan: sebutkan mengapa gain AVR yang terlalu tinggi tanpa redaman justru dapat mengurangi redaman osilasi sudut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan Power System Stabilizer (PSS) multi-band atau analisis osilasi antar-area.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 9 (ceiling voltage dan ERR) serta Bab 15 (kestabilan tegangan dan koordinasi proteksi).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan pemulihan fluks rotor dengan kecepatan perubahan tegangan eksiter; konstanta waktu medan rotor T'_do bernilai beberapa detik sehingga membatasi laju perubahan fluks.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan daya dan tegangan sistem eksitasi relatif terhadap rating generator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kebutuhan daya dan tegangan sistem eksitasi relatif terhadap rating generator pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan orde besaran daya medan, tegangan DC, dan arus DC tipikal untuk generator pembangkit.</p>
  <h4>Poin bahasan</h4><p>Daya yang dibutuhkan lilitan medan umumnya sangat kecil dibandingkan rating keluaran generator, yaitu sekitar 0,2% hingga 1,0% dari daya semu nominal pada unit besar [S1] [S3]. Ukuran ini menjadikan sistem eksitasi sebagai penguat daya dengan rasio penguatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_f,rated adalah tegangan medan beban penuh (V DC), I_f,rated adalah arus medan beban penuh (A DC), dan P_f,rated = V_f,rated · I_f,rated adalah daya eksitasi nominal (W atau kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase daya eksitasi dihitung %P_f = (V_f,rated · I_f,rated) / S_n × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah generator sinkron 50 MVA memiliki data medan beban penuh V_f,rated = 200 V DC dan I_f,rated = 850 A DC. Daya eksitasinya adalah 200 × 850 = 170 kW, atau 170 / 50.000 × 100% = 0,34% dari rating MVA. Latihan: hitung resistansi lilitan medan panas R_f = V_f,rated / I_f,rated untuk unit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup spesifikasi alternator kecil di bawah 50 kVA yang berada di luar batas cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perhitungan spesifikasi DC exciter (Bab 3) dan studi kasus 100 MVA (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira daya yang melewati jembatan penyearah eksitasi sama dengan daya keluaran stator; kekeliruan ini menyebabkan pemilihan rating komponen yang terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 10 dalam rumpun Mesin Sinkron dan Generator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis posisi buku 10 dalam rumpun mesin sinkron dan generator pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ruang lingkup sistem eksitasi serta batas terhadap topik generator lain dan alternator kecil.</p>
  <h4>Poin bahasan</h4><p>Buku 10 berfokus pada tiga pilar sistem eksitasi pembangkit: DC exciter berkomutator, brushless exciter berjembatan dioda berputar, serta kendali AVR beserta ceiling voltage dan pembanding statis [S1] [S2]. Pembahasan dikaitkan langsung dengan standar IEEE 421.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan adalah definisi eksplisit topik yang diulas dan topik yang dialihkan ke buku terpisah untuk menjaga konsistensi katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur buku bergerak dari taksonomi (Bab 1–2) → perangkat keras (Bab 3–6) → kendali dan dinamika (Bab 7–15) → pengujian, diagnostik, studi kasus, dan spesifikasi (Bab 16–19).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek PLTU 100 MVA, pemilihan antara AC1A dan ST1A serta penyetelan AVR/OEL sepenuhnya berada di dalam Buku 10. Sebaliknya, regulator tegangan alternator 12 V kendaraan bermotor berada di luar cakupan buku ini. Latihan: petakan dua bab yang langsung Anda rujuk saat mendiagnosis dioda berputar putus.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas sistem eksitasi pada alternator kecil (belum dialokasikan — kandidat buku baru).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan pembaca dari Bab 1 menuju Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan pemeliharaan dan model IEEE 421.5 pembangkit skala besar dengan regulator terintegrasi pada alternator kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Klasifikasi Sistem Eksitasi menurut Sumber Daya dan Topologi (IEEE 421.5)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengelompokan resmi sistem eksitasi IEEE Std 421.5 menjadi Tipe DC, Tipe AC, dan Tipe ST beserta kriteria pemilihannya.</p>
  <details>
  <summary><h3>A. Tiga keluarga utama: Tipe DC, Tipe AC, dan Tipe ST</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis tiga keluarga utama: tipe dc, tipe ac, dan tipe st pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketiga kelas sistem eksitasi berdasarkan sumber daya listrik dan cara penyaluran arus ke rotor utama.</p>
  <h4>Poin bahasan</h4><p>IEEE Std 421.5 membagi sistem eksitasi menjadi Tipe DC (menggunakan generator arus searah berkomutator), Tipe AC (menggunakan alternator exciter dan penyearah statis atau berputar), serta Tipe ST (memanfaatkan transformator eksitasi dan penyearah statis terkendali) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Model penamaan standar menggunakan akhiran kode numerik-huruf seperti DC1A, AC1A, AC4A, ST1A, dan ST4B untuk menunjukkan variasi umpan balik dan catu daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumber daya medan utama menentukan ketergantungan pada poros mekanis (Tipe DC dan AC) versus tegangan terminal bus generator (Tipe ST).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA tua tahun 1970-an, eksitasi umumnya bertipe DC1A dengan generator DC terkopel poros. Unit modern industri migas cenderung memakai AC1A (brushless) karena bebas sikat, sedangkan unit PLTU/PLTGU jaringan besar sering memakai ST1A. Latihan: kelompokkan eksiter dengan trafo daya dari terminal stator dan jembatan thyristor penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur hibrida langka yang tidak tercantum dalam keluarga utama IEEE 421.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan pembahasan detail di Bab 3 (DC), Bab 4–5 (AC brushless), dan Bab 6 (ST statis).</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua sistem eksitasi dengan AVR digital sebagai 'eksitasi statis'; sebuah AC1A brushless pun tetap memakai AVR digital.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan mekanisme penyaluran daya: sikat/komutator vs tanpa sikat vs slip ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perbandingan mekanisme penyaluran daya: sikat/komutator vs tanpa sikat vs slip ring pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan antarmuka listrik-mekanis yang memindahkan arus medan dari bagian diam ke rotor berputar.</p>
  <h4>Poin bahasan</h4><p>Tipe DC memakai komutator dan sikat untuk menyalurkan DC ke slip ring rotor utama. Tipe AC brushless memindahkan daya melalui celah udara ke jangkar exciter berputar lalu menyearahkannya di poros tanpa sikat. Tipe ST menyalurkan DC dari kabinet diam ke rotor lewat slip ring dan sikat karbon [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Komutator adalah silinder bersegmen tembaga yang menyearahkan arus jangkar DC secara mekanis. Slip ring adalah cincin logam utuh untuk meneruskan arus DC ke lilitan medan rotor tanpa proses komutasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkat perawatan mekanis berurutan dari tertinggi ke terendah: DC (komutator + slip ring) → ST (slip ring saja) → AC brushless (tanpa sikat maupun slip ring).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah pembangkit lepas pantai mengoperasikan generator 25 MVA di atmosfer uap garam, meniadakan sikat dan slip ring dengan AC brushless memangkas risiko percikan bunga api dan downtime pembersihan karbon. Latihan: jelaskan perbedaan jumlah kontak gesek pada Tipe DC dibandingkan Tipe ST.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi material grafit/metal-grafit sikat karbon secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan prosedur perawatan di Bab 17.A–17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira eksitasi statis (ST1A) bebas sikat karbon; faktanya Tipe ST masih memakai slip ring dan sikat pada rotor generator utama.</p>
  </details>
  <details>
  <summary><h3>C. Tipe DC: DC1A, DC2A, dan DC4B dalam konteks instalasi lama</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis tipe dc: dc1a, dc2a, dan dc4b dalam konteks instalasi lama pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi variasi model Tipe DC yang masih banyak dijumpai pada proyek retrofit pembangkit.</p>
  <h4>Poin bahasan</h4><p>DC1A adalah eksiter DC konvensional dengan AVR kontinu dan suplai mandiri atau terpisah. DC2A mengambil daya penguat AVR dari terminal generator sehingga keluarannya terpengaruh penurunan tegangan terminal. DC4B mewakili pembaruan kontroler PID digital pada eksiter DC lama [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>K_E adalah konstanta eksiter DC, T_E adalah konstanta waktu medan eksiter DC (s), dan S_E(E_fd) adalah fungsi saturasi eksiter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan diferensial dasar eksiter DC: T_E · dE_fd/dt = V_R − (K_E + S_E(E_fd)) · E_fd.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila sebuah eksiter DC1A memiliki K_E = 1,0, S_E = 0,10 pada E_fd = 2,0 pu, dan T_E = 0,6 s, maka untuk menahan E_fd konstan 2,0 pu dibutuhkan tegangan penguat steady-state V_R = (1,0 + 0,10) × 2,0 = 2,20 pu. Latihan: hitung laju awal kenaikan E_fd apabila V_R tiba-tiba dinaikkan ke 3,40 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi gulungan kompensasi mesin DC secara rinci (dirujuk ke buku Mesin Arus Searah).</p>
  <h4>Keterkaitan</h4><p>Diperluas dalam Bab 3 dan pemodelan dinamis Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor saturasi S_E ketika menyimulasikan DC1A pada titik ceiling voltage sehingga estimasi kebutuhan V_R meleset jauh.</p>
  </details>
  <details>
  <summary><h3>D. Tipe AC: AC1A brushless, AC4A thyristor, dan PMG (Permanent Magnet Generator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis tipe ac: ac1a brushless, ac4a thyristor, dan pmg (permanent magnet generator) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sumber daya eksitasi Tipe AC berdasarkan jenis penyearah dan keberadaan PMG.</p>
  <h4>Poin bahasan</h4><p>AC1A memakai alternator exciter terbalik dan jembatan dioda berputar tak terkendali. AC4A memakai penyearah thyristor statis yang dicatu exciter AC sehingga responsnya lebih cepat dan sanggup membalik tegangan. Banyak unit AC menambahkan PMG pada poros yang sama agar suplai AVR bebas dari gangguan tegangan terminal [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PMG (Permanent Magnet Generator) adalah generator kecil bermagnet permanen yang terkopel pada poros utama untuk menyediakan daya listrik otonom bagi AVR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelebihan utama PMG adalah V_AVR tetap 100% stabil walaupun tegangan terminal generator utama merosot akibat hubung singkat tiga fasa dekat bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator 30 MVA dengan PMG 400 Hz, saat hubung singkat bus menjatuhkan V_t ke 0,25 pu selama 150 ms, PMG tetap menyuplai daya penuh ke AVR sehingga tegangan medan exciter dapat langsung didorong ke ceiling voltage. Latihan: bandingkan keunggulan AC1A+PMG dibanding ST1A saat terjadi hubung singkat dekat terminal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain magnet permanen NdFeB atau SmCo pada rotor PMG.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis arsitektur brushless pada Bab 4 dan ceiling voltage Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira PMG sendiri yang langsung memberi arus ke lilitan medan rotor utama; PMG hanya mencatu rangkaian daya AVR yang selanjutnya mengendalikan medan exciter.</p>
  </details>
  <details>
  <summary><h3>E. Tipe ST: ST1A potensial-terkendali dan ST2A compound-source</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis tipe st: st1a potensial-terkendali dan st2a compound-source pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem eksitasi statis yang hanya memakai trafo potensial dengan yang memakai trafo arus dan tegangan gabungan.</p>
  <h4>Poin bahasan</h4><p>ST1A mengambil seluruh daya dari transformator eksitasi potensial (PPT) yang terhubung ke terminal stator. ST2A menggabungkan trafo tegangan dan trafo arus (kompon) sehingga saat hubung singkat arus stator tinggi tetap menopang tegangan eksitasi [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>PPT (Power Potential Transformer) adalah trafo penurun tegangan khusus untuk mencatu jembatan penyearah thyristor eksitasi statis. Field flashing adalah injeksi arus DC sementara saat start untuk membangun tegangan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ST1A, batas tegangan ceiling efektif sebanding dengan tegangan terminal aktual: V_ceil,eff = V_t,pu · V_ceil,nom.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah ST1A memiliki V_ceil,nom = 2,40 pu pada tegangan nominal 1,00 pu, maka saat gangguan bus menurunkan V_t ke 0,45 pu, tegangan ceiling efektifnya turun menjadi 0,45 × 2,40 = 1,08 pu. Latihan: sebutkan mengapa ST1A membutuhkan baterai field flashing saat start dari kondisi mati total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan inti magnetik PPT maupun rasio CT kompon ST2A.</p>
  <h4>Keterkaitan</h4><p>Dijelaskan mendalam sebagai pembanding kinerja pada Bab 6 dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ST1A mampu mempertahankan ceiling penuh saat tegangan stator nol; tanpa bantuan trafo arus (seperti ST2A), suplai PPT ikut menghilang bersama tegangan terminal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: DC Exciter (Komutator): Prinsip Kerja, Rangkaian, dan Karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur, persamaan dasar, self-excited vs separately excited, dan keterbatasan komutasi pada eksiter DC tradisional.</p>
  <details>
  <summary><h3>A. Konstruksi eksiter DC: medan stator, jangkar rotor, komutator, dan sikat</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konstruksi eksiter dc: medan stator, jangkar rotor, komutator, dan sikat pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen utama DC exciter yang terkopel pada poros generator sinkron atau digerakkan motor terpisah.</p>
  <h4>Poin bahasan</h4><p>DC exciter adalah generator DC shunt atau terpisah yang statornya berisi kutub medan berarus kecil dan rotornya membawa belitan jangkar penghasil arus medan utama. Komutator tembaga dan sikat karbon menyearahkan arus bolak-balik induksi jangkar menjadi DC [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f,exc adalah arus medan eksiter DC (A), E_exc adalah GGL jangkar eksiter (V), R_a,exc adalah resistansi jangkar (Ω), dan V_brush adalah jatuh tegangan kontak sikat (umumnya ~2 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan terminal eksiter DC: V_f = E_exc − I_f · R_a,exc − V_brush.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah DC exciter menghasilkan E_exc = 256 V pada beban medan penuh I_f = 600 A dengan R_a,exc = 0,04 Ω dan jatuh tegangan sikat 2 V. Tegangan terminal keluarannya sebesar V_f = 256 − (600 × 0,04) − 2 = 230 V. Latihan: hitung efisiensi elektris kasar keluaran jangkar apabila daya rugi medan eksiter 4 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori belitan lap/wave mesin arus searah.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode penguatan medan di Subbab 3.B dan diagnosis gangguan sikat di Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jatuh tegangan sikat saat menghitung karakteristik beban ringan DC exciter tegangan rendah.</p>
  </details>
  <details>
  <summary><h3>B. Self-excited vs separately excited DC exciter dan pilot exciter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis self-excited vs separately excited dc exciter dan pilot exciter pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sumber daya lilitan medan eksiter DC terhadap kestabilan tegangan dan keandalan respons.</p>
  <h4>Poin bahasan</h4><p>Eksiter self-excited mengambil arus medannya dari tegangan keluarannya sendiri melalui reostat atau AVR, sedangkan separately excited dicatu dari sumber eksternal stabil seperti pilot exciter atau baterai [S1] [S3]. Sistem pilot exciter menghilangkan risiko gagal bangun tegangan akibat hilangnya magnetisme sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot exciter adalah generator DC kecil (atau PMG) satu poros yang hanya bertugas mencatu medan eksiter utama. Residual magnetism adalah fluks sisa inti besi saat arus medan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk self-excited: tegangan stabil tercapai pada perpotongan kurva OCC eksiter dengan garis beban resistansi medan V = R_f,exc · I_f,exc.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika eksiter self-excited memiliki resistansi kritis R_krit = 30 Ω pada kecepatan nominal dan diset pada R_f,exc = 22 Ω, tegangan akan terbangun hingga titik saturasi. Bila kontak sikat kotor menambah 10 Ω sehingga total menjadi 32 Ω (&gt; R_krit), tegangan gagal terbangun. Latihan: jelaskan keuntungan pilot exciter saat terjadi penurunan tegangan terminal mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian starter motor-generator set eksternal.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan prosedur troubleshooting failure to build up pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor medan terlalu besar saat pengasutan awal eksiter self-excited sehingga melewati garis singgung kemiringan OCC.</p>
  </details>
  <details>
  <summary><h3>C. Kurva karakteristik beban dan reaksi jangkar eksiter DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kurva karakteristik beban dan reaksi jangkar eksiter dc pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis penurunan tegangan terminal DC exciter seiring naiknya arus medan beban utama.</p>
  <h4>Poin bahasan</h4><p>Saat arus beban medan I_f meningkat, jatuh tegangan resistansi jangkar (I_f·R_a,exc) dan efek demagnetisasi reaksi jangkar menurunkan tegangan keluaran eksiter [S3]. Kutub bantu (interpole) digunakan untuk memperbaiki proses komutasi agar percikan sikat minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Armature reaction adalah distorsi dan pelemahan fluks medan utama akibat MMF yang dihasilkan arus jangkar. Interpole adalah kutub kecil seri dengan jangkar di antara kutub utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Regulasi tegangan inherent eksiter DC: VR_exc = (V_nl − V_fl) / V_fl × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksiter DC memiliki tegangan tanpa beban V_nl = 265 V dan turun menjadi V_fl = 250 V pada arus beban penuh 500 A dengan eksitasi medan konstan. Regulasi inherennya sebesar (265 − 250) / 250 × 100% = 6,0%. Latihan: jelaskan mengapa penambahan AVR menghilangkan dampak penurunan tegangan 6% tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung distribusi kerapatan fluks celah udara menggunakan metode elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan penambahan loop tertutup AVR pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggeser posisi dudukan sikat keluar dari bidang netral listrik secara sembarangan untuk meredam percikan; pada beban berbeda justru memperburuk komutasi.</p>
  </details>
  <details>
  <summary><h3>D. Konstanta waktu dan keterbatasan laju respons eksiter DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konstanta waktu dan keterbatasan laju respons eksiter dc pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keterlambatan waktuinherent eksiter DC akibat induktansi lilitan medan eksiter dan utama.</p>
  <h4>Poin bahasan</h4><p>Terdapat dua keterlambatan utama berurutan (cascaded lag): konstanta waktu medan eksiter T_E (biasanya 0,3–1,0 s) dan konstanta waktu medan generator utama T'_do (2–8 s). Akibatnya, DC exciter memiliki respons paling lambat dibandingkan AC4A dan ST1A [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T_E = L_f,exc / R_f,exc adalah konstanta waktu listrik lilitan medan eksiter DC (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi alih linearisasi eksiter DC orde satu: G_exc(s) = K_exc / (1 + s·T_E).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah DC exciter mempunyai L_f,exc = 12 H dan R_f,exc = 20 Ω sehingga T_E = 12 / 20 = 0,60 s. Saat diberi perubahan step tegangan penguat, arus medan eksiter baru mencapai 63,2% dari perubahan penuh pada t = 0,60 s dan 95% pada t = 3 × 0,60 = 1,80 s. Latihan: hitung T_E bila resistansi seri pemaksa ditambahkan sebesar 10 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi alih tertutup dengan feedback stabilizer K_F (rate feedback).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding angka T_r dan ERR terhadap AC1A dan ST1A di Bab 9 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dampak kaskade T_E dan T'_do sehingga merancang penguatan AVR terlalu tinggi yang memicu osilasi frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Keausan komutator, pembatasan arus komutasi, dan strategi retrofit modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis keausan komutator, pembatasan arus komutasi, dan strategi retrofit modern pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai batas fisik keandalan DC exciter serta opsi modernisasinya di pembangkit yang masih beroperasi.</p>
  <h4>Poin bahasan</h4><p>Debu karbon konduktif, alur aus pada komutator, serta kelangkaan suku cadang menjadikan DC exciter jarang dipasang pada unit baru. Saat diretrofit, pengelola umumnya memilih mempertahankan eksiter DC namun mengganti AVR elektro-mekanis ke AVR digital, atau mengganti seluruhnya ke ST1A/AC1A [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Retrofit parsial mengganti kontroler (AVR) saja, sedangkan retrofit penuh mengganti kontroler beserta mesin eksiter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keputusan retrofit membandingkan MTBF komponen, durasi outage penggantian, dan ketersediaan ruang fisik di sekitar poros serta ruang kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA 20 MW, mempertahankan eksiter DC sehat namun mengganti regulator mekanis tua ke AVR digital menekan biaya investasi awal sekitar 60% dibandingkan membongkar poros untuk pemasangan brushless exciter. Latihan: sebutkan dua alasan kapan retrofit penuh ke ST1A tetap lebih disarankan daripada mempertahankan DC exciter.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun RAB pengadaan komersial spesifik vendor.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke analisis biaya siklus hidup Bab 18.C dan studi kasus retrofit Bab 19.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan AVR digital baru akan menghilangkan masalah mekanis percikan sikat pada komutator yang memang sudah aus atau beralur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arsitektur Brushless Exciter (Inverted AC Generator dan Rotating Diode)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip kerja exciter AC terbalik, perpindahan daya tanpa sikat, dan integrasi mekanis jembatan penyearah pada poros rotor.</p>
  <details>
  <summary><h3>A. Konsep inverted AC generator: medan di stator, jangkar di rotor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konsep inverted ac generator: medan di stator, jangkar di rotor pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa konstruksi eksiter brushless sengaja membalik posisi lilitan terhadap generator sinkron utama.</p>
  <h4>Poin bahasan</h4><p>Pada brushless exciter, lilitan medan DC berada di stator (diam) sehingga daya kendali dari AVR mudah masuk tanpa sikat. Lilitan jangkar tiga fasa ditempatkan di rotor (berputar) sehingga arus AC yang dibangkitkan langsung menuju jembatan dioda yang turut berputar di poros sama [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Inverted AC exciter adalah generator sinkron kecil dengan kutub medan stator dan jangkar polifasa berputar. Frekuensi listrik keluaran f_exc = p_exc · n / 120.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena jangkar berputar bersama poros rotor utama, keluaran DC penyearah langsung dihubungkan lewat batang konduktor di sepanjang atau di dalam poros menuju lilitan medan generator utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator sinkron 4 kutub berputar pada 1.500 rpm (50 Hz) memakai brushless exciter 12 kutub pada poros yang sama. Frekuensi AC keluaran exciter sebesar f_exc = (12 × 1.500) / 120 = 150 Hz. Frekuensi lebih tinggi ini memperkecil ukuran inti dan mengurangi riak keluaran penyearah. Latihan: hitung frekuensi exciter bila jumlah kutub exciter adalah 8 pada 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung dimensi laminasi slot jangkar exciter.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke perancangan jembatan dioda berputar pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi listrik exciter brushless selalu sama dengan frekuensi jaringan 50/60 Hz; banyak exciter dirancang pada 100–250 Hz untuk menekan riak.</p>
  </details>
  <details>
  <summary><h3>B. Jalur aliran energi: PMG → AVR → medan exciter → jangkar exciter → dioda → medan utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis jalur aliran energi: pmg → avr → medan exciter → jangkar exciter → dioda → medan utama pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri secara utuh rantai konversi dan pengendalian daya mulai dari suplai AVR hingga fluks rotor utama.</p>
  <h4>Poin bahasan</h4><p>Daya AC frekuensi menengah dari PMG disearahkan dan diatur oleh AVR untuk mencatu lilitan medan diam exciter. Fluks stator exciter menginduksikan tegangan AC tiga fasa di jangkar berputar, lalu jembatan dioda berputar mengubahnya menjadi arus DC bagi lilitan medan generator utama [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tahapan amplifikasi daya: daya kontrol milowatt di DSP AVR → watt/kilowatt di medan exciter → puluhan/ratusan kilowatt di medan generator utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penguatan daya total: G_P = P_f,utama / P_f,exciter (umumnya berkisar 20 hingga 80 kali).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika generator 40 MVA membutuhkan daya medan utama 160 kW sementara daya medan stator exciter hanya 4 kW, maka penguatan daya eksiter brushless adalah 160 / 4 = 40 kali. Latihan: jelaskan efeknya jika salah satu sekring dioda pada poros putus terhadap arus medan exciter yang harus disediakan AVR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian regulator daya PMG tiga fasa secara internal.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan diagram blok pemodelan IEEE AC1A di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan dan arus medan utama dapat diukur langsung dengan kabel tetap tanpa sensor telemetri; ketiadaan slip ring membuat pengukuran langsung harus melalui estimasi atau telemetri.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan intrinsik: tidak adanya pembalikan tegangan (unidirectional rectifier)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis keterbatasan intrinsik: tidak adanya pembalikan tegangan (unidirectional rectifier) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak penggunaan dioda tak terkendali terhadap kemampuan de-eksitasi cepat.</p>
  <h4>Poin bahasan</h4><p>Karena jembatan dioda berputar tidak memiliki kontrol sudut penyulutan (α), tegangan keluaran DC ke medan generator utama selalu bernilai nol atau positif [S1] [S2]. Saat terjadi pelepasan beban penuh (load rejection), peluruhan fluks hanya bisa berlangsung pasif mengikuti konstanta waktu lilitan rotor utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Unidirectional excitation adalah sistem yang hanya mampu mendorong tegangan medan V_f ≥ 0 dan tidak mampu menghasilkan tegangan balik negatif (inverter mode).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju penurunan arus medan dibatasi pada dI_f/dt = −(R_f · I_f) / L_f ketika tegangan exciter diturunkan ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator dengan konstanta waktu medan T'_do = 6,0 s, jika V_f langsung dipotong ke nol dari 1,0 pu, arus medan memerlukan waktu sekitar 3 × 6,0 = 18 s untuk meluruh ke 5% bila tidak dibantu efek hubung singkat atau perubahan beban (jauh lebih lambat dibanding tegangan balik negatif ST1A). Latihan: sebutkan mengapa beberapa unit industri tetap menerima keterbatasan ini demi bebas sikat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksperimen sakelar IGBT berputar komersial skala riset.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan kemampuan inverter ST1A pada Bab 6, Bab 11, dan Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menyalin parameter tegangan negatif V_Rmin = −4 pu ke dalam model penyearah dioda berputar padahal fisika dioda melarang arus balik dari medan ke exciter.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi mekanis roda dioda, heatsink, dan gaya sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis integrasi mekanis roda dioda, heatsink, dan gaya sentrifugal pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tuntutan mekanis pemasangan komponen semikonduktor di atas poros berputar kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Dioda berputar, sekring cepat, dan resistor/varistor proteksi dipasang simetris pada roda penyearah (rotating rectifier wheel) untuk menjaga keseimbangan dinamik poros. Gaya sentrifugal pada 3.000 rpm memaksa komponen diikat kokoh dan diuji terhadap beban mekanis tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal F_c = m · ω² · r, dengan m massa komponen (kg), ω kecepatan sudut (rad/s), dan r jari-jari pemasangan dari sumbu poros (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada putaran N (rpm), percepatan sentrifugal dalam kelipatan gravitasi g sebesar G = (ω² · r) / 9,81.</p>
  <h4>Contoh &amp; latihan</h4><p>Modul dioda bermassa 0,25 kg dipasang pada jari-jari r = 0,20 m pada rotor generator 2 kutub berkecepatan 3.000 rpm (ω = 314,16 rad/s). Percepatan sentrifugalnya mencapai (314,16² × 0,20) / 9,81 ≈ 2.012 g, menghasilkan gaya radial 4,93 kN. Latihan: hitung ulang gaya radial tersebut jika kecepatan rotor hanya 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan elemen hingga (FEA) pada baut pengikat roda dioda.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan kemasan dioda stud-mount/disc dan perawatan mekanis Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti dioda berputar rusak dengan dioda standar penyearah diam tanpa sertifikasi ketahanan gaya sentrifugal dan kesesuaian berat penyeimbang.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan lingkungan industri dan aplikasi khas brushless exciter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis keunggulan lingkungan industri dan aplikasi khas brushless exciter pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan skenario operasi di mana arsitektur brushless unggul dibanding DC dan statis.</p>
  <h4>Poin bahasan</h4><p>Absennya sikat dan percikan api membuat eksiter brushless menjadi standar utama untuk pabrik petrokimia, tambang, anjungan lepas pantai (hazardous area Zone 1/2), serta pembangkit yang menuntut interval perawatan panjang tanpa pembersihan debu karbon [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Hazardous area adalah zona industri yang berpotensi mengandung gas atau debu mudah terbakar sehingga membatasi sumber percikan listrik terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter seleksi mencakup klasifikasi area (IEC 60079), target interval pemeliharaan (TBM), dan kebutuhan kecepatan ERR jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kilang LNG memilih generator turbin gas 35 MVA bertipe brushless AC1A agar terhindar dari kewajiban purging bertekanan khusus pada ruang sikat yang diperlukan apabila memakai slip ring ST1A. Latihan: sebutkan satu kekurangan utama AC1A jika kilang tersebut disambungkan ke jaringan transmisi lemah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian sertifikasi Ex-d atau Ex-p menurut IEC 60079.</p>
  <h4>Keterkaitan</h4><p>Dirangkum ke dalam matriks pemilihan topologi Bab 18.E.</p>
  <h4>Kesalahan umum</h4><p>Memilih brushless exciter tanpa mengecek apakah kebutuhan laju pemadaman medan darurat dari grid code menuntut tegangan negatif inverter mode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Jembatan Dioda Berputar (Rotating Rectifier): Rating, Proteksi, dan Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan rating tegangan dan arus dioda jembatan tiga fasa berputar, proteksi transien lonjakan tegangan, serta pemantauan kegagalan dioda.</p>
  <details>
  <summary><h3>A. Topologi jembatan 3 fasa gelombang penuh (6-pulsa) dan parameter gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis topologi jembatan 3 fasa gelombang penuh (6-pulsa) dan parameter gelombang pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara tegangan AC fasa-fasa jangkar exciter dan keluaran DC ke medan utama.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi standar rotating rectifier adalah jembatan 6-pulsa (enam cabang dioda, atau kelipatannya paralel untuk redundansi arus N+1). Setiap dioda menghantar selama 120° listrik dalam satu siklus dengan frekuensi riak dasar enam kali frekuensi AC exciter [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>V_LL adalah tegangan RMS fasa-fasa exciter (V), V_dc adalah tegangan rata-rata keluaran DC (V), I_dc adalah arus beban medan (A), dan I_d,avg adalah arus rata-rata tiap cabang dioda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan jatuh tegangan dan overlap komutasi: V_dc = (3√2 / π)·V_LL ≈ 1,35·V_LL. Untuk satu dioda per lengan: I_d,avg = I_dc / 3 dan I_d,rms = I_dc / √3.</p>
  <h4>Contoh &amp; latihan</h4><p>Exciter brushless menghasilkan V_LL = 220 V RMS dan memasok arus medan beban penuh I_dc = 900 A ke rotor utama. Keluaran DC ideal sebesar V_dc = 1,35 × 220 = 297 V. Jika tiap lengan hanya memakai satu dioda, arus rata-rata per dioda 900 / 3 = 300 A dan arus efektif 900 / √3 = 519,6 A. Latihan: hitung ulang arus rata-rata tiap dioda bila dua dioda dipasang paralel per lengan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus jatuh tegangan komutasi reaktansi bocor exciter secara penuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konstruksi Bab 4 dan menjadi dasar diagnostik harmonisa riak di Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Merancang rating dioda hanya berdasarkan arus rata-rata I_dc/3 tanpa memeriksa kemampuan pemanasan efektif I_d,rms dan kondisi forcing.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan rating PIV (Peak Inverse Voltage) dan margin keamanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis penentuan rating piv (peak inverse voltage) dan margin keamanan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tegangan balik puncak minimum dioda dengan memperhitungkan lonjakan transien saat gangguan stator.</p>
  <h4>Poin bahasan</h4><p>Dioda berputar wajib tahan tidak hanya terhadap puncak tegangan normal √2·V_LL, melainkan juga terhadap lonjakan tegangan terinduksi dari rotor utama selama hubung singkat tiga fasa atau asinkronisasi [S4] [S7]. Margin desain industri umumnya 2,5 hingga 4 kali puncak normal.</p>
  <h4>Definisi &amp; notasi</h4><p>PIV atau V_RRM adalah Peak Repetitive Reverse Voltage maksimum yang sanggup ditahan dioda tanpa tembus balik (breakdown).</p>
  <h4>Rumus &amp; prosedur</h4><p>PIV_min = k_safety · √2 · V_LL, dengan k_safety tipikal 2,5–4,0 (sering ditambah faktor ceiling voltage).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada exciter dengan V_LL nominal = 220 V (puncak 311,1 V) dan ceiling forcing 1,8 pu (puncak 560 V), penggunaan margin keamanan 2,5 kali terhadap puncak forcing menuntut V_RRM ≥ 2,5 × 560 = 1.400 V; biasanya dipilih dioda standar kelas 1.600 V atau 1.800 V. Latihan: tentukan V_RRM minimum bila V_LL nominal = 300 V dengan margin sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kurva derating tegangan terhadap suhu sambungan (junction temperature).</p>
  <h4>Keterkaitan</h4><p>Mendukung penentuan proteksi snubber dan varistor pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih dioda 600 V hanya karena V_dc nominal 297 V; lonjakan saat hubung singkat terminal generator langsung menjebol dioda ber-PIV rendah.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi lonjakan tegangan (MOV/RC snubber) dan sekring cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis proteksi lonjakan tegangan (mov/rc snubber) dan sekring cepat pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membatasi overvoltage transien dan mengisolasi dioda yang mengalami hubung singkat.</p>
  <h4>Poin bahasan</h4><p>Rangkaian RC snubber dan Metal Oxide Varistor (MOV) dipasang paralel di sisi AC atau DC roda penyearah untuk menyerap lonjakan tegangan switching dan tegangan induksi balik medan [S7]. Sekring cepat (semiconductor fuse) dipasang seri tiap dioda untuk memutus arus hubung singkat internal sebelum merusak lilitan exciter.</p>
  <h4>Definisi &amp; notasi</h4><p>I²t adalah kapasitas energi leleh (melting/clearing integral) yang menentukan koordinasi antara sekring cepat dan ketahanan termal chip dioda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koordinasi proteksi: nilai total clearing I²t sekring harus lebih kecil dari rating withstand I²t dioda pada suhu operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dioda berputar mempunyai ketahanan lonjakan I²t = 180.000 A²s, maka sekring cepat seri yang dipilih harus memiliki total clearing I²t di bawah nilai tersebut (misalnya 110.000 A²s) agar sekring putus terlebih dahulu saat dioda hubung singkat. Latihan: jelaskan risiko bila sekring standar industri berkecepatan lambat dipakai sebagai pengganti sekring semikonduktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konstanta waktu termal sementara heatsink rotor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis mekanis roda dioda di Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda berputar tanpa sekring maupun varistor sehingga satu dioda shorted langsung membakar seluruh lilitan jangkar exciter.</p>
  </details>
  <details>
  <summary><h3>D. Dampak open diode vs shorted diode terhadap kinerja exciter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak open diode vs shorted diode terhadap kinerja exciter pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konsekuensi elektris dan urgensi penanganan antara dioda terbuka dan dioda hubung singkat.</p>
  <h4>Poin bahasan</h4><p>Open diode (atau sekring putus) menyisakan 5 dari 6 lengan aktif, menaikkan riak keluaran dan sedikit meningkatkan arus medan exciter untuk mempertahankan tegangan terminal. Shorted diode tanpa sekring putus menciptakan hubung singkat fasa-ke-fasa di jangkar exciter dengan arus sangat tinggi dan risiko getaran mekanis rotor [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Asimetri fasa adalah kondisi ketidakseimbangan arus di ketiga fasa jangkar exciter akibat satu cabang penyearah tidak bekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada konfigurasi satu dioda per lengan, putusnya satu dioda menaikkan beban arus efektif dioda pasangannya dan memunculkan komponen harmonisa dasar f_exc pada arus medan exciter.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah exciter 120 Hz normalnya menghasilkan riak harmonisa dominan pada 6 × 120 = 720 Hz. Jika satu dioda putus (open), tegangan riak pada sisi medan utama langsung memunculkan komponen kuat 120 Hz disertai kenaikan arus medan exciter sekitar 10%–20%. Latihan: jelaskan mengapa generator wajib segera diturunkan atau dihentikan saat terjadi indikasi shorted diode.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjalankan simulasi harmonisa FFT multi-siklus pada ruang rotor.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung prosedur diagnosis lapangan Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira open diode sama berbahayanya atau malah mengabaikannya selama berbulan-bulan hingga sisa dioda ikut overheat dan gagal beruntun.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip kerja detektor kegagalan dioda berputar (RDM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis prinsip kerja detektor kegagalan dioda berputar (rdm) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan metode pemantauan non-kontak untuk mendeteksi dioda putus atau hubung singkat saat mesin beroperasi.</p>
  <h4>Poin bahasan</h4><p>Rotating Diode Monitor (RDM) membaca sinyal AC yang terinduksi pada arus medan stator exciter atau melalui kumparan pencari fluks (search coil) di celah udara. Perubahan spektrum harmonisa memicu alarm dioda terbuka atau perintah trip dioda hubung singkat tanpa perlu sikat atau baterai di rotor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Search coil adalah kumparan sensor kecil yang dipasang di stator exciter untuk menangkap variasi fluks magnetik asimetris akibat gangguan di jembatan berputar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator rasio deteksi membandingkan amplitudo harmonisa gangguan (1·f_exc atau 2·f_exc) terhadap komponen normal DC atau riak 6·f_exc.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit 1.500 rpm (exciter 150 Hz), sistem RDM menetapkan ambang alarm saat rasio amplitudo komponen 150 Hz melampaui 15% arus medan exciter selama lebih dari 5 detik (mencegah alarm palsu akibat transien hubung singkat luar). Latihan: sebutkan dua penyebab alarm palsu RDM yang perlu dicek operator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur telemetri RF nirkabel pemantau suhu dioda.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian bahasan brushless exciter (Bab 4–5) sebelum masuk ke pembanding statis di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mematikan sinyal trip RDM secara permanen karena alarm palsu saat transien jaringan tanpa menaikkan waktu tunda filter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem Eksitasi Statis Berbasis Thyristor sebagai Pembanding Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan sistem eksitasi statis (ST1A) berbasis trafo eksitasi dan jembatan thyristor sebagai tolok ukur kecepatan respons terhadap DC dan brushless.</p>
  <details>
  <summary><h3>A. Arsitektur ST1A: Power Potential Transformer (PPT), thyristor, dan slip ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arsitektur st1a: power potential transformer (ppt), thyristor, dan slip ring pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan komponen utama eksitasi statis yang menyalurkan daya langsung dari terminal stator ke rotor.</p>
  <h4>Poin bahasan</h4><p>Pada ST1A, transformator eksitasi (PPT) menurunkan tegangan terminal generator (misalnya 13,8 kV ke 400–600 V) lalu memasukkannya ke jembatan thyristor tiga fasa terkendali. Keluaran DC disalurkan ke lilitan medan rotor utama melalui pemutus medan (field circuit breaker) dan slip ring [S2] [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>PPT adalah transformator daya eksitasi kering (cast-resin) atau minyak yang dirancang menahan harmonisa penyulutan thyristor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio tegangan PPT ditentukan agar pada sudut penyulutan nominal (misalnya α = 60°–75°), tegangan DC jembatan sama dengan V_f,rated, sementara pada α ≈ 0°–15° tersedia ceiling voltage penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator dengan V_f,rated = 250 V membutuhkan ceiling voltage 625 V (2,5 pu). Jika dipilih sudut penyulutan minimum α_min = 15° (cos 15° = 0,966), tegangan sekunder PPT RMS harus memenuhi V_LL = 625 / (1,35 × 0,966) ≈ 479 V (dipilih standar 480 V). Latihan: hitung tegangan DC maksimum bila sudut penyulutan diturunkan ke α = 10°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan impedansi hubung singkat maupun faktor K-factor harmonisa trafo PPT.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi studi kasus perbandingan DC1A vs AC1A vs ST1A di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih tegangan sekunder PPT terlalu rendah sehingga jembatan thyristor tidak memiliki cukup ruang sudut penyulutan untuk mencapai ceiling voltage saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>B. Kendali sudut penyulutan α (firing angle) dan mode penyearah vs inverter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kendali sudut penyulutan α (firing angle) dan mode penyearah vs inverter pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kemampuan unik jembatan thyristor penuh dalam menghasilkan tegangan positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari dioda berputar, thyristor (SCR) hanya mulai menghantar saat menerima pulsa gate pada sudut α. Untuk 0° hingga kurang dari 90°, keluaran V_dc bernilai positif (mode penyearah / forcing). Untuk lebih dari 90° hingga sekitar 150°, V_dc menjadi negatif (mode inverter / de-eksitasi cepat) [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut penyulutan α adalah sudut tunda listrik sejak titik komutasi alami hingga pulsa pemicu diberikan ke gate thyristor. α_max (inverter limit, biasanya 140°–150°) dibatasi untuk mencegah kegagalan komutasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan rata-rata jembatan thyristor penuh 6-pulsa: V_dc = (3√2 / π)·V_LL·cos α ≈ 1,35·V_LL·cos α.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V_LL sekunder PPT = 480 V: saat forcing α = 15°, V_dc = 1,35 × 480 × cos 15° = +625,9 V; saat steady-state α = 67°, V_dc = 1,35 × 480 × cos 67° = +253,2 V; saat de-eksitasi inverter α = 145°, V_dc = 1,35 × 480 × cos 145° = −530,8 V. Latihan: hitung V_dc pada α = 90° dan jelaskan artinya bagi arus medan yang masih mengalir.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan diagram bentuk gelombang arus harmonisa fasa AC akibat sudut komutasi μ.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan de-eksitasi ST1A yang dianalisis lagi di Bab 11 dan Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut inverter terlalu dekat 180° (misalnya 175°); waktu padam thyristor yang tidak cukup memicu commutation failure (shoot-through AC).</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian field flashing dan kondisi black-start</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis rangkaian field flashing dan kondisi black-start pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana eksiter statis membangun tegangan awal ketika terminal generator belum bertegangan.</p>
  <h4>Poin bahasan</h4><p>Saat start awal, tegangan terminal stator masih nol sehingga PPT belum bisa mencatu thyristor. Rangkaian field flashing menyuntikkan arus DC sementara dari baterai stasiun (110/125 V DC) ke lilitan medan rotor hingga tegangan terminal terbangun 10%–20% nominal dan jembatan thyristor mengambil alih [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Blocking diode adalah dioda daya yang dipasang seri dengan suplai baterai field flashing untuk mencegah arus balik ke sistem baterai ketika tegangan medan naik di atas tegangan baterai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pelepasan flashing: kontaktor field flashing dilepas otomatis saat V_t melampaui ambang setpoint (umumnya 15%–25% V_t,nom).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika unit 13,8 kV membutuhkan I_f,nl = 260 A untuk menghasilkan tegangan 100% tanpa beban, suplai field flashing 125 V DC melalui resistor pembatas dirancang mengalirkan sekitar 40 A (15%) sehingga terbangun tegangan terminal ~2,1 kV agar rangkaian gate sinkron bekerja. Latihan: sebutkan dampak bila dioda pemblokir mengalami hubung singkat saat unit beroperasi normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran kapasitas Ah baterai stasiun pembangkit.</p>
  <h4>Keterkaitan</h4><p>Dibahas lagi sebagai contoh temuan audit retrofit pada Bab 19.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan rangkaian field flashing saat mengubah DC exciter lama ke ST1A pada unit yang wajib mampu black-start.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan tegangan suplai saat hubung singkat dekat generator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ketergantungan tegangan suplai saat hubung singkat dekat generator pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kelemahan utama ST1A potensial-terkendali ketika gangguan menurunkan tegangan terminal.</p>
  <h4>Poin bahasan</h4><p>Karena suplai daya berasal dari tegangan terminal stator, hubung singkat tiga fasa tepat di dekat bus generator membuat tegangan PPT ikut merosot tajam. Meskipun sudut penyulutan langsung dibuka ke α_min, tegangan ceiling efektif ST1A turun sebanding dengan V_t [S2] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Voltage-dependent ceiling adalah batas tegangan keluaran eksiter statis yang nilainya ikut jatuh proporsional terhadap tegangan terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ceil,eff = K_ppt · V_t − K_C · I_f (pada pendekatan linear IEEE ST1A).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K_ppt menghasilkan ceiling nominal 2,50 pu pada V_t = 1,00 pu, maka saat gangguan saluran transmisi menurunkan V_t menjadi 0,55 pu, ceiling efektif turun ke 0,55 × 2,50 = 1,375 pu. Bila gangguan lebih dekat hingga V_t = 0,20 pu, eksiter tidak mampu forcing di atas 0,50 pu sampai rele proteksi memutus gangguan. Latihan: jelaskan bagaimana penambahan trafo arus (ST2A) mengatasi masalah ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan detail biaya ST1A vs ST2A.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dalam studi kasus transien Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja hubung singkat ST1A menggunakan angka ceiling nominal 1,0 pu tanpa mengalikannya dengan penurunan tegangan bus aktual.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi jembatan N+1, pemutus medan, dan de-eksitasi crowbar</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis redundansi jembatan n+1, pemutus medan, dan de-eksitasi crowbar pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mekanisme pengamanan arus medan saat terjadi gangguan internal generator atau kegagalan jembatan thyristor.</p>
  <h4>Poin bahasan</h4><p>Unit kritis sering memasang jembatan thyristor paralel N+1 agar kegagalan satu lengan tidak memaksa unit trip. Ketika proteksi diferensial stator (87G) bekerja, pemutus medan membuka dan menyalurkan energi magnetik rotor (½·L_f·I_f²) ke resistor pelepasan (crowbar) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Field discharge resistor adalah resistor daya berrating energi tinggi yang menyerap fluks tersimpan di rotor untuk mencegah tegangan induksi ekstrem saat pemutus medan membuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tersimpan rotor: W_f = 0,5 · L_f · I_f² (joule). Tegangan puncak saat pelepasan awal: V_peak = I_f · R_discharge.</p>
  <h4>Contoh &amp; latihan</h4><p>Lilitan medan rotor dengan L_f = 1,8 H mengalirkan I_f = 1.000 A menyimpan energi W_f = 0,5 × 1,8 × 1.000² = 900 kJ. Bila dipilih resistor pelepasan R_dis = 1,2 Ω, tegangan balik awal sebesar 1.000 × 1,2 = 1.200 V (harus tetap di bawah batas tegangan uji isolasi rotor). Latihan: hitung ulang V_peak jika R_dis diperbesar menjadi 2,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva pemanasan adiabatik resistor pelepasan.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke keselamatan kabinet dan proteksi Bab 17.C serta Bab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Memutus rangkaian medan DC berinduktansi tinggi tanpa resistor pelepasan atau jalur crowbar; lonjakan tegangan induksi langsung menembus isolasi lilitan rotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Kerja Automatic Voltage Regulator (AVR) dan Loop Kendali Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur pengendali AVR dari pengukuran tegangan hingga kompensasi lead-lag dan PID agar regulasi tunak akurat serta transien teredam.</p>
  <details>
  <summary><h3>A. Diagram blok loop tertutup AVR: sensor PT, referensi, penguat, dan eksiter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis diagram blok loop tertutup avr: sensor pt, referensi, penguat, dan eksiter pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan aliran sinyal umpan balik negatif yang mempertahankan tegangan terminal generator.</p>
  <h4>Poin bahasan</h4><p>Sensor Potential Transformer (PT) menurunkan tegangan terminal dan menyearahkannya menjadi sinyal DC terukur V_meas. Pembanding menghitung galat e = V_ref − V_meas yang diperkuat oleh pengatur PID/lead-lag dan penguat daya eksiter untuk menyesuaikan arus medan hingga galat mendekati nol [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah sinyal galat tegangan (pu), V_ref adalah setpoint referensi tegangan (pu), K_A adalah gain penguat AVR, dan T_R adalah konstanta waktu filter sensor PT (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi alih loop terbuka disederhanakan: G_OL(s) = [K_A / (1 + s·T_A)] · [K_E / (1 + s·T_E)] · [1 / (1 + s·T'_do)].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan gain statis loop terbuka K_OL = K_A · K_E = 100 dan tanpa integrator murni, galat tegangan tunak (steady-state error) untuk step referensi 1,0 pu sebesar e_ss = 1 / (1 + 100) ≈ 0,0099 pu (~1,0%). Jika K_OL dinaikkan ke 200, e_ss turun menjadi 0,498%. Latihan: hitung e_ss jika ditambahkan aksi integrator murni pada pengatur AVR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma sampling DSP pada AVR digital secara baris kode.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung bagi mode operasi Bab 8 dan pemodelan IEEE 421.5 di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas umpan balik sensor PT (umpan balik positif) saat komisioning sehingga tegangan langsung melonjak ke batas trip overvoltage.</p>
  </details>
  <details>
  <summary><h3>B. Aksi kendali Proporsional, Integral, dan Derivatif (PID) pada AVR digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis aksi kendali proporsional, integral, dan derivatif (pid) pada avr digital pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran masing-masing komponen PID dalam menentukan akurasi tunak, kecepatan respons, dan peredaman.</p>
  <h4>Poin bahasan</h4><p>Aksi P mempercepat reaksi terhadap perubahan tegangan; aksi I meniadakan galat tunak (e_ss = 0); aksi D memberi redaman ekstra terhadap laju perubahan tegangan agar overshoot tidak berlebihan [S1]. AVR digital mengimplementasikan filter derivatif terbatas agar tidak memperkuat derau sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>K_P adalah gain proporsional, K_I adalah gain integral (s⁻¹), dan K_D adalah gain derivatif (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi alih PID ideal paralel: G_c(s) = K_P + K_I/s + K_D·s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem tanpa beban dengan T'_do besar, menaikkan K_P dari 5 menjadi 20 mempercepat rise time namun sering menurunkan redaman hingga overshoot melebihi 20%. Penambahan K_D terfilter meredam osilasi kembali ke pita 8%–10% tanpa mengorbankan kecepatan. Latihan: sebutkan mengapa gain K_D murni sensitif terhadap harmonisa tegangan stator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma auto-tuning adaptif berbasis kecerdasan buatan.</p>
  <h4>Keterkaitan</h4><p>Menentukan karakteristik respons step yang diuji pada Bab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan aksi integral besar saat unit diuji hubung singkat; gejala integral windup membuat tegangan melonjak liar saat gangguan terhapus.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi dinamis lead-lag dan transient gain reduction (TGR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kompensasi dinamis lead-lag dan transient gain reduction (tgr) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan teknik penyesuaian fase dan gain frekuensi tinggi agar loop AVR tetap stabil di segala kondisi jaringan.</p>
  <h4>Poin bahasan</h4><p>Kompensator lead-lag (1 + s·T_C)/(1 + s·T_B) berfungsi meredam gain pada frekuensi menengah/tinggi (bila T_C di bawah T_B, disebut Transient Gain Reduction) atau menambah margin fase (bila T_C di atas T_B) sehingga kestabilan tetap terjaga saat terhubung ke jaringan kuat maupun lemah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>TGR (Transient Gain Reduction) adalah konfigurasi T_C lebih kecil dari T_B yang menurunkan gain efektif transien tanpa menurunkan akurasi gain steady-state.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gain frekuensi tinggi pendekatan: K_HF = K_A · (T_C / T_B), sedangkan gain DC (s = 0) tetap sebesar K_A.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah AVR memakai K_A = 400 untuk akurasi tunak tinggi, dilengkapi T_C = 1,0 s dan T_B = 10,0 s. Gain transien efektifnya menjadi K_HF = 400 × (1,0 / 10,0) = 40, sehingga menjaga kestabilan loop saat generator beroperasi paralel pada jaringan kuat. Latihan: tentukan nilai T_C/T_B yang diperlukan bila K_HF ditargetkan 80.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perancangan grafik Bode maupun root locus multi-variabel penuh.</p>
  <h4>Keterkaitan</h4><p>Muncul secara eksplisit dalam parameter standar model IEEE 421.5 pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus blok lead-lag/TGR saat mengimpor model AVR ke simulasi stabilitas sehingga sistem terlihat tidak stabil palsu.</p>
  </details>
  <details>
  <summary><h3>D. Peredam kestabilan eksiter (rate feedback / stabilizer K_F, T_F)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis peredam kestabilan eksiter (rate feedback / stabilizer k_f, t_f) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran umpan balik turunan tegangan medan eksiter untuk mencegah osilasi pada eksiter DC dan AC lambat.</p>
  <h4>Poin bahasan</h4><p>Pada eksiter Tipe DC dan AC dengan konstanta waktu T_E signifikan, jalur umpan balik lokal s·K_F/(1 + s·T_F) dari tegangan keluaran eksiter kembali ke input penguat membantu menstabilkan loop dalam tanpa menghilangkan akurasi regulasi tegangan terminal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>K_F adalah gain rate feedback eksiter (pu) dan T_F adalah konstanta waktu diferensiator terfilter (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi pada titik penjumlahan AVR: V_stab(s) = [s·K_F / (1 + s·T_F)] · E_fd(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi steady-state (s = 0), V_stab = 0 sehingga rate feedback sama sekali tidak mengganggu akurasi tegangan terminal. Saat tegangan eksiter melonjak cepat selama transien, V_stab memberi sinyal koreksi negatif seketika yang menahan laju overshoot. Latihan: jelaskan perbedaan tujuan rate feedback K_F dengan Power System Stabilizer (PSS).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori PSS input kecepatan rotor atau daya listrik (ω/P).</p>
  <h4>Keterkaitan</h4><p>Berperan langsung dalam blok model DC1A dan AC1A pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira K_F dan T_F dapat mengompensasi osilasi antar-area jaringan; fungsi keduanya murni untuk redaman lokal loop AVR-eksiter.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran tegangan true-RMS vs average dan penyaringan harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengukuran tegangan true-rms vs average dan penyaringan harmonisa pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keandalan metode deteksi tegangan AVR pada lingkungan beban non-linear atau dekat penyearah.</p>
  <h4>Poin bahasan</h4><p>Generator yang menyuplai beban penyearah atau VFD mengalami distorsi harmonisa tegangan. Sensor average-responding dapat salah membaca tegangan saat bentuk gelombang cacat, sedangkan sensor true-RMS atau berbasis transformasi Park (dq) mengukur komponen dasar lebih akurat [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>THD (Total Harmonic Distortion) adalah rasio akar jumlah kuadrat komponen harmonisa terhadap komponen dasar tegangan terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan fundamental atau true-RMS: V_rms = √(V_1² + V_2² + V_3² + ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan terminal mengandung komponen dasar V_1 = 1,00 pu dan harmonisa ke-5 sebesar 0,08 pu serta ke-7 sebesar 0,05 pu, maka V_rms = √(1,00² + 0,08² + 0,05²) = 1,0044 pu. Pada sensor yang hanya membaca puncak (peak-responding), deviasi akibat harmonisa bisa mencapai beberapa persen. Latihan: sebutkan dampak keterlambatan filter digital T_R terlalu besar pada loop AVR.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma FFT jendela geser secara matematis mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan troubleshooting pengukuran PT pada Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas konstanta waktu filter sensor T_R; nilai T_R di atas 0,05 s mulai menggerogoti margin fase loop kendali cepat.</p>
  </details>
  <details>
  <summary><h3>F. Arsitektur dual-channel AVR, auto-tracking, dan bumpless transfer</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arsitektur dual-channel avr, auto-tracking, dan bumpless transfer pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme redundansi kanal aktif/siaga agar kegagalan perangkat elektronik tidak menjatuhkan generator.</p>
  <h4>Poin bahasan</h4><p>Pembangkit kritis memakai dua kanal AVR independen (Channel A dan Channel B) dengan rangkaian watchdog pemantau kesehatan. Kanal siaga terus melacak (auto-tracking) nilai keluaran kanal aktif sehingga peralihan berlangsung mulus tanpa lonjakan MVAR [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Auto-tracking adalah proses penyamaan kontinu sinyal keluaran kontroler siaga terhadap kanal aktif. Bumpless transfer adalah perpindahan kendali tanpa perubahan step pada arus medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bumpless transfer: |u_siaga(t_switch) − u_aktif(t_switch)| ≈ 0 pada saat perintah peralihan dieksekusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila Channel A sedang mengendalikan arus medan pada 620 A dan terjadi kesalahan internal DSP, watchdog langsung mengalihkan kendali ke Channel B yang sudah di-track pada 620 A dalam waktu kurang dari 20 ms sehingga tegangan bus tidak mengalami kedip berarti. Latihan: sebutkan dua komponen bersama yang tetap berisiko menjadi single-point failure bila tidak dipisahkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema redundansi triple-modular (TMR) khusus pembangkit nuklir.</p>
  <h4>Keterkaitan</h4><p>Diuji dalam prosedur komisioning Bab 16 dan diaudit pada Bab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Channel B dalam mode siaga tanpa mengaktifkan auto-tracking; perpindahan saat gangguan akan menimbulkan lonjakan tegangan berbahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mode Operasi Manual (MVR/FCR) vs Automatic (AVR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan fungsi pengendalian tegangan otomatis terhadap pengaturan arus medan tetap, prosedur perpindahan aman, dan risiko operasi manual.</p>
  <details>
  <summary><h3>A. Karakteristik mode AVR (closed-loop) vs mode Manual/FCR (open-loop)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis karakteristik mode avr (closed-loop) vs mode manual/fcr (open-loop) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku tegangan terminal dan daya reaktif pada perubahan beban untuk kedua mode operasi.</p>
  <h4>Poin bahasan</h4><p>Mode AVR mengatur V_t konstan dengan menyesuaikan arus medan secara otomatis terhadap variasi beban. Mode Manual (MVR/FCR) mengunci arus medan I_f atau tegangan medan V_f pada nilai tetap sehingga V_t bebas turun saat beban lagging bertambah [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>AVR = Automatic Voltage Regulator (loop tegangan tertutup). FCR = Field Current Regulator (mengatur arus medan konstan). MVR = Manual Voltage Regulator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode AVR ideal: dV_t/dQ ≈ 0 (atau −X_c dengan droop). Pada mode Manual: dI_f/dQ = 0 sehingga tegangan turun mengikuti reaktansi internal mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah generator terisolasi dijalankan pada V_t = 1,00 pu tanpa beban. Saat beban lagging sebesar 0,50 pu dihubungkan: pada mode AVR, tegangan bertahan 1,00 pu karena I_f dinaikkan otomatis; pada mode Manual (I_f tetap), tegangan terminal anjlok ke kisaran 0,80–0,85 pu. Latihan: jelaskan efek sebaliknya bila beban kapasitif disambungkan dalam mode Manual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mode kendali turunan seperti mode VAR konstan atau PF konstan (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar prosedur pengujian di Bab 16.C dan matriks tindakan darurat Bab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira mode Manual berarti tidak ada pengaturan arus sama sekali; pada AVR modern, mode Manual umumnya adalah loop arus medan tertutup (FCR) yang menjaga I_f kebal terhadap pemanasan lilitan rotor.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur bumpless transfer dari Manual ke Automatic dan sebaliknya</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis prosedur bumpless transfer dari manual ke automatic dan sebaliknya pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan operator dapat memindahkan mode kendali tanpa memicu hentakan tegangan atau daya reaktif.</p>
  <h4>Poin bahasan</h4><p>Sebelum berpindah mode, keluaran kanal yang akan diambil alih harus disejajarkan (balance/null) dengan nilai aktual kanal aktif. AVR digital modern melakukan auto-balancing secara otomatis dan hanya mengizinkan perpindahan apabila deviasi sudah berada di dalam pita aman [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Null meter atau balance indicator adalah penunjuk selisih antara setpoint kanal siaga dan nilai keluaran kanal aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi izin pindah mode: |V_ref,AVR − V_t,aktual| ≤ ε_aman (biasanya ≤ 0,5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator beroperasi paralel pada mode Manual dengan V_t = 1,02 pu dan Q = +18 MVAR. Jika operator memaksa pindah ke AVR sementara V_ref masih tersimpan di 1,00 pu tanpa auto-tracking, unit langsung membuang daya reaktif tajam menuju leading. Dengan penyamaan V_ref ke 1,02 pu lebih dahulu, perpindahan berlangsung tenang. Latihan: urutkan 3 langkah pindah dari AVR ke Manual pada panel analog lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat panduan tombol spesifik merek pabrikan AVR.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan secara praktis dalam uji komisioning Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan 'out of balance' dan memaksa peralihan mode saat beban generator tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Kapan mode Manual wajib digunakan dan kapan harus dihindari</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kapan mode manual wajib digunakan dan kapan harus dihindari pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batasan operasional yang tepat untuk pemanfaatan mode Manual/FCR.</p>
  <h4>Poin bahasan</h4><p>Mode Manual diperlukan selama pengujian saturasi tanpa beban (OCC), pemeriksaan polaritas CT/PT, kondisi kegagalan sensor PT (Loss of Potential), serta pemeliharaan tertentu. Selama operasi komersial tersinkron penuh di jaringan, mode AVR harus selalu aktif untuk menjaga stabilitas [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>LOP (Loss of Potential) adalah terputusnya sinyal trafo potensial yang menyebabkan AVR kehilangan informasi tegangan terminal aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan: gangguan sensor PT → pindah ke Manual/FCR; operasi jaringan normal → wajib AVR aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sekring PT fasa B putus di pembangkit 60 MVA, logika LOP secara otomatis memindahkan AVR ke mode Manual (FCR) mengunci arus medan terakhir sebelum gangguan sehingga tegangan terminal tidak melonjak ke ceiling. Latihan: jelaskan risiko bila unit dibiarkan lama di mode Manual saat beban malam turun drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian tanpa beban untuk alternator kecil.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan analisis gangguan PT di Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit beroperasi di mode Manual sepanjang hari hanya karena osilasi kecil belum diperbaiki; ini menghilangkan fungsi pembatas OEL/UEL pada banyak regulator lama.</p>
  </details>
  <details>
  <summary><h3>D. Ketiadaan perlindungan otomatis pada mode Manual dan risiko kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ketiadaan perlindungan otomatis pada mode manual dan risiko kestabilan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko human error serta hilangnya margin kestabilan ketika AVR dinonaktifkan.</p>
  <h4>Poin bahasan</h4><p>Pada banyak sistem eksitasi lama, fungsi pembatas UEL, OEL, dan PSS menjadi tidak aktif saat operator berada di mode Manual [S1] [S6]. Tanpa respons cepat pengatur tegangan, beban induktif besar dapat memicu keruntuhan tegangan, sedangkan arus medan terlalu kecil memicu loss of synchronism.</p>
  <h4>Definisi &amp; notasi</h4><p>Slip pole (kehilangan sinkronisasi) adalah terlepasnya ikatan magnetik rotor terhadap medan putar stator akibat sudut daya melampaui batas kestabilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode Manual, batas daya aktif maksimum ditentukan oleh E_a·V_t/X_s (bukan X'_d/reaksi dinamis AVR).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika operator membiarkan I_f terlalu rendah di mode Manual sementara dispatcher meminta tambahan beban aktif MW dari 0,6 pu ke 0,9 pu, sudut daya δ meningkat tajam melewati batas stabilitas statis sehingga unit dapat trip karena rele 40 atau pole slip. Latihan: sebutkan dua parameter meter yang wajib dipantau lebih rapat selama operasi Manual darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma proteksi pole slip (78).</p>
  <h4>Keterkaitan</h4><p>Mendasari penekanan fungsi pembatas pada Bab 12 dan koordinasi proteksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap operator manusia sanggup meniru kecepatan reaksi AVR dalam hitungan milidetik saat terjadi gangguan sistem.</p>
  </details>
  <details>
  <summary><h3>E. Transisi otomatis akibat gangguan: failover ke Manual/FCR terkunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis transisi otomatis akibat gangguan: failover ke manual/fcr terkunci pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan logika proteksi internal AVR modern saat mendeteksi gangguan pengukuran atau kesalahan kontroler.</p>
  <h4>Poin bahasan</h4><p>AVR digital merespons kegagalan sensor tegangan dengan memicu alarm LOP dan mengalihkan kendali ke FCR pada arus medan rata-rata 1–2 detik sebelum gangguan (frozen setpoint). Penguncian sementara ini memberi waktu bagi operator menilai kondisi tanpa memutus unit secara mendadak [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frozen setpoint adalah metode penyimpanan sementara nilai arus medan terakhir yang valid di memori kontroler sebagai referensi aman saat mode berpindah otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan logika: deteksi V_t asimetris atau hilang → konfirmasi waktu tunda (biasanya 10–50 ms) → aktifkan LOP → pindah mulus ke FCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kabel PT terputus pada detik t = 10,00 s ketika I_f = 580 A, fungsi LOP bereaksi pada t = 10,02 s dan mengunci FCR di 580 A. Tegangan terminal tetap stabil di sekitar 1,00 pu sementara operator memeriksa meter bus independen. Latihan: mengapa pengambilan nilai arus medan harus menggunakan nilai rata-rata sebelum detik t = 10,00 s, bukan pada t = 10,02 s?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan diagram ladder PLC sistem proteksi stasiun.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke matriks gejala-penyebab-tindakan operator pada Bab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Membuat logika LOP langsung melakukan trip unit tanpa memberi opsi peralihan aman ke FCR terkunci.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ceiling Voltage, Excitation Response Ratio (ERR), dan High Initial Response</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan definisi kuantitatif tegangan puncak (ceiling), metode perhitungan ERR menurut IEEE 421.1, serta kriteria sistem High Initial Response.</p>
  <details>
  <summary><h3>A. Definisi ceiling voltage positif dan negatif serta ceiling current</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis definisi ceiling voltage positif dan negatif serta ceiling current pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas tegangan maksimum sesaat eksiter dengan batas arus termal jangka pendeknya.</p>
  <h4>Poin bahasan</h4><p>Ceiling voltage positif adalah tegangan DC maksimum yang mampu dicapai sistem eksitasi dari terminal keluarannya pada kondisi beban tertentu. Ceiling voltage negatif adalah kemampuan tegangan balik tertinggi untuk de-eksitasi cepat (hanya tersedia pada jembatan thyristor penuh atau sejenisnya) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_ceil+ adalah ceiling voltage positif (pu atau V), V_ceil− adalah ceiling voltage negatif, dan I_ceil adalah arus medan maksimum sesaat selama masa forcing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ceiling standar: CR = V_ceil+ / V_f,rated. Pada unit pembangkit umumnya CR berada pada rentang 1,6 hingga 2,5 pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 100 MVA mempunyai V_f,rated = 250 V dan I_f,rated = 1.000 A. Sistem ST1A ber-CR = 2,5 menghasilkan V_ceil+ = 625 V. Namun karena pemanasan I²R, arus forcing dibatasi 1,6 pu (1.600 A) selama maksimal 10 detik sebelum Over-Excitation Limiter (OEL) menariknya kembali ke 1,05 pu. Latihan: mengapa tegangan forcing dapat mencapai 2,5 pu sementara arus steady-state tetap dekat 1,0 pu?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva kerusakan termal jangka sangat pendek di bawah 1 detik.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara kuantitatif pada perbandingan tiga topologi di Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai ceiling voltage tanpa beban (no-load ceiling) dengan ceiling voltage pada saat arus medan penuh sedang mengalir (load ceiling).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Excitation Response Ratio (ERR) menurut IEEE Std 421.1</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perhitungan excitation response ratio (err) menurut ieee std 421.1 pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung angka kinerja respons eksitasi standar berdasarkan integral kenaikan tegangan selama 0,5 detik pertama.</p>
  <h4>Poin bahasan</h4><p>IEEE Std 421.1 mendefinisikan ERR sebagai kemiringan garis lurus ekivalen yang dimulai dari tegangan medan beban penuh (V_fl) selama interval 0,5 detik dan menghasilkan luas area tegangan-waktu yang sama dengan kurva respons nyata menuju ceiling voltage [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ERR dinyatakan dalam satuan detik⁻¹ (s⁻¹) atau pu/detik berbasis V_fl. Nilai makin besar menandakan kemampuan forcing lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika A = ∫₀^{0,5} (V_f(t) − V_fl) dt (dalam pu·s), maka ERR = (2 · A) / (0,5² · V_fl) = 8 · A / V_fl.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk respons ramp linear dari V_fl = 1,00 pu ke V_ceil = 2,00 pu yang tercapai tepat pada T_r = 0,50 s, luas segitiga A = 0,5 × 0,50 × (2,00 − 1,00) = 0,25 pu·s. Maka ERR = 8 × 0,25 / 1,00 = 2,00 s⁻¹. Latihan: hitung ERR bila T_r diperpanjang menjadi 0,80 s dengan V_ceil = 2,00 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode grafik komparatif pada kurva uji berosilasi tinggi.</p>
  <h4>Keterkaitan</h4><p>Dihitung ulang untuk ketiga kandidat DC1A/AC1A/ST1A di Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas waktu integrasi 1,0 detik alih-alih 0,5 detik sehingga angka ERR tidak sesuai standar IEEE 421.1.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria High Initial Response (HIR) dan implikasinya pada jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kriteria high initial response (hir) dan implikasinya pada jaringan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ambang waktu 50 milidetik untuk sistem eksitasi respons awal tinggi.</p>
  <h4>Poin bahasan</h4><p>Menurut IEEE Std 421.1, sistem eksitasi tergolong High Initial Response (HIR) apabila sanggup mencapai 95% dari selisih antara tegangan medan beban penuh dan ceiling voltage dalam waktu tidak lebih dari 0,05 detik (50 ms) [S1]. HIR sangat efektif membantu pemulihan tegangan setelah gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_95 adalah waktu sejak step gangguan diberikan hingga tegangan keluaran eksiter mencapai V_fl + 0,95·(V_ceil − V_fl).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria HIR: T_95 ≤ 0,05 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksiter statis ST1A dengan V_fl = 250 V dan V_ceil = 625 V, target 95% adalah 250 + 0,95 × (625 − 250) = 606,25 V. Karena thyristor dapat mengubah sudut penyulutan dalam beberapa milidetik (≤ 20 ms pada 50 Hz), nilai 606,25 V tercapai dalam ~0,035 s sehingga lulus kategori HIR. Latihan: mengapa DC1A konvensional sulit memenuhi kriteria HIR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi PSS khusus unit HIR.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan pada spesifikasi pengadaan IEEE 421.4 di Bab 19.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap eksiter HIR secara otomatis selalu lebih stabil daripada eksiter lambat; gain tinggi HIR tanpa kompensasi atau PSS justru dapat menurunkan redaman osilasi daya aktif.</p>
  </details>
  <details>
  <summary><h3>D. Trade-off antara ceiling tinggi, ukuran transformator, dan batas termal rotor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis trade-off antara ceiling tinggi, ukuran transformator, dan batas termal rotor pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak ekonomis dan termal dari pemilihan rasio ceiling yang terlalu tinggi.</p>
  <h4>Poin bahasan</h4><p>Menaikkan ceiling voltage menuntut tegangan sekunder PPT lebih besar, rating PIV thyristor/dioda lebih tinggi, serta isolasi rotor yang mampu menahan stres tegangan berulang. Untuk sebagian besar jaringan kokoh, ceiling di atas 2,5 pu jarang memberi tambahan manfaat stabilitas yang sebanding dengan biayanya [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal forcing limit adalah batas durasi diizinkannya arus medan melampaui nilai nominal sesuai IEEE Std C50.13 (umumnya kurva I²t invers).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut acuan umum ketahanan medan rotor: (I_f,pu² − 1) · t ≤ K_rotor (sekitar 10–30 s tergantung kelas dan desain mesin).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas ketahanan rotor mengizinkan 1,6 pu selama 10 detik, nilai K ≈ (1,6² − 1) × 10 = 15,6 s. Pada arus forcing lebih tinggi 2,0 pu, durasi aman menyusut drastis menjadi 15,6 / (2,0² − 1) = 5,2 detik sebelum isolasi mengalami overheating. Latihan: hitung durasi aman pada 1,25 pu dengan konstanta yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kurva batas termal asli dari pabrikan generator.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penyetelan kurva Over-Excitation Limiter (OEL) pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan ceiling 3,0 pu di tender pengadaan hanya karena ingin 'margin besar' tanpa memverifikasi kemampuan isolasi lilitan rotor eksisting.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran lapangan ceiling voltage dan koreksi faktor suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengukuran lapangan ceiling voltage dan koreksi faktor suhu pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batasan praktis pengujian ceiling voltage agar tidak merusak generator selama komisioning.</p>
  <h4>Poin bahasan</h4><p>Untuk mencegah overvoltage pada stator, pengukuran langsung ceiling voltage penuh jarang dilakukan pada generator tanpa beban yang sudah tersambung. Nilai sering diuji dengan beban dummy (load bank), tegangan suplai dikurangi, atau verifikasi kurva penurunan sudut penyulutan secara terukur [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Cold resistance vs hot resistance adalah perbedaan nilai resistansi lilitan tembaga medan antara suhu ruang (20–25 °C) dan suhu operasi penuh (umumnya 100–130 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi resistansi tembaga: R_hot = R_cold · (234,5 + T_hot) / (234,5 + T_cold).</p>
  <h4>Contoh &amp; latihan</h4><p>Lilitan medan memiliki resistansi R_cold = 0,20 Ω pada 25 °C. Saat beroperasi panas pada T_hot = 115 °C, resistansi meningkat menjadi 0,20 × (234,5 + 115) / (234,5 + 25) = 0,269 Ω (+34,7%). Artinya, ceiling voltage yang dibutuhkan saat panas untuk mencapai arus forcing yang sama juga lebih besar 34,7%. Latihan: hitung arus forcing maksimum bila tegangan dibatasi 450 V dalam kondisi panas vs dingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji hubung singkat medan berdurasi lama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur pengujian OCC dan verifikasi ceiling di Bab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kebutuhan tegangan ceiling hanya dari nilai resistansi belitan saat dingin sehingga unit kekurangan arus forcing ketika suhu rotor naik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Regulasi Tegangan Generator pada Beban Lagging, Unity, dan Leading</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan respons tegangan internal, kebutuhan arus medan, serta batasan operasi generator sinkron pada berbagai faktor daya beban.</p>
  <details>
  <summary><h3>A. Definisi regulasi tegangan generator sinkron (VR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis definisi regulasi tegangan generator sinkron (vr) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase perubahan tegangan terminal ketika beban penuh dilepaskan pada arus medan tetap.</p>
  <h4>Poin bahasan</h4><p>Regulasi tegangan (VR) mengukur seberapa besar tegangan terminal melonjak apabila beban penuh dilepas tanpa mengubah arus medan eksitasi. Beban induktif (lagging) menghasilkan VR positif besar, sedangkan beban kapasitif (leading) dapat menghasilkan VR negatif [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_nl adalah tegangan terminal tanpa beban (saat beban dilepas dengan I_f tetap), V_fl adalah tegangan terminal beban penuh (biasanya 1,0 pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>VR = (V_nl − V_fl) / V_fl × 100%. Dengan pendekatan fasor V_nl ≈ |V_t + j·I_a·X_s| (abaikan R_a).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 1,0 pu memasok I_a = 1,0 pu pada X_s = 1,0 pu dan pf = 0,85 lagging (φ = −31,79°). Tegangan internal E_a = |1,0 + j·1,0·(0,85 − j·0,527)| = |1,527 + j·0,85| = 1,748 pu, sehingga VR = 74,8%. Latihan: hitung VR apabila faktor daya berubah menjadi unity (1,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaruh saturasi non-linear yang sedikit menurunkan nilai E_a nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung transien load rejection di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka regulasi tegangan 75% adalah tanda cacat desain generator; angka besar tersebut lumrah untuk generator besar ber-X_s tinggi karena memang dirancang bekerja bersama AVR.</p>
  </details>
  <details>
  <summary><h3>B. Operasi beban lagging (over-excited) dan batas pemanasan rotor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis operasi beban lagging (over-excited) dan batas pemanasan rotor pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kenaikan kebutuhan arus medan dan risiko overheating ketika generator memasok daya reaktif ke sistem.</p>
  <h4>Poin bahasan</h4><p>Beban induktif menarik arus tertinggal yang menghasilkan MMF reaksi jangkar bersifat mendemagnetisasi fluks utama. Agar tegangan terminal tetap 1,0 pu, AVR wajib menaikkan arus medan jauh melampaui nilai tanpa beban hingga mendekati batas termal lilitan rotor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Over-excited adalah kondisi operasi saat E_a·cos δ &gt; V_t sehingga generator menyuplai daya reaktif (+Q) ke jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada diagram kapabilitas P-Q, batas operasi over-excited ditentukan oleh busur lingkaran arus medan maksimum (I_f,max) yang berpusat di (0, −V_t²/X_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator dengan V_t = 1,0 pu dan X_s = 1,0 pu memasok P = 0,80 pu dan Q = +0,60 pu (pf = 0,80 lagging). Dibutuhkan E_a = √[(0,80)² + (1,0 + 0,60)²] = 1,789 pu. Dibandingkan kondisi tanpa beban (E_a = 1,0 pu), arus medan harus dinaikkan hampir 79% (abaikan saturasi). Latihan: tentukan batas P jika Q dipertahankan +0,60 pu tetapi E_a dibatasi 1,65 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi titik panas (hot spot) lokal pada koil ujung rotor.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan penyetelan Over-Excitation Limiter (OEL) pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan generator di luar kurva batas arus medan secara terus-menerus hanya karena arus jangkar stator masih berada di bawah nominal.</p>
  </details>
  <details>
  <summary><h3>C. Operasi faktor daya unity (pf = 1,0) sebagai titik referensi arus medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis operasi faktor daya unity (pf = 1,0) sebagai titik referensi arus medan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai E_a dan kebutuhan arus medan minimum yang diperlukan saat hanya menyuplai daya aktif.</p>
  <h4>Poin bahasan</h4><p>Pada faktor daya 1,0 (Q = 0), reaksi jangkar sebagian besar bersifat lintas-magnetisasi sehingga tegangan internal E_a sedikit di atas V_t akibat efek vektor j·I_a·X_s. Titik ini menjadi garis pemisah antara rezim over-excited dan under-excited pada diagram kapabilitas [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Unity power factor terjadi saat sudut fasa antara tegangan terminal dan arus jangkar adalah 0° (Q = 0 MVAR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan abaikan rugi jangkar: E_a = √(V_t² + (I_a·X_s)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk generator dengan V_t = 1,0 pu dan X_s = 1,0 pu yang memasok P = 0,80 pu pada pf = 1,0 (I_a = 0,80 pu), nilai E_a = √(1,0² + 0,80²) = 1,281 pu dengan sudut daya δ = arctan(0,80/1,0) = 38,66°. Latihan: hitung kenaikan sudut daya δ bila X_s dinaikkan menjadi 1,5 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perubahan kecil akibat saturasi sumbu d dan q.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perhitungan berbagi daya reaktif di Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pf = 1,0 selalu berarti sudut daya δ = 0° dan arus medan sama dengan kondisi tanpa beban.</p>
  </details>
  <details>
  <summary><h3>D. Operasi beban leading (under-excited) dan batas kestabilan ujung stator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis operasi beban leading (under-excited) dan batas kestabilan ujung stator pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya pengurangan eksitasi berlebih saat generator menyerap daya reaktif dari kabel panjang atau kapasitor.</p>
  <h4>Poin bahasan</h4><p>Beban kapasitif menyebabkan reaksi jangkar bersifat memagnetisasi fluks celah udara. AVR menurunkan arus medan untuk mencegah kenaikan tegangan terminal. Bila terlalu rendah, fluks ujung stator (end-region flux) memanas hebat dan sudut daya mendekati batas kestabilan statis [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Under-excited adalah kondisi operasi saat generator menyerap daya reaktif (−Q) dari sistem (faktor daya leading).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua batas utama daerah leading: batas pemanasan end-core stator (karena fluks bocor aksial) dan batas kestabilan tunak (δ mendekati 70°–80° untuk menjaga margin dari 90°).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V_t = 1,0 pu, X_s = 1,0 pu, P = 0,80 pu, dan Q = −0,40 pu (leading), diperoleh E_a = √(0,80² + (1,0 − 0,40)²) = 1,00 pu dan δ = arcsin(0,80 / 1,00) = 53,13°. Jika Q turun lagi ke −0,80 pu, E_a merosot ke 0,825 pu dan δ melonjak ke 75,96° (sangat dekat batas loss of synchronism). Latihan: hitung δ bila Q = −0,90 pu pada P yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi medan magnet aksial 3D pada end-plate inti stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi penyetelan Under-Excitation Limiter (UEL) di Bab 12 dan rele 40 di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit menyerap MVAR berlebihan pada beban malam hari dengan alasan arus stator masih jauh di bawah 100%.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh reaktansi sinkron X_s (SCR) terhadap kurva V generator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengaruh reaktansi sinkron x_s (scr) terhadap kurva v generator pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sensitivitas perubahan arus medan pada generator dengan rasio hubung singkat tinggi versus rendah.</p>
  <h4>Poin bahasan</h4><p>Kurva V (I_a vs I_f pada daya aktif konstan) menunjukkan titik minimum arus jangkar tepat di pf = 1,0. Generator modern ber-SCR rendah (X_s besar) memiliki kurva V lebih datar dan membutuhkan rentang perubahan I_f lebih lebar saat faktor daya berayun antara lagging dan leading [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>SCR (Short Circuit Ratio) adalah rasio arus medan tanpa beban tegangan nominal terhadap arus medan hubung singkat tiga fasa arus nominal; kira-kira SCR ≈ 1 / X_d,sat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada P konstan: I_a = P / (V_t · cos φ), dan arus medan meningkat dari nilai minimum saat E_a bergerak menjauhi titik unity.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah generator SCR = 0,55 (X_s ≈ 1,82 pu) membutuhkan ayunan E_a jauh lebih ekstrem dibandingkan unit lama SCR = 1,0 (X_s = 1,0 pu) untuk menghasilkan daya reaktif yang sama pada beban penuh. Latihan: sebutkan dampak penurunan SCR terhadap tuntutan kemampuan ceiling voltage eksiter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan perhitungan SCR untuk generator hidro kutub menonjol.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori mesin sinkron dasar dengan dimensi sistem eksitasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan SCR generator dengan SCR kekuatan jaringan transmisi pada titik interkoneksi (PCC).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan koordinasi diagram kapabilitas P-Q dengan batas eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ringkasan koordinasi diagram kapabilitas p-q dengan batas eksitasi pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan keempat batas operasi generator ke dalam satu bidang P-Q untuk panduan operator.</p>
  <h4>Poin bahasan</h4><p>Bidang kapabilitas P-Q dibatasi di sisi kanan oleh daya turbin (MW), di bagian atas oleh batas arus medan (OEL), di sisi melingkar tengah oleh batas arus jangkar stator (SCL), dan di bagian bawah oleh batas UEL/kestabilan. AVR menjaga unit tetap aman di dalam batas tersebut [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Capability curve adalah batas termal dan stabilitas kontinu generator yang berlaku pada tegangan terminal ±5% nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisi kurva: (1) P² + Q² ≤ S_n² (batas stator), (2) P² + (Q + V_t²/X_s)² ≤ (E_a,max·V_t/X_s)² (batas rotor/OEL).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan terminal turun menjadi 0,95 pu pada jaringan lemah, radius batas arus stator menyusut 5% (karena S = V_t·I_max) sementara pusat lingkaran OEL bergeser ke bawah sebesar 0,95²/X_s, mempersempit ruang aman operasi lagging. Latihan: jelaskan batas mana yang pertama kali tersentuh saat beban reaktif leading meningkat tajam pada daya aktif 0,3 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaruh tekanan hidrogen pendingin terhadap pergeseran kurva kapabilitas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai jembatan menuju dinamika transien Bab 11 dan pembatas Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva kapabilitas 1,00 pu untuk menentukan batas aman saat tegangan terminal nyata sedang turun ke 0,92 pu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transien Pelepasan Beban (Load Rejection) dan De-Eksitasi Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lonjakan tegangan akibat pelepasan beban mendadak, peran penurunan fluks cepat, dan perbedaan respons DC1A, AC1A, serta ST1A.</p>
  <details>
  <summary><h3>A. Mekanisme lonjakan tegangan sesaat saat pemutus utama terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis mekanisme lonjakan tegangan sesaat saat pemutus utama terbuka pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab kenaikan tegangan instan dan kenaikan lanjutan saat generator kehilangan beban induktif penuh.</p>
  <h4>Poin bahasan</h4><p>Saat Circuit Breaker utama terbuka ketika unit menyuplai beban lagging, arus demagnetisasi jangkar hilang seketika sehingga fluks yang sebelumnya tertahan langsung menginduksikan tegangan E'_a lebih tinggi di terminal stator. Pada saat bersamaan, turbin belum sempat mengerem sehingga kecepatan rotor (f) ikut melonjak [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Subtransient/transient voltage jump adalah lonjakan tegangan langsung pada siklus pertama akibat hilangnya jatuh tegangan X'_d·I_a. Overspeed adalah kenaikan kecepatan mekanis rotor akibat kelebihan torsi turbin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan terminal sesaat pasca-lepas beban: V_t(0+) ≈ (ω/ω_0) · E'_a, dengan E'_a = |V_t0 + j·X'_d·I_a0|.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator beroperasi pada V_t0 = 1,00 pu, I_a0 = 1,00 pu (pf = 0,85 lagging), dan X'_d = 0,25 pu. Diperoleh E'_a = |1,00 + j·0,25·(0,85 − j·0,527)| = |1,132 + j·0,213| = 1,152 pu. Jika kecepatan rotor ikut naik 10% (ω/ω_0 = 1,10), tegangan terminal melonjak mencapai 1,10 × 1,152 = 1,267 pu sebelum AVR sempat menurunkan arus medan. Latihan: hitung ulang lonjakan bila beban awal bersifat unity (pf = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika katup penutup cepat turbin uap atau wicket gate PLTA secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan de-eksitasi cepat pada Subbab 11.B dan koordinasi proteksi 59G di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira lonjakan tegangan hanya disebabkan lambatnya AVR; kombinasi overspeed turbin dan fluks tersisa tetap memicu puncak awal walaupun AVR sangat cepat.</p>
  </details>
  <details>
  <summary><h3>B. De-eksitasi aktif (inverter mode) vs peluruhan pasif (freewheeling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis de-eksitasi aktif (inverter mode) vs peluruhan pasif (freewheeling) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju penurunan arus medan antara sistem thyristor bertegangan balik dan sistem dioda searah.</p>
  <h4>Poin bahasan</h4><p>Pada eksiter ST1A, AVR memutar sudut penyulutan ke batas inverter (α ≈ 145°) sehingga V_f menjadi negatif dan membuang energi magnetik rotor secara paksa. Pada eksiter brushless AC1A, jembatan dioda hanya sanggup menurunkan tegangan ke nol sehingga arus meluruh alami melalui resistansi medan [S1] [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Forced de-excitation adalah penekanan tegangan medan ke polaritas negatif untuk mempercepat penurunan arus I_f mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju peluruhan arus medan: dI_f/dt = (V_f − R_f·I_f) / L_f. Semakin negatif nilai V_f, semakin cepat arus medan turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rotor memiliki L_f = 1,5 H, R_f = 0,25 Ω, dan I_f awal = 1.000 A (R_f·I_f = 250 V). Pada pemutusan pasif (V_f = 0), laju turun awal hanya −250/1,5 = −167 A/s. Dengan ST1A inverter mode V_f = −500 V, laju turun melonjak menjadi (−500 − 250)/1,5 = −500 A/s (3 kali lebih cepat). Latihan: hitung waktu pendekatan kasar agar arus turun 500 A dengan laju konstan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva transien eksponensial arus medan pada perubahan suhu lilitan.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan kembali ke perbandingan ST1A vs AC1A di Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan sistem brushless AC1A mampu menahan durasi lonjakan overvoltage load rejection sesingkat ST1A tanpa resistor pelepasan eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Dampak pelepasan beban kapasitif dan risiko self-excitation</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak pelepasan beban kapasitif dan risiko self-excitation pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahaya khusus ketika generator masih terhubung ke saluran transmisi panjang tanpa beban.</p>
  <h4>Poin bahasan</h4><p>Jika generator terputus dari jaringan utama tetapi masih terhubung ke kabel panjang atau bank kapasitor (line charging), arus kapasitif menyebabkan efek magnetisasi diri (self-excitation). Tegangan terminal melonjak drastis walaupun AVR menurunkan arus medan hingga nol [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Self-excitation adalah kondisi tegangan stator tumbuh liar akibat reaktansi kapasitif jaringan X_c lebih kecil dari reaktansi sinkron generator X_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat terhindar dari self-excitation: X_c &gt; X_d (pada basis daya dan tegangan generator).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 100 MVA memiliki X_d = 1,80 pu. Bila saluran tanpa beban menyuntikkan arus pengisian sebesar 0,65 pu (X_c = 1/0,65 = 1,54 pu), maka X_c lebih kecil dari X_d sehingga sistem rentan mengalami lonjakan tegangan self-excitation yang gagal dikendalikan oleh penurunan arus medan positif. Latihan: sebutkan dua cara pengamanan saat menyenergikan saluran panjang tanpa beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan resonansi ferromagnetik transformator tegangan.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan proteksi tegangan lebih (59G) dan V/Hz (24) pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan arus medan hingga nol sebagai satu-satunya obat atas kenaikan tegangan akibat saluran kapasitif panjang tanpa memeriksa rasio X_c terhadap X_d.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku pembatas V/Hz selama lonjakan overspeed dan load rejection</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis perilaku pembatas v/hz selama lonjakan overspeed dan load rejection pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembatas V/Hz menjaga inti besi generator dan trafo step-up agar tidak mengalami saturasi.</p>
  <h4>Poin bahasan</h4><p>Ketika kecepatan turun atau tegangan naik, rasio fluks inti sebanding dengan V/f. Pembatas V/Hz dalam AVR segera menurunkan setpoint tegangan secara proporsional terhadap kenaikan atau penurunan frekuensi agar kepadatan fluks tetap di bawah ambang saturasi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Overfluxing adalah kondisi rasio tegangan terhadap frekuensi melebihi batas desain inti magnetik (umumnya &gt; 1,05–1,10 pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio fluks ternormalisasi: Φ_pu = V_pu / f_pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat load rejection, tegangan melonjak ke 1,22 pu pada frekuensi 55 Hz (1,10 pu). Rasio fluks V/Hz = 1,22 / 1,10 = 1,109 pu (masih relatif dekat batas aman). Bahaya jauh lebih besar muncul bila V_t bertahan 1,15 pu saat frekuensi turun ke 46 Hz (0,92 pu) sehingga V/Hz mencapai 1,25 pu. Latihan: hitung V_pu maksimum yang aman pada 47 Hz untuk batas V/Hz = 1,08 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanasan arus pusar (eddy current) pada baut penjepit inti trafo step-up.</p>
  <h4>Keterkaitan</h4><p>Dikoordinasikan langsung dengan kurva pembatas V/Hz di Bab 12.C dan pengujian Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau voltase terminal tanpa membandingkannya dengan frekuensi ketika unit beroperasi terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria penerimaan uji load rejection pada komisioning pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kriteria penerimaan uji load rejection pada komisioning pembangkit pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan indikator kuantitatif lulus uji pelepasan beban penuh sesuai praktik komisioning industri.</p>
  <h4>Poin bahasan</h4><p>Uji load rejection umumnya dilakukan bertahap (25%, 50%, 75%, dan 100% beban) untuk memverifikasi tegangan puncak tidak memicu trip rele 59G, waktu pemulihan tegangan kembali ke pita ±2% singkat, dan perpindahan governor ke mode speed-no-load berlangsung aman [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Settling time load rejection adalah waktu sejak pemutus utama terbuka hingga tegangan terminal stabil kembali di sekitar 1,00 pu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria tipikal: puncak V_t sesaat umumnya ≤ 1,20–1,30 pu (kurang dari ambang trip 59 instantaneous), dan pulih ke ±5% dalam 1–3 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji pelepasan beban 100% (85 MW, 52,7 MVAR) unit 100 MVA ber-ST1A, tegangan memuncak ke 1,19 pu pada t = 0,08 s, dipotong ke bawah oleh inverter mode AVR, lalu menetap di 1,00 ± 0,02 pu dalam 1,4 detik tanpa alarm V/Hz. Latihan: sebutkan data sinyal wajib yang harus direkam selama uji load rejection.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat checklist mekanis katup darurat turbin.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek transien load rejection sebelum masuk ke desain pembatas internal AVR di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji pelepasan beban 100% tanpa terlebih dahulu mengonfirmasi hasil uji bertahap 25% dan 50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pembatas Eksitasi dan Fungsi Protektif di Dalam AVR Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lima fungsi pembatas utama di dalam AVR digital—OEL, UEL, V/Hz, SCL, dan LOP—beserta interaksi logika pemilihnya (min/max gate).</p>
  <details>
  <summary><h3>A. Over-Excitation Limiter (OEL): kurva waktu tunda invers dan batas kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis over-excitation limiter (oel): kurva waktu tunda invers dan batas kontinu pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perlindungan termal lilitan medan rotor agar tidak terbakar saat sistem memaksa arus tinggi.</p>
  <h4>Poin bahasan</h4><p>OEL memantau arus medan rotor (langsung lewat shunt/CT atau estimasi pada brushless). Selama gangguan singkat, OEL mengizinkan forcing hingga ceiling selama beberapa detik, lalu menurunkan arus medan ke batas kontinu aman (umumnya 1,02–1,05 pu) sesuai kurva invers IEEE C50.13 [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Take-over OEL adalah pengambilalihan jalur kendali AVR oleh sinyal OEL melalui gerbang pemilih minimum (HV/LV gate) ketika arus medan melampaui ambang waktu tunda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas durasi pemanasan invers: t_limit = K_OEL / (I_f,pu² − I_f,cont²).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan batas kontinu I_f,cont = 1,05 pu dan konstanta rotor K_OEL = 15,6 s, arus medan 1,60 pu hanya diizinkan selama t = 15,6 / (1,60² − 1,05²) = 15,6 / 1,4575 = 10,70 detik sebelum OEL menurunkan arus kembali ke 1,05 pu. Latihan: hitung waktu tunda pada I_f = 1,25 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain proteksi cadangan rele arus lebih medan eksternal.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan ke pengujian koordinasi Bab 16.D dan diagram kapabilitas Bab 10.F.</p>
  <h4>Kesalahan umum</h4><p>Menyetel OEL terlalu cepat (instantaneous) sehingga langsung memotong kemampuan field forcing yang dibutuhkan jaringan saat hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Under-Excitation Limiter (UEL): pencegahan loss of synchronism dan pemanasan end-core</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis under-excitation limiter (uel): pencegahan loss of synchronism dan pemanasan end-core pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas bawah daya reaktif leading agar generator tidak kehilangan sinkronisasi atau memanaskan ujung inti stator.</p>
  <h4>Poin bahasan</h4><p>UEL membandingkan titik operasi P-Q aktual terhadap kurva batas bawah (berbentuk garis lurus, busur lingkaran, atau poligon). Bila generator terlalu dalam menyerap daya reaktif, UEL menyuntikkan sinyal pengambilalihan melalui gerbang maksimum (max gate) untuk menaikkan kembali arus medan [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin koordinasi UEL adalah jarak pengamanan antara kurva batas aktif UEL dan kurva trip rele kehilangan eksitasi (ANSI 40).</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasi garis lurus UEL sederhana pada bidang P-Q: Q_min(P) = Q_0 + m · P (dengan Q_0 bernilai negatif pada kuadran leading).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas UEL diset pada Q_0 = −0,35 pu dan kemiringan m = 0,25, maka pada daya aktif P = 0,80 pu, batas serapan daya reaktif maksimum adalah Q_min = −0,35 + 0,25(0,80) = −0,15 pu (leading). Kurva rele 40 diletakkan lebih ke kiri/bawah agar tidak trip lebih dahulu. Latihan: hitung Q_min saat beban aktif turun ke P = 0,20 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan detail zona mho ganda rele 40 (dibahas ringkas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Berperan langsung menjaga kestabilan operasi leading pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel batas UEL melewati batas trip rele 40 sehingga unit trip kehilangan eksitasi sebelum pembatas sempat bereaksi.</p>
  </details>
  <details>
  <summary><h3>C. Volts-per-Hertz Limiter (V/Hz / 24 Limiter)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis volts-per-hertz limiter (v/hz / 24 limiter) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi inti besi generator dan transformator unit dari kejenuhan fluks magnetik saat tegangan tinggi atau frekuensi rendah.</p>
  <h4>Poin bahasan</h4><p>Pembatas V/Hz membatasi tegangan referensi AVR sehingga rasio V_t/f tidak melampaui ambang aman (biasanya 1,05–1,10 pu). Fungsi ini sangat krusial saat pemanasan awal, pemulihan pasca-gangguan, atau operasi tanpa beban berkecepatan rendah [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>V/Hz slope adalah nilai kemiringan penurunan tegangan linear terhadap penurunan frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ref,max(f) = (V/Hz)_limit · f_pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 50 Hz dengan batas V/Hz limiter = 1,08 pu, apabila frekuensi sistem merosot menjadi 46,5 Hz (0,93 pu), maka V/Hz limiter secara otomatis memotong tegangan referensi maksimum menjadi 1,08 × 0,93 = 1,004 pu agar inti trafo tetap aman. Latihan: tentukan V_ref,max bila frekuensi naik menjadi 51,5 Hz (1,03 pu).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi trip rele overexcitation eksternal (ANSI 24) yang bekerja cadangan.</p>
  <h4>Keterkaitan</h4><p>Diuji pada prosedur komisioning Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai ambang trip rele 24 yang sama persis dengan setelan V/Hz limiter sehingga keduanya saling berebut bereaksi.</p>
  </details>
  <details>
  <summary><h3>D. Stator Current Limiter (SCL) untuk arus jangkar lebih lagging dan leading</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis stator current limiter (scl) untuk arus jangkar lebih lagging dan leading pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi daya reaktif yang dihasilkan atau diserap saat arus stator mendekati batas termal belitan.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari OEL yang melihat arus medan, SCL memantau arus jangkar stator tiga fasa. Ketika arus stator melebihi batas nominal (misalnya 1,05 pu) karena beban reaktif ekstrem, SCL menurunkan kontribusi MVAR (tanpa mengurangi MW turbin) agar suhu belitan stator tetap aman [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Over-excited SCL mengurangi I_f saat arus stator berlebih pada faktor daya lagging; under-excited SCL menaikkan I_f saat arus stator berlebih pada faktor daya leading.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus jangkar stator: I_a = √(P² + Q²) / V_t ≤ I_a,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 1,0 pu beroperasi pada V_t = 0,95 pu dengan P = 0,80 pu dan Q = +0,65 pu. Arus statornya adalah √(0,80² + 0,65²) / 0,95 = 1,085 pu (melampaui batas 1,05 pu). SCL aktif mengurangi eksitasi sehingga Q turun ke √[(0,95×1,05)² − 0,80²] = 0,596 pu agar arus stator kembali 1,05 pu. Latihan: jelaskan mengapa SCL hanya bekerja efektif apabila daya aktif P berada di bawah I_a,max·V_t.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi arus lebih cadangan stator (ANSI 51V).</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas lingkaran arus stator diagram kapabilitas Bab 10.F.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan SCL saat terjadi hubung singkat jauh sebelum rele proteksi eksternal bekerja, karena SCL bisa memotong dukungan arus gangguan tanpa waktu tunda memadai.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur pemilih batas (min/max gate) dan pencegahan konflik antar-pembatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arsitektur pemilih batas (min/max gate) dan pencegahan konflik antar-pembatas pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prioritas logika digital saat dua pembatas memberikan perintah berlawanan kepada penguat eksitasi.</p>
  <h4>Poin bahasan</h4><p>AVR modern mengintegrasikan keluaran UEL melalui gerbang maksimum (pilih sinyal lebih tinggi untuk menaikkan eksitasi) dan OEL/V/Hz melalui gerbang minimum (pilih sinyal lebih rendah untuk menurunkan eksitasi). Pengurutan gerbang menentukan prioritas akhir keselamatan mesin [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>HV/LV gate adalah blok logika analog atau digital yang meneruskan nilai tertinggi (High-Value) atau terendah (Low-Value) dari beberapa sinyal masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan prioritas keselamatan umum: U_out = min(V_OEL, V_VHz, max(V_AVR, V_UEL)).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kondisi normal, V_UEL bernilai rendah dan V_OEL/V_VHz bernilai tinggi sehingga kendali dipegang murni oleh V_AVR. Jika secara ekstrem V/Hz meminta tegangan turun sementara UEL meminta naik, penempatan blok min(V_VHz, ...) di luar menjamin inti besi tidak mengalami overfluxing berat. Latihan: gambar urutan blok yang memprioritaskan OEL di atas permintaan manual operator.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci variasi logika summing-junction vs takeover pada merek AVR tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi dasar pengkabelan/pengujian Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua pembatas saling mengunci tanpa fitur anti-windup pada masing-masing integrator pembatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Operasi Paralel Generator: Berbagi Daya Reaktif, Mode VAR, dan Power Factor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme berbagi MVAR secara stabil saat dua atau lebih generator terhubung paralel, peran droop RCC, serta penggunaan mode VAR/PF.</p>
  <details>
  <summary><h3>A. Pengaruh perubahan eksitasi terhadap Q dan pf pada bus tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengaruh perubahan eksitasi terhadap q dan pf pada bus tak terhingga pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara kuantitatif bahwa menaikkan eksitasi generator paralel hanya menggeser daya reaktif dan faktor daya.</p>
  <h4>Poin bahasan</h4><p>Saat terhubung ke jaringan besar (bus tak terhingga), tegangan terminal V_t dan frekuensi terkunci oleh sistem. Menaikkan arus medan memperbesar E_a dan menurunkan sudut daya δ pada P konstan sehingga generator menyuntikkan lebih banyak daya reaktif (+Q lagging) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Infinite bus adalah sistem jaringan ideal dengan tegangan dan frekuensi konstan yang tidak terpengaruh perubahan operasi satu unit generator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada P konstan: sin δ = (P · X_s) / (E_a · V_t) dan Q = (E_a · V_t / X_s) · cos δ − V_t² / X_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memasok P = 0,80 pu dengan V_t = 1,00 pu dan X_s = 1,00 pu. Saat E_a = 1,00 pu (sin δ = 0,800, cos δ = 0,600), maka Q = 1,00×0,600 − 1,00 = −0,400 pu (leading). Saat E_a dinaikkan ke 1,28 pu (sin δ = 0,625, cos δ = 0,781), maka E_a·cos δ = 0,999 sehingga Q ≈ 0,000 pu (pf ≈ 1,0; nilai eksak E_a = √(0,80² + 1,00²) = 1,281 pu). Saat E_a = 1,60 pu (sin δ = 0,500, cos δ = 0,866), maka Q = 1,60×0,866 − 1,00 = +0,386 pu (lagging). Latihan: verifikasi perubahan sudut daya δ pada ketiga kondisi eksitasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan tegangan bus pada sistem pulau (islanded grid).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis faktor daya dari Bab 10 ke operasi paralel banyak unit.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menaikkan MW generator paralel dengan memutar setpoint AVR; tindakan itu hanya menaikkan arus reaktif dan pemanasan lilitan tanpa menambah MW.</p>
  </details>
  <details>
  <summary><h3>B. Arus sirkulasi reaktif tanpa droop (paralleling tanpa RCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis arus sirkulasi reaktif tanpa droop (paralleling tanpa rcc) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dua generator identik di satu bus tanpa kompensasi droop tidak dapat berbagi daya reaktif secara stabil.</p>
  <h4>Poin bahasan</h4><p>Apabila dua unit dihubungkan langsung ke satu bus tanpa droop (X_c = 0), perbedaan kalibrasi sensor atau drift setpoint AVR yang sangat kecil membuat unit ber-setpoint sedikit lebih tinggi terus memaksa eksitasi naik sementara unit lain turun. Akibatnya timbul arus sirkulasi reaktif murni antar-mesin [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Reactive circulating current adalah arus reaktif yang mengalir berputar di antara generator paralel tanpa menyuplai beban nyata ke konsumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan besarnya arus sirkulasi akibat selisih tegangan internal ΔE: I_circ = ΔE / (X_s1 + X_s2).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua generator identik berreaktansi X_s = 1,00 pu dihubungkan langsung ke satu bus tanpa droop (X_c = 0). Selisih kalibrasi tegangan AVR sebesar 4% (ΔE = 0,04 pu) memicu arus sirkulasi reaktif I_circ = 0,04 / (1,00 + 1,00) = 0,02 pu. Pada kondisi transien atau sistem bus kecil dengan gain AVR tinggi (K_A = 100–400), selisih setpoint tegangan 1% saja sudah memaksa regulator tanpa droop mendorong satu unit menuju batas over-excited (OEL) dan unit lain menuju batas under-excited (UEL). Latihan: hitung ulang selisih daya reaktif bila dipasang kompensasi droop X_c = 0,05 pu pada masing-masing unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paralelisasi otomatis untuk genset kecil berbasis CANbus.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur pengujian polaritas CT droop di Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan fungsi droop saat dua unit dijalankan paralel pada bus tunggal karena mengira tegangan terminal akan turun terlalu banyak.</p>
  </details>
  <details>
  <summary><h3>C. Reactive Current Compensation (RCC / Quadrature Droop)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis reactive current compensation (rcc / quadrature droop) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian MVAR proporsional antar-generator yang menggunakan droop positif seragam.</p>
  <h4>Poin bahasan</h4><p>RCC menambahkan sinyal koreksi proporsional terhadap komponen arus reaktif I_q ke input pengukuran AVR sehingga menciptakan karakteristik tegangan-reaktif menurun (droop 3%–5%). Karakteristik menurun memaksa unit yang mengambil Q lebih besar menurunkan tegangan referensinya sehingga beban Q terbagi otomatis [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Quadrature droop berarti kompensasi hanya sensitif terhadap komponen arus yang bergeser 90° terhadap tegangan (arus reaktif I_q), bukan arus aktif I_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_t = V_0 − X_c · I_q. Untuk dua unit paralel dengan tegangan bus sama V_t dan V_0 sama: I_q1 / I_q2 = X_c2 / X_c1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua generator 50 MVA paralel di bus sama memiliki setelan droop sama X_c1 = X_c2 = 0,04 pu dan V_0 = 1,02 pu. Bila beban total sistem membutuhkan 40 MVAR lagging (masing-masing 0,40 pu), tegangan bus menetap di V_t = 1,02 − (0,04 × 0,40) = 1,004 pu dan kedua unit berbagi beban tepat 20 MVAR masing-masing. Latihan: tentukan pembagian bila X_c1 = 0,03 pu dan X_c2 = 0,06 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cross-current compensation (CCC) pada sistem paralel jarak dekat.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada komisioning RCC di Bab 16.C dan studi kasus Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang CT kompensator pada fasa yang salah sehingga droop justru merespons arus aktif MW alih-alih arus reaktif MVAR.</p>
  </details>
  <details>
  <summary><h3>D. Mode kendali VAR konstan dan Power Factor (PF) konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis mode kendali var konstan dan power factor (pf) konstan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan mode VAR/PF tepat digunakan pada pembangkit terhubung jaringan besar dan bahayanya saat terisolasi.</p>
  <h4>Poin bahasan</h4><p>Selain mode AVR, banyak regulator digital menyediakan mode VAR konstan atau PF konstan sebagai loop luar lambat yang menggeser setpoint AVR. Mode ini umum digunakan pada unit kecil (IPP/PLTM) yang wajib mematuhi kontrak faktor daya di titik interkoneksi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Outer loop VAR/PF regulator adalah pengendali lambat (konstanta waktu detik) yang menyesuaikan referensi tegangan V_ref agar nilai Q atau cos φ tetap di setpoint.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode PF konstan pada daya aktif berubah: Q_ref = P · tan(arccos(PF_ref)).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit PLTM 10 MW dikontrak memasok jaringan 20 kV dengan pf = 0,90 lagging tetap. Saat beban turun ke 4 MW, mode PF otomatis menyesuaikan Q_ref = 4 × tan(arccos 0,90) = 1,94 MVAR; saat naik ke 10 MW, Q_ref menjadi 4,84 MVAR. Latihan: sebutkan mengapa mode VAR/PF wajib otomatis keluar saat terjadi islanding.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrak tarif denda daya reaktif utilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan mode operasi Bab 8 ke praktik interkoneksi jaringan.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode VAR atau PF konstan ketika unit menjadi satu-satunya pembangkit di jaringan pulau; kehilangan acuan tegangan akan memicu keruntuhan atau lonjakan tegangan ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Line Drop Compensation (LDC) untuk mengatur tegangan di titik jauh</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis line drop compensation (ldc) untuk mengatur tegangan di titik jauh pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan LDC (menaikkan tegangan terminal saat beban naik) dari droop RCC (menurunkan tegangan).</p>
  <h4>Poin bahasan</h4><p>LDC menggunakan impedansi tiruan positif (R_L + j·X_L) untuk memperkirakan tegangan di sisi sekunder trafo step-up atau bus transmisi jarak jauh sehingga AVR mengompensasi jatuh tegangan sepanjang saluran [S1] [S2]. LDC tidak boleh dipakai berlebihan pada unit paralel bus sama karena memperparah konflik MVAR.</p>
  <h4>Definisi &amp; notasi</h4><p>LDC (Line Drop Compensator) adalah rangkaian kompensasi impedansi saluran tiruan yang menggeser titik regulasi tegangan keluar dari terminal stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_reg = |V_t − I_a · (R_c + j·X_c)| (pada LDC murni, nilai tanda berlawanan terhadap droop negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Generator terhubung melalui trafo step-up berreaktansi X_T = 0,10 pu. Jika diinginkan tegangan stabil 1,00 pu pada sisi tinggi trafo (bukan terminal generator), AVR dapat mengompensasi sekitar 50%–70% impedansi trafo (X_c = −0,06 pu). Saat arus beban lagging naik, AVR menaikkan tegangan terminal stator untuk menutupi jatuh tegangan trafo. Latihan: jelaskan risiko jika dua unit paralel di bus sama mengaktifkan LDC 100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan tap changer otomatis (OLTC) trafo daya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum memasuki pemodelan dinamis formal di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Tertukar mengatur polaritas CT antara droop (RCC) dan LDC sehingga unit paralel langsung saling tarik-menarik hingga mencapai batas OEL/UEL.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemodelan Dinamis Sistem Eksitasi menurut IEEE Std 421.5</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur diagram blok dan parameter utama model matematis IEEE Std 421.5 (DC1A, AC1A, dan ST1A) untuk studi kestabilan sistem tenaga.</p>
  <details>
  <summary><h3>A. Konvensi per-unit eksitasi dan normalisasi IEEE Std 421.5</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis konvensi per-unit eksitasi dan normalisasi ieee std 421.5 pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami basis tegangan dan arus medan yang digunakan agar parameter model konsisten pada perangkat lunak simulasi.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem per-unit IEEE Std 421.5, nilai 1,0 pu arus medan (I_fd) didefinisikan sebagai arus medan yang dibutuhkan untuk membangkitkan tegangan terminal 1,0 pu pada garis celah udara (tanpa saturasi) dalam kondisi tanpa beban. Tegangan medan 1,0 pu adalah tegangan yang menghasilkan I_fd = 1,0 pu pada suhu operasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-reciprocal per-unit system adalah sistem basis eksitasi yang membuat hubungan garis lurus air-gap menjadi 1:1 (E_a,pu = I_fd,pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi data fisik: I_fd,pu = I_f,nyata / I_f,air-gap(1,0 pu).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kurva air-gap generator menunjukkan dibutuhkan 250 A untuk menghasilkan V_t = 1,00 pu tanpa saturasi, maka basis arus medan adalah 250 A. Apabila beban penuh membutuhkan I_f = 1.000 A, nilai per-unit beban penuhnya sebesar 1.000 / 250 = 4,00 pu (bukan 1,0 pu). Latihan: sebutkan dampak salah memilih basis I_f terhadap perhitungan konstanta saturasi S_E.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi basis per-unit reciprocal khusus studi mesin klasik.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi ketiga model IEEE di Subbab 14.B–14.D dan validasi Bab 16.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai arus medan beban penuh sebagai 1,0 pu pada model IEEE 421.5 padahal perangkat lunak simulasi mengharapkan basis air-gap tanpa beban.</p>
  </details>
  <details>
  <summary><h3>B. Model IEEE DC1A: penguat, limiter V_R, saturasi, dan feedback K_F</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis model ieee dc1a: penguat, limiter v_r, saturasi, dan feedback k_f pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi blok-blok dinamis dan parameter kunci model eksiter arus searah DC1A.</p>
  <h4>Poin bahasan</h4><p>Model DC1A terdiri atas filter sensor (T_R), blok penguat utama (K_A, T_A) dengan pembatas tegangan penguat (V_Rmax, V_Rmin), blok eksiter dengan konstanta (K_E, T_E) dan saturasi eksponensial S_E(E_fd), serta loop peredam rate feedback (K_F, T_F) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>S_E(E_fd) = A_EX · exp(B_EX · E_fd) adalah aproksimasi kurva saturasi magnetik inti eksiter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan A_EX dan B_EX dari dua titik saturasi S_E(0,75·E_fdmax) dan S_E(E_fdmax): B_EX = ln(S_2/S_1) / (0,25·E_fdmax).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah eksiter DC1A memiliki E_fdmax = 4,0 pu dengan S_1(3,0) = 0,08 dan S_2(4,0) = 0,24. Maka B_EX = ln(0,24/0,08) / (4,0 − 3,0) = 1,0986 dan A_EX = 0,24 / exp(4,394) = 0,00296. Latihan: periksa apakah K_E sering diset 1,0 pada eksiter self-excited yang memakai penyesuaian otomatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perbedaan kecil blok V_R pada DC2A dan kontroler PID pada DC4B.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam evaluasi DC1A di studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan T_A = 0 tanpa memeriksa kestabilan numerik integrator simulasi domain waktu.</p>
  </details>
  <details>
  <summary><h3>C. Model IEEE AC1A: brushless exciter, demagnetisasi K_D, dan fungsi F_EX</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis model ieee ac1a: brushless exciter, demagnetisasi k_d, dan fungsi f_ex pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan karakteristik penurunan tegangan akibat beban jangkar dan komutasi dioda berputar pada eksiter brushless.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari DC1A, model AC1A menambahkan efek demagnetisasi arus medan utama (faktor K_D) serta blok penurunan tegangan regulasi komutasi penyearah dioda F_EX(I_N) yang memodelkan tiga mode operasi penyearah tiga fasa (mode I, II, dan III) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_N = (K_C · I_fd) / V_E adalah arus ternormalisasi yang masuk ke fungsi regulasi jembatan dioda F_EX.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran tegangan medan utama: E_fd = V_E · F_EX(I_N), di mana V_E adalah tegangan internal AC exciter.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat hubung singkat stator mendadak menaikkan I_fd sangat tinggi sementara V_E masih sedang naik, arus I_N meningkat melampaui 0,433 sehingga F_EX berpindah dari mode komutasi linear ke mode tumpang tindih non-linear yang membatasi puncak E_fd. Latihan: jelaskan arti fisik konstanta K_C pada model AC1A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan persamaan potongan lengkap ketiga rezim komutasi IEEE 421.5.</p>
  <h4>Keterkaitan</h4><p>Mencerminkan arsitektur perangkat keras brushless Bab 4 dan Bab 5 dalam format simulasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan K_D dan K_C (mengisinya nol) pada model AC1A sehingga hasil simulasi memprediksi arus forcing lebih tinggi dari kemampuan riil di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Model IEEE ST1A: suplai terminal V_t, limiter, dan kompensator TGR</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis model ieee st1a: suplai terminal v_t, limiter, dan kompensator tgr pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonstruksi model eksiter statis potensial-terkendali berkecepatan tinggi dengan ketergantungan tegangan terminal.</p>
  <h4>Poin bahasan</h4><p>Model ST1A sangat ringkas karena tidak memiliki konstanta waktu mesin eksiter (T_E ≈ 0). Tegangan keluaran batas penguat langsung dikalikan dengan tegangan terminal V_t dan dikurangi jatuh tegangan komutasi K_C·I_fd [S2]. Kompensator lead-lag (T_C, T_B) menjaga stabilitas transien.</p>
  <h4>Definisi &amp; notasi</h4><p>V_Rmax dan V_Rmin (atau V_AMAX/V_AMIN) menyatakan batas atas dan bawah sudut penyulutan jembatan thyristor pada tegangan terminal 1,0 pu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas keluaran aktual: V_t · V_Rmin ≤ E_fd ≤ V_t · V_Rmax − K_C · I_fd.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit ST1A mempunyai K_A = 210, T_A = 0,0 s, V_Rmax = 5,8 pu, V_Rmin = −4,8 pu, T_C = 1,0 s, dan T_B = 10,0 s. Saat tegangan terminal turun ke 0,60 pu akibat gangguan, batas positif E_fd ikut turun dari 5,8 menjadi 3,48 pu (dikurangi K_C·I_fd). Latihan: tentukan gain efektif transien K_HF unit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi model ST4B (dual-channel PID) maupun ST5B secara rinci.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung sebagai model referensi ST1A di Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan V_Rmin = 0 pada model ST1A jembatan penuh sehingga simulasi gagal menunjukkan kemampuan de-eksitasi cepat saat load rejection.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan model yang tepat untuk studi aliran daya vs kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis kriteria pemilihan model yang tepat untuk studi aliran daya vs kestabilan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tingkat ketelitian model eksitasi berdasarkan tujuan studi sistem tenaga.</p>
  <h4>Poin bahasan</h4><p>Untuk studi aliran daya tunak (load flow), cukup menetapkan bus PV (tegangan dan batas Q_min/Q_max). Untuk studi kestabilan transien jangka pendek (0–10 detik), model IEEE 421.5 lengkap wajib digunakan bersama parameter tervalidasi [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>PV bus adalah pemodelan generator steady-state dengan daya aktif P dan magnitudo tegangan V tetap selama Q masih berada dalam batas Q_min hingga Q_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan model mengikuti urutan: studi load flow → bus PV; studi kestabilan sudut/tegangan → IEEE 421.5 (DC1A/AC1A/ST1A); studi harmonisa → simulasi EMT penuh (EMTP/PSCAD).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menilai apakah PLTU 100 MVA akan kehilangan sinkronisasi saat hubung singkat 150 ms di saluran 150 kV, insinyur wajib menjalankan simulasi transien memakai ST1A lengkap (termasuk TGR dan batas V_Rmax/V_Rmin), bukan sekadar bus PV. Latihan: sebutkan satu jenis fenomena yang mengharuskan simulasi EMT dibanding model fasor IEEE 421.5.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan skema penulisan parameter kode perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teori sebelum validasi berbasis pengukuran lapangan di Bab 16.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan parameter default perpustakaan perangkat lunak ke dalam laporan studi jaringan tanpa mencocokkannya dengan data FAT unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Dampak Sistem Eksitasi pada Kestabilan Tegangan dan Koordinasi Proteksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas hubungan timbal balik antara dukungan daya reaktif eksiter dengan kestabilan tegangan jaringan serta koordinasi proteksi ANSI 24, 40, dan 59.</p>
  <details>
  <summary><h3>A. Mekanisme keruntuhan tegangan (voltage collapse) dan peran batas OEL</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis mekanisme keruntuhan tegangan (voltage collapse) dan peran batas oel pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana tercapainya batas OEL pada beberapa generator dapat mempercepat penurunan tegangan jaringan.</p>
  <h4>Poin bahasan</h4><p>Saat beban induktif sistem meningkat pesat atau saluran transmisi putus, AVR memacu daya reaktif untuk mempertahankan tegangan. Begitu OEL membatasi arus medan kembali ke nilai kontinu, generator berubah dari sumber tegangan konstan menjadi sumber fluks terbatas sehingga tegangan bus merosot tajam [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Q-V curve adalah kurva sensitivitas tegangan bus terhadap ketersediaan daya reaktif. Nose point adalah titik puncak kurva P-V tempat sistem kehilangan stabilitas tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin tegangan aman ditentukan dari jarak titik operasi terhadap nose point kurva P-V (umumnya margin daya ≥ 5%–10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gardu induk disokong dua generator dengan total cadangan Q = 60 MVAR. Saat satu saluran utama putus, kebutuhan Q melonjak menjadi 65 MVAR. Begitu OEL kedua unit aktif menurunkan eksitasi setelah 10 detik, tegangan bus turun di bawah 0,90 pu dan memperbesar arus beban motor induksi. Latihan: sebutkan satu tindakan korektif sistem untuk mencegah keruntuhan tegangan pasca-aktivasi OEL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan skema pelepasan beban tegangan rendah (UVLS) tingkat regional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas termal OEL (Bab 12.A) dengan perilaku sistem tenaga skala luas.</p>
  <h4>Kesalahan umum</h4><p>Mengira OEL adalah penyebab keruntuhan tegangan dan mematikannya; tanpa OEL, lilitan rotor terbakar dan generator justru trip total sehingga keadaan menjadi jauh lebih buruk.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Loss of Excitation (ANSI 40) terhadap UEL dan kurva stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis koordinasi loss of excitation (ansi 40) terhadap uel dan kurva stabilitas pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rele 40 hanya menjatuhkan unit saat eksitasi benar-benar hilang, bukan saat generator sengaja menyerap VAR normal.</p>
  <h4>Poin bahasan</h4><p>Rele 40 umumnya memakai karakteristik impedansi mho offset pada kuadran III/IV bidang R-X. Kurva UEL di dalam AVR harus diposisikan lebih ke dalam (sisi stabil) dibandingkan zona trip rele 40 dan batas stabilitas statis generator [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang R-X adalah representasi impedansi yang terlihat dari terminal generator Z = V_t / I_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada model rele mho offset standar (Berdy): diameter zona besar sama dengan X_d dan offset dari titik asal sebesar −X'_d / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 100 MVA mempunyai X_d = 1,80 pu dan X'_d = 0,25 pu. Pada rele 40 zona besar: offset = −0,25 / 2 = −0,125 pu, dan diameter = 1,80 pu (menjangkau hingga −1,925 pu pada sumbu reaktansi negatif). UEL harus membatasi operasi normal jauh sebelum impedansi masuk ke lingkaran tersebut. Latihan: jelaskan mengapa waktu tunda zona 2 rele 40 umumnya 0,5–0,6 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma proteksi gangguan kehilangan eksitasi berbasis rasio perubahan tegangan.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada pengujian koordinasi pembatas di Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kurva UEL tumpang tindih dengan lingkaran rele 40 sehingga manuver penyerapan VAR malam hari menyebabkan trip palsu.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi proteksi Overexcitation V/Hz (ANSI 24) dan batas inti trafo</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis koordinasi proteksi overexcitation v/hz (ansi 24) dan batas inti trafo pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan pembatas V/Hz AVR, alarm, dan kurva trip waktu-balik rele 24 untuk generator serta trafo unit.</p>
  <h4>Poin bahasan</h4><p>Generator dan transformator step-up memiliki batas V/Hz berbeda (sering kali trafo lebih ketat pada beban penuh). Kurva proteksi 24 harus diletakkan di bawah batas kerusakan termal keduanya, tetapi di atas kurva V/Hz limiter di dalam AVR [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Definite-time vs inverse-time V/Hz relay adalah pilihan karakteristik trip tetap versus makin cepat pada rasio V/Hz lebih ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh urutan koordinasi umum: V/Hz limiter AVR ≈ 1,08 pu; Alarm 24 ≈ 1,10 pu; Trip waktu-balik 24 ≈ 1,12–1,18 pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika trafo step-up hanya tahan 1,10 pu kontinu dan 1,25 pu selama 1 menit, maka V/Hz limiter AVR diset 1,08 pu, alarm aktif pada 1,10 pu, dan rele 24 diset trip dalam 45 detik pada 1,18 pu serta 2 detik pada 1,40 pu. Latihan: mengapa koordinasi wajib memakai batas terketat antara generator dan trafo?</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat panduan pemrograman relai numerik merek spesifik.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur verifikasi lapangan Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kurva rele 24 hanya mengikuti datasheet generator sementara transformator unit terhubung lebih rentan terhadap overfluxing.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi proteksi Overvoltage (ANSI 59G) terhadap respons AVR dan load rejection</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis koordinasi proteksi overvoltage (ansi 59g) terhadap respons avr dan load rejection pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lonjakan tegangan transien singkat yang masih normal saat pelepasan beban dari kegagalan AVR yang berbahaya.</p>
  <h4>Poin bahasan</h4><p>Kegagalan sensor PT atau penguncian thyristor penuh dapat mendorong tegangan terminal melampaui 1,30 pu secara berkelanjutan. Proteksi 59G memakai dua tahap: tahap waktu tunda (59-1, misalnya 1,10–1,15 pu selama beberapa detik) dan tahap instan (59-2, sekitar 1,30–1,40 pu) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>59-1 adalah overvoltage waktu-balik atau waktu tunda yang menoleransi transien pendek; 59-2 adalah instantaneous overvoltage untuk melindungi isolasi stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koordinasi: puncak tegangan load rejection normal harus berada di bawah ambang 59-2 (atau memiliki waktu tunda singkat agar AVR sempat memotongnya).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika uji load rejection menunjukkan tegangan memuncak sesaat ke 1,22 pu selama 0,15 detik lalu pulih ke 1,00 pu dalam 1,4 detik, maka setelan 59-1 pada 1,15 pu dengan waktu tunda 3,0 detik dan 59-2 pada 1,35 pu (0,1 s) tidak akan mengalami trip palsu. Latihan: sebutkan dampak bila 59-2 disetel terlalu rendah di 1,15 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi tegangan lebih urutan nol (59N) untuk gangguan tanah stator.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan analisis load rejection Bab 11.A dan studi kasus Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan rele 59G saat komisioning karena takut trip palsu, padahal justru saat komisioning risiko salah penyetelan AVR paling besar.</p>
  </details>
  <details>
  <summary><h3>E. Dampak tegangan rendah saat gangguan jaringan terhadap dukungan arus hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak tegangan rendah saat gangguan jaringan terhadap dukungan arus hubung singkat pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran field forcing dalam menjaga arus gangguan cukup besar agar rele proteksi saluran bekerja benar.</p>
  <h4>Poin bahasan</h4><p>Saat hubung singkat saluran transmisi berlanjut, arus generator cenderung meluruh akibat reaktansi transien ke sinkron (X_d). Field forcing oleh eksiter mempertahankan arus hubung singkat di atas ambang pickup rele arus lebih (51V) sehingga gangguan dapat diisolasi tepat waktu [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>51V (Voltage-Restrained atau Voltage-Controlled Overcurrent) adalah rele arus lebih cadangan yang meningkatkan sensitivitasnya saat tegangan terminal merosot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi arus gangguan berkelanjutan kira-kira I_sc ≈ E_fd / X_d (pada ST1A dibatasi jatuhnya tegangan terminal).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit ber-PMG + AC1A mampu menjaga forcing penuh saat V_t = 0,40 pu sehingga arus gangguan bertahan sekitar 2,0 pu lebih lama dan mempercepat kerja rele cadangan 51V. Unit ST1A murni tanpa trafo arus kompon hanya mampu mempertahankan arus gangguan lebih kecil karena tegangan PPT ikut turun. Latihan: mengapa keberadaan PMG atau kompon ST2A menguntungkan koordinasi proteksi cadangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koordinasi waktu grading antar-rele jarak saluran transmisi.</p>
  <h4>Keterkaitan</h4><p>Memberikan sudut pandang proteksi pada perbandingan ST1A vs AC1A di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetel arus pickup rele 51V tanpa memverifikasi peluruhan arus gangguan saat eksiter sedang di luar forcing.</p>
  </details>
  <details>
  <summary><h3>F. Sinergi AVR berespons cepat dan Power System Stabilizer (PSS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis sinergi avr berespons cepat dan power system stabilizer (pss) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum mengapa eksiter modern berkecepatan tinggi hampir selalu dipasangkan dengan PSS pada jaringan besar.</p>
  <h4>Poin bahasan</h4><p>AVR dengan gain tinggi meningkatkan kestabilan tegangan dan torsi sinkronisasi, namun efek sampingnya dapat melemahkan redaman alami (negative damping torque) terhadap osilasi sudut rotor lokal maupun antar-area (0,2–2,5 Hz). PSS menyuntikkan sinyal koreksi kecil ke input AVR untuk memulihkan redaman positif [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Negative damping adalah kondisi torsi listrik justru sefasa terbalik dengan perubahan kecepatan rotor sehingga memperbesar ayunan osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukan standar PSS IEEE 2B menggabungkan deviasi kecepatan rotor (Δω) dan daya listrik (ΔP_e) melalui filter washout dan blok lead-lag.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator besar yang terhubung lewat saluran transmisi panjang (reaktansi tinggi), mengaktifkan AVR ST1A ber-K_A = 200 tanpa PSS dapat memunculkan osilasi daya 0,8 Hz yang lambat mereda. Pengaktifan PSS memberi tambahan redaman positif sehingga osilasi lenyap dalam 2–3 ayunan. Latihan: sebutkan mengapa keluaran PSS dibatasi sangat kecil (umumnya ±5% hingga ±10% V_ref).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur tuning detail PSS2B atau PSS4B multi-band.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi jembatan akhir teori sebelum memasuki pengujian lapangan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan PSS secara penuh saat generator masih tanpa beban atau beban sangat rendah (di bawah 20% MW) tanpa mematikan logika deadband.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian, Komisioning, dan Validasi Respons Step Sistem Eksitasi (IEEE Std 421.2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur uji terima pabrik dan komisioning lapangan untuk memverifikasi kinerja statis, dinamis, pembatas eksitasi, serta kesesuaian model simulasi.</p>
  <details>
  <summary><h3>A. Pengujian respons step tanpa beban (open-circuit step response)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengujian respons step tanpa beban (open-circuit step response) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur rise time, overshoot, dan settling time loop AVR pada generator tanpa beban pada tegangan nominal.</p>
  <h4>Poin bahasan</h4><p>Generator diputar pada kecepatan sinkron nominal dengan sakelar pemutus utama terbuka. Step setpoint 2% hingga 5% diberikan untuk menjaga sistem tetap linear sambil merekam sinyal V_t, V_f, I_f, dan keluaran AVR minimal pada laju cuplik 100 Hz (atau 1 kHz untuk ST1A) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Peak overshoot M_p (%) adalah persentase kelebihan puncak tegangan terhadap nilai akhir setelah step. Settling time T_s (s) adalah waktu hingga tegangan tetap berada dalam pita ±2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan sistem orde dua teredam kurang: M_p = exp(−πζ / √(1−ζ²)) × 100%, ω_d = ω_n√(1−ζ²), t_p = π/ω_d, dan T_s(±2%) ≈ 4/(ζω_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji step 2% diperoleh respons terpendekati orde dua dengan ζ = 0.60 dan ω_n = 6.0 rad/s. Nilai M_p = 9.48%, ω_d = 4.80 rad/s, t_p = 0.654 s, dan T_s(±2%) ≈ 1.11 s. Latihan: hitung ulang M_p jika peredaman dinaikkan menjadi ζ = 0,70.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji hubung singkat tiga fasa penuh untuk ekstraksi reaktansi subtransien generator.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti penyetelan PID/lead-lag pada Bab 7 dan menjadi data masukan validasi model di Subbab 16.E.</p>
  <h4>Kesalahan umum</h4><p>Memberikan step tegangan 15% saat tanpa beban; ini dapat memicu saturasi inti magnetik dan tripping rele overvoltage (59).</p>
  </details>
  <details>
  <summary><h3>B. Pengujian saturasi tanpa beban (OCC) dan verifikasi ceiling voltage</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengujian saturasi tanpa beban (occ) dan verifikasi ceiling voltage pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kurva saturasi medan-tegangan (open-circuit characteristic) dan kemampuan tegangan maksimum eksiter.</p>
  <h4>Poin bahasan</h4><p>Data V_t terhadap I_f diambil bertahap naik dan turun untuk mengamati histeresis inti, menetapkan faktor saturasi S_1,0 dan S_1,2 bagi model IEEE 421.5, serta membandingkannya terhadap laporan uji pabrik (FAT) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Open-Circuit Characteristic (OCC) adalah kurva hubungan tegangan terminal tanpa beban V_t terhadap arus medan I_f pada kecepatan sinkron nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_E(V) = (I_f,nyata(V) − I_f,linear(V)) / I_f,linear(V).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada V_t = 1,00 pu garis celah udara membutuhkan I_f,linear = 250 A sedangkan pengujian nyata memerlukan I_f,nyata = 285 A, maka S_1,0 = (285 − 250) / 250 = 0,14 pu. Nilai tersebut dimasukkan ke blok saturasi generator dan diverifikasi ulang terhadap kurva pabrikan. Latihan: hitung S_1,2 bila pada V_t = 1,20 pu dibutuhkan I_f = 420 A dengan I_f,linear = 300 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian rugi inti (core loss) dan pemanasan lilitan stator.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan definisi ceiling voltage pada Bab 9 dan pemodelan blok saturasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan tegangan setelah puncak pengujian saat mengukur OCC sehingga mengaburkan efek magnetisme sisa pada DC exciter.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian pembebanan dan verifikasi reactive current droop (RCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pengujian pembebanan dan verifikasi reactive current droop (rcc) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan arah polaritas CT/PT kompensator droop sudah benar sehingga generator berbagi daya reaktif secara stabil.</p>
  <h4>Poin bahasan</h4><p>Verifikasi polaritas CT/PT dilakukan melalui injeksi beban reaktif bertahap hingga ±50% MVAR nominal saat tersinkron, diikuti pengukuran penurunan tegangan terminal serta uji bumpless transfer antara mode AUTO dan MANUAL [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Reactive Current Compensator (RCC) adalah fungsi yang mengubah setpoint tegangan efektif AVR secara proporsional terhadap arus reaktif I_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ref,eff = V_ref − X_c · I_q (dalam per-unit), dengan X_c tipikal 0,03–0,06 pu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X_c = 0,05 pu dan arus reaktif lagging I_q = 0,60 pu, tegangan terminal referensi turun sebesar 0,05 × 0,60 = 0,03 pu (3%). Apabila polaritas CT terbalik, AVR justru menaikkan V_t sebesar 3% sehingga memicu ketidakstabilan MVAR. Latihan: tentukan V_ref,eff saat unit menyerap daya reaktif I_q = −0,40 pu (leading).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas line drop compensation untuk feeder distribusi tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori operasi paralel pada Bab 13 dan mode AUTO/MANUAL pada Bab 8 ke prosedur lapangan.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan polaritas CT terbalik saat sinkronisasi paralel sehingga satu unit langsung terdorong ke OEL dan unit lain ke UEL.</p>
  </details>
  <details>
  <summary><h3>D. Uji koordinasi pembatas eksitasi (OEL, UEL, V/Hz, dan SCL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis uji koordinasi pembatas eksitasi (oel, uel, v/hz, dan scl) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa semua pembatas internal AVR aktif sebelum rele proteksi eksternal memutus generator.</p>
  <h4>Poin bahasan</h4><p>Pengujian OEL dilakukan dengan menurunkan ambang sementara agar aman diamati; UEL diuji melalui injeksi arus/tegangan sekunder atau manuver VAR terkendali; V/Hz diverifikasi saat tanpa beban di atas rasio 1,05 pu; lalu hasilnya di-overlay terhadap setelan rele 24/40/59 [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin koordinasi adalah selisih waktu atau magnitudo antara kurva aktivasi pembatas AVR dan kurva trip rele proteksi eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio aman V/Hz: (V_pu / f_pu) ≤ batas V/Hz limiter (umumnya 1,05–1,10 pu) hingga batas trip rele 24 (1,10–1,15 pu).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit 50 Hz memasok V_t = 1,06 pu saat frekuensi turun ke 48 Hz (0,96 pu). Rasio V/Hz aktual = 1,06 / 0,96 = 1,104 pu. Pembatas V/Hz AVR yang diset pada 1,08 pu harus aktif lebih dahulu menurunkan tegangan sebelum rele 24 (setelan 1,12 pu) menjatuhkan unit. Latihan: hitung tegangan maksimum yang diizinkan pada 47,5 Hz bila batas V/Hz = 1,08 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail skema trip antar-unit dan pengkabelan lockout relay (86).</p>
  <h4>Keterkaitan</h4><p>Menguji secara praktis batas eksitasi yang dirancang di Bab 12 dan koordinasi proteksi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghapus atau melewati uji verifikasi aktivasi UEL dan OEL karena khawatir mengganggu waktu sinkronisasi proyek.</p>
  </details>
  <details>
  <summary><h3>E. Validasi model dinamis berbasis pengukuran (NERC MOD-026 dan IEEE 421.5)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis validasi model dinamis berbasis pengukuran (nerc mod-026 dan ieee 421.5) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan parameter model simulasi sistem tenaga benar-benar mencerminkan perilaku nyata sistem eksitasi di lapangan.</p>
  <h4>Poin bahasan</h4><p>Rekaman PMU atau disturbance recorder dari uji step maupun gangguan nyata dibandingkan terhadap respons simulasi memakai teknik play-in. Parameter gain (K_A), konstanta waktu (T_A, T_E), dan saturasi diselaraskan hingga galat RMS kecil dan terdokumentasi [S2] [S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Model validation adalah pembandingan keluaran model matematis terhadap data pengukuran lapangan menggunakan masukan yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat RMS ternormalisasi: E_RMS = √[(1/N) Σ (y_sim,k − y_ukur,k)²] / y_nom × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perbandingan 200 titik data tegangan terminal V_t setelah step 2%, simpangan kuadrat rata-rata menghasilkan E_RMS = 0,004 pu pada basis 1,00 pu (0,4%). Model dinyatakan cocok apabila bentuk puncak, fase, dan waktu menetap konsisten dengan rekaman. Latihan: sebutkan dua parameter model ST1A yang paling berpengaruh jika overshoot simulasi lebih kecil dari pengukuran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan governor turbin (MOD-027) atau PSS tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pemodelan IEEE 421.5 yang dibangun di Bab 14 dengan bukti pengujian Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter default buku teks untuk studi kestabilan tanpa pernah divalidasi terhadap hasil komisioning unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Troubleshooting, Pemeliharaan, dan Diagnosis Gangguan Sistem Eksitasi (DC, Brushless, Static)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnostik terstruktur bagi insinyur pemeliharaan dan operator untuk mengidentifikasi serta menangani gangguan khas eksiter DC, brushless, dan statis.</p>
  <details>
  <summary><h3>A. Diagnosis gangguan DC exciter: komutasi, sikat karbon, dan isolasi medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis diagnosis gangguan dc exciter: komutasi, sikat karbon, dan isolasi medan pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala kerusakan mekanis dan elektris khas pada sistem eksitasi arus searah berkomutator.</p>
  <h4>Poin bahasan</h4><p>Fokus pemeriksaan mencakup percikan sikat karbon akibat tekanan pegas lemah, penumpukan debu karbon yang menurunkan tahanan isolasi, alur komutator beralur (grooving), uji jatuh tegangan bar-to-bar, serta polaritas magnetisme sisa saat gagal bangun tegangan [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Failure to build up adalah kegagalan eksiter DC self-excited menghasilkan tegangan awal pada kecepatan nominal karena hilangnya magnetisme sisa atau resistansi medan melampaui batas kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pembentukan tegangan self-excited: resistansi total rangkaian medan R_f,tot wajib berada di bawah resistansi kritis R_krit.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah DC exciter 125 V memiliki R_krit = 25 Ω. Karena kontak sikat kotor menambah resistansi kontak 6 Ω di atas resistansi lilitan 21 Ω, resistansi total menjadi 27 Ω sehingga tegangan gagal terbangun di atas tegangan sisa (~4 V). Pembersihan komutator mengembalikan R_f,tot ke 21 Ω dan tegangan pulih. Latihan: sebutkan dua gejala visual saat sikat karbon mengalami keausan tidak merata.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur bubut (turning/undercutting) komutator tingkat bengkel mesin.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari arsitektur DC exciter yang telah dijelaskan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti kartu AVR padahal penyebab gagal bangun tegangan adalah resistansi kontak sikat terlalu tinggi atau hilangnya magnetisme sisa.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis gangguan brushless exciter dan jembatan dioda berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis diagnosis gangguan brushless exciter dan jembatan dioda berputar pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala dioda terbuka (open diode) dan dioda hubung singkat (shorted diode) pada rotor tanpa sikat.</p>
  <h4>Poin bahasan</h4><p>Dioda terbuka menaikkan riak arus medan exciter dan arus medan statis sedikit naik; dioda hubung singkat memicu arus lebih drastis, panas ekstrem, dan potensi getaran rotor. Diagnosis dilakukan lewat monitor RDM, inspeksi sekring cepat, dan uji resistansi maju-balik saat rotor dingin [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Open diode adalah putusnya satu jalur konduksi penyearah berputar. Shorted diode adalah hubung singkat persimpangan PN yang membebani fasa AC exciter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jembatan 6-pulsa normal frekuensi riak dasar adalah 6·f_exc. Kehilangan satu dioda memunculkan komponen harmonisa dominan pada 1·f_exc.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah brushless exciter 150 Hz normalnya menghasilkan riak utama pada 6 × 150 = 900 Hz. Saat muncul komponen riak kuat pada 150 Hz dan arus medan exciter naik sekitar 15% untuk menjaga V_t tetap nominal, gejala ini konsisten dengan satu dioda putus (open) atau sekring putus. Latihan: mengapa shorted diode lebih mendesak untuk dihentikan dibandingkan open diode?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kekuatan sentrifugal mekanis pada heatsink dioda rotor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan spesifikasi dan skema proteksi jembatan dioda berputar dari Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan open diode terus-menerus karena generator masih tampak memasok MW normal; operasi asimetris membebani sisa dioda hingga gagal beruntun.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis gangguan sistem eksitasi statis dan AVR</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis diagnosis gangguan sistem eksitasi statis dan avr pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melokalisasi gangguan pada jembatan thyristor, rangkaian penyulut (gate firing), serta sensor PT/CT.</p>
  <h4>Poin bahasan</h4><p>Langkah diagnostik meliputi inspeksi pulsa gate firing dengan osiloskop terisolasi, uji sekring cepat dan snubber RC, pengecekan integritas kabel/sekring PT umpan balik (LOP), evaluasi watchdog failover Channel A/B, serta inspeksi slip ring rotor utama [S6] [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>PT fuse failure (Loss of Potential / LOP) adalah hilangnya sinyal tegangan sekunder trafo potensial menuju AVR yang tanpa deteksi akan memaksa eksitasi naik ke ceiling.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_dc = (3√2 / π) · V_LL · cos α ≈ 1,35 · V_LL · cos α. Hilangnya satu pulsa gate menurunkan nilai rata-rata V_dc dan meningkatkan riak tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksiter statis dengan V_LL = 400 V dan α = 30°, keluaran normal V_dc = 1,35 × 400 × 0,866 = 467,6 V. Jika terjadi kehilangan satu pulsa gate atau putusnya sekring satu lengan, keluaran rata-rata turun ke kisaran 380–390 V sehingga AVR memperkecil α untuk mengompensasi. Latihan: jelaskan peran fungsi LOP dalam mencegah overvoltage saat sekring PT putus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan PCB internal pengendali digital AVR.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke topologi thyristor statis pada Bab 6 dan proteksi internal Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan proteksi Loss of Potential (LOP) saat gangguan sensor PT sehingga generator langsung mengalami overvoltage berbahaya.</p>
  </details>
  <details>
  <summary><h3>D. Pemeliharaan preventif, termografi inframerah, dan uji tahanan isolasi (IEEE 43)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis pemeliharaan preventif, termografi inframerah, dan uji tahanan isolasi (ieee 43) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal pemeliharaan preventif terukur untuk mencegah gangguan eksitasi sebelum menyebabkan forced outage.</p>
  <h4>Poin bahasan</h4><p>Pemeliharaan preventif mencakup inspeksi termografi inframerah pada busbar DC dan kabinet thyristor, pengujian tahanan isolasi (IR) dan Indeks Polarisasi (PI) menurut IEEE Std 43, pembersihan debu konduktif, kalibrasi tahunan sensor, serta pencatatan tren arus medan pada beban tetap [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Polarization Index (PI) adalah rasio tahanan isolasi menit ke-10 (R_10) terhadap menit ke-1 (R_1) menggunakan megohmmeter DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>PI = R_10min / R_1min. Untuk isolasi kelas B/F/H menurut pedoman umum IEEE Std 43, nilai PI minimum yang disarankan umumnya ≥ 2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji megger 500 V DC pada lilitan medan rotor menunjukkan R_1min = 420 MΩ dan R_10min = 850 MΩ. Maka PI = 850 / 420 = 2,02 (memenuhi ambang minimum 2,0, meski dekat batas bawah sehingga disarankan pemantauan kelembapan lebih rapat). Latihan: tentukan tindakan yang diperlukan apabila diperoleh R_1min = 400 MΩ dan R_10min = 480 MΩ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji tan delta atau partial discharge tegangan tinggi stator.</p>
  <h4>Keterkaitan</h4><p>Mendukung kesiapan operasional komponen yang dibahas di Bab 3–6 dan dokumentasi audit di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji megger pada lilitan medan tanpa terlebih dahulu melepas sambungan papan elektronik AVR atau jembatan dioda/thyristor sehingga tegangan uji merusak semikonduktor.</p>
  </details>
  <details>
  <summary><h3>E. Matriks gejala-penyebab-tindakan cepat untuk operator pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis matriks gejala-penyebab-tindakan cepat untuk operator pembangkit pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kerangka keputusan operasional saat terjadi anomali tegangan, osilasi MVAR, atau kehilangan eksitasi.</p>
  <h4>Poin bahasan</h4><p>Osilasi lambat (hunting) mengarah ke gain AVR tinggi atau konflik droop; drift tegangan mengarah ke keausan sikat atau sensor PT; lonjakan tegangan mendadak memerlukan cek LOP/PT segera; kehilangan eksitasi (arus medan nol, Q sangat leading) menuntut tindakan darurat sesuai kurva rele 40 [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Hunting adalah osilasi tegangan dan daya reaktif secara periodik di sekitar setpoint akibat kurangnya peredaman loop kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi cepat: ΔQ ≈ (V_t / X_s) · ΔE_a · cos δ; perubahan ΔI_f besar dengan P tetap mengonfirmasi anomali berasal dari sisi eksitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 100 MVA tiba-tiba mengalami kenaikan daya reaktif dari +20 MVAR menjadi +55 MVAR disertai alarm LOP (PT fuse blown). Operator segera memverifikasi tegangan bus pada meter independen (normal 1,00 pu), mengonfirmasi perpindahan AVR ke mode MANUAL terkunci pada posisi aman, lalu menjadwalkan penggantian sekring PT. Latihan: bedakan tindakan awal bila yang terjadi adalah trip arus medan menuju 0 A (loss of excitation).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur operasi standar (SOP) spesifik pabrikan atau instruksi dispatcher jaringan.</p>
  <h4>Keterkaitan</h4><p>Merangkum tindakan cepat atas berbagai fenomena yang dibahas pada Bab 8, Bab 11, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menaikkan setpoint AVR secara manual saat unit sudah beroperasi di batas OEL tanpa memeriksa suhu lilitan rotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Perbandingan Tiga Topologi (DC1A vs AC1A vs ST1A)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif dan kualitatif tiga arsitektur eksitasi utama pada satu unit generator referensi guna memandu keputusan rekayasa.</p>
  <details>
  <summary><h3>A. Spesifikasi kasus referensi generator sinkron 100 MVA, 13,8 kV</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis spesifikasi kasus referensi generator sinkron 100 mva, 13,8 kv pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter mesin dan kebutuhan operasi seragam sebagai dasar perbandingan adil ketiga topologi.</p>
  <h4>Poin bahasan</h4><p>Unit referensi memiliki S_n = 100 MVA, V_LL = 13,8 kV, pf 0,85 lagging, X_d = 1,80 pu, X'_d = 0,25 pu, T'_do = 6,0 s, serta kebutuhan medan beban penuh V_f,rated = 250 V DC dan I_f,rated = 1.000 A DC [S2] [S5]. Ketiga kandidat dievaluasi: DC1A, AC1A (brushless), dan ST1A (static thyristor).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline perbandingan adalah sekumpulan parameter generator dan kriteria kinerja jaringan yang dijaga identik agar perbedaan hasil murni mencerminkan karakteristik topologi eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_n = S_n / (√3 · V_LL), P = S_n · pf, dan Q = S_n · √(1 − pf²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit 100 MVA, 13,8 kV, pf = 0,85 lagging: I_n = 4183.7 A, P = 85.0 MW, dan Q = 52.68 MVAR. Daya medan nominal sebesar 250 V × 1.000 A = 250 kW (0,25% dari rating MVA). Latihan: hitung arus medan minimum yang diperlukan apabila margin thermal forcing ditetapkan 1,6 pu selama 10 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan sistem penggerak mula (turbin uap/gas/air) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kerangka model IEEE 421.5 yang telah didefinisikan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan eksiter statis ber-ceiling 2,5 pu dengan eksiter brushless ber-ceiling 1,6 pu tanpa memperhitungkan perbedaan kemampuan daya forcing dan biaya trafo eksitasi.</p>
  </details>
  <details>
  <summary><h3>B. Analisis kinerja transien, ceiling voltage, dan excitation response ratio</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis analisis kinerja transien, ceiling voltage, dan excitation response ratio pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan respons tegangan dan ERR ketiga kandidat menggunakan perhitungan standar IEEE 421.1.</p>
  <h4>Poin bahasan</h4><p>DC1A mencapai V_ceil = 1,80 pu dalam T_r = 0,80 s (ERR = 1,00 s⁻¹); AC1A brushless mencapai V_ceil = 2,00 pu dalam T_r = 0,50 s (ERR = 2,00 s⁻¹); ST1A mencapai V_ceil = 2,50 pu dalam T_r = 0,05 s (ERR = 5,70 s⁻¹, kategori HIR) [S1]. Namun ST1A bergantung pada tegangan terminal saat gangguan dekat bus.</p>
  <h4>Definisi &amp; notasi</h4><p>Excitation Response Ratio (ERR) adalah indikator numerik kecepatan kenaikan tegangan medan eksiter dalam 0,5 detik pertama pasca-gangguan sesuai IEEE Std 421.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan ramp linear dari V_fl = 1,0 pu ke V_ceil dalam T_r: jika T_r ≥ 0,5 s, area A = 0,5·0,5·((V_ceil−1)·0,5/T_r); jika T_r ≤ 0,5 s, A = 0,5·T_r·(V_ceil−1) + (0,5−T_r)·(V_ceil−1). ERR = 8·A / V_fl (s⁻¹).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada basis V_fl = 1,00 pu: DC1A memberi A = 0,1250 pu·s sehingga ERR = 1,00 s⁻¹; AC1A memberi A = 0,2500 pu·s sehingga ERR = 2,00 s⁻¹; ST1A memberi A = 0,7125 pu·s sehingga ERR = 5,70 s⁻¹. Latihan: hitung ulang ERR ST1A bila V_ceil efektif turun menjadi 2,20 pu saat tegangan bus merosot 12%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjalankan simulasi domain waktu non-linear untuk osilasi antar-area sistem jaringan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus ceiling voltage dan ERR dari Bab 9 secara langsung pada studi kasus pembanding.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tegangan ceiling ST1A tetap konstan 2,50 pu ketika tegangan terminal turun menjadi 0,40 pu saat hubung singkat dekat generator; kenyataannya ceiling efektif jatuh menjadi 1,00 pu.</p>
  </details>
  <details>
  <summary><h3>C. Analisis keandalan, pemeliharaan, dan biaya siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis analisis keandalan, pemeliharaan, dan biaya siklus hidup pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off non-elektris seperti frekuensi perawatan mekanis, ketersediaan suku cadang, dan lingkungan instalasi.</p>
  <h4>Poin bahasan</h4><p>DC1A menuntut perawatan sikat dan komutator paling intensif. AC1A unggul di area berdebu, korosif, atau berbahaya karena bebas sikat dan percikan api. ST1A memiliki MTTR elektronik cepat dan poros pendek, tetapi tetap memerlukan pemeliharaan slip ring rotor utama [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Mean Time To Repair (MTTR) adalah waktu rata-rata memulihkan sistem dari gangguan kembali beroperasi normal. Total Cost of Ownership (TCO) mencakup CAPEX, rugi daya, OPEX, dan risiko downtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kualitatif rugi daya sistem eksitasi memperhitungkan efisiensi jembatan penyearah/eksiter serta konsumsi pendinginan kabinet atau ventilasi ruang sikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembangkit di lingkungan pantai dengan kadar garam tinggi, AC1A sering dipilih meskipun de-eksitasinya lebih lambat karena absennya slip ring mengurangi risiko arcing permukaan. Sebaliknya, pada unit besar 100 MVA terhubung jaringan lemah, ST1A diprioritaskan karena ERR 5,70 s⁻¹ dan kemudahan penggantian modul thyristor. Latihan: evaluasi trade-off penggantian DC1A lama menjadi AC1A vs ST1A dari sisi modifikasi pondasi poros.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan harga kontrak komersial vendor karena bergantung pada pasar dan kurs.</p>
  <h4>Keterkaitan</h4><p>Memperluas bahasan diagnostik Bab 17 ke perspektif manajemen aset jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Memilih topologi hanya berdasarkan harga beli kabinet awal tanpa menghitung biaya downtime pembersihan sikat atau panjang poros mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Dampak pada koordinasi proteksi (24, 40, 59) dan pembagian daya reaktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis dampak pada koordinasi proteksi (24, 40, 59) dan pembagian daya reaktif pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku setiap topologi terhadap risiko overvoltage, kehilangan eksitasi, dan ketidakstabilan paralel.</p>
  <h4>Poin bahasan</h4><p>Kecepatan ST1A menuntut penyetelan proteksi 59/24 yang presisi dan fungsi LOP wajib, namun kemampuan inverter modenya mempercepat de-eksitasi load rejection. AC1A memerlukan perhatian khusus pada proteksi dioda berputar dan RDM. Ketiganya wajib memakai droop RCC setara saat paralel [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>De-excitation capability adalah kemampuan sistem eksitasi menghilangkan energi magnetik tersimpan rotor (½ L_f I_f²) secara cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju penurunan arus medan: dI_f/dt = (V_f − R_f·I_f) / L_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ST1A menerapkan tegangan inverter negatif −400 V saat load rejection sementara R_f·I_f = 250 V, tegangan efektif peluruhan mencapai −650 V, jauh lebih cepat dibanding pelepasan pasif AC1A. Latihan: jelaskan mengapa proteksi 59G pada unit AC1A harus mempertimbangkan konstanta waktu eksiter.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci setelan kurva waktu-balik rele jarak atau diferensial stator (87G).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika pelepasan beban Bab 11 dan koordinasi proteksi Bab 15 dalam satu studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Memakai setelan waktu tunda rele overvoltage 59G tanpa memeriksa apakah eksiter ST1A sudah mengaktifkan inverter ceiling saat trip.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan topologi untuk proyek baru maupun retrofit (repowering)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis matriks pemilihan topologi untuk proyek baru maupun retrofit (repowering) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan rekomendasi pemilihan berbasis kriteria teknis, lingkungan, dan kendala modifikasi mekanis.</p>
  <h4>Poin bahasan</h4><p>Pilih ST1A untuk unit baru jaringan menuntut stabilitas transien tinggi (ERR tinggi, inverter ceiling); pilih AC1A untuk area korosif/berbahaya atau bebas sikat; pertimbangkan retrofit parsial AVR digital bila mesin eksiter DC1A lama masih sehat secara mekanis [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Retrofit eksitasi (repowering) adalah penggantian sebagian atau seluruh sistem eksitasi lama dengan AVR digital modern atau topologi statis/brushless tanpa mengganti generator utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan berbasis bobot kriteria: Skor = Σ w_i · S_i (transien, pemeliharaan, lingkungan, retrofit/ruang).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk unit 100 MVA jaringan lemah dengan bobot transien 40%, perawatan 25%, lingkungan 20%, dan retrofit/ruang 15% (skala 1–5): ST1A = 0,40(5)+0,25(3)+0,20(3)+0,15(4) = 3,95; AC1A = 0,40(3)+0,25(5)+0,20(5)+0,15(3) = 3,90; DC1A = 0,40(2)+0,25(2)+0,20(3)+0,15(4) = 2,50. Latihan: hitung ulang skor jika bobot lingkungan korosif dinaikkan menjadi 45%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembangkit listrik skala mikro atau alternator kendaraan bermotor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan keputusan praktis menuju daftar periksa spesifikasi pengadaan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengganti seluruh exciter AC1A yang masih sehat padahal masalah regulasi hanya berasal dari kartu AVR analog usang yang bisa diretrofit terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Perancangan, Audit Kepatuhan Spesifikasi (IEEE 421.4), dan Batas Cakupan Buku</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka pengadaan dan audit desain sistem eksitasi menurut IEEE Std 421.4, sekaligus menegaskan batas cakupan buku dan arah studi lanjutan.</p>
  <details>
  <summary><h3>A. Daftar periksa spesifikasi pengadaan sistem eksitasi (IEEE Std 421.4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis daftar periksa spesifikasi pengadaan sistem eksitasi (ieee std 421.4) pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar parameter wajib dalam dokumen permintaan penawaran (RFP) dan spesifikasi teknis sistem eksitasi.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi wajib memuat data nameplate lengkap generator, kebutuhan kinerja dinamis (ERR, ceiling voltage, durasi forcing minimal 10 s), redundansi AVR dual-channel, seluruh pembatas (OEL, UEL, V/Hz, SCL, LOP), serta model dinamis IEEE 421.5 tervalidasi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>IEEE Std 421.4 adalah panduan resmi penyusunan spesifikasi pengadaan sistem eksitasi untuk generator sinkron guna mencegah celah tanggung jawab antar-pihak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria kesiapan spesifikasi: seluruh batas operasi (rated, forcing 10 s, ceiling) dan antarmuka proteksi terdefinisi eksplisit dengan satuan jelas sebelum tender.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengadaan unit 100 MVA, RFP mencantumkan V_f,rated = 250 V, I_f,rated = 1.000 A, arus forcing minimal 1.600 A (1,6 pu) selama 10 detik tanpa overheating, serta akurasi regulasi tegangan tunak ≤ ±0,5%. Latihan: tambahkan dua item wajib pada RFP bila sistem yang dibeli bertopologi ST1A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul hukum komersial, penalti keterlambatan, atau skema pembiayaan proyek.</p>
  <h4>Keterkaitan</h4><p>Mensintesis kriteria desain dari Bab 2, Bab 9, Bab 12, dan Bab 16 menjadi satu daftar periksa pengadaan.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi umum seperti 'sistem eksitasi harus andal dan responsif' tanpa mencantumkan angka minimum ERR, durasi forcing, atau standar IEEE/IEC acuan.</p>
  </details>
  <details>
  <summary><h3>B. Alur kerja perancangan end-to-end dari kebutuhan beban hingga model tervalidasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis alur kerja perancangan end-to-end dari kebutuhan beban hingga model tervalidasi pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan tahapan rekayasa yang konsisten mulai dari studi sistem hingga serah terima komisioning.</p>
  <h4>Poin bahasan</h4><p>Tahapan mencakup: (1) definisi profil beban P-Q dan SCR jaringan; (2) seleksi topologi DC/AC1A/ST1A dan rating ceiling; (3) desain loop AVR, droop RCC, dan pembatas 24/40/59; (4) simulasi IEEE 421.5 awal; (5) uji FAT, komisioning IEEE 421.2, dan validasi model akhir [S1] [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur kerja end-to-end adalah rangkaian proses rekayasa berurutan dengan gerbang verifikasi (design gate) di setiap akhir tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kausal parameter: Kebutuhan Jaringan → (V_ceil, ERR, K_A, T_E) → Uji Lapangan (M_p, T_s) → Model Tervalidasi (E_RMS).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek pembangkit baru, tahap 4 mengungkap konstanta waktu penguat terlalu besar sehingga overshoot simulasi mencapai 18%. Penyetelan ulang lead-lag menurunkan overshoot menjadi 9% sebelum perangkat dikirim ke lapangan. Latihan: sebutkan dampak keterlambatan jika validasi koordinasi OEL-rele 40 baru dilakukan setelah unit tersinkron penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan konstruksi sipil atau pengkabelan MV/HV pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keseluruhan struktur Bab 1 hingga Bab 18 dalam satu peta jalan implementasi.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap simulasi dan koordinasi pembatas sebelum komisioning lapangan sehingga tim terpaksa menyetel gain secara trial-and-error pada unit nyata.</p>
  </details>
  <details>
  <summary><h3>C. Audit kepatuhan keselamatan, redundansi AVR, dan dokumentasi pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis audit kepatuhan keselamatan, redundansi avr, dan dokumentasi pabrik pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sistem eksitasi memenuhi standar keandalan operasional, proteksi personel, dan ketertelusuran dokumen.</p>
  <h4>Poin bahasan</h4><p>Audit memeriksa pemisahan catu daya dan sinyal Channel A/B untuk mencegah single-point failure, fungsi de-eksitasi darurat (field circuit breaker + discharge resistor), pelabelan bahaya tegangan DC/arc flash, prosedur LOTO, serta arsip gambar as-built dan parameter terkunci [S5] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Single-point failure adalah kegagalan satu komponen tunggal yang sanggup melumpuhkan kedua kanal AVR sekaligus dan memicu trip generator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keandalan dua kanal paralel independen: R_sistem = 1 − (1 − R_A)(1 − R_B).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu kanal AVR memiliki probabilitas kegagalan tahunan 0,02 (R = 0,98), konfigurasi dual-channel independen menghasilkan R_sistem = 1 − (0,02 × 0,02) = 0,9996. Bila kedua kanal memakai satu catu daya bersama yang juga berkeandalan 0,98, keandalan sistem turun kembali di bawah 0,98. Latihan: sebutkan tiga titik rawan single-point failure pada kabinet eksitasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit keselamatan kelistrikan arc flash lengkap sesuai IEEE 1584 / NFPA 70E.</p>
  <h4>Keterkaitan</h4><p>Memperkuat aspek keselamatan operasional dari Bab 17 dan prosedur komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua kartu AVR redundan tetapi menghubungkan keduanya ke satu sekring PT tanpa fungsi deteksi putus sinyal (LOP).</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus mini penutupan celah desain pada proyek retrofit eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis studi kasus mini penutupan celah desain pada proyek retrofit eksitasi pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan cara mengidentifikasi dan menutup temuan audit sebelum sistem eksitasi dinyatakan siap beroperasi.</p>
  <h4>Poin bahasan</h4><p>Temuan tipikal retrofit DC1A ke ST1A meliputi: (1) absennya rangkaian field flashing untuk black-start; (2) polaritas CT droop belum diverifikasi; (3) batas OEL disetel melebihi kemampuan thermal rotor akibat salah basis arus. Ketiganya wajib ditutup dan diuji ulang sebelum serah terima [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Punch list adalah daftar temuan penyimpangan teknis hasil audit komisioning yang wajib ditutup dan diverifikasi sebelum berita acara serah terima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus field flashing awal umumnya dirancang menghasilkan 10%–20% tegangan terminal nominal agar jembatan thyristor dapat mengambil alih sinkronisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit 13,8 kV yang membutuhkan I_f,nl = 285 A untuk 100% V_t tanpa beban, rangkaian field flashing dirancang memasok sekitar 30–57 A (10%–20%) dari baterai stasiun 125 V melalui dioda pemblokir agar arus tidak balik. Latihan: jelaskan fungsi dioda pemblokir pada rangkaian field flashing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ukuran bank baterai stasiun pembangkit secara keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Merangkum penerapan praktis dari Bab 6, Bab 8, Bab 12, dan Bab 16 pada kasus retrofit nyata.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani serah terima sistem eksitasi sebelum seluruh item punch list kategori kritis (field flashing, LOP, verifikasi droop) selesai diuji ulang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas cakupan buku dan jembatan ke buku pendamping</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis ringkasan batas cakupan buku dan jembatan ke buku pendamping pada sistem eksitasi dan regulasi tegangan generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan kembali lingkup utama Buku 10 serta memandu pembaca ke buku lanjutan di luar cakupan ini.</p>
  <h4>Poin bahasan</h4><p>Buku 10 mencakup DC exciter berkomutator, brushless exciter berjembatan dioda berputar, prinsip AVR, operasi manual vs otomatis, ceiling voltage, ERR, pembatas eksitasi, pemodelan IEEE 421.5, pengujian, dan diagnostik [S1] [S2]. Pembahasan mendalam PSS multi-band dilanjutkan di buku sistem tenaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan (scope boundary) adalah pernyataan eksplisit tentang topik yang dibahas secara mendalam dan topik yang sengaja dikeluarkan untuk menjaga konsistensi katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan kesinambungan: Buku Dasar Mesin Sinkron → Buku 10 (Eksitasi &amp; Regulasi Tegangan) → Buku Proteksi Generator / Kestabilan Sistem Tenaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur yang merancang sistem eksitasi unit PLTU 100 MVA memakai seluruh kerangka Bab 1–19 buku ini, tetapi untuk merancang regulator tegangan alternator 12 V / 100 A kendaraan bermotor ia harus merujuk katalog alternator kecil di luar Buku 10. Latihan: identifikasi satu topik proteksi yang disinggung koordinasinya di Buku 10 namun detail skemanya berada di buku proteksi generator.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas exciter di alternator kecil (belum dialokasikan — kandidat buku baru).</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 19 bab dan 98 subbab Blueprint Buku 10 serta menjaga konsistensi batas katalog.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode proteksi dan pemodelan IEEE 421.5 untuk unit pembangkit ratusan MVA langsung berlaku tanpa penyederhanaan pada alternator kecil otomotif.</p>
  </details>
</details>
