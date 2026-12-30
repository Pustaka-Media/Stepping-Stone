<h1>Motor DC Penguat Terpisah dan Magnet Permanen</h1>

<h2>Daftar Bab Buku 05</h2>
<p><strong>Ringkasan Struktur:</strong> 19 bab, 98 subbab (variasi 5–6 subbab per bab). Membahas secara mendalam motor DC penguat terpisah (<em>separately excited</em>) dan motor DC magnet permanen (<em>PMDC</em>) mulai dari arsitektur rangkaian, model elektromekanis, karakteristik torsi-kecepatan, eksitasi dan proteksi <em>field loss</em>, material magnet permanen serta demagnetisasi, kendali PWM dan dual-loop 4-kuadran, efisiensi termal, siklus kerja IEC 60034-1, diagnosis gangguan, komisioning aman, hingga studi kasus industri dan produk baterai.</p>
<ol>
<li>Bab 1: Arsitektur dan Kedudukan Motor DC Penguat Terpisah vs Magnet Permanen (5 subbab)</li>
<li>Bab 2: Persamaan Rangkaian Ekivalen dan Model Elektromekanis Motor Penguat Terpisah (5 subbab)</li>
<li>Bab 3: Karakteristik Torsi-Kecepatan dan Titik Kerja Motor Penguat Terpisah (5 subbab)</li>
<li>Bab 4: Eksitasi Medan, Saturasi Magnetik, dan Proteksi Kehilangan Medan (6 subbab)</li>
<li>Bab 5: Material Magnet Permanen dan Karakteristik Demagnetisasi Motor PMDC (5 subbab)</li>
<li>Bab 6: Karakteristik Elektromekanis dan Kinerja Motor PMDC (5 subbab)</li>
<li>Bab 7: Kendali Kecepatan dan Torsi PMDC dengan PWM dan Pembatas Arus (5 subbab)</li>
<li>Bab 8: Pengasutan (Starting) dan Manajemen Arus Inrush (5 subbab)</li>
<li>Bab 9: Sistem Ward-Leonard Klasik dan Transisi ke Penggerak DC Statis (5 subbab)</li>
<li>Bab 10: Perancangan Catu Daya Eksitasi dan Regulasi Arus Medan (6 subbab)</li>
<li>Bab 11: Kendali Dual-Loop (Arus dan Kecepatan) pada Motor Penguat Terpisah (5 subbab)</li>
<li>Bab 12: Operasi Empat Kuadran dan Pengereman pada Penguat Terpisah (5 subbab)</li>
<li>Bab 13: Rugi Daya, Efisiensi, dan Evaluasi Termal Komparatif (5 subbab)</li>
<li>Bab 14: Siklus Kerja (Duty Cycle S1–S5), Proteksi, dan Pemilihan Rating (5 subbab)</li>
<li>Bab 15: Diagnosis Gangguan Khas Motor Penguat Terpisah dan PMDC (6 subbab)</li>
<li>Bab 16: Prosedur Pengujian, Komisioning, dan Keselamatan Kerja (5 subbab)</li>
<li>Bab 17: Panduan Pemilihan dan Spesifikasi Motor untuk Berbagai Aplikasi (5 subbab)</li>
<li>Bab 18: Studi Kasus Industri: Motor DC Penguat Terpisah (5 subbab)</li>
<li>Bab 19: Studi Kasus Lapangan: Motor DC Magnet Permanen (PMDC) (5 subbab)</li>
</ol>

<h2>Daftar Sumber Acuan Utama</h2>
<ul>
<li><strong>[S1]</strong> Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill. Tautan: <a href="https://elcom-team.com/Subjects/%D8%A2%D9%84%D8%A7%D8%AA%20%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A6%D9%8A%D8%A9%201/%D8%A7%D9%84%D9%83%D8%AA%D8%A8%20%D9%88%20%D8%A7%D9%84%D8%AD%D9%84%D9%88%D9%84/machine-book-(5th-ed)-compressed.pdf">Electric Machinery Fundamentals (5th ed.)</a>.</li>
<li><strong>[S2]</strong> IEEE Std 113-1985. <em>IEEE Guide: Test Procedures for Direct-Current Machines</em>. IEEE. Tautan: <a href="https://standards.globalspec.com/std/907085/ieee-113">IEEE 113-1985 (GlobalSpec)</a>.</li>
<li><strong>[S3]</strong> Portescap (2023). <em>Exploring Permanent Magnet Motors</em>. Tautan: <a href="https://www.portescap.com/en/newsroom/blog/2023/08/exploring-permanent-magnet-motors">Portescap Blog</a>.</li>
<li><strong>[S4]</strong> Industrial Monitor Direct (2026). <em>Separately Excited DC Motor Field Excitation and Armature Control</em>. Tautan: <a href="https://industrialmonitordirect.com/blogs/knowledgebase/separately-excited-dc-motor-field-excitation-and-armature-control">Industrial Monitor Direct Knowledgebase</a>.</li>
<li><strong>[S5]</strong> CNTecho (2026). <em>Permanent Magnet DC Motors: PMDC Working Principle &amp; Uses</em>. Tautan: <a href="https://www.cntecho.com/blog/permanent_magnet_dc_motors_pmdc_working_principle_uses">CNTecho Blog</a>.</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Kedudukan Motor DC Penguat Terpisah vs Magnet Permanen</h2></summary>
<p><strong>Catatan:</strong> Memetakan perbedaan struktural antara motor DC penguat terpisah (separately excited) dan motor DC magnet permanen (PMDC) serta batas kajian terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Peta eksitasi terpisah terhadap belitan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan galvanis sumber medan (V_f) dari sumber jangkar (V_a) sebagai dasar kendali independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan rangkaian listrik penguat terpisah dari konfigurasi shunt konvensional pada kondisi tunak maupun transien.</p>
  <h4>Poin bahasan</h4><p>Pemisahan terminal F1–F2 dan A1–A2; kemampuan memasok tegangan medan tetap meskipun tegangan jangkar diatur menuju nol [S1]; proteksi interlock agar eksitasi medan aktif sebelum jangkar diberi energi [S4]; keunggulan pada sistem kendali empat kuadran [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_a = tegangan terminal jangkar (V); V_f = tegangan sumber medan terpisah (V); I_a = arus jangkar (A); I_f = arus medan (A); R_f = resistansi belitan medan (Ω); L_f = induktansi medan (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi tunak: V_f = I_f × R_f dan V_a = E_a + I_a × R_a. Pengukuran R_f dilakukan saat belitan medan tidak berenergi dengan multimeter atau jembatan ohm; nilai E_a = K_a × Φ × ω mengikuti arus I_f yang independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah memiliki V_f = 220 V DC, R_f = 110 Ω, dan V_a dapat divariasikan 0–440 V. Arus medan I_f = 220 / 110 = 2,0 A tetap konstan walaupun V_a diturunkan ke 110 V. Latihan: hitung daya rugi tembaga medan P_f pada kondisi I_f = 2,0 A dan bandingkan bila V_f diturunkan menjadi 165 V (mode economizer).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas arsitektur pemisahan rangkaian; mekanisme fluks-kecepatan umum motor DC shunt/seri/kompon telah dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemodelan rangkaian ekivalen pada Bab 2 dan prosedur kendali empat kuadran pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor penguat terpisah identik dengan motor shunt saat V_a diturunkan menuju nol, padahal pada motor shunt fluks ikut turun bersama V_a.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi stator magnet permanen (PMDC) tanpa belitan medan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penggantian kutub medan berbelit dengan blok magnet permanen pada stator PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi komponen utama motor PMDC dan dampaknya terhadap rugi daya, ukuran rangka, serta massa motor.</p>
  <h4>Poin bahasan</h4><p>Struktur stator rangka baja feromagnetik dengan busur magnet permanen (berbentuk segmen C atau cincin) [S5]; ketiadaan terminal F1–F2 dan tidak adanya rugi tembaga medan (I_f² R_f = 0) [S1]; pemangkasan volume stator dan peningkatan efisiensi pada daya kecil-menengah [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>B_r = kerapatan fluks remanen (T); H_c = koersivitas intrinsik atau normal (kA/m); Φ_PM = fluks magnet permanen efektif per kutub (Wb); K_e = konstanta GGL lawan (V·s/rad); K_t = konstanta torsi (N·m/A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan SI ideal tanpa rugi gesek: K_e = K_t = K_a × Φ_PM. Evaluasi penurunan rugi total dilakukan melalui selisih P_loss,PMDC = P_loss,WF - I_f² R_f untuk daya keluaran identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor medan berbelit 250 W memiliki rugi medan I_f² R_f = 28 W dan rugi total 88 W (efisiensi 74,0%). Versi PMDC berdaya sama meniadakan 28 W sehingga rugi total menjadi 60 W dan efisiensi meningkat menjadi 250 / (250 + 60) = 80,6%. Latihan: hitung penghematan energi listrik selama 2.000 jam operasi per tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor brushless DC (BLDC) tanpa komutator; topik BLDC masuk ranah rumpun motor kecil dan khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur PMDC ke karakteristik material magnet pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan PMDC dengan BLDC hanya karena keduanya memakai magnet permanen; PMDC tetap memiliki komutator dan sikat karbon.</p>
  </details>
  <details>
  <summary><h3>C. Komparasi kebutuhan catu daya dan topologi terminal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kompleksitas penyambungan dan kebutuhan proteksi catu daya kedua jenis motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih skema terminal dan jumlah catu daya DC yang sesuai untuk penguat terpisah maupun PMDC.</p>
  <h4>Poin bahasan</h4><p>Penguat terpisah memerlukan dua keluaran DC terkendali (atau satu penyearah jangkar plus penyearah medan) [S4]; PMDC cukup menggunakan satu catu daya dua kawat [S5]; perbedaan polaritas pembalikan arah putar (tukar jangkar atau medan pada WF vs tukar polaritas terminal saja pada PMDC) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_f = daya eksitasi medan (W); V_a,nom = tegangan nominal jangkar (V); V_f,nom = tegangan nominal medan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio daya medan terhadap daya jangkar pada motor penguat terpisah umumnya η_f = P_f / P_a ≈ 1%–5% untuk mesin industri menengah. Pastikan urutan pensaklaran: aktifkan V_f → konfirmasi I_f > I_f,min → aktifkan V_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah 15 kW (400 V, 41 A) membutuhkan catu medan 180 V, 2,5 A (P_f = 450 W, atau 3,0% dari daya keluaran). Motor PMDC 400 W (24 V) hanya memerlukan satu sumber DC 24 V dengan batas arus kontinu ≥ 20 A. Latihan: gambar skema blok sambungan 4 kawat (A1, A2, F1, F2) versus 2 kawat (M+, M-).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian elektronika penyearah terkendali thyristor/IGBT secara detail; hanya spesifikasi terminal dan urutan energi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembahasan sistem eksitasi terpisah pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas A1–A2 dan F1–F2 secara bersamaan pada motor penguat terpisah sehingga arah putar tidak berubah.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan efisiensi, kerapatan torsi, dan batas daya praktis</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi domain daya optimal masing-masing jenis motor berdasarkan trade-off biaya dan performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas ekonomis pemilihan PMDC dibanding penguat terpisah untuk rentang daya mikro hingga puluhan kilowatt.</p>
  <h4>Poin bahasan</h4><p>PMDC dominan pada daya fraksional hingga beberapa kW (peralatan bertenaga baterai, aktuator otomotif, robotika ringan) berkat efisiensi tinggi dan ukuran ringkas [S3][S5]; penguat terpisah dominan pada daya menengah-besar industri yang memerlukan pelemahan medan (field weakening) di atas kecepatan dasar [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_v = kerapatan torsi per volume (N·m/L); n_0 = kecepatan dasar/rated (rpm); n_max = kecepatan maksimum aman (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio kerapatan torsi τ_v = T_nom / V_frame dan rentang kecepatan konstan-daya CPSR = n_max / n_0 (untuk PMDC, CPSR ≈ 1 karena fluks tetap; untuk penguat terpisah dapat mencapai 2–4 melalui pelemahan medan).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 1,5 kW memiliki volume rangka 4,2 L dan torsi nominal 4,8 N·m (τ_v = 1,14 N·m/L), tetapi tidak memiliki opsi field weakening. Motor penguat terpisah 30 kW dapat bekerja dari 0–1.500 rpm (torsi konstan) lalu 1.500–3.000 rpm (daya konstan, CPSR = 2,0). Latihan: tentukan jenis motor yang paling sesuai untuk bor tangan nirkabel 18 V versus penggulung lembaran baja 45 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis aplikasi derek, katrol, dan rolling mill secara mendalam (bagian tersebut dibahas di Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi pemilihan motor pada Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Memilih PMDC untuk aplikasi spindel atau penggulung yang menuntut daya konstan lebar di atas kecepatan dasar.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap Buku 02, 03, 04, dan 06</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan buku ini agar tidak tumpang tindih dengan judul lain dalam rumpun Mesin Arus Searah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengarahkan topik generik motor/generator DC dan pemeliharaan sikat ke buku referensi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Buku 02 berfokus pada generator DC (seri, shunt, kompon); Buku 03 mencakup karakteristik umum motor DC berbelit; Buku 04 mengkhususkan pemeliharaan komutator dan sikat karbon; Buku 06 membahas aplikasi berat derek, katrol, dan rolling mill; Buku 05 ini fokus murni pada penguat terpisah dan PMDC [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>WF = wound-field (medan berbelit); PMDC = permanent magnet direct current; FLR = field-loss relay.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist batas lingkup: bila topik melibatkan kurva kecepatan-torsi dasar motor seri/kompon → rujuk Buku 03; bila melibatkan undercutting mika atau grading sikat → rujuk Buku 04; bila membahas regulasi tegangan eksitasi terpisah, demagnetisasi magnet, dan kendali PWM/4-kuadran PMDC → tetap di Buku 05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: sebuah kasus motor PMDC 24 V kehilangan torsi setelah bekerja di ruang pendingin −15 °C termasuk kajian Buku 05 (demagnetisasi ferit suhu rendah). Kasus percikan api akibat mika tinggi pada komutator motor yang sama dirujuk ke Buku 04. Latihan: klasifikasikan 5 topik gangguan ke Buku 02–06.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai peta pembatas disiplin internal rumpun Mesin Arus Searah.</p>
  <h4>Keterkaitan</h4><p>Melindungi orisinalitas seluruh bab selanjutnya di Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Mengulang prosedur sanding/undercutting komutator dari Buku 04 di dalam bab pemeliharaan PMDC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Rangkaian Ekivalen dan Model Elektromekanis Motor Penguat Terpisah</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan tegangan, arus, torsi, dan model ruang-keadaan (state-space) motor DC penguat terpisah untuk analisis tunak dan dinamis.</p>
  <details>
  <summary><h3>A. Persamaan tegangan rangkaian jangkar dan rangkaian medan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dua persamaan diferensial listrik yang terkopel secara elektromekanis melalui fluks medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan dan memecahkan persamaan rangkaian jangkar serta medan pada kondisi tunak maupun transien.</p>
  <h4>Poin bahasan</h4><p>Hukum tegangan Kirchhoff pada loop jangkar dan loop medan [S4]; ketergantungan linier E_a terhadap arus I_f pada daerah tidak jenuh [S1]; pengaruh tegangan jatuh sikat ΔV_b pada analisis tegangan rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_a = resistansi total jangkar (Ω); L_a = induktansi jangkar (H); E_a = GGL lawan (V); ΔV_b = jatuh tegangan sikat (V); K_m = konstanta konstruksi mesin (H atau V·s/(A·rad)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan jangkar: V_a = E_a + I_a R_a + L_a (dI_a/dt). Persamaan medan: V_f = I_f R_f + L_f (dI_f/dt). Dengan Φ ≈ c_f I_f (daerah linier), maka E_a = K_m I_f ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah memiliki R_a = 0,4 Ω, V_a = 240 V, I_a = 25 A, R_f = 120 Ω, V_f = 240 V (I_f = 2,0 A), dan K_m = 0,72 V·s/(A·rad). Pada kondisi tunak: E_a = 240 - (25 × 0,4) = 230 V, sehingga ω = 230 / (0,72 × 2,0) = 159,7 rad/s (1.525 rpm). Latihan: hitung ω jika V_f diturunkan ke 180 V pada V_a dan I_a tetap.</p>
  <h4>Batas Cakupan</h4><p>Asumsi daerah magnet linier; kejenuhan kurva magnetisasi diuraikan pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan fungsi alih pada subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan I_f akibat pemanasan belitan medan (naiknya R_f) yang perlahan meningkatkan kecepatan motor.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan torsi elektromagnetik dan dinamika poros</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan arus jangkar dan fluks terpisah dengan torsi poros serta percepatan sudut rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi elektromagnetik, torsi beban, dan percepatan sudut selama perubahan beban.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton rotasional pada poros mesin [S1]; pemisahan antara torsi elektromagnetik (T_em), torsi beban (T_L), gesekan viskos (Bω), dan momen inersia (J) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_em = torsi elektromagnetik (N·m); T_L = torsi beban poros (N·m); J = momen inersia total rotor + beban (kg·m²); B = koefisien redaman viskos (N·m·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_em = K_m I_f I_a = E_a I_a / ω. Persamaan mekanis: J (dω/dt) = T_em - T_L - Bω. Saat akselerasi tanpa beban (T_L = 0, B ≈ 0), dω/dt = T_em / J.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan I_f = 2,0 A, K_m = 0,72 V·s/(A·rad), dan I_a = 30 A, T_em = 0,72 × 2,0 × 30 = 43,2 N·m. Bila J = 0,6 kg·m² dan T_L = 18 N·m (B diabaikan), percepatan awal dω/dt = (43,2 - 18) / 0,6 = 42,0 rad/s². Latihan: tentukan waktu yang diperlukan untuk naik dari 0 ke 100 rad/s dengan percepatan rata-rata tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup elastisitas kopling dan osilasi torsi poros multi-massa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter listrik ke dinamika mekanis pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan T_em dengan torsi poros bersih T_out tanpa mengurangkan torsi rugi rotasi (T_rot).</p>
  </details>
  <details>
  <summary><h3>C. Konstanta waktu listrik (τ_a, τ_f) dan mekanis (τ_m)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan skala waktu respons arus jangkar, arus medan, dan kecepatan rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung konstanta waktu ketiga subsistem dan menentukan mode transien dominan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan besar antara τ_a (milidetik), τ_m (ratusan milidetik), dan τ_f (ratusan milidetik hingga beberapa detik akibat L_f besar) [S4]; dampak pada strategi pengasutan dan pelemahan medan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_a = L_a / R_a (s); τ_f = L_f / R_f (s); τ_m = J R_a / (K_e K_t) (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung secara terpisah τ_a, τ_f, dan τ_m pada titik kerja fluks nominal (K_e = K_t = K_m I_f). Untuk respons orde-2 bebas osilasi, syarat pendekatan terpisah berlaku jika τ_m ≥ 4 τ_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan R_a = 0,5 Ω, L_a = 6 mH, R_f = 100 Ω, L_f = 18 H, J = 0,4 kg·m², dan K_e = K_t = 1,2. Diperoleh τ_a = 12 ms, τ_f = 180 ms, dan τ_m = (0,4 × 0,5) / 1,44 = 139 ms. Karena τ_m > 11 τ_a, arus jangkar merespons jauh lebih cepat daripada poros. Latihan: tafsirkan implikasi jika R_a diperkecil menjadi 0,1 Ω.</p>
  <h4>Batas Cakupan</h4><p>Analisis linier dengan I_f konstan; interaksi simultan perubahan V_f dan V_a dibahas pada pemodelan nonlinier Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penalaan loop arus cepat (inner loop) dan loop kecepatan (outer loop) di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan V_f menghasilkan perubahan fluks secara seketika sehingga mengabaikan bahaya induktansi L_f.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi alih (transfer function) V_a ke ω pada fluks konstan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan model domain Laplace G(s) = Ω(s)/V_a(s) untuk perancangan kendali kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun diagram blok tertutup motor DC penguat terpisah dari parameter pelat nama dan data uji.</p>
  <h4>Poin bahasan</h4><p>Transformasi Laplace persamaan jangkar dan mekanis dengan syarat awal nol [S4]; perumusan redaman alami (ζ) dan frekuensi alami (ω_n); pengaruh gangguan torsi beban T_L(s).</p>
  <h4>Definisi &amp; notasi</h4><p>G(s) = Ω(s)/V_a(s) (rad/(s·V)); ζ = rasio redaman; ω_n = frekuensi alami tak teredam (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>G(s) = K_t / [(L_a s + R_a)(J s + B) + K_e K_t]. Jika L_a diabaikan (τ_a ≪ τ_m), G(s) menyederhana menjadi orde-1: G(s) ≈ (1/K_e) / (τ_m s + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan R_a = 0,5 Ω, L_a = 6 mH, J = 0,4 kg·m², B = 0,01 N·m·s/rad, K_e = K_t = 1,2: penguatan DC = 1,2 / (0,5×0,01 + 1,44) = 0,83 rad/(s·V). Latihan: hitung ω_n dan ζ dari penyebut kuadratik 0,0024 s² + 0,20006 s + 1,445.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi pengendali PID digital atau diskretisasi Z-transform.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai model acuan plant pada Bab 11 (penalaan dual-loop PI).</p>
  <h4>Kesalahan umum</h4><p>Memakai satuan rpm langsung ke dalam fungsi alih yang mengasumsikan rad/s sehingga K_e dan K_t menjadi tidak sama.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran parameter R_a, L_a, R_f, L_f sesuai IEEE Std 113</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode standar laboratorium untuk mendapatkan parameter model secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan prosedur pengukuran resistansi dan induktansi jangkar serta medan sesuai kaidah IEEE Std 113-1985.</p>
  <h4>Poin bahasan</h4><p>Pengukuran R_a dengan metode jatuh tegangan (rotor terkunci) dan koreksi suhu acuan 75 °C/115 °C [S2]; pengukuran R_f langsung pada terminal F1–F2 [S4]; pengukuran induktansi dengan LCR meter atau uji tangga tegangan (step response) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_2 = resistansi pada suhu uji (Ω); R_s = resistansi terkoreksi ke suhu acuan T_s (Ω); k = konstanta tembaga (234,5 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi suhu tembaga: R_s = R_2 × (234,5 + T_s) / (234,5 + T_2). Pengukuran L_a dilakukan pada berbagai posisi rotor karena efek saliansi kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Resistansi medan diukur R_2 = 92 Ω pada T_2 = 25 °C. Pada suhu kerja belitan kelas B (T_s = 75 °C): R_s = 92 × (234,5 + 75) / (234,5 + 25) = 92 × 309,5 / 259,5 = 109,7 Ω. Kenaikan ini menurunkan I_f sebesar 16% jika V_f tidak diregulasi! Latihan: hitung kenaikan kecepatan akibat penurunan I_f 16% (abaikan drop I_a R_a).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian tahanan isolasi (IR/PI) secara panjang lebar karena sudah dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Memberi nilai masukan nyata bagi kalkulasi Bab 3 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi jangkar memakai ohmmeter kecil tanpa memperhitungkan resistansi kontak sikat nonlinier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Karakteristik Torsi-Kecepatan dan Titik Kerja Motor Penguat Terpisah</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perilaku tunak motor penguat terpisah pada daerah torsi konstan dan daerah daya konstan.</p>
  <details>
  <summary><h3>A. Kurva torsi-kecepatan linier pada fluks tetap</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan garis karakteristik n–T dengan variasi tegangan jangkar sebagai parameter keluarga kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menghitung kemiringan (droop) kecepatan akibat pembebanan torsi.</p>
  <h4>Poin bahasan</h4><p>Persamaan ω = (V_a / K_e) - [R_a / (K_e K_t)] × T_em [S1]; sifat paralel keluarga kurva ketika V_a diubah pada I_f konstan [S4]; definisi regulasi kecepatan (SR) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_0 = kecepatan tanpa beban ideal (rad/s); Δω = penurunan kecepatan akibat beban (rad/s); SR = speed regulation (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>SR = [(n_NL - n_FL) / n_FL] × 100%. Kemiringan garis mekanis m = -R_a / (K_e K_t) dalam rad/(s·N·m).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 240 V, R_a = 0,25 Ω, K_e = K_t = 1,5. Kecepatan tanpa beban ω_0 = 240 / 1,5 = 160 rad/s (1.528 rpm). Pada torsi T_em = 60 N·m, Δω = (0,25 / 2,25) × 60 = 6,67 rad/s (63,7 rpm), sehingga ω = 153,3 rad/s (1.464 rpm) dan SR = 4,35%. Latihan: hitung ω_0 dan ω pada 60 N·m jika V_a diturunkan menjadi 180 V.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan demagnetisasi reaksi jangkar pada fluks nominal; pengaruh reaksi jangkar dijelaskan di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap kurva PMDC pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung SR dengan membagi terhadap n_NL alih-alih n_FL sesuai definisi IEEE Std 113.</p>
  </details>
  <details>
  <summary><h3>B. Daerah torsi konstan (0 hingga kecepatan dasar)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kendali kecepatan di bawah kecepatan dasar melalui pengaturan tegangan jangkar V_a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan batas daya, arus, dan torsi kontinu pada rentang 0–n_base.</p>
  <h4>Poin bahasan</h4><p>Menjaga I_f = I_f,nom dan membatasi I_a ≤ I_a,nom menghasilkan torsi kontinu konstan sementara daya keluaran meningkat linier terhadap kecepatan [S1][S4]; kebutuhan pendinginan paksa (IC416) pada kecepatan sangat rendah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>n_base = kecepatan dasar (rpm); P_base = daya poros pada n_base (W); T_nom = torsi nominal kontinu (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 0 ≤ n ≤ n_base: T_max,kont = K_t,nom × I_a,nom = konstan; P_out = T_nom × ω = P_base × (n / n_base).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 11 kW, n_base = 1.500 rpm, V_a,nom = 400 V, I_a,nom = 31 A memiliki T_nom = 11.000 / 157,1 = 70,0 N·m. Jika dioperasikan di 600 rpm (V_a ≈ 160 V), torsi kontinu tetap 70,0 N·m (bila berpendingin blower eksternal), tetapi daya poros maksimalnya 4,4 kW. Latihan: tentukan nilai tegangan V_a perkiraan untuk kecepatan 900 rpm dengan beban 70 N·m (R_a = 0,4 Ω).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain blower eksternal atau perhitungan aliran udara (CFM) mekanis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan langsung bagi subbab daerah daya konstan di bawah.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor pendingin sendiri (self-ventilated/IC411) mampu menahan 100% torsi kontinu pada kecepatan 10% tanpa derating termal.</p>
  </details>
  <details>
  <summary><h3>C. Daerah daya konstan (pelemahan medan di atas n_base)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis cara memperluas kecepatan melampaui n_base dengan menurunkan arus medan I_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas arus, torsi, dan kecepatan maksimum saat melakukan pelemahan medan (field weakening).</p>
  <h4>Poin bahasan</h4><p>Tegangan V_a dipertahankan tetap pada V_a,nom sementara I_f diturunkan sehingga ω ≈ V_a / (K_m I_f) meningkat [S1]; akibatnya torsi tersedia turun berbanding terbalik dengan kecepatan (P = T × ω ≈ konstan) [S4]; batas mekanis bantalan dan batas komutasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>CPSR = constant power speed range (n_max / n_base); Φ_min = fluks minimum yang diizinkan (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada n > n_base: Φ / Φ_nom = n_base / n, T_max = T_nom × (n_base / n), dan daya tersedia tetap P_base = V_a,nom × I_a,nom × η.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 11 kW (n_base = 1.500 rpm, T_nom = 70 N·m) dilemahkan medannya hingga n = 2.250 rpm (1,5× n_base). Fluks dan I_f turun ke 66,7% nominal (bila daerah linier), sehingga torsi maksimum menjadi 70 / 1,5 = 46,7 N·m sementara daya poros tetap ~11 kW. Latihan: hitung batas torsi jika dipacu ke 3.000 rpm dan sebutkan bahaya mekanisnya.</p>
  <h4>Batas Cakupan</h4><p>Batas desain bantalan dan keseimbangan rotor mekanis dirujuk ke Bidang 02 Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi keunggulan kunci penguat terpisah dibanding PMDC yang dibahas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan pelemahan medan hingga arus I_f terlalu kecil sehingga motor rentan mengalami overspeed tak terkendali atau percikan parah akibat distorsi reaksi jangkar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh rugi riak (ripple) arus dari catu daya penyearah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan performa motor penguat terpisah ketika dicatu DC murni vs DC beriak dari penyearah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor bentuk (form factor) arus dan memprediksi derating pemanasan serta penurunan kualitas komutasi.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi operasi ripple-free IEEE Std 113 (kurang dari 6% peak-to-peak atau kurang dari 2% rms) [S2]; kenaikan rugi tembaga I_rms² R_a akibat komponen AC [S2]; kenaikan rugi besi dan pemanasan tambahan pada motor yang dirancang untuk baterai/DC murni. Sumber: [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>FF = I_rms / I_avg (faktor bentuk); I_ripple,rms = komponen arus AC efektif (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_rms = √(I_avg² + I_ripple,rms²). Rasio rugi tembaga penyearah terhadap DC murni adalah FF² = (I_rms / I_avg)².</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berarus rata-rata 40 A dicatu penyearah 1-fasa setengah terkendali dengan FF = 1,18. Maka I_rms = 47,2 A dan rugi tembaga jangkar naik sebesar 1,18² = 1,39× (+39%) dibanding catu DC murni! Latihan: hitung persentase kenaikan rugi tembaga jika memakai penyearah 3-fasa jembatan penuh dengan FF = 1,03.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis sudut penyalaan (firing angle) rangkaian thyristor penyearah secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan penting saat memilih catu daya eksitasi dan jangkar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengukur arus jangkar hanya dengan amperemeter kumparan putar (nilai rata-rata) sehingga gagal mendeteksi arus efektif (true RMS) yang memanaskan belitan.</p>
  </details>
  <details>
  <summary><h3>E. Kurva efisiensi, daya masukan, dan pemisahan rugi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi menyeluruh motor penguat terpisah termasuk rugi medan P_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun neraca daya lengkap dari input total (P_a + P_f) hingga daya poros mekanis.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi total η = P_out / (V_a I_a + V_f I_f) [S2]; pemisahan rugi tetap (besi, gesekan/angin, dan medan pada eksitasi konstan) terhadap rugi variabel (I_a² R_a) [S1]; kondisi efisiensi maksimum saat rugi variabel sama dengan rugi tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>P_cu,a = I_a² R_a (W); P_cu,f = V_f I_f (W); P_rot = rugi rotasi (W); η = efisiensi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_in,tot = V_a I_a + V_f I_f. P_out = P_in,tot - (I_a² R_a + V_f I_f + P_rot). Efisiensi maksimum terjadi saat I_a = √[(P_rot + V_f I_f) / R_a].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 240 V memiliki R_a = 0,4 Ω, V_f I_f = 360 W, P_rot = 440 W (total rugi tetap = 800 W). Efisiensi maksimum dicapai pada I_a = √(800 / 0,4) = 44,7 A (rugi tembaga jangkar 800 W, total rugi 1.600 W). Daya input jangkar 240×44,7 = 10.728 W, input total 11.088 W, P_out = 9.488 W, η_max = 85,6%. Latihan: hitung efisiensi pada beban ringan I_a = 15 A.</p>
  <h4>Batas Cakupan</h4><p>Rugi nyasar beban (stray load loss) disederhanakan; perhitungan uji Swinburne rinci dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perbandingan efisiensi dengan PMDC pada Bab 6 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan daya eksitasi medan V_f I_f ke dalam penyebut rumus efisiensi motor penguat terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Eksitasi Medan, Saturasi Magnetik, dan Proteksi Kehilangan Medan</h2></summary>
<p><strong>Catatan:</strong> Membahas fenomena nonlinier magnetisasi inti besi, strategi field forcing/economizer, serta bahaya fatal field loss pada motor DC penguat terpisah.</p>
  <details>
  <summary><h3>A. Kurva magnetisasi B–H dan efek saturasi pada E_a vs I_f</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fluks tidak lagi sebanding lurus dengan I_f pada eksitasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca kurva saturasi open-circuit characteristic (OCC) dan menentukan titik lutut (knee point).</p>
  <h4>Poin bahasan</h4><p>Bentuk nonlinier kurva E_a vs I_f pada kecepatan konstan [S1]; daerah linier, lutut saturasi, dan daerah jenuh; trade-off antara penguatan torsi maksimum dan rugi tembaga medan berlebih [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>OCC = open-circuit characteristic; E_0 = GGL tanpa beban (V); I_f,knee = arus medan titik lutut (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada uji OCC (I_a = 0, ω = ω_ref konstan), ukur E_a terhadap kenaikan I_f bertahap dari 0 hingga 120% nominal [S2]. Fluks relatif Φ/Φ_nom = E_a / E_a,nom.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.500 rpm, data OCC menunjukkan: I_f = 1,0 A → E_a = 140 V; I_f = 1,5 A → E_a = 200 V; I_f = 2,0 A → E_a = 240 V; I_f = 2,5 A → E_a = 262 V. Kenaikan I_f +25% (dari 2,0 ke 2,5 A) hanya menambah E_a +9,2%, tetapi menaikkan rugi medan (I_f² R_f) sebesar 1,25² = 1,56× (+56%). Latihan: tentukan apakah titik 2,5 A masih efisien.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva histeresis spesifik paduan baja silikon per jenis laminasi.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis keakuratan model pelemahan medan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus linier Φ = c_f I_f jauh di atas titik lutut saturasi sehingga estimasi kecepatan meleset 10%–20%.</p>
  </details>
  <details>
  <summary><h3>B. Reaksi jangkar dan efek demagnetisasi pada pelemahan medan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bahaya penguatan distorsi medan lintang ketika fluks utama diturunkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan rasio MMF jangkar terhadap MMF medan sebagai indikator risiko komutasi.</p>
  <h4>Poin bahasan</h4><p>Pada mode pelemahan medan, MMF utama (N_f I_f) berkurang drastis sementara arus jangkar I_a tetap tinggi [S1]; pergeseran sumbu netral magnetik memicu percikan sikat dan tegangan bar-to-bar tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_a = MMF jangkar (A-lilitan); F_f = MMF medan (A-lilitan); rasio k_ar = F_a / F_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko komutasi dengan membandingkan rasio k_ar pada kecepatan dasar vs kecepatan maksimum. Pastikan batas pelemahan medan tidak melampaui rasio desain pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan dasar, F_f = 2.400 A-lilitan dan F_a = 1.600 A-lilitan (rasio 0,67). Saat dilemahkan ke 2,5× kecepatan dasar dengan I_a penuh, F_f turun ke 960 A-lilitan sehingga rasio melompat menjadi 1.600 / 960 = 1,67 — memicu risiko flashover komutator! Latihan: hitung batas arus jangkar aman bila rasio maksimum yang diizinkan adalah 1,1.</p>
  <h4>Batas Cakupan</h4><p>Solusi belitan kompensasi dijelaskan sebagai prinsip mesin berbelit di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batasan praktis rasio CPSR di Bab 3 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas kecepatan field weakening tanpa memeriksa penurunan rasio F_f / F_a.</p>
  </details>
  <details>
  <summary><h3>C. Field forcing (pemaksaan medan) untuk respons torsi cepat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik penerapan tegangan medan sementara lebih tinggi dari nominal untuk mengatasi τ_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu bangun fluks saat tegangan pemaksaan diberikan pada belitan medan.</p>
  <h4>Poin bahasan</h4><p>Penerapan V_f,force > V_f,nom (misalnya 1,5–2,0×) sesaat ketika motor membutuhkan pemulihan fluks cepat [S4]; pembatasan durasi agar tidak melebihi batas termal belitan; transisi kembali ke V_f,nom saat I_f mencapai target.</p>
  <h4>Definisi &amp; notasi</h4><p>V_f,force = tegangan pemaksaan medan (V); t_rise = waktu mencapai I_f,nom (s); τ_f = L_f / R_f (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons arus: I_f(t) = (V_f,force / R_f) × (1 - e^(-t/τ_f)). Waktu mencapai target I_target: t = -τ_f × ln(1 - I_target R_f / V_f,force).</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan R_f = 80 Ω, L_f = 16 H (τ_f = 0,2 s), I_target = 2,0 A (V_f,nom = 160 V). Tanpa forcing, mencapai 95% I_target butuh 3τ_f = 0,60 s. Dengan forcing 2× (V_f,force = 320 V), waktu mencapai 2,0 A hanya t = -0,2 × ln(1 - 160/320) = 0,139 s (4,3× lebih cepat!). Latihan: hitung t untuk V_f,force = 240 V.</p>
  <h4>Batas Cakupan</h4><p>Batas tegangan isolasi maksimum belitan harus diverifikasi sesuai datasheet pabrikan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada akselerasi balik arah di penggerak industri Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tegangan field forcing aktif terus-menerus tanpa umpan balik arus I_f sehingga belitan medan terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Mode field economizer saat motor berhenti (standstill)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurangan arus medan saat motor diam untuk menekan panas tanpa menghilangkan magnetisasi sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan penghematan daya panas dan aturan histeresis pengaktifan field economizer.</p>
  <h4>Poin bahasan</h4><p>Saat motor dalam keadaan standstill dengan I_a = 0, rugi I_f² R_f tetap terjadi jika I_f penuh dipertahankan karena pendinginan kipas rotor berhenti [S4]; economizer menurunkan I_f ke 30%–50% nominal; mekanisme histeresis untuk mencegah osilasi aktif/nonaktif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f,eco = arus medan mode hemat (A); P_f,eco = rugi daya mode hemat (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio pengurangan panas: P_f,eco / P_f,nom = (I_f,eco / I_f,nom)². Pastikan interlock mengembalikan I_f ke 100% sebelum torsi start penuh diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah memiliki P_f,nom = 400 W. Saat diam dalam mode field economizer pada I_f,eco = 40% I_f,nom, panas medan turun menjadi 0,4² × 400 = 64 W (penghematan 84% panas!). Latihan: hitung energi panas yang dihemat bila motor standby 6 jam per hari selama 300 hari kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penentuan kurva derating pendinginan kipas terpisah secara CFD.</p>
  <h4>Keterkaitan</h4><p>Menjaga umur isolasi belitan medan pada aplikasi start-stop sering (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Langsung memberi perintah torsi penuh saat I_f masih di level economizer 40% sehingga arus jangkar melonjak tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya kehilangan medan (field loss) dan koordinasi FLR</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis skenario putusnya rangkaian medan saat jangkar berenergi dan wajibnya proteksi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu trip aman Field-Loss Relay (FLR) dan membedakan dampak beban ringan vs berat.</p>
  <h4>Poin bahasan</h4><p>Tanpa beban: fluks menuju fluks residu menyebabkan percepatan destruktif (overspeed) dalam kurang dari 1 detik [S4]; berbeban penuh: torsi jatuh sehingga motor stall dan arus jangkar melonjak [S4]; kewajiban FLR memutus konverter jangkar dalam 100–200 ms [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>FLR = field-loss relay; I_f,trip = ambang arus trip FLR (A); t_trip = waktu tunda pemutusan (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel ambang I_f,trip sekitar 10%–20% di bawah I_f,min pada kondisi pelemahan medan maksimum (bukan di bawah I_f,nom agar tidak false-trip!). Hubungkan kontak bantu FLR secara seri dengan rangkaian enable/trip konverter jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor memiliki I_f,nom = 2,5 A dan beroperasi pada field weakening hingga I_f,min = 1,0 A. Bila FLR disetel keliru di 2,0 A, motor akan sering nuisance-trip. Setting aman adalah 0,80–0,85 A dengan waktu trip ≤ 150 ms. Latihan: jelaskan apa yang terjadi bila FLR gagal mendeteksi putus kabel F1 saat motor berputar tanpa beban.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi sirkuit pemutus kontaktor/MCB eksternal merujuk ke Bab Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keselamatan wajib sebelum komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan proteksi arus lebih jangkar (OLR) untuk menangkap kondisi field loss pada motor tanpa beban.</p>
  </details>
  <details>
  <summary><h3>F. Pengujian polaritas dan jatuh impedansi AC belitan medan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemeriksaan lilitan terhubung singkat (shorted turns) pada kumparan kutub medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prosedur uji polaritas dan impedansi AC guna mendeteksi cacat tersembunyi kumparan medan.</p>
  <h4>Poin bahasan</h4><p>Resistansi DC sering kurang peka terhadap 1–2 lilitan terhubung singkat [S2]; uji jatuh impedansi AC per kutub medan sangat sensitif mengungkap ketidakseimbangan [S2]; verifikasi polaritas N–S–N–S memakai kompas atau tegangan induksi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_pole = impedansi AC satu kumparan kutub (Ω); %ΔZ = deviasi impedansi antar-kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasok tegangan AC rendah terkendali ke rangkaian medan (dengan jangkar terlepas), ukur jatuh tegangan V_AC tiap kutub. Deviasi >10% mengindikasikan lilitan terhubung singkat pada kutub bertegangan paling rendah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor 4-kutub dipasok 40 V AC ke seri kumparan medan, pembacaan per kutub: 11,4 V, 11,2 V, 6,1 V, dan 11,3 V. Kutub ke-3 mengalami jatuh tegangan 46% lebih rendah dari rata-rata 3 kutub lain (11,3 V), menandakan indikasi kuat hubung singkat antar-lilitan. Latihan: hitung deviasi persen ketiga kutub sehat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur penggulungan ulang (rewinding) kumparan medan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji parameter R_f di Bab 2 dan troubleshooting Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tegangan medan DC penuh tanpa mengecek polaritas kutub terlebih dahulu pada motor pasca-perbaikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Material Magnet Permanen dan Karakteristik Demagnetisasi Motor PMDC</h2></summary>
<p><strong>Catatan:</strong> Membahas sifat fisika, kurva demagnetisasi kuadran kedua, dan kerentanan termal dari magnet Ferit, Alnico, SmCo, dan NdFeB pada motor PMDC.</p>
  <details>
  <summary><h3>A. Parameter utama kurva B–H kuadran kedua: B_r, H_c, dan (BH)_max</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan besaran magnetik yang menentukan kekuatan torsi dan ketahanan terhadap demagnetisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan kurva demagnetisasi normal (B–H) dan intrinsik (J–H) dari lembar data pabrikan magnet.</p>
  <h4>Poin bahasan</h4><p>Arti kerapatan fluks remanen B_r sebagai penentu fluks celah udara [S3]; koersivitas H_c dan H_cJ sebagai ketahanan melawan medan balik jangkar [S3]; produk energi maksimum (BH)_max sebagai ukuran efisiensi volume magnet.</p>
  <h4>Definisi &amp; notasi</h4><p>B_r = remanensi (T); H_c = koersivitas normal (kA/m); H_cJ = koersivitas intrinsik (kA/m); (BH)_max = produk energi maksimum (kJ/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam estimasi fluks kasar: Φ_PM ≈ B_g × A_pole, dengan B_g kurang dari B_r akibat reluktansi celah udara. Pastikan titik operasi beban selalu berada di atas titik lutut (knee) kurva B–H untuk mencegah hilangnya magnetisasi permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Magnet ferit memiliki B_r = 0,40 T dan (BH)_max ≈ 30 kJ/m³, sedangkan NdFeB memiliki B_r = 1,25 T dan (BH)_max ≈ 320 kJ/m³ (~10,7× lebih padat energi). Latihan: hitung perkiraan luas kutub minimum ferit dibanding NdFeB untuk menghasilkan fluks celah udara Φ_PM yang sama (abaikan kebocoran).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses metalurgi sintering atau pencetakan injeksi magnet di pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan material magnet pada subbab berikutnya dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap B_r sama persis dengan kerapatan fluks aktual B_g di celah udara rotor.</p>
  </details>
  <details>
  <summary><h3>B. Magnet Ferit (Keramik): ekonomi, korosi, dan risiko suhu dingin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi karakteristik khas magnet ferit SrO/BaO·Fe₂O₃ yang paling umum di PMDC ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa magnet ferit justru paling rentan mengalami demagnetisasi pada suhu rendah (≤0 °C).</p>
  <h4>Poin bahasan</h4><p>Biaya rendah, ketahanan korosi unggul tanpa pelapisan [S3]; koefisien suhu positif pada koersivitas (H_c turun saat suhu turun di bawah 0 °C) [S5]; alasan perlunya pembatasan arus stall/start/plug-reverse pada lingkungan dingin [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>α_Br ≈ -0,2%/°C (ferit); α_Hc ≈ +0,3% s.d. +0,4%/°C (ferit); T_min = suhu ambien operasi minimum (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan remanensi kasar: B_r(T) = B_r(20°C) × [1 + α_Br (T - 20)]. Untuk ferit, pada T = -20 °C (ΔT = -40 °C), B_r naik ~8%, tetapi H_c turun ~12%–16% sehingga titik lutut masuk ke daerah kerja!</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC ferit untuk winch luar ruang dioperasikan pada -15 °C (ΔT = -35 °C). Dengan α_Hc = +0,35%/°C, koersivitas turun 12,25%. Ditambah pelumas bantalan mengental yang meningkatkan arus start, risiko demagnetisasi meningkat tajam [S5]. Latihan: hitung kenaikan B_r pada -15 °C dengan α_Br = -0,2%/°C.</p>
  <h4>Batas Cakupan</h4><p>Hanya fokus pada perilaku magnet di dalam motor; spesifikasi pelumas suhu rendah dibahas di Bidang 02.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas arus controller Bab 7 dan studi kasus suhu rendah Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan umum 'semakin dingin semakin aman untuk semua magnet' pada magnet ferit.</p>
  </details>
  <details>
  <summary><h3>C. Magnet Neodymium (NdFeB): kerapatan energi tinggi dan risiko panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keunggulan serta kerentanan termal dan korosi magnet tanah jarang NdFeB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih grade suhu NdFeB dan memahami kebutuhan pelapisan anti-korosi pada lingkungan lembap.</p>
  <h4>Poin bahasan</h4><p>Produk energi terbesar untuk motor bervolume mini dengan torsi tinggi [S3]; rentan oksidasi sehingga wajib dilapisi Ni, Zn, atau epoksi [S3]; kebalikan ferit, koersivitas NdFeB turun tajam saat suhu naik (risiko demagnetisasi panas) [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_curie ≈ 310–350 °C (NdFeB); kelas suhu N (80 °C), M (100 °C), H (120 °C), SH (150 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk grade N standar, α_Hc ≈ -0,55% s.d. -0,65%/°C. Pastikan suhu magnet aktual T_mag = T_amb + ΔT_rise ≤ T_grade - 15 °C margin keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor robotika memakai NdFeB grade N (batas 80 °C). Bila suhu ambien 40 °C dan kenaikan suhu internal saat beban puncak 50 °C, T_mag = 90 °C (melampaui batas 80 °C!). Solusi: naikkan grade ke H (120 °C) atau batasi arus RMS controller. Latihan: hitung penurunan H_c pada kenaikan ΔT = +60 °C dengan α_Hc = -0,6%/°C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis rantai pasok global dan biaya komoditas logam tanah jarang.</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi proteksi termal motor PMDC presisi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai magnet NdFeB tanpa pelapisan di area lembap sehingga permukaan korosi dan pecah menempel ke rotor.</p>
  </details>
  <details>
  <summary><h3>D. Magnet Alnico dan Samarium-Cobalt (SmCo) untuk lingkungan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan Alnico dan SmCo sebagai opsi khusus suhu tinggi dan stabilitas ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan kapan Alnico atau SmCo lebih unggul dibandingkan Ferit dan NdFeB.</p>
  <h4>Poin bahasan</h4><p>Alnico: stabilitas suhu sangat lebar hingga ~500 °C, tahan korosi alami, tetapi H_c sangat rendah sehingga mudah terdemagnetisasi bila rotor dikeluarkan dari stator (tanpa keeper) [S3]; SmCo: tahan demagnetisasi luar biasa, kerja hingga ~350 °C, biaya sangat tinggi (umumnya medis/kedirgantaraan) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>T_max,Alnico ≈ 500 °C; T_max,SmCo ≈ 350 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perakitan: rotor motor Alnico tidak boleh dilepas dari stator magnetiknya tanpa prosedur re-magnetisasi pasca-perakitan atau keeper feromagnetik. SmCo dapat beroperasi dekat batas suhu tanpa kehilangan fluks permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Alat bedah ortopedi autoklaf (sterilisasi uap 134 °C berulang) memilih motor SmCo alih-alih NdFeB grade N agar torsi stabil tanpa penurunan fluks [S3]. Latihan: buat tabel keputusan 4 material magnet berdasarkan suhu kerja, biaya, dan risiko demagnetisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aplikasi sensor efek Hall atau kumparan suara (voice coil).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan di aplikasi industri dan medis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membongkar motor Alnico lawas untuk membersihkan bantalan tanpa mengetahui bahwa pencabutan rotor akan merusak kekuatan magnetnya.</p>
  </details>
  <details>
  <summary><h3>E. Demagnetisasi reversibel, irreversibel, dan mekanisme arus puncak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kehilangan fluks sementara yang pulih saat dingin dari kehilangan permanen akibat lonjakan arus jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas arus puncak maksimum (I_demag) agar titik operasi magnet tetap aman.</p>
  <h4>Poin bahasan</h4><p>Kehilangan reversibel pulih ketika suhu kembali normal; kehilangan irreversibel terjadi bila medan balik dari reaksi jangkar (H_a) menekan kurva magnet melewati titik lutut [S3][S5]; mengapa arus start langsung (DOL), stall, dan plug-reversing sangat berbahaya bagi PMDC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_peak,max = batas arus puncak sebelum demagnetisasi (A); H_a = medan magnet balik reaksi jangkar (kA/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan arus stall I_stall = V_a / R_a terhadap batas I_demag pabrikan. Jika I_stall > I_demag, pengendali arus aktif (current limit) wajib dipasang di controller [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V memiliki R_a = 0,4 Ω dan batas demagnetisasi I_demag = 45 A. Tanpa controller, arus stall I_stall = 24 / 0,4 = 60 A (+33% di atas I_demag!), menyebabkan kehilangan fluks permanen. Latihan: tentukan batas arus limit controller yang aman (berikan margin 20% di bawah I_demag).</p>
  <h4>Batas Cakupan</h4><p>Pemulihan re-magnetisasi menggunakan magnetizer kapasitor berdaya tinggi hanya disebut sebatas prinsip.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis mutlak kewajiban current limit pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan motor PMDC berdaya menengah langsung ke baterai atau aki melalui sakelar mekanis tanpa pembatas arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Karakteristik Elektromekanis dan Kinerja Motor PMDC</h2></summary>
<p><strong>Catatan:</strong> Menganalisis persamaan garis lurus torsi-kecepatan, titik stall, batas termal kontinu, dan perilaku pembalikan arah motor PMDC.</p>
  <details>
  <summary><h3>A. Persamaan linier V_a = K_e ω + I_a R_a dan titik operasi ideal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan tanpa beban, titik beban nominal, arus, dan daya mekanis PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan seluruh besaran kinerja motor PMDC hanya dari tiga parameter utama (K_e/K_t, R_a, V_a).</p>
  <h4>Poin bahasan</h4><p>Fluks magnet konstan menyederhanakan model motor PMDC menjadi hubungan linier murni [S5]; keterkaitan langsung ω_0 = V_a / K_e dan T_stall = K_t × (V_a / R_a); efek jatuh tegangan sikat 0,5–2,0 V pada motor tegangan rendah (6–24 V).</p>
  <h4>Definisi &amp; notasi</h4><p>ω_0 = kecepatan tanpa beban ideal (rad/s); I_0 = arus tanpa beban/gesekan (A); T_stall = torsi macet (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = (V_a - I_a R_a) / K_e; T_em = K_t I_a; P_out = T_em × ω - P_rot; η = P_out / (V_a I_a). Dalam SI ideal, K_e (V·s/rad) = K_t (N·m/A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh nyata motor PMDC 24 V: R_a = 0,5 Ω, K_e = K_t = 0,06 V·s/rad (N·m/A) [S5]. Diperoleh ω_0 = 24 / 0,06 = 400 rad/s (≈3.820 rpm). Pada torsi T = 0,6 N·m: I_a = 0,6 / 0,06 = 10 A, E_a = 24 - (10×0,5) = 19 V, ω = 19 / 0,06 = 316,7 rad/s (≈3.024 rpm), P_out = 190 W, P_in = 240 W, η ≈ 79,2% (rugi tembaga 50 W) [S5]. Latihan: hitung ulang kecepatan dan efisiensi bila beban naik menjadi 0,9 N·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rugi inti nonlinier pada frekuensi PWM switching tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap kurva penguat terpisah Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan nominal dengan kecepatan tanpa beban (ω_0) tanpa mengurangi jatuh tegangan I_a R_a.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi stall (macet): arus maksimum dan bahaya termal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi besar arus dan torsi saat poros terkunci (ω = 0) serta waktu ketahanan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung I_stall, daya panas sesaat, dan memverifikasi kurva aman termal rotor.</p>
  <h4>Poin bahasan</h4><p>Saat ω = 0 maka E_a = 0 sehingga hanya R_a yang membatasi arus [S5]; torsi stall maksimum tetapi efisiensi menjadi 0% karena seluruh daya input berubah menjadi panas I_stall² R_a; laju kenaikan suhu jangkar yang cepat tanpa aliran udara kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>I_stall = V_a / R_a (A); P_stall = V_a² / R_a (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio I_stall / I_nom untuk menilai lonjakan start langsung. Pada motor PMDC, rasio ini umumnya 4× hingga 10× nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan motor 24 V (R_a = 0,5 Ω, I_nom = 10 A): saat macet, I_stall = 24 / 0,5 = 48 A (4,8× arus kerja!), torsi T_stall = 0,06 × 48 = 2,88 N·m, dan daya panas P_stall = 24 × 48 = 1.152 W [S5]. Membiarkan kondisi stall lebih dari beberapa detik akan membakar isolasi enamel jangkar. Latihan: hitung P_stall jika tegangan sumber naik ke 28 V (aki baru diisi penuh).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koefisien perpindahan panas konveksi internal secara 3D.</p>
  <h4>Keterkaitan</h4><p>Mendasari setelan proteksi arus lebih elektronik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya listrik stall (1.152 W) sebagai rating daya mekanis kontinu motor.</p>
  </details>
  <details>
  <summary><h3>C. Kurva efisiensi dan batas daya maksimum (T = 0,5 T_stall)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik daya mekanis puncak dan perbedaannya dengan titik efisiensi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan titik operasi efisiensi tertinggi (ideal untuk baterai) dari titik daya mekanis puncak.</p>
  <h4>Poin bahasan</h4><p>Daya mekanis P_m = T × ω mencapai puncak saat T = 0,5 T_stall dan ω = 0,5 ω_0 (tetapi efisiensi hanya ≤50%!); titik efisiensi maksimum justru terjadi jauh lebih dekat ke ω_0 (arus relatif kecil) [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_m,max = V_a² / (4 R_a) (W); I_ηmax = √(I_0 × I_stall) (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada beban gesek I_0 > 0, efisiensi puncak tercapai di I_ηmax = √(I_0 × I_stall) dengan η_max = [1 - √(I_0 / I_stall)]². Jangan pernah mengoperasikan PMDC terus-menerus di titik P_m,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk motor 24 V (I_stall = 48 A, I_0 = 1,2 A): daya mekanis teoretis puncak P_m,max = 24² / (4 × 0,5) = 288 W pada I_a = 24 A (η kurang dari 50%, sangat panas!). Efisiensi maksimum justru dicapai di I_a = √(1,2 × 48) = 7,59 A dengan η_max = [1 - √(1,2/48)]² = 70,9% (atau lebih tinggi bila rugi besi dihitung terpisah). Latihan: hitung P_m dan η saat I_a = 24 A.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan rumus I_ηmax mengasumsikan I_0 konstan terhadap kecepatan.</p>
  <h4>Keterkaitan</h4><p>Panduan krusial dalam pemilihan ukuran motor peralatan bertenaga baterai (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memilih motor PMDC berdasarkan spesifikasi 'max power' di titik 50% stall sebagai titik kerja kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Arah putar dua arah dan pengaruh sudut geser sikat (brush offset)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tidak semua motor PMDC boleh dibalik arah putarnya sembarangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi desain bidirectional vs unidirectional sebelum merancang pembalikan polaritas.</p>
  <h4>Poin bahasan</h4><p>Secara teori membalik polaritas sumber membalik arah putar [S5]; namun beberapa PMDC hemat biaya memiliki sudut geser sikat (brush offset) sengaja agar optimal di satu arah; pembalikan motor offset memperburuk percikan api, bising, dan kecepatan berbeda antara maju vs mundur [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_offset = sudut geser sikat terhadap bidang netral geometris (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji verifikasi lapangan: ukur kecepatan tanpa beban (rpm) dan arus (I_0) pada polaritas (+/−) lalu (−/+). Selisih >5% menandakan adanya brush offset searah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor kipas radiator 12 V diuji di bangku: arah CW menghasilkan 3.200 rpm (I_0 = 1,8 A), sedangkan CCW menghasilkan 3.650 rpm (I_0 = 3,1 A, percikan jelas). Perbedaan 14% ini membuktikan motor didesain searah (unidirectional). Latihan: sebutkan aplikasi yang aman memakai motor brush-offset vs wajib zero-offset.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan geometri mekanis pemegang sikat sudut miring (trailing/leading) dari Buku 04.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi winch/jendela otomatis/penggerak H-bridge di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang pengendali H-bridge dua arah pada motor PMDC eks-peralatan searah tanpa verifikasi zero-offset.</p>
  </details>
  <details>
  <summary><h3>E. Ketiadaan pelemahan medan dan konsekuensi rentang kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas atas kecepatan PMDC dibandingkan motor penguat terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi trade-off tanpa field weakening dan kapan harus menaikkan tegangan suplai.</p>
  <h4>Poin bahasan</h4><p>Karena fluks stator tetap berasal dari magnet permanen, tidak ada rangkaian medan yang dapat dilemahkan [S5]; operasi di atas kecepatan dasar hanya mungkin melalui kenaikan tegangan V_a (selama isolasi dan komutator mengizinkan) [S5]; akibatnya batas atas CPSR = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_max,PMDC ≈ V_a,max / K_e (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika aplikasi memerlukan kecepatan lebih tinggi dari ω_0 pada V_a,nom, pilih salah satu: ubah rasio gir mekanis, ganti motor dengan K_e lebih rendah, atau beralih ke motor penguat terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V memiliki ω_0 = 3.820 rpm. Jika mesin memerlukan 5.000 rpm pada beban ringan, menaikkan tegangan ke 32 V akan melampaui rating isolasi sikat dan merusak komutator. Solusi tepat: pilih varian K_e = 0,045 V·s/rad (ω_0 ≈ 5.093 rpm pada 24 V). Latihan: hitung dampak penurunan K_e tersebut terhadap arus yang dibutuhkan untuk menghasilkan torsi 0,6 N·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik field-weakening elektronik pada motor PMSM/BLDC berbasis arus sumbu-d (I_d).</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan kinerja tunak sebelum masuk ke kendali PWM PMDC di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan suplai jauh melampaui pelat nama sekadar untuk mengejar kecepatan tinggi tanpa memeriksa batas arus puncak dan kecepatan periferal komutator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kendali Kecepatan dan Torsi PMDC dengan PWM dan Pembatas Arus</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prinsip modulasi lebar pulsa (PWM), topologi H-bridge, pembatasan arus aktif, dan pengereman regeneratif pada motor PMDC.</p>
  <details>
  <summary><h3>A. Prinsip PWM: tegangan rata-rata vs duty cycle</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tegangan efektif jangkar dan kecepatan motor PMDC saat dikendalikan oleh sakelar PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi kecepatan motor pada duty cycle tertentu serta merumuskan dampak efisiensi dibanding pengatur linier.</p>
  <h4>Poin bahasan</h4><p>Sakelar MOSFET/IGBT bekerja jenuh (rugi sangat kecil) atau mati [S5]; tegangan rata-rata V_avg = D × V_supply [S5]; keunggulan dibanding resistor seri yang membuang panas I_a² R_ext.</p>
  <h4>Definisi &amp; notasi</h4><p>D = duty cycle (0–1 atau 0%–100%); f_sw = frekuensi pensaklaran PWM (kHz); V_avg = tegangan rata-rata (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_avg = D × V_supply. Dengan beban torsi T konstan (I_a = T / K_t), kecepatan tunak: ω = (D × V_supply - I_a R_a) / K_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan motor PMDC 24 V (R_a = 0,5 Ω, K_e = K_t = 0,06, beban 0,6 N·m → I_a = 10 A). Pada D = 75% (0,75), V_avg = 18 V, sehingga ω = (18 - 5) / 0,06 = 216,7 rad/s (≈2.069 rpm, atau ~68% dari kecepatan 24 V) [S5]. Latihan: hitung duty cycle D agar motor berputar tepat pada 1.500 rpm (157,1 rad/s) dengan beban torsi sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian gate driver bootstrap atau tata letak PCB proteksi EMI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan persamaan mekanis Bab 6 ke rangkaian kendali praktis.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kecepatan pada PWM 50% sebagai tepat 50% dari kecepatan penuh tanpa memperhitungkan jatuh tegangan I_a R_a yang konstan.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan frekuensi PWM dan analisis riak arus (current ripple)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan frekuensi pensaklaran optimal agar arus kontinu dan tidak menimbulkan bunyi bising akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung riak arus puncak-ke-puncak ΔI_pp berdasarkan induktansi jangkar L_a.</p>
  <h4>Poin bahasan</h4><p>Frekuensi terlalu rendah (kurang dari 500 Hz) menimbulkan riak arus tinggi, panas ekstra, dan torsi berdenyut; rentang 2–16 kHz menimbulkan dengung akustik mengganggu; praktik umum industri memilih 16–25 kHz (ultrasonik) sambil menjaga rugi switching tetap rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔI_pp = riak arus puncak-ke-puncak (A); L_a = induktansi jangkar (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan maksimum saat D = 0,5 (worst case): ΔI_pp,max = V_supply / (4 × L_a × f_sw). Usahakan ΔI_pp,max ≤ 10%–20% dari I_nom.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V memiliki L_a = 0,8 mH dan I_nom = 10 A. Pada f_sw = 2 kHz, ΔI_pp,max = 24 / (4 × 0,0008 × 2000) = 3,75 A (37,5% ripple — terlalu tinggi!). Pada f_sw = 20 kHz, ΔI_pp,max = 0,375 A (3,75% — sangat halus dan bebas dengung). Latihan: tentukan f_sw minimum bila target ΔI_pp ≤ 1,0 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan rugi besi stator akibat frekuensi PWM puluhan kHz secara elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menjamin kompatibilitas filter EMI dan penurunan panas motor.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi PWM rendah (kurang dari 1 kHz) pada motor coreless/slotless berinduktansi mikrohenry sehingga arus melonjak liar.</p>
  </details>
  <details>
  <summary><h3>C. Pembatas arus (current limiting) untuk proteksi torsi dan magnet</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme kendali arus puncak dan rata-rata pada controller PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan nilai batas arus kontinu dan puncak agar gir, sikat, serta magnet aman saat jam/start.</p>
  <h4>Poin bahasan</h4><p>Karena T = K_t I_a, pembatasan arus langsung membatasi torsi mekanis maksimum [S5]; proteksi ganda terhadap panas jangkar, kerusakan mekanis gearbox, dan demagnetisasi magnet ferit/NdFeB [S5]; mode foldback vs chop-by-cycle.</p>
  <h4>Definisi &amp; notasi</h4><p>I_lim = batas arus aktif controller (A); I_peak,lim = batas arus transien singkat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel I_lim ≤ 1,1×–1,2× I_nom untuk tugas kontinu, dan I_peak,lim ≤ 2×–2,5× I_nom (dan wajib kurang dari 0,8× I_demag magnet) dengan batas waktu maksimal beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V (I_nom = 10 A, batas demagnetisasi 35 A) memutar gearbox plastik berbatas torsi 1,5 N·m (K_t = 0,06). Batas arus mekanis adalah I = 1,5 / 0,06 = 25 A. Karena 25 A kurang dari 0,8×35 A (28 A), setelan aman I_peak,lim = 24 A selama ≤ 2 detik. Latihan: jelaskan risiko jika I_peak,lim disetel 32 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian op-amp sensor arus shunt secara skematik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan fatal akibat stall yang dibahas pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan sekering lebur (fuse) lambat sebagai satu-satunya proteksi demagnetisasi pada motor PMDC.</p>
  </details>
  <details>
  <summary><h3>D. Topologi H-bridge 4-kuadran untuk PMDC dua arah</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kombinasi pensaklaran empat sakelar untuk operasi maju, mundur, pengereman, dan regenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan mode coast (freewheel), dynamic brake, dan regenerative braking pada H-bridge.</p>
  <h4>Poin bahasan</h4><p>Kombinasi Q1–Q4 menghasilkan tegangan ±V_supply maupun 0 V [S5]; kebutuhan dead-time untuk mencegah shoot-through (hubung singkat bus DC); peringatan bahaya plug-reversing pada kecepatan penuh [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadran I/III = motoring maju/mundur; Kuadran II/IV = pengereman regeneratif; t_dead = waktu mati pensaklaran (ns–µs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus balik regeneratif saat pengereman: I_gen = (E_a - V_bus) / R_a (bila E_a > V_bus) atau melalui PWM boost-action. Wajib sediakan resistor pengereman (dump resistor) jika catu daya berupa power supply AC-DC yang tidak bisa menyerap energi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V berputar pada 3.500 rpm (E_a = 22 V) lalu diperintahkan balik arah seketika (plug-reverse) ke -24 V. Tegangan total loop mencapai 22 + 24 = 46 V, sehingga arus awal I_a = 46 / 0,5 = 92 A (9,2× nominal — merusak magnet & sikat!). Solusi: batasi laju ramp V_avg dan aktifkan current limit. Latihan: hitung tegangan lonjakan pada bus DC bila tidak ada dump resistor saat pengereman mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi pengendali vektor atau kode mikrokontroler PWM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem kendali mini PMDC dengan penggerak industri penguat terpisah Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai H-bridge tanpa proteksi tegangan lebih bus DC (crowbar/TVS/dump resistor) pada catu daya searah non-regeneratif.</p>
  </details>
  <details>
  <summary><h3>E. Pengereman dinamis (resistor) vs regeneratif pada PMDC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai resistor pengereman eksternal dan energi kinetik yang harus diserap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih daya rating dan nilai ohm resistor pengereman untuk menghentikan beban berinersia.</p>
  <h4>Poin bahasan</h4><p>Pengereman dinamis memutus suplai dan menghubungkan jangkar ke resistor R_brk; pengereman regeneratif mengembalikan energi ke baterai/bus DC; penentuan tegangan maksimum sikat saat puncak pengereman [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_brk = resistansi pengereman (Ω); E_k = 0,5 × J × ω² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus pengereman awal maksimum: I_brk,0 = E_a / (R_a + R_brk). Pilih R_brk sehingga I_brk,0 ≤ I_peak,lim. Total energi yang diserap resistor (tanpa gesekan): E_R ≈ E_k × [R_brk / (R_a + R_brk)].</p>
  <h4>Contoh &amp; latihan</h4><p>Beban berinersia J = 0,02 kg·m² berputar pada ω = 300 rad/s (E_k = 0,5 × 0,02 × 300² = 900 J). Jika E_a = 18 V, R_a = 0,5 Ω, dan batas I_brk,0 = 20 A, maka R_a + R_brk ≥ 0,9 Ω → pilih R_brk = 0,47 Ω (I_brk,0 = 18,6 A). Energi panas di R_brk ≈ 900 × (0,47 / 0,97) = 436 J per pengereman. Latihan: hitung daya rata-rata resistor jika pengereman terjadi 10 kali per menit.</p>
  <h4>Batas Cakupan</h4><p>Pengereman mekanis elektromagnetik (spring-applied brake) dibahas di lingkup mekanikal atau Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi keselamatan berhenti cepat pada mesin bertenaga PMDC.</p>
  <h4>Kesalahan umum</h4><p>Menghubung-singkat terminal motor PMDC secara langsung (R_brk = 0) dari kecepatan tinggi tanpa memeriksa batas arus puncak I_demag.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengasutan (Starting) dan Manajemen Arus Inrush</h2></summary>
<p><strong>Catatan:</strong> Membandingkan strategi pengasutan aman untuk motor DC penguat terpisah dan PMDC tanpa memicu kerusakan komutator maupun demagnetisasi magnet.</p>
  <details>
  <summary><h3>A. Mengapa arus start langsung (DOL) tinggi dan syarat keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perbedaan risiko pengasutan langsung pada motor penguat terpisah dibanding motor seri/shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung arus inrush sesaat dan memutuskan kapan DOL diperbolehkan secara mekanis dan elektrikal.</p>
  <h4>Poin bahasan</h4><p>Saat t = 0, E_a = 0 sehingga I_start = V_a / R_a [S1]; secara mekanis motor penguat terpisah tidak memiliki ketidakstabilan fluks seperti motor seri, tetapi catu daya harus tahan arus lonjakan [S4]; batas komutasi dan I²t termal pada motor daya menengah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_start = arus mula (A); I²t = energi termal sesaat (A²·s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio I_start / I_nom. Untuk motor kecil (kurang dari 0,5 kW) dengan catu berbatas arus, DOL singkat masih umum; untuk motor industri (≥1 kW), wajib gunakan soft-start ramp tegangan atau starter tahanan bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah 5 kW (240 V, I_nom = 24 A, R_a = 0,8 Ω) mengalami I_start = 240 / 0,8 = 300 A (12,5× nominal!) jika dihubungkan DOL. Energi I²t selama 0,2 s adalah 300² × 0,2 = 18.000 A²·s. Latihan: hitung nilai resistor start eksternal R_ext agar arus start dibatasi pada 2× nominal (48 A).</p>
  <h4>Batas Cakupan</h4><p>Rangkaian starter 3-point/4-point klasik untuk motor shunt dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan ramp start pada Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan motor penguat terpisah 20 kW secara DOL ke bus DC kaku tanpa melihat rating arus puncak komutator.</p>
  </details>
  <details>
  <summary><h3>B. Urutan penyalaan wajib: medan terlebih dahulu (field-before-armature)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan logika interlock listrik yang menjamin fluks penuh tersedia sebelum jangkar diberi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang diagram urutan (sequence timing) start aman untuk motor penguat terpisah.</p>
  <h4>Poin bahasan</h4><p>Interlock wajib: aktifkan V_f, tunggu t ≥ 3τ_f (atau konfirmasi sensor I_f ≥ 90% nominal), baru aktifkan V_a [S4]; bahaya menyalakan motor dari kondisi demagnetisasi total di bawah beban [S4]; pelepasan urutan terbalik saat berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>t_pre_excite = waktu pra-eksitasi medan (s); I_f,ok = ambang konfirmasi eksitasi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan t_pre_excite ≥ 3 × (L_f / R_f) agar arus medan mencapai ≥ 95% nilai tunak sebelum kontaktor/konverter jangkar di-enable.</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan memiliki R_f = 100 Ω dan L_f = 22 H (τ_f = 0,22 s). Maka t_pre_excite minimum = 3 × 0,22 = 0,66 s (praktis disetel 1,0 s disertai kontak konfirmasi arus I_f ≥ 1,8 A untuk I_f,nom = 2,0 A). Latihan: hitung berapa persen arus medan yang tercapai jika operator hanya menunggu 0,22 s.</p>
  <h4>Batas Cakupan</h4><p>Logika pemrograman PLC/ladder diagram berada di cakupan Otomasi Industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi proteksi FLR yang telah dirinci di Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Memberi perintah start simultan ke penyearah jangkar dan penyearah medan tanpa jeda waktu.</p>
  </details>
  <details>
  <summary><h3>C. Pengasutan ramp tegangan pada penggerak DC modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan laju kenaikan tegangan (dv/dt atau dω/dt) agar arus start terkendali mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung waktu akselerasi minimum dari batas torsi arus puncak dan momen inersia beban.</p>
  <h4>Poin bahasan</h4><p>Konverter SCR/IGBT menaikkan referensi kecepatan secara linier (ramp) dari 0 hingga n_nom [S4]; tidak ada rugi panas di resistor start eksternal; integrasi langsung dengan pembatas arus I_lim [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_acc = waktu akselerasi (s); T_acc = T_max - T_L (torsi percepatan bersih, N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_acc = (J × Δω) / (T_max - T_L). Pastikan arus I_a selama t_acc tidak melebihi batas komutasi sesaat (umumnya 1,5×–2,0× I_nom selama ≤60 detik).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah (J_tot = 1,2 kg·m², n_nom = 1.500 rpm = 157,1 rad/s) membawa beban konstan T_L = 40 N·m dan dibatasi torsi maksimum T_max = 100 N·m (T_acc = 60 N·m). Waktu ramp minimum t_acc = (1,2 × 157,1) / 60 = 3,14 s. Latihan: hitung t_acc bila torsi beban meningkat menjadi 70 N·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva S-curve lanjutan untuk aplikasi lift penumpang.</p>
  <h4>Keterkaitan</h4><p>Berlaku langsung pada komisioning penggerak di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu ramp terlalu singkat (0,2 s) pada beban berinersia tinggi sehingga drive terus-menerus trip overcurrent.</p>
  </details>
  <details>
  <summary><h3>D. Soft-start pada motor PMDC bertenaga baterai</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara meredam lonjakan arus inrush dari baterai litium/aki yang berimpedansi dalam sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkalkulasi lonjakan tegangan jatuh pada baterai dan durasi soft-start PWM yang aman.</p>
  <h4>Poin bahasan</h4><p>Baterai Li-ion/timbal-asam mampu menyuplai arus puncak ratusan ampere seketika; perlunya ramp duty cycle D dari 5% ke 100% dalam 0,3–1,0 s [S5]; menghindari reset elektronik (brown-out) akibat jatuh tegangan baterai saat start.</p>
  <h4>Definisi &amp; notasi</h4><p>R_bat = resistansi dalam baterai (Ω); V_drop = I_start × R_bat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ramp PWM disertai pembatasan arus aktif. Pastikan V_bat - (I_lim × R_bat) tetap di atas tegangan cut-off modul kendali (MCU/BMS).</p>
  <h4>Contoh &amp; latihan</h4><p>Alat bertenaga baterai 20 V (R_bat = 0,08 Ω) memicu motor PMDC (R_a = 0,32 Ω). Tanpa soft-start, I_start = 20 / (0,08 + 0,32) = 50 A, menjatuhkan tegangan terminal baterai sebesar 50 × 0,08 = 4,0 V (sisa 16 V). Dengan pembatasan PWM I_lim = 25 A, drop hanya 2,0 V (sisa 18 V — aman!). Latihan: hitung jatuh tegangan bila dua motor start serentak tanpa pembatasan.</p>
  <h4>Batas Cakupan</h4><p>Desain sel baterai dan BMS berada di rumpun Penyimpanan Energi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perlindungan demagnetisasi Bab 5 dengan kontrol PWM Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melewati rangkaian controller dan menghubungkan motor PMDC langsung ke baterai untuk uji coba penuh.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi waktu akselerasi terhadap batas panas jangkar (I²t)</h3></summary>
  <p><strong>Catatan:</strong> Menilai akumulasi pemanasan rotor pada siklus pengasutan berulang (duty S4/S5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa apakah frekuensi start-stop per jam masih aman secara termal bagi belitan jangkar.</p>
  <h4>Poin bahasan</h4><p>Energi rugi tembaga selama start berulang menaikkan suhu belitan jauh lebih cepat daripada operasi kontinu [S2]; kapasitas termal sikat dan riser komutator [S5]; perhitungan rasio start per jam maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>E_cu,start = I_start² × R_a × t_acc (J); f_start = frekuensi start per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya panas rata-rata akibat start berulang: P_avg,start = (E_cu,start × f_start) / 3600 (W). Pastikan total daya panas rata-rata (start + run) ≤ kapasitas disipasi termal rating S1 motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor start dengan I_start = 40 A, R_a = 0,5 Ω selama t_acc = 2,0 s. Energi rugi tembaga tiap start = 40² × 0,5 × 2,0 = 1.600 J. Bila start dilakukan 60 kali/jam, P_avg,start = (1.600 × 60) / 3600 = 26,7 W. Bila frekuensi naik ke 360 kali/jam (tiap 10 detik), P_avg,start melonjak menjadi 160 W — berisiko overheat! Latihan: hitung batas start per jam agar P_avg,start ≤ 60 W.</p>
  <h4>Batas Cakupan</h4><p>Pola siklus kerja standar IEC 60034-1 dibahas lebih lengkap di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kelayakan aplikasi start-stop intensif.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa arus nominal kontinu tanpa menghitung kontribusi energi start berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Ward-Leonard Klasik dan Transisi ke Penggerak DC Statis</h2></summary>
<p><strong>Catatan:</strong> Menguraikan sejarah, prinsip kerja, dan efisiensi sistem Ward-Leonard sebagai fondasi pengendalian motor penguat terpisah modern.</p>
  <details>
  <summary><h3>A. Konfigurasi tiga mesin Ward-Leonard dan rentang kecepatan 25:1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran motor penggerak AC, generator DC penguat terpisah, dan motor DC beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menganalisis aliran daya dua arah pada sistem Ward-Leonard klasik.</p>
  <h4>Poin bahasan</h4><p>Motor AC memutar generator DC berkecepatan tetap; tegangan jangkar motor DC diatur secara mulus lewat eksitasi kecil pada generator [S4]; rentang kecepatan luas (~25:1) dengan kemampuan regenerasi mulus ke jaringan AC [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>G = generator DC penguat terpisah; M = motor DC penguat terpisah; P_f,G = daya medan generator (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan bus bersama V_a ≈ E_G = K_G I_f,G ω_G. Karena daya medan generator sangat kecil (kurang dari 3% daya utama), kendali penuh torsi dan kecepatan dicapai dengan pengatur arus kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem Ward-Leonard 100 kW, untuk membalik arah putar dan mengatur kecepatan dari 0 hingga 1.500 rpm, cukup mengatur arus medan generator I_f,G dari -4 A hingga +4 A (tegangan 110 V, daya hanya 440 W — sekitar 0,44% dari daya utama!). Latihan: jelaskan ke mana energi kinetik mengalir saat arus I_f,G diturunkan cepat pada beban berinersia tinggi.</p>
  <h4>Batas Cakupan</h4><p>Analisis generator DC secara terpisah dirujuk ke Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju penggerak DC thyristor/IGBT di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyangka sistem Ward-Leonard masih unggul efisiensi dibanding penggerak semikonduktor modern.</p>
  </details>
  <details>
  <summary><h3>B. Analisis rugi berantai tiga mesin vs konverter statis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi total berantai pada Ward-Leonard dibanding penggerak DC digital modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan kerugian energi tahunan untuk justifikasi proyek retrofit.</p>
  <h4>Poin bahasan</h4><p>Efisiensi Ward-Leonard merupakan perkalian efisiensi tiga mesin berputar: η_tot = η_AC × η_G × η_DC [S4]; pemeliharaan sikat dan komutator ganda (generator dan motor) [S4]; perbandingan terhadap efisiensi konverter thyristor modern (96%–98%).</p>
  <h4>Definisi &amp; notasi</h4><p>η_WL = efisiensi total sistem Ward-Leonard; η_drive = efisiensi konverter statis DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P_in = P_out / η_tot dan biaya energi tahunan = (P_in,WL - P_in,drive) × jam_operasi × tarif_kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban poros 50 kW: Ward-Leonard (η_AC = 91%, η_G = 88%, η_DC = 88%) memiliki η_WL = 0,91 × 0,88 × 0,88 = 70,5%, sehingga input = 70,9 kW (rugi 20,9 kW!). Retrofit ke konverter statis (η_conv = 97%) dan motor DC sama menghasilkan η_tot = 85,4%, input = 58,6 kW (hemat 12,3 kW!). Latihan: hitung penghematan biaya listrik selama 4.000 jam/tahun dengan tarif Rp1.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung biaya depresiasi modal atau pajak proyek industri.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai bahan studi kelayakan retrofit di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan efisiensi motor DC saja tanpa memperhitungkan rugi motor AC dan generator pada set MG.</p>
  </details>
  <details>
  <summary><h3>C. Kemampuan pengereman regeneratif intrinsik Ward-Leonard</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem MG tua masih dihargai pada tambang/penggulung lama karena regenerasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan alur balik energi dari beban poros ke jaringan AC melalui generator.</p>
  <h4>Poin bahasan</h4><p>Ketika E_M > E_G, arus jangkar berbalik arah secara otomatis tanpa sakelar mekanis [S4]; motor DC menjadi generator, generator DC menjadi motor, dan motor AC menjadi generator induksi/sinkron pengumpan balik ke jala-jala.</p>
  <h4>Definisi &amp; notasi</h4><p>E_M = GGL lawan motor (V); E_G = GGL generator (V); I_a,rev = (E_M - E_G) / (R_a,M + R_a,G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat regenerasi: E_M > E_G. Besarnya arus pengereman sebanding dengan selisih tegangan dibagi jumlah resistansi dua jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kecepatan diturunkan sedikit sehingga E_M = 415 V dan E_G = 400 V (dengan R_a,M + R_a,G = 0,3 Ω), arus regeneratif balik otomatis mengalir sebesar (415 - 400) / 0,3 = 50 A (daya balik ~20 kW ke motor AC/jaringan). Latihan: hitung arus bila E_G diturunkan terlalu cepat ke 340 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi balik daya (reverse power relay) pada gardu jaringan.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan operasi 4-kuadran konverter ganda di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan eksitasi generator seketika tanpa ramp sehingga memicu arus regeneratif melampaui batas komutasi dua mesin sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan perawatan mekanis pada sistem multi-mesin klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi beban pemeliharaan preventif yang mendorong pensiunnya sistem Ward-Leonard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar titik rawan tambahan dibanding sistem penggerak statis.</p>
  <h4>Poin bahasan</h4><p>Dua pasang komutator dan sikat (generator + motor) yang memerlukan pemeriksaan rutin [S4]; penyelarasan kopling (alignment) dan bantalan pada 3 mesin seporos; kebisingan akustik, ruang lantai luas, dan waktu henti (downtime) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = mean time between failures; MTTR = mean time to repair.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi total biaya kepemilikan (TCO) = energi + suku cadang sikat/bantalan + biaya jam henti produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu set MG memiliki 2 set sikat karbon (penggantian tiap 6 bulan) dengan waktu henti 8 jam/tahun dibanding konverter statis yang bebas sikat di sisi catu, beban perawatan mekanis turun ~50% (hanya tersisa pada motor DC beban). Latihan: sebutkan 3 kriteria teknis untuk memutuskan retrofit MG set ke drive thyristor.</p>
  <h4>Batas Cakupan</h4><p>Teknik perawatan sikat fisik merujuk penuh ke Buku 04.</p>
  <h4>Keterkaitan</h4><p>Mendukung pertimbangan transisi ke penggerak modern di Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh set MG ke motor AC VFD tanpa memeriksa apakah motor DC beban sebenarnya masih sehat dan cukup diganti catu dayanya.</p>
  </details>
  <details>
  <summary><h3>E. Kesesuaian beban dan alasan penggantian ke konverter SCR/IGBT</h3></summary>
  <p><strong>Catatan:</strong> Merangkum evolusi teknis dari mesin putar ke elektronika daya digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan padanan fungsional setiap elemen Ward-Leonard ke blok penggerak DC modern.</p>
  <h4>Poin bahasan</h4><p>Generator DC digantikan oleh jembatan thyristor 6-pulsa (atau 4-kuadran anti-paralel) [S4]; pengatur eksitasi generator digantikan oleh regulator sudut penyalaan digital; penambahan kendali ganda arus-kecepatan berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>SCR = silicon controlled rectifier (thyristor); 4Q = four-quadrant drive.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel pemetaan: Motor AC → Transformator/Reaktor saluran; Generator DC → Jembatan thyristor 4Q; Rheostat medan → Kontroler PI arus digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik kertas mengganti set MG 150 kW berusia 35 tahun dengan DC drive 4Q 150 kW tanpa mengganti motor DC penguat terpisah eksisting, memangkas ruang panel hingga 65% dan mempercepat respons kecepatan 5× lipat. Latihan: sebutkan verifikasi kondisi motor DC lama sebelum dipasang drive thyristor baru (cek isolasi & riak).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pemrograman parameter merek drive komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perancangan catu daya eksitasi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor DC lama (desain baterai/ripple-free) ke konverter SCR 1-fasa tanpa menambahkan reaktor perata (choke) arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perancangan Catu Daya Eksitasi dan Regulasi Arus Medan</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur suplai tegangan medan V_f, perbedaan kontrol tegangan vs kontrol arus, kompensasi termal, dan uji lapangan rangkaian medan.</p>
  <details>
  <summary><h3>A. Topologi suplai medan: penyearah tak terkendali vs terkendali</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan opsi rangkaian pembangkit arus medan DC dari sumber AC jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih topologi suplai medan sesuai kebutuhan presisi kecepatan dan mode pelemahan medan.</p>
  <h4>Poin bahasan</h4><p>Transformator + jembatan dioda + filter LC sederhana (untuk kecepatan dasar tetap) [S4]; jembatan semikonverter/thyristor 1-fasa (untuk field weakening dan field economizer) [S4]; variac + jembatan dioda untuk uji komisioning/laboratorium [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_ac,rms = tegangan sekunder trafo eksitasi (V); V_dc,avg = tegangan DC keluaran penyearah (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penyearah jembatan dioda 1-fasa beban sangat induktif (tanpa kapasitor besar): V_dc,avg ≈ 0,9 × V_ac,rms. Untuk penyearah thyristor penuh: V_dc,avg = 0,9 × V_ac,rms × cos(α).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor membutuhkan V_f = 180 V DC. Dengan penyearah jembatan dioda 1-fasa, tegangan AC trafo sekunder yang dibutuhkan adalah V_ac,rms = 180 / 0,9 = 200 V AC. Bila memakai penyearah thyristor dengan margin kontrol (α_nom ≈ 30°, cos 30° = 0,866), dibutuhkan V_ac,rms = 180 / (0,9 × 0,866) ≈ 231 V AC. Latihan: hitung V_dc pada α = 60°.</p>
  <h4>Batas Cakupan</h4><p>Rancangan detail inti magnetik transformator dibahas pada rumpun Transformator.</p>
  <h4>Keterkaitan</h4><p>Menyediakan tegangan kerja untuk regulasi arus pada subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai trafo eksitasi 200 V AC dengan jembatan thyristor untuk mode field forcing karena tidak menyisakan cadangan sudut penyalaan.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol tegangan medan (CV) vs kontrol arus medan (CC)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa regulasi arus (CC) wajib digunakan untuk menjaga stabilitas kecepatan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penyimpangan kecepatan akibat kenaikan suhu belitan pada mode CV dibanding CC.</p>
  <h4>Poin bahasan</h4><p>Pada mode tegangan tetap (CV), pemanasan tembaga menaikkan R_f hingga 20%–35% sehingga arus I_f turun dan kecepatan merangkak naik (speed drift) [S2][S4]; pada mode arus tetap (CC), regulator otomatis menaikkan V_f agar I_f dan fluks konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>CV = constant voltage field supply; CC = constant current field supply; α_Cu = 0,00393 /°C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan resistansi belitan: R_hot = R_cold × [1 + α_Cu (T_hot - T_cold)]. Pada mode CV, I_f,hot / I_f,cold = R_cold / R_hot.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor mulai dingin pada 25 °C dengan R_f = 100 Ω, V_f = 200 V (I_f = 2,0 A). Setelah 3 jam beroperasi, suhu belitan naik ke 100 °C (ΔT = 75 °C), sehingga R_hot = 100 × (1 + 0,00393×75) = 129,5 Ω. Pada mode CV, I_f jatuh menjadi 200 / 129,5 = 1,54 A (−23%!), membuat motor melaju ~30% lebih cepat bila tak ada loop kecepatan! Mode CC menaikkan V_f ke 259 V untuk menjaga I_f tetap 2,0 A. Latihan: hitung kenaikan tegangan V_f bila ΔT = 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan filter analog sinyal umpan balik arus.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi kecepatan pada aplikasi tanpa tachometer (armature feedback).</p>
  <h4>Kesalahan umum</h4><p>Menyetel suplai medan dengan catu daya CV lalu heran mengapa kecepatan motor berubah setelah 1 jam panas.</p>
  </details>
  <details>
  <summary><h3>C. Dioda freewheeling dan proteksi tegangan lebih induktif L_f</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan tegangan balik yang muncul saat rangkaian medan diputus mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan rating tegangan dan arus dioda freewheeling atau varistor untuk pengamanan isolasi medan.</p>
  <h4>Poin bahasan</h4><p>Induktansi L_f belitan medan sangat besar (satuan hingga puluhan Henry) [S4]; memutus arus I_f secara tiba-tiba menghasilkan tegangan transien V = -L_f (dI_f/dt) ribuan volt yang dapat menembus isolasi; peran dioda freewheeling (FD) dan MOV.</p>
  <h4>Definisi &amp; notasi</h4><p>V_surge = lonjakan tegangan balik (V); E_mag = ½ L_f I_f² (energi magnetik tersimpan, J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat sakelar medan dibuka, arus meluruh melalui dioda freewheeling dengan konstanta waktu τ_f = L_f / R_f. Rating tegangan balik dioda (V_RRM) minimal 3×–4× V_f,nom, dan arus rata-rata ≥ I_f,nom (pada transien).</p>
  <h4>Contoh &amp; latihan</h4><p>Kumparan medan memiliki L_f = 20 H dan I_f = 2,5 A. Energi tersimpan E_mag = 0,5 × 20 × 2,5² = 62,5 J. Jika arus diputus dalam 5 ms tanpa dioda freewheeling, tegangan lonjakan rata-rata mencapai V = 20 × (2,5 / 0,005) = 10.000 V! Dengan dioda freewheeling paralel, tegangan balik dijepit sekitar 0,7–1,2 V. Latihan: hitung berapa lama waktu peluruhan arus 95% melalui dioda jika R_f = 80 Ω.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lonjakan transien surja petir eksternal dibahas pada rumpun Pembumian & Proteksi Petir.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan fatal isolasi saat uji trip FLR atau darurat E-stop.</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar mekanis pemutus medan tanpa dioda/resistor discharge paralel sehingga kontak terbakar busur api dan isolasi tembus.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh tegangan mode bersama (common-mode) pada sensor medan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan risiko isolasi dan pembacaan keliru pada rangkaian pengukuran arus/tegangan medan terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan standar isolasi galvanis antara rangkaian daya medan dan papan kontrol elektronik.</p>
  <h4>Poin bahasan</h4><p>Penyearah medan langsung dari jala-jala AC memiliki tegangan mode bersama tinggi terhadap tanah [S4]; risiko sengatan atau kerusakan kartu ADC/PLC jika sensor tidak terisolasi; penggunaan optocoupler atau transformator arus DC terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>V_cm = tegangan mode bersama terhadap ground (V); CMV = common-mode voltage.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap jalur umpan balik I_f menuju kontroler memiliki rating isolasi kontinu ≥ V_ac,rms suplai + margin 100%, serta diuji dielektrik sesuai standar keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Suplai medan 230 V AC non-terisolasi terhubung ke jembatan thyristor; terminal F− melayang pada potensial puncak ±325 V terhadap bumi. Menghubungkan probe osiloskop biasa yang dibumikan langsung ke F− akan menyebabkan hubung singkat! Solusi: gunakan differential probe terisolasi atau trafo isolasi. Latihan: sebutkan dua instrumen aman untuk mengukur riak arus medan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tata letak creepage/clearance PCB tegangan tinggi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terkait keselamatan kerja kelistrikan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ground sinyal PLC langsung ke terminal negatif keluaran penyearah medan tanpa isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Strategi field weakening halus dengan pemetaan fluks Φ(I_f)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel lookup (linearization curve) guna mengompensasi kejenuhan kurva OCC saat pelemahan medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun kurva referensi I_f vs kecepatan agar respons torsi tetap seragam di atas n_base.</p>
  <h4>Poin bahasan</h4><p>Tanpa kompensasi saturasi, perubahan I_f di dekat lutut magnetisasi hanya mengubah fluks sedikit, membuat penguatan kontrol berubah drastis [S1]; tabel linearisasi Φ(I_f) dari hasil uji OCC memastikan respons stabil di seluruh rentang n_base–n_max.</p>
  <h4>Definisi &amp; notasi</h4><p>k_f = penguatan fluks efektif dΦ/dI_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kurva OCC ke dalam 5–8 segmen linier (piecewise linear). Pada setiap titik kecepatan ω > ω_base, hitung target fluks Φ_ref = V_a,max / (K_a ω), lalu cari nilai I_f,ref melalui tabel inversi OCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor 1.500 rpm (V_a = 400 V), saat naik ke 2.000 rpm target fluks relatif = 1500/2000 = 0,75 pu. Bila motor jenuh di atas 0,8 pu, penurunan linear I_f sebesar 25% mungkin hanya menurunkan fluks menjadi 0,84 pu (kecepatan kurang!). Melalui tabel OCC, I_f diturunkan ke 0,62 pu agar tepat menghasilkan 0,75 pu fluks. Latihan: tafsirkan bahaya jika I_f diturunkan tanpa memperhitungkan titik lutut.</p>
  <h4>Batas Cakupan</h4><p>Metode adaptive flux observer berbasis mikroprosesor hanya disinggung sebagai pengembangan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data uji OCC Bab 4.A ke implementasi kendali Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengurangan I_f proporsional lurus di atas n_base sehingga menyebabkan osilasi kecepatan.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan resistansi dan isolasi belitan medan di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol inspeksi cepat terminal F+ dan F− sebelum pengaktifan penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan uji R_f dan Megger 500 V DC sesuai ambang terima standar industri.</p>
  <h4>Poin bahasan</h4><p>Pengukuran R_f pada kondisi eksitasi mati dan terlepas [S4]; uji tahanan isolasi (IR) belitan medan ke rangka bumi menggunakan megohmmeter 500 V DC [S4]; batas aman untuk mesin tegangan rendah sebelum pengoperasian.</p>
  <h4>Definisi &amp; notasi</h4><p>IR = insulation resistance (MΩ); V_test = tegangan uji Megger (500 V DC untuk belitan ≤600 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Putuskan koneksi F+/F− dari papan penyearah thyristor sebelum Megger agar semikonduktor tidak rusak! Catat nilai IR setelah 1 menit (terkoreksi ke 40 °C bila perlu).</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan 220 V DC memiliki spesifikasi R_f = 110 Ω (25 °C). Pengukuran lapangan menghasilkan R_f = 112 Ω (+1,8%, sehat) dan uji Megger 500 V DC menunjukkan IR = 180 MΩ (jauh di atas batas minimum praktis). Latihan: sebutkan penyebab paling mungkin bila R_f terbaca 82 Ω (turun 25%) sementara IR normal.</p>
  <h4>Batas Cakupan</h4><p>Kurva polarisasi indeks (PI) menyeluruh diulas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib pada daftar periksa komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol uji Megger 500 V atau 1.000 V saat kabel F+/F− masih tersambung ke modul elektronik DC drive.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kendali Dual-Loop (Arus dan Kecepatan) pada Motor Penguat Terpisah</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur kaskade pengendali PI arus (inner loop) dan PI kecepatan (outer loop) untuk respons presisi tanpa melampaui batas arus.</p>
  <details>
  <summary><h3>A. Arsitektur kendali kaskade: inner current loop & outer speed loop</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua loop bersarang jauh lebih aman dan stabil daripada satu loop kecepatan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambarkan diagram blok kaskade dan peran sinyal referensi arus I_ref sebagai pembatas torsi.</p>
  <h4>Poin bahasan</h4><p>Output PI kecepatan menjadi setpoint I_ref bagi PI arus [S4]; pembatasan saturasi (clamp) pada I_ref langsung mengendalikan torsi puncak motor [S4]; pemisahan skala waktu dengan bandwidth loop arus ≥ 5–10× loop kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_ref = referensi kecepatan; I_ref = referensi arus jangkar; BW_i = bandwidth loop arus (Hz); BW_ω = bandwidth loop kecepatan (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penalaan standar: BW_i ≈ 5–10 × BW_ω. Dengan τ_a jauh lebih kecil daripada τ_m, loop arus dapat mengompensasi gangguan tegangan jala-jala sebelum kecepatan sempat berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah penggerak 30 kW menggunakan BW_i = 40 Hz (waktu respons ~9 ms) dan BW_ω = 5 Hz (waktu respons ~70 ms). Saat beban torsi mendadak naik, I_a dikendalikan halus ke batas aman 1,5× nominal tanpa memicu lonjakan arus liar. Latihan: jelaskan mengapa klem I_ref harus terletak di antara keluaran PI kecepatan dan masukan PI arus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan kode firmware DSP atau konfigurasi fieldbus.</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur dasar kendali industri penggerak 4Q di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel bandwidth loop kecepatan lebih cepat daripada loop arus sehingga kedua loop saling bertabrakan dan berosilasi.</p>
  </details>
  <details>
  <summary><h3>B. Penalaan PI loop arus dengan pendekatan modulus optimum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan parameter K_p,i dan T_i,i dari konstanta listrik R_a dan L_a untuk respons cepat tanpa overshoot berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gain proporsional dan waktu integral loop arus berdasarkan parameter jangkar.</p>
  <h4>Poin bahasan</h4><p>Metode modulus optimum (modulus hugging) membatalkan kutub lambat τ_a menggunakan zero dari PI [S4]; peran delay konverter kecil T_σ; target overshoot ~4% dengan waktu turun sangat cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>K_p,i = penguatan proporsional arus; T_i,i = waktu integral arus (s); T_σ = total waktu tunda konverter & filter (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus penalaan praktis modulus optimum (dengan gain konverter K_c dan sensor K_s): T_i,i = τ_a = L_a / R_a; K_p,i = L_a / (2 × K_c × K_s × T_σ).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor memiliki R_a = 0,4 Ω, L_a = 8 mH (τ_a = 20 ms), dengan K_c = 1, K_s = 1, dan T_σ = 2,5 ms. Diperoleh T_i,i = 20 ms dan K_p,i = 0,008 / (2 × 0,0025) = 1,6 V/A. Latihan: hitung perubahan K_p,i jika L_a ternyata hanya 4 mH akibat saturasi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan domain-z untuk sistem sampling rendah dibahas di literatur Kontrol Digital.</p>
  <h4>Keterkaitan</h4><p>Berlaku sebagai dasar tuning sebelum mengaktifkan loop kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan loop kecepatan terlebih dahulu sebelum loop arus diuji stabil dengan rotor terkunci/beban ringan.</p>
  </details>
  <details>
  <summary><h3>C. Penalaan PI loop kecepatan dengan pendekatan symmetrical optimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan parameter K_p,ω dan T_i,ω agar mampu menolak gangguan torsi beban langkah secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gain proporsional dan integral kecepatan dari momen inersia J dan konstanta torsi K_t.</p>
  <h4>Poin bahasan</h4><p>Symmetrical optimum memaksimalkan margin fasa untuk sistem dengan dua integrator (mekanis 1/Js dan integral PI) [S4]; respons terhadap gangguan torsi beban sangat kaku; catatan tentang overshoot ~43% pada setpoint langkah (dapat diredam dengan pre-filter/ramp).</p>
  <h4>Definisi &amp; notasi</h4><p>T_ei = waktu ekuivalen loop arus tertutup (≈2 T_σ); K_p,ω = penguatan proporsional kecepatan; T_i,ω = waktu integral kecepatan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pendekatan faktor a = 2 (standar symmetrical optimum): T_i,ω = 4 × T_ei; K_p,ω = J / (2 × K_t × T_ei).</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan J = 0,8 kg·m², K_t = 1,5 N·m/A, dan T_ei = 10 ms (0,01 s). Maka T_i,ω = 4 × 0,01 = 0,04 s (40 ms) dan K_p,ω = 0,8 / (2 × 1,5 × 0,01) = 26,7 A·s/rad. Latihan: hitung berapa kali lipat K_p,ω naik jika beban kopling menambah J total menjadi 2,4 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik auto-tuning berbasis kecerdasan buatan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penalaan kaskade untuk kestabilan dinamis Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memberi perubahan setpoint langkah (step) tajam pada sistem symmetrical optimum tanpa ramp generator sehingga memicu overshoot besar.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan umpan balik kecepatan: tachometer, encoder, atau tegangan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi regulasi kecepatan dan keandalan ketiga metode sensor umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih sensor umpan balik sesuai target toleransi regulasi kecepatan (%) aplikasi.</p>
  <h4>Poin bahasan</h4><p>Armature voltage feedback (estimasi ω ≈ (V_a - I_a R_a) / K_e): murah tanpa sensor poros, akurasi ±2%–5%; DC tachometer generator: analog mulus, akurasi ±0,5%–1%; incremental optical encoder: digital kebal drift, akurasi ±0,01%–0,1% [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>PPR = pulses per revolution (pulsa per putaran encoder); V_tach = tegangan tachometer (V/1000 rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode armature feedback, lakukan kompensasi IR-drop sebesar I_a × R_a (dibatasi agar tidak terjadi umpan balik positif tak stabil bila R_a diestimasi terlalu besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konveyor sederhana (±3% toleransi), armature feedback sudah memadai. Untuk mesin penggulung presisi yang menuntut akurasi ±0,1% pada 10–1.500 rpm, wajib memakai encoder (misal 1.024 PPR). Pada 1.500 rpm (25 putaran/s), frekuensi pulsa encoder = 25 × 1.024 = 25,6 kHz. Latihan: hitung tegangan output tacho 60 V/1000 rpm pada 750 rpm.</p>
  <h4>Batas Cakupan</h4><p>Protokol antarmuka RS-422/HTL/TTL encoder hanya dijelaskan sebagai tingkat tegangan dasar.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada kompensasi speed drift panas di Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai umpan balik tegangan jangkar untuk aplikasi kecepatan sangat rendah (kurang dari 50 rpm) dengan beban torsi berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>E. Anti-windup integrator saat arus mencapai batas saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena integrator windup selama akselerasi dan cara menghentikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali gejala overshoot kecepatan parah setelah arus keluar dari batas limit dan menerapkan clamping integrator.</p>
  <h4>Poin bahasan</h4><p>Selama akselerasi, I_ref terpotong di nilai batas I_lim sehingga error kecepatan tetap besar dalam waktu lama; tanpa anti-windup, komponen integral menumpuk nilai raksasa menyebabkan overshoot panjang saat mencapai n_ref; teknik conditional integration atau back-calculation [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>e_ω = ω_ref - ω_fb (galat kecepatan); u_I = keluaran integrator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan anti-windup bersyarat: hentikan akumulasi integral (freeze u_I) segera ketika |I_ref| ≥ I_lim dan tanda error e_ω sama dengan tanda saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama ramp 5 detik menuju 1.500 rpm pada beban berat, error rata-rata 400 rpm. Tanpa anti-windup, integrator menumpuk hingga menyuruh arus tetap penuh bahkan saat kecepatan sudah melewati 1.580 rpm (+5,3% overshoot). Dengan conditional freeze, motor berhenti mulus tepat di 1.500 rpm dengan overshoot kurang dari 0,5%. Latihan: jelaskan efek bila tombol stop/limit torsi ditekan lama saat poros tertahan mekanis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pembuktian matematis kestabilan Lyapunov nonlinier.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keamanan dan akurasi pengereman di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap overshoot pasca-akselerasi pasti disebabkan K_p terlalu besar padahal penyebabnya integrator windup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Operasi Empat Kuadran dan Pengereman pada Penguat Terpisah</h2></summary>
<p><strong>Catatan:</strong> Memetakan seluruh kuadran torsi-kecepatan (Q1–Q4) serta perbedaan mekanisme pengereman dinamis, plugging, dan regeneratif.</p>
  <details>
  <summary><h3>A. Peta empat kuadran (V_a, I_a, ω, T) dan arah aliran daya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi motoring dan pengereman regeneratif pada arah maju maupun mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kuadran operasi dan arah aliran energi listrik berdasarkan tanda tegangan, arus, dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Q1 (+ω, +T): motoring maju; Q2 (+ω, −T): pengereman regeneratif maju (menurunkan kecepatan atau menahan beban turun); Q3 (−ω, −T): motoring mundur; Q4 (−ω, +T): pengereman regeneratif mundur [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_em = V_a × I_a (W): bernilai positif saat menyerap daya (motoring) dan negatif saat mengembalikan daya (regenerating).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tanda hasil kali ω × T: bila >0 maka motoring (Q1/Q3); bila kurang dari 0 maka regenerasi/pengereman (Q2/Q4).</p>
  <h4>Contoh &amp; latihan</h4><p>Lift barang bergerak maju/naik pada ω = +100 rad/s dengan torsi +50 N·m (Q1, daya +5 kW). Saat turun terkendali pada ω = -100 rad/s namun motor tetap menahan torsi +50 N·m ke atas (melawan gravitasi), operasi berada di Q4 (ω × T = -5 kW — energi dikirim balik ke sumber!). Latihan: klasifikasikan kasus ω = +120 rad/s dan T = -30 N·m.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis winch/lift dan rem pengaman dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan konverter 2-kuadran vs 4-kuadran pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira arah arus jangkar selalu searah dengan arah putaran rotor pada semua kondisi beban.</p>
  </details>
  <details>
  <summary><h3>B. Topologi jembatan ganda anti-paralel (dual converter) vs pembalikan medan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua cara mencapai operasi empat kuadran pada motor penguat terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan pembalikan medan ekonomis masih layak vs wajib memakai jembatan jangkar ganda.</p>
  <h4>Poin bahasan</h4><p>Dual converter (jembatan positif & negatif anti-paralel di jangkar): respons pembalikan sangat cepat (kurang dari 20 ms) tanpa menyentuh I_f [S4]; field reversal (1 jembatan jangkar + pembalik polaritas medan): lebih murah tetapi pembalikan lambat (0,5–2 detik akibat L_f besar). Sumber: [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_rev,arm = waktu balik arah jangkar (ms); t_rev,fld = waktu balik arah medan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem siklus cepat atau menahan beban aktif terus-menerus, wajib dual converter 4Q. Untuk aplikasi yang jarang balik arah, pembalikan medan dapat menghemat biaya semikonduktor 30%–40%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah penggulung berkecepatan tinggi memerlukan pembalikan torsi dalam 50 ms untuk mencegah putus pita baja. Dengan τ_f = 0,25 s, pembalikan medan terlalu lambat (butuh ~1 s). Maka wajib digunakan dual converter 4Q di sisi jangkar. Latihan: sebutkan syarat interlock saat kontaktor pembalik medan berpindah polaritas (arus jangkar wajib nol!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pencegahan arus sirkulasi (circulating current) pada dual converter secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan sistem eksitasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas medan dengan kontaktor biasa saat arus jangkar masih mengalir besar.</p>
  </details>
  <details>
  <summary><h3>C. Pengereman regeneratif pada konverter empat kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya listrik balik dan efisiensi pemulihan energi selama perlambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan rating arus regeneratif dan batasan sudut penyalaan inverter (β).</p>
  <h4>Poin bahasan</h4><p>Pada mode inverter, tegangan jala-jala berlawanan polaritas terhadap GGL lawan E_a sehingga energi mengalir kembali ke grid AC [S1][S4]; risiko kegagalan komutasi (inverter shoot-through) bila sudut penyalaan terlalu mendekati 180° (praktis dibatasi ~150°–160°).</p>
  <h4>Definisi &amp; notasi</h4><p>α_max = batas sudut inverter (umumnya 150°–155°); P_regen = E_a × |I_a| (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada perlambatan dengan arus balik maksimum I_regen = I_nom, pastikan energi mekanik yang dipulihkan per siklus E_regen = η_m × (½ J (ω_1² - ω_2²)).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah (J = 10 kg·m²) melambat dari 150 rad/s ke 50 rad/s dengan efisiensi regenerasi η_m = 80%. Perubahan energi kinetik ΔE_k = 0,5 × 10 × (150² - 50²) = 100.000 J (100 kJ). Energi listrik kembali ke jala-jala ≈ 80 kJ. Bila perlambatan berlangsung 4 detik, daya regenerasi rata-rata = 20 kW. Latihan: hitung energi yang tidak jadi terbuang sebagai panas bila siklus ini berulang 30 kali per jam.</p>
  <h4>Batas Cakupan</h4><p>Kualitas daya harmonik injeksi ke grid AC dibahas di rumpun Kualitas Daya.</p>
  <h4>Keterkaitan</h4><p>Menjadi keunggulan efisiensi kunci dibandingkan pengereman dinamis di bawah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut inverter SCR bisa didorong sampai 180° penuh sehingga menyebabkan commutation failure.</p>
  </details>
  <details>
  <summary><h3>D. Pengereman dinamis dengan resistor pada penguat terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resistansi pengereman yang mempertahankan fluks medan aktif selama stop darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang resistor pengereman darurat untuk penggerak 1-kuadran/2-kuadran tanpa kemampuan regenerasi.</p>
  <h4>Poin bahasan</h4><p>Kunci pengereman dinamis penguat terpisah: eksitasi medan I_f wajib tetap menyala saat jangkar dialihkan ke R_brk; jika V_f ikut diputus bersama V_a, torsi pengereman langsung hilang (motor hanya menggelinding bebas!) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_brk = resistansi pengereman eksternal (Ω); τ_brk = konstanta waktu pengereman mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus puncak awal: I_brk,0 = E_a / (R_a + R_brk). Pilih R_brk sehingga I_brk,0 ≤ 1,5–2,0× I_nom. Untuk energi torsi konstan tanpa melampaui batas panas, hitung E_R ≈ ½ J ω_0² × [R_brk / (R_a + R_brk)].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 240 V (R_a = 0,4 Ω, I_nom = 30 A) berputar pada kecepatan nominal (E_a = 228 V). Jika ingin arus pengereman awal dibatasi pada 1,8× nominal (54 A), maka total resistansi = 228 / 54 = 4,22 Ω → pilih R_brk = 3,9 Ω (arus awal 53,0 A). Latihan: hitung torsi pengereman yang tersisa saat kecepatan sudah turun ke 25% nominal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan panel resistor grid baja tahan karat secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Penting untuk sistem stop darurat (Category 1 stop) Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memutus daya kontaktor utama (termasuk catu daya medan) pada skenario emergency stop sambil mengharapkan resistor pengereman tetap menghentikan poros.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya plugging (pembalikan fasa/tegangan cepat) dan pembatasannya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tegangan ganda (V_a + E_a) saat pembalikan cepat dan cara membatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung puncak arus plugging tanpa pembatasan serta menetapkan proteksi arus aktif.</p>
  <h4>Poin bahasan</h4><p>Membalik tegangan terminal jangkar V_a saat motor masih berputar maju menyebabkan tegangan total mendekati 2× V_a,nom [S1]; jika tidak dibatasi resistor/kontroler arus, arus puncak bisa mencapai 15–25× nominal dan merusak komutator.</p>
  <h4>Definisi &amp; notasi</h4><p>I_plug = (V_a + E_a) / (R_a + R_plug) (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengereman plugging dengan resistor, R_plug dipilih agar I_plug ≤ 1,5–2,0× I_nom. Pada drive modern, pembatasan arus aktif menggantikan fungsi R_plug.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 240 V (R_a = 0,4 Ω, I_nom = 30 A, E_a = 228 V) di-plug tanpa resistor: I_plug = (240 + 228) / 0,4 = 1.170 A (39× nominal — destruktif!). Agar aman di I_plug ≤ 60 A, diperlukan R_plug = (468 / 60) - 0,4 = 7,4 Ω. Latihan: hitung energi panas yang hilang di R_plug pada detik pertama pengereman.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula untuk motor PMDC tetapi dengan tambahan risiko demagnetisasi magnet (lihat Bab 5 & Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh kajian kendali dinamika sebelum masuk ke efisiensi termal.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sakelar pembalik arah manual saat poros masih berputar kencang tanpa zero-speed interlock.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Rugi Daya, Efisiensi, dan Evaluasi Termal Komparatif</h2></summary>
<p><strong>Catatan:</strong> Menghitung neraca rugi daya dan perilaku pemanasan motor penguat terpisah dibanding motor PMDC pada berbagai profil beban.</p>
  <details>
  <summary><h3>A. Pemetaan sumber rugi: jangkar, medan, besi, mekanis, dan sikat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lima komponen rugi utama dan porsi kontribusinya pada kedua jenis motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memisahkan rugi tetap (no-load) dan rugi variabel (beban) untuk analisis efisiensi parsial.</p>
  <h4>Poin bahasan</h4><p>Penguat terpisah memiliki rugi I_f² R_f tambahan yang tidak dimiliki PMDC [S1]; rugi sikat ΔV_b × I_a cukup dominan pada PMDC tegangan rendah (12–24 V) [S2]; rugi besi bergantung frekuensi rotasi dan fluks.</p>
  <h4>Definisi &amp; notasi</h4><p>P_cu,a = I_a² R_a; P_cu,f = I_f² R_f; P_brush = ΔV_b × I_a; P_core + P_fw = rugi rotasi (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan neraca: P_in = P_out + P_cu,a + P_cu,f + P_brush + P_core + P_fw (dengan P_cu,f = 0 untuk PMDC).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 12 V (20 A, input 240 W) dengan jatuh tegangan sikat ΔV_b = 1,6 V kehilangan P_brush = 1,6 × 20 = 32 W (13,3% dari input!), sementara motor penguat terpisah 400 V (20 A, input 8.000 W) dengan ΔV_b = 2,0 V hanya kehilangan 40 W (0,5% dari input!). Latihan: hitung dampak penurunan efisiensi PMDC 12 V tersebut bila sikat diganti grade berjatuh tegangan 1,0 V.</p>
  <h4>Batas Cakupan</h4><p>Model rugi arus eddy stator terpisah pada frekuensi PWM tinggi hanya dibahas kualitatif.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis efisiensi beban parsial pada subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi jatuh tegangan sikat pada motor PMDC tegangan rendah (6 V–24 V).</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan efisiensi pada beban penuh vs beban parsial (25%–50%)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa PMDC jauh lebih unggul pada beban ringan dibanding motor penguat terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memplot kurva efisiensi terhadap persentase beban untuk perbandingan keputusan pemilihan motor.</p>
  <h4>Poin bahasan</h4><p>Pada motor penguat terpisah, rugi medan P_f tetap menyala 100% walaupun beban poros turun ke 25%; pada PMDC, karena P_f = 0, efisiensi tetap tinggi pada rentang beban ringan-menengah [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>LF = load factor (P_out / P_nom).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi pada titik LF = 25%, 50%, 75%, dan 100% untuk menghitung efisiensi rata-rata tertimbang (weighted efficiency) sesuai siklus beban nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua motor berdaya 1 kW sama-sama memiliki efisiensi 80% pada beban penuh (rugi total 250 W). Motor WF memiliki rugi tetap 120 W (termasuk P_f = 50 W) dan rugi variabel 130 W; motor PMDC memiliki rugi tetap 70 W dan variabel 180 W. Pada beban 25% (P_out = 250 W), rugi WF ≈ 120 + (0,25²×130) = 128 W (η = 66,1%), sedangkan rugi PMDC ≈ 70 + (0,25²×180) = 81 W (η = 75,5%!). Latihan: hitung efisiensi kedua motor pada beban 50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan konsumsi energi kipas pendingin eksternal (blower IC416).</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen kunci dalam pemilihan motor kendaraan listrik ringan dan peralatan baterai (Bab 17–18).</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan angka efisiensi pelat nama (beban 100%) untuk aplikasi yang 80% waktunya beroperasi pada beban 30%.</p>
  </details>
  <details>
  <summary><h3>C. Model termal orde-1 (kenaikan suhu θ dan konstanta waktu τ_th)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dinamika pemanasan belitan terhadap waktu setelah pembebanan atau stall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi waktu aman operasi overload sebelum suhu isolasi mencapai batas kelas B/F/H.</p>
  <h4>Poin bahasan</h4><p>Persamaan pemanasan dan pendinginan eksponensial; konstanta waktu termal τ_th jauh lebih besar pada motor besar (puluhan menit) dibanding motor PMDC kecil (menit); hubungan kelas isolasi (B: 130 °C, F: 155 °C, H: 180 °C) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>θ(t) = kenaikan suhu di atas ambien (K atau °C); θ_ss = kenaikan suhu tunak pada beban tertentu; τ_th = konstanta waktu termal (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>θ(t) = θ_ss × (1 - e^(-t/τ_th)) + θ_0 × e^(-t/τ_th). Untuk motor dingin (θ_0 = 0), waktu mencapai batas θ_max: t = -τ_th × ln(1 - θ_max / θ_ss).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah kelas F (batas kenaikan 105 °C pada ambien 40 °C) memiliki τ_th = 45 menit. Bila beban overload membuat θ_ss = 160 °C, waktu dari dingin mencapai batas 105 °C adalah t = -45 × ln(1 - 105/160) = 48,0 menit. Latihan: hitung berapa menit tersisa jika motor sudah mulai dari suhu panas θ_0 = 70 °C.</p>
  <h4>Batas Cakupan</h4><p>Model dua-node (jangkar vs rangka) atau CFD termal berada di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan batas termal magnet NdFeB di Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas arus overload berdurasi sama berlaku untuk motor dingin maupun motor yang sudah panas bekerja.</p>
  </details>
  <details>
  <summary><h3>D. Derating termal pada kecepatan rendah dan pendinginan paksa (IC416)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas arus kontinu motor pada rentang kecepatan 5%–100% nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kemampuan torsi kontinu motor pendingin sendiri (IC411) vs blower terpisah (IC416).</p>
  <h4>Poin bahasan</h4><p>Pada motor IC411 (kipas menempel di poros), laju aliran udara turun seiring kecepatan sehingga torsi kontinu wajib diturunkan pada kecepatan rendah [S4]; pada motor IC416 (blower listrik independen), pendinginan konstan sehingga 100% torsi kontinu dapat dijaga hingga kecepatan sangat rendah (mendekati 0 rpm).</p>
  <h4>Definisi &amp; notasi</h4><p>IC411 = self-ventilated (TEFC); IC416 = force-ventilated (blower terpisah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan derating kasar IC411: pada n kurang dari 50% n_nom, kurangi arus kontinu I_kont ≈ I_nom × (0,4 + 0,6 × n/n_nom). Periksa kurva derating resmi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah IC411 (I_nom = 40 A, n_nom = 1.500 rpm) dioperasikan kontinu pada 300 rpm (20% n_nom). Estimasi batas arus aman = 40 × (0,4 + 0,6×0,2) = 20,8 A (52% torsi nominal!). Bila aplikasi menuntut 40 A penuh di 300 rpm, wajib pasang blower IC416. Latihan: cek dampak lupa menyalakan blower IC416 saat motor bekerja pada torsi penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang saluran udara (ducting) atau filter debu ruang motor.</p>
  <h4>Keterkaitan</h4><p>Menjamin keamanan operasi daerah torsi konstan di Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mematikan catu daya blower IC416 saat motor berada pada torsi tahan (hold) di kecepatan nol.</p>
  </details>
  <details>
  <summary><h3>E. Uji kenaikan suhu (temperature test) metode resistansi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pengukuran suhu belitan rata-rata berdasarkan perubahan resistansi tembaga sesuai IEEE Std 113.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung suhu belitan rata-rata dari pembacaan resistansi dingin dan panas.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan termometer permukaan yang hanya membaca suhu rangka luar; metode resistansi shut-down sesuai IEEE Std 113-1985 memberikan suhu rata-rata internal tembaga [S2]; koreksi pendinginan sesaat setelah motor berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>R_c = resistansi dingin (Ω); R_h = resistansi panas (Ω); T_c = suhu dingin (°C); T_h = suhu panas rata-rata (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_h = (R_h / R_c) × (234,5 + T_c) - 234,5 (untuk tembaga murni).</p>
  <h4>Contoh &amp; latihan</h4><p>Resistansi belitan jangkar diukur R_c = 0,400 Ω pada suhu ruang T_c = 25 °C. Sesaat setelah uji beban penuh 4 jam, terbaca R_h = 0,535 Ω. Suhu rata-rata belitan tembaga T_h = (0,535 / 0,400) × (234,5 + 25) - 234,5 = 347,1 - 234,5 = 112,6 °C (kenaikan ΔT = 87,6 °C; aman untuk isolasi kelas B!). Latihan: hitung R_h maksimum yang diizinkan bila batas suhu rata-rata isolasi kelas F adalah 145 °C.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran menggunakan RTD tertanam (PT100) atau kamera termal hanya sebagai pembanding pelengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi validasi parameter R_a dan R_f pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menunggu terlalu lama (>5 menit) setelah motor dimatikan sebelum mengukur R_h tanpa melakukan ekstrapolasi waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Siklus Kerja (Duty Cycle S1–S5), Proteksi, dan Pemilihan Rating</h2></summary>
<p><strong>Catatan:</strong> Menerapkan klasifikasi tugas IEC 60034-1 dan perhitungan arus ekuivalen RMS untuk menentukan rating motor dan proteksi beban lebih.</p>
  <details>
  <summary><h3>A. Interpretasi siklus kerja IEC 60034-1 (S1, S2, S3, S4, dan S5)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rating kontinu (S1), waktu singkat (S2), intermiten periodik (S3), dan start-stop/pengereman (S4/S5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan profil operasional mesin nyata ke kode duty cycle S1–S5 yang tepat.</p>
  <h4>Poin bahasan</h4><p>Arti durasi S2 (misal S2-30 menit); faktor durasi siklis CDF pada S3 (misal S3-40%); dampak energi start pada S4 dan pengereman listrik pada S5; pemilihan rasio efisiensi dan ukuran rangka motor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF = cyclic duration factor = t_on / (t_on + t_rest) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada siklus S3 berbeban konstan, daya rating S1 setara dapat ditaksir dengan P_eq = P_peak × √CDF (dengan koreksi penurunan pendinginan saat t_rest).</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator pintu industri menggunakan motor PMDC dengan beban puncak 600 W selama 15 detik lalu istirahat 45 detik (CDF = 15/60 = 25%). Secara termal, beban setara ~600 × √0,25 = 300 W (S1), sehingga pemilihan motor S3-25% 600 W jauh lebih hemat ukuran & biaya daripada S1 600 W. Latihan: sebutkan kode duty cycle yang cocok untuk bor tangan, pompa air 24 jam, dan mesin stempel listrik.</p>
  <h4>Batas Cakupan</h4><p>Rincian S6–S10 tingkat lanjut dirujuk langsung ke standar IEC 60034-1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas termal Bab 13 ke spesifikasi pembelian motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor berlabel S2-15 menit untuk menggerakkan konveyor kontinu 8 jam (S1).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan arus ekuivalen RMS (I_rms) pada profil beban bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rating arus kontinu minimum motor untuk beban bervariasi secara periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung I_rms dan torsi ekuivalen T_rms dari grafik arus terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Pemanasan tembaga sebanding dengan I² sehingga rata-rata pemanasan mengikuti nilai RMS, bukan rata-rata aritmetik; penyesuaian bobot waktu pendinginan saat motor berhenti (t_off dikali faktor 0,3–0,5 untuk IC411) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_rms = √[ Σ(I_k² × t_k) / T_total ] (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Σ(I_k² × t_k) sepanjang satu siklus penuh. Bila motor diam tanpa blower selama t_rest, gunakan penyebut efektif T_eff = t_run + 0,5 × t_rest agar konservatif secara termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu siklus berdurasi 60 s: akselerasi 5 s pada 50 A; kerja 25 s pada 20 A; deselerasi 5 s pada 35 A; diam 25 s (0 A, IC416 aktif). Maka I_rms = √[(50²×5 + 20²×25 + 35²×5 + 0) / 60] = √[(12.500 + 10.000 + 6.125) / 60] = √477,1 = 21,8 A. Pilih motor dengan I_nom ≥ 22 A! Latihan: hitung ulang I_rms bila motor berjenis IC411 (penyebut efektif 35 + 0,5×25 = 47,5 s).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan konstanta waktu termal jauh lebih panjang daripada periode satu siklus (τ_th ≫ T_total).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode validasi utama pada desain sistem aplikasi Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetik arus (I_avg) sehingga meremehkan pemanasan puncak saat akselerasi.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi proteksi arus lebih: I²t elektronik, OLR, dan sekering cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga lapis proteksi elektrikal yang sesuai untuk penguat terpisah dan PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan fungsi proteksi beban lebih termal (lambat) dari proteksi hubung singkat/demagnetisasi (sangat cepat).</p>
  <h4>Poin bahasan</h4><p>Sekering semikonduktor ultra-cepat (gR/aR) untuk melindungi thyristor/IGBT drive; model termal I²t elektronik atau OLR untuk melindungi belitan motor dari panas berlebih; pembatas arus aktif PWM/SCR untuk mencegah demagnetisasi magnet PMDC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I²t_fuse = nilai lebur sekering (A²·s); I_trip = arus kerja relai beban lebih (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koordinasi: I²t_fuse kurang dari I²t_semikonduktor; arus trip beban lebih OLR disetel pada 1,05×–1,15× I_nom; batas puncak aktif PMDC kurang dari 0,8× I_demag.</p>
  <h4>Contoh &amp; latihan</h4><p>Drive DC 40 A menggunakan thyristor berbatas I²t = 2.500 A²·s. Wajib dipilih sekering cepat aR dengan total clearing I²t ≤ 2.000 A²·s (bukan MCB kurva C biasa yang terlalu lambat!). Motor dilindungi setelan termal I²t elektronik pada 40 A. Latihan: jelaskan mengapa MCB biasa tidak cukup melindungi modul MOSFET controller PMDC.</p>
  <h4>Batas Cakupan</h4><p>Kurva koordinasi selektivitas gardu tegangan menengah dibahas di rumpun Sistem Proteksi.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan seluruh rangkaian penggerak di Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sekering semikonduktor cepat yang putus dengan sekering kaca/MCB standar bernilai ampere sama.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan termal tertanam (PTC, NTC, dan klixon/bimetallic)</h3></summary>
  <p><strong>Catatan:</strong> Memasang dan memanfaatkan sensor suhu langsung di dalam belitan dan dekat magnet stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis sensor termal tertanam yang cocok untuk alarm peringatan vs pemutusan langsung.</p>
  <h4>Poin bahasan</h4><p>NTC/PT100 untuk pembacaan suhu kontinu (ideal memantau pemanasan magnet NdFeB pada PMDC presisi); termistor PTC dengan lonjakan resistansi tajam di titik suhu batas; sakelar bimetal (klixon) sederhana tanpa pengondisi sinyal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PTC = positive temperature coefficient; NTC = negative temperature coefficient.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang PTC/klixon pada end-winding jangkar (atau stator magnet PMDC) dan hubungkan ke input fault digital controller agar sistem otomatis menghentikan daya saat T ≥ T_limit.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor PMDC NdFeB grade M (batas 100 °C) dilengkapi sensor NTC 10 kΩ dekat busur magnet. Controller disetel memberi peringatan (warning) di 80 °C dan membatasi arus 50% (derating aktif) di 90 °C sebelum trip penuh di 95 °C. Latihan: sebutkan keunggulan proteksi sensor tertanam dibanding model termal I²t murni saat ventilasi tersumbat debu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian jembatan Wheatstone atau kalibrasi sensor suhu presisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi panas magnet Bab 5.C dan kipas tersumbat Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan proteksi arus I²t ketika lingkungan kerja bersuhu ambien tinggi (>50 °C) atau kisi pendingin tersumbat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketinggian lokasi dan suhu ambien (derating lingkungan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan daya nominal motor ketika beroperasi di dataran tinggi atau ruangan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan faktor koreksi suhu ambien dan ketinggian sesuai IEC 60034-1.</p>
  <h4>Poin bahasan</h4><p>Rating standar berlaku untuk suhu ambien ≤40 °C dan ketinggian ≤1.000 m dpl; udara tipis di dataran tinggi menurunkan efisiensi pendinginan konveksi dan kekuatan dielektrik udara; suhu ambien >40 °C mengurangi margin ΔT belitan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>k_amb = faktor koreksi suhu ambien; k_alt = faktor koreksi ketinggian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi praktis IEC 60034-1: di atas 1.000 m dpl, derating daya ≈ 1% per 100 m (atau ≈ 5%–10% pada 2.000 m); di atas 40 °C, kurangi kapasitas sekitar 1% per °C (untuk kelas B/F).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah 20 kW dipasang di ruang mesin panas (T_amb = 50 °C) pada ketinggian 1.500 m dpl. Derating suhu ≈ −10% (k_amb = 0,90) dan ketinggian ≈ −5% (k_alt = 0,95), sehingga daya kontinu aman turun menjadi 20 × 0,90 × 0,95 = 17,1 kW. Latihan: tentukan rating motor nominal minimum yang harus dibeli agar mampu menanggung beban kontinu 20 kW di lokasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korosi kabut garam laut atau proteksi ledakan (Ex-proof).</p>
  <h4>Keterkaitan</h4><p>Penting untuk spesifikasi pengadaan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berdaya pas-pasan dengan beban proses untuk ruang boiler bersuhu 52 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Diagnosis Gangguan Khas Motor Penguat Terpisah dan PMDC</h2></summary>
<p><strong>Catatan:</strong> Menyajikan panduan troubleshooting terstruktur untuk gejala khas eksitasi terpisah (speed runaway, drift) serta PMDC (penurunan torsi/demagnetisasi).</p>
  <details>
  <summary><h3>A. Diagnosis kecepatan naik perlahan (speed drift) pada penguat terpisah</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab merangkaknya kecepatan seiring waktu kerja tanpa perubahan setpoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan speed drift akibat pemanasan belitan medan dari kesalahan tachometer.</p>
  <h4>Poin bahasan</h4><p>Catu daya CV tanpa kompensasi suhu menyebabkan I_f turun saat R_f naik [S4]; kegagalan regulator arus medan (CC); pengaruh pelonggaran koneksi terminal F1–F2 beresistansi kontak tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Δn% = (n_panas - n_dingin) / n_dingin × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur V_f dan I_f secara berkala pada kondisi dingin (0 menit) dan panas (60 menit). Jika V_f konstan sementara I_f turun >10%, masalah ada pada suplai CV atau kontak terminal medan yang panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1.500 rpm (V_a = 400 V, mode armature feedback) melaju ke 1.665 rpm (+11%) setelah 90 menit. Hasil pengukuran: V_f tetap 200 V, I_f turun dari 2,00 A ke 1,78 A (R_f naik dari 100 Ω ke 112,4 Ω akibat kenaikan suhu). Solusi: aktifkan kontrol arus CC pada modul medan. Latihan: sebutkan penyebab bila V_f juga ikut turun saat beban berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi internal IC DAC pada kartu kontrol.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan perbandingan CV vs CC di Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar tachometer atau gearbox saat kecepatan naik perlahan tanpa mengukur arus medan I_f terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis lonjakan kecepatan ekstrem (runaway) dan prosedur aman</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi darurat overspeed pada motor penguat terpisah saat kehilangan fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melacak titik putus rangkaian medan secara aman setelah pemutusan daya darurat.</p>
  <h4>Poin bahasan</h4><p>Putus kabel F1/F2, sekering medan putus, atau kegagalan penyearah medan saat beban ringan [S4]; pengujian cepat apakah FLR berfungsi memutus jangkar dalam 100–200 ms [S4]; inspeksi mekanis komutator/lilitan pasca-overspeed.</p>
  <h4>Definisi &amp; notasi</h4><p>n_overspeed = batas kecepatan lebih mekanis (biasanya 120%–125% n_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan lockout/tagout (LOTO) penuh. Periksa kontinuitas F1–F2, sekering medan, dan status dioda penyearah. Jangan pernah mencoba start ulang tanpa memastikan FLR bekerja melalui simulasi cabut sinyal medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor 1.500 rpm melonjak ke 2.400 rpm (160%) saat diuji tanpa beban hingga trip mekanis. Pemeriksaan menemukan sekering medan 3 A putus dan kontak bantu FLR ter-bypass di panel kontrol! Perbaikan: ganti sekering sesuai rating, pulihkan wiring FLR, dan uji trip simulasi. Latihan: hitung tegangan GGL jika motor yang sama terlanjur diputar beban berlebih ke 2.250 rpm pada fluks normal.</p>
  <h4>Batas Cakupan</h4><p>Prosedur penyeimbangan ulang rotor mekanis dirujuk ke Bidang 02.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan fungsi proteksi FLR di Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan bypass sementara pada kontak FLR saat komisioning lalu lupa mengembalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis hilangnya torsi dan naiknya arus tanpa beban pada PMDC</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gejala khas demagnetisasi sebagian atau penuh pada stator magnet permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan kehilangan fluks magnet melalui uji K_e sederhana (spin test).</p>
  <h4>Poin bahasan</h4><p>Jika fluks Φ_PM turun akibat panas/dingin ekstrem atau arus stall, maka K_e dan K_t ikut turun [S5]; gejalanya: kecepatan tanpa beban ω_0 justru naik tajam sementara arus I_a untuk beban torsi sama ikut melonjak!</p>
  <h4>Definisi &amp; notasi</h4><p>K_e,uji = V_oc / ω_uji (V·s/rad); %loss = (1 - K_e,uji / K_e,spec) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar poros motor PMDC menggunakan bor/penggerak lain pada kecepatan ω_uji terukur (sikat terpasang, terminal terbuka). Ukur tegangan DC terbuka V_oc. Bandingkan K_e,uji terhadap nilai datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC 24 V spesifikasi K_e = 0,060 V·s/rad (ω_0 = 3.820 rpm). Setelah pernah macet di ruang dingin, motor tampak berputar kencang di 4.600 rpm tanpa beban tetapi tidak kuat mengangkat beban. Spin test di 1.000 rpm (104,7 rad/s) menghasilkan V_oc = 5,15 V → K_e,uji = 0,049 V·s/rad (turun 18,3%!). Terbukti mengalami demagnetisasi irreversibel. Latihan: hitung kenaikan arus yang dibutuhkan untuk torsi 0,6 N·m akibat penurunan K_t 18,3%.</p>
  <h4>Batas Cakupan</h4><p>Pemulihan stator magnet dilakukan oleh pabrik/bengkel dengan alat magnetizer.</p>
  <h4>Keterkaitan</h4><p>Bukti diagnostik lapangan dari teori demagnetisasi Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan tanpa beban yang semakin tinggi berarti motor PMDC dalam kondisi 'lebih bertenaga' padahal magnetnya melemah.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis magnet retak, lepas lem, atau serpihan korosi di celah udara</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala mekanis-magnetis ketika segmen magnet stator rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan bunyi gesekan magnet lepas dari suara bantalan aus.</p>
  <h4>Poin bahasan</h4><p>Getaran termal, benturan jatuh, atau korosi NdFeB yang melemahkan lem epoksi pengikat segmen magnet stator [S3]; bunyi ketukan ritmis atau rotor mendadak terkunci kaku; kenaikan arus I_0 melonjak tajam disertai panas.</p>
  <h4>Definisi &amp; notasi</h4><p>I_0 = arus tanpa beban terukur (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar poros dengan tangan (daya mati): bila terasa terseret berat/seret tidak merata per putaran (bukan dengung halus bantalan), periksa celah udara stator. Ukur I_0: lonjakan >50% dari spesifikasi merupakan tanda bahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC portabel jatuh dari meja kerja 1,5 meter. Saat dinyalakan, terdengar bunyi gesekan keras dan I_0 melonjak dari 0,8 A ke 4,2 A. Pembongkaran menunjukkan satu segmen magnet ferit retak dua dan bergeser menempel inti rotor. Latihan: jelaskan tindakan pencegahan mekanis dan pengangkutan untuk motor bermagnet getas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kimia pemilihan lem epoksi struktural industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat rapuh keramik ferit/NdFeB di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menyalakan motor PMDC yang terasa terseret kaku saat diputar tangan hingga menggerus belitan rotor.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis ketidakseimbangan sikat atau gangguan riak pada drive DC</h3></summary>
  <p><strong>Catatan:</strong> Melacak gejala getaran torsi dan pemanasan jangkar akibat masalah suplai elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali hilangnya satu fasa SCR/dioda pada jembatan penyearah menggunakan analisis riak.</p>
  <h4>Poin bahasan</h4><p>Satu thyristor/dioda terbuka pada jembatan 3-fasa menyebabkan denyut torsi 100 Hz/150 Hz, suara dengung kasar, dan kenaikan arus RMS drastis [S2]; pemeriksaan bentuk gelombang V_a memakai probe terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>f_ripple = frekuensi riak keluaran penyearah (Hz): 300 Hz untuk 3-fasa penuh sehat (50 Hz grid).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati riak arus atau tegangan jangkar. Penurunan frekuensi riak dominan (misal dari 300 Hz ke 100 Hz) serta ketidakseimbangan arus fasa AC masukan menandakan kegagalan 1 lengan jembatan SCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah 30 kW (catu 3-fasa jembatan penuh 50 Hz) mendadak berdengung berat dan suhu naik 20 °C di atas normal pada beban sama. Arus 3-fasa masukan terbaca R = 38 A, S = 39 A, T = 12 A. Diagnosis: satu SCR/sekering cabang fasa T putus. Latihan: hitung perkiraan kenaikan rugi tembaga bila form factor arus naik dari 1,03 menjadi 1,25.</p>
  <h4>Batas Cakupan</h4><p>Detail perawatan fisik sikat karbon dan permukaan komutator dirujuk penuh ke Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis faktor bentuk arus Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menyangka dengung berat dan panas ekstra pasti berasal dari kerusakan mekanis rotor tanpa memeriksa arus 3-fasa masukan drive.</p>
  </details>
  <details>
  <summary><h3>F. Matriks keputusan cepat gejala–penyebab–tindakan lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh alur diagnosis kedua jenis motor dalam satu kerangka inspeksi sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan triase gangguan dalam kurang dari 15 menit secara aman dan akurat.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan gejala: tidak mau berputar, torsi lemah, kecepatan tak terkendali, panas berlebih, dan trip berulang; urutan pengukuran paling aman (inspeksi visual → uji mati R/IR → uji eksitasi → uji beban terukur) [S2][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lockout/Tagout; DMM = Digital Multimeter true-RMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah triase: (1) pastikan LOTO; (2) ukur R_a, R_f (untuk WF), dan IR; (3) pada PMDC lakukan spin test K_e bila torsi lemah; (4) verifikasi arus eksitasi I_f dan sinyal FLR pada WF; (5) ukur arus true-RMS saat operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jalur produksi terhenti karena motor penguat terpisah 15 kW gagal start dengan kode 'Field Fault'. Mengikuti matriks triase: langkah 2 menemukan R_f = ∞ Ω pada terminal F1–F2, dan pelacakan visual menemukan kabel jumper terminal F1 longgar/putus. Pemulihan tuntas dalam 12 menit! Latihan: susun 4 langkah triase cepat untuk motor PMDC yang langsung trip overcurrent begitu tombol start ditekan.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk motor DC penguat terpisah dan PMDC tegangan rendah (kurang dari 1.000 V).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis utama bagi teknisi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti papan kontrol elektronik mahal tanpa menyingkirkan kemungkinan kabel medan putus atau sekering cabang mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Prosedur Pengujian, Komisioning, dan Keselamatan Kerja</h2></summary>
<p><strong>Catatan:</strong> Menyusun protokol komisioning lapangan, verifikasi proteksi, dan prosedur kerja aman sesuai kaidah IEEE Std 113-1985.</p>
  <details>
  <summary><h3>A. Protokol LOTO dan identifikasi energi tersimpan sebelum kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keselamatan teknisi dari bahaya listrik, putaran mekanis, dan energi induktif medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan langkah isolasi energi ganda pada motor penguat terpisah yang memiliki dua catu daya.</p>
  <h4>Poin bahasan</h4><p>Sumber bahaya ganda pada motor penguat terpisah: suplai jangkar V_a DAN suplai medan V_f harus diputus keduanya [S4]; pelepasan energi induktif L_f dan kapasitor bus DC controller PMDC; penguncian poros bebas bila ada beban gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = lockout/tagout; zero-energy state = kondisi nol energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: matikan jangkar → matikan medan (biarkan peluruhan melalui dioda freewheeling ≥5τ_f) → kunci MCB/CB kedua sumber + blower → uji ketiadaan tegangan (test-before-touch) di terminal A1/A2 dan F1/F2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada panel motor 25 kW, teknisi telah mematikan MCCB jangkar 400 V tetapi lupa mematikan MCB kecil eksitasi medan 220 V. Saat melepas kabel F1, muncul busur api berbahaya akibat energi induktif medan. Penerapan checklist LOTO dua-sumber wajib mencegah kecelakaan ini. Latihan: sebutkan minimal 3 titik verifikasi 'zero voltage' sebelum memegang terminal motor.</p>
  <h4>Batas Cakupan</h4><p>Regulasi nasional K3/PUIL rinci dibahas pada rumpun Keselamatan & Standar Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum pengujian Bab 16.B–E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mematikan tombol Emergency Stop panel sudah aman untuk menyentuh terminal daya motor.</p>
  </details>
  <details>
  <summary><h3>B. Uji awal tanpa beban: verifikasi arah putar dan polaritas eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kesesuaian arah putar, polaritas medan, dan kelancaran mekanis tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfirmasi polaritas medan dan menguji fungsi pembalikan arah dengan aman.</p>
  <h4>Poin bahasan</h4><p>Uji polaritas medan dengan memutar poros dan membaca polaritas tegangan GGL di A1–A2 terhadap spesifikasi pelat nama [S4]; pelepasan kopling beban untuk uji pertama; pengukuran arus tanpa beban I_0 dan kecepatan ω_0 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_0 = arus jangkar tanpa beban (A); n_0 = kecepatan tanpa beban (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyalakan I_f penuh terlebih dahulu, berikan tegangan jangkar rendah (10%–20% V_nom) sesaat (bump test). Pastikan arah putar sesuai tanda panah mesin dan tidak ada bunyi abnormal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah 400 V (n_base = 1.500 rpm) diuji bump pada V_a = 40 V dengan I_f = 2,0 A (penuh). Motor berputar mulus pada ~148 rpm (sesuai proporsi 10%!) dan I_0 = 1,6 A. Latihan: jelaskan apa yang terjadi bila pada bump test tersebut V_f belum dinyalakan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur penyelarasan laser kopling mekanis dibahas di Bidang 02 Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hasil inspeksi R_f/IR dari Bab 10.F.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan tegangan penuh 100% langsung pada motor yang masih terkopling dengan beban proses saat uji komisioning pertama.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi wajib fungsi trip Field-Loss Relay (FLR)</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara nyata bahwa kehilangan eksitasi medan benar-benar memutus konverter jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji simulasi field loss tanpa membahayakan mesin atau operator.</p>
  <h4>Poin bahasan</h4><p>Simulasi penurunan/pemutusan sinyal I_f (pada kecepatan rendah dan tanpa beban) untuk membuktikan interlock FLR bekerja dalam 100–200 ms [S4]; pencatatan ambang arus trip aktual vs setelan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_trip,uji = waktu respons pemutusan aktual (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat motor berputar aman di 10%–15% n_nom (tanpa beban), turunkan referensi I_f secara bertahap atau buka simulasi relay uji FLR. Pastikan konverter jangkar langsung masuk mode fault/trip dan tidak dapat di-reset sebelum I_f pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambang trip FLR disetel 0,85 A (untuk I_f,min = 1,0 A). Saat arus medan diturunkan perlahan dari 2,0 A, drive tercatat trip tepat pada I_f = 0,84 A dalam waktu 120 ms — memenuhi syarat keselamatan. Latihan: tulis alasan mengapa uji FLR wajib dilakukan pada kecepatan rendah, bukan pada kecepatan maksimum.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi sekunder relai proteksi gardu berada di rumpun Sistem Proteksi.</p>
  <h4>Keterkaitan</h4><p>Menutup celah keselamatan terbesar motor penguat terpisah dari Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani berita acara komisioning tanpa melakukan simulasi trip FLR nyata.</p>
  </details>
  <details>
  <summary><h3>D. Uji pembatasan arus aktif dan validasi beban penuh pada PMDC</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembatas arus controller PMDC melindungi magnet dan gearbox saat beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji titik potong current limit tanpa memicu panas berlebih atau kerusakan mekanis.</p>
  <h4>Poin bahasan</h4><p>Pengujian dengan dinamometer atau rem terkendali singkat; pemantauan arus true-RMS, tegangan bus DC, dan suhu rangka [S2][S5]; memastikan arus benar-benar terjepit pada I_lim dan tidak terus merangkak naik.</p>
  <h4>Definisi &amp; notasi</h4><p>I_lim,uji = arus batas terukur saat uji beban penuh/tertahan singkat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan beban torsi bertahap 25%–50%–75%–100% dan uji puncak singkat (≤2 s) menuju I_lim. Catat stabilitas suhu dan pastikan sensor PTC/NTC merespons bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Controller PMDC 24 V disetel I_lim = 20 A (untuk motor 10 A, batas demagnetisasi 35 A). Saat beban rem dinaikkan melampaui 1,2 N·m, arus berhenti stabil di 19,8 A dan kecepatan otomatis melambat menjaga torsi konstan tanpa memicu trip berlebih. Latihan: jelaskan risiko jika nilai I_lim,uji terbaca 31 A.</p>
  <h4>Batas Cakupan</h4><p>Uji sertifikasi EMC/EMI laboratorium formal dibahas pada standar kompatibilitas elektromagnetik.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi setelan proteksi Bab 7.C di dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menguji batas stall PMDC secara penuh selama lebih dari 30 detik yang berisiko membakar isolasi jangkar.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi hasil uji, baseline getaran, dan berita acara serah terima</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsip baseline data kelistrikan dan mekanis untuk perbandingan pemeliharaan preventif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun lembar rekam data komisioning yang lengkap dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Pencatatan R_a, R_f (suhu ruang), IR 1 menit, I_0, n_0, I_f,nom, nilai setting FLR/I_lim, serta suhu tunak dan getaran dasar [S2]; kegunaan data baseline untuk mendeteksi degradasi dini bertahun-tahun kemudian.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline = rekaman data sehat awal saat komisioning pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu salinan lembar komisioning di pintu dalam panel drive dan satu salinan digital di CMMS pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima belas bulan pasca-komisioning, teknisi menduga motor PMDC melemah. Berkat data baseline komisioning (K_e = 0,060 V·s/rad, I_0 = 1,1 A), perbandingan cepat langsung mengonfirmasi K_e saat ini turun ke 0,052 V·s/rad (−13,3%) tanpa perlu menebak. Latihan: sebutkan 6 parameter wajib yang harus tercatat pada lembar komisioning motor penguat terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format formulir hukum/kontrak pengadaan proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan pemeliharaan jangka panjang bagi tim operasional.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat arus nominal tanpa menuliskan suhu ambien saat pengukuran resistansi atau nilai setting proteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Panduan Pemilihan dan Spesifikasi Motor untuk Berbagai Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Menyusun metodologi rekayasa pemilihan antara motor DC penguat terpisah, PMDC (Ferit/NdFeB/Alnico/SmCo), serta alternatif penggeraknya.</p>
  <details>
  <summary><h3>A. Matriks keputusan pemilihan: penguat terpisah vs PMDC vs lainnya</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alur seleksi objektif berdasarkan daya, rentang kecepatan, efisiensi, dan anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis motor paling tepat dari spesifikasi kebutuhan torsi, kecepatan, dan sumber daya.</p>
  <h4>Poin bahasan</h4><p>Gunakan kriteria daya (kurang dari 2 kW vs >5 kW), ketersediaan sumber daya (baterai vs AC jala-jala), kebutuhan field weakening (CPSR > 1), serta sensitivitas suhu ekstrem [S1][S3][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>CPSR = constant power speed range; TCO = total cost of ownership.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bertenaga baterai & kompak → PMDC; jika butuh pelemahan medan lebar & daya menengah-besar dengan infrastruktur DC eksisting → penguat terpisah; jika lingkungan sangat korosif/bebas perawatan sikat untuk proyek baru → pertimbangkan pula AC VFD atau BLDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konveyor ringan 300 W bertenaga 24 V DC kecepatan tetap/bervariasi 0–1.500 rpm: pilih PMDC ferit. Untuk penggulung baja 45 kW (500–2.000 rpm daya konstan) di pabrik dengan drive DC eksisting: pilih penguat terpisah dengan blower IC416. Latihan: tentukan pilihan untuk kipas kabin ambulans 12 V 180 W.</p>
  <h4>Batas Cakupan</h4><p>Detail pemilihan motor induksi VFD dan motor sinkron dibahas pada rumpun masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh kriteria teknis Bab 1–14.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor semata berdasarkan harga beli terendah tanpa menghitung rugi efisiensi dan biaya perawatan sikat.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan material magnet PMDC sesuai suhu dan biaya</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jenis magnet PMDC (Ferit, NdFeB, SmCo, Alnico) untuk kondisi lingkungan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun justifikasi teknis pemilihan grade magnet bagi lembar spesifikasi pengadaan.</p>
  <h4>Poin bahasan</h4><p>Ferit untuk aplikasi sensitif biaya dan suhu sedang-hangat (perhatikan derating dingin ≤0 °C!) [S3][S5]; NdFeB grade sesuai suhu (N/M/H/SH) untuk ukuran mini/efisiensi tinggi [S3]; SmCo/Alnico untuk suhu sangat tinggi >150 °C [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Grade suhu magnet = batas suhu operasi kontinu tanpa kehilangan fluks irreversibel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suhu kerja maksimum T_mag,max = T_amb,max + ΔT_rise,max. Pilih material dan grade dengan margin minimum ≥ 15–20 °C di atas T_mag,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator katup di ruang ketel uap (T_amb = 65 °C, ΔT motor = 50 °C → T_mag = 115 °C). NdFeB grade N (80 °C) dan H (120 °C, margin hanya 5 °C) tidak aman! Pilihan tepat: NdFeB grade SH (150 °C) atau SmCo bila anggaran mengizinkan. Latihan: tentukan jenis magnet ekonomis yang cocok untuk pompa air 12 V di daerah tropis.</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan pemasok lokal tidak dianalisis secara spesifik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip fisika magnet Bab 5 ke keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Memesan motor PMDC NdFeB standar (grade N) untuk ruang mesin bersuhu 60 °C tanpa mencantumkan batas suhu operasi.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan rating daya, torsi, tegangan, dan duty cycle pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan profil beban mekanis menjadi angka spesifikasi lengkap lembar RFQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung margin daya aman dan menulis spesifikasi kelistrikan tanpa ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Gunakan I_rms untuk tugas intermiten/bertingkat (Bab 14.B), faktor koreksi suhu ambien dan ketinggian (Bab 14.E), serta penetapan tegangan jangkar dan medan terpisah [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>RFQ = Request for Quotation (spesifikasi pengadaan); SF = service factor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya spesifikasi minimum: P_spec = (P_rms / (k_amb × k_alt)) × margin (1,10–1,20). Sertakan kode IP proteksi debu/air dan kelas isolasi (minimal kelas F).</p>
  <h4>Contoh &amp; latihan</h4><p>Profil beban membutuhkan T_rms = 18 N·m pada n = 1.200 rpm (P_rms = 18 × 125,7 = 2,26 kW) di lokasi T_amb = 45 °C (k_amb = 0,95) dan ketinggian 1.000 m (k_alt = 1,0). Dengan margin 15%, P_spec = (2,26 / 0,95) × 1,15 = 2,74 kW → pilih motor standar 3,0 kW! Latihan: lengkapi spesifikasi tersebut dengan kode pendinginan IC yang tepat bila kecepatan kerja sering turun ke 200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dimensi baut dudukan IEC/NEMA mekanis secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memastikan motor yang dibeli tahan kerja sesuai umur desain.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan informasi rentang kecepatan kerja dan suhu ambien pada dokumen permintaan penawaran motor.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi catu daya, konverter, dan aksesori proteksi wajib</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kompatibilitas antara motor dan penggerak elektroniknya sejak tahap desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuat daftar periksa aksesori kontrol dan proteksi yang tidak boleh tertinggal.</p>
  <h4>Poin bahasan</h4><p>Penguat terpisah: rating arus konverter jangkar & medan, keberadaan FLR, mode CC medan, blower IC416 dengan overload sendiri, sensor suhu PTC, serta encoder/tacho [S4]; PMDC: rating tegangan & arus puncak controller, current limit, dump resistor bila non-baterai [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Form Factor = rasio I_rms/I_avg dari konverter terhadap rating motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa rating riak arus motor (DC murni vs rectified power kode IEEE 113) sesuai dengan jenis jembatan penyearah yang dipilih [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pembelian motor penguat terpisah 30 kW untuk drive 3-fasa 6-pulsa wajib disertai: (1) rating motor untuk rectified power, (2) FLR terkalibrasi, (3) blower IC416 + MPCB terpisah, (4) PTC tertanam, dan (5) encoder 1.024 PPR. Latihan: sebutkan 3 komponen proteksi wajib pada sistem motor PMDC 24 V 500 W bertenaga aki.</p>
  <h4>Batas Cakupan</h4><p>Pengkabelan panel daya utama merujuk ke standar PUIL/IEC 60364.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan awal saat instalasi dan komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membeli drive berkapasitas sama persis dengan arus nominal motor tanpa menyisakan margin torsi akselerasi (1,5×).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi efisiensi siklus hidup dan keputusan retrofit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik impas (payback period) untuk proyek peningkatan efisiensi motor atau penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun perbandingan biaya modal (CapEx) vs biaya listrik/perawatan (OpEx).</p>
  <h4>Poin bahasan</h4><p>Penghematan energi dari penggantian Ward-Leonard ke drive SCR/IGBT (Bab 9.B), atau peralihan dari motor medan berbelit kecil ke PMDC efisiensi tinggi; perhitungan pengembalian modal sederhana [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CapEx = biaya investasi awal; OpEx = biaya operasional & energi tahunan; Payback = CapEx / Penghematan tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penghematan kWh tahunan = ΔP_kW × jam_operasi/tahun. Tambahkan penghematan biaya suku cadang sikat/bantalan bila relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Retrofit satu set Ward-Leonard 50 kW menghemat daya 12,3 kW (Bab 9.B). Pada operasi 4.000 jam/tahun dan tarif Rp1.500/kWh, penghematan listrik = 12,3 × 4.000 × 1.500 = Rp73,8 juta/tahun. Bila biaya CapEx panel drive baru Rp180 juta, simple payback = 180 / 73,8 = 2,44 tahun! Latihan: hitung payback bila mesin hanya beroperasi 1.500 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai bersih sekarang (NPV), inflasi energi, atau bunga pinjaman bank.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengambilan keputusan bisnis bagi manajer teknik.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui proyek retrofit hanya berdasar persentase efisiensi puncak tanpa menghitung jam operasi aktual per tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Industri: Motor DC Penguat Terpisah</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep desain, kendali, eksitasi, dan proteksi penguat terpisah pada kasus nyata pabrik.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Mesin penggulung lembaran (winder/unwinder) daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa pelemahan medan motor penguat terpisah sangat ideal menjaga tegangan tarik pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan kecepatan, torsi, dan arus medan seiring membesarnya diameter gulungan.</p>
  <h4>Poin bahasan</h4><p>Saat diameter gulungan (D) membesar dari inti kosong hingga penuh pada kecepatan linear pita (v) konstan, kecepatan sudut motor turun (ω = 2v/D) sementara torsi naik sebanding D (T = F × D/2), menghasilkan daya konstan P = F × v [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>D_min, D_max = diameter gulungan kosong & penuh (m); F = gaya tarik pita (N); v = kecepatan linear (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio gulung (build-up ratio) = D_max / D_min. Gunakan daerah pelemahan medan dengan CPSR ≥ D_max / D_min (I_f penuh saat gulungan penuh, I_f lemah saat gulungan kosong!).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggulung baja bekerja pada v = 2 m/s, gaya tarik F = 4.000 N (P = 8 kW konstan), dengan D_min = 0,4 m dan D_max = 1,2 m (rasio 3:1). Saat kosong (0,4 m), ω = 10 rad/s (95,5 rpm di gulungan) dan T = 800 N·m; saat penuh (1,2 m), ω = 3,33 rad/s (31,8 rpm) dan T = 2.400 N·m. Melalui rasio gearbox 15:1, motor bekerja pada 477–1.432 rpm (CPSR 3,0). Latihan: tentukan kondisi kapan arus medan motor berada pada nilai minimum.</p>
  <h4>Batas Cakupan</h4><p>Algoritma kompensasi inersia gulungan dinamis di PLC dibahas pada Kontrol Proses Industri.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung daerah daya konstan Bab 3.C dan field weakening Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Menyetel arus medan penuh pada saat diameter gulungan kosong (berkecepatan tinggi) sehingga drive kehabisan tegangan jangkar.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Spindel mesin perkakas tugas berat (bubut/bor industri)</h3></summary>
  <p><strong>Catatan:</strong> Merancang rentang operasi ganda (torsi konstan + daya konstan) untuk pemotongan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan rating tegangan, arus, dan kebutuhan blower IC416 untuk spindel DC.</p>
  <h4>Poin bahasan</h4><p>Pemotongan kasar kecepatan rendah butuh torsi penuh (daerah V_a variabel, IC416 aktif); pemotongan halus kecepatan tinggi butuh daya konstan (pelemahan medan) [S4]; pengereman cepat saat berhenti atau ganti pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>n_base = kecepatan transisi torsi-ke-daya konstan (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kurva daya dan torsi spindel terhadap kecepatan potong optimal benda kerja. Pastikan proteksi FLR aktif pada saat spindel berpindah ke mode kecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Spindel DC 22 kW (n_base = 1.000 rpm, n_max = 2.500 rpm, V_a = 400 V) memberikan torsi kontinu 210 N·m pada 50–1.000 rpm (pendinginan blower IC416) dan 84 N·m pada 2.500 rpm. Saat memotong baja lunak di 200 rpm, V_a ≈ 80 V dan I_f dijaga penuh 100%. Latihan: hitung tegangan V_a perkiraan dan rasio I_f saat spindel berputar 2.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Geometri pahat dan perhitungan gaya potong mekanis masuk ke bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3, Bab 10, dan Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor penguat terpisah IC411 tanpa blower eksternal untuk spindel yang sering memotong berat di 20% kecepatan dasar.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Ekstruder plastik berbeban torsi konstan dan drift panas</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis dan menyelesaikan masalah variasi ketebalan produk ekstrusi akibat speed drift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi akar masalah variasi kecepatan dari data pengukuran eksitasi.</p>
  <h4>Poin bahasan</h4><p>Ekstruder memerlukan torsi tinggi stabil di seluruh waktu kerja kontinu S1; pada kasus nyata, catu eksitasi CV menyebabkan laju keluar plastik berubah setelah 2 jam pemanasan; retrofit ke mode CC + encoder menstabilkan produk [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>CV = constant voltage; CC = constant current.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan fluktuasi ketebalan terhadap catatan tren I_f dan V_f tiap 15 menit. Bila korelasinya kuat, terapkan regulasi arus medan CC dan umpan balik encoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekstruder 37 kW mencatat kenaikan kecepatan sekrup dari 60 rpm menjadi 64,8 rpm (+8%) setelah 2 jam operasi panas, menyebabkan ketebalan lembaran menyusut di luar toleransi. Log menunjukkan I_f turun dari 3,10 A ke 2,78 A akibat pemanasan belitan medan pada suplai CV. Penggantian ke modul regulator CC menekan variasi kecepatan menjadi kurang dari 0,2%. Latihan: hitung kenaikan suhu belitan yang memicu penurunan I_f tersebut (α_Cu = 0,00393/°C).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain sekrup ekstruder atau kendali suhu barel pemanas.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata konsep Bab 10.B dan Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Menambah kontroler PLC rumit di luar drive tanpa memperbaiki sumber ketidakstabilan I_f di dalam catu eksitasi.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: Retrofit set MG Ward-Leonard 75 kW ke Drive DC 4Q</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah rekayasa transisi catu daya lama ke konverter thyristor digital dengan mempertahankan motor eksisting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar periksa teknis kelayakan motor DC lama sebelum retrofit drive statis.</p>
  <h4>Poin bahasan</h4><p>Verifikasi riak arus dan kekuatan isolasi motor DC lama [S2]; inspeksi komutator dan kondisi bantalan; pemilihan sekering cepat aR, reaktor saluran AC, FLR, serta kalkulasi penghematan energi tahunan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Line reactor = reaktor AC saluran (umumnya impedansi 3%–5%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengujian penuh R_a, R_f, IR/PI, dan cek visual komutator sebelum memesan drive. Pasang line reactor untuk meredam harmonik dan membatasi laju di/dt thyristor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC lama 75 kW (440 V, 190 A) tetap dipakai dengan drive DC 4Q 250 A baru. Rugi total sistem turun dari 28 kW menjadi 14,5 kW (hemat 13,5 kW). Dengan 5.000 jam kerja/tahun dan tarif Rp1.500/kWh, penghematan energi mencapai Rp101,25 juta/tahun! Latihan: sebutkan dua penyesuaian proteksi wajib saat beralih dari generator MG ke konverter SCR.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pembuangan limbah minyak dan tembaga set MG lama dibahas di Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan bahasan Bab 9 dan Bab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan motor DC tua berisolasi lemah langsung ke drive SCR tanpa uji Megger/PI dan reaktor saluran.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi insiden field loss pada mesin kertas</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari kronologi kegagalan proteksi kehilangan medan dan desain ulang sistem interlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan analisis akar masalah (RCA) dan mengusulkan perbaikan berlapis.</p>
  <h4>Poin bahasan</h4><p>Analisis kegagalan kontaktor/relai FLR tunggal tanpa redundansi; kerusakan akibat percikan komutator & overspeed; penambahan sensor arus medan independen dan hardwired emergency trip [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>RCA = root cause analysis (analisis akar masalah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan 5-Why hingga menemukan kegagalan desain proteksi (bukan sekadar menyalahkan operator). Tambahkan proteksi berlapis: FLR elektronik + relai overspeed independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sumbu roll terlepas ringan di kecepatan 90% nominal, kabel penginderaan arus medan putus akibat getaran. Karena sistem memakai kontak latch yang gagal membuka, motor melesat ke 145% nominal sebelum operator menekan E-stop. Perbaikan: beralih ke desain fail-safe (normally-open energize-to-run) dan penambahan relai overspeed mekanis/elektronik di 115% nominal. Latihan: jelaskan keunggulan logika fail-safe dibanding normally-closed untuk sinyal izin operasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan investigasi klaim asuransi pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan pelajaran keselamatan Bab 4.E dan Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Merancang rangkaian keselamatan FLR secara non-fail-safe sehingga kabel putus justru dianggap kondisi 'aman'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Lapangan: Motor DC Magnet Permanen (PMDC)</h2></summary>
<p><strong>Catatan:</strong> Menerapkan analisis kurva, PWM, batas arus, dan suhu magnet PMDC pada produk nyata bertenaga baterai, otomotif, dan robotika.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Perkakas nirkabel (power tool) 18 V bertenaga Li-ion</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis titik kerja puncak, efisiensi, dan pembatasan arus elektronik pada bor/gergaji tangan PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung durasi kerja baterai dan margin arus stall saat mata bor macet.</p>
  <h4>Poin bahasan</h4><p>Pemilihan motor PMDC ferit/NdFeB berkerapatan daya tinggi untuk baterai Li-ion 18 V (5S: 15–21 V) [S3][S5]; trigger PWM untuk kontrol kecepatan lembut; pemutusan elektronik cepat saat macet agar tidak demagnetisasi dan sel baterai aman [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Wh = watt-hour energi baterai; I_cutoff = ambang pemutusan elektronik (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu operasi kasar (menit) = (Energi baterai Wh × 60) / P_in,rata-rata (W). Pastikan I_cutoff ≤ 0,8× I_demag.</p>
  <h4>Contoh &amp; latihan</h4><p>Bor baterai 18 V (4,0 Ah → 72 Wh) menggerakkan PMDC (R_a = 0,18 Ω, K_e = 0,035 V·s/rad). Saat pengeboran kontinu menyerap rata-rata 180 W (10 A), durasi kerja ≈ (72 × 60) / 180 = 24 menit. Bila mata bor terjepit, arus stall tanpa batas mencapai 18 / 0,18 = 100 A! Controller disetel memutus daya jika arus >45 A selama >0,3 s. Latihan: hitung tegangan baterai jatuh bila R_bat = 0,06 Ω saat arus puncak 45 A.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis kopling torsi mekanis (clutch) berada di cakupan Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6, Bab 7, dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya tahan baterai memakai rating tegangan nominal tanpa memperhitungkan penurunan tegangan di akhir pelepasan.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Kegagalan demagnetisasi winch PMDC ferit pada suhu dingin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan skenario klasik kehilangan torsi winch kendaraan/industri berbahan magnet ferit di musim dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pencegahan melalui current limit dan derating suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Di suhu ≤0 °C, koersivitas ferit menurun drastis sementara kekentalan gemuk gearbox naik [S5]; kombinasi arus start tinggi dan H_c rendah mendorong titik kerja magnet melewati lutut B–H secara permanen [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_cold = suhu ambien dingin (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi batas arus puncak I_peak,lim sebesar 20%–30% saat suhu lingkungan ≤0 °C (cold-service derating) dan gunakan pelumas sintetis suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Winch 12 V magnet ferit beroperasi di ketinggian bersuhu -10 °C. Tanpa pembatasan arus, penguncian drum awal menarik 140 A sementara pelumas kental menaikkan beban gesek 35%. Setelah 3 kali operasi, K_e turun 22% sehingga kecepatan naik namun torsi angkat hilang. Solusi: ganti ke grade ferit H_c lebih tinggi atau tambahkan soft-start PWM berbatas arus 95 A. Latihan: sebutkan perbedaan arah risiko suhu ini jika magnetnya diganti NdFeB.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi tali baja atau rem cacing mekanis.</p>
  <h4>Keterkaitan</h4><p>Kasus paling konkret dari teori Bab 5.B dan Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap magnet ferit bebas masalah di segala cuaca dingin hanya karena suhu belitan tidak terasa panas.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Motor wiper dan jendela otomatis otomotif 12 V</h3></summary>
  <p><strong>Catatan:</strong> Membahas spesifikasi khusus PMDC otomotif: proteksi termal reset mandiri, torsi awal tinggi, dan sudut sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kebutuhan bidirectional zero-offset dan proteksi stall jendela saat membeku/terhalang.</p>
  <h4>Poin bahasan</h4><p>Operasi pada tegangan baterai kendaraan (11–14,5 V); beban sangat intermiten (S2/S3); jendela otomatis wajib memakai H-bridge dua arah berdesain zero-offset dan pendeteksi pinch/anti-jepit berbasis lonjakan arus [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_sys = rentang tegangan sistem otomotif (12 V nominal, 14,4 V saat pengisian alternator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji arus dan kecepatan pada kedua batas tegangan (11 V dan 14,4 V). Pastikan logika anti-jepit menghentikan dan membalikkan arah motor dalam kurang dari 100 ms bila ΔI/Δt atau I melebihi ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor jendela 12 V (R_a = 0,4 Ω) bekerja normal di 4–6 A. Saat tertutup penuh atau terjepit tangan, arus melonjak ke 18 A dalam kurang dari 150 ms. Ambang deteksi stall disetel pada 12 A (di atas arus normal, di bawah arus stall 30 A) dengan waktu konfirmasi 80 ms untuk langsung membalikkan motor. Latihan: hitung arus stall saat alternator mengisi pada 14,4 V.</p>
  <h4>Batas Cakupan</h4><p>Protokol komunikasi CAN-bus/LIN-bus pintu mobil tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.D (zero-offset) dan Bab 7.D (H-bridge).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan motor wiper searah (brush-offset) pada prototipe mekanisme jendela bolak-balik sehingga cepat panas.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: Aktuator robotika mobile (AGV) memakai NdFeB dengan encoder</h3></summary>
  <p><strong>Catatan:</strong> Merancang penggerak roda AGV presisi rendah-menengah berbasis PMDC magnet tanah jarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas torsi kontinu, puncak akselerasi, dan manajemen panas magnet NdFeB.</p>
  <h4>Poin bahasan</h4><p>Ruang sempit di sasis AGV menuntut rasio torsi/volume tinggi dari NdFeB [S3]; penggunaan PWM ultrasonik 20 kHz agar senyap di gudang; pemantauan suhu NTC untuk mencegah demagnetisasi panas saat membawa muatan maksimum di tanjakan [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>F_grade = gaya gravitasi pada kemiringan tanjakan = m × g × sin(θ) (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya total F_tot = m g (C_rr cos θ + sin θ) + m a. Konversi ke torsi poros motor melalui jari-jari roda dan rasio gir/efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>AGV bermassa 150 kg mendaki ramp 5° (sin 5° = 0,087) dengan C_rr = 0,02 pada kecepatan konstan 1 m/s. Gaya dorong total = 150 × 9,81 × (0,02 + 0,087) = 157,5 N (daya mekanis total ~158 W). Dengan 2 roda penggerak, tiap roda butuh ~79 W; memakai motor PMDC NdFeB 150 W per sisi memberi margin panas aman untuk tanjakan berulang. Latihan: hitung daya total jika tanjakan naik menjadi 10°.</p>
  <h4>Batas Cakupan</h4><p>Algoritma navigasi SLAM/LiDAR berada pada rumpun Robotika & Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Aplikasi gabungan Bab 5.C, Bab 7.B, dan Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panas terakumulasi di dalam sasis AGV tertutup sehingga magnet NdFeB grade N melewati batas 80 °C.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi desain PMDC medis suhu tinggi (SmCo)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan justifikasi pemilihan magnet mahal Samarium-Cobalt pada peralatan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menimbang biaya material vs keandalan torsi konstan di lingkungan sterilisasi berulang.</p>
  <h4>Poin bahasan</h4><p>Peralatan bedah/laboratorium menuntut stabilitas fluks tinggi, ketahanan demagnetisasi ekstrem, dan ketahanan terhadap suhu autoklaf hingga 134 °C+ [S3]; perbandingan SmCo terhadap NdFeB grade tinggi dan alasan tidak memakai ferit.</p>
  <h4>Definisi &amp; notasi</h4><p>T_autoklaf = 121–134 °C (uap bertekanan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi drift K_t dan K_e setelah 500–1.000 siklus termal sterilisasi. Toleransi penurunan fluks umumnya ≤2% untuk sertifikasi alat medis.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor PMDC mini 24 V berdiameter 22 mm dengan magnet SmCo diuji 500 siklus autoklaf 134 °C; nilai K_t hanya berubah 0,4% (jauh di dalam toleransi 2%), sedangkan prototipe NdFeB grade N gagal dengan kehilangan torsi 14% pada siklus ke-50 [S3]. Latihan: sebutkan dua alasan mengapa magnet Alnico kurang cocok pada motor bedah mini berarus puncak tinggi.</p>
  <h4>Batas Cakupan</h4><p>Proses sertifikasi regulasi alat kesehatan (IEC 60601/ISO 13485) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan cakupan studi kasus PMDC dengan standar keandalan tertinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengganti spesifikasi magnet SmCo menjadi NdFeB standar demi penghematan biaya prototipe tanpa menguji siklus panas nyata.</p>
  </details>
</details>
