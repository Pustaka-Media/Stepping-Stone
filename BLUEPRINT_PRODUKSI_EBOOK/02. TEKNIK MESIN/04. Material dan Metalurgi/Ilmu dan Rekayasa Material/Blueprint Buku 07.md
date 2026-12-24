<h1>Patah, Lelah, dan Creep: Tiga Cara Material Menyerah</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 04. Material dan Metalurgi — Rumpun Ilmu dan Rekayasa Material — Blueprint Buku 07 (Slot #250).</p>
<p><strong>Tingkat Pembaca &amp; Cakupan:</strong> Mahasiswa sarjana/vokasi teknik mesin dan metalurgi, insinyur desain komponen, serta praktisi keandalan material. Berkas ini memuat cetak biru 18 bab (91 subbab) mencakup peta kegagalan material, patah ulet (dimple) versus patah getas transgranular (cleavage) dan intergranular, konsentrasi tegangan Inglis, teori energi Griffith serta modifikasi Irwin–Orowan, faktor intensitas tegangan K_I dan ketangguhan patah K_Ic, pemilihan material tahan patah dan prinsip leak-before-break, dasar kelelahan (kurva S–N, batas lelah baja vs non-ferro), inisiasi serta perambatan retak lelah (hukum Paris–Erdogan), faktor takik K_t/K_f dan sensitivitas takik q, tegangan rata-rata Goodman/Soderberg/Gerber, aturan Palmgren–Miner, kelelahan lingkungan/termal/fretting/kontak bergulir, creep tiga tahap, mekanisme mikro dislokasi/difusional/kavitasi batas butir, parameter Larson–Miller dan aturan Robinson, interaksi lelah–creep, studi kasus kegagalan lelah pada poros berputar dan pegas heliks, serta daftar periksa pra-desain mode kegagalan. Batas tegas: TIDAK membahas fraktografi/pembacaan permukaan patah mikroskopik (milik Buku 52, Material dan Metalurgi), tidak membahas prosedur uji lelah dan ketangguhan patah laboratorium (milik Buku 54, Material dan Metalurgi), dan tidak membahas teori kegagalan multiaxial untuk desain komponen (milik rumpun Kekuatan Material dan Teori Kegagalan).</p>

<h2>Daftar Bab Buku 07</h2>
<ol>
  <li>Bab 1: Peta Kegagalan Material: Patah, Lelah, dan Creep (6 subbab)</li>
  <li>Bab 2: Patah Ulet dan Patah Getas: Mekanisme Dimple versus Cleavage (5 subbab)</li>
  <li>Bab 3: Konsentrasi Tegangan dan Realitas Cacat Material (5 subbab)</li>
  <li>Bab 4: Teori Griffith dan Tegangan Kritis Pengantar (5 subbab)</li>
  <li>Bab 5: Faktor Intensitas Tegangan Pengantar dan Ketangguhan Patah (5 subbab)</li>
  <li>Bab 6: Pemilihan Material Tahan Patah dan Prinsip Leak-Before-Break (5 subbab)</li>
  <li>Bab 7: Dasar Kelelahan Material dan Spektrum Tegangan Siklik (5 subbab)</li>
  <li>Bab 8: Inisiasi dan Perambatan Retak Lelah (5 subbab)</li>
  <li>Bab 9: Konsentrasi Tegangan, Faktor Takik, dan Sensitivitas Takik (5 subbab)</li>
  <li>Bab 10: Tegangan Rata-rata, Kerusakan Kumulatif, dan Beban Bervariasi (5 subbab)</li>
  <li>Bab 11: Kelelahan Lingkungan, Termal, dan Fretting (5 subbab)</li>
  <li>Bab 12: Creep pada Temperatur Tinggi: Tiga Tahap Deformasi Lambat (5 subbab)</li>
  <li>Bab 13: Mekanisme Mikro Deformasi Creep dan Kavitasi Batas Butir (5 subbab)</li>
  <li>Bab 14: Ekstrapolasi Data Creep dan Parameter Larson–Miller (5 subbab)</li>
  <li>Bab 15: Interaksi Lelah–Creep dan Seleksi Material Suhu Tinggi (5 subbab)</li>
  <li>Bab 16: Studi Kasus Kegagalan Kelelahan pada Poros Berputar (5 subbab)</li>
  <li>Bab 17: Studi Kasus Kegagalan Kelelahan pada Pegas Heliks (5 subbab)</li>
  <li>Bab 18: Pentingnya Memahami Mode Kegagalan Sebelum Merancang (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Kegagalan Material: Patah, Lelah, dan Creep</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan tiga mekanisme utama kegagalan material dalam layanan teknik, kriteria pembeda berbasis waktu-beban-temperatur, serta batas cakupan Buku 07 terhadap buku uji laboratorium dan teori desain komponen.</p>
  <details>
  <summary><h3>A. Tiga mode utama material menyerah dalam layanan</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi patah statik, kelelahan siklik, dan creep temperatur tinggi sebagai fondasi pembacaan kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme patah statik, kelelahan siklik, dan creep berdasarkan profil beban, temperatur homolog, dan skala waktu menuju kegagalan.</p>
  <h4>Poin bahasan</h4><p>Patah (fracture) terjadi akibat beban statik atau impak hingga melampaui kapasitas kohesi atau ketangguhan retak; kelelahan (fatigue) dipicu tegangan siklik jauh di bawah tegangan luluh; creep adalah deformasi plastis lambat bergantung waktu pada temperatur homolog T/Tm ≥ 0,4. Penjelasan dikaitkan dengan pemilihan parameter evaluasi yang tepat pada struktur nyata (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>T_m adalah temperatur leleh absolut (K); T_h = T/T_m adalah temperatur homolog tak berdimensi; σ adalah tegangan nominal (MPa); N adalah jumlah siklus beban; t_r adalah waktu hingga pecah (jam atau detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung temperatur homolog T_h = (T_C + 273,15) / (T_m,C + 273,15). 2. Periksa sifat beban: monotonik tunggal (patah), siklik berulang (lelah), atau konstan jangka panjang (creep). 3. Tetapkan mode dominan atau kombinasi (misalnya lelah–creep pada sudu turbin gas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja karbon (T_m ≈ 1.810 K) beroperasi pada 520 °C (793,15 K) di pembangkit listrik memiliki T_h = 793,15 / 1.810 = 0,438 ≥ 0,4 sehingga rentan mengalami creep. Latihan: Hitung temperatur homolog komponen paduan aluminium (T_m = 933 K) yang bekerja pada 180 °C dan tentukan apakah creep wajib diperhitungkan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menyajikan peta konseptual lintas mode; rincian pembacaan permukaan patah mikroskopik (fraktografi SEM) diserahkan ke Buku 52 (Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju Subbab 1B–1F serta fondasi keseluruhan Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen selalu gagal hanya saat tegangan kerja melampaui kekuatan tarik statik σ_TS, padahal kelelahan dan creep bekerja jauh di bawah batas luluh.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan skala waktu, beban, dan tanda peringatan</h3></summary>
  <p><strong>Catatan:</strong> Kontras karakteristik deformasi makroskopik serta jendela inspeksi sebelum kegagalan total terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku peringatan dini, laju perambatan kerusakan, dan peluang deteksi inspeksi berkala pada patah getas, patah ulet, lelah, dan creep.</p>
  <h4>Poin bahasan</h4><p>Patah getas berlangsung hampir seketika tanpa deformasi plastis berarti sehingga minim peringatan dini. Patah ulet didahului pengecilan penampang (necking) dan perpanjangan besar. Kelelahan tumbuh bertahap dalam ribuan hingga jutaan siklus sebelum patah akhir yang mendadak. Creep menunjukkan pemanjangan terukur selama berbulan-bulan hingga bertahun-tahun sebelum memasuki tahap tersier (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pertumbuhan retak per siklus da/dN (m/siklus); regangan creep ε_c (%); umur sisa terdeteksi Δt_inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi panjang retak awal terdeteksi a_0 dari inspeksi tak merusak (NDT) dan panjang retak kritis a_c. 2. Evaluasi margin umur ΔN atau Δt berdasarkan mekanisme dominan. 3. Tentukan interval inspeksi dengan faktor keamanan konservatif (&lt; 50% umur perambatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balok baja yang retak karena beban siklik dapat diinspeksi dengan uji ultrasonik ketika panjang retaknya 3 mm sebelum mencapai panjang kritis 18 mm, memberikan jendela pemantauan yang nyata. Latihan: Susun perbandingan empat kolom (deformasi makro, skala waktu, risiko katastropik, potensi deteksi dini) untuk keempat mode kegagalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengoperasian peralatan NDT seperti ultrasonik atau penetran cair secara teknis laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A dan menjadi jembatan ke klasifikasi patah ulet–getas pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tidak adanya deformasi plastis makroskopik pada komponen gagal lelah dengan bukti bahwa material tersebut bersifat getas secara intrinsik.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh temperatur dan laju regangan terhadap transisi mode</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana lingkungan operasi menggeser perilaku material dari ulet ke getas atau dari luluh ke creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran mode kegagalan akibat perubahan temperatur operasi dan laju regangan berdasarkan dinamika gerak dislokasi.</p>
  <h4>Poin bahasan</h4><p>Pada temperatur rendah atau laju regangan tinggi, tegangan luluh meningkat melampaui tegangan belah (cleavage) sehingga material BCC seperti baja karbon beralih dari patah ulet menjadi patah getas. Sebaliknya, pada temperatur tinggi dan laju regangan rendah, difusi atomik mengaktifkan panjat dislokasi (climb) yang memicu deformasi creep (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Temperatur transisi ulet–getas (DBTT); laju regangan ε̇ (s⁻¹); energi aktivasi difusi Q_d (kJ/mol).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan T_operasi terhadap DBTT material struktur BCC. 2. Hitung T_h = T_operasi / T_m. 3. Klasifikasikan rezim: T &lt; DBTT (waspada getas), DBTT &lt; T &lt; 0,4 T_m (dominan luluh/lelah), T ≥ 0,4 T_m (waspada creep).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja lambung kapal yang ulet pada 25 °C dapat mengalami patah belah getas pada −15 °C bila DBTT-nya berada di 0 °C dan terkena beban impak gelombang. Latihan: Klasifikasikan rezim kegagalan dominan untuk baja feritik (DBTT = −10 °C, T_m = 1.780 K) pada layanan −30 °C, 80 °C, dan 550 °C.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran energi serap Charpy dan kurva DBTT rinci telah dibahas pada Buku 06 (Kekerasan dan Impak); di sini hanya dirujuk sebagai batas rezim.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 06 dengan Bab 2 (cleavage vs dimple) dan Bab 12 (creep).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan struktur FCC seperti aluminium murni dan baja tahan karat austenitik memiliki transisi ulet–getas tajam seperti baja BCC.</p>
  </details>
  <details>
  <summary><h3>D. Peran struktur kristal dan cacat mikro terhadap inisiasi kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Kaitan antara bidang belah, batas butir, inklusi, dan pori terhadap titik mula kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis cacat mikrostruktur dan orientasi kristal yang berperan sebagai situs inisiasi pada patah, lelah, dan creep.</p>
  <h4>Poin bahasan</h4><p>Patah belah mengikuti bidang kristalografi berkerapatan atom tinggi tertentu seperti {100} pada BCC. Patah ulet berawal dari nukleasi rongga mikro (microvoid) di sekitar partikel inklusi atau presipitat fase kedua. Kelelahan hampir selalu berawal di permukaan luar akibat ekstrusi–intrusi pita slip atau takik geometris. Creep memicu kavitasi batas butir melalui difusi kekosongan (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang belah {hkl}; inklusi non-logam; ekstrusi–intrusi (persistent slip bands/PSB); rongga batas butir (grain boundary cavitation).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri lokasi stres tertinggi (permukaan, perubahan penampang, atau antarmuka inklusi). 2. Cocokkan struktur kristal (BCC, FCC, HCP) dengan mekanisme slip atau belah dominan. 3. Prioritaskan pengurangan cacat paling kritis melalui kontrol proses manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inklusi sulfida (MnS) memanjang pada baja canai panas dapat menurunkan ketangguhan arah ketebalan (through-thickness) karena menjadi titik awal nukleasi rongga. Latihan: Jelaskan perbedaan lokasi nukleasi awal antara kegagalan lelah pada poros halus dan kegagalan creep pada pipa ketel uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik metalografi kuantitatif atau etsa kimia; fokus pada mekanisme fisika material.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 2 (mekanisme belah dan dimple), Bab 8 (inisiasi retak lelah), dan Bab 13 (kavitasi creep).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa material polikristalin homogen tanpa cacat makro tidak memiliki risiko inisiasi retak di bawah beban operasional.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 07 dan sinergi dengan buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Posisi Buku 07 dalam rumpun Ilmu dan Rekayasa Material agar tidak tumpang tindih dengan buku lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan batas materi Buku 07 terhadap Buku 05, Buku 06, Buku 52, Buku 54, dan rumpun Kekuatan Material.</p>
  <h4>Poin bahasan</h4><p>Buku 07 memusatkan perhatian pada mekanisme fisis kegagalan material (patah, lelah, creep) beserta model analitis pengantar dan studi kasus poros serta pegas. Pengujian tarik dasar milik Buku 05; kekerasan dan impak milik Buku 06; fraktografi SEM milik Buku 52; uji lelah dan ketangguhan patah laboratorium milik Buku 54; teori kegagalan multiaxial desain komponen (von Mises, Tresca) milik rumpun Kekuatan Material (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraktografi makro/mikro; mekanika retak elastis linear (LEFM) pengantar; batas cakupan antar-buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan pertanyaan rekayasa: &#x27;mengapa material menyerah secara fisis?&#x27; (Buku 07), &#x27;bagaimana membaca jejak retak di SEM?&#x27; (Buku 52), &#x27;bagaimana menjalankan ASTM E399/E466?&#x27; (Buku 54), atau &#x27;bagaimana memilih faktor keamanan multiaxial?&#x27; (Kekuatan Material). 2. Rujuk buku pasangan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika insinyur menelaah poros yang putus setelah 2 juta siklus, Buku 07 menjelaskan kurva S–N dan faktor takik, sedangkan analisis pola striasi di bawah mikroskop elektron dirujuk ke Buku 52. Latihan: Petakan empat pertanyaan teknis sebuah kasus patah pegas ke buku yang tepat dalam seri Teknik Mesin.</p>
  <h4>Batas Cakupan</h4><p>Menetapkan garis pemisah ketat agar seluruh 18 bab tetap fokus pada mekanisme kegagalan dan model pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyinkronkan Buku 05, 06, 52, 54, dan cabang Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rincian kalibrasi mesin uji servo-hidrolik atau prosedur lengkap pembuatan spesimen CT ke dalam Buku 07.</p>
  </details>
  <details>
  <summary><h3>F. Sejarah singkat kegagalan terkenal sebagai pelajaran rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana tragedi kapal Liberty, pesawat Comet, dan kegagalan poros kereta api membentuk ilmu mekanika retak dan kelelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kasus historis kegagalan struktur dengan kelahiran disiplin patah getas, kelelahan, dan toleransi kerusakan modern.</p>
  <h4>Poin bahasan</h4><p>Patah belah poros kereta api abad ke-19 mendorong August Wöhler merumuskan kurva S–N (Callister &amp; Rethwisch, 2018, §8.9). Patah getas kapal Liberty Perang Dunia II membuktikan bahaya DBTT dan konsentrasi tegangan sudut tajam pada palka las. Kecelakaan pesawat de Havilland Comet (1954) mengungkap kelelahan termomekanik dari sudut jendela persegi yang memicu adopsi filosofi fail-safe dan damage tolerance (rujukan utama: Callister &amp; Rethwisch (2018, §8.1–§8.2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-safe design; damage-tolerant design; kurva Wöhler (S–N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi cacat pemicu historis (takik tajam, suhu rendah, tekanan kabin siklik). 2. Hubungkan dengan mekanisme kegagalan fisis yang gagal diantisipasi. 3. Tarik prinsip desain preventif (radius fillet memadai, material DBTT rendah, jadwal inspeksi NDT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian jendela kabin persegi beradius kecil menjadi bentuk oval beradius besar secara drastis menekan faktor konsentrasi tegangan puncak dan memperpanjang umur lelah badan pesawat. Latihan: Analisis satu pelajaran utama dari patah getas kapal Liberty terkait pemilihan baja las dan geometri sudut palka.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai konteks historis rekayasa ringkas, bukan catatan investigasi forensik penerbangan atau perkapalan lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memotivasi analisis mekanisme patah pada Bab 2–6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kegagalan historis semata-mata disebabkan oleh kesalahan operator tanpa menelaah kekurangan pemahaman mekanika material pada zamannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Patah Ulet dan Patah Getas: Mekanisme Dimple versus Cleavage</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara fisis perbedaan mendasar antara patah ulet (koalesensi rongga mikro) dan patah getas (belah bidang kristal dan patah intergranular) tanpa mengambil alih teknik pembacaan SEM milik Buku 52.</p>
  <details>
  <summary><h3>A. Patah ulet: urutan cup-and-cone dan koalesensi rongga mikro</h3></summary>
  <p><strong>Catatan:</strong> Tahapan plastisitas terlokalisasi dari necking hingga pemisahan akhir geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tahapan berurutan patah ulet pada batang tarik dan menjelaskan mekanisme nukleasi, pertumbuhan, serta koalesensi rongga mikro (dimple).</p>
  <h4>Poin bahasan</h4><p>Patah ulet dimulai dari pengecilan penampang lokal (necking) akibat ketidakstabilan plastis, diikuti pembentukan rongga mikro di pusat penampang tempat tegangan hidrostatik tiga sumbu paling tinggi. Rongga tumbuh dan menyatu menjadi retak pusat datar, lalu berakhir dengan pemisahan geser sepanjang bidang sekitar 45° membentuk bibir geser (shear lip) khas cup-and-cone (Callister &amp; Rethwisch, 2018, §8.2) (rujukan utama: Callister &amp; Rethwisch (2018, §8.2–§8.4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan hidrostatik σ_h = (σ_1 + σ_2 + σ_3)/3; pengurangan luas penampang RA (%); dimple (cekungan mikroskopis).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung pengurangan luas RA = [(A_0 − A_f) / A_0] × 100%. 2. Identifikasi daerah tengah berserat (fibrous zone) yang didominasi rongga ekuaksial akibat tegangan tarik. 3. Identifikasi bibir geser 45° tempat tegangan geser maksimum memicu dimple memanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesimen baja lunak berdiameter awal d_0 = 12,8 mm mengecil hingga d_f = 7,4 mm saat putus, menghasilkan A_0 = 128,68 mm², A_f = 43,01 mm², dan RA = 66,6%, mengonfirmasi perilaku sangat ulet. Latihan: Hitung nilai RA jika d_0 = 10,0 mm dan d_f = 6,5 mm, lalu klasifikasikan sifat patahnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemotretan SEM atau identifikasi inklusi kimia pada dimple; topik tersebut dibahas pada Buku 52.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1 dan dikontraskan langsung dengan mekanisme belah pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk cup-and-cone terjadi pada baja berkeuletan rendah atau komponen yang mengalami tegangan lentur murni.</p>
  </details>
  <details>
  <summary><h3>B. Patah getas transgranular (cleavage) dan bidang belah kristal</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan ikatan atom cepat sepanjang bidang kristalografi berenergi permukaan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme perambatan retak belah transgranular serta peran bidang kristalografi pada logam BCC dan HCP.</p>
  <h4>Poin bahasan</h4><p>Patah belah (cleavage) terjadi ketika tegangan tarik normal pada bidang kristalografi tertentu melampaui kekuatan kohesif antar-bidang sebelum gerak dislokasi menghasilkan luluh berarti. Retak merambat menembus butir kristal (transgranular) pada kecepatan mendekati kecepatan suara di dalam padatan, membentuk bidang-bidang datar mengilap yang melompat pada batas butir dengan orientasi berbeda (Callister &amp; Rethwisch, 2018, §8.3) (rujukan utama: Callister &amp; Rethwisch (2018, §8.2–§8.4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang belah (cleavage plane), misalnya {100} pada besi-α BCC dan {0001} pada logam HCP tertentu; energi permukaan spesifik γ_s (J/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi tegangan normal σ_n = σ cos²(φ) pada bidang belah berorientasi sudut φ terhadap sumbu tarik. 2. Bandingkan σ_n terhadap kekuatan belah teoretis dan batas luluh. 3. Jika retak melewati batas butir miring atau terpilin, arah bidang belah berubah menghasilkan langkah belah (step).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal tunggal BCC dengan gaya tarik tegak lurus bidang {100} (φ = 0°), seluruh tegangan normal σ bekerja langsung memisahkan ikatan atom bidang tersebut sehingga memicu belah paling mudah. Latihan: Hitung fraksi tegangan normal σ_n/σ pada bidang belah yang membentuk sudut φ = 35° terhadap arah beban tarik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode klasifikasi pola river markings melalui mikroskop elektron (milik Buku 52).</p>
  <h4>Keterkaitan</h4><p>Kontras mekanisme dengan Subbab 2A dan menjadi dasar fisik penurunan tegangan Griffith pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua patah yang tampak datar dari mata telanjang sebagai patah belah getas, padahal kelelahan juga menghasilkan zona datar halus.</p>
  </details>
  <details>
  <summary><h3>C. Patah intergranular dan pelemahan batas butir</h3></summary>
  <p><strong>Catatan:</strong> Mengapa retak kadang memilih menyusuri batas butir ketimbang menembus bagian dalam kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi metalurgi dan lingkungan yang mendorong perambatan retak intergranular dibanding transgranular.</p>
  <h4>Poin bahasan</h4><p>Ketika energi kohesi batas butir lebih rendah daripada kekuatan interior butir, retak merambat sepanjang antarmuka antar-butir (intergranular). Penyebab umumnya meliputi segregasi pengotor (fosfor, belerang, timah) penyebab kerapuhan temper, presipitasi karbida rapuh pada batas butir baja tahan karat tersensitisasi, korosi retak tegang (SCC), serta kavitasi akibat creep pada temperatur tinggi (rujukan utama: Callister &amp; Rethwisch (2018, §8.2–§8.4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kohesi batas butir γ_gb; sensitisasi (pengendapan karbida Cr_23C_6); kerapuhan temper (temper embrittlement).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah riwayat perlakuan panas atau lingkungan berada pada rentang sensitisasi atau segregasi pengotor (mis. 350–550 °C untuk baja paduan tertentu). 2. Bandingkan energi batas butir terhadap energi permukaan belah. 3. Identifikasi langkah mitigasi seperti pendinginan cepat, kadar P/S ultra-rendah, atau penstabil Nb/Ti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanasan baja tahan karat austenitik 304 pada kisaran 500–800 °C mengendapkan Cr_23C_6 di batas butir sehingga menipiskan krom lokal dan membuka jalur retak intergranular pada media korosif. Latihan: Jelaskan mengapa baja tahan karat tipe 304L lebih tahan terhadap sensitisasi dibanding tipe 304 standar.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme elektrokimia korosi mendalam dibahas di buku korosi khusus; di sini dibahas sebatas perannya sebagai jalur patah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi jalur retak bersama Subbab 2B dan terhubung ke kavitasi batas butir creep (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas butir selalu memperkuat material pada segala kondisi; pada temperatur tinggi dan segregasi kimia, batas butir justru menjadi jalur lemah.</p>
  </details>
  <details>
  <summary><h3>D. Kuantifikasi keuletan dan energi serap sebelum patah</h3></summary>
  <p><strong>Catatan:</strong> Hubungan luas di bawah kurva tegangan–regangan dengan kemampuan menahan beban kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapasitas penyerapan energi antara material ulet dan getas menggunakan ketangguhan regangan (luas kurva σ–ε).</p>
  <h4>Poin bahasan</h4><p>Ketangguhan statik (modulus of toughness) didefinisikan sebagai total energi per satuan volume yang diserap material hingga patah. Material ulet berelongasi besar dapat menyerap energi jauh lebih tinggi dibanding material berkekuatan tinggi namun getas, karena deformasi plastis disipasi energi berlangsung sepanjang perambatan regangan (rujukan utama: Callister &amp; Rethwisch (2018, §8.2–§8.4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus ketangguhan U_t (MJ/m³ atau J/m³); regangan patah ε_f; tegangan luluh σ_y dan tegangan tarik σ_TS (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk pendekatan ulet sederhana, hitung U_t ≈ [(σ_y + σ_TS) / 2] × ε_f. 2. Untuk perilaku getas elastis linear, hitung U_t ≈ 0,5 × σ_TS × ε_f. 3. Pastikan ε_f dinyatakan sebagai regangan tak berdimensi (bukan persen).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja ulet dengan σ_y = 250 MPa, σ_TS = 420 MPa, dan ε_f = 0,25 menyerap U_t ≈ [(250+420)/2] × 0,25 = 83,75 MJ/m³, sedangkan keramik getas σ_TS = 350 MPa dengan ε_f = 0,002 hanya menyerap 0,35 MJ/m³. Latihan: Hitung perkiraan U_t untuk paduan aluminium dengan σ_y = 275 MPa, σ_TS = 310 MPa, dan ε_f = 0,12.</p>
  <h4>Batas Cakupan</h4><p>Nilai U_t dari uji tarik kuasi-statik tidak menggantikan K_Ic pada komponen yang sudah memiliki retak awal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 05 (kurva tegangan–regangan) menuju Bab 4 (energi permukaan Griffith).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekuatan tarik tinggi (σ_TS besar) dengan ketangguhan patah tinggi tanpa memeriksa nilai regangan patah ε_f.</p>
  </details>
  <details>
  <summary><h3>E. Kompetisi luluh versus belah: kriteria kualitatif kegetasan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa geometri ber-takik mampu membuat logam ulet patah seperti kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek konstrain plastis (triaksialitas tegangan) terhadap pergeseran dari luluh geser menjadi patah belah.</p>
  <h4>Poin bahasan</h4><p>Luluh plastis dikendalikan oleh tegangan geser maksimum (selisih tegangan utama), sedangkan patah belah dikendalikan oleh tegangan tarik utama maksimum (σ_1). Adanya takik tajam dan pelat tebal menimbulkan keadaan tegangan triaksial yang menahan kontraksi lateral sehingga menaikkan σ_1/σ_y sampai sekitar 2,5–3 kali; kondisi ini mempermudah tercapainya tegangan belah sebelum luluh meluas (rujukan utama: Callister &amp; Rethwisch (2018, §8.2–§8.4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio triaksialitas tegangan η = σ_h / σ_eq; faktor konstrain plastis K_p; tegangan luluh efektif terkonstrain.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah komponen berupa pelat tipis (plane stress, σ_3 ≈ 0) atau pelat tebal bertakik (plane strain, ε_3 ≈ 0). 2. Periksa rasio tegangan utama σ_1 terhadap σ_y. 3. Jika konstrain menaikkan σ_1 melebihi tegangan belah kritis σ_c sebelum geser menyeluruh, patah getas menang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja tebal 40 mm dengan takik tajam memiliki konstrain arah tebal yang tinggi sehingga jauh lebih rentan mengalami patah getas dibanding pelat baja identik setebal 2 mm. Latihan: Jelaskan mengapa pelat tipis pada komponen yang sama cenderung menunjukkan bibir geser lebih dominan dibanding inti datar pelat tebal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan plastisitas slip-line field maupun kriteria von Mises multiaxial (milik rumpun Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman efek ketebalan spesimen pada Bab 5 (plane stress vs plane strain).</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan ketebalan pelat hanya menambah luas penampang beban tanpa mengubah keadaan tegangan triaksial di ujung retak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konsentrasi Tegangan dan Realitas Cacat Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjawab paradoks terbesar mekanika material: mengapa kekuatan nyata logam dan keramik jauh lebih rendah daripada kekuatan teoretis ikatan atomnya.</p>
  <details>
  <summary><h3>A. Kekuatan teoretis ikatan atom versus kekuatan nyata</h3></summary>
  <p><strong>Catatan:</strong> Kesenjangan dua hingga tiga orde besaran antara prediksi kisi sempurna dan uji laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kekuatan tarik teoretis padatan kristal dan menjelaskan peran cacat dalam menurunkan kekuatan aktual.</p>
  <h4>Poin bahasan</h4><p>Model ikatan atom sinusoidal memprediksi kekuatan kohesif teoretis berkisar E/10 hingga E/5 (Callister &amp; Rethwisch, 2018, §8.5). Pada praktiknya, logam gagal pada tegangan luluh E/1.000 hingga E/100 akibat dislokasi, sedangkan kaca dan keramik pecah jauh di bawah kekuatan teoretis akibat retak mikro permukaan yang memusatkan tegangan (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan kohesif teoretis σ_th (GPa); modulus elastisitas E (GPa); energi permukaan γ_s (J/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan taksiran klasik σ_th ≈ E / 10 untuk orde besaran. 2. Bandingkan nilai σ_th dengan kekuatan tarik aktual σ_TS dari data material. 3. Hitung rasio penguatan yang hilang σ_th / σ_TS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk baja dengan E = 207 GPa, σ_th ≈ 20,7 GPa, namun baja karbon struktural memiliki σ_TS ≈ 0,45 GPa (sekitar 46 kali lebih rendah). Latihan: Bandingkan taksiran σ_th kaca silika (E = 69 GPa) terhadap kekuatan lentur aktualnya sebesar 70 MPa.</p>
  <h4>Batas Cakupan</h4><p>Model sinusoidal digunakan sebatas estimasi orde besaran; tidak menggantikan simulasi dinamika molekuler atau DFT.</p>
  <h4>Keterkaitan</h4><p>Membuka penjelasan kuantitatif konsentrasi tegangan eliptis pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cacat permukaan dapat diabaikan pada keramik getas selama tegangan nominal tampak kecil.</p>
  </details>
  <details>
  <summary><h3>B. Model lubang eliptis Inglis dan faktor konsentrasi tegangan</h3></summary>
  <p><strong>Catatan:</strong> Amplifikasi tegangan tajam di ujung retak mikro yang menyerupai elips pipih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan maksimum di ujung retak eliptis dan faktor konsentrasi tegangan K_t menggunakan persamaan Inglis.</p>
  <h4>Poin bahasan</h4><p>Charles Inglis menunjukkan bahwa lubang eliptis dengan setengah panjang retak a dan jari-jari kelengkungan ujung ρ_t memperbesar tegangan nominal σ_0 secara drastis. Untuk cacat panjang yang sangat tajam (a ≫ ρ_t), tegangan lokal dapat mencapai ratusan kali tegangan rata-rata yang diberikan pada komponen (Callister &amp; Rethwisch, 2018, §8.5) (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan nominal σ_0 (MPa); tegangan puncak ujung retak σ_m (MPa); setengah panjang retak dalam a (m) atau panjang retak tepi a (m); jari-jari ujung retak ρ_t (m); faktor konsentrasi tegangan K_t = σ_m / σ_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan a dan ρ_t identik. 2. Untuk elips tajam, hitung K_t ≈ 2 √(a / ρ_t). 3. Hitung tegangan ujung σ_m = K_t · σ_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat dengan retak tepi a = 2,5 mm dan ujung ρ_t = 2,5 μm di bawah σ_0 = 45 MPa memiliki √(a/ρ_t) = √1.000 ≈ 31,62, sehingga K_t ≈ 63,25 dan σ_m ≈ 2.846,0 MPa. Latihan: Hitung σ_m jika ρ_t diperbesar menjadi 25 μm (tumpul 10 kali) dengan σ_0 dan a tetap.</p>
  <h4>Batas Cakupan</h4><p>Solusi Inglis mengasumsikan material elastis linear sempurna tanpa luluh plastis di ujung retak.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi teori energi Griffith pada Bab 4 dan pembahasan takik lelah pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang total retak dalam (2a) ke tempat variabel setengah panjang a sehingga K_t berlebih sebesar √2.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh bentuk lubang: lingkaran, elips tumpul, dan retak tajam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa memperbesar jari-jari fillet adalah langkah desain paling hemat biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan faktor konsentrasi tegangan K_t pada lubang lingkaran dan elips dengan rasio aspek berbeda.</p>
  <h4>Poin bahasan</h4><p>Lubang lingkaran sempurna (a = ρ_t) pada pelat lebar memiliki K_t ≈ 3,0 secara teoretis. Ketika sumbu panjang lubang sejajar arah beban tarik (a &lt; b), konsentrasi tegangan menurun. Sebaliknya, ketika sumbu panjang tegak lurus arah beban (a &gt; b), K_t meningkat tajam sehingga berisiko memicu retak (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk umum elips K_t = 1 + 2(a/b) dengan a setengah sumbu tegak lurus beban dan b setengah sumbu sejajar beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan orientasi beban terhadap geometri cacat. 2. Identifikasi dimensi a (tegak lurus beban) dan b (sejajar beban). 3. Hitung K_t = 1 + 2(a/b) dan bandingkan terhadap kasus lubang bulat K_t = 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah rongga elips berasio a/b = 4 (tegak lurus tarik) menghasilkan K_t = 1 + 2(4) = 9,0, sedangkan jika berorientasi sejajar tarik (a/b = 0,25), K_t turun menjadi 1,5. Latihan: Tentukan K_t untuk lubang lonjong dengan lebar tegak lurus beban 2a = 12 mm dan tinggi sejajar beban 2b = 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku untuk pelat tak hingga; untuk pelat berlebar hingga diperlukan koreksi geometri lebar (w).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3B dan mendukung keputusan perancangan radius fillet poros pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi retak terhadap arah tegangan utama sehingga memperlakukan semua cacat sama berbahayanya.</p>
  </details>
  <details>
  <summary><h3>D. Penumpulan ujung retak akibat deformasi plastis pada logam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa logam jauh lebih pemaaf terhadap retak tajam dibanding kaca dan keramik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana zona plastis di ujung retak mendistribusikan ulang tegangan puncak sehingga mencegah keruntuhan seketika.</p>
  <h4>Poin bahasan</h4><p>Di dalam logam ulet, begitu tegangan puncak Inglis mencapai σ_y, area kecil di ujung retak langsung meluluh membentuk zona plastis. Pelelehan ini memperbesar jari-jari kelengkungan ujung retak (crack-tip blunting) dan membatasi tegangan maksimum, sekaligus menyerap energi mekanis sehingga menurunkan kerentanan terhadap patah getas (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari zona plastis pengantar r_p ≈ (1 / 2π) (K_I / σ_y)² (plane stress); efek blunting.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan σ_m elastis dengan tegangan luluh σ_y. 2. Bila σ_m &gt; σ_y, redistribusi plastis pasti terjadi. 3. Perkirakan orde ukuran zona plastis dengan r_p untuk menilai apakah skala plastisitas masih kecil (small-scale yielding).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baja dengan K_I = 40 MPa√m dan σ_y = 400 MPa, taksiran jari-jari zona plastis plane stress adalah r_p ≈ (1/2π)(40/400)² = 1,59 mm. Latihan: Hitung r_p untuk paduan berkekuatan tinggi dengan σ_y = 1.200 MPa pada K_I yang sama, lalu simpulkan material mana yang lebih getas.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan plastisitas skala kecil tidak berlaku jika zona plastis hampir menyamai lebar ligamen sisa.</p>
  <h4>Keterkaitan</h4><p>Menjembatani model elastis Inglis ke koreksi plastis Irwin–Orowan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai tegangan puncak tak terhingga dari model elastis linear benar-benar terjadi secara fisis pada ujung retak logam.</p>
  </details>
  <details>
  <summary><h3>E. Sumber cacat nyata: porositas, retak las, goresan permesinan</h3></summary>
  <p><strong>Catatan:</strong> Inventarisasi cacat yang paling sering mengawali kegagalan komponen teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan cacat manufaktur yang bertindak sebagai pemusat tegangan pada komponen cor, las, dan hasil permesinan.</p>
  <h4>Poin bahasan</h4><p>Komponen hasil pengecoran rentan memiliki porositas penyusutan dan rongga gas. Sambungan las dapat menyimpan kurang fusi (lack of fusion), inklusi terak, undercut, dan retak panas. Proses bubut atau gerinda berkecepatan tinggi meninggalkan alur kekasaran permukaan serta tegangan sisa tarik yang mempercepat inisiasi retak lelah (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Undercut las; porositas; kekasaran permukaan R_a (μm); tegangan sisa tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi metode manufaktur utama komponen. 2. Petakan cacat khas berpotensi bertindak sebagai a_0. 3. Tetapkan inspeksi atau finishing yang menurunkan ukuran cacat permukaan (mis. penggerindaan halus atau shot peening).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghilangkan undercut sedalam 0,8 mm pada kaki lasan dengan penggerindaan rata menggeser K_t kaki las dari sekitar 3,2 mendekati 1,4 sehingga umur lelah naik berlipat ganda. Latihan: Bandingkan risiko cacat porositas interior versus goresan permukaan setara kedalaman pada poros yang mengalami beban lentur bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengelasan dan kendali proses cor rinci berada pada cabang Manufaktur; di sini dibahas sebagai sumber a_0.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri cacat Bab 3 dengan estimasi umur lelah Bab 10 dan kasus poros Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cacat internal kecil selalu lebih berbahaya daripada goresan permukaan pada komponen berbeban lentur atau puntir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Teori Griffith dan Tegangan Kritis Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pendekatan kesetimbangan energi A. A. Griffith (1920) untuk retak dalam padatan getas serta modifikasi energi plastis Irwin–Orowan untuk logam rekayasa.</p>
  <details>
  <summary><h3>A. Kesetimbangan energi regangan elastis dan energi permukaan</h3></summary>
  <p><strong>Catatan:</strong> Retak merambat spontan hanya bila pelepasan energi elastis melampaui energi pembuatan permukaan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gagasan inti kesetimbangan energi Griffith dalam menentukan syarat perambatan retak stabil versus tak stabil.</p>
  <h4>Poin bahasan</h4><p>Griffith menyatakan bahwa pembentukan dua permukaan retak baru membutuhkan energi permukaan sebesar 4 a γ_s per satuan tebal (untuk retak dalam panjang total 2a), sedangkan pembukaan retak melepaskan energi regangan elastis sebesar π a² σ² / E (plane stress). Retak akan tumbuh spontan ketika turunan energi total terhadap a menjadi negatif atau nol (Callister &amp; Rethwisch, 2018, §8.5) (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi permukaan spesifik γ_s (J/m²); laju pelepasan energi G (J/m²); panjang retak tepi a atau setengah retak dalam a (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis energi total per satuan tebal U = 4aγ_s − πa²σ²/E. 2. Turunkan terhadap a dan samakan dengan nol: dU/da = 4γ_s − 2πaσ²/E = 0. 3. Selesaikan untuk tegangan kritis σ_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat panjang retak a sangat kecil, suku energi permukaan 4γ_s mendominasi sehingga retak stabil; melewati panjang kritis a_c, suku energi regangan meningkat linear terhadap a sehingga retak melaju tanpa henti. Latihan: Turunkan kondisi kesetimbangan dU/da = 0 untuk kasus regangan bidang (plane strain) dengan mengganti E menjadi E/(1 − ν²).</p>
  <h4>Batas Cakupan</h4><p>Derivasi berlaku untuk benda getas elastis linear murni seperti kaca dan keramik padat.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti anomali kekuatan teoretis Bab 3 dan menghasilkan rumus kuantitatif Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengira retak mulai tumbuh saat tegangan nominal mencapai nol begitu total energi bernilai negatif; yang menentukan adalah laju perubahan dU/da.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Griffith untuk tegangan kritis material getas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kekuatan patah pelat kaca dan keramik dari ukuran cacat mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan patah kritis σ_c atau ukuran cacat kritis a_c menggunakan persamaan Griffith plane stress dan plane strain.</p>
  <h4>Poin bahasan</h4><p>Dari kesetimbangan energi diperoleh σ_c = √[2Eγ_s / (πa)] untuk tegangan bidang (plane stress) dan σ_c = √[2Eγ_s / (π(1 − ν²)a)] untuk regangan bidang (plane strain). Hubungan terbalik terhadap √a menjelaskan mengapa serat kaca tipis jauh lebih kuat daripada pelat kaca tebal karena cacat maksimumnya jauh lebih kecil (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>E modulus Young (Pa); ν rasio Poisson; γ_s energi permukaan spesifik (J/m²); a panjang retak permukaan atau setengah retak internal (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi seluruh besaran ke SI (Pa, m, J/m²). 2. Pilih plane stress atau plane strain sesuai ketebalan benda. 3. Hitung σ_c = √[2Eγ_s / (πa)] (plane stress) lalu konversi ke MPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kaca silika (E = 69 GPa, γ_s = 0,30 J/m²) yang memiliki retak permukaan a = 10 μm memiliki tegangan kritis plane stress σ_c = √[2×69e9×0,30 / (π×1e-5)] = 36,3 MPa. Latihan: Hitung σ_c jika panjang retak permukaan membesar menjadi a = 40 μm, lalu periksa faktor penurunannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan energi deformasi plastis sehingga akan meremehkan kekuatan patah logam secara tajam bila dipakai langsung.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengenalan suku energi plastis γ_p pada Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi E dari GPa ke Pa atau a dari μm ke m saat mengeksekusi akar kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Modifikasi Irwin–Orowan untuk logam yang memiliki zona plastis</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan energi kerja plastis γ_p yang jauh melampaui energi permukaan sejati γ_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penambahan energi deformasi plastis γ_p menyesuaikan teori Griffith agar relevan bagi logam rekayasa.</p>
  <h4>Poin bahasan</h4><p>Pada logam, energi yang diserap untuk membentuk zona plastis di ujung retak (γ_p) bisa mencapai 100 hingga 1.000 kali lebih besar daripada energi ikatan permukaan sejati (γ_s). Oleh karena itu, persamaan Griffith dimodifikasi menjadi σ_c = √[2E(γ_s + γ_p) / (πa)] ≈ √[2Eγ_p / (πa)], melahirkan konsep laju pelepasan energi kritis G_c (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kerja plastis per satuan luas γ_p (J/m²); laju pelepasan energi kritis G_c = 2(γ_s + γ_p) (J/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi γ_eff = γ_s + γ_p ke persamaan Griffith. 2. Karena γ_p ≫ γ_s pada logam ulet, gunakan G_c = 2γ_eff ≈ 2γ_p. 3. Hubungkan ke faktor intensitas tegangan K_c = √(E·G_c) (plane stress).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu baja memiliki E = 207 GPa dan energi disipasi efektif γ_eff = 20 kJ/m², maka G_c = 40 kJ/m² dan K_c = √(207e9 × 40e3) = 91,0 MPa√m. Latihan: Bandingkan nilai G_c kaca (γ_s = 0,3 J/m², γ_p ≈ 0) dengan baja tersebut untuk melihat perbedaan orde besarannya.</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan ini berlaku untuk kondisi plastisitas skala kecil; keuletan sangat tinggi membutuhkan mekanika retak elastis-plastis (J-integral/CTOD, Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 4 ke mekanika retak linear (K_I dan K_Ic) pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan γ_s logam murni (~1–2 J/m²) untuk menghitung tegangan kritis baja struktural sehingga hasil prediksi ratusan kali terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas ukuran cacat kritis dan batas deteksi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pengurangan batas deteksi NDT memengaruhi tegangan kerja yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran retak kritis a_c sebagai fungsi kuadrat terbalik dari tegangan kerja σ dan menilai batas deteksi inspeksi.</p>
  <h4>Poin bahasan</h4><p>Persamaan Griffith menunjukkan bahwa a_c ∝ 1/σ². Menggandakan tegangan desain akan membagi empat ukuran cacat kritis yang masih bisa ditoleransi material. Konsekuensinya, struktur ringan bertegangan tinggi membutuhkan kualitas inspeksi tak merusak yang jauh lebih ketat (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran cacat kritis a_c (mm); batas deteksi minimum NDT a_det (mm); margin rasio cacat a_c / a_det.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun ulang σ_c = √[2Eγ_eff / (πa)] menjadi a_c = 2Eγ_eff / (πσ²). 2. Bandingkan a_c dengan kemampuan deteksi instrumen NDT a_det. 3. Pastikan a_det &lt; a_c dengan faktor keamanan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika menaikkan tegangan kerja keramik dari 100 MPa ke 200 MPa, maka a_c menyusut menjadi 1/4 dari nilai semula. Latihan: Sebuah komponen keramik dengan E = 300 GPa dan γ_s = 2 J/m² menanggung σ = 150 MPa; hitung a_c dan periksa apakah retak 30 μm berbahaya.</p>
  <h4>Batas Cakupan</h4><p>Analisis mengasumsikan geometri retak tunggal tanpa interaksi antar-cacat yang saling berdekatan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan perhitungan Bab 4 dengan keputusan pemilihan material dan toleransi cacat pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan tegangan kerja sebesar 50% hanya menggandakan ukuran cacat kritis, padahal sebenarnya memperbesar empat kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan kasus retak tepi versus retak dalam material</h3></summary>
  <p><strong>Catatan:</strong> Mengapa cacat permukaan dua kali lebih kritis secara dimensi daripada cacat interior yang sama besarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi panjang retak a pada cacat internal (total 2a) dan cacat permukaan (panjang penuh a) serta implikasi faktor koreksinya.</p>
  <h4>Poin bahasan</h4><p>Secara konvensi mekanika retak, retak internal di tengah pelat lebar memiliki panjang total 2a (masing-masing ujung mewakili panjang a), sedangkan retak tepi (edge crack) sepanjang a membuka langsung ke permukaan bebas sehingga tidak mendapat tahanan material di salah satu sisi dan memerlukan faktor geometri Y ≈ 1,12 (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang total retak dalam 2a; panjang retak tepi a; faktor geometri permukaan bebas Y ≈ 1,12.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa lokasi retak (interior vs permukaan/tepi). 2. Untuk retak dalam panjang total L_int, masukkan a = L_int / 2 dengan Y ≈ 1,0. 3. Untuk retak tepi panjang L_tepi, masukkan a = L_tepi dengan Y ≈ 1,12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Retak permukaan sepanjang 4 mm (a = 4 mm, Y = 1,12) memberikan efek konsentrasi tegangan lebih parah dibanding retak dalam sepanjang 4 mm (a = 2 mm, Y = 1,0) — rasio K_I sebesar 1,12 × √2 ≈ 1,58 kali lebih tinggi. Latihan: Hitung perbandingan σ_c antara retak permukaan 2 mm dan retak dalam panjang total 2 mm pada pelat lebar identik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk retak tegak lurus beban tarik pada pelat lebar (a/W ≪ 1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus menuju tabel faktor geometri Y pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang penuh retak internal ke rumus a tanpa membagi dua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Faktor Intensitas Tegangan Pengantar dan Ketangguhan Patah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan parameter tunggal K_I yang menjembatani teori Griffith dengan spesifikasi material teknik modern serta memisahkan ketebalan kritis plane strain.</p>
  <details>
  <summary><h3>A. Tiga mode pembebanan retak: Mode I, II, dan III</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi arah gerak permukaan retak terhadap sumbu beban eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Mode I (pembukaan), Mode II (geser dalam bidang), dan Mode III (robekan luar bidang) serta menjelaskan dominasi Mode I.</p>
  <h4>Poin bahasan</h4><p>Mode I terjadi akibat tegangan tarik tegak lurus bidang retak sehingga membuka celah retak. Mode II adalah geser searah perambatan retak (sliding), sedangkan Mode III adalah geser tegak lurus arah perambatan (tearing). Dalam kegagalan teknik sehari-hari, Mode I paling kritis dan paling sering menjadi acuan ketangguhan patah (Callister &amp; Rethwisch, 2018, §8.5) (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>K_I (MPa√m) untuk Mode I; K_II untuk Mode II; K_III untuk Mode III; notasi indeks kritis K_Ic.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar bidang retak dan vektor tegangan lokal. 2. Uraikan tegangan menjadi komponen normal (pembuka Mode I) dan geser (Mode II/III). 3. Evaluasi mode dominan; untuk kasus kombinasi gunakan analisis mixed-mode lanjut di buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bejana tekan silinder dengan retak aksial di dinding mengalami tegangan keliling (hoop stress) yang membuka permukaan retak secara tegak lurus — ini adalah Mode I klasik. Latihan: Tentukan mode pembebanan retak dominan pada (a) poros puntir dengan retak memanjang dan (b) pelat tarik dengan retak melintang.</p>
  <h4>Batas Cakupan</h4><p>Bab ini hanya mengkuantifikasi Mode I murni; interaksi retak miring mixed-mode berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep energi Griffith Bab 4 dan menjadi dasar rumus K_I pada Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai K_Ic merupakan hasil pembagian gaya terhadap luas penampang seperti satuan tegangan biasa (MPa), bukan MPa√m.</p>
  </details>
  <details>
  <summary><h3>B. Definisi faktor intensitas tegangan K_I dan peran faktor geometri Y</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan besar tegangan, ukuran cacat, dan bentuk komponen dalam satu parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor intensitas tegangan K_I dari tegangan nominal σ, ukuran retak a, dan faktor geometri tak berdimensi Y.</p>
  <h4>Poin bahasan</h4><p>Parameter K_I = Y σ √(πa) merangkum intensitas medan tegangan elastis di dekat ujung retak tanpa harus menghitung nilai tak terhingga pada r = 0. Faktor Y bergantung pada konfigurasi retak dan rasio a/W: bernilai ~1,0 untuk retak dalam pelat tak hingga dan ~1,12 untuk retak tepi pada pelat lebar (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>K_I (MPa√m); Y faktor geometri tak berdimensi; σ tegangan nominal jauh dari retak (MPa); a panjang retak (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi panjang retak a ke meter. 2. Pilih Y sesuai geometri (tepi: 1,12; dalam: 1,0; atau grafik Y(a/W)). 3. Hitung K_I = Y · σ · √(π · a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja lebar dengan retak tepi a = 4 mm (0,004 m) dan Y = 1,12 di bawah σ = 180 MPa memiliki K_I = 1,12 × 180 × √(π × 0,004) = 22,60 MPa√m. Latihan: Hitung K_I untuk retak tepi a = 9 mm pada pelat yang sama dan σ = 180 MPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan daftar fungsi polinomial Y(a/W) kompleks untuk seluruh geometri uji laboratorium (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Subbab 5A dengan kondisi patah kritis K_I ≥ K_Ic pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan a dalam milimeter ke dalam akar kuadrat saat mengharapkan satuan K_I dalam MPa√m.</p>
  </details>
  <details>
  <summary><h3>C. Ketangguhan patah regangan bidang K_Ic dan kriteria desain</h3></summary>
  <p><strong>Catatan:</strong> Memakai sifat intrinsik material K_Ic untuk mencegah patah mendadak pada struktur ber-retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria K_I &lt; K_Ic untuk menentukan beban maksimum atau ukuran cacat kritis yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Ketika ketebalan benda cukup besar sehingga kondisi regangan bidang (plane strain) tercapai, nilai kritis K_c menurun ke batas bawah konstan yang disebut ketangguhan patah regangan bidang K_Ic. K_Ic merupakan sifat material sejati: berkisar ~1 MPa√m untuk kaca, 20–45 MPa√m untuk paduan aluminium, dan 50–150 MPa√m untuk baja struktural ulet (Callister &amp; Rethwisch, 2018, §8.5; Ashby, 2016, Bab 4) (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketangguhan patah plane strain K_Ic (MPa√m); ukuran retak kritis a_c = (1/π) (K_Ic / (Yσ))².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan K_Ic sesuai temperatur layanan. 2. Bandingkan K_I kerja terhadap K_Ic / SF. 3. Hitung ukuran cacat kritis a_c = (1/π)[K_Ic / (Yσ)]² untuk mengevaluasi ambang inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paduan aluminium dirgantara (K_Ic = 29 MPa√m) dengan Y = 1,0 menahan σ = 160 MPa memiliki panjang setengah retak kritis a_c = (1/π)(29/160)² = 10,5 mm. Latihan: Tentukan tegangan maksimum σ_c yang masih aman jika retak dalam terdeteksi sebesar 2a = 16 mm (a = 8 mm) dengan Y = 1,0.</p>
  <h4>Batas Cakupan</h4><p>Kriteria K_Ic tidak memadai untuk komponen sangat tipis atau material yang meluluh menyeluruh sebelum retak melaju.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 5 dengan syarat ketebalan minimum pada Subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan material dengan σ_y tertinggi selalu memiliki K_Ic tertinggi; pada banyak logam, menaikkan kekuatan luluh justru menurunkan K_Ic.</p>
  </details>
  <details>
  <summary><h3>D. Efek ketebalan: transisi plane stress ke plane strain</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pelat tipis tampak lebih tangguh daripada balok tebal berbahan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva penurunan K_c terhadap ketebalan spesimen B dan menghitung batas ketebalan minimum regangan bidang.</p>
  <h4>Poin bahasan</h4><p>Pada pelat tipis (plane stress), zona plastis berkembang bebas sehingga energi yang diserap tinggi dan K_c besar. Seiring bertambahnya ketebalan B, konstrain arah tebal membatasi kontraksi lateral sehingga K_c turun tajam hingga mendatar di nilai minimum K_Ic. Standar pengujian menetapkan batas konservatif B ≥ 2,5 (K_Ic / σ_y)² untuk menjamin validitas regangan bidang (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan komponen B (m); tegangan luluh σ_y (MPa); batas ketebalan plane strain B_min = 2,5 (K_Ic / σ_y)².</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai K_Ic (MPa√m) dan σ_y (MPa). 2. Hitung B_min = 2,5 × (K_Ic / σ_y)² (hasil dalam meter). 3. Jika ketebalan aktual B ≥ B_min, pakai K_Ic sebagai parameter konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja berkekuatan tinggi dengan K_Ic = 60 MPa√m dan σ_y = 850 MPa membutuhkan ketebalan minimum B_min = 2,5 × (60/850)² = 12,5 mm agar berada pada rezim plane strain. Latihan: Hitung B_min untuk paduan titanium dengan K_Ic = 55 MPa√m dan σ_y = 880 MPa.</p>
  <h4>Batas Cakupan</h4><p>Prosedur lengkap pengujian validitas spesimen ASTM E399 dibahas pada Buku 54 (Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis triaksialitas Bab 2E dan memperkuat pemilihan material Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai K_c pelat tipis hasil uji khusus untuk memprediksi kegagalan blok baja tebal berbahan sama.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan ketangguhan impak Charpy dan ketangguhan patah K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Mengapa energi serap joule tidak bisa disamakan langsung dengan parameter desain MPa√m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tujuan, satuan, dan korelasi terbatas antara energi impak Charpy (KV) dan ketangguhan patah K_Ic.</p>
  <h4>Poin bahasan</h4><p>Uji Charpy (Buku 06) mengukur total energi serap patah (J) spesimen bertakik V tumpul pada beban kejut untuk skrining kualitas dan penentuan DBTT. Sebaliknya, K_Ic (MPa√m) berbasis retak tajam lelah di bawah beban kuasi-statik dan langsung masuk ke persamaan desain toleransi retak. Korelasi empiris (seperti Barsom–Rolfe) hanya berlaku sempit pada rentang baja tertentu (rujukan utama: Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi serap Charpy KV (J); ketangguhan patah K_Ic (MPa√m); keterbatasan korelasi empiris lintas kelas logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan KV hanya untuk pemeringkatan lot, kontrol kualitas, dan identifikasi DBTT. 2. Gunakan K_Ic untuk perhitungan ukuran cacat kritis a_c dan beban aman. 3. Hindari extrapolasi korelasi KV–K_Ic di luar basis data baja yang divalidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua batch baja konstruksi dapat lulus syarat minimum Charpy KV ≥ 27 J pada −20 °C, tetapi untuk menghitung a_c bejana tekan berretak permukaan 5 mm tetap dibutuhkan data K_Ic atau uji CTOD. Latihan: Jelaskan dua alasan fisis mengapa korelasi langsung KV ke K_Ic memiliki sebaran ketidakpastian yang lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rincian prosedur pengujian laboratorium Charpy (Buku 06) maupun E399 (Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Buku 06 dengan Bab 6 (seleksi material tahan patah).</p>
  <h4>Kesalahan umum</h4><p>Mengonversi angka joule Charpy menjadi K_Ic memakai faktor tunggal tanpa memeriksa jenis paduan dan temperatur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemilihan Material Tahan Patah dan Prinsip Leak-Before-Break</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep mekanika retak ke dalam indeks pemilihan material Ashby serta strategi keselamatan struktur bertekanan.</p>
  <details>
  <summary><h3>A. Trade-off kekuatan luluh dan ketangguhan patah pada logam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penguatan maksimum sering berbayar mahal dengan penurunan ketangguhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva trade-off antara σ_y dan K_Ic serta mengidentifikasi strategi metalurgi yang menaikkan keduanya secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penguatan seperti pengerasan regangan atau penuaan puncak biasanya menghambat gerak dislokasi sehingga mengecilkan zona plastis ujung retak dan menurunkan K_Ic. Pengecualian utama adalah penghalusan ukuran butir (Hall–Petch) yang unik karena mampu meningkatkan kekuatan luluh sekaligus meningkatkan ketangguhan patah dan menurunkan DBTT (Callister &amp; Rethwisch, 2018, §7.8 &amp; §8.5) (rujukan utama: Ashby (2016, Bab 6); Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter butir rata-rata d (μm); rasio kinerja K_Ic / σ_y (√m); efek penguatan simultan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot kandidat material pada diagram Ashby K_Ic versus σ_y. 2. Bandingkan garis kontur ukuran cacat kritis K_Ic/σ_y = konstan. 3. Prioritaskan paduan dengan ukuran butir halus dan kadar inklusi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja paduan rendah berbutir halus memiliki rasio K_Ic/σ_y lebih baik dibanding baja karbon tinggi hasil celup cepat tanpa temper yang keras tetapi rapuh. Latihan: Mengapa proses penghalusan butir baja lebih disukai dibanding pengerjaan dingin berat untuk struktur jembatan?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penguatan rinci termasuk teori Hall–Petch telah dibahas pada buku dasar sifat mekanis (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5 menuju indeks desain Ashby Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pengerasan permukaan selalu mempertinggi ketangguhan patah keseluruhan penampang inti komponen.</p>
  </details>
  <details>
  <summary><h3>B. Indeks pemilihan material Ashby: tahan luluh vs tahan patah</h3></summary>
  <p><strong>Catatan:</strong> Memakai peta properti untuk memeringkat keluarga logam, polimer, dan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun indeks material Ashby untuk kasus desain berbasis batas cacat tetap maupun konsep leak-before-break.</p>
  <h4>Poin bahasan</h4><p>Menurut Ashby (2016, Bab 6), untuk komponen yang harus menahan beban maksimum pada retak awal tetap a tanpa patah, indeksnya adalah M_1 = K_Ic. Bila komponen harus mengalami luluh makro sebelum patah pada ukuran cacat maksimum (memastikan peringatan dini), indeks yang relevan adalah M_2 = K_Ic / σ_y (atau K_Ic² / σ_y untuk konsep leak-before-break) (rujukan utama: Ashby (2016, Bab 6); Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>M_1 = K_Ic (maksimumkan tegangan patah); M_2 = K_Ic / σ_y (maksimumkan ukuran cacat kritis saat luluh); M_3 = K_Ic² / σ_y (leak-before-break).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rumuskan kendala fungsi (tahan patah tanpa luluh atau luluh/bocor sebelum pecah). 2. Turunkan kombinasi properti material dari K_I ≤ K_Ic dan σ ≤ σ_y. 3. Seleksi kandidat pada peta log–log Ashby.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk bejana tekan yang diharapkan bocor lebih dulu sebelum meledak, paduan baja ulet dengan K_Ic = 120 MPa√m dan σ_y = 400 MPa (K_Ic²/σ_y = 36 MPa·m) jauh mengungguli baja getas K_Ic = 45 MPa√m dan σ_y = 1.200 MPa (1,69 MPa·m). Latihan: Hitung indeks M_2 dan M_3 untuk paduan aluminium (K_Ic = 30 MPa√m, σ_y = 320 MPa).</p>
  <h4>Batas Cakupan</h4><p>Indeks Ashby mengasumsikan kondisi elastis linear dan menyederhanakan efek korosi serta biaya manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menyinkronkan teori Bab 5 dengan Subbab 6C (leak-before-break).</p>
  <h4>Kesalahan umum</h4><p>Memakai indeks kekuatan spesifik σ_y/ρ saja pada bejana tekan atau sayap pesawat tanpa memeriksa kendala ketangguhan patah.</p>
  </details>
  <details>
  <summary><h3>C. Konsep keselamatan leak-before-break pada bejana tekan</h3></summary>
  <p><strong>Catatan:</strong> Merancang dinding pipa agar retak menembus ketebalan secara aman sebelum mencapai panjang kritis pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi syarat geometri agar retak semi-eliptis pada bejana tekan menembus dinding (bocor terdeteksi) sebelum memicu ledakan.</p>
  <h4>Poin bahasan</h4><p>Prinsip leak-before-break (LBB) menuntut agar panjang retak kritis pada tegangan kerja normal lebih besar daripada dua kali ketebalan dinding bejana (a_c &gt; t atau a_c &gt; 2t sesuai kriteria konservatif). Dengan demikian, fluida di dalam akan merembes keluar dan memicu alarm sensor sebelum retak tumbuh tak terkendali di arah memanjang (Ashby, 2016, Bab 6) (rujukan utama: Ashby (2016, Bab 6); Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan dinding bejana t (mm); jari-jari retak menembus a ≈ t; faktor koreksi silinder Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung tegangan dinding akibat tekanan dalam (σ_h = p r / t untuk silinder tipis). 2. Tetapkan panjang retak terpanjang saat baru menembus dinding (setengah panjang a = t). 3. Periksa syarat K_I = Y σ_h √(πt) &lt; K_Ic (atau a_c &gt; t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bejana dengan t = 12 mm dan σ_h = 200 MPa memakai baja K_Ic = 100 MPa√m (Y = 1,0). Didapat K_I = 200 × √(π × 0,012) = 38,8 MPa√m &lt; 100 MPa√m sehingga lolos syarat LBB dengan margin lebar. Latihan: Tentukan nilai K_Ic minimum agar syarat LBB tetap terpenuhi pada t = 20 mm dan σ_h = 250 MPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kode bejana tekan ASME BPVC Sec. VIII atau analisis elemen hingga retak tembus.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan K_Ic Bab 5 ke struktur rekayasa nyata sebelum beralih ke kegagalan lelah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kebocoran kecil selalu aman tanpa mempertimbangkan apakah fluida bersifat beracun, korosif, atau mudah terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip desain berbasis kerusakan: fail-safe vs safe-life</h3></summary>
  <p><strong>Catatan:</strong> Dua filosofi perancangan komponen terhadap ketidakpastian cacat dan umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendekatan safe-life, fail-safe, dan damage-tolerant dalam mengelola risiko patah komponen kritis.</p>
  <h4>Poin bahasan</h4><p>Filosofi safe-life mengandalkan penggantian komponen sebelum retak pertama terbentuk berdasarkan data umur konservatif. Fail-safe merancang jalur beban ganda (redundansi) sehingga kegagalan satu elemen tidak meruntuhkan seluruh sistem. Damage-tolerant mengizinkan keberadaan cacat mikro dengan syarat perambatan retak dipantau secara rutin sebelum mencapai a_c (rujukan utama: Ashby (2016, Bab 6); Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Redundansi struktural; interval inspeksi Δt_ins; filosofi safe-life vs damage-tolerant.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi konsekuensi kegagalan (kritis nyawa vs downtime minor). 2. Jika gagal berarti katastropik, terapkan fail-safe/damage-tolerant dengan inspeksi berkala. 3. Jika inspeksi mustahil dilakukan, gunakan safe-life dengan faktor keamanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda pendaratan pesawat sering memakai prinsip safe-life (diganti setelah batas siklus tertentu), sedangkan rangka kulit sayap pesawat modern memakai damage-tolerant dengan jadwal inspeksi ultrasonik berkala. Latihan: Tentukan filosofi desain paling tepat untuk poros kipas ventilasi pabrik dibandingkan kabel utama jembatan gantung.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada konsep strategi material; statistik probabilitas keandalan lanjut berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup klaster patah statik (Bab 2–6) dan menjadi pengantar menuju desain umur lelah (Bab 7–11).</p>
  <h4>Kesalahan umum</h4><p>Mengira filosofi damage-tolerant berarti membiarkan retak besar tanpa jadwal inspeksi atau perhitungan laju pertumbuhan.</p>
  </details>
  <details>
  <summary><h3>E. Peran korosi dan hidrogen dalam mempercepat patah getas</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana lingkungan agresif menurunkan ambang K_Ic menjadi K_ISCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fenomena korosi retak tegang (SCC) dan penggetasan hidrogen sebagai faktor penurun ketahanan patah.</p>
  <h4>Poin bahasan</h4><p>Di dalam lingkungan korosif atau atmosfer berhidrogen, retak dapat tumbuh secara perlahan pada faktor intensitas tegangan K_I jauh di bawah K_Ic murni di udara. Ambang batas di mana pertumbuhan retak lingkungan terhenti disebut K_ISCC. Baja kekuatan sangat tinggi (σ_y &gt; 1.200 MPa) sangat sensitif terhadap difusi atom hidrogen ke ujung retak (Callister &amp; Rethwisch, 2018, §8.5 &amp; §17.8) (rujukan utama: Ashby (2016, Bab 6); Callister &amp; Rethwisch (2018, §8.5)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang korosi retak tegang K_ISCC (MPa√m); penggetasan hidrogen (hydrogen embrittlement).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi keberadaan media agresif (Cl⁻, H_2S, gas H_2). 2. Ganti parameter batas desain dari K_Ic ke K_ISCC bila data tersedia. 3. Batasi kekerasan/kekuatan luluh material sesuai standar lingkungan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baut berkekuatan tinggi yang dilapisi elektroplating tanpa pemanggangan pelepas hidrogen (baking) dapat patah getas tertunda di bawah beban tarik statik tetap. Latihan: Jelaskan perbedaan fisis antara patah getas akibat DBTT rendah dan patah tertunda akibat penggetasan hidrogen.</p>
  <h4>Batas Cakupan</h4><p>Kimia elektrokimia korosi dan standar uji sulfida rinci (NACE/ISO) tidak diuraikan mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 dan mengingatkan bahwa faktor lingkungan juga memengaruhi kelelahan (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai K_Ic hasil pengujian udara kering sebagai batas aman komponen yang terendam air laut bertekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dasar Kelelahan Material dan Spektrum Tegangan Siklik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian kedua buku: memahami fenomena kelelahan (fatigue), parameter beban bolak-balik, dan karakteristik kurva S–N.</p>
  <details>
  <summary><h3>A. Mengapa material patah akibat beban di bawah batas luluh</h3></summary>
  <p><strong>Catatan:</strong> Paradoks kelelahan: kerusakan mikro kumulatif yang tak tampak di skala makroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana tegangan siklik berulang memicu kegagalan jauh di bawah kekuatan luluh σ_y maupun kekuatan tarik σ_TS.</p>
  <h4>Poin bahasan</h4><p>Diperkirakan lebih dari 80–90% kegagalan mekanis pada mesin berputar disebabkan oleh kelelahan (Callister &amp; Rethwisch, 2018, §8.7). Walaupun tegangan nominal di bawah σ_y, geser mikro lokal pada permukaan menghasilkan pita slip persisten yang menjadi takik atomik; konsentrasi tegangan kemudian memicu pertumbuhan retak sedikit demi sedikit pada setiap siklus tarik (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.9)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelelahan siklus rendah (LCF, N &lt; 10⁴–10⁵ dengan regangan plastis signifikan); kelelahan siklus tinggi (HCF, N &gt; 10⁵).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan amplitudo tegangan kerja terhadap σ_y. 2. Identifikasi jumlah siklus target selama masa pakai komponen (mis. mesin 1.500 rpm selama 10.000 jam = 9×10⁸ siklus). 3. Tentukan apakah komponen berada di rezim LCF atau HCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah poros pompa berputar pada 1.800 rpm (30 Hz) selama 1 tahun operasi kontinu (8.760 jam) menempuh N = 30 × 3.600 × 8.760 ≈ 9,46×10⁸ siklus. Latihan: Hitung jumlah siklus lentur yang dialami as roda berputar 600 rpm selama 2.000 jam operasi.</p>
  <h4>Batas Cakupan</h4><p>Bab ini memfokuskan analisis tegangan HCF; rincian regangan-umur Coffin–Manson untuk LCF dibahas ringkas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Membuka bagian kelelahan (Bab 7–11) setelah bagian patah statik (Bab 2–6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap desain aman selamanya terhadap kelelahan cukup dengan memastikan faktor keamanan statik σ_y / σ_kerja = 2,0.</p>
  </details>
  <details>
  <summary><h3>B. Parameter tegangan siklik: rata-rata, amplitudo, rentang, dan rasio R</h3></summary>
  <p><strong>Catatan:</strong> Bahasa matematis untuk meringkas gelombang beban sinusoidal maupun fluktuatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan rata-rata σ_m, amplitudo σ_a, rentang Δσ, serta rasio tegangan R dari batas tegangan σ_max dan σ_min.</p>
  <h4>Poin bahasan</h4><p>Siklus tegangan berulang dikarakterisasi oleh σ_max dan σ_min. Siklus bolak-balik penuh (fully reversed) memiliki σ_m = 0 dan R = −1; beban tarik berdenyut dari nol (pulsating) memiliki R = 0; dan beban tarik-tarik bervariasi memiliki 0 &lt; R &lt; 1. Tegangan rata-rata tarik (σ_m &gt; 0) mempercepat perambatan retak karena menahan celah retak tetap terbuka (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.9)).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_m = (σ_max + σ_min)/2; σ_a = (σ_max − σ_min)/2; Δσ = σ_max − σ_min = 2σ_a; rasio tegangan R = σ_min / σ_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi nilai puncak maksimum σ_max (tarik positif) dan minimum σ_min (tekan negatif). 2. Hitung σ_m = (σ_max + σ_min)/2 dan σ_a = (σ_max − σ_min)/2. 3. Hitung R = σ_min / σ_max untuk menentukan tipe siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang penghubung berosilasi antara σ_max = +260 MPa dan σ_min = −140 MPa memiliki σ_m = 60 MPa, σ_a = 200 MPa, Δσ = 400 MPa, dan R = -0,54. Latihan: Tentukan σ_m, σ_a, dan R untuk pegas yang bekerja antara tegangan geser tarik 120 MPa dan 480 MPa.</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan siklus beramplitudo konstan; beban acak tak beraturan ditangani dengan metode penghitungan siklus (rainflow) di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pembacaan kurva S–N (Subbab 7C) dan koreksi tegangan rata-rata Goodman (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda negatif pada tegangan tekan σ_min saat menghitung amplitudo σ_a atau rentang Δσ.</p>
  </details>
  <details>
  <summary><h3>C. Membaca kurva S–N dan arti skala logaritmik jumlah siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan amplitudo tegangan dengan umur kelelahan melalui grafik semilog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai umur siklus N_f pada tingkat tegangan tertentu dan menginterpretasi kemiringan daerah umur terbatas (finite life).</p>
  <h4>Poin bahasan</h4><p>Kurva S–N (Wöhler) memplot amplitudo tegangan S (skala linear atau log) terhadap jumlah siklus hingga patah N (skala logaritmik). Pada daerah umur terbatas, hubungan ini mengikuti persamaan pangkat Basquin S_a = σ_f&#x27; (2N_f)^b atau secara praktis log(S) = A − B log(N). Data uji lelah memiliki sebaran statistik besar sehingga desain selalu memakai kurva peluang hidup tertentu (mis. keandalan 95% atau 99%) (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.9)).</p>
  <h4>Definisi &amp; notasi</h4><p>S_a amplitudo tegangan (MPa); N_f jumlah siklus hingga patah; batas umur tak terhingga S_e; kemiringan Basquin b (biasanya −0,05 hingga −0,12).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tingkat tegangan kerja S_a pada sumbu vertikal. 2. Tarik garis mendatar hingga memotong kurva S–N dan baca log₁₀(N_f). 3. Hitung N_f = 10^(nilai log) dengan memperhatikan faktor keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika garis umur terbatas baja menunjukkan S = 350 MPa pada N = 10⁵ siklus dan S = 260 MPa pada N = 10⁶ siklus, maka penurunan tegangan sekitar 25,7% memperpanjang umur hingga 10 kali lipat. Latihan: Mengapa sedikit kenaikan tegangan kerja sebesar 10% pada daerah HCF dapat memangkas umur komponen secara drastis?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur statistik ASTM E739 maupun pengoperasian mesin uji rotating bending (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Subbab 7B menuju pembedaan batas lelah baja versus aluminium pada Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Membaca jarak tengah antara garis 10⁵ dan 10⁶ pada sumbu log sebagai 5,5×10⁵, padahal secara logaritmik nilainya adalah 10⁵·⁵ ≈ 3,16×10⁵.</p>
  </details>
  <details>
  <summary><h3>D. Batas lelah (endurance limit) baja versus paduan non-ferro</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja memiliki &#x27;lutut&#x27; datar pada kurva S–N sementara aluminium terus menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku batas lelah baja/titanium terhadap kekuatan lelah pada aluminium, tembaga, dan magnesium.</p>
  <h4>Poin bahasan</h4><p>Baja karbon rendah dan paduan titanium memperlihatkan garis mendatar (endurance limit S_e) sekitar 10⁶–10⁷ siklus; di bawah tegangan ini komponen secara teoretis berumur tak terhingga di udara kering (Callister &amp; Rethwisch, 2018, §8.9). Sebaliknya, sebagian besar logam non-ferro FCC seperti paduan aluminium tidak memiliki batas lelah tegas sehingga data yang dicantumkan berupa kekuatan lelah (fatigue strength) pada jumlah siklus acuan tertentu, misalnya N = 5×10⁸ siklus (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.9)).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas lelah S_e (endurance limit, MPa); kekuatan lelah S_f pada N siklus (MPa); penuaan regangan interstitial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk baja karbon/paduan di udara kering dengan σ_TS ≤ 1.400 MPa, gunakan estimasi awal spesimen ideal S_e&#x27; ≈ 0,5 σ_TS. 2. Untuk σ_TS &gt; 1.400 MPa, batasi S_e&#x27; ≈ 700 MPa. 3. Untuk aluminium, selalu nyatakan nilai S_f bersama jumlah siklus acuannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja 4140 dengan σ_TS = 900 MPa memiliki taksiran batas lelah spesimen uji halus S_e&#x27; ≈ 0,5 × 900 = 450 MPa. Paduan aluminium 6061-T6 tidak memiliki S_e sejati; kekuatan lelahnya dilaporkan sekitar 97 MPa pada 5×10⁸ siklus. Latihan: Taksir S_e&#x27; untuk baja dengan σ_TS = 1.600 MPa dan jelaskan mengapa aturan 0,5 σ_TS harus dibatasi di 700 MPa.</p>
  <h4>Batas Cakupan</h4><p>Estimasi S_e&#x27; berlaku untuk spesimen laboratorium halus dan harus direduksi oleh faktor koreksi Marin (Bab 10) untuk komponen nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan koreksi lingkungan dan penyelesaian desain poros Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyebut aluminium memiliki batas lelah tak terhingga pada 10⁶ siklus layaknya baja karbon.</p>
  </details>
  <details>
  <summary><h3>E. Sebaran statistik umur lelah dan makna kurva P–S–N</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua poros identik yang diuji pada tegangan sama dapat putus pada jumlah siklus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sumber sebaran statistik alami dalam umur kelelahan dan penggunaan kurva probabilitas kegagalan P–S–N.</p>
  <h4>Poin bahasan</h4><p>Inisiasi retak lelah sangat sensitif terhadap variasi acak mikroskopis seperti ukuran inklusi terbesar, kekasaran permukaan lokal, dan orientasi butir permukaan. Akibatnya, kurva S–N tunggal biasanya hanya mencerminkan peluang kegagalan 50% (median). Untuk desain aman, insinyur memakai kurva P–S–N (probability–stress–number of cycles) misalnya pada probabilitas bertahan 95%, 99%, atau 99,9% (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.9)).</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas kegagalan P_f; keandalan R_s = 1 − P_f; deviasi standar log(N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan apakah data S–N merujuk ke median (50%) atau batas bawah statistik. 2. Terapkan faktor reduksi keandalan bila hanya data median yang tersedia (mis. ~0,868 untuk keandalan 95% atau ~0,814 untuk 99%). 3. Catat tingkat keandalan secara eksplisit pada dokumen desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah baja memiliki median batas lelah S_e = 400 MPa (keandalan 50%); dengan faktor reduksi keandalan 99% (0,814), nilai batas lelah desain turun menjadi 325,6 MPa. Latihan: Mengapa sebaran umur N cenderung semakin lebar ketika tegangan uji mendekati batas lelah S_e?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi Weibull maupun metode estimasi parameter maksimum likelihood.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva S–N Subbab 7C dan mendasari faktor keamanan kelelahan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas lelah rata-rata (50% kegagalan) secara langsung sebagai tegangan kerja izin tanpa reduksi keandalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Inisiasi dan Perambatan Retak Lelah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kehidupan retak lelah dari lahirnya mikroretak di permukaan hingga patah akhir mendadak, termasuk hukum laju pertumbuhan Paris–Erdogan.</p>
  <details>
  <summary><h3>A. Tiga tahap umur kelelahan: inisiasi, perambatan, dan patah akhir</h3></summary>
  <p><strong>Catatan:</strong> Pembagian umur siklus menjadi nukleasi retak, pertumbuhan stabil, dan keruntuhan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga tahap perkembangan retak lelah serta membandingkan proporsi umur inisiasi versus perambatan pada komponen halus dan bertakik.</p>
  <h4>Poin bahasan</h4><p>Umur lelah total terdiri atas N_f = N_i (inisiasi) + N_p (perambatan stabil) + patah akhir seketika. Pada komponen halus tanpa cacat awal, hingga 80–90% umur dapat habis pada tahap inisiasi. Sebaliknya, pada komponen bertakik tajam atau sambungan las yang sudah memiliki cacat mikro awal, N_i sangat pendek sehingga umur total didominasi oleh N_p (Callister &amp; Rethwisch, 2018, §8.10) (rujukan utama: Callister &amp; Rethwisch (2018, §8.10)).</p>
  <h4>Definisi &amp; notasi</h4><p>N_i siklus inisiasi retak; N_p siklus perambatan stabil; retak tahap I (geser 45°) dan tahap II (tegak lurus tarik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai apakah komponen halus (kontrol N_i) atau mengandung cacat/lasan (kontrol N_p). 2. Jika dominan N_i, perbaiki penyelesaian permukaan dan perkuat lapisan luar. 3. Jika dominan N_p, kendalikan nilai ΔK dan pilih material berketangguhan patah tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada poros presisi yang dipoles halus, memoles ulang permukaan dan melakukan shot peening memberi lonjakan umur besar karena menunda N_i. Pada kaki las jembatan dengan cacat bawaan, kontrol inspeksi NDT dan laju pertumbuhan retak N_p lebih menentukan. Latihan: Jelaskan perbedaan strategi peningkatan umur antara komponen halus dan komponen las.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan morfologi striasi mikroskopis pada permukaan patah tahap II diserahkan ke Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 ke mekanisme fisik pita slip persisten pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan shot peening atau pemolesan halus saja cukup menyelamatkan komponen yang sudah memiliki retak dalam sedalam 3 mm.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme ekstrusi–intrusi dan retak tahap I versus tahap II</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana gerak bolak-balik dislokasi pada permukaan bebas menciptakan alur awal retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembentukan pita slip persisten (PSB) di permukaan dan transisi arah rambat retak dari bidang geser 45° menjadi tegak lurus beban tarik.</p>
  <h4>Poin bahasan</h4><p>Di bawah beban siklik, dislokasi pada butir permukaan bergerak maju-mundur membentuk tonjolan kecil (ekstrusi) dan lekukan tajam (intrusi). Intrusi berfungsi sebagai mikrotakik tempat retak tahap I mulai tumbuh sepanjang bidang tegangan geser maksimum (~45° terhadap sumbu tarik). Setelah melintasi beberapa butir, retak berbelok tegak lurus arah beban tarik utama memasuki tahap II (rujukan utama: Callister &amp; Rethwisch (2018, §8.10)).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita slip persisten (PSB); ekstrusi/intrusi permukaan; transisi tahap I ke tahap II.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati lokasi tegangan geser permukaan tertinggi (biasanya serat terluar pada lentur atau puntir). 2. Evaluasi kondisi permukaan (kekasaran, korosi mikro, oksida). 3. Minimalkan mobilitas permukaan bebas melalui pengerasan permukaan atau tegangan sisa tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros yang terkorosi ringan kehilangan keuntungan pemolesan permukaan karena sumuran korosi berperan layaknya intrusi raksasa yang langsung memangkas tahap pembentukan PSB. Latihan: Mengapa sebagian besar kegagalan lelah bermula dari permukaan komponen bukan dari titik tengah penampang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dislokasi kristalinitas tinggi (crystal plasticity FE).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A menuju kuantifikasi perambatan retak tahap II pada Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan siklik tekan murni tanpa komponen tarik sama sekali dapat membuka dan merambatkan retak tahap II secara mudah.</p>
  </details>
  <details>
  <summary><h3>C. Tiga rezim kurva laju pertumbuhan retak da/dN vs ΔK</h3></summary>
  <p><strong>Catatan:</strong> Ambang batas pertumbuhan retak ΔK_th, rezim stabil linear, dan percepatan menjelang patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga rezim pada kurva log–log da/dN versus ΔK beserta implikasi perancangan toleransi kerusakan.</p>
  <h4>Poin bahasan</h4><p>Laju pertumbuhan retak per siklus (da/dN) terhadap rentang faktor intensitas tegangan ΔK = K_max − K_min terbagi menjadi tiga rezim: Rezim I di dekat ambang batas ΔK_th (di bawah nilai ini retak praktis tidak tumbuh); Rezim II berpola garis lurus pada skala log–log tempat hukum Paris berlaku; dan Rezim III tempat K_max mendekati K_Ic sehingga laju perambatan melonjak menuju patah cepat (rujukan utama: Callister &amp; Rethwisch (2018, §8.10)).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔK = Y Δσ √(πa) (MPa√m); ΔK_th ambang batas pertumbuhan retak; laju da/dN (m/siklus atau mm/siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung Δσ = σ_max − σ_min (bila σ_min &lt; 0, sering dipakai Δσ = σ_max pada pendekatan konservatif penutupan retak). 2. Hitung ΔK = Y Δσ √(πa). 3. Bandingkan ΔK terhadap ΔK_th dan K_max terhadap K_Ic.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah komponen baja memiliki ΔK_th = 6 MPa√m; jika retak awal a = 1 mm menerima rentang tegangan tarik Δσ = 80 MPa (Y = 1,12), maka ΔK = 1,12 × 80 × √(π×0,001) = 5,02 MPa√m &lt; ΔK_th sehingga retak tidak merambat. Latihan: Hitung tegangan maksimum izin Δσ agar retak tepi a = 2 mm tetap berada di bawah ΔK_th = 6 MPa√m.</p>
  <h4>Batas Cakupan</h4><p>Efek penutupan retak plastis dan perilaku retak pendek (short crack) tidak dirinci secara kuantitatif di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi hukum Paris–Erdogan pada Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Memakai persamaan garis lurus Rezim II untuk memprediksi umur retak yang sudah berada di Rezim III mendekati K_Ic.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Paris–Erdogan dan estimasi umur perambatan retak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa siklus lagi retak boleh tumbuh sebelum mencapai ukuran kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju pertumbuhan retak dan mengintegrasikan hukum Paris secara analitis untuk menaksir umur perambatan N_p.</p>
  <h4>Poin bahasan</h4><p>Pada Rezim II berlaku hukum Paris–Erdogan: da/dN = C (ΔK)^m, dengan C dan m merupakan konstanta material (umumnya m ≈ 2–4 untuk logam). Dengan menganggap Y konstan sepanjang rentang pendek a_0 hingga a_c, integrasi persamaan ini memberikan taksiran langsung jumlah siklus perambatan N_p sebelum kegagalan (Callister &amp; Rethwisch, 2018, §8.10) (rujukan utama: Callister &amp; Rethwisch (2018, §8.10)).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Paris C dan eksponen m; panjang retak awal terdeteksi a_0 (m); panjang retak kritis a_c (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan C konsisten dengan da/dN (m/siklus) dan ΔK (MPa√m). 2. Untuk m ≠ 2 dan Y konstan: N_p = [a_c^(1−m/2) − a_0^(1−m/2)] / [(1−m/2) · C · (Y Δσ √π)^m]. 3. Bagi N_p dengan faktor keamanan untuk menetapkan interval inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika eksponen m = 3, menggandakan rentang tegangan Δσ akan menaikkan laju perambatan retak sebesar 2³ = 8 kali lipat dan memangkas umur perambatan N_p menjadi hanya 1/8 dari semula. Latihan: Turunkan bentuk integral khusus N_p ketika eksponen Paris tepat bernilai m = 2 (melibatkan fungsi logaritma natural).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode integrasi numerik untuk fungsi Y(a/W) variabel atau pengaruh beban berlebih (overload retardation).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan K_Ic (Bab 5) dengan strategi interval inspeksi damage-tolerant (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan nilai C yang terpublikasi dalam satuan mm/siklus dengan rumus yang memasukkan a dalam meter.</p>
  </details>
  <details>
  <summary><h3>E. Faktor penggerak laju retak: rasio tegangan R dan beban berlebih</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana beban puncak sesaat justru dapat memperlambat pertumbuhan retak untuk sementara waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh rasio tegangan R positif terhadap ΔK_th dan fenomena perlambatan retak akibat beban puncak sesaat (overload).</p>
  <h4>Poin bahasan</h4><p>Peningkatan rasio tegangan R menurunkan ambang batas ΔK_th dan mempercepat laju perambatan karena efek penutupan retak (crack closure) berkurang saat retak terus terbuka. Sebaliknya, sebuah siklus tarik puncak tunggal (tensile overload) meninggalkan zona tegangan sisa tekan di depan ujung retak yang secara sementara memperlambat pertumbuhan retak pada siklus berikutnya (rujukan utama: Callister &amp; Rethwisch (2018, §8.10)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan pembukaan retak K_op; rentang efektif ΔK_eff = K_max − K_op; perlambatan retak (crack growth retardation).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah layanan memiliki rasio R tinggi (tarik–tarik terus menerus). 2. Bila R tinggi, gunakan ΔK_th yang dikoreksi terhadap R. 3. Jangan mengandalkan efek Perlambatan overload sebagai pengaman desain karena bersifat sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sayap pesawat yang mengalami turbulensi kuat satu kali, zona plastis besar di ujung retak menjepit sisi retak sehingga laju perambatan melambat selama ribuan siklus penerbangan berikutnya. Latihan: Mengapa pengujian laboratorium beramplitudo konstan dengan R = 0 dapat bersifat non-konservatif bagi komponen bertekanan tinggi dengan R = 0,7?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan spektrum blok beban (Wheeler/Willenborg) berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 sebelum memasuki topik konsentrasi tegangan takik dan tegangan rata-rata pada Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap beban puncak mendadak selalu memperpendek umur retak tanpa memahami munculnya tegangan sisa tekan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konsentrasi Tegangan, Faktor Takik, dan Sensitivitas Takik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa geometri komponen nyata (lubang, alur pasak, bahu poros) menurunkan batas lelah secara tidak seragam tergantung jenis materialnya.</p>
  <details>
  <summary><h3>A. Perbedaan faktor takik teoretis K_t dan faktor takik lelah K_f</h3></summary>
  <p><strong>Catatan:</strong> Mengapa logam ulet sering tampak &#x27;kurang peka&#x27; terhadap takik tajam dibanding prediksi elastis K_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi K_t (elastis murni) dan K_f (rasio batas lelah eksperimen), serta menjelaskan alasan K_f ≤ K_t.</p>
  <h4>Poin bahasan</h4><p>Faktor konsentrasi tegangan geometris K_t dihitung dari teori elastisitas murni. Namun dalam uji kelelahan, rasio penurunan batas lelah akibat takik K_f = S_e(halus) / S_e(bertakik) hampir selalu lebih kecil daripada K_t. Hal ini terjadi karena luluh plastis mikro di akar takik dan gradien tegangan curam meredakan tegangan efektif di volume material kritis (rujukan utama: Callister &amp; Rethwisch (2018, §8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>K_t faktor geometri elastis; K_f faktor konsentrasi tegangan lelah; q sensitivitas takik (0 ≤ q ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan K_t dari tabel/kurva geometri (bahu poros, alur pasak, lubang). 2. Tentukan sensitivitas takik q dari data material dan jari-jari takik r. 3. Hitung K_f = 1 + q (K_t − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bahu poros memiliki K_t = 2,4 dan baja memiliki sensitivitas takik q = 0,75, maka faktor takik lelah menjadi K_f = 1 + 0,75×(2,4−1) = 2,05. Latihan: Hitung K_f jika poros identik dibuat dari besi tuang kelabu dengan q ≈ 0,15.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan tabel grafis Peterson lengkap untuk semua bentuk alur; hanya menjelaskan mekanisme dan contoh terhitung.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan K_t (Bab 3) dengan analisis umur komponen bertakik pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Membagi batas lelah secara kaku dengan K_t penuh untuk besi tuang kelabu yang penuh serpih grafit internal (q ≈ 0).</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas takik q sebagai fungsi kekuatan tarik dan jari-jari takik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja kekuatan ultra-tinggi sangat rapuh terhadap goresan mikro sedangkan baja lunak lebih toleran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tren kenaikan nilai sensitivitas takik q terhadap kekuatan tarik material σ_TS dan jari-jari akar takik r.</p>
  <h4>Poin bahasan</h4><p>Secara umum, material berkekuatan tinggi dan rapuh memiliki nilai q mendekati 1,0 sehingga kehilangan batas lelah hampir sebesar K_t penuh. Material ulet berkekuatan rendah memiliki q lebih kecil. Selain itu, bila jari-jari takik r sangat kecil (tajam), gradien tegangan sangat curam sehingga q justru menurun dibanding takik berjari-jari besar (Callister &amp; Rethwisch, 2018, §8.12) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Neuber √a (mm^(1/2)); persamaan taksiran Neuber q = 1 / (1 + √a / √r).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil konstanta Neuber √a yang bergantung pada σ_TS baja. 2. Substitusi jari-jari takik r dalam mm ke q = 1 / (1 + √a / √r). 3. Periksa tren bahwa kenaikan σ_TS menurunkan √a sehingga q mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu baja memiliki √a = 0,25 mm^(1/2) dan jari-jari fillet r = 1,0 mm, maka q = 1 / (1 + 0,25/1,0) = 0,80. Jika r diperkecil menjadi 0,25 mm (sehingga √r = 0,50 mm^(1/2)), q turun menjadi 1 / (1 + 0,25/0,50) ≈ 0,67 (walaupun K_t meningkat tajam sehingga K_f tetap naik!). Latihan: Hitung K_f bila K_t naik dari 2,0 ke 3,2 sementara q turun dari 0,80 ke 0,50.</p>
  <h4>Batas Cakupan</h4><p>Rumus Neuber adalah pendekatan empiris praktis untuk baja karbon/paduan dan tidak universal untuk polimer atau komposit.</p>
  <h4>Keterkaitan</h4><p>Menyokong Subbab 9A dan menjadi peringatan pada desain fillet poros Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyangka mengecilkan jari-jari takik selalu aman hanya karena angka sensitivitas q ikut mengecil — nilai K_t melonjak jauh lebih cepat.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kekasaran permukaan dan tegangan sisa terhadap inisiasi</h3></summary>
  <p><strong>Catatan:</strong> Setiap alur pahat bubut adalah ribuan mikrotakik paralel di permukaan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan faktor permukaan k_a untuk kondisi poles cermin, gerinda, bubut, canai panas, dan tempa.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan akibat proses pemesinan menghasilkan mikrotakik yang mempercepat nukleasi pita slip persisten. Baja berkekuatan tarik tinggi mengalami penurunan faktor permukaan k_a paling tajam ketika dibiarkan kasar (tempa/canai panas). Sebaliknya, proses finishing seperti penggerindaan halus atau pemolesan memperbaiki k_a secara signifikan (Callister &amp; Rethwisch, 2018, §8.12) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor permukaan k_a ≤ 1; kekasaran rata-rata R_a (μm); tegangan sisa tekan vs tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi proses manufaktur permukaan akhir komponen. 2. Evaluasi nilai k_a (mis. dipoles ≈ 1,0; dibubut lebih rendah; ditempa terendah terutama saat σ_TS tinggi). 3. Kalikan batas lelah spesimen S_e&#x27; dengan k_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja σ_TS = 1.200 MPa bila dipoles mungkin mempertahankan k_a ≈ 0,98, sedangkan kondisi hasil tempa kasar dapat menurunkan k_a di bawah 0,40 — sehingga keuntungan baja mahal hampir musnah. Latihan: Mengapa mengganti baja sedang ke baja berkekuatan dua kali lipat sering gagal meningkatkan umur lelah jika permukaan dibiarkan kasar?</p>
  <h4>Batas Cakupan</h4><p>Detail parameter mesin bubut dan kekasaran ISO dibahas pada rumpun Proses Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis takik Bab 9 sebelum digabung menjadi faktor Marin lengkap pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mendesain komponen berkekuatan sangat tinggi tanpa menyertakan spesifikasi kekasaran permukaan pada gambar kerja.</p>
  </details>
  <details>
  <summary><h3>D. Perlakuan pengerasan permukaan dan tegangan sisa tekan</h3></summary>
  <p><strong>Catatan:</strong> Shot peening, karburasi, dan nitriding sebagai perisai aktif terhadap retak permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembentukan tegangan sisa tekan di lapisan permukaan menaikkan batas lelah komponen secara drastis.</p>
  <h4>Poin bahasan</h4><p>Retak lelah dibuka oleh tegangan tarik. Perlakuan seperti shot peening (pemboman bola baja kecil), rolling fillet, karburasi, atau nitriding memicu tegangan sisa tekan (compressive residual stress) pada kedalaman ratusan mikrometer hingga beberapa milimeter. Sebelum retak dapat mulai terbuka, beban luar harus terlebih dahulu melampaui tegangan sisa tekan tersebut (Callister &amp; Rethwisch, 2018, §8.12) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sisa tekan σ_res &lt; 0; kedalaman lapisan tekan; relaksasi tegangan sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perkirakan profil tegangan lokal neto σ_neto = σ_beban + σ_res. 2. Karena σ_res bernilai negatif di permukaan, nilai σ_max tarik efektif turun. 3. Pastikan temperatur operasi tidak cukup tinggi untuk merelaksasi tegangan sisa tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pegas koil menerima σ_max = 600 MPa akibat beban kerja, tetapi proses shot peening menanam σ_res = −200 MPa di permukaan, tegangan tarik efektif permukaan turun menjadi 400 MPa. Latihan: Mengapa proses pengerasan permukaan kurang efektif jika komponen beroperasi terus-menerus pada 500 °C?</p>
  <h4>Batas Cakupan</h4><p>Prosedur kontrol intensitas Almen pada shot peening dan kimia atmosfer karburasi berada pada buku perlakuan panas.</p>
  <h4>Keterkaitan</h4><p>Sangat krusial untuk studi kasus pegas heliks pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggerindaan kasar terlalu dalam setelah shot peening hingga mengikis habis lapisan tegangan sisa tekan.</p>
  </details>
  <details>
  <summary><h3>E. Efek ukuran penampang dan jenis pembebanan terhadap gradien tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa poros besar berdiameter 100 mm memiliki batas lelah lebih rendah daripada spesimen 8 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab fisik faktor ukuran (k_b) dan perbedaan batas lelah antara lentur, aksial, dan puntir (k_c).</p>
  <h4>Poin bahasan</h4><p>Pada komponen berdiameter besar, volume material yang mengalami tegangan mendekati maksimum jauh lebih luas sehingga peluang menemukan cacat kritis meningkat (efek volume statistik). Selain itu, beban aksial murni menaruh seluruh penampang pada tegangan seragam maksimum (sehingga faktor beban k_c ≈ 0,85 dibanding lentur k_c = 1,0), sedangkan puntir murni menurunkan batas lelah geser (k_c ≈ 0,59) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor ukuran k_b; faktor pembebanan k_c; volume bertegangan tinggi V_95.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk lentur/puntir berputar, perkirakan penurunan k_b saat diameter d &gt; 8 mm. 2. Pilih k_c sesuai mode beban (lentur 1,0; aksial ~0,85; puntir ~0,59). 3. Gabungkan bersama k_a dalam estimasi S_e komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros baja berdiameter d = 50 mm mengalami lentur murni memiliki faktor ukuran lebih rendah (~0,80–0,85) dibanding spesimen uji laboratorium 8 mm, sehingga nilai S_e aktualnya harus dikurangi 15–20%. Latihan: Bandingkan mengapa uji tarik aksial murni memberikan S_e lebih rendah dibanding uji lentur putar pada diameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Persamaan koreksi ukuran empiris spesifik per standar mesin tidak diturunkan seluruhnya; fokus pada alasan fisik.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan seluruh faktor modifikasi permukaan, takik, dan ukuran ke Bab 10 (desain tegangan rata-rata &amp; Miner).</p>
  <h4>Kesalahan umum</h4><p>Menganggap data S_e spesimen kecil 8 mm berlaku langsung untuk poros turbin berdiameter 250 mm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tegangan Rata-rata, Kerusakan Kumulatif, dan Beban Bervariasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis siklus beramplitudo konstan R = −1 ke kondisi beban nyata yang memiliki tegangan rata-rata tarik serta blok beban bertingkat.</p>
  <details>
  <summary><h3>A. Kriteria Goodman, Gerber, dan Soderberg untuk tegangan rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menentukan margin keamanan ketika komponen mengalami beban bolak-balik disertai prategang tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan garis batas desain Soderberg, Goodman termodifikasi, dan parabola Gerber dalam merangkum efek tegangan rata-rata tarik σ_m.</p>
  <h4>Poin bahasan</h4><p>Tegangan rata-rata tarik (σ_m &gt; 0) mengurangi kapasitas amplitudo tegangan lelah yang diizinkan. Garis lurus Soderberg menghubungkan S_e ke σ_y (paling konservatif), Goodman menghubungkan S_e ke σ_TS (paling populer untuk baja getas–sedang), dan kurva parabola Gerber menghubungkan S_e ke σ_TS (lebih dekat ke rata-rata eksperimen material ulet) (rujukan utama: Callister &amp; Rethwisch (2018, §8.11–§8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan lelah n_f; amplitudo tegangan σ_a (MPa); tegangan rata-rata σ_m (MPa); batas lelah terkoreksi S_e (MPa); σ_TS (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan σ_m ≥ 0 (untuk tegangan rata-rata tekan, umumnya tidak dikoreksi konservatif). 2. Persamaan Goodman: σ_a/S_e + σ_m/σ_TS = 1/n_f. 3. Periksa pula garis luluh Langer (σ_a + σ_m ≤ σ_y / n_y) agar komponen tidak meluluh statik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen baja (S_e = 300 MPa, σ_TS = 800 MPa) bekerja pada σ_m = 200 MPa dan σ_a = 150 MPa. Menurut Goodman, 1/n_f = 150/300 + 200/800 = 0,75 sehingga n_f = 1,33. Latihan: Hitung faktor keamanan n_f menggunakan kriteria Soderberg jika batas luluh baja σ_y = 600 MPa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada tegangan aksial/lentur satu sumbu; kombinasi multiaxial tidak dirinci di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan parameter siklus Bab 7B dan faktor reduksi Marin Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai kriteria Goodman saja tanpa memeriksa apakah σ_a + σ_m telah melampaui batas luluh σ_y pada siklus pertama.</p>
  </details>
  <details>
  <summary><h3>B. Aturan kerusakan kumulatif Palmgren–Miner</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan fraksi umur lelah dari berbagai tingkat beban yang silih berganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks kerusakan kumulatif D dan sisa siklus beban menggunakan aturan linear Palmgren–Miner.</p>
  <h4>Poin bahasan</h4><p>Komponen mesin jarang beroperasi pada satu amplitudo konstan. Aturan Palmgren–Miner mengasumsikan bahwa setiap blok beban n_i pada tingkat tegangan dengan umur N_i menghabiskan fraksi umur n_i/N_i, dan kegagalan terjadi ketika jumlah total D = Σ(n_i/N_i) mencapai 1,0 (Callister &amp; Rethwisch, 2018, §8.11) (rujukan utama: Callister &amp; Rethwisch (2018, §8.11–§8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus terpakai n_i; umur siklus izin pada tegangan S_i sebesar N_i; indeks kerusakan kumulatif D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan spektrum beban menjadi blok-blok (S_i, n_i). 2. Baca umur N_i untuk masing-masing S_i dari kurva S–N (jika S_i &lt; S_e baja, fraksi umur = 0). 3. Hitung D = Σ(n_i / N_i); sisa kapasitas adalah 1 − D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros menempuh 20.000 siklus pada tegangan berumur N_1 = 80.000 dan 150.000 siklus pada tegangan berumur N_2 = 300.000. Total kerusakan D = 0,25 + 0,50 = 0,75, menyisakan 25% kapasitas umur. Latihan: Jika blok ketiga memberi tegangan berumur N_3 = 50.000, berapa siklus tambahan n_3 yang tersisa sebelum D = 1,0?</p>
  <h4>Batas Cakupan</h4><p>Aturan Miner mengabaikan efek urutan pembebanan (tinggi–rendah vs rendah–tinggi) sehingga secara eksperimen D gagal berkisar 0,7–2,2.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kurva S–N (Bab 7) ke skenario operasi nyata pada poros (Bab 16) dan pegas (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap urutan beban tidak pernah memengaruhi D; dalam praktik, beban tinggi diikuti rendah cenderung gagal lebih cepat (D &lt; 1).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh efek urutan beban dan batas penggunaan Miner</h3></summary>
  <p><strong>Catatan:</strong> Mengapa beban puncak awal yang diikuti beban ringan sering merusak lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan linearitas aturan Miner dan strategi konservatif saat merancang terhadap spektrum beban acak.</p>
  <h4>Poin bahasan</h4><p>Apabila komponen menerima blok beban tinggi di awal, retak mikro terinisiasi lebih cepat; selanjutnya blok beban rendah di sekitar atau sedikit di bawah batas lelah S_e semula dapat terus merambatkan retak tersebut. Karena itu, banyak standar desain menetapkan ambang D izin antara 0,3 hingga 0,5 untuk komponen kritis keselamatan (rujukan utama: Callister &amp; Rethwisch (2018, §8.11–§8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerusakan non-linear; faktor ambang kerusakan D_izin &lt; 1,0; rainflow counting (pengantar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah spektrum mencakup beban tinggi periodik yang mampu memicu inisiasi awal. 2. Gunakan batas aman D_izin ≤ 0,5 (atau 0,3 untuk komponen tanpa inspeksi rutin). 3. Dokumentasikan asumsi spektrum beban pada laporan umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gandar kendaraan berat yang sesekali menghantam lubang jalan, ambang desain Miner sering dibatasi D_izin = 0,5 untuk mengompensasi sebaran data dan urutan beban ekstrem. Latihan: Jelaskan mengapa tegangan sedikit di bawah S_e tetap bisa berbahaya setelah retak awal sudah terbentuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma pemrograman rainflow cycle counting maupun analisis kelelahan spektral domain frekuensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 10B dan terhubung ke filosofi keandalan Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kegagalan tepat di D = 1,00 secara deterministik tanpa mempertimbangkan ketidakpastian spektrum.</p>
  </details>
  <details>
  <summary><h3>D. Faktor reduksi termal dan beban getaran tak terduga</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kenaikan temperatur atau resonansi mempersempit margin kelelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh faktor temperatur (k_d) dan amplifikasi resonansi terhadap tegangan amplitudo efektif.</p>
  <h4>Poin bahasan</h4><p>Pada baja karbon, batas lelah stabil hingga sekitar 350–400 °C lalu menurun seiring penurunan kekuatan luluh dan munculnya mekanisme creep. Di sisi lain, frekuensi eksitasi mesin yang berimpit dengan frekuensi pribadi poros atau pegas menimbulkan resonansi yang melipatgandakan σ_a jauh di luar perhitungan beban statik (rujukan utama: Callister &amp; Rethwisch (2018, §8.11–§8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor temperatur k_d; frekuensi pribadi f_n (Hz); rasio redaman dan amplifikasi dinamik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa temperatur operasi T terhadap kurva kekuatan lelah vs T. 2. Bandingkan frekuensi putar f_eksitasi terhadap frekuensi pribadi f_n. 3. Pastikan rasio f_eksitasi / f_n berada jauh dari 1,0 (mis. &lt; 0,7 atau &gt; 1,4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pegas katup mesin beroperasi pada 3.000 rpm berpotensi mengalami surge (resonansi kumparan) bila frekuensi harmoniknya memicu f_n pegas, sehingga tegangan geser puncak melonjak dan mematahkan koil ujung. Latihan: Sebutkan dua tindakan mekanis untuk menggeser frekuensi pribadi pegas keluar dari rentang kerja.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran dinamik menyeluruh berada pada buku Getaran Mekanis; di sini hanya dibahas implikasinya terhadap σ_a.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 dengan interaksi lelah–creep pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan amplitudo beban selalu konstan berdasarkan torsi nominal motor tanpa memeriksa potensi harmonik getaran.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan kelelahan siklus rendah (LCF) dan siklus tinggi (HCF)</h3></summary>
  <p><strong>Catatan:</strong> Transisi dari domain tegangan elastis ke domain regangan plastis berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme, rezim siklus, dan parameter desain utama antara LCF (Coffin–Manson) dan HCF (Basquin).</p>
  <h4>Poin bahasan</h4><p>Pada HCF (N di atas 10⁵), deformasi total didominasi regangan elastis sehingga kurva tegangan S–N memadai. Pada LCF (N di bawah 10⁴–10⁵, seperti start–stop termal turbin atau pembebanan seismik), terjadi regangan plastis siklik nyata di setiap putaran sehingga pendekatan regangan–umur Coffin–Manson (Δε_p/2 = ε_f&#x27; (2N_f)^c) wajib digunakan (rujukan utama: Callister &amp; Rethwisch (2018, §8.11–§8.12)).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo regangan elastis ε_a,e dan plastis ε_a,p; siklus transisi N_t; eksponen keuletan lelah c (≈ −0,5 hingga −0,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah regangan puncak melampaui batas elastis σ_y/E. 2. Bila N_target &lt; 10⁴ dengan luluh berulang, pakai model regangan total ε_a = (σ_f&#x27;/E)(2N_f)^b + ε_f&#x27;(2N_f)^c. 3. Pilih material berkeuletan tinggi untuk LCF dan berkekuatan tinggi untuk HCF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bejana reaktor kimia yang dipanaskan dan didinginkan 2 kali sehari hanya mengalami ~7.300 siklus dalam 10 tahun (rezim LCF), sehingga ketahanan plastis material lebih menentukan dibanding S_e tinggi. Latihan: Tentukan apakah poros kipas 1.500 rpm dan pipa uap yang hidup-mati harian masuk kategori HCF atau LCF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian laboratorium regangan terkendali (ASTM E606, milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 10 dengan kelelahan termal pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai baja ultra-keras tetapi getas untuk aplikasi LCF yang membutuhkan penyerapan regangan plastis besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kelelahan Lingkungan, Termal, dan Fretting</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kondisi khusus ketika mekanisme lelah bersinergi dengan korosi, siklus pemanasan–pendinginan, atau gesekan mikro antar-permukaan.</p>
  <details>
  <summary><h3>A. Kelelahan korosi (corrosion fatigue) dan hilangnya batas lelah baja</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baja karbon di air laut tidak lagi memiliki garis mendatar pada kurva S–N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana media korosif menghapus endurance limit baja serta mempercepat inisiasi dan perambatan retak.</p>
  <h4>Poin bahasan</h4><p>Di lingkungan korosif seperti air laut atau uap asam, reaksi elektrokimia melarutkan puncak pita slip dan membentuk sumuran (pitting) yang menjadi pemusat tegangan tajam. Akibatnya, batas lelah mendatar baja menghilang sepenuhnya dan kurva S–N terus melandai ke bawah; frekuensi siklus rendah justru lebih merusak karena memberi waktu reaksi korosi lebih panjang (Callister &amp; Rethwisch, 2018, §8.12) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelelahan korosi; sumuran korosi (pit); efek frekuensi siklus f (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek keberadaan elektrolit atau kelembapan agresif. 2. Hilangkan asumsi umur tak terhingga untuk baja karbon tak terlindung. 3. Terapkan mitigasi: pelapisan penghalang, proteksi katodik, inhibitor, atau paduan tahan korosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja karbon di udara kering memiliki S_e ≈ 280 MPa, tetapi ketika terendam air laut beroksigen kekuatannya pada 10⁷ siklus dapat anjlok ke bawah 100 MPa. Latihan: Jelaskan mengapa peningkatan frekuensi putaran dari 1 Hz menjadi 50 Hz pada uji korosi lelah dapat meningkatkan jumlah siklus sebelum patah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kinetika elektrokimia polarisasi anodik/katodik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efek lingkungan Bab 6E dalam ranah kelelahan.</p>
  <h4>Kesalahan umum</h4><p>Memakai data S_e udara kering untuk merancang poros baling-baling kapal atau pipa lepas pantai tanpa pelindung korosi.</p>
  </details>
  <details>
  <summary><h3>B. Kelelahan termal akibat pemuaian terkekang</h3></summary>
  <p><strong>Catatan:</strong> Tegangan siklik lahir tanpa adanya gaya mekanis luar, cukup karena perubahan temperatur berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang tegangan termal pada batang terkekang dan menjelaskan mekanisme kelelahan termal pada siklus start–stop.</p>
  <h4>Poin bahasan</h4><p>Ketika komponen mengalami siklus pemanasan–pendinginan sementara pemuaiannya dikekang oleh struktur sekitar, muncul tegangan termal siklik sebesar σ = E α ΔT. Siklus ini berulang pada setiap start–stop mesin sehingga memicu retak permukaan (thermal cracking/heat checking) seperti pada manifold buang, cetakan cor, dan cakram rem (Callister &amp; Rethwisch, 2018, §8.12) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien muai termal linear α (°C⁻¹); modulus elastisitas E (MPa); selisih temperatur ΔT (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan derajat pengekangan ujung komponen (penuh: σ = E α ΔT). 2. Konversi satuan α dan ΔT agar tak berdimensi sehingga σ dalam MPa. 3. Bila σ mendekati atau melampaui σ_y, evaluasi sebagai kelelahan siklus rendah (LCF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja terkekang kaku (E = 207 GPa, α = 12×10⁻⁶ /°C) yang mengalami ΔT = 200 °C menanggung tegangan tekan-tarik termal σ = 207.000 × 12×10⁻⁶ × 200 = 496,8 MPa. Latihan: Hitung tegangan termal pada komponen aluminium (E = 69 GPa, α = 23×10⁻⁶ /°C) untuk ΔT = 150 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi perpindahan panas transien 3D pada komponen bergeometri kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan LCF (Bab 10E) menuju materi creep temperatur tinggi (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan termal dengan anggapan tidak ada gaya eksternal yang bekerja pada sambungan pipa panas.</p>
  </details>
  <details>
  <summary><h3>C. Kelelahan fretting pada sambungan press-fit dan baut</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran mikro berulang sebesar beberapa mikrometer dapat memotong setengah umur lelah poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala dan mekanisme kelelahan fretting pada antarmuka logam–logam yang bergetar.</p>
  <h4>Poin bahasan</h4><p>Fretting terjadi ketika dua permukaan yang dijepit rapat mengalami slip mikro (5–50 μm) akibat getaran atau lentur elastis. Gesekan mikro menghasilkan partikel oksida abrasif dan mikrotakik yang mempercepat inisiasi retak lelah secara drastis di lokasi sambungan press-fit, kursi bantalan, atau kepala baut (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo slip mikro δ (μm); koefisien gesek antarmuka μ; korosi fretting (serbuk merah Fe_2O_3 pada baja).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa lokasi sambungan jepit yang menerima beban lentur/getaran. 2. Identifikasi opsi mitigasi: tambah tekanan jepit (hilangkan slip), pisahkan permukaan dengan lapisan lunak/pelumas padat, atau lakukan shot peening pada dudukan. 3. Hindari perubahan penampang tajam tepat di tepi press-fit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rakitan roda dan as kereta api, retak lelah paling sering dimulai tepat beberapa milimeter di dalam tepi press-fit akibat kombinasi tegangan jepit tepi dan slip mikro fretting. Latihan: Mengapa pemberian alur pelepas tegangan (stress-relief groove) di dekat ujung hub press-fit membantu memperpanjang umur poros?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan keausan tribologi murni berada di luar cakupan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan bagi analisis kegagalan dudukan bantalan poros pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengendurkan baut agar tidak menekan poros akan mencegah fretting; justru hal itu memperbesar slip mikro.</p>
  </details>
  <details>
  <summary><h3>D. Kelelahan kontak bergulir (rolling contact fatigue) pada bantalan</h3></summary>
  <p><strong>Catatan:</strong> Berbeda dari lelah lentur, retak kontak justru sering lahir di bawah permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan munculnya tegangan geser maksimum sub-permukaan pada kontak Hertz dan kaitannya dengan spalling/pitting bantalan.</p>
  <h4>Poin bahasan</h4><p>Pada roda gigi dan bantalan gelinding, tekanan kontak lokal tinggi (tegangan Hertz) menimbulkan puncak tegangan geser tepat di bawah permukaan (kedalaman ~0,3–0,78 setengah lebar kontak). Retak lelah berawal di inklusi non-logam sub-permukaan tersebut lalu merambat naik menghasilkan pengelupasan serpih (spalling) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan kontak Hertz p_0 (MPa); tegangan geser maksimum sub-permukaan τ_max; pengelupasan (spalling/pitting).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kontak garis/titik melengkung berbeban tinggi. 2. Pastikan kebersihan baja tinggi (deoksidasi vakum) dan kekerasan permukaan cukup. 3. Jaga lapisan film pelumas elastohidrodinamik untuk menghindari kontak logam–logam langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja bantalan AISI 52100 yang dilebur ulang vakum (VIM/VAR) memiliki kadar oksida sangat rendah sehingga umur lelah kontak bergulirnya meningkat berkali-kali lipat dibanding baja komersial biasa. Latihan: Bandingkan lokasi inisiasi retak pada kelelahan lentur poros versus kelelahan kontak bergulir bantalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan elips kontak Hertz 3D maupun umur L_10 katalog bantalan (ranah Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman situs inisiasi alternatif di luar permukaan bebas (Bab 8B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelelahan selalu berawal di permukaan luar bahkan pada kontak gelinding murni.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan material dan pelapisan untuk ketahanan lelah lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip Ashby dan proteksi permukaan untuk menekan kerusakan sinergis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi material, finishing, dan perlindungan lingkungan yang tepat untuk komponen berbeban siklik.</p>
  <h4>Poin bahasan</h4><p>Pemilihan material tahan lelah memadukan batas lelah tinggi (S_e), sensitivitas takik rendah, ketangguhan retak memadai, dan ketahanan lingkungan. Dalam desain poros dan pegas, baja paduan rendah berbutir halus hasil perlakuan panas serta pelapisan pelindung korosi sering lebih ekonomis dibanding paduan eksotik mahal (Ashby, 2016, Bab 4 &amp; Bab 6) (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Ashby batas lelah spesifik S_e/ρ; perlindungan katodik; lapisan komposit/polimer penghalang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rumuskan lingkungan dominan (udara kering, air laut, temperatur tinggi). 2. Seleksi material berdasar S_e (atau S_f pada N target) yang telah dikoreksi lingkungan. 3. Verifikasi kemudahan proses shot peening atau pelapisan tanpa memicu penggetasan hidrogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pegas suspensi otomotif di jalan raya bersalju (paparan garam), baja pegas berpelapis epoksi tebal lebih tahan terhadap kelelahan korosi dibanding baja polos yang mudah berkarat. Latihan: Bandingkan trade-off penggunaan baja tahan karat austenitik vs baja pegas berlapis untuk pegas bekerja di lingkungan lembap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rincian formulasi cat industri atau standar ketahanan kabut garam ASTM B117.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kelelahan (Bab 7–11) dan bersiap masuk ke bagian ketiga buku: Creep (Bab 12–15).</p>
  <h4>Kesalahan umum</h4><p>Memilih pelapisan krom elektroplating keras pada baja kekuatan tinggi tanpa baking pelepas hidrogen dan tanpa memperhitungkan retak mikro lapisan krom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Creep pada Temperatur Tinggi: Tiga Tahap Deformasi Lambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka bagian ketiga buku: mengapa logam dan polimer memanjang terus-menerus di bawah beban tetap apabila temperatur cukup tinggi.</p>
  <details>
  <summary><h3>A. Definisi creep, temperatur homolog, dan peran difusi atomik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa batas temperatur 0,4 T_m menjadi garis pemisah rezim elastis dan rezim creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena creep serta alasan termodinamika mengapa difusi menjadi aktif pada temperatur homolog T/T_m ≥ 0,4.</p>
  <h4>Poin bahasan</h4><p>Creep adalah deformasi plastis permanen yang berlangsung lambat sebagai fungsi waktu di bawah beban konstan jauh di bawah σ_y. Pada temperatur T di bawah 0,4 T_m, atom terikat kuat di kisi sehingga difusi lambat; di atas 0,4 T_m (dalam Kelvin), mobilitas kekosongan (vacancy) meningkat eksponensial memungkinkan dislokasi memanjat rintangan dan batas butir saling bergeser (Callister &amp; Rethwisch, 2018, §8.13) (rujukan utama: Callister &amp; Rethwisch (2018, §8.13–§8.14)).</p>
  <h4>Definisi &amp; notasi</h4><p>Temperatur homolog T_h = T / T_m (wajib skala Kelvin); tegangan konstan σ; waktu layanan t.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi temperatur operasi dan titik leleh material ke Kelvin (K = °C + 273,15). 2. Hitung T_h = T / T_m. 3. Jika T_h ≥ 0,4, wajib lakukan analisis creep dan pecah creep (stress rupture).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Timbal (T_m = 600 K) mengalami T_h = 298 / 600 = 0,50 pada suhu ruang sehingga memuai/melorot sendiri oleh beratnya, sedangkan tungsten (T_m = 3.695 K) baru memasuki rezim creep pada suhu di atas ~1.200 °C. Latihan: Tentukan temperatur minimum (°C) mulai aktifnya creep pada paduan nikel dengan T_m = 1.650 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas viscoelastic creep polimer secara mendalam selain perbandingan kualitatif singkat.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peta temperatur Bab 1C dan membuka uraian kurva creep tiga tahap Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio temperatur homolog menggunakan derajat Celsius sehingga angka T_h meleset tajam.</p>
  </details>
  <details>
  <summary><h3>B. Kurva creep tiga tahap: primer, sekunder, dan tersier</h3></summary>
  <p><strong>Catatan:</strong> Kompetisi pengerasan regangan dan pelunakan termal sepanjang umur layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan kurva regangan terhadap waktu ε(t) dan menjelaskan keseimbangan mekanisme pada setiap tahap creep.</p>
  <h4>Poin bahasan</h4><p>Kurva creep khas dimulai dengan regangan elastis sesaat ε_0, diikuti Tahap I (creep primer/transien) di mana laju regangan menurun karena pengerasan regangan mendominasi. Pada Tahap II (creep sekunder/tunak), laju regangan ε̇_s konstan akibat kesetimbangan antara pengerasan regangan dan pemulihan termal. Pada Tahap III (creep tersier), laju regangan melonjak hingga pecah akibat penyusutan penampang, kavitasi batas butir, dan koalesensi rongga (Callister &amp; Rethwisch, 2018, §8.13) (rujukan utama: Callister &amp; Rethwisch (2018, §8.13–§8.14)).</p>
  <h4>Definisi &amp; notasi</h4><p>ε_0 regangan sesaat; ε̇_s = dε/dt laju creep tunak (s⁻¹ atau jam⁻¹); t_r waktu pecah (rupture lifetime).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca nilai regangan awal ε_0 dan kemiringan garis lurus Tahap II untuk mendapatkan ε̇_s. 2. Gunakan ε̇_s untuk menaksir regangan tambahan pada waktu t: ε ≈ ε_0 + ε̇_s · t (selama masih di Tahap II). 3. Periksa batas t &lt; t_r dengan margin aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sudu turbin berjarak bebas 1,5 mm ke casing dan panjang 150 mm (batas regangan 1% = 0,01) memiliki ε̇_s = 2×10⁻⁷ /jam, maka batas kontak tercapai dalam t ≈ 0,01 / 2×10⁻⁷ = 50.000 jam (~5,7 tahun). Latihan: Gambarkan secara naratif bagaimana bentuk kurva creep berubah ketika beban tegangan σ dinaikkan pada temperatur konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas model matematis kontinu kerusakan Kachanov–Rabotnov untuk tahap tersier.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung Bab 13 (mekanisme mikro) dan Bab 14 (ekstrapolasi Larson–Miller).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan laju creep konstan berlaku selamanya hingga t = t_r; tahap tersier mempercepat regangan secara drastis sebelum pecah.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh tegangan dan temperatur terhadap laju creep tunak</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kenaikan kecil 20 °C dapat memotong separuh umur komponen panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan hukum pangkat–Arrhenius untuk menilai sensitivitas laju creep ε̇_s terhadap tegangan σ dan temperatur T.</p>
  <h4>Poin bahasan</h4><p>Laju creep sekunder mengikuti hubungan ε̇_s = K_2 σ^n exp[−Q_c / (R T)], dengan n eksponen tegangan (biasanya 3–8 untuk logam), Q_c energi aktivasi creep (sering mendekati energi aktivasi difusi diri), dan R konstanta gas universal (8,314 J/mol·K). Karena temperatur berada pada eksponen negatif 1/T, sedikit kenaikan temperatur melaju sangat cepat memendekkan umur pecah t_r (rujukan utama: Callister &amp; Rethwisch (2018, §8.13–§8.14)).</p>
  <h4>Definisi &amp; notasi</h4><p>K_2 konstanta material; n eksponen tegangan; Q_c energi aktivasi creep (J/mol); R = 8,314 J/(mol·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan T dalam Kelvin dan satuan Q_c serta R konsisten (J/mol). 2. Untuk membandingkan dua temperatur T_1 dan T_2 pada tegangan tetap: ln(ε̇_2 / ε̇_1) = (−Q_c/R)(1/T_2 − 1/T_1). 3. Untuk membandingkan dua tegangan σ_1 dan σ_2 pada T tetap: ε̇_2 / ε̇_1 = (σ_2 / σ_1)^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paduan logam dengan Q_c = 250 kJ/mol bekerja pada 900 K. Jika suhu naik 30 K menjadi 930 K, rasio laju creep adalah exp[(250.000/8,314)(1/900 − 1/930)] = exp(1,078) ≈ 2,94 kali lebih cepat! Latihan: Jika eksponen tegangan n = 5 dan tegangan pipa uap naik 15%, berapa kali lebih cepat laju creep sekundernya?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada mekanisme dislokasi tunggal; perpindahan rezim mekanisme mengubah nilai n dan Q_c.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 12B dengan parameter waktu–temperatur Larson–Miller (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan temperatur 20–30 °C pada sistem turbin atau ketel sebagai perubahan sepele terhadap umur creep.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan batas creep (laju regangan) dan pecah creep (stress rupture)</h3></summary>
  <p><strong>Catatan:</strong> Kapan desain dikendalikan oleh kelonggaran dimensi dan kapan dikendalikan oleh bahaya pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kriteria desain berbasis batas regangan creep (mis. 1% dalam 100.000 jam) versus batas pecah creep (t_r).</p>
  <h4>Poin bahasan</h4><p>Pada komponen berjarak bebas presisi seperti sudu turbin gas dan rotor generator, regangan kecil saja (0,2–1%) sudah menyebabkan gesekan fatal terhadap casing sehingga desain dibatasi oleh ε̇_s. Sebaliknya, pada tabung pemanas ketel uap yang memiliki kelonggaran ruang cukup, kriteria utamanya adalah mencegah pecah dinding selama 100.000 jam (stress rupture) (rujukan utama: Callister &amp; Rethwisch (2018, §8.13–§8.14)).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas regangan izin ε_izin; waktu hingga pecah t_r; hubungan empiris Monkman–Grant ε̇_s^m · t_r = C_MG.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi batas fisik komponen: clearance ketat (batas regangan) atau batas tekanan (batas pecah). 2. Evaluasi umur berdasarkan kedua kriteria lalu ambil nilai terkecil. 3. Manfaatkan data uji dipercepat (temperatur lebih tinggi) dengan ekstrapolasi hati-hati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tabung pemanas beroperasi aman selama 100.000 jam terhadap pecah (stress rupture), tetapi mungkin sudah memuai 3% — hal ini bisa diterima untuk pipa luar namun tidak dapat diterima untuk sudu turbin. Latihan: Tentukan kriteria creep paling dominan untuk baut flensa uap panas yang harus menjaga gaya jepit tetap rapat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur laboratorium uji creep jangka panjang ASTM E139.</p>
  <h4>Keterkaitan</h4><p>Mempertegas kaitan keandalan dimensi dengan materi relaksasi tegangan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan umur pecah t_r sebagai waktu aman penuh tanpa memeriksa deformasi plastis yang sudah merusak celah mesin.</p>
  </details>
  <details>
  <summary><h3>E. Relaksasi tegangan pada baut dan pegas temperatur tinggi</h3></summary>
  <p><strong>Catatan:</strong> Versi &#x27;cermin&#x27; creep ketika regangan dijaga konstan sehingga gaya jepit perlahan menghilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena relaksasi tegangan pada pengikat bertegangan awal tinggi di lingkungan panas.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari creep beban konstan, baut flensa uap atau pegas panas bekerja pada total regangan konstan (ε_total = ε_e + ε_c = konstan). Seiring waktu, sebagian regangan elastis berubah menjadi regangan creep plastis sehingga tegangan tarik/gaya jepit baut meluruh secara eksponensial dan dapat memicu kebocoran gasket (rujukan utama: Callister &amp; Rethwisch (2018, §8.13–§8.14)).</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan elastis ε_e = σ/E; regangan creep ε_c; relaksasi tegangan dσ/dt = −E ε̇_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa ε_total tetap sehingga dε_e/dt = −dε_c/dt. 2. Identifikasi komponen pra-beban panas (baut flensa, pegas katup panas). 3. Jadwalkan pengencangan ulang (re-torquing) atau ganti dengan paduan super tahan relaksasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baut baja karbon biasa pada flensa pipa uap 450 °C kehilangan sebagian besar gaya jepitnya dalam beberapa ribu jam akibat relaksasi, sehingga memicu kebocoran uap. Latihan: Jelaskan perbedaan kondisi batas antara creep pada batang gantung beban dan relaksasi tegangan pada baut flensa.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan diferensial relaksasi non-linear penuh tidak dirinci di buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan mekanisme creep Bab 12 dengan aplikasi praktis pada pegas Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira baut yang tidak memanjang di luar flensa tidak mungkin mengalami kerusakan creep padahal gaya jepitnya sudah hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mekanisme Mikro Deformasi Creep dan Kavitasi Batas Butir</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan apa yang terjadi di tingkat atomik dan batas butir selama creep berlangsung, serta bagaimana peta mekanisme deformasi memandu rekayasa paduan.</p>
  <details>
  <summary><h3>A. Creep dislokasi (power-law creep) melalui panjat dislokasi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana difusi kekosongan memampukan dislokasi melompati rintangan presipitat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme climb-plus-glide yang mendominasi creep logam pada tegangan menengah hingga tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada suhu rendah, dislokasi yang terhadang oleh presipitat atau dislokasi lain akan tertahan (pengerasan regangan). Pada T ≥ 0,4 T_m, atom dapat berdifusi meninggalkan atau mengisi tepi ekstra bidang atom sehingga dislokasi memanjat (climb) ke bidang slip baru yang bebas lalu meluncur (glide). Proses ini menghasilkan eksponen tegangan n ≈ 3–8 (Callister &amp; Rethwisch, 2018, §8.15) (rujukan utama: Callister &amp; Rethwisch (2018, §8.15); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjat dislokasi (dislocation climb); difusi kisi (bulk diffusion); eksponen tegangan n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kisaran tegangan normalisasi σ/G (biasanya 10⁻⁴ hingga 10⁻²). 2. Cocokkan eksponen tegangan hasil uji: n ≈ 3–8 menandakan dominasi climb–glide. 3. Hambat climb dengan partikel oksida stabil (ODS) atau paduan super γ&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Superaloi berbasis nikel menggunakan presipitat koheren fase γ&#x27; (Ni_3Al) berfraksi volume tinggi yang secara efektif menjepit dislokasi dan menahan laju panjat dislokasi hingga 1.000 °C. Latihan: Mengapa energi aktivasi creep dislokasi Q_c sangat dekat dengan energi aktivasi difusi diri logam induk?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemodelan dinamika dislokasi diskrit 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme utama yang kontras dengan creep difusional tegangan rendah (Subbab 13B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dislokasi dapat melompati rintangan dengan energi panas saja tanpa peran aliran kekosongan difusional.</p>
  </details>
  <details>
  <summary><h3>B. Creep difusional: Nabarro–Herring versus Coble</h3></summary>
  <p><strong>Catatan:</strong> Aliran atom langsung tanpa gerak dislokasi pada tegangan sangat rendah dan temperatur tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur difusi dan sensitivitas ukuran butir antara mekanisme creep Nabarro–Herring dan creep Coble.</p>
  <h4>Poin bahasan</h4><p>Pada tegangan sangat rendah (σ/G di bawah 10⁻⁴), atom berdifusi dari sisi butir yang tertekan menuju sisi yang tertarik sehingga butir memanjang. Creep Nabarro–Herring berlangsung melalui difusi dalam kisi (ε̇ ∝ 1/d²), sedangkan creep Coble berlangsung menyusuri batas butir (ε̇ ∝ 1/d³) dan dominan pada temperatur sedikit lebih rendah karena energi aktivasi batas butir lebih kecil (rujukan utama: Callister &amp; Rethwisch (2018, §8.15); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran butir d; energi aktivasi kisi Q_L vs batas butir Q_gb; eksponen tegangan linear n = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ketergantungan ukuran butir: Coble (d⁻³) jauh lebih peka terhadap butir halus dibanding Nabarro–Herring (d⁻²). 2. Untuk menahan creep temperatur tinggi, perbesar ukuran butir (d besar) atau hilangkan batas butir melintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar diameter butir d sebesar 3 kali lipat akan menurunkan laju creep Nabarro–Herring menjadi 1/9 dan laju creep Coble menjadi 1/27 dari semula. Latihan: Bandingkan mengapa butir halus menguntungkan pada suhu ruang (Hall–Petch) tetapi merugikan pada rezim creep temperatur tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan konstanta geometris eksak persamaan difusi Nabarro–Herring dan Coble.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme Subbab 13A dan memotivasi teknologi kristal tunggal pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan prinsip penghalusan butir secara membabi buta pada komponen turbin panas yang bekerja di rezim creep difusional.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran batas butir dan pembentukan rongga tahap tersier</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pergerakan batas butir melahirkan kavitasi mikro yang berujung patah intergranular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proses grain boundary sliding (GBS), nukleasi rongga pada titik temu tiga butir, dan koalesensi menjadi retak creep.</p>
  <h4>Poin bahasan</h4><p>Pada temperatur tinggi, batas butir melemah sehingga butir-butir dapat saling bergeser (GBS). Konsentrasi tegangan di titik temu tiga butir (triple junction) atau di sekitar partikel karbida batas butir memicu pembentukan rongga mikro (void). Selama tahap tersier, rongga-rongga ini menyambung menjadi retak intergranular yang memangkas luas penampang beban efektif hingga komponen pecah (rujukan utama: Callister &amp; Rethwisch (2018, §8.15); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Grain boundary sliding (GBS); triple junction; kavitasi batas butir (creep cavitation).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali batas butir yang berorientasi tegak lurus sumbu tarik utama sebagai lokasi paling rentan membuka rongga. 2. Gunakan penguatan batas butir (mis. boron/zirkonium dalam jumlah jejak) atau bentuk butir memanjang searah tarik. 3. Hindari tegangan sisa tinggi dari pengelasan yang mempercepat kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pipa uap baja paduan rendah Cr–Mo yang beroperasi puluhan tahun, inspeksi metalografi replika digunakan untuk mendeteksi mulai tumbuhnya rongga creep terisolasi sebelum membentuk retak mikro kontinu. Latihan: Mengapa menghilangkan batas butir yang tegak lurus arah tarik pada sudu turbin memperpanjang umur pecah creep?</p>
  <h4>Batas Cakupan</h4><p>Teknik pengambilan metalografi replika lapangan dibahas di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan patah intergranular (Bab 2C) dengan tahap tersier kurva creep (Bab 12B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan ketahanan tahap tersier hanya akibat pengecilan penampang geometris tanpa peran kavitasi internal.</p>
  </details>
  <details>
  <summary><h3>D. Peta mekanisme deformasi (Ashby maps) sebagai kompas operasi</h3></summary>
  <p><strong>Catatan:</strong> Satu diagram yang merangkum rezim elastis, plastisitas dislokasi, power-law creep, dan difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca peta mekanisme deformasi pada koordinat tegangan ternormalisasi (σ/G) terhadap temperatur homolog (T/T_m).</p>
  <h4>Poin bahasan</h4><p>Peta mekanisme deformasi yang dipopulerkan M. F. Ashby menampilkan bidang dominasi masing-masing mekanisme deformasi beserta garis kontur laju regangan konstan ε̇ (Ashby, 2016, Bab 4). Dengan menaruh titik operasi komponen (T/T_m, σ/G), insinyur langsung mengetahui apakah harus memperkuat kisi, memperbesar ukuran butir, atau mengganti paduan berbasis logam bertitik leleh lebih tinggi (rujukan utama: Callister &amp; Rethwisch (2018, §8.15); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser ternormalisasi σ/G; temperatur homolog T/T_m; garis kontur laju regangan ε̇ konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung T/T_m (dalam Kelvin) dan σ/G (dengan G modulus geser material pada T). 2. Plot titik (T/T_m, σ/G) pada peta deformasi logam terkait. 3. Baca mekanisme dominan dan perkiraan orde laju regangan ε̇.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila titik operasi sebuah pipa berada di bidang Coble creep, langkah paling efektif adalah memperbesar ukuran butir; jika berada di bidang power-law creep, penambahan presipitat stabil penghambat dislokasi lebih efektif. Latihan: Jelaskan informasi praktis apa yang diperoleh dari garis kontur laju regangan pada peta Ashby.</p>
  <h4>Batas Cakupan</h4><p>Peta berlaku untuk ukuran butir tertentu yang tertulis pada judul diagram; perubahan ukuran butir menggeser batas bidang.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh mekanisme Subbab 13A–13C dalam satu alat pandang rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Membaca sumbu vertikal peta Ashby sebagai tegangan absolut (MPa) tanpa menormalisasi terhadap modulus geser G.</p>
  </details>
  <details>
  <summary><h3>E. Strategi metalurgi tahan creep: titik leleh, butir besar, dan kristal tunggal</h3></summary>
  <p><strong>Catatan:</strong> Rekayasa sudu turbin gas modern dari pengecoran ekuaksial hingga kristal tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan struktural paduan ekuaksial, solidifikasi terarah (columnar), dan kristal tunggal (single crystal) untuk menahan creep.</p>
  <h4>Poin bahasan</h4><p>Ketahanan creep menuntut titik leleh tinggi (T_m besar agar T/T_m kecil), modulus elastisitas tinggi, koefisien difusi rendah, dan minim batas butir melintang. Teknologi sudu turbin berevolusi dari cor ekuaksial (batas butir acak), ke solidifikasi terarah (hanya batas butir sejajar sumbu tarik), hingga kristal tunggal (nol batas butir) yang mampu menoleransi suhu gas ratusan derajat lebih tinggi (Callister &amp; Rethwisch, 2018, §8.16) (rujukan utama: Callister &amp; Rethwisch (2018, §8.15); Ashby (2016, Bab 4)).</p>
  <h4>Definisi &amp; notasi</h4><p>Solidifikasi terarah (DS); kristal tunggal (SX); penguatan presipitat γ&#x27; dan dispersi oksida.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan pilihan strategi dari termurah ke termahal sesuai suhu operasi. 2. Hitung peningkatan T/T_m yang dicapai dengan mengganti baja paduan ke superaloi berbasis nikel/kobalt. 3. Evaluasi trade-off biaya manufaktur versus efisiensi termodinamika turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghilangkan batas butir melintang pada sudu turbin pesawat dengan pengecoran kristal tunggal menghilangkan risiko kavitasi batas butir sekaligus memungkinkan suhu masuk turbin yang jauh lebih efisien. Latihan: Mengapa superaloi kristal tunggal tidak perlu diberi unsur penguat batas butir seperti boron dan karbon dalam jumlah sebanyak cor ekuaksial?</p>
  <h4>Batas Cakupan</h4><p>Rincian proses pengecoran investasi tungku vakum berada pada ranah Proses Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka metode ekstrapolasi umur desain pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu-satunya cara mencegah creep adalah menaikkan tegangan luluh suhu ruang material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ekstrapolasi Data Creep dan Parameter Larson–Miller</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjawab dilema uji creep: bagaimana memastikan pipa pembangkit aman selama 100.000 jam (&gt; 11 tahun) tanpa harus mengujinya selama 11 tahun di laboratorium.</p>
  <details>
  <summary><h3>A. Tantangan pengujian jangka panjang dan prinsip percepatan temperatur</h3></summary>
  <p><strong>Catatan:</strong> Menukar waktu pengujian yang panjang dengan kenaikan temperatur uji yang terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan perlunya metode ekstrapolasi waktu–temperatur serta syarat validitas fisik agar mekanisme tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Komponen pembangkit listrik dan kilang dirancang hidup 100.000 jam (~11,4 tahun), sedangkan pengujian laboratorium praktis hanya berlangsung ratusan hingga beberapa ribu jam. Prinsip ekstrapolasi mempercepat proses difusi dengan menaikkan temperatur uji (atau tegangan) selama mekanisme deformasi dan stabilitas fasa mikrostruktur tetap sama dengan kondisi layanan (rujukan utama: Callister &amp; Rethwisch (2018, §8.15)).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji creep dipercepat; waktu ekstrapolasi; kestabilan mikrostruktur fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan uji pecah creep pada temperatur lebih tinggi dari layanan untuk mendapatkan t_r dalam 100–3.000 jam. 2. Pastikan tidak terjadi perubahan fasa atau oksidasi ekstrem yang tidak muncul di suhu operasi. 3. Gunakan parameter komposit untuk memproyeksikan umur layanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengujian baja pada 620 °C selama 500 jam dapat dipakai untuk menaksir perilaku pada 550 °C selama puluhan ribu jam hanya bila struktur karbida tidak berubah fase di antara kedua suhu tersebut. Latihan: Sebutkan satu risiko teknis besar jika temperatur uji dipercepat dinaikkan terlalu ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode alternatif Sherby–Dorn atau Manson–Haferd secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penggunaan parameter Larson–Miller pada Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi data uji 10 jam langsung ke prediksi umur 100.000 jam (lompatan 4 orde besaran) tanpa validasi.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan perhitungan parameter Larson–Miller (LMP)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan temperatur T dan waktu pecah t_r ke dalam satu sumbu kurva induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter Larson–Miller (P) dari temperatur absolut T dan waktu pecah t_r serta menyelesaikan umur sisa t_r.</p>
  <h4>Poin bahasan</h4><p>Parameter Larson–Miller dirumuskan sebagai P = T (C + log₁₀ t_r), dengan T dalam Kelvin, t_r dalam jam, dan C adalah konstanta material (umumnya C ≈ 20 untuk banyak baja dan superaloi). Seluruh data uji dari berbagai temperatur dan waktu pada material yang sama dapat disatukan menjadi satu kurva induk (master curve) tegangan logaritmik terhadap P (Callister &amp; Rethwisch, 2018, §8.15) (rujukan utama: Callister &amp; Rethwisch (2018, §8.15)).</p>
  <h4>Definisi &amp; notasi</h4><p>P (atau LMP) dalam satuan K (sering ditulis dalam skala ×10³ K); T temperatur absolut (K); t_r waktu pecah (jam); konstanta C (biasanya 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi temperatur operasi ke Kelvin: T = T_C + 273,15. 2. Hitung P = T · (C + log₁₀ t_r). 3. Untuk mencari waktu pecah t_r dari nilai P kurva induk: log₁₀ t_r = (P / T) − C, lalu t_r = 10^(hasil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada T = 800 °C (1.073,15 K), t_r = 10.000 jam, dan C = 20, parameter Larson–Miller adalah P = 1.073,15 × (20 + 4) / 1.000 = 25,76 × 10³ K. Latihan: Bila suhu operasi komponen dinaikkan menjadi 850 °C pada tegangan (nilai P) yang sama, hitung estimasi waktu pecah t_r barunya!</p>
  <h4>Batas Cakupan</h4><p>Nilai C = 20 adalah pendekatan praktis; desain kritis harus memakai nilai C spesifik hasil regresi material yang diuji.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi langsung persamaan Arrhenius Bab 12C untuk keperluan prediksi umur.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan temperatur dalam derajat Celsius atau memakai logaritma natural (ln) menggantikan log₁₀.</p>
  </details>
  <details>
  <summary><h3>C. Membaca kurva induk tegangan versus LMP untuk pemilihan material</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketahanan panas baja karbon, baja Cr–Mo, baja tahan karat, dan superaloi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasi kurva induk log(σ) versus LMP untuk memilih kelas paduan terbaik pada pasangan suhu–umur tertentu.</p>
  <h4>Poin bahasan</h4><p>Pada grafik tegangan terhadap LMP, semakin tinggi posisi kurva ke arah kanan atas, semakin tinggi ketahanan creep paduan tersebut. Pada tegangan operasi tertentu, baja karbon hanya sanggup bekerja pada LMP rendah, baja Cr–Mo pada LMP menengah, dan superaloi berbasis nikel mampu bertahan hingga LMP di atas 27–30×10³ K (rujukan utama: Callister &amp; Rethwisch (2018, §8.15)).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva induk (master curve); nilai LMP batas layanan; margin suhu/tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kebutuhan LMP desain dari target suhu layanan dan t_r = 100.000 jam. 2. Tarik garis vertikal pada kurva induk untuk membaca tegangan pecah izin masing-masing paduan. 3. Bagi tegangan tersebut dengan faktor keamanan sesuai kode desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk layanan 550 °C (823,15 K) selama 100.000 jam (log₁₀ = 5, C = 20), dibutuhkan LMP = 823,15 × 25 / 1.000 = 20,58 × 10³ K. Pada LMP ini, baja paduan Cr–Mo masih memiliki kekuatan jauh lebih baik dibanding baja karbon polos. Latihan: Hitung LMP desain untuk sudu turbin yang harus bertahan 25.000 jam pada 900 °C (C = 20).</p>
  <h4>Batas Cakupan</h4><p>Kurva induk literatur biasanya hanya menggambarkan data rata-rata (median) sehingga tetap butuh batas bawah statistik.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan LMP Subbab 14B dengan kriteria seleksi material Ashby pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua material dengan LMP sama otomatis memiliki sifat ketahanan oksidasi atau korosi panas yang setara.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian ekstrapolasi: penuaan mikrostruktur dan oksidasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kurva induk dapat meleset terlalu optimistis pada layanan jangka sangat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fenomena degradasi mikrostruktur (pengkasaran karbida, fase sigma) dan oksidasi yang menyimpangkan prediksi LMP.</p>
  <h4>Poin bahasan</h4><p>Ekstrapolasi LMP mengasumsikan struktur mikro stabil. Dalam kenyataan ratusan ribu jam, partikel karbida dapat mengkasar (coarsening), fase rapuh sigma dapat terbentuk pada baja tahan karat, dan lapisan oksida permukaan bisa menipiskan penampang dinding pipa. Faktor-faktor ini menyebabkan umur aktual lebih pendek dari ekstrapolasi garis lurus ideal (rujukan utama: Callister &amp; Rethwisch (2018, §8.15)).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengkasaran presipitat (Ostwald ripening); fase getas sigma; kehilangan tebal akibat oksidasi/scaling.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa batas suhu maksimum ketahanan oksidasi paduan. 2. Gunakan korosi/oksidasi allowance pada ketebalan dinding awal. 3. Evaluasi data batas bawah 95% atau aturan konservatif kode (mis. ASME) untuk menentukan tegangan izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja Cr–Mo yang beroperasi melampaui suhu batas oksidasi uap akan mengalami penipisan dinding bertahap sehingga tegangan aktual σ = pr/t meningkat perlahan dan mempercepat masuk ke tahap tersier. Latihan: Jelaskan mengapa kenaikan tegangan akibat penipisan oksidasi membuat aturan LMP konstan-tegangan menjadi tidak konservatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kinetika oksidasi parabolik Wagner secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Subbab 14B–14C sebelum memasuki sinergi lelah–creep pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan hasil perhitungan LMP sebagai jaminan eksak umur tanpa margin keamanan dan inspeksi berkala.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Robinson untuk umur creep pada blok temperatur bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Padanan aturan Miner ketika komponen panas mengalami fluktuasi suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi umur creep kumulatif ketika komponen beroperasi pada beberapa kombinasi tegangan dan temperatur berbeda.</p>
  <h4>Poin bahasan</h4><p>Bila komponen pembangkit mengalami lonjakan temperatur sementara (overheating excursion), umur creep yang terkuras dapat dijumlahkan memakai aturan fraksi umur Robinson: Σ(t_i / t_r,i) = 1, di mana t_i adalah lama operasi pada kondisi i dan t_r,i adalah umur pecah creep pada kondisi i tersebut. Karena t_r turun sangat tajam saat suhu naik, lonjakan singkat dapat menghabiskan porsi umur besar (rujukan utama: Callister &amp; Rethwisch (2018, §8.15)).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi umur creep D_c = Σ(t_i / t_r,i); kondisi overheating sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah riwayat operasi menjadi beberapa periode (T_i, σ_i, t_i). 2. Cari t_r,i masing-masing periode memakai LMP atau kurva induk. 3. Jumlahkan D_c = Σ(t_i / t_r,i) dan evaluasi sisa umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pipa dirancang hidup 100.000 jam pada 550 °C (t_r = 100.000 jam), lalu sempat mengalami lonjakan 600 °C selama hanya 1.000 jam (di mana t_r turun menjadi 4.000 jam). Lonjakan 1% waktu tersebut langsung menghabiskan 1.000/4.000 = 25% total umur pipa! Latihan: Jika pipa telah beroperasi 40.000 jam pada 550 °C plus lonjakan 600 °C tersebut, berapa fraksi umur sisa D_sisa?</p>
  <h4>Batas Cakupan</h4><p>Aturan fraksi umur bersifat linear dan mengabaikan efek urutan suhu maupun interaksi lelah–creep.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan aturan Miner (Bab 10B) untuk kelelahan mekanis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan suhu sesaat beberapa persen dari total jam operasi hanya menghabiskan beberapa persen umur creep.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Interaksi Lelah–Creep dan Seleksi Material Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan dua mekanisme bergantung waktu—beban siklik dan temperatur tinggi—sekaligus merumuskan kriteria seleksi material tahan creep.</p>
  <details>
  <summary><h3>A. Sinergi kelelahan dan creep pada komponen siklus termomekanik</h3></summary>
  <p><strong>Catatan:</strong> Ketika waktu tahan (hold time) pada temperatur tinggi melipatgandakan laju kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana beban siklik berwaktu tahan pada suhu tinggi menggabungkan kerusakan transgranular lelah dan intergranular creep.</p>
  <h4>Poin bahasan</h4><p>Sudu turbin gas dan pipa uap tidak hanya mengalami beban konstan atau siklik murni, melainkan siklus start–stop disertai waktu tahan (dwell/hold time) panjang pada suhu puncak. Selama waktu tahan, relaksasi tegangan dan kavitasi batas butir creep berkembang sehingga saat siklus berikutnya datang, retak lelah melompat cepat melalui rongga-rongga batas butir tersebut (rujukan utama: Ashby (2016, Bab 4 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.16)).</p>
  <h4>Definisi &amp; notasi</h4><p>Hold time (waktu tahan); interaksi creep–fatigue; retak campuran transgranular–intergranular.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung fraksi kerusakan kelelahan D_f = Σ(n_i / N_i). 2. Hitung fraksi kerusakan creep D_c = Σ(t_i / t_r,i). 3. Periksa batas diagram interaksi (umumnya D_f + D_c ≤ 1 atau batas bilinear lebih konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu komponen sudah mengonsumsi D_f = 0,40 akibat start–stop dan D_c = 0,45 akibat operasi beban penuh, total kerusakan linear mencapai 0,85 — sangat dekat dengan batas kegagalan bahkan bila masing-masing masih di bawah 1,0. Latihan: Mengapa desain bilinear kode ASME sering membatasi D_f + D_c jauh di bawah 1,0 pada kondisi interaksi kuat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar rinci ASME BPVC Section III Subsection NH maupun pemodelan FEM viskoplastis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10 (Miner) dan Bab 14 (Robinson) menjadi satu evaluasi terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi lelah dan creep secara terpisah lalu menyatakan aman karena D_f = 0,7 &lt; 1 dan D_c = 0,7 &lt; 1 secara individual.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh lingkungan oksidatif dan korosi panas pada suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Lapisan oksida pelindung Cr_2O_3 dan Al_2O_3 sebagai syarat bertahan hidup superaloi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran kromium dan aluminium dalam membentuk lapisan oksida pasif yang lambat serta risiko pengelupasan akibat siklus termal.</p>
  <h4>Poin bahasan</h4><p>Di dalam turbin gas atau ketel berbahan bakar fosil, kekuatan creep tinggi saja tidak cukup apabila logam habis teroksidasi. Penambahan kromium (membentuk Cr_2O_3) dan aluminium (membentuk Al_2O_3) menciptakan kerak oksida padat dan melekat yang memperlambat difusi oksigen masuk. Namun, siklus termal cepat dapat memecahkan kerak ini (spallation) akibat perbedaan koefisien muai (rujukan utama: Ashby (2016, Bab 4 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.16)).</p>
  <h4>Definisi &amp; notasi</h4><p>Oksida pasif Cr_2O_3 dan Al_2O_3; hot corrosion (serangan sulfida/garam); spallation termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan suhu operasi masih di bawah batas ketahanan oksidasi paduan. 2. Evaluasi apakah bahan bakar mengandung sulfur atau garam alkali yang memicu hot corrosion. 3. Pertimbangkan lapisan penghalang termal (TBC) untuk menurunkan suhu logam dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Superaloi nikel untuk sudu turbin modern sering dilapisi keramik zirkonia terstabilisasi itria (YSZ) tipis sebagai thermal barrier coating sehingga suhu permukaan logam dapat diturunkan 100–150 °C di bawah suhu gas. Latihan: Mengapa penurunan suhu logam 100 °C oleh lapisan TBC memberi kenaikan umur creep jauh lebih besar daripada sekadar menambah ketebalan sudu?</p>
  <h4>Batas Cakupan</h4><p>Teknologi pelapisan semprot plasma (APS/EB-PVD) dibahas pada literatur rekayasa permukaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat lingkungan suhu tinggi Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja karbon tinggi tanpa krom untuk layanan 650 °C hanya karena data kekuatan jangka pendeknya memadai.</p>
  </details>
  <details>
  <summary><h3>C. Indeks pemilihan material Ashby untuk layanan creep</h3></summary>
  <p><strong>Catatan:</strong> Menyeleksi logam, keramik, atau komposit untuk temperatur operasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi properti utama dan indeks perbandingan material tahan creep berdasarkan batas temperatur maksimum layanan.</p>
  <h4>Poin bahasan</h4><p>Ashby (2016, Bab 4 &amp; Bab 6) menunjukkan bahwa kriteria dasar pemilihan awal adalah batas temperatur layanan maksimum T_max (biasanya sekitar 0,4–0,6 T_m untuk logam biasa hingga 0,7 T_m untuk superaloi khusus) dipadukan dengan kekuatan creep spesifik (σ_creep/ρ) bagi komponen berputar seperti sudu turbin agar gaya sentrifugal sendiri dapat diminimalkan (rujukan utama: Ashby (2016, Bab 4 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.16)).</p>
  <h4>Definisi &amp; notasi</h4><p>T_max temperatur layanan maksimum (°C); kekuatan creep spesifik σ_cr / ρ; gaya sentrifugal rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring kandidat yang memenuhi T_max &gt; T_operasi dengan margin. 2. Untuk komponen berputar cepat (sudu turbin), maksimumkan σ_cr / ρ pada suhu kerja. 3. Untuk komponen statik (pipa uap), perhitungkan keseimbangan σ_cr dan biaya per kilogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sudu turbin tahap akhir berputaran tinggi, paduan titanium kadang menggantikan baja karena densitasnya jauh lebih rendah (~4,5 vs 7,8 g/cm³) sehingga gaya sentrifugal akar sudu turun hampir separuh. Latihan: Bandingkan mengapa titanium ideal untuk kompresor suhu menengah namun digantikan superaloi nikel di zona pembakaran turbin.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan basis data numerik lengkap CES EduPack.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan indeks pemilihan tahan patah (Bab 6) dan tahan lelah (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan dimensi penampang sudu turbin untuk menahan creep; penambahan massa justru menaikkan gaya sentrifugal akar sudu.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan sifat tahan creep lintas keluarga: logam vs keramik vs polimer</h3></summary>
  <p><strong>Catatan:</strong> Mengapa polimer melorot di suhu hangat sementara keramik bertahan di atas 1.200 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku creep termal antara polimer termoplastik, logam rekayasa, dan keramik struktural berdasarkan struktur ikatan.</p>
  <h4>Poin bahasan</h4><p>Polimer termoplastik memiliki ikatan antarrantai sekunder lemah sehingga creep viskoelastis sangat aktif bahkan di sekitar temperatur ruang hingga 100 °C. Logam menempati rentang menengah hingga ~1.000 °C untuk superaloi nikel. Keramik kovalen/ionik seperti SiC dan Si_3N_4 mampu mempertahankan kekuatan di atas 1.200 °C, tetapi sangat terkendala oleh sifat getas (K_Ic rendah) terhadap benturan (rujukan utama: Ashby (2016, Bab 4 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.16)).</p>
  <h4>Definisi &amp; notasi</h4><p>Creep viskoelastis polimer; temperatur transisi kaca T_g; ketangguhan patah rendah keramik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek T_operasi terhadap T_g (polimer) atau 0,4 T_m (logam). 2. Jika T_operasi &gt; 1.000 °C dan beban impak dapat dicegah, pertimbangkan keramik/komposit matriks keramik (CMC). 3. Periksa pula keandalan manufaktur dan biaya komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa plastik PVC tidak boleh digunakan pada saluran air panas bertekanan tinggi karena suhu 60–80 °C telah mendekati T_g sehingga memicu creep dinding hingga pecah. Latihan: Jelaskan satu keunggulan utama dan satu kelemahan utama keramik Si_3N_4 dibanding superaloi nikel untuk aplikasi rotor turbin mikro.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan Maxwell/Kelvin–Voigt untuk viskoelastisitas polimer secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat ikatan material dengan batasan kegagalan Bab 2–14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan creep hanya terjadi pada logam merah membara di dalam turbin dan mengabaikan creep polimer pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi sisa umur dan perpanjangan masa pakai komponen panas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah pipa atau rotor tua masih aman dipakai 20.000 jam lagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kerangka evaluasi sisa umur komponen creep berdasarkan pengukuran regangan, riwayat suhu, dan tanda kavitasi.</p>
  <h4>Poin bahasan</h4><p>Untuk fasilitas berumur di atas 20 tahun, evaluasi sisa umur memadukan riwayat temperatur–tekanan aktual (Robinson), pengukuran pembengkakan diameter pipa (creep swelling), serta pemeriksaan metalografi untuk melihat keberadaan rongga batas butir. Bila rongga masih terisolasi, umur sisa masih panjang; bila sudah mulai berjajar membentuk retak mikro, penggantian harus segera dijadwalkan (rujukan utama: Ashby (2016, Bab 4 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.16)).</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi sisa umur (remaining life assessment); pembengkakan diameter (creep strain); klasifikasi tingkat kavitasi Neubauer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung D_c teoretis dari catatan operasi termal aktual. 2. Bandingkan dengan bukti fisik lapangan (pemuaian diameter/ovalitas dan densitas rongga). 3. Tetapkan tindakan: lanjut operasi, perketat interval inspeksi, atau ganti komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa uap utama yang mencatat pembengkakan diameter luar 0,8% setelah 150.000 jam diperiksa ulang ketebalan dan metalografinya; ketiadaan rantai rongga mikro memungkinkan perpanjangan izin operasi bersyarat dengan pemantauan berkala. Latihan: Sebutkan dua data rekaman operasi pabrik yang paling krusial untuk menghitung sisa umur creep.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar rinci inspeksi utilitas seperti API 579-1/ASME FFS-1.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian Creep (Bab 12–15) dan menjadi jembatan ke dua bab studi kasus utama (Bab 16–17).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan desain umur kertas semata untuk mengganti atau mempertahankan komponen tanpa memeriksa riwayat suhu aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Kegagalan Kelelahan pada Poros Berputar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh teori kelelahan Bab 7–11 pada komponen paling ikonik teknik mesin: poros transmisi berbeban lentur putar dan puntir.</p>
  <details>
  <summary><h3>A. Profil tegangan lentur bolak-balik pada poros yang berputar</h3></summary>
  <p><strong>Catatan:</strong> Mengapa beban statik dari roda gigi atau sabuk berubah menjadi siklus kelelahan R = −1 pada serat poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo tegangan lentur bolak-balik σ_b pada poros silinder pejal berputar dan menjelaskan penyebab siklus R = −1.</p>
  <h4>Poin bahasan</h4><p>Ketika poros menopang gaya radial tetap dari sabuk atau roda gigi sambil berputar, setiap titik di permukaan terluar poros berpindah bergantian dari sisi tarik maksimum ke sisi tekan maksimum satu kali per putaran. Akibatnya, beban lentur yang tampak statik menghasilkan siklus tegangan bolak-balik penuh (σ_m = 0, R = −1) dengan frekuensi sama dengan kecepatan putar mesin (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen lentur M (N·m); diameter poros d (m); tegangan lentur permukaan maksimum σ_b = 32M / (πd³).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan momen lentur maksimum M di lokasi kritis (bahu poros atau dekat bantalan). 2. Hitung tegangan nominal lentur σ_b = 32M / (πd³). 3. Karena poros berputar, perlakukan σ_b sebagai amplitudo σ_a dengan R = −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros baja pejal berdiameter d = 40 mm (0,040 m) menanggung momen lentur M = 450 N·m mengalami amplitudo tegangan lentur nominal σ_b = 32 × 450 / (π × 0,040³) = 71,6 MPa. Latihan: Hitung σ_b jika diameter poros diperbesar hanya 10% menjadi 44 mm, dan catat berapa persen tegangan turun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan diagram gaya geser–momen lentur ruang 3D kompleks (ranah Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7B langsung ke geometri poros transmisi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira momen lentur dari berat roda gila yang diam adalah beban statik murni tanpa menyadari rotasi poros mengubahnya menjadi beban siklik.</p>
  </details>
  <details>
  <summary><h3>B. Lokasi kritis kegagalan poros: bahu fillet, alur pasak, dan lubang oli</h3></summary>
  <p><strong>Catatan:</strong> Di mana retak lelah hampir selalu berawal pada poros mesin nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tingkat konsentrasi tegangan geometris K_t pada bahu poros tajam, alur pasak ujung tajam, dan lubang pelumasan.</p>
  <h4>Poin bahasan</h4><p>Kegagalan kelelahan jarang terjadi di tengah batang silinder mulus. Retak hampir selalu berawal di diskontinuitas penampang: bahu tangga (stepped shoulder) dengan jari-jari fillet terlalu kecil (K_t dapat melampaui 2,5–3,5), sudut dasar alur pasak (keyway, K_t ≈ 2,0–3,0), atau tepi lubang pelumas melintang. Perluasan kecil pada radius fillet segera memangkas tegangan puncak secara drastis (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio jari-jari fillet r/d; rasio diameter bahu D/d; alur pasak sled-runner vs profile.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi seluruh perubahan penampang sepanjang poros. 2. Evaluasi nilai K_f = 1 + q(K_t − 1) di setiap lokasi kritis. 3. Bandingkan σ_a,lokal = K_f · σ_nominal di tiap titik untuk menemukan lokasi terlemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbesar radius fillet bahu poros dari 0,5 mm menjadi 3,0 mm dapat menurunkan K_t dari ~3,0 menjadi ~1,6 sehingga umur lelah melonjak puluhan kali lipat tanpa perlu mengganti jenis baja. Latihan: Jelaskan mengapa alur pasak ujung membulat (sled-runner) lebih unggul secara ketahanan lelah dibanding alur ujung persegi tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan nomogram desain K_t lengkap untuk semua konfigurasi poros.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori takik Bab 9A–9B pada kasus komponen sesungguhnya.</p>
  <h4>Kesalahan umum</h4><p>Menentukan lokasi kegagalan hanya pada titik momen lentur terbesar sambil mengabaikan bahu bertakik tajam di dekatnya.</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi lentur bolak-balik dan puntir tetap pada poros daya</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana torsi transmisi membentuk tegangan rata-rata yang menggerus margin lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja gabungan tegangan lentur bolak-balik (σ_a) dan tegangan puntir mantap (τ_m) dalam mempercepat kegagalan lelah poros.</p>
  <h4>Poin bahasan</h4><p>Pada poros penggerak industri, momen lentur menciptakan tegangan normal bolak-balik (σ_a) sedangkan torsi motor menciptakan tegangan geser puntir relatif stabil (τ_m = 16T / πd³). Kombinasi ini memosisikan titik kritis di kuadran tegangan rata-rata positif sehingga pendekatan ekuivalen (mis. Goodman berbasis tegangan ekuivalen) wajib digunakan (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi T (N·m); tegangan geser puntir τ_m = 16T / (πd³); tegangan ekuivalen rata-rata dan amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung σ_a dari momen lentur dan τ_m dari torsi transmisi. 2. Masukkan faktor takik masing-masing (K_f untuk lentur, K_fs untuk puntir). 3. Ubah ke tegangan ekuivalen dan periksa margin pada garis Goodman (Bab 10A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah poros motor yang berputar pada daya konstan namun mulai sering mengalami hentakan torsi beban kejut mengalami kenaikan baik τ_m maupun τ_a sehingga faktor keamanan turun cepat. Latihan: Hitung tegangan geser nominal τ untuk poros pejal d = 40 mm yang menyalurkan torsi T = 300 N·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian kriteria multiaxial von Mises/Sines lengkap (ranah Kekuatan Material dan Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 10A (Goodman) dengan perancangan mekanis poros.</p>
  <h4>Kesalahan umum</h4><p>Mengecek lentur dan puntir secara terpisah tanpa memperhitungkan gabungan tegangan rata-rata dan amplitudo.</p>
  </details>
  <details>
  <summary><h3>D. Penyebab nyata patah poros di industri: misalignment dan goresan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa poros yang lulus hitung kertas tetap putus dalam hitungan bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis faktor operasional dan manufaktur yang memicu kegagalan lelah dini pada poros di lapangan.</p>
  <h4>Poin bahasan</h4><p>Tiga pemicu klasik di luar desain nominal meliputi: (1) ketidaksejajaran kopling/bantalan (misalignment) yang menambahkan momen lentur bolak-balik tak terduga; (2) goresan pahat melingkar kasar atau korosi di bahu poros; serta (3) pemasangan bantalan press-fit yang memicu fretting atau tegangan tarik permukaan (lihat Bab 11C) (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalignment sudut/paralel; alur pemesinan melingkar; perbaikan las (weld build-up) tanpa perlakuan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi kesejajaran poros dan getaran bantalan saat operasi. 2. Periksa riwayat apakah poros pernah dilas ulang pada area bertegangan tinggi. 3. Pastikan standar kekasaran dan radius fillet diperiksa sebelum poros dipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengelasan tambal darurat pada dudukan bantalan poros yang aus tanpa normalisasi/penggerindaan halus meninggalkan retak mikro, tegangan sisa tarik, dan struktur martensit rapuh yang mematahkan poros dalam beberapa minggu. Latihan: Sebutkan dua tindakan perawatan preventif agar poros pompa terhindar dari misalignment.</p>
  <h4>Batas Cakupan</h4><p>Analisis morfologi permukaan patah poros pasca-kegagalan (beach marks dan posisi titik akhir) dibahas di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan cacat manufaktur (Bab 3E) dan fretting (Bab 11C) ke kenyataan bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambalan las tanpa penggerindaan halus dan tanpa perlakuan panas sudah mengembalikan kekuatan poros ke kondisi baru.</p>
  </details>
  <details>
  <summary><h3>E. Strategi peningkatan umur lelah poros tanpa memperbesar diameter</h3></summary>
  <p><strong>Catatan:</strong> Langkah praktis bila ruang instalasi mesin tidak mengizinkan poros dibuat lebih gemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efektivitas solusi geometri, finishing permukaan, dan pemilihan baja untuk memperpanjang umur poros beruang terbatas.</p>
  <h4>Poin bahasan</h4><p>Ketika diameter poros dibatasi oleh ukuran bantalan yang ada, umur lelah dapat dinaikkan dengan: memperbesar radius fillet (atau undercut relief groove), meningkatkan finishing permukaan menjadi gerinda/poles halus, menanam tegangan sisa tekan (fillet rolling, shot peening, atau nitriding), serta mengganti ke baja paduan lebih bersih dan tahan takik (rujukan utama: Callister &amp; Rethwisch (2018, §8.7–§8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Fillet rolling; undercut pelepas tegangan; baja bersih hasil degassing vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan modifikasi berdasarkan rasio biaya–dampak: geometri fillet → finishing permukaan → tegangan sisa tekan → ganti paduan. 2. Hitung ulang K_f dan faktor permukaan k_a setelah modifikasi. 3. Verifikasi peningkatan faktor keamanan n_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada poros engkol otomotif, teknik fillet rolling dingin pada bahu pin jurnal secara rutin meningkatkan batas lelah lentur hingga lebih dari 50% dibanding kondisi bubut biasa. Latihan: Bandingkan keuntungan biaya antara memperbaiki radius fillet dengan mengganti material poros ke baja paduan mahal.</p>
  <h4>Batas Cakupan</h4><p>Rincian parameter gaya rol dan geometri alat fillet rolling berada pada bidang Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan dikontraskan dengan kasus pegas pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti baja ke mutu lebih mahal sambil membiarkan radius fillet tajam 0,3 mm tidak diperbaiki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Kegagalan Kelelahan pada Pegas Heliks</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kasus klasik kedua: bagaimana tegangan geser siklik satu arah (R &gt; 0), faktor lengkungan Wahl, dan cacat permukaan mematahkan pegas katup dan suspensi.</p>
  <details>
  <summary><h3>A. Karakteristik tegangan geser siklik dan faktor Wahl pada pegas koil</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sisi bagian dalam lilitan pegas hampir selalu menjadi tempat retak bermula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan distribusi tegangan geser pada kawat pegas heliks tekan dan menghitung faktor koreksi lengkungan Wahl K_w.</p>
  <h4>Poin bahasan</h4><p>Ketika pegas koil heliks ditekan atau ditarik, kawat utamanya mengalami tegangan geser puntir ditambah geser langsung. Karena kelengkungan kawat lebih tajam di sisi bagian dalam lilitan, tegangan geser maksimum memusat di permukaan dalam tersebut dan dikoreksi oleh faktor Wahl K_w = (4C − 1)/(4C − 4) + 0,615/C, dengan C = D/d indeks pegas (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks pegas C = D/d (umumnya 4–12); diameter rata-rata koil D (m); diameter kawat d (m); gaya F (N); faktor Wahl K_w.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung indeks pegas C = D / d. 2. Hitung faktor Wahl K_w = (4C − 1)/(4C − 4) + 0,615/C. 3. Hitung tegangan geser maksimum di sisi dalam koil: τ_max = K_w · (8 F D) / (π d³).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pegas heliks dengan indeks C = 6,0 memiliki faktor Wahl K_w = (23/20) + (0,615/6) = 1,252. Artinya, tegangan geser puncak di sisi dalam koil sekitar 25% lebih tinggi dari tegangan puntir kawat lurus biasa. Latihan: Hitung K_w untuk pegas yang digulung lebih rapat dengan indeks C = 4,0 dan simpulkan risikonya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada pegas heliks tekan/tarik kawat bulat; pegas daun dan pegas torsi tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan geometri konsentrasi tegangan (Bab 3 &amp; 9) ke struktur pegas nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan geser terbagi rata di seluruh keliling kawat dan mengabaikan pemusatan di sisi dalam koil.</p>
  </details>
  <details>
  <summary><h3>B. Siklus pembebanan pegas: selalu bermuatan rata-rata positif</h3></summary>
  <p><strong>Catatan:</strong> Mengapa desain pegas tidak pernah lepas dari analisis Goodman geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung τ_m, τ_a, dan rasio R pada pegas tekan berprategang serta menilai margin kelelahannya terhadap batas luluh geser.</p>
  <h4>Poin bahasan</h4><p>Hampir semua pegas heliks tekan beroperasi antara beban prategang minimum F_min &gt; 0 hingga beban kerja maksimum F_max. Akibatnya, pegas selalu mengalami siklus berdenyut tarik–tarik dalam tegangan geser (R &gt; 0) dengan tegangan rata-rata τ_m positif tinggi. Jika amplitudo τ_a melampaui garis Goodman geser, retak lelah tumbuh cepat di serat dalam koil (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata τ_m = (τ_max + τ_min)/2; amplitudo τ_a = (τ_max − τ_min)/2; batas lelah geser S_se.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung τ_min dari F_min dan τ_max dari F_max memakai faktor Wahl K_w. 2. Hitung τ_m dan τ_a. 3. Bandingkan pasangan (τ_m, τ_a) terhadap kriteria Goodman geser dan pastikan τ_max tidak memicu luluh permanen (spring set).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pegas katup yang dipasang dengan τ_min = 250 MPa dan tertekan penuh hingga τ_max = 650 MPa memiliki τ_m = 450 MPa dan τ_a = 200 MPa (R = 0,385). Latihan: Mengapa meningkatkan prategang F_min demi mencegah goyangan justru mempersempit margin lelah bila F_max tetap?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstanta Zimmerli lengkap secara kuantitatif untuk semua diameter kawat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7B dan Bab 10A langsung ke domain geser pegas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas luluh tarik σ_y langsung tanpa mengonversi ke batas luluh geser (~0,577 σ_y untuk von Mises atau pendekatan standar pegas).</p>
  </details>
  <details>
  <summary><h3>C. Dekarburasi permukaan, goresan tarik kawat, dan lubang korosi</h3></summary>
  <p><strong>Catatan:</strong> Tiga cacat mikro permukaan yang paling sering mematahkan pegas jauh sebelum target siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran dekarburasi, cacat tarik kawat (die marks), dan karat permukaan terhadap kegagalan lelah dini pegas.</p>
  <h4>Poin bahasan</h4><p>Baja pegas berkekuatan sangat tinggi (σ_TS &gt; 1.500 MPa) memiliki sensitivitas takik ekstrem (q mendekati 1). Lapisan dekarburasi akibat pemanasan berlebih melemahkan permukaan luar; goresan memanjang hasil penarikan kawat (die drawing seam) bertindak sebagai takik tajam; dan sumuran karat jalan raya pada pegas suspensi langsung menghapus keuntungan kekuatan tarik baja pegas (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Dekarburasi permukaan; seam penarikan kawat; sensitivitas takik tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa syarat kualitas kawat (music wire atau oil-tempered berkualitas tinggi). 2. Lakukan kendali atmosfer tungku untuk mencegah dekarburasi. 3. Terapkan pelapisan antikarat fleksibel untuk pegas luar ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan dekarburasi tipis setebal 50 μm pada kawat pegas katup dapat menurunkan batas lelah hingga lebih dari 30% karena pita slip mudah terbentuk di lapisan ferit lunak permukaan. Latihan: Jelaskan mengapa kawat pegas yang sangat keras jauh lebih peka terhadap satu sumuran karat 0,1 mm dibanding baja lunak.</p>
  <h4>Batas Cakupan</h4><p>Metode pemeriksaan kedalaman dekarburasi metalografi tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menyinkronkan cacat permukaan (Bab 3E), sensitivitas takik (Bab 9B), dan korosi lelah (Bab 11A).</p>
  <h4>Kesalahan umum</h4><p>Memilih baja pegas berkarbon lebih tinggi tanpa menjamin perlindungan korosi dan kendali dekarburasi permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Shot peening dan presetting sebagai perisai wajib pegas dinamis</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana industri otomotif memastikan pegas katup tahan ratusan juta siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja shot peening dan cold setting (presetting) dalam menanam tegangan sisa tekan pada pegas koil.</p>
  <h4>Poin bahasan</h4><p>Untuk aplikasi beban tinggi seperti pegas katup mesin dan suspensi mobil, shot peening dilakukan setelah penggulungan dan perlakuan panas untuk membombardir permukaan dalam koil, membentuk lapisan tegangan sisa tekan seragam. Selain itu, presetting (menekan pegas melampaui batas luluh awal satu kali) menciptakan tegangan sisa yang melawan arah beban kerja selanjutnya (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Shot peening; presetting (scragging); profil tegangan sisa tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah pegas melayani siklus tinggi (&gt; 10⁶ siklus). 2. Bila ya, wajibkan shot peening yang menjangkau seluruh celah sisi dalam koil. 3. Pastikan tidak ada proses pemanasan berlebih pasca-peening yang merelaksasi tegangan sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Shot peening pada pegas katup baja krom–vanadium secara rutin menaikkan amplitudo tegangan geser izin sekitar 20–30%, memungkinkan pegas lebih ringan dan kompak. Latihan: Mengapa kualitas aliran peluru saat shot peening harus dipastikan menembus permukaan bagian dalam lilitan koil?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar intensitas Almen strip dan cakupan persentase tumbukan bola.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9D (tegangan sisa tekan) ke contoh industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengecatan bakar suhu tinggi yang merelaksasi sebagian besar manfaat tegangan sisa tekan pasca-shot peening.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena surge (resonansi kumparan) dan relaksasi panas pegas</h3></summary>
  <p><strong>Catatan:</strong> Dua penyebab kegagalan mendadak pegas mesin yang tidak terlihat pada uji tekan lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko gelombang kejut resonansi (spring surge) pada pegas cepat serta peluruhan gaya pada pegas katup panas.</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan putar mesin tertentu, gelombang tekan bolak-balik merambat di sepanjang lilitan pegas sehingga beberapa koil menumpuk saling membentur sementara tegangan puncak melampaui nilai desain statik (surge). Selain itu, pegas yang bekerja di ruang mesin panas mengalami relaksasi tegangan sehingga gaya penutup katup turun perlahan sepanjang masa pakai (rujukan utama: Callister &amp; Rethwisch (2018, §8.12); Ashby (2016, Bab 6)).</p>
  <h4>Definisi &amp; notasi</h4><p>Spring surge; frekuensi pribadi fundamental pegas f_n; relaksasi beban (load loss).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan frekuensi pribadi pegas f_n jauh lebih tinggi dari harmonik ke-10/ke-13 frekuensi eksitasi kam. 2. Gunakan peredam gesekan atau gulungan variabel (progressive pitch) bila perlu. 3. Pilih paduan tahan relaksasi panas bila T &gt; 150 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pegas katup balap sering memakai gulungan progresif (jarak koil tidak seragam) sehingga saat sebagian koil menutup rapat, frekuensi pribadi pegas bergeser dinamis dan mencegah resonansi berkepanjangan. Latihan: Hubungkan fenomena relaksasi gaya pegas panas dengan mekanisme creep tegangan terkekang pada Bab 12E.</p>
  <h4>Batas Cakupan</h4><p>Persamaan gelombang parsial lengkap spring surge berada pada buku Getaran Mekanis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D (resonansi), Bab 12E (relaksasi), dan Bab 17D (pegas dinamis).</p>
  <h4>Kesalahan umum</h4><p>Mendesain pegas katup berkecepatan tinggi hanya berdasarkan gaya statik pembukaan penuh tanpa memeriksa frekuensi pribadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pentingnya Memahami Mode Kegagalan Sebelum Merancang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh kerangka berpikir pencegahan kegagalan sebagai daftar periksa keputusan pra-desain dan peta lanjut menuju buku pasangan.</p>
  <details>
  <summary><h3>A. Matriks keputusan pra-desain: mengidentifikasi mode kegagalan dominan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa identifikasi mode kegagalan wajib dilakukan sebelum memilih angka faktor keamanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks penapisan awal untuk memetakan mode kegagalan dominan berdasarkan beban, temperatur, lingkungan, dan cacat.</p>
  <h4>Poin bahasan</h4><p>Faktor keamanan statik tidak bermakna bila mekanisme gagal yang sebenarnya adalah kelelahan, patah getas, atau creep. Sebelum melakukan perhitungan rinci, perancang harus menjawab empat pertanyaan wajib: (1) apakah ada cacat/retak tajam dan risiko suhu rendah? (2) apakah beban berulang &gt; 10⁴ siklus? (3) apakah T/T_m ≥ 0,4? (4) apakah ada media korosif, hidrogen, atau kontak fretting? (rujukan utama: Ashby (2016, Bab 2 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks mode kegagalan; parameter kendali utama (K_Ic, S_e/K_f, ε̇_s/LMP, K_ISCC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi profil layanan (beban, T, lingkungan, target umur). 2. Centang mode kegagalan aktif (bisa lebih dari satu). 3. Tetapkan uji validasi dan indeks material Ashby sesuai mode paling membatasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pipa penyalur gas alam di iklim dingin menuntut skrining DBTT dan K_Ic (patah getas), siklus tekanan pompa (lelah), dan risiko H_2S (SCC), namun tidak memerlukan analisis creep. Latihan: Susun profil mode kegagalan dominan untuk (a) baling-baling kapal laut dan (b) manifold gas buang mesin diesel.</p>
  <h4>Batas Cakupan</h4><p>Matriks ini adalah alat skrining rekayasa awal, bukan pengganti analisis FMEA penuh lintas sistem.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan isi Bab 1–17 dalam satu kerangka operasional.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari angka tegangan luluh di tabel buku saku lalu membagi dengan faktor keamanan 2,0 untuk semua jenis komponen.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari jebakan optimasi tunggal: kekuatan tinggi bukan obat segala masalah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum trade-off antara kekuatan tarik, ketangguhan patah, kepekaan takik, dan ketahanan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi mengapa menaikkan kekuatan tarik secara ekstrem justru dapat mempercepat kegagalan pada struktur nyata.</p>
  <h4>Poin bahasan</h4><p>Sepanjang Buku 07 terbukti satu benang merah: menaikkan kekuatan tarik baja sering menurunkan ketangguhan patah (K_Ic), menaikkan sensitivitas takik lelah (q → 1), memperparah kerapuhan akibat hidrogen, dan membuat keuntungan S_e sirna bila permukaan dibiarkan kasar. Keputusan rekayasa matang selalu mencari keseimbangan optimum, bukan nilai maksimum satu kolom tabel (rujukan utama: Ashby (2016, Bab 2 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi multi-kriteria; trade-off σ_y vs K_Ic; sensitivitas cacat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan dua kandidat paduan (kekuatan sedang-ulet vs sangat tinggi-getas) pada empat metrik: K_Ic, S_e terkoreksi, sensitivitas takik, dan risiko SCC. 2. Pilih opsi yang tetap aman di bawah cacat manufaktur realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti baja baut kelas 8.8 dengan kelas 12.9 di lingkungan lembap berhidrogen sering kali memicu patah getas tertunda sehingga justru lebih berbahaya daripada baut kelas menengah yang ulet. Latihan: Berikan satu contoh lain dari Bab 6, 9, atau 17 di mana material lebih kuat kalah awet dibanding material lebih ulet.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi biaya siklus hidup (LCC) menyeluruh secara akuntansi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pesan utama Bab 6A, 9B, 9C, dan 17C.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa angka σ_TS lebih tinggi di sertifikat pabrik otomatis menjamin keandalan komponen lebih lama.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan desain, manufaktur, dan inspeksi dalam satu siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana keputusan di meja gambar bergantung pada kualitas bengkel dan pemantauan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan saling ketergantungan antara spesifikasi geometri desain, kualitas manufaktur, dan batas deteksi inspeksi NDT.</p>
  <h4>Poin bahasan</h4><p>Umur lelah dan keamanan patah sebuah komponen tidak hanya ditentukan oleh perhitungan insinyur desain, melainkan oleh kendali cacat manufaktur (a_0, kekasaran permukaan, dekarburasi, undercut) serta kemampuan inspeksi berkala menemukan retak sebelum mencapai ukuran kritis a_c. Spesifikasi gambar kerja wajib menyertakan radius fillet, kekasaran permukaan, dan syarat pengujian NDT secara eksplisit (rujukan utama: Ashby (2016, Bab 2 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin cacat a_c / a_det; kendali proses manufaktur; gambar teknik lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan batas deteksi NDT lapangan jauh lebih kecil dari a_c desain. 2. Cantumkan toleransi radius fillet minimum, finishing, dan perlakuan permukaan (mis. shot peening) di gambar teknik. 3. Tetapkan jadwal inspeksi ulang berdasarkan laju Paris atau umur creep.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain poros lulus uji kertas dengan K_t = 1,4 karena mengasumsikan radius fillet 3 mm; jika operator bubut memotongnya dengan radius 0,5 mm karena gambar kerja tidak tegas, komponen langsung gagal lelah prematur. Latihan: Sebutkan tiga catatan kualitas wajib yang harus tertulis pada gambar teknik sebuah pegas katup dinamis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen mutu ISO 9001 secara administratif.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip toleransi cacat Bab 4D, 6D, 8D, dan 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan kualitas permukaan dan radius fillet sepenuhnya pada kebiasaan bengkel tanpa batas tertulis pada gambar kerja.</p>
  </details>
  <details>
  <summary><h3>D. Checklist tinjauan desain sebelum rilis komponen mekanis</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa praktis sepuluh butir untuk menyaring risiko patah, lelah, dan creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan checklist tinjauan pra-rilis untuk mengaudit kelengkapan analisis kegagalan material sebuah rancangan.</p>
  <h4>Poin bahasan</h4><p>Checklist pra-rilis mencakup: (1) definisi beban puncak, siklik, dan termal; (2) pemeriksaan T_operasi terhadap DBTT dan 0,4 T_m; (3) identifikasi situs pemusat tegangan tertinggi; (4) verifikasi K_Ic dan syarat LBB bila relevan; (5) perhitungan S_e terkoreksi penuh (permukaan, ukuran, takik, keandalan); (6) evaluasi σ_m (Goodman) dan Miner; (7) evaluasi creep/LMP dan interaksi lelah–creep; (8) skrining lingkungan korosi/hidrogen/fretting; (9) spesifikasi manufaktur di gambar kerja; (10) jadwal inspeksi dan kriteria penggantian (rujukan utama: Ashby (2016, Bab 2 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Design review gate; dokumentasi asumsi dan margin keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri setiap butir 1–10 secara tertulis. 2. Tandai setiap butir berstatus &#x27;Terverifikasi&#x27;, &#x27;Tidak Relevan (alasan jelas)&#x27;, atau &#x27;Tindak Lanjut&#x27;. 3. Tahan rilis manufaktur bila ada butir kritis yang belum tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat meninjau desain poros pompa air laut panas, butir (2) menegaskan T di bawah 0,4 T_m (creep tidak relevan), tetapi butir (5) dan (8) menandai kelelahan korosi sebagai risiko tinggi sehingga mewajibkan pelapisan/pemilihan paduan tahan korosi. Latihan: Terapkan sepuluh butir checklist tersebut pada komponen pegas suspensi kendaraan niaga.</p>
  <h4>Batas Cakupan</h4><p>Checklist ini merupakan panduan konseptual Buku 07 dan perlu disesuaikan dengan standar industri spesifik seperti ASME, API, atau DNV.</p>
  <h4>Keterkaitan</h4><p>Menyajikan ringkasan operasional seluruh bab dalam format yang siap dipakai praktisi.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tinjauan risiko lingkungan dan manufaktur dengan alasan batas waktu proyek yang mendesak.</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjut menuju buku pasangan: Buku 52, Buku 54, dan Kekuatan Material</h3></summary>
  <p><strong>Catatan:</strong> Ke mana pembaca harus melangkah setelah menguasai mekanisme dasar Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih buku lanjutan yang tepat sesuai kebutuhan pembaca: investigasi permukaan patah, pengujian laboratorium, atau perancangan komponen multiaxial.</p>
  <h4>Poin bahasan</h4><p>Setelah memahami fisika patah, lelah, dan creep beserta perhitungan pengantarnya pada Buku 07, pembaca diarahkan ke tiga jalur lanjutan resmi dalam seri Teknik Mesin: (1) Buku 52 (Material dan Metalurgi) untuk membaca morfologi permukaan patah secara makro/SEM (fraktografi); (2) Buku 54 (Material dan Metalurgi) untuk menjalankan uji lelah, laju retak, dan ketangguhan patah K_Ic/CTOD standar laboratorium; serta (3) rumpun Kekuatan Material dan Teori Kegagalan (cabang Konstruksi dan Perancangan Mekanikal) untuk merancang komponen di bawah beban multiaxial penuh (rujukan utama: Ashby (2016, Bab 2 &amp; Bab 6); Callister &amp; Rethwisch (2018, §8.1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur belajar lanjutan seri Teknik Mesin; pembagian peran antar-buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kebutuhan lanjutan pasca-Buku 07. 2. Arahkan investigasi forensik permukaan patah ke Buku 52. 3. Arahkan pengujian laboratorium ke Buku 54. 4. Arahkan kriteria luluh/patah multiaxial desain elemen mesin ke rumpun Kekuatan Material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim kegagalan industri akan membaca Buku 07 untuk menyusun hipotesis mekanisme, menggunakan Buku 52 saat memotret pola striasi dan dimple di SEM, serta merujuk Buku 54 saat memverifikasi ulang nilai K_Ic lot material di laboratorium. Latihan: Susun rencana belajar singkat tiga langkah bagi insinyur muda yang bertugas menginvestigasi patahnya poros turbin uap.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 07 secara bersih tanpa melanggar batas cakupan ketiga rumpun pasangan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan busur cerita yang dibuka di Bab 1E serta menyambungkan seluruh seri Teknik Mesin.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguasaan perhitungan dasar satu sumbu pada Buku 07 sudah menggantikan keahlian fraktografi mikroskopik maupun uji standar laboratorium.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN <code>978-1-119-40549-8</code>. <a href="https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498">https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498</a></li>
  <li><strong>Ashby, M. F. (2016).</strong> <em>Materials Selection in Mechanical Design</em> (5th ed.). Oxford: Butterworth-Heinemann. ISBN <code>978-0-08-100599-6</code>. <a href="https://shop.elsevier.com/books/materials-selection-in-mechanical-design/ashby/978-0-08-100599-6">https://shop.elsevier.com/books/materials-selection-in-mechanical-design/ashby/978-0-08-100599-6</a></li>
</ol>
