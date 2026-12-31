<h1>Motor DC Kecil: Mainan, Pompa, dan Kipas</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> PMDC motor kecil (RS-380, RS-540); arus starting; torque-speed; aplikasi mainan; mainan elektrik; pompa air mini; kipas angin. TIDAK membahas motor stepper (dibahas di Buku 16, rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus), servo closed-loop (Buku 17), motor AC universal (Buku 18), BLDC (Buku 19), motor linear (Buku 20), maupun synchro/resolver (Buku 21).</p>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &bull; Cabang 03. Mesin Listrik, Motor, dan Transformator &bull; Rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus &bull; Buku 15.</p>
<p><strong>Ringkasan Arsitektur:</strong> Cetak biru standar produksi yang mencakup teori elektromekanis PMDC bersikat, ekstraksi parameter katalog RS-380/RS-540, karakteristik torsi–kecepatan dan arus starting, rugi termal, pengendalian PWM/H-bridge serta proteksi EMI/flyback, tiga aplikasi utama (mainan, pompa mini, kipas), uji bangku, perawatan, dan proyek integrasi akhir.</p>
<ul>
<li>Bab 1: Arsitektur dan Posisi Motor PMDC Kecil (5 subbab)</li>
<li>Bab 2: Konstruksi Magnet Permanen dan Stator Casing (5 subbab)</li>
<li>Bab 3: Jangkar, Belitan, Komutator, dan Sikat Karbon (5 subbab)</li>
<li>Bab 4: Konstanta Motor, GGL Balik, dan Model Ekuivalen (6 subbab)</li>
<li>Bab 5: Karakteristik Torsi–Kecepatan (Torque–Speed) (5 subbab)</li>
<li>Bab 6: Arus Starting, Kondisi Stall, dan Daya Maksimum (5 subbab)</li>
<li>Bab 7: Rugi Daya, Efisiensi, dan Keseimbangan Termal (5 subbab)</li>
<li>Bab 8: Seri Motor RS-380 dan RS-540: Spesifikasi dan Seleksi (5 subbab)</li>
<li>Bab 9: Reaksi Jangkar, Percikan Sikat, dan Pergeseran Komutasi (5 subbab)</li>
<li>Bab 10: Catu Daya Baterai, Adaptor DC, dan Jatuh Tegangan (5 subbab)</li>
<li>Bab 11: Pengendalian Arah dan Kecepatan PWM untuk PMDC (5 subbab)</li>
<li>Bab 12: Proteksi Arus Lebih, Flyback, dan Suppression EMI/RFI (5 subbab)</li>
<li>Bab 13: Aplikasi Mainan Elektrik dan Mobil RC (5 subbab)</li>
<li>Bab 14: Aplikasi Pompa Air Mini dan Beban Fluida Cair (5 subbab)</li>
<li>Bab 15: Aplikasi Kipas Angin Mini dan Beban Aerodinamis (5 subbab)</li>
<li>Bab 16: Pengukuran Parameter dan Uji Bangku Motor PMDC (5 subbab)</li>
<li>Bab 17: Pemasangan Mekanis, Bantalan, Getaran, dan Pendinginan (5 subbab)</li>
<li>Bab 18: Diagnosis Kerusakan, Keausan Sikat, dan Perawatan (5 subbab)</li>
<li>Bab 19: Proyek Integrasi: Desain Penggerak PMDC dari Beban ke Uji (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Posisi Motor PMDC Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan klasifikasi, fungsi komponen utama, dan batas penerapan motor DC magnet permanen (PMDC) bersikat dalam keluarga mesin listrik tegangan rendah.</p>
  <details>
  <summary><h3>A. Klasifikasi Motor DC Magnet Permanen Bersikat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan PMDC dari motor DC belitan medan (shunt, seri, kompon) dan motor komutasi elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keunggulan dan keterbatasan motor PMDC bersikat dibanding arsitektur motor kecil lain untuk aplikasi tegangan rendah 3–12 V.</p>
  <h4>Poin bahasan</h4><p>Ciri stator magnet permanen tanpa rugi eksitasi medan [S3]; rentang daya khas seri karbon-brush 5–90 W pada dimensi kompak [S1]; perbandingan densitas torsi terhadap motor shunt kecil [S4]; alasan dominasi PMDC pada mainan, pompa mini, dan kipas [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>PMDC (Permanent Magnet DC) adalah motor DC dengan fluks stator tetap (Φ = konstan, Wb) dari magnet ferit atau neodimium dan rotor jangkar berbelit yang dikomutasi sikat mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_in = V_t · I_a (W) dan P_medan = 0 W karena stator tidak memerlukan arus eksitasi terpisah; bandingkan dengan motor shunt di mana P_in = V_t · (I_a + I_f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baterai 6,0 V dengan motor shunt mini berarus medan I_f = 0,25 A, daya eksitasi stator memakan 6,0 × 0,25 = 1,50 W terus-menerus, sedangkan PMDC RS-540RH-5045 hanya mengonsumsi I_0 = 0,82 A total tanpa beban (4,92 W untuk rugi gesek dan besi). Latihan: Hitung persentase penghematan daya eksitasi bila PMDC menggantikan motor shunt 12 V dengan I_f = 0,40 A pada titik beban 18 W.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas taksonomi PMDC bersikat; motor stepper bipolar/unipolar dibahas pada Buku 16, servo closed-loop pada Buku 17, universal AC/DC pada Buku 18, dan BLDC pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 2 (konstruksi stator magnet) dan Bab 8 (seleksi seri RS-380 dan RS-540).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan PMDC bersikat dengan motor BLDC; meski sama-sama bermagnet permanen, PMDC memakai komutator mekanis sedangkan BLDC memakai ESC elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Peta Aplikasi Utama: Mainan, Pompa Mini, dan Kipas</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan profil beban mekanis pada tiga kelompok aplikasi utama dengan kebutuhan torsi dan kecepatan PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi perbedaan karakteristik beban torsi konstan, torsi linier, dan torsi kuadratis pada mainan, pompa, dan kipas.</p>
  <h4>Poin bahasan</h4><p>Profil beban gesek dan percepatan intermiten pada mainan elektrik dan mobil RC [S1]; karakteristik beban kuadratis fluida pada pompa air mini dan kipas angin [S5]; pengaruh siklus kerja S1–S3 terhadap pemilihan motor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja (duty type) S1 menyatakan operasi kontinu hingga kesetimbangan termal; S2 operasi waktu singkat; S3 operasi intermiten periodik dengan faktor siklus ED (duty factor, %).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban fluida ideal: T_beban = k_b · ω² (N·m) dan P_beban = k_b · ω³ (W), sedangkan beban gesek kering mendekati T_beban = T_0 (konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas mini menyerap torsi 4,0 mN·m pada 3.000 rpm; bila kecepatan dinaikkan dua kali menjadi 6.000 rpm, torsi aerodinamis naik menjadi 4,0 × 2² = 16,0 mN·m dan daya mekanis naik 2³ = 8 kali lipat. Latihan: Tentukan faktor kenaikan torsi pompa air sentrifugal mini saat kecepatan naik dari 4.000 rpm ke 5.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terfokus pada pemetaan beban awal; pemodelan detail tiap aplikasi diuraikan pada Bab 13 (mainan), Bab 14 (pompa), dan Bab 15 (kipas).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pendahuluan Bab 1 dengan kurva torsi–kecepatan Bab 5 dan studi aplikasi Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor mainan bersiklus S2/S3 untuk pompa kontinu S1 tanpa menurunkan beban termal.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi Fungsional dan Aliran Energi Elektromekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur konversi daya dari terminal listrik ke poros keluaran mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri setiap komponen penghasil fluks, arus, torsi, serta lokasi rugi utama di dalam bodi motor PMDC.</p>
  <h4>Poin bahasan</h4><p>Peran terminal (+)/(−), pemegang sikat, segmen komutator, inti laminasi jangkar, poros, bantalan, dan lubang ventilasi pada casing baja [S1]; jalur konversi energi listrik ke mekanis dan disipasi panas [S2]; hubungan polaritas tegangan terhadap arah putar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya masukan listrik P_in (W); daya elektromagnetik P_em = E_b · I_a (W); daya poros P_out = T · ω (W); efisiensi η = P_out / P_in × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_in = P_cu + P_sikat + P_inti + P_mek + P_out; dengan P_cu = I_a² · R_a (rugi tembaga jangkar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540SH-5045 (12,0 V) di titik efisiensi maksimum (I = 5,93 A, P_out = 50,1 W) [S1], P_in = 12,0 × 5,93 = 71,16 W sehingga η = 70,4% dan rugi total P_loss = 21,06 W. Latihan: Hitung efisiensi dan rugi total RS-540RH-6530 pada 6,0 V, I = 6,45 A, P_out = 25,3 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi medan magnet elemen hingga (FEA); fokus pada diagram aliran energi makro.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 3 (komponen jangkar/komutator) dan Bab 7 (rincian rugi daya dan efisiensi).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh selisih P_in − P_out hanya rugi tembaga I²R dan mengabaikan rugi sikat, inti, serta gesek.</p>
  </details>
  <details>
  <summary><h3>D. Standar Tegangan Rendah, Keselamatan, dan Polaritas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas keselamatan listrik ekstra-rendah tegangan (ELV) dan konvensi tanda polaritas RS-540.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kaidah polaritas tanda merah terminal (+) dan keselamatan arus tinggi pada rangkaian baterai tegangan rendah.</p>
  <h4>Poin bahasan</h4><p>Rentang tegangan operasi tipikal seri RS-540 2,4–12,0 V DC [S1]; risiko termal dan percikan dari arus stall puluhan ampere meski tegangan di bawah 12 V [S5]; konvensi pergeseran komutasi CCW+ pada motor bertanda merah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan nominal V_nom (V); rentang tegangan operasi (operating range, V); arah putar CW (searah jarum jam) dan CCW (berlawanan jarum jam) dilihat dari ujung poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi hubung singkat termal Q = I_s² · R_kabel · t (J); untuk I_s = 37 A pada kabel R = 0,05 Ω selama 10 s, Q = 37² × 0,05 × 10 = 684,5 J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meski baterai 7,2 V aman dari sengatan listrik kejut, arus stall RS-540SH-7520 mencapai 70,0 A [S1] sehingga daya pelepasan lokal mencapai 7,2 × 70,0 = 504,0 W yang dapat melelehkan isolasi tipis dalam hitungan detik. Latihan: Hitung daya disipasi total pada motor RS-540SH-6527 saat poros macet pada 9,6 V (I_s = 57,0 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup instalasi tegangan jala-jala AC 220 V maupun standar PUIL gedung.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan keselamatan untuk Bab 6 (arus stall), Bab 10 (catu daya baterai), dan Bab 12 (proteksi arus lebih).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan rendah baterai (6–12 V) otomatis aman dari bahaya kebakaran atau luka bakar termal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Cakupan Buku dan Jalur Kompetensi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan posisi Buku 15 terhadap buku lain dalam rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan baca Bab 2–19 sesuai kebutuhan desain mainan, pompa mini, atau kipas angin.</p>
  <h4>Poin bahasan</h4><p>Integrasi teori dasar (Bab 2–7), karakteristik seri RS-380/540 (Bab 8–9), sistem penggerak &amp; proteksi (Bab 10–12), aplikasi (Bab 13–15), serta uji &amp; perawatan (Bab 16–19) [S5]; penegasan batas non-stepper dan non-BLDC [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan menyatakan cakupan topik wajib dan pengecualian eksplisit antar-buku dalam rumpun yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan rekayasa penggerak PMDC: (1) definisi beban (T, n, ED) → (2) seleksi seri motor → (3) evaluasi termal &amp; arus starting → (4) desain driver/proteksi → (5) uji bangku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang desainer pompa air 12 V membaca Bab 4–8 untuk memilih motor, Bab 10–12 untuk adaptor &amp; proteksi flyback, lalu Bab 14 dan 16 untuk verifikasi debit serta kenaikan suhu. Latihan: Susun jalur baca minimal 6 bab untuk merancang kipas meja USB/baterai 6 V yang senyap.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pengendali mikroposisi presisi (stepper/servo) maupun motor induksi AC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar langsung ke Bab 2: Konstruksi Magnet Permanen dan Stator Casing.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli motor dari angka rpm tanpa beban tertinggi tanpa mencocokkan torsi kontinu dan daya termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi Magnet Permanen dan Stator Casing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas material magnet permanen, peran tabung baja sebagai jalur fluks balik, dan geometri mekanis stator pada motor PMDC kecil.</p>
  <details>
  <summary><h3>A. Material Magnet Ferit versus Neodimium pada Motor Kecil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan remanensi, koersivitas, stabilitas suhu, dan biaya magnet stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis magnet stator yang tepat antara ferit keramik dan NdFeB untuk produk konsumen berbiaya rendah atau bertorsi padat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan magnet ferit pada seri standar RS-540 [S1]; sifat kerapatan fluks remanensi B_r dan gaya koersif H_c [S3]; sensitivitas demagnetisasi suhu tinggi magnet NdFeB dibanding ferit [S4]; implikasi terhadap konstanta torsi K_t [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Remanensi B_r (T): kerapatan fluks magnet sisa tanpa medan luar; Koersivitas H_c (A/m): kuat medan balik yang dibutuhkan untuk menghilangkan magnetisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>B_g ≈ B_r · (A_m / A_g) · σ_b, dengan σ_b faktor kebocoran fluks (umumnya 0,7–0,85 pada motor silinder kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah magnet ferit dengan B_r = 0,40 T mengisi celah udara dengan rasio luas A_m / A_g = 1,10 dan σ_b = 0,78, maka kerapatan fluks celah udara B_g = 0,40 × 1,10 × 0,78 = 0,343 T. Latihan: Hitung B_g bila magnet diganti tipe ber-B_r = 0,44 T dengan geometri yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi serbuk sinter maupun proses pemrosesan magnetisasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1. Melandasi nilai fluks Φ pada Bab 4 dan efek demagnetisasi reaksi jangkar pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira magnet ferit selalu lebih buruk; pada aplikasi suhu tinggi dan biaya massal seperti RS-540, ferit jauh lebih tahan korosi dan ekonomis.</p>
  </details>
  <details>
  <summary><h3>B. Casing Baja Stator sebagai Yoke Fluks dan Struktur Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi ganda tabung logam luar sebagai pelindung, jalur balik fluks, dan pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai pengaruh ketebalan dinding casing dan keberadaan flux ring terhadap kekuatan magnet serta pelepasan panas.</p>
  <h4>Poin bahasan</h4><p>Konstruksi casing silinder baja diameter 35,8 mm pada seri RS-540 [S1]; jalur penutup fluks magnetik dari kutub N ke S melalui dinding baja [S3]; peran cincin fluks (flux ring) tambahan untuk mengurangi saturasi besi dan menaikkan torsi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Reluktansi magnetik ℛ = l / (μ_0 · μ_r · A) (A/Wb); flux ring adalah selongsong baja tipis yang melingkari casing untuk memperbesar luas penampang jalur balik fluks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Φ_total = ℱ_m / (ℛ_g + ℛ_yoke + ℛ_j); menurunkan ℛ_yoke memperbesar Φ tanpa menambah panjang magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan flux ring setebal 1,2 mm pada casing baja bertebal awal 1,2 mm menggandakan luas penampang jalur balik fluks, sehingga reluktansi segmen yoke turun menjadi 50% dari nilai semula dan mengurangi saturasi lokal. Latihan: Hitung persentase penurunan ℛ_yoke bila ketebalan efektif casing naik dari 1,0 mm ke 1,6 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas motor casing silinder kecil (kelas 380–540); bukan rangka motor industri cor besi IEC 100+.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan Bab 7 (disipasi panas casing) dan Bab 17 (dudukan mekanis).</p>
  <h4>Kesalahan umum</h4><p>Melubangi casing baja untuk ventilasi tambahan sembarangan hingga memutus jalur fluks balik magnetik.</p>
  </details>
  <details>
  <summary><h3>C. Celah Udara (Air Gap) dan Distribusi Fluks Radial</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak lebar celah udara terhadap torsi, cogging, dan toleransi manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off antara memperkecil celah udara untuk torsi tinggi dan menjaga clearance mekanis aman.</p>
  <h4>Poin bahasan</h4><p>Dominasi reluktansi celah udara dalam rangkaian magnet PMDC [S3]; hubungan toleransi konsentrisitas bantalan terhadap ukuran g [S4]; pengaruh profil busur kutub magnet terhadap kelancaran fluks [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Celah udara g (mm): jarak radial terkecil antara permukaan dalam magnet stator dan puncak gigi laminasi jangkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>ℛ_g = g / (μ_0 · A_g), dengan μ_0 = 4π × 10⁻⁷ H/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor kecil dengan luas efektif kutub A_g = 3,5 × 10⁻⁴ m² dan g = 0,40 mm (4,0 × 10⁻⁴ m), reluktansi satu celah udara ℛ_g = 4,0×10⁻⁴ / (1,2566×10⁻⁶ × 3,5×10⁻⁴) = 9,09 × 10⁵ A/Wb. Latihan: Hitung kenaikan ℛ_g jika g melebar menjadi 0,55 mm akibat keausan bantalan.</p>
  <h4>Batas Cakupan</h4><p>Analisis menggunakan model celah udara radial ekuivalen satu dimensi tanpa koreksi fringing Carter rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A–2B. Menjadi dasar perhitungan fluks per kutub pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi ekspansi termal rotor dan kebulatan poros saat mengecilkan celah udara.</p>
  </details>
  <details>
  <summary><h3>D. Kutub Magnet, Polaritas, dan Fenomena Torsi Cogging</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme torsi cogging pada motor PMDC berslot tiga kutub atau lima kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan torsi elektromagnetik berguna dari torsi cogging dan memahami mengapa rotor 5-kutub lebih halus daripada 3-kutub.</p>
  <h4>Poin bahasan</h4><p>Interaksi reluktansi antara gigi jangkar dan tepi magnet stator [S3]; jumlah slot jangkar khas 3-slot (main/standar) dan 5-slot (halus) pada motor kecil [S5]; teknik pemiringan slot (skewing) untuk menekan riak torsi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi cogging T_cog (mN·m): torsi tarik-menarik magnetik tanpa arus listrik akibat variasi reluktansi posisi sudut rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi pulsa cogging per putaran dasar f_cog = KPK(N_s, N_p) · (n / 60), dengan N_s jumlah slot dan N_p jumlah kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 2 kutub dengan 3 slot jangkar memiliki KPK(3, 2) = 6 pulsa cogging per putaran; pada 1.200 rpm (20 putaran/s), frekuensi cogging dasar adalah 6 × 20 = 120 Hz. Latihan: Hitung frekuensi cogging motor 2 kutub, 5 slot pada kecepatan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PMDC 2 kutub seri kecil; bukan analisis motor sinkron magnet permanen (PMSM).</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi kipas senyap pada Bab 15 dan evaluasi getaran pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira getaran rendah-kecepatan akibat cogging pasti menandakan bantalan poros sudah rusak.</p>
  </details>
  <details>
  <summary><h3>E. Endbell, Lubang Ventilasi, dan Dimensi Pemasangan Standar</h3></summary>
  <p><strong>Catatan:</strong> Membaca gambar dimensi mekanis standar seri RS-540 termasuk pola baut M3 dan ruang ventilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca spesifikasi dimensi pemasangan casing RS-540 secara akurat sebelum merancang braket mekanis.</p>
  <h4>Poin bahasan</h4><p>Dimensi bodi RS-540: diameter luar 35,8 mm, panjang casing 50,0 mm, diameter poros 3,17 mm (1/8 inci), dua lubang ulir ISO M3,0 × 0,5 jarak antar-pusat 25,0 mm, panjang ulir maksimum 5,0 mm [S1]; perlindungan ujung plastik (endbell) terhadap debu dan percikan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch mounting (mm): jarak pusat-ke-pusat antar lubang baut pengikat motor; panjang ulir maksimum (max usable screw length): batas penetrasi baut agar tidak menyentuh belitan rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_baut_aman ≤ t_braket + L_ulir_maks (mm); untuk RS-540, L_ulir_maks = 5,0 mm dari permukaan muka motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila braket kipas memiliki ketebalan t_braket = 3,0 mm dan motor RS-540 memiliki L_ulir_maks = 5,0 mm [S1], panjang baut M3 yang aman maksimum 3,0 + 5,0 = 8,0 mm (pilih 6–7 mm untuk margin). Latihan: Tentukan panjang baut aman jika braket aluminium tebal 4,5 mm dan ditambahkan ring datar 0,8 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi GD&amp;T pabrik penuh; hanya antarmuka pemasangan praktis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Dirujuk langsung pada Bab 8 (spesifikasi RS-380/540) dan Bab 17 (pemasangan mekanis).</p>
  <h4>Kesalahan umum</h4><p>Memasang baut M3 terlalu panjang ke muka depan motor hingga menggesek atau memutus kawat email jangkar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jangkar, Belitan, Komutator, dan Sikat Karbon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi bagian berputar (rotor jangkar), sistem komutasi mekanis, dan pasangan sikat–komutator yang menentukan umur pakai PMDC.</p>
  <details>
  <summary><h3>A. Inti Laminasi Jangkar dan Penekanan Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan susunan lembaran baja silikon tipis pada rotor untuk membatasi rugi inti saat berputar di medan magnet tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek ketebalan laminasi terhadap rugi arus eddy pada frekuensi putar tinggi motor mainan dan kipas.</p>
  <h4>Poin bahasan</h4><p>Pembalikan arah fluks di inti jangkar saat melewati kutub N dan S [S3]; penggunaan baja listrik berlaminasi terisolasi [S4]; ketergantungan rugi arus eddy pada kuadrat ketebalan laminasi dan kuadrat kecepatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Laminasi (mm): pelat baja silikon tipis bertumpuk; rugi arus eddy P_e (W) adalah panas akibat arus pusar yang diinduksi perubahan fluks di inti besi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_e ∝ B_m² · f² · t_lam² · V_inti, dengan f = p · n / 120 (Hz) untuk motor p kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ketebalan laminasi rotor dikurangi dari 0,50 mm menjadi 0,35 mm pada kecepatan dan fluks yang sama, rugi arus eddy turun dengan rasio (0,35 / 0,50)² = 0,49 (turun 51%). Latihan: Hitung faktor perubahan P_e jika kecepatan motor naik dari 10.000 rpm ke 15.000 rpm pada laminasi tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva B–H spesifik merek baja maupun pengukuran Epstein frame.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2. Terhubung ke Bab 7 (rugi inti besi) dan Bab 16 (uji tanpa beban).</p>
  <h4>Kesalahan umum</h4><p>Mengira inti rotor PMDC padat lebih baik karena lebih kuat secara mekanis; inti padat menimbulkan panas eddy besar pada rpm tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Belitan Jangkar, Ukuran Kawat, dan Jumlah Lilitan (Turn)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaitkan kode belitan motor (misalnya seri 6530 vs 5045) dengan resistansi, kecepatan, dan torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan K_v, torsi stall, dan arus tanpa beban saat jumlah lilitan kawat diubah dalam bodi yang sama.</p>
  <h4>Poin bahasan</h4><p>Hubungan jumlah lilitan N dengan tegangan induksi dan torsi per ampere [S3]; perbandingan varian RS-540RH-6530 (6 V, 19.200 rpm) dan RS-540RH-5045 (6 V, 11.600 rpm) [S1]; trade-off luas penampang kawat tembaga dan faktor isi slot [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor isi slot (slot fill factor): rasio luas penampang tembaga total terhadap luas bersih slot jangkar; resistansi jangkar R_a (Ω) sebanding dengan panjang kawat per luas penampang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika lilitan digandakan (N₂ = k · N₁) dalam ruang slot tetap: K_t2 ≈ k · K_t1, n_02 ≈ n_01 / k, dan R_a2 ≈ k² · R_a1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan jumlah lilitan 1,5 kali (k = 1,5) pada motor 6 V menurunkan kecepatan tanpa beban dari 18.000 rpm menjadi sekitar 18.000 / 1,5 = 12.000 rpm, menaikkan konstanta torsi K_t menjadi 1,5 kali, dan menaikkan resistansi jangkar sekitar 1,5² = 2,25 kali. Latihan: Prediksi n_0 dan R_a baru bila lilitan dikurangi menjadi 0,8 kali nilai awal (n_0 = 11.600 rpm, R_a = 0,294 Ω).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan diameter kawat disesuaikan proporsional agar faktor isi slot konstan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Menjadi kunci pemilihan varian RS-540 di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Berpikir menambah lilitan akan menaikkan kecepatan sekaligus torsi pada tegangan suplai yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Komutator Segmen Tembaga dan Mekanisme Pembalikan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja segmen komutator membalik arah arus kumparan jangkar setiap setengah putaran listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak urutan arus kumparan pada rotor 3-slot dan menjelaskan peran celah insulasi mika/udara antar segmen.</p>
  <h4>Poin bahasan</h4><p>Konstruksi segmen tembaga terisolasi pada poros jangkar [S3]; proses pembalikan arus (komutasi) agar torsi tetap searah [S4]; pengaruh keausan alur komutator terhadap loncatan bunga api [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Periode komutasi t_c (s): waktu saat sebuah kumparan dihubung-singkat sikat ketika berpindah antar segmen komutator yang bersebelahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_c = b_sikat / (π · d_kom · n / 60), dengan b_sikat lebar efektif sikat (mm) dan d_kom diameter komutator (mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk komutator d_kom = 8,0 mm, lebar sikat efektif b_sikat = 2,5 mm, dan putaran n = 15.000 rpm, kecepatan keliling v_k = π × 8,0 × 15.000 / 60 = 6.283 mm/s sehingga waktu komutasi t_c = 2,5 / 6.283 = 0,398 ms. Latihan: Hitung t_c jika kecepatan turun menjadi 6.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas komutator silinder kecil (radial); bukan komutator pelat aksial (pancake).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B. Terkait langsung dengan reaksi jangkar dan percikan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan celah segmen komutator dengan kawat konduktif yang meninggalkan serpihan logam penyebab hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Sikat Karbon versus Sikat Logam Mulia (Precious Metal)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jatuh tegangan kontak, batas arus, gesekan, dan umur pakai jenis sikat pada motor kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan sikat karbon wajib dipakai (arus tinggi RS-540) dan kapan sikat metal ringan cocok (motor mainan mini tegangan sangat rendah).</p>
  <h4>Poin bahasan</h4><p>Penggunaan sikat karbon pada seri RS-540 untuk arus tinggi 5–70 A [S1]; sifat jatuh tegangan kontak sikat karbon yang lebih tinggi dibanding logam mulia [S2]; keausan mekanis dan elektris sikat terhadap siklus kerja [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan sikat V_b (V): penurunan tegangan kontak antara sepasang sikat dan segmen komutator (khas 0,3–1,0 V untuk karbon pada beban kecil–menengah).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_sikat = V_b · I_a (W); pada arus I_a = 6,0 A dengan V_b = 0,6 V total, rugi daya kontak sikat mencapai 3,6 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 3,0 V arus 0,5 A, jatuh tegangan sikat karbon V_b = 0,6 V menghabiskan 20% tegangan sumber, sehingga motor mini sikat logam (V_b ≈ 0,1 V) jauh lebih efisien. Sebaliknya, pada RS-540SH-5045 (12 V, 5,93 A), sikat karbon wajib agar tidak mengelas akibat percikan. Latihan: Hitung persentase tegangan hilang akibat V_b = 0,7 V pada suplai 4,8 V vs 12,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia karbon-grafit-tembaga tingkat pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C. Berdampak pada model tegangan Bab 4 dan keausan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira sikat karbon selalu menghasilkan efisiensi lebih tinggi daripada sikat metal pada motor mainan bertegangan sangat rendah.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan Pegas Sikat, Gesekan Kontak, dan Stabilitas Arus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keseimbangan gaya pegas sikat agar kontak stabil tanpa mempercepat keausan komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis gejala terlalu lemahnya gaya pegas (bouncing/arcing) versus terlalu kerasnya gaya pegas (rugi gesek berlebih).</p>
  <h4>Poin bahasan</h4><p>Mekanisme sikat karbon berspring pada RS-540 untuk menjaga kontak di atas 15.000 rpm [S1]; kontribusi rugi gesek sikat pada arus tanpa beban I_0 [S2]; pengaruh getaran eksternal terhadap pantulan sikat (brush bounce) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi gesek sikat T_f (mN·m): torsi hambatan mekanis akibat gaya tekan normal F_n dan koefisien gesek μ_k antara sikat dan komutator.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_f = μ_k · F_n · (d_kom / 2) untuk tiap sikat; daya rugi gesek P_f = 2 · T_f · ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tiap sikat ditekan gaya F_n = 0,35 N dengan μ_k = 0,25 pada komutator berjari-jari 4,0 mm (0,004 m), torsi gesek total sepasang sikat T_f,tot = 2 × 0,25 × 0,35 × 0,004 = 0,70 mN·m; pada 15.000 rpm (1.570,8 rad/s), rugi geseknya 1,10 W. Latihan: Hitung daya rugi gesek bila kecepatan naik menjadi 20.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri pegas sikat motor kecil tanpa pemodelan dinamika kontak mikro-getaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3D. Menjelaskan komponen rugi mekanis Bab 7 dan uji suara Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memotong atau meregangkan pegas sikat tanpa mengukur tekanan normal karena memicu percikan hebat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konstanta Motor, GGL Balik, dan Model Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model rangkaian listrik ekuivalen dan hubungan konstanta motor (K_t, K_e, K_v, R_a, L_a) yang menjadi dasar seluruh perhitungan di buku ini.</p>
  <details>
  <summary><h3>A. Persamaan Tegangan Jangkar dan Rangkaian Ekuivalen RL-E</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum Kirchhoff tegangan pada loop jangkar motor PMDC keadaan tunak dan transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar rangkaian ekuivalen PMDC dan menghitung tegangan GGL balik maupun arus jangkar di berbagai titik kerja.</p>
  <h4>Poin bahasan</h4><p>Persamaan keseimbangan tegangan V_t = E_b + I_a·R_a + V_b [S2]; peran induktansi jangkar L_a pada arus transien [S3]; penyederhanaan V_b untuk analisis linier awal [S4]; konsistensi tanda saat motor berakselerasi atau direm [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_t (V): tegangan terminal; E_b (V): GGL balik (back-EMF); R_a (Ω): resistansi total jangkar; L_a (H): induktansi jangkar; I_a (A): arus jangkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transien: V_t = E_b + I_a · R_a + L_a · (dI_a/dt) + V_b. Tunak (dI_a/dt = 0): I_a = (V_t − E_b − V_b) / R_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk RS-540SH-5045 (V_t = 12,0 V, R_eff = 0,3243 Ω) pada beban di mana I_a = 5,93 A (mengabaikan V_b terpisah), E_b = 12,0 − 5,93 × 0,3243 = 10,08 V. Latihan: Hitung E_b dan arus I_a jika beban bertambah sehingga E_b turun menjadi 8,50 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan saturasi besi non-linier atau perubahan induktansi akibat posisi sudut rotor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3. Menjadi inti matematis untuk Bab 5 (kurva torsi–kecepatan) dan Bab 6 (arus starting).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum Ohm sederhana I = V / R pada motor yang sedang berputar sambil melupakan GGL balik E_b.</p>
  </details>
  <details>
  <summary><h3>B. GGL Balik (Back-EMF) sebagai Pengatur Kecepatan Alami</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme umpan balik negatif internal yang membatasi kecepatan tanpa beban motor PMDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung E_b dari kecepatan sudut dan menjelaskan mengapa motor menarik arus kecil saat berputar bebas.</p>
  <h4>Poin bahasan</h4><p>Hukum Faraday pada konduktor jangkar yang memotong fluks magnet permanen [S3]; kesebandingan linier E_b terhadap kecepatan putar ω [S2]; mekanisme penurunan E_b saat beban poros naik sehingga arus otomatis bertambah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta GGL balik K_e (V·s/rad) atau konstanta kecepatan K_v (rpm/V).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_b = K_e · ω (V), dengan ω = 2π·n / 60 (rad/s). Hubungan konversi: K_e = 60 / (2π · K_v) = 9,5493 / K_v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540RH-6530 (6,0 V) memiliki kecepatan tanpa beban 19.200 rpm (2.010,62 rad/s) dan R_eff = 0,1875 Ω, sehingga E_b0 = 6,0 − 1,30 × 0,1875 = 5,76 V dan K_e = 0,00286 V·s/rad. Latihan: Konversi K_e = 0,00638 V·s/rad ke satuan K_v dalam rpm/V.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fluks magnet permanen Φ konstan pada suhu kerja normal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Dipakai langsung pada Bab 5 dan Bab 16 (uji putar bebas sebagai generator).</p>
  <h4>Kesalahan umum</h4><p>Mengira GGL balik selalu sama persis dengan tegangan suplai saat motor tanpa beban (mengabaikan I_0 · R_a).</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Torsi (K_t) dan Kesetaraan Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis bahwa K_t (N·m/A) bernilai numerik sama dengan K_e (V·s/rad) dalam satuan SI murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi elektromagnetik dari arus jangkar dan mengonversi antar-satuan mN·m/A, g·cm/A, serta N·m/A tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Pembuktian kesetaraan P_em = E_b·I_a = T_em·ω menghasilkan K_t = K_e [S3]; perbedaan nilai K_t dari datasheet akibat rugi gesek dan reaksi jangkar [S2]; konversi praktis 1 mN·m ≈ 10,197 g·cm dari datasheet RS-540 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>K_t (mN·m/A atau N·m/A): torsi elektromagnetik yang dibangkitkan per ampere arus jangkar. Ingat: T_poros = K_t · (I_a − I_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_em = K_t · I_a (N·m). Dalam SI: K_t [N·m/A] = K_e [V·s/rad]. Konversi: T[mN·m] = T[g·cm] × 0,0980665.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540SH-5045 (T_s = 230 mN·m, I_s = 37,0 A) [S1], K_t ≈ 6,216 mN·m/A (0,006216 N·m/A), sangat dekat dengan K_e = 0,00638 V·s/rad (selisih kecil karena reaksi jangkar dan sikat). Latihan: Hitung torsi poros teoretis jika RS-540SH-5045 menarik arus I_a = 10,0 A (I_0 = 0,95 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan nonlinearitas magnetik di atas arus stall nominal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4B. Dipakai di seluruh perhitungan torsi Bab 5–8 dan Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan rpm dengan N·m/A tanpa mengonversi kecepatan ke rad/s terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi Jangkar Total dan Pengaruh Suhu Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen resistansi terminal (belitan + sikat) serta kenaikan nilai R_a saat suhu naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan resistansi jangkar dan penurunan torsi stall akibat pemanasan lilitan dari 25 °C ke 85 °C.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu resistansi tembaga α_Cu = 0,00393 /°C pada 20 °C [S3]; perbedaan R_a terukur dingin dengan R_eff = V / I_s dari datasheet [S2]; dampak peningkatan R_a pada kecuraman garis torsi–kecepatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>R_a(T) (Ω): resistansi belitan tembaga pada suhu T (°C); α_Cu (/°C): koefisien suhu tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_a(T₂) = R_a(T₁) · [1 + α_Cu · (T₂ − T₁)], dengan α_Cu ≈ 0,00393 /°C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika R_a = 0,324 Ω pada 25 °C naik ke suhu kerja 85 °C (ΔT = 60 °C), maka R_a(85 °C) = 0,324 × [1 + 0,00393 × 60] = 0,400 Ω (naik 23,6%), sehingga arus stall turun dari 37,0 A ke sekitar 30,0 A. Latihan: Hitung R_a(100 °C) untuk motor RS-380-model dengan R_a(25 °C) = 0,571 Ω.</p>
  <h4>Batas Cakupan</h4><p>Hanya memperhitungkan perubahan suhu tembaga, belum mencakup penurunan koersivitas/remanensi magnet ferit (~−0,2%/°C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Kritis untuk Bab 7 (analisis termal) dan Bab 16 (pengukuran resistansi).</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi motor menggunakan multimeter DC di satu posisi rotor saja dan menganggapnya nilai tetap tanpa memperhitungkan posisi komutator dan suhu.</p>
  </details>
  <details>
  <summary><h3>E. Konstanta Waktu Listrik (τ_e) dan Mekanis (τ_m)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan laju respons arus listrik terhadap laju percepatan poros mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung τ_e dan τ_m serta menentukan apakah transien listrik dapat diabaikan dibanding dinamika mekanis.</p>
  <h4>Poin bahasan</h4><p>Definisi konstanta waktu listrik τ_e = L_a / R_a [S3]; konstanta waktu mekanis τ_m = (R_a · J) / (K_t · K_e) [S2]; aturan praktis bahwa rotor mencapai 63,2% n_0 setelah 1·τ_m pada tegangan konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>J (kg·m²): momen inersia total rotor + beban; τ_e (s): konstanta waktu listrik; τ_m (s): konstanta waktu mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_e = L_a / R_a (s); τ_m = (R_a · J) / (K_t · K_e) (s); ω(t) = ω_0 · (1 − e^(−t/τ_m)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor kecil memiliki R_a = 0,57 Ω, L_a = 0,25 mH, J = 1,2 × 10⁻⁶ kg·m², K_t = K_e = 0,0038 N·m/A. Maka τ_e = 0,25×10⁻³/0,57 = 0,44 ms, dan τ_m = (0,57 × 1,2×10⁻⁶) / (0,0038)² = 47,4 ms. Latihan: Tentukan waktu yang dibutuhkan motor mencapai 95% kecepatan tanpa beban (~3·τ_m).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban gesek eksternal nol untuk rumus dasar τ_m.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C–4D. Digunakan dalam Bab 6 (durasi lonjakan arus starting) dan Bab 11 (pemilihan frekuensi PWM).</p>
  <h4>Kesalahan umum</h4><p>Memilih frekuensi PWM terlalu rendah (di bawah 1/τ_e) sehingga arus jangkar beriak parah dan memanaskan rotor.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi Parameter Datasheet ke Model Simulasi Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur ekstraksi parameter lengkap hanya dari empat angka datasheet RS-540.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak R_eff, K_t, K_e, dan gradien kecepatan–torsi dari tabel spesifikasi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan data no-load (n_0, I_0) dan stall (T_s, I_s) untuk menyusun parameter model [S1]; validasi hasil prediksi model terhadap titik efisiensi maksimum (n_opt, I_opt, T_opt) [S2]; mengenali deviasi akibat reaksi jangkar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien kecepatan–torsi Δn/ΔT (rpm/mN·m): kemiringan linier garis karakteristik mekanis motor pada tegangan konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δn/ΔT = n_0 / T_s (rpm/mN·m); n(T) = n_0 − (Δn/ΔT) · T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari RS-540RH-5045 (6 V: n_0 = 11.600 rpm, T_s = 86,3 mN·m) [S1], gradien = 11.600 / 86,3 = 134,4 rpm/(mN·m). Pada T = 14,4 mN·m (titik efisiensi maks), model memprediksi n = 11.600 − 134,4 × 14,4 = 9.664 rpm (datasheet: 9.660 rpm, selisih &lt; 0,1%). Latihan: Hitung prediksi kecepatan RS-540RH-6530 pada T = 15,1 mN·m dan bandingkan dengan datasheet (15.980 rpm).</p>
  <h4>Batas Cakupan</h4><p>Model linier tidak menangkap pergeseran fluks akibat suhu ekstrem atau komutasi tergeser berat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi jembatan langsung ke Bab 5 (kurva torsi–kecepatan).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu set parameter datasheet 6 V pada tegangan operasi 12 V tanpa memverifikasi batas daya termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Karakteristik Torsi–Kecepatan (Torque–Speed)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan garis lurus kecepatan–torsi, hubungan linier arus–torsi, serta pergeseran kurva akibat perubahan tegangan atau beban.</p>
  <details>
  <summary><h3>A. Persamaan Garis Lurus Kecepatan–Torsi dan Makna Gradien</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan linier ω(T) pada tegangan terminal konstan dan membaca kekakuan regulasi kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar garis n–T dari dua titik ujung (n_0 dan T_s) serta menafsirkan kekakuan regulasi kecepatan motor.</p>
  <h4>Poin bahasan</h4><p>Penurunan ω = (V_t / K_e) − (R_a / (K_t · K_e)) · T [S2]; arti fisik gradien kecil sebagai motor kuat/kaku terhadap perubahan beban [S3]; pembacaan titik kerja perpotongan dengan kurva beban [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Regulasi kecepatan SR (%) = [(n_0 − n_beban) / n_beban] × 100%; semakin kecil SR, semakin stabil kecepatan motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>n(T) = n_0 · (1 − T / T_s); pada titik kerja beban T_L, kecepatan tunak n_L = n_0 − (n_0 / T_s) · T_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540SH-5045 pada 12,0 V (n_0 = 17.500 rpm, T_s = 230 mN·m) [S1] memiliki gradien 76,09 rpm/(mN·m). Bila beban torsi bertambah dari 20 ke 40 mN·m, kecepatan hanya turun 1.522 rpm (dari 15.978 ke 14.457 rpm). Latihan: Bandingkan penurunan kecepatan RS-540RH-6530 untuk kenaikan beban yang sama sebesar 20 mN·m.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan catu daya ideal bertegangan tetap tanpa jatuh tegangan internal baterai.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4. Dipakai langsung pada Bab 13–15 untuk menentukan titik kerja aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor PMDC mempertahankan kecepatan tepat konstan seperti motor sinkron saat beban dinaikkan.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Kurva Paralel Akibat Perubahan Tegangan Terminal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek menaikkan atau menurunkan tegangan suplai terhadap garis kecepatan–torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi titik no-load speed dan stall torque baru secara proporsional saat tegangan suplai diubah.</p>
  <h4>Poin bahasan</h4><p>Pergeseran sejajar garis n–T dengan gradien konstan [S2]; ketergantungan linier n_0 dan T_s terhadap V_t [S3]; batas tegangan maksimum isolasi, bantalan, dan arus sikat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan r_V = V_baru / V_ref; gradien Δn/ΔT tidak bergantung pada tegangan terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_0,baru = r_V · n_0,ref; T_s,baru = r_V · T_s,ref; I_s,baru = r_V · I_s,ref (R_a konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540RH-5045 memiliki rentang operasi 4,5–9,6 V dengan data nominal 6,0 V (n_0 = 11.600 rpm, T_s = 86,3 mN·m, I_s = 20,4 A) [S1]. Jika disuplai 9,0 V (r_V = 1,5), prediksi n_0 ≈ 17.400 rpm, T_s ≈ 129,4 mN·m, dan I_s ≈ 30,6 A. Latihan: Hitung prediksi n_0 dan T_s bila motor yang sama dijalankan pada 4,5 V.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan mengabaikan perubahan kecil I_0 dan resistansi suhu akibat kecepatan/arus lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A. Terhubung dengan Bab 10 (penurunan tegangan baterai) dan Bab 11 (kendali PWM).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan di atas batas katalog untuk mengejar kecepatan tanpa memperiksa lonjakan arus stall dan umur sikat.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Linier Arus–Torsi dan Peran Arus Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kurva I(T) berdampingan dengan n(T) seperti grafik standar Mabuchi dan Maxon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konsumsi arus motor dari kebutuhan torsi beban mekanis yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Linearitas I_a terhadap torsi beban I_a = I_0 + T / K_t [S2]; arti fisik I_0 sebagai pengatasi torsi gesek bantalan, sikat, dan angin [S3]; estimasi durasi baterai dari arus kerja aktual [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus tanpa beban I_0 (A): arus saat poros bebas tanpa beban mekanis eksternal; torsi gesek internal T_0 = K_t · I_0 (mN·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>I(T) = I_0 + [(I_s − I_0) / T_s] · T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540RH-5045 (6,0 V: I_0 = 0,82 A, I_s = 20,4 A, T_s = 86,3 mN·m) [S1], untuk menghasilkan torsi beban T = 25,0 mN·m dibutuhkan arus I = 0,82 + ((20,4 − 0,82)/86,3) × 25,0 = 6,49 A. Latihan: Hitung arus yang ditarik RS-540SH-6527 (9,6 V) bila torsi beban 45,0 mN·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arus transien saat percepatan atau lonjakan komutasi mikrodetik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C. Dipakai pada Bab 10 untuk menghitung kapasitas baterai (mAh).</p>
  <h4>Kesalahan umum</h4><p>Menghitung arus kerja menggunakan T / K_t saja tanpa menambahkan arus tanpa beban I_0.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Daya Mekanis Parabolik dan Titik Kerja Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk parabola P_out(T) serta perbedaan titik daya maksimum dengan titik efisiensi maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lokasi operasi daya puncak (50% T_s) dari operasi efisiensi puncak (≈15–20% T_s).</p>
  <h4>Poin bahasan</h4><p>Bentuk parabola P_out = T · ω [S2]; lokasi teoretis P_max di T = T_s / 2 dan ω = ω_0 / 2 [S3]; mengapa efisiensi di titik P_max di bawah 50% sehingga tidak cocok untuk kerja kontinu [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_max (W): daya mekanis teoretis maksimum sesaat; T_ηmax (mN·m): torsi pada titik efisiensi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out(T) = T · ω_0 · (1 − T / T_s); P_max = (1/4) · T_s · ω_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk RS-540RH-6530 (6,0 V) [S1], daya puncak teoretis P_max = 0,25 × 0,0903 × 2.010,62 = 45,39 W (arus sekitar 16,7 A), sedangkan titik efisiensi maksimum katalog hanya di 15,1 mN·m (16,7% T_s) dengan output 25,3 W dan arus 6,45 A. Latihan: Hitung P_max teoretis RS-540SH-5045 pada 12,0 V dan bandingkan dengan output efisiensi maksimum 50,1 W.</p>
  <h4>Batas Cakupan</h4><p>P_max adalah nilai teoretis batas jangka sangat pendek; motor dapat terbakar bila dipaksa di titik P_max secara kontinu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A–5C. Menjadi dasar analisis efisiensi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor sehingga beban kontinu berada di 50% T_s karena mengira itu adalah titik paling efisien.</p>
  </details>
  <details>
  <summary><h3>E. Titik Kerja Interseksi Motor–Beban dan Stabilitas Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kecepatan tunak sistem secara grafis maupun aljabar dari perpotongan kurva motor dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan titik kerja stabil untuk beban torsi konstan dan beban kuadratis kipas/pompa.</p>
  <h4>Poin bahasan</h4><p>Syarat kesetimbangan T_motor(ω) = T_beban(ω) [S3]; syarat stabilitas dT_beban/dω &gt; dT_motor/dω [S4]; pencarian titik kerja kipas/pompa kuadratis T_L = k_b · ω² [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kerja (operating point): pasangan (ω*, T*) tempat torsi motor tepat mengimbangi torsi beban sehingga dω/dt = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban kuadratis: T_s − (T_s/ω_0)·ω = k_b·ω² → persamaan kuadrat k_b·ω² + (T_s/ω_0)·ω − T_s = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kipas memerlukan torsi T_L = 12,0 mN·m pada 10.000 rpm (k_b = 12×10⁻³/10.000² = 1,2×10⁻¹⁰ N·m/rpm²). Jika diputar oleh RS-540RH-5045 (n_0 = 11.600 rpm, T_s = 86,3 mN·m), maka pada 10.000 rpm torsi motor = 86,3×(1−10.000/11.600) = 11,9 mN·m (hampir tepat seimbang). Latihan: Tentukan apakah titik kerja di 10.000 rpm stabil bila k_b naik menjadi 2,0×10⁻¹⁰ N·m/rpm².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas osilasi beban elastis dengan kopling pegas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi landasan utama perhitungan desain aplikasi Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan beban saat kecepatan awal dengan beban tunak tanpa memperiksa apakah T_motor &gt; T_beban di seluruh rentang percepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arus Starting, Kondisi Stall, dan Daya Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji lonjakan arus saat start dari diam, risiko stall mekanis, dan strategi membatasi arus lonjakan pada catu daya maupun driver.</p>
  <details>
  <summary><h3>A. Fisika Arus Starting (Inrush) dan Rasio terhadap Arus Nominal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar lonjakan arus awal saat ω = 0 dan E_b = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus starting RS-380 dan RS-540 serta membandingkannya terhadap arus beban kontinu.</p>
  <h4>Poin bahasan</h4><p>Kondisi sesaat start ω = 0 menyebabkan E_b = 0 sehingga arus hanya dibatasi R_a [S2]; rasio I_start / I_nom berkisar 5× hingga 10× pada motor kecil [S1]; durasi lonjakan ditentukan inersia beban dan τ_m [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus starting I_start (A): arus puncak tepat saat sakelar ditutup dari keadaan diam; rasio arus starting k_I = I_start / I_opt.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_start = (V_t − V_b) / (R_a + R_sumber + R_kabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540SH-5045 (12,0 V) [S1], arus efisiensi maksimum I_opt = 5,93 A sedangkan arus stall/starting I_s = 37,0 A, menghasilkan rasio k_I = 6,24×. Bila resistansi kabel dan konektor menambah R_eks = 0,15 Ω, arus start nyata turun menjadi 12,0 / (0,3243 + 0,15) = 25,3 A. Latihan: Hitung arus starting RS-540RH-6530 (6,0 V) jika total resistansi kabel dan MOSFET 0,12 Ω.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan efek induktansi jangkar L_a telah selesai dalam &lt; 2 ms sehingga puncak mendekati nilai resistif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4–5. Berhubungan langsung dengan Bab 10 (sag tegangan baterai) dan Bab 12 (rating sekering/MOSFET).</p>
  <h4>Kesalahan umum</h4><p>Memilih adaptor 6 V 2 A untuk motor RS-540 yang memiliki arus efisiensi maks 6,45 A dan arus start 32 A.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Resistansi Sumber dan Kabel pada Arus Starting</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana resistansi internal baterai atau catu daya menurunkan torsi start aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur dampak sag tegangan baterai terhadap kemampuan motor lepas dari diam pada mainan atau pompa.</p>
  <h4>Poin bahasan</h4><p>Model Thevenin catu daya V_sumber − I·R_int [S3]; fenomena brownout mikrokontroler akibat lonjakan arus motor bersama [S5]; efek pemilihan penampang kabel AWG [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan sumber ΔV = I_start · (R_int + R_kabel) (V); tegangan efektif terminal V_eff = V_oc − ΔV.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_start,aktual = V_oc / (R_a + R_int + R_kabel); T_start,aktual = K_t · I_start,aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baterai NiMH 6,0 V dengan R_int = 0,20 Ω menyuplai RS-540RH-5045 (R_a = 0,294 Ω). Saat start, arus aktual = 6,0 / (0,294 + 0,20) = 12,15 A (bukan 20,4 A) dan tegangan terminal jatuh menjadi 6,0 − 12,15 × 0,20 = 3,57 V. Latihan: Hitung V_eff dan I_start jika R_int baterai tua memburuk menjadi 0,60 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia degradasi elektrolit baterai.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Diterapkan pada pemilihan baterai di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan baterai saat motor diam lalu heran mengapa rangkaian reset saat motor mulai berputar.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Rotor Terkunci (Stall) dan Bahaya Termal Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kenaikan suhu lilitan saat rotor macet akibat benda asing di kipas atau pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan waktu pemanasan kritis isolasi tembaga saat motor mengalami stall adiabatik.</p>
  <h4>Poin bahasan</h4><p>Definisi torsi stall sebagai batas singkat, bukan rating kontinu [S2]; disipasi penuh I_s²·R_a menjadi panas di ruang sempit [S3]; ketahanan kelas isolasi kawat email (Kelas A 105 °C, B 130 °C, F 155 °C) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanasan adiabatik: asumsi seluruh energi panas diserap massa tembaga jangkar sebelum sempat keluar ke casing.</p>
  <h4>Rumus &amp; prosedur</h4><p>dT/dt = (I_s² · R_a) / (m_Cu · c_Cu), dengan kapasitas panas spesifik tembaga c_Cu ≈ 385 J/(kg·°C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor RS-540 yang memiliki massa tembaga aktif m_Cu ≈ 0,035 kg mengalami stall pada daya 12,0 V × 37,0 A = 444 W (RS-540SH-5045). Laju kenaikan suhu awal adiabatik dT/dt ≈ 444 / (0,035 × 385) = 32,9 °C/s; suhu naik 100 °C hanya dalam ~3 detik. Latihan: Hitung laju kenaikan suhu awal untuk RS-380-12V-model (12 V, 6 A, m_Cu = 0,018 kg).</p>
  <h4>Batas Cakupan</h4><p>Estimasi adiabatik berlaku untuk detik-detik awal saja sebagai batas konservatif terburuk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Menjadi alasan wajib proteksi arus lebih di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menguji torsi stall dengan menahan poros pakai tang lebih dari beberapa detik hingga kawat email gosong.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Soft-Start dengan Ramping PWM dan Pembatas Arus</h3></summary>
  <p><strong>Catatan:</strong> Merancang profil kenaikan tegangan bertahap untuk memangkas lonjakan arus start tanpa menghilangkan torsi lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung profil duty cycle awal dan durasi ramp untuk membatasi arus starting di bawah rating MOSFET.</p>
  <h4>Poin bahasan</h4><p>Pembatasan arus starting dengan ramping PWM 0→100% dalam 100–500 ms [S5]; keuntungan pemakaian resistor seri sementara atau current-limit driver [S2]; dampak soft-start terhadap umur sikat dan roda gigi mainan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle awal D_0 (%): persentase waktu aktif PWM saat t = 0; waktu ramp t_ramp (ms): lama kenaikan D dari D_0 menuju D_target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membatasi I_start ≤ I_maks saat ω = 0: D_0 ≤ (I_maks · R_a) / V_t × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar RS-540SH-5045 (12,0 V, R_a = 0,3243 Ω) tidak menarik lebih dari I_maks = 15,0 A saat start diam, duty cycle awal dibatasi D_0 ≤ (15,0 × 0,3243) / 12,0 = 40,5%. Latihan: Hitung D_0 maksimum untuk membatasi arus start RS-540RH-6530 (6,0 V) pada 12,0 A.</p>
  <h4>Batas Cakupan</h4><p>Asumsi frekuensi PWM cukup tinggi sehingga induktansi L_a meratakan arus jangkar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A–6C. Dirinci secara praktis pada Bab 11 (pengendalian PWM).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan duty cycle terlalu kecil (misalnya 5%) sehingga motor mendengung dan tetap stall tanpa pernah mulai berputar.</p>
  </details>
  <details>
  <summary><h3>E. Profil Percepatan dan Energi Pemanasan Selama Start</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi hilang di jangkar selama proses akselerasi inersia beban dari diam ke kecepatan tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan energi panas start pada beban inersia besar seperti roda gila mainan dan bilah kipas.</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa energi panas tembaga selama start bebas beban sama dengan energi kinetik akhir rotor [S3]; penambahan panas bila start melawan beban gesek konstan [S4]; pengaruh start–stop berulang terhadap suhu rata-rata [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik putar E_k = ½ · J · ω_0² (J); energi rugi tembaga start E_cu,start (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk start tanpa beban pada tegangan konstan: E_cu,start = ½ · J · ω_0² (J). Untuk f_s kali start per menit: P_start,rata = f_s · E_cu,start / 60 (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan inersia total J = 2,5 × 10⁻⁵ kg·m² berakselerasi bebas ke 10.000 rpm (1.047,2 rad/s). Energi panas di jangkar tiap kali start E_cu = 0,5 × 2,5×10⁻⁵ × 1.047,2² = 13,71 J. Jika start terjadi 10 kali per menit, daya panas tambahan rata-rata 13,71 × 10 / 60 = 2,28 W. Latihan: Hitung daya panas rata-rata bila frekuensi start–stop naik menjadi 25 kali per menit.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban statis nol selama derivasi dasar energi kinetik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan langsung menyambung ke keseimbangan termal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor yang hanya dipakai beberapa detik per siklus pasti dingin padahal frekuensi start–stop sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rugi Daya, Efisiensi, dan Keseimbangan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rincian rugi daya listrik–mekanis, kurva efisiensi PMDC, serta pemodelan kenaikan suhu tunak untuk operasi aman kontinu.</p>
  <details>
  <summary><h3>A. Rincian Rugi Tembaga, Sikat, Inti Besi, dan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan empat sumber utama panas di dalam motor PMDC kecil beserta ketergantungannya terhadap arus dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi tiap rugi pada titik kerja tertentu untuk menentukan apakah efisiensi didominasi arus atau kecepatan.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga P_cu = I_a²·R_a sebagai fungsi kuadrat arus [S2]; rugi kontak sikat P_b = V_b·I_a linier terhadap arus [S3]; rugi inti (histeresis &amp; eddy) serta gesek/angin (windage) yang naik terhadap kecepatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi tanpa beban P_0 = V_t·I_0 − I_0²·R_a ≈ P_inti + P_mek + P_b0 (W); rugi variabel beban didominasi P_cu.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss = I_a²·R_a + V_b·I_a + P_inti(n) + P_mek(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540SH-5045 (12,0 V, R_a = 0,324 Ω, I_0 = 0,95 A), rugi total tanpa beban = 12,0 × 0,95 = 11,4 W (dengan I_0²·R_a = 0,29 W, sisanya 11,11 W rugi inti, sikat, dan mekanis). Di titik efisiensi maks (I = 5,93 A), P_cu naik ke 5,93² × 0,324 = 11,4 W. Latihan: Bandingkan P_cu saat I = 5,93 A dengan I = 15,0 A.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan P_inti dan P_mek secara eksperimental memerlukan uji coast-down atau kurva tegangan bervariasi (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4–5. Menjadi dasar optimasi efisiensi Subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi hanya dari nilai resistansi R_a terkecil sambil mengabaikan rugi tanpa beban I_0 yang besar.</p>
  </details>
  <details>
  <summary><h3>B. Turunan Kondisi Efisiensi Maksimum dan Nilai Puncak η_max</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa efisiensi maksimum tercapai saat rugi tembaga sama dengan rugi konstan tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus optimal I_ηmax dan efisiensi puncak teoretis hanya dari rasio I_0 dan I_s.</p>
  <h4>Poin bahasan</h4><p>Kondisi efisiensi maksimum dη/dI = 0 menghasilkan I_ηmax = √(I_0 · I_s) [S2]; rumus praktis η_max = [1 − √(I_0/I_s)]² [S3]; validasi rumus pada datasheet seri RS-540 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_ηmax (A): arus pada titik efisiensi puncak; η_max (%): efisiensi tertinggi motor pada tegangan nominal tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_ηmax = √(I_0 · I_s) (A); η_max = (1 − √(I_0 / I_s))² × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk RS-540SH-5045 (I_0 = 0,95 A, I_s = 37,0 A) [S1], rumus memprediksi I_ηmax = √(0,95 × 37,0) = 5,93 A (datasheet: 5,93 A!) dan η_max = (1 − √(0,95/37,0))² = 70,5% (datasheet: 70,4%). Latihan: Hitung I_ηmax dan η_max prediksi untuk RS-540RH-6530 (I_0 = 1,30 A, I_s = 32,0 A).</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan tegangan konstan dan rugi inti/gesek relatif konstan di sekitar kecepatan kerja tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Dipakai untuk menyeleksi motor paling hemat baterai pada Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Mencari efisiensi tertinggi di kecepatan sangat rendah; efisiensi PMDC justru jatuh tajam saat beban mendekati stall.</p>
  </details>
  <details>
  <summary><h3>C. Model Termal Satu-Node: Resistansi dan Konstanta Waktu Termal</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi kenaikan suhu jangkar ΔT menggunakan analogi rangkaian RC termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suhu kerja tunak jangkar dan mengevaluasi apakah motor aman untuk siklus kontinu S1.</p>
  <h4>Poin bahasan</h4><p>Model termal dua-langkah Maxon: belitan ke casing (R_th1) dan casing ke udara ambien (R_th2) [S2]; nilai batas kenaikan suhu isolasi kelas A/B/F [S6]; pengaruh aliran udara kipas pendingin internal terhadap penurunan R_th2 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>R_th (K/W atau °C/W): resistansi termal total dari lilitan ke udara lingkungan; T_amb (°C): suhu udara sekitar.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT_ss = P_loss · (R_th1 + R_th2) (°C); T_belitan = T_amb + ΔT_ss.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor kecil berdaya rugi tunak P_loss = 6,5 W memiliki R_th1 = 3,2 °C/W dan R_th2 = 8,5 °C/W pada suhu ruang T_amb = 30 °C. Kenaikan suhu tunak ΔT_ss = 6,5 × (3,2 + 8,5) = 76,1 °C sehingga T_belitan = 106,1 °C (melampaui Kelas A 105 °C!). Latihan: Hitung T_belitan jika P_loss ditekan menjadi 4,8 W atau R_th2 diturunkan menjadi 5,0 °C/W dengan heatsink/airflow.</p>
  <h4>Batas Cakupan</h4><p>Model satu-massa termal mengabaikan gradien suhu lokal di ujung lilitan atau permukaan sikat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Mengarah ke derating suhu ambien Subbab 7D dan pendinginan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menilai aman/tidaknya suhu motor hanya dari panas casing luar; suhu inti jangkar bagian dalam biasanya 20–40 °C lebih panas.</p>
  </details>
  <details>
  <summary><h3>D. Siklus Kerja IEC 60034-1 (S1, S2, S3) dan Derating Daya</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep arus RMS ekuivalen untuk mengizinkan beban puncak lebih tinggi pada operasi intermiten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus RMS dari siklus kerja ON/OFF mainan atau pompa dan membandingkannya dengan rating kontinu S1.</p>
  <h4>Poin bahasan</h4><p>Definisi siklus kerja kontinu S1, waktu singkat S2, dan intermiten periodik S3 [S6]; metode arus RMS kuadrat rata-rata untuk evaluasi pemanasan tembaga [S2]; derating suhu ambien di atas 40 °C [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor siklus ED (%) = [t_on / (t_on + t_off)] × 100%; I_rms = √[(1/T) · ∫ I²(t) dt].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa arus konstan I_on selama t_on dan diam selama t_off: I_rms = I_on · √(ED / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pompa mini menarik I_on = 4,0 A selama 15 detik lalu mati 45 detik (ED = 25%). Pemanasan tembaga setara arus kontinu I_rms = 4,0 × √0,25 = 2,0 A (bukan 1,0 A rata-rata!). Latihan: Hitung I_rms motor mainan yang menarik 9,0 A selama 10 detik, 3,0 A selama 20 detik, lalu diam 30 detik.</p>
  <h4>Batas Cakupan</h4><p>Rumus RMS valid selama periode siklus T jauh lebih pendek daripada konstanta waktu termal motor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7C. Sangat penting pada aplikasi pompa intermiten Bab 14 dan mobil RC Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai arus rata-rata aritmetika (I_avg) alih-alih arus RMS untuk menilai beban panas motor siklus S3.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kenaikan Suhu terhadap Penurunan Torsi Stall</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan koefisien suhu tembaga dan koefisien suhu magnet permanen pada kinerja panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi penurunan torsi dan arus stall ketika motor beroperasi panas dibanding saat start dingin.</p>
  <h4>Poin bahasan</h4><p>Gabungan kenaikan resistansi R_a (+0,393%/°C) dan penurunan fluks magnet ferit (−0,18% hingga −0,20%/°C) [S2]; fenomena motor mainan terasa lemas setelah 10 menit operasi berat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_s,panas (mN·m): torsi stall pada suhu kerja aktual; faktor derating termal k_T.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_s(T₂) ≈ T_s(T₁) · [1 + α_B·(T₂−T₁)] / [1 + α_Cu·(T₂−T₁)], dengan α_B ≈ −0,002/°C (ferit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika RS-540RH-6530 (T_s = 90,3 mN·m pada 25 °C) memanas hingga suhu jangkar 85 °C dan magnet 65 °C (ΔT_Cu = 60 °C, ΔT_B = 40 °C), maka T_s,panas ≈ 90,3 × (1 − 0,08) / (1 + 0,236) = 67,2 mN·m (turun 25,6%). Latihan: Hitung penurunan persen I_s bila R_a naik akibat ΔT_Cu = 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup demagnetisasi permanen irreversibel di suhu ekstrem dingin/panas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi peringatan desain bagi Bab 8 (seleksi) serta Bab 13 (mainan RC).</p>
  <h4>Kesalahan umum</h4><p>Memilih motor tepat di batas torsi dingin tanpa margin termal 20–30%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Seri Motor RS-380 dan RS-540: Spesifikasi dan Seleksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembacaan tabel spesifikasi, kode penamaan, dan prosedur pemilihan antara motor kelas 380 dan 540 untuk beban nyata.</p>
  <details>
  <summary><h3>A. Membaca Kode Penamaan dan Arsitektur Seri RS-380/540</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan arti prefiks R, S, angka ukuran rangka 380/540, serta tipe sikat RH/SH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kode model katalog Mabuchi seperti RS-540SH-5045 dan memperkirakan kelas daya serta dimensinya.</p>
  <h4>Poin bahasan</h4><p>Penanda R (bentuk silinder bulat), S (sikat karbon), ukuran diameter–panjang 380 vs 540 [S1]; kode belitan dua pasang digit (misalnya 6530, 5045) yang mencerminkan diameter kawat dan jumlah lilitan [S1]; varian RH vs SH untuk kekuatan magnet dan output [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Frame size (kelas bodi): pengelompokan ukuran standar diameter dan panjang casing (RS-380 ≈ Ø27,7×37,8 mm; RS-540 ≈ Ø35,8×50,0 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Korelasi kasar volume rotor V_r = (π/4)·D²·L; karena torsi sebanding dengan D²·L, rangka 540 menghasilkan torsi kontinu jauh melampaui rangka 380.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio kapasitas torsi kasar berbasis dimensi luar (35,8² × 50,0) / (27,7² × 37,8) = 64.082 / 29.004 ≈ 2,21×, menjelaskan mengapa RS-540 dipilih untuk alat bertorsi jauh lebih besar daripada RS-380. Latihan: Identifikasi perbedaan bobot kira-kira dan daya keluaran antara RS-380 dan RS-540 (≈160 g, 5–90 W).</p>
  <h4>Batas Cakupan</h4><p>Kode huruf/digit khusus dapat bervariasi antar-produsen tiruan non-Mabuchi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2–3. Mendukung tabel perbandingan teknis Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua motor RS-540 dari katalog berbeda pasti memiliki rpm dan arus stall yang sama karena ukuran fisiknya identik.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kinerja Lima Varian RS-540 Katalog</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif varian 3,6–12 V untuk memilih pasangan tegangan–lilitan paling cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tabel perbandingan RS-540RH/SH dan memilih varian optimal untuk tegangan baterai tertentu.</p>
  <h4>Poin bahasan</h4><p>Data terverifikasi RS-540RH-6530 (6 V), RS-540RH-5045 (6 V), RS-540SH-5045 (12 V), RS-540SH-6527 (9,6 V), dan RS-540SH-7520 (7,2 V) [S1]; perbandingan torsi stall, output efisiensi maks, dan arus [S1]; pertimbangan efisiensi baterai [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi lima titik kerja standar katalog: V_nom, n_0/I_0, (n, I, T, P)_ηmax, dan (T_s, I_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya keluaran mekanis verifikasi: P_out = T [mN·m] × n [rpm] / 9.549,3 (mW) atau dibagi 9.549.300 (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi RS-540SH-6527 (9,6 V) di titik efisiensi maks (n = 20.040 rpm, T = 31,0 mN·m) [S1]: P_out = 31,0 × 20.040 / 9.549,3 = 65,05 W (katalog: 64,9 W; selisih pembulatan 0,2%). Bandingkan arus stall-nya (57,0 A) terhadap RS-540SH-5045 (37,0 A pada 12 V). Latihan: Verifikasi P_out RS-540SH-7520 pada n = 19.740 rpm dan T = 30,6 mN·m.</p>
  <h4>Batas Cakupan</h4><p>Angka berlaku pada tegangan konstan nominal yang tercantum di lembar data.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A. Dirujuk langsung dalam studi kasus Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Memilih RS-540SH-7520 (70 A stall) untuk adaptor kecil hanya karena rpm tanpa bebannya paling tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Kelas RS-380 untuk Beban Daya Menengah–Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ruang lingkup motor seri 380 yang lebih ringan dan hemat arus untuk pompa mini dan mainan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas torsi dan daya di mana RS-380 lebih unggul daripada RS-540.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian bobot ringan dan arus tanpa beban rendah pada model kelas 380 [S5]; aplikasi tipikal pompa akuarium/dispenser mini, mainan anak skala kecil, dan kipas portabel [S1]; kriteria naik kelas ke RS-540 saat beban termal berlebih [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio daya terhadap berat (power-to-weight ratio, W/kg) menjadi metrik utama untuk mainan bergerak dan kipas genggam.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out,maks,kontinu ≈ (η_opt · V_t · I_rms,aman) (W); untuk model RS-380-12V (I_s = 6,0 A, I_0 = 0,32 A), I_ηmax ≈ √(0,32 × 6,0) = 1,39 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada studi model RS-380-12V (n_0 = 9.200 rpm, T_s = 48,0 mN·m, I_s = 6,0 A, I_0 = 0,32 A), efisiensi puncak berada dekat I = 1,39 A, torsi = 8,6 mN·m, kecepatan = 7.559 rpm, dan daya output ≈ 6,77 W. Latihan: Hitung arus efisiensi puncak untuk model RS-380-6V (I_0 = 0,45 A, I_s = 10,5 A).</p>
  <h4>Batas Cakupan</h4><p>Model angka RS-380 digunakan sebagai studi kasus perhitungan rekayasa; selalu rujuk datasheet pabrikan spesifik saat produksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B. Menjadi dasar seleksi pompa mini di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksa RS-380 mengangkat beban pompa head tinggi sehingga panas berlebih dalam beberapa menit.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Seleksi Motor Berdasarkan Kebutuhan Beban</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur keputusan sistematis 6 langkah dari spesifikasi beban hingga nomor model akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi motor dan rasio girboks dari target kecepatan, torsi, tegangan, dan ruang fisik.</p>
  <h4>Poin bahasan</h4><p>Penentuan daya mekanis P_L = T_L · ω_L [S3]; evaluasi batas kecepatan motor langsung versus penggunaan reduksi gigi [S5]; penyaringan tegangan baterai, margin arus kontinu 1,25×, dan batas dimensi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan termal SF (umumnya 1,25–1,40) terhadap torsi kontinu katalog untuk mengakomodasi kenaikan suhu ambien.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_motor,perlu = (T_beban · SF) / (i_gear · η_gear); n_motor,perlu = n_beban · i_gear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mobil mainan butuh torsi roda 0,25 N·m (250 mN·m) pada 1.200 rpm. Dengan girboks rasio i = 10 dan η_gear = 0,80, serta SF = 1,2, kebutuhan pada poros motor adalah T_m = (250 × 1,2) / (10 × 0,80) = 37,5 mN·m pada 12.000 rpm. Latihan: Hitung ulang kebutuhan poros motor bila rasio girboks dinaikkan menjadi i = 15 (η_gear = 0,78).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain profil roda gigi involute maupun pemilihan pelumas girboks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B–8C. Dipraktikkan penuh di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor untuk langsung memutar beban lambat bertorsi tinggi tanpa girboks sehingga motor bekerja di area efisiensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Margin Termal dan Batas Kecepatan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan akhir motor terpilih terhadap batas putaran bantalan dan batas arus driver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit cepat apakah motor yang terpilih tidak melampaui batas mekanis, elektris, dan termal.</p>
  <h4>Poin bahasan</h4><p>Pengecekan titik kerja terhadap batas arus stall dan arus puncak driver [S5]; verifikasi bahwa kecepatan operasi tidak melampaui n_0 pada tegangan maksimum baterai penuh [S1]; verifikasi suhu pada siklus S1–S3 [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan puncak baterai penuh: misalnya Li-ion 3S penuh 12,6 V vs nominal 11,1 V, atau NiMH 6 sel penuh 8,4 V vs nominal 7,2 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_maks = n_0,nom · (V_baterai,penuh / V_nom); I_stall,maks = I_s,nom · (V_baterai,penuh / V_nom).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540SH-5045 (nominal 12,0 V, n_0 = 17.500 rpm, I_s = 37,0 A) [S1] jika dihubungkan ke aki 12 V yang terisi penuh 13,2 V akan mencapai n_maks = 17.500 × (13,2 / 12,0) = 19.250 rpm dan arus stall 37,0 × 1,10 = 40,7 A. Latihan: Hitung n_maks dan I_stall,maks bila baterai NiMH 6 sel (7,2 V) terisi penuh 8,4 V dipakai pada RS-540SH-7520.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan mekanis getaran poros rinci dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan kajian fenomena komutasi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan seluruh perhitungan hanya pada tegangan nominal baterai sambil melupakan kondisi baterai baru terisi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Reaksi Jangkar, Percikan Sikat, dan Pergeseran Komutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas efek distorsi medan magnet oleh arus jangkar (armature reaction), penyebab percikan sikat, dan teknik pergeseran sudut sikat (shifted commutation).</p>
  <details>
  <summary><h3>A. Mekanisme Reaksi Jangkar pada Beban Arus Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana MMF jangkar mendistorsi fluks magnet permanen stator sehingga menggeser bidang netral magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan arah pergeseran bidang netral magnetik saat arus beban naik pada motor PMDC.</p>
  <h4>Poin bahasan</h4><p>Superposisi fluks utama stator dan fluks lintang (cross-magnetizing) jangkar [S3]; pelemahan fluks efektif akibat saturasi di salah satu ujung kutub [S4]; dampak penurunan torsi saat arus mendekati stall [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang netral magnetik (MNA): bidang di mana tegangan induksi pada kumparan yang sedang dikomutasi bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio distorsi magnetik relatif meningkat sebanding dengan I_a / I_demag; pada motor kecil berbelitan padat, efeknya nyata saat I_a &gt; 40% I_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540SH-7520 (7,2 V, I_s = 70,0 A), rasio T_s / I_s = 196 / 70 = 2,80 mN·m/A, lebih rendah daripada K_t di titik efisiensi maks = (30,6 / (13,0 − 2,40)) = 2,89 mN·m/A karena reaksi jangkar sedikit melemahkan fluks efektif saat stall. Latihan: Bandingkan T_s/I_s terhadap T_opt/(I_opt − I_0) untuk RS-540SH-5045.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif–kuantitatif satu dimensi; bukan peta kontur fluks FEA.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4–5. Melatarbelakangi pergeseran komutasi CCW+ pada Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluks magnet stator benar-benar kebal terhadap arus jangkar pada motor kecil bertorsi puncak.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran Komutasi (Shifted Commutation / Timing Advance)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti keterangan 'CCW shifted commutation (CCW+)' pada lembar data Mabuchi RS-540.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan motor neutral-timed dari motor shifted-timed serta risiko membalik arah putar motor shifted.</p>
  <h4>Poin bahasan</h4><p>Catatan CCW+ dan tanda titik merah terminal (+) pada RS-540RH/SH [S1]; tujuan menggeser sudut sikat berlawanan arah putar agar mendekati MNA berbeban [S3]; konsekuensi rpm lebih tinggi dan percikan minimal di arah utama namun performa turun drastis di arah sebaliknya [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut geser komutasi θ_s (°): sudut fisik pergeseran sumbu sikat dari garis netral geometris (GNA) pada arah berlawanan putaran nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada arah benar (CCW+), timing advance sedikit mengurangi E_b efektif sehingga n_0 naik dan percikan komutasi di beban puncak turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor RS-540SH-6527 bertanda CCW+ [S1] dirancang berputar CCW bila kutub positif terhubung ke terminal bertanda merah. Bila polaritas dibalik untuk putaran CW pada beban berat, sudut sikat efektif menjadi mundur ganda (2·θ_s menjauhi MNA berbeban), sehingga arus naik, efisiensi jatuh, dan percikan membesar. Latihan: Jelaskan jenis motor timing (neutral vs shifted) yang paling tepat untuk mobil RC maju–mundur setara.</p>
  <h4>Batas Cakupan</h4><p>Sudut timing spesifik bergantung varian katalog dan tidak boleh diubah secara paksa tanpa alat ukur.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A. Berdampak pada aplikasi kipas/pompa searah (Bab 14–15) vs mainan bolak-balik (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor CCW+ untuk putaran CW terus-menerus lalu heran sikat cepat habis dan bodi cepat panas.</p>
  </details>
  <details>
  <summary><h3>C. Sumber Percikan (Sparking) pada Komutator dan Tegangan Reaktansi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme induksi L·(dI/dt) pada kumparan yang mengalami pembalikan arus cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan reaktansi komutasi dan memahami mengapa percikan memburuk pada kecepatan serta arus tinggi.</p>
  <h4>Poin bahasan</h4><p>Tegangan reaktansi e_r = L_c · (ΔI / t_c) selama pembalikan arus dari +I_c ke −I_c [S3]; tambahan pemicu percikan berupa getaran poros, kotoran minyak, dan keausan sikat [S5]; efek pelepasan oksidasi tembaga akibat busur api [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_c (H): induktansi efektif satu kumparan jangkar yang sedang melewati segmen sikat; ΔI = 2 · (I_a / 2) = I_a (A) untuk belitan dua jalur paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_r = L_c · (I_a / t_c) (V), dengan t_c waktu komutasi dari Subbab 3C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kumparan jangkar memiliki L_c = 12 μH, arus total I_a = 8,0 A, dan waktu komutasi t_c = 0,40 ms. Tegangan reaktansi sesaat e_r = 12×10⁻⁶ × 8,0 / 0,40×10⁻³ = 0,24 V (belum cukup memicu busur panjang sendiri, tetapi jika I_a melonjak 40 A saat stall, e_r naik menjadi 1,20 V ditambah distorsi MNA sehingga muncul percikan terang). Latihan: Hitung e_r bila kecepatan berlipat dua (t_c menjadi 0,20 ms) pada I_a = 12,0 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan plasma busur api mikro-detik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C dan 9A. Menghubungkan langsung ke emisi EMI/RFI pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan percikan biru terang di lubang ventilasi RS-540 dan terus menaikkan beban hingga komutator menghitam.</p>
  </details>
  <details>
  <summary><h3>D. Emisi Derau Elektromagnetik (EMI/RFI) dari Komutasi</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan percikan sikat dengan spektrum derau pita lebar yang mengganggu radio dan mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa percikan sikat menjadi sumber gangguan utama pada mobil RC dan rangkaian sensor di dekat motor.</p>
  <h4>Poin bahasan</h4><p>Radiasi pita lebar dari lonjakan dI/dt saat sikat membuka segmen [S5]; kopling konduktif lewat kabel suplai dan kopling radiatif ke antena [S4]; pentingnya pemasangan kapasitor keramik langsung di terminal casing [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>EMI (Electromagnetic Interference): gangguan sinyal listrik tak diinginkan; RFI (Radio Frequency Interference): komponen EMI pada pita frekuensi radio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kandungan frekuensi tinggi kira-kira signifikan hingga f_maks ≈ 1 / (π · t_rise); waktu naik busur t_rise = 50 ns menghasilkan harmonisa hingga ~6,4 MHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor mainan RS-380 tanpa kapasitor peredam menimbulkan percikan ber-t_rise ≈ 40 ns sehingga membangkitkan gangguan di atas 8 MHz yang mengacak sinyal penerima RC dan menyebabkan reset pada papan kontrol 5 V. Latihan: Hitung batas frekuensi signifikan f_maks untuk transien lonjakan t_rise = 20 ns.</p>
  <h4>Batas Cakupan</h4><p>Teknik komponen peredam (kapasitor 3-titik, ferit bead, varistor) dibahas rinci pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9C. Menjadi jembatan ke Bab 12 (proteksi dan suppression EMI/RFI).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kapasitor peredam sejauh 15 cm dari terminal motor sehingga kawat penghubung justru bertindak sebagai antena.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Visual dan Pencegahan Kerusakan Komutator</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria warna patina normal coklat keemasan versus tanda keausan/overheating berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lapisan oksida pelindung yang sehat dari bekas terbakar, pitting, dan goresan alur dalam.</p>
  <h4>Poin bahasan</h4><p>Warna coklat merata tipis sebagai indikator film pelumas karbon–oksida sehat [S5]; gejala bekas hitam gosong, alur kasar, atau batang komutator terangkat (high bar) [S4]; larangan melumasi permukaan komutator dengan oli biasa [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Patina (film komutator): lapisan mikroskopis karbon-oksida yang menurunkan gesekan dan menstabilkan hambatan kontak sikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi rutin: ukur resistansi antar-segmen bersebelahan dan periksa keseragaman warna; deviasi resistansi &gt; 15% menandakan sambungan kawat ke riser melemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengukuran motor RS-540 bekas pompa yang tersendat, pembacaan resistansi antar-terminal pada tiga sudut rotor memberikan 0,34 Ω, 0,35 Ω, dan 1,42 Ω — lonjakan keempat kali lipat menunjukkan salah satu kumparan jangkar terputus atau segmen riser retak. Latihan: Tentukan tiga tanda visual yang membedakan motor baru normal dari motor bekas over-current.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pemeliharaan mekanis menyeluruh diselesaikan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka topik catu daya di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan pelumas oli penetrasi ke komutator sehingga serbuk karbon berubah menjadi pasta konduktif yang menghancurkan isolasi celah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Catu Daya Baterai, Adaptor DC, dan Jatuh Tegangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan sumber daya listrik (baterai primer, isi ulang, dan adaptor DC switching) serta pengaruh resistansi internal dan kabel terhadap kinerja PMDC.</p>
  <details>
  <summary><h3>A. Perbandingan Kimia Baterai: Alkalin, NiMH, dan Li-Ion</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tegangan nominal, resistansi internal, dan batas arus pengosongan untuk mainan dan kipas portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis baterai yang mampu menyuplai arus beban dan lonjakan starting tanpa jatuh tegangan ekstrem.</p>
  <h4>Poin bahasan</h4><p>Baterai alkalin ber-R_int tinggi cepat drop pada arus &gt; 1 A [S5]; keunggulan NiMH ber-R_int rendah untuk mainan RS-380/540 [S1]; kepadatan energi tinggi Li-ion dan kebutuhan mutlak modul BMS proteksi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>C-rate (1/h): laju arus pengosongan relatif terhadap kapasitas nominal (baterai 2.000 mAh pada 5C menyuplai 10 A).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_pack = N_seri · R_sel + R_konektor (Ω); P_rugi_pack = I² · R_pack (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket 6 sel NiMH AA 2.000 mAh (1,2 V, R_sel = 0,03 Ω) memiliki V_oc = 7,2 V dan R_pack ≈ 0,18 Ω. Pada arus beban 6,0 A, tegangan terminal turun menjadi 7,2 − 6,0 × 0,18 = 6,12 V dan panas internal baterai = 6,0² × 0,18 = 6,48 W. Latihan: Bandingkan tegangan terminal jika diganti 5 sel alkalin (1,5 V, R_sel = 0,25 Ω) pada beban yang sama 6,0 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian charger baterai maupun algoritma balancing sel Li-ion.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B. Digunakan pada analisis durasi operasi mobil RC Bab 13 dan kipas portabel Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai baterai AA alkalin biasa untuk menggerakkan RS-540 lalu heran motor hanya bergetar dan cepat panas.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Kapasitas Baterai dan Waktu Operasi (Runtime)</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan lama nyala motor dengan memperhitungkan faktor penurunan kapasitas pada arus tinggi (efek Peukert).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung runtime baterai secara realistis dengan memasukkan margin efisiensi dan cadangan cutoff tegangan.</p>
  <h4>Poin bahasan</h4><p>Hubungan runtime dasar t = C / I [S5]; pengurangan kapasitas efektif pada arus pengosongan besar (derating 0,7–0,85) [S2]; perhitungan daya rata-rata untuk beban siklik mainan dan pompa [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas nominal C (Ah atau mAh); Depth of Discharge (DoD, %): persentase kapasitas yang aman digunakan sebelum cutoff.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_operasional = (C · DoD · η_kap) / I_rata (jam), dengan η_kap faktor efisiensi arus tinggi (≈0,80–0,90).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kipas mini dengan baterai Li-ion 3.000 mAh (3,0 Ah) menarik arus rata-rata 1,2 A dengan DoD aman 85% dan η_kap = 0,90. Estimasi waktu operasi t = (3,0 × 0,85 × 0,90) / 1,2 = 1,91 jam (115 menit). Latihan: Hitung estimasi runtime mobil RC berkapasitas 2.200 mAh yang menarik arus rata-rata 5,5 A (DoD = 80%, η_kap = 0,82).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup variasi suhu ambien dingin di bawah 0 °C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A. Terhubung dengan Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Membagi kapasitas label baterai dengan arus tanpa beban saja untuk mengiklankan runtime produk.</p>
  </details>
  <details>
  <summary><h3>C. Adaptor DC Switching dan Efek Hiccup Protection</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa adaptor SMPS berating pas-pasan sering mematikan daya (trip/hiccup) saat motor baru dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rating arus kontinu dan strategi soft-start atau kapasitor bank agar adaptor tidak masuk mode proteksi.</p>
  <h4>Poin bahasan</h4><p>Cara kerja proteksi arus lebih (OCP) mode hiccup pada adaptor DC murah [S5]; kebutuhan memilih rating adaptor ≥ 1,5× arus kerja normal atau memakai soft-start PWM [S2]; perbedaan adaptor trafo besi linear vs SMPS [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>OCP (Over-Current Protection) mode hiccup: kondisi adaptor memutus tegangan keluar berulang kali saat arus melebihi ambang puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_drop,cap ≈ (I_pk · Δt) / C_bulk; ukuran kapasitor penahan transien singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa mini 12 V menarik arus tunak 1,8 A namun arus start sesaat 6,0 A selama 30 ms. Adaptor SMPS 12 V / 2 A langsung trip saat start; bila memakai adaptor 12 V / 3 A pun tetap berisiko trip kecuali ditambahkan soft-start PWM atau dipilih rating arus puncak memadai. Latihan: Tentukan ukuran kapasitor minimum untuk menahan ΔV ≤ 1,0 V saat pulsa arus ekstra 2,0 A selama 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan topologi SMPS flyback internal adaptor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A dan 6D. Kritis untuk aplikasi pompa air mini (Bab 14) dan kipas meja adaptor (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Membeli adaptor 12 V 2 A untuk beban pompa 12 V 1,8 A tanpa memeriksa perilaku arus start 6 A.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Penampang Kabel (AWG) dan Jatuh Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang dan ukuran kawat tembaga agar jatuh tegangan kabel tidak membuang daya dan tidak memanaskan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih ukuran AWG kabel untuk instalasi motor RS-380 dan RS-540 dengan target jatuh tegangan &lt; 3–5%.</p>
  <h4>Poin bahasan</h4><p>Resistansi per meter kawat tembaga standar AWG [S3]; kenaikan panjang jalur total bolak-balik (2 × L) [S4]; penurunan performa torsi motor jika kabel terlalu panjang dan tipis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan dua arah ΔV_k = 2 · L · r_m · I (V), dengan L jarak satu arah (m) dan r_m resistansi per meter (Ω/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>AWG 22 ≈ 0,053 Ω/m; AWG 18 ≈ 0,021 Ω/m; AWG 16 ≈ 0,013 Ω/m; AWG 14 ≈ 0,0083 Ω/m (tembaga 20 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel AWG 22 sepanjang L = 1,5 m menghubungkan baterai 6,0 V ke motor RS-540 yang menarik 6,45 A. ΔV_k = 2 × 1,5 × 0,053 × 6,45 = 1,03 V (hilang 17,1% tegangan!). Bila diganti AWG 16, ΔV_k turun menjadi 2 × 1,5 × 0,013 × 6,45 = 0,25 V (4,2%). Latihan: Hitung persentase jatuh tegangan untuk motor 12 V, 5,93 A menggunakan kabel AWG 18 sepanjang 2,0 m.</p>
  <h4>Batas Cakupan</h4><p>Nilai r_m diasumsikan pada suhu tembaga 20 °C; tambahkan koreksi suhu bila kabel di ruang tertutup panas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D. Dipakai langsung pada perakitan Bab 17 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung panjang satu kabel positif dan melupakan jalur kembali negatif saat menghitung jatuh tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Konektor Arus Tinggi dan Kerusakan Akibat Resistansi Kontak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan konektor pin header, barel DC, JST, XT30, dan XT60 pada arus kontinu serta lonjakan start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konektor yang tidak meleleh atau mengoksidasi pada jalur catu daya RS-540.</p>
  <h4>Poin bahasan</h4><p>Resistansi kontak konektor murah (20–50 mΩ) vs konektor RC XT30/XT60 (≈0,5–2 mΩ) [S5]; panas lokal P = I²·R_kontak di terminal tipis [S3]; bahaya sambungan jepit buaya dan soket baterai pegas longgar [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_kontak = I² · R_kontak (W); disipasi terkonsentrasi pada titik kontak beberapa milimeter persegi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada I = 15 A, konektor R_k = 0,020 Ω membuang panas 15² × 0,020 = 4,5 W (cukup untuk melelehkan plastik ABS), sedangkan XT60 (0,001 Ω) hanya 0,225 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mobil RC dengan RS-540SH-6527 arus beban rata-rata 9,5 A dan lonjakan start 35 A, pemakaian jack barel DC tipis ber-R_k = 0,040 Ω menimbulkan drop 0,38 V saat jalan dan panas lokal sesaat 49 W saat start. Mengganti ke XT60 menurunkan panas puncak 40 kali lipat. Latihan: Hitung rugi daya kontak pada konektor 15 mΩ saat dilewati arus 6,0 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konektor tegangan tinggi otomotif bersekat HV.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mempersiapkan pembahasan driver di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyolder kabel besar namun tetap menyambungkannya lewat soket klip baterai 9 V atau breadboard.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengendalian Arah dan Kecepatan PWM untuk PMDC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode pengaturan kecepatan dan pembalikan arah motor PMDC menggunakan sakelar, transistor MOSFET, jembatan-H (H-bridge), dan modulasi lebar pulsa (PWM).</p>
  <details>
  <summary><h3>A. Mengapa Mengatur Kecepatan dengan Resistor Seri Tidak Efisien</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi daya metode resistor seri/potensiometer terhadap kendali switching PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kuantitatif besar panas terbuang pada kontrol linier versus PWM di kecepatan setengah.</p>
  <h4>Poin bahasan</h4><p>Rugi panas I²·R_seri dan memburuknya regulasi kecepatan saat beban berubah [S3]; efisiensi tinggi pengendalian PWM melalui sakelar MOSFET jenuh [S5]; bahaya potensiometer biasa terbakar jika dipasang seri dengan motor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi kendali resistor η_res ≈ V_motor / V_sumber (mengabaikan rugi internal motor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pembagian tegangan 50% (V_s = 12 V, V_m = 6 V, I = 2,0 A): P_res = (12 − 6) × 2,0 = 12,0 W panas terbuang sia-sia di resistor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menurunkan tegangan RS-380-12V pada arus 2,5 A menjadi 6,0 V dengan resistor seri, dibutuhkan R = 6,0 / 2,5 = 2,4 Ω berdaya minimal 20–25 W agar tidak terbakar, sedangkan MOSFET PWM ber-R_DS(on) = 0,02 Ω hanya membuang 2,5² × 0,02 × 0,5 = 0,0625 W. Latihan: Hitung daya panas terbuang di resistor bila V_s = 9,0 V diturunkan ke 3,0 V pada arus 1,5 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulator linier LM317 ber-heatsink karena prinsip disipasi panasnya serupa resistor seri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B dan 7A. Mengarah langsung ke prinsip PWM Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menyambung potensiometer kecil 0,5 W secara seri dengan motor kipas 12 V sehingga langsung berasap.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip PWM, Duty Cycle, dan Pemilihan Frekuensi Switching</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara duty cycle D, tegangan rata-rata motor, riak arus, dan kebisingan akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih frekuensi PWM optimal yang meminimalkan riak arus jangkar dan menghilangkan suara dengung audible.</p>
  <h4>Poin bahasan</h4><p>Tegangan efektif rata-rata V_avg = D · V_s [S5]; pengaruh induktansi jangkar L_a dalam meratakan arus jika T_pwm &lt;&lt; τ_e [S3]; rentang akustik manusia 20 Hz–20 kHz yang mendasari pilihan f_pwm ≥ 20 kHz untuk kipas senyap [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle D = t_on / T_pwm; riak arus puncak-ke-puncak ΔI_pp (A) pada beban induktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔI_pp ≈ [V_s · D · (1 − D)] / (f_pwm · L_a); maksimum saat D = 0,50 yaitu ΔI_pp,maks = V_s / (4 · f_pwm · L_a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan L_a = 0,25 mH disuplai PWM 12 V pada D = 0,50. Jika f_pwm = 1 kHz, ΔI_pp = 12 / (4 × 1.000 × 0,00025) = 12,0 A (riak ekstrem &amp; berdengung keras!). Jika dinaikkan ke f_pwm = 20 kHz, ΔI_pp turun 20 kali menjadi 0,60 A dan senyap bagi telinga manusia. Latihan: Hitung ΔI_pp pada D = 0,50 bila V_s = 6,0 V, L_a = 0,18 mH, dan f_pwm = 25 kHz.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan jatuh tegangan R_DS(on) dan waktu mati (dead-time) driver.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4E (konstanta waktu τ_e). Penting untuk aplikasi kipas senyap Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi PWM bawaan mikrokontroler 490 Hz–980 Hz untuk kipas meja sehingga menimbulkan suara berdengung nyaring.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Satu Arah dengan MOSFET Low-Side</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian driver paling sederhana untuk pompa mini dan kipas searah menggunakan MOSFET N-channel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih MOSFET logic-level dengan R_DS(on) rendah dan menghitung rugi konduksi serta switching.</p>
  <h4>Poin bahasan</h4><p>Keunggulan logic-level MOSFET saat digerakkan sinyal 3,3 V atau 5 V [S5]; fungsi resistor gate (10–100 Ω) dan pull-down gate (10 kΩ) agar motor tidak liar saat boot [S5]; kewajiban dioda flyback paralel motor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>R_DS(on) (mΩ): resistansi kanal drain–source saat jenuh penuh; V_GS(th) vs V_GS(drive).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_konduksi = D · I_load² · R_DS(on) (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah MOSFET IRLZ44N (R_DS(on) ≈ 25 mΩ pada V_GS = 5 V) mengendalikan RS-540 pada D = 0,80 dan arus 6,45 A. Rugi konduksi P_cond = 0,80 × 6,45² × 0,025 = 0,83 W (cukup hangat tapi aman tanpa heatsink besar). Latihan: Bandingkan P_cond jika memakai MOSFET biasa ber-R_DS(on) = 0,12 Ω pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi searah (kipas/pompa); pembalikan arah menggunakan H-bridge di Subbab 11D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11B. Terhubung langsung dengan dioda flyback di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai MOSFET standar non-logic-level dari pin 3,3 V mikrokontroler sehingga MOSFET beroperasi di daerah linier dan cepat terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan-H (H-Bridge) untuk Arah Maju, Mundur, dan Rem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan topologi 4 sakelar untuk membalik polaritas tegangan dan melakukan pengereman dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri empat mode kerja H-bridge (maju, mundur, coasting, dynamic braking) dan mencegah shoot-through.</p>
  <h4>Poin bahasan</h4><p>Aliran arus diagonal (Q1+Q4 maju, Q2+Q3 mundur) [S5]; perbedaan coasting (sakelar buka semua) vs pengereman dinamis (terminal motor dihubung-singkat via dua MOSFET bawah) [S3]; bahaya hubung singkat sumber (shoot-through) tanpa dead-time [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dead-time (ns–μs): jeda mati wajib antara mematikan satu sakelar lengan atas dan menyalakan sakelar lengan bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pengereman dinamis dari kecepatan ω: I_rem = −(K_e · ω) / (R_a + 2 · R_DS(on)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver H-bridge klasik L298N memiliki jatuh tegangan total ~2,0–2,5 V pada arus 1,5 A sehingga membuang panas ~3,5 W hanya untuk motor kecil 6 V. Sebaliknya, H-bridge MOSFET terintegrasi (seperti DRV8871 atau TB6612FNG) memiliki R_DS(on) total ≈ 0,5 Ω sehingga hanya membuang 1,125 W. Latihan: Hitung daya jatuh tegangan yang hilang jika L298N (V_drop = 2,4 V) dipakai pada arus 2,0 A dengan suplai 6,0 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema bootstrap driver tegangan tinggi > 60 V.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11C. Menjadi dasar penggerak maju–mundur mainan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirim perintah balik arah penuh (maju→mundur) seketika tanpa jeda pengereman sehingga arus melampaui dua kali arus stall (V_t + E_b).</p>
  </details>
  <details>
  <summary><h3>E. Pengereman Dinamis versus Coasting dan Efek Pembalikan Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan arus saat polaritas tegangan dibalik ketika motor masih berputar kencang (plugging).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus puncak plugging dan menetapkan jeda perlambatan aman sebelum mengubah arah.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan tegangan suplai dan GGL balik saat plugging: V_ef = V_t + E_b ≈ 2·V_t [S3]; keuntungan pengereman dinamis untuk berhenti terkendali pada mainan robot/RC [S5]; konversi energi kinetik menjadi panas di jangkar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Plugging: pembalikan polaritas sumber secara tiba-tiba saat rotor masih berputar cepat ke arah berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_plug = (V_t + E_b) / R_a ≈ 2 · I_s (jika E_b ≈ V_t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540SH-5045 (12,0 V, R_a = 0,3243 Ω) sedang berputar bebas (E_b = 11,7 V). Jika arah dibalik mendadak, arus plugging sesaat mencapai (12,0 + 11,7) / 0,3243 = 73,1 A (hampir dua kali arus stall 37,0 A!). Latihan: Hitung arus pengereman dinamis jika terminalnya cukup dihubung-singkat via R_DS(on) total 0,06 Ω.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek regenerasi ke baterai yang tidak dilengkapi penyerap tegangan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan terhubung ke proteksi tegangan balik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus paling besar yang mungkin dialami H-bridge selalu sama dengan arus stall katalog.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Proteksi Arus Lebih, Flyback, dan Suppression EMI/RFI</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komponen perlindungan kelistrikan dan peredaman derau wajib agar rangkaian penggerak PMDC awet, aman dari kebakaran, dan bebas gangguan sinyal.</p>
  <details>
  <summary><h3>A. Dioda Flyback (Freewheeling) dan Penekanan Lonjakan Induktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur pelepasan energi induktansi jangkar saat sakelar dimatikan untuk melindungi MOSFET.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah pemasangan, rating tegangan balik, dan arus puncak dioda flyback.</p>
  <h4>Poin bahasan</h4><p>Persamaan v = L_a·(dI/dt) menghasilkan lonjakan puluhan hingga ratusan volt saat arus diputus mendadak [S3]; arah pemasangan katoda ke (+) dan anoda ke node drain MOSFET [S5]; keunggulan dioda Schottky cepat dibanding dioda penyearah lambat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi magnetik tersimpan E_L = ½ · L_a · I² (J); tegangan balik puncak V_RRM (V) dan arus maju pulsa I_FSM (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rating minimum: V_RRM ≥ 2 · V_s (atau lebih besar untuk margin) dan I_F(avg) ≥ I_beban · (1 − D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan L_a = 0,25 mH sedang mengalirkan arus 6,0 A; saat MOSFET mematikan arus dalam 500 ns, tegangan induktif tanpa dioda dapat melonjak hingga L·ΔI/Δt = 0,00025 × 6,0 / 5×10⁻⁷ = 3.000 V (merusak MOSFET 55 V seketika!). Pemasangan dioda Schottky SS54 (40 V, 5 A) membatasi tegangan puncak di V_s + 0,55 V. Latihan: Hitung energi induktif yang harus didisipasi setiap siklus pada L_a = 0,30 mH dan I = 8,0 A.</p>
  <h4>Batas Cakupan</h4><p>Untuk H-bridge bolak-balik, fungsi flyback ditangani oleh empat dioda tubuh (body diode) atau dioda eksternal di tiap lengan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Wajib hadir di setiap desain pompa/kipas searah.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda flyback terbalik (langsung hubung singkat) atau lupa memasangnya pada rangkaian PWM satu arah.</p>
  </details>
  <details>
  <summary><h3>B. Sekering (Fuse) versus Polyfuse (PTC) untuk Proteksi Stall</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan putus dan kemudahan reset antara sekering kaca/blade dan PTC resettable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai arus tahan (hold current) dan arus trip yang melindungi kabel serta motor tanpa trip palsu saat starting.</p>
  <h4>Poin bahasan</h4><p>Waktu leleh kurva I²t sekering tipe lambat (slow-blow) agar tahan arus start singkat [S5]; keunggulan PTC resettable pada produk mainan anak agar aman dipakai ulang [S5]; penurunan ambang hold current PTC pada suhu ruang tinggi [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_hold (A): arus maksimum yang tidak memicu trip; I_trip (A): arus minimum yang menjamin PTC berpindah ke resistansi tinggi (umumnya ≈ 2 × I_hold).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan awal pemilihan PTC: I_hold ≥ I_kerja_maks / k_suhu (k_suhu ≈ 0,80 pada suhu ambien 45 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa air mini beroperasi kontinu pada 2,2 A di kotak luar ruangan bersuhu 45 °C. Dengan k_suhu = 0,80, pilih PTC dengan I_hold ≥ 2,2 / 0,80 = 2,75 A (ambil standar 3,0 A; I_trip ≈ 6,0 A). Saat pompa macet menarik 9 A, PTC memutus dalam beberapa detik dan reset sendiri setelah dingin. Latihan: Hitung I_hold PTC untuk kipas berarus kontinu 1,4 A di suhu ambien 50 °C (k_suhu = 0,75).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proteksi arus puncak elektronik cepat (mikrodetik) pada MOSFET.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C (risiko stall adiabatik). Dipakai pada desain mainan Bab 13 dan pompa Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekering fast-blow bernilai pas sama dengan arus beban kontinu sehingga langsung putus saat motor pertama kali start.</p>
  </details>
  <details>
  <summary><h3>C. Filter Kapasitor 3-Titik dan Ferit Bead untuk Peredaman EMI</h3></summary>
  <p><strong>Catatan:</strong> Merancang jaringan kapasitor keramik standar langsung di bodi motor untuk meredam percikan sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menyolder kapasitor tiga titik (terminal–terminal dan terminal–casing) dengan kaki sependek mungkin.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi standar tiga kapasitor keramik 10–100 nF (103/104) pada bodi RS-380 dan RS-540 [S1]; kapasitor terminal-ke-terminal menekan derau diferensial sedangkan dua kapasitor ke casing menekan derau mode umum [S5]; penambahan induktor seri kecil atau ferit bead pada aplikasi audio/RF sensitif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Derau mode diferensial: gangguan antara kabel (+) dan (−); derau mode umum: gangguan simetris antara kabel motor terhadap ground/casing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Impedansi kapasitor Z_C = 1 / (2π·f·C); pada f = 10 MHz, C = 100 nF ideal memiliki |Z_C| = 0,16 Ω (jalur pintas derau efektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah mainan RC RS-540 memasang 1× kapasitor 100 nF antar terminal dan 2× kapasitor 47 nF dari masing-masing terminal ke casing baja motor (total 3 kapasitor). Impedansi 47 nF pada 20 MHz ≈ 0,17 Ω, memangkas pancaran RF dari percikan sikat ke kabel baterai. Latihan: Hitung |Z_C| ideal dari kapasitor 10 nF pada frekuensi 5 MHz.</p>
  <h4>Batas Cakupan</h4><p>Jangan memakai kapasitor elektrolit bertegangan rendah yang terlalu besar tepat di terminal motor H-bridge PWM karena memperbesar arus pengisian pulsa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9D. Sangat krusial untuk mainan RC (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor 100 μF di terminal motor PWM sehingga tiap tepi naik PWM memicu lonjakan arus hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Polaritas Terbalik dan Tegangan Transien (TVS)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi rangkaian elektronik kendali dan driver dari kesalahan pemasangan baterai atau lonjakan tegangan baterai lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih proteksi polaritas terbalik dengan rugi tegangan minimal (dioda Schottky vs P-MOSFET).</p>
  <h4>Poin bahasan</h4><p>Penggunaan dioda seri Schottky pada daya kecil vs MOSFET P-channel untuk arus besar RS-540 [S5]; penekanan transien induktif kabel panjang dengan dioda TVS [S4]; pentingnya proteksi polaritas terbalik pada kompartemen baterai mainan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dioda TVS (Transient Voltage Suppressor): komponen penjerat tegangan lebih berkecepatan nanodetik; V_RWM tegangan kerja puncak normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi daya dioda seri: P_d = V_f · I; rugi daya P-MOSFET seri: P_m = I² · R_DS(on).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kipas 6 V / 1,5 A, dioda Schottky SS34 (V_f = 0,5 V) membuang 0,75 W dan memotong tegangan 8,3%. Pada mainan 7,2 V / 10 A, dioda seri akan membuang 5,0 W panas! Menggantinya dengan P-MOSFET ber-R_DS(on) = 0,012 Ω hanya membuang 10² × 0,012 = 1,2 W. Latihan: Hitung perbandingan rugi daya dioda V_f = 0,6 V vs P-MOSFET 0,020 Ω pada arus 5,0 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi surja petir eksternal bangunan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10. Terhubung ke pengujian keandalan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor PMDC sendiri akan rusak bila polaritas dibalik; yang rentan rusak permanen adalah elektronika pengendali, bukan motor netral.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Termistor PTC/NTC dan Pemutus Termal Bimetal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sensor suhu bodi motor untuk membatasi arus atau memutus suplai sebelum isolasi belitan terdegradasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan penempatan termal yang benar bagi pemutus bimetal atau sensor NTC pada casing RS-540.</p>
  <h4>Poin bahasan</h4><p>Mekanisme sakelar termal bimetal klik otomatis di luar/dalam endbell motor kipas dan pompa [S5]; pembacaan kurva resistansi NTC oleh mikrokontroler untuk menurunkan PWM (thermal foldback) [S2]; perbedaan suhu casing vs suhu belitan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal foldback: pengurangan duty cycle PWM secara otomatis ketika suhu mendekati ambang batas guna mempertahankan operasi tanpa mati mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang suhu casing = T_belitan,maks − P_loss · R_th1 (°C); biasanya dipasang 15–25 °C lebih rendah dari batas kelas isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk motor pompa dengan isolasi Kelas B (130 °C), P_loss = 6 W, dan R_th1 = 3,5 °C/W, beda suhu lilitan–casing ≈ 21 °C. Dengan margin keamanan 14 °C, sakelar termal bimetal pada casing disetel memutus pada 130 − 21 − 14 = 95 °C. Latihan: Tentukan suhu cut-off casing untuk motor Kelas A (105 °C), P_loss = 4 W, R_th1 = 4,0 °C/W, dan margin 10 °C.</p>
  <h4>Batas Cakupan</h4><p>Thermal foldback membutuhkan mikrokontroler yang memonitor NTC terus-menerus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 (proteksi) dan membuka tiga bab aplikasi utama (Bab 13–15).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan sensor suhu pada casing dengan celah udara tanpa pasta/perekat termal sehingga respons terlambat drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Mainan Elektrik dan Mobil RC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh teori PMDC ke dalam desain penggerak mainan elektrik, mobil RC skala 1/10–1/18, pemilihan girboks, dan manajemen baterai.</p>
  <details>
  <summary><h3>A. Profil Beban Mainan Elektrik: Percepatan, Tanjakan, dan Gesek</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya dorong roda dan torsi poros dari massa mainan, sudut kemiringan, dan percepatan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi kebutuhan kecepatan maksimum serta kemampuan menanjak mainan ke spesifikasi torsi–kecepatan motor.</p>
  <h4>Poin bahasan</h4><p>Komposisi beban traksi: gesek gulir (rolling resistance), tanjakan (mg·sinθ), dan percepatan (m·a) [S5]; beban kejut akibat tabrakan atau roda tertahan rumput [S1]; sifat beban siklik intermiten mainan (S3) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio transmisi total i_g = ω_motor / ω_roda; gaya traksi total F_t = m·(g·sinθ + C_rr·g·cosθ + a) (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_roda = F_t · r_roda (N·m); T_motor = T_roda / (i_g · η_g) (N·m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mobil mainan bermassa m = 1,8 kg dengan jari-jari roda r = 0,032 m berakselerasi a = 1,5 m/s² di jalan datar (C_rr = 0,04, g = 9,81 m/s²). F_t = 1,8 × (0,04×9,81 + 1,5) = 3,41 N; T_roda = 3,41 × 0,032 = 0,109 N·m (109 mN·m). Dengan i_g = 8 dan η_g = 0,80, T_motor = 109 / (8 × 0,80) = 17,0 mN·m. Latihan: Hitung T_motor tambahan saat mobil menanjak sudut 15° dengan kecepatan konstan (a = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aerodinamika bodi RC kecepatan tinggi (>60 km/jam).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1, 5, dan 8. Diterapkan pada pemilihan rasio gigi Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Merancang mobil mainan hanya berdasarkan kecepatan di udara bebas tanpa memperhitungkan berat bodi dan gesek ban di karpet/rumput.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Motor RS-380/540 dan Rasio Girboks (Pinion–Spur)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan rasio gigi antara kecepatan puncak (top speed) dan suhu kerja motor pada mobil RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan arus dan kecepatan maksimum saat jumlah gigi pinion diubah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan standar RS-540 pada RC skala 1/10 dan RS-380 pada skala 1/16–1/18 [S1]; trade-off overgearing (kecepatan tinggi tapi cepat panas) vs undergearing (torsi melimpah tapi pelan) [S5]; rumus rasio girboks total FDR [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>FDR (Final Drive Ratio): hasil kali rasio internal diferensial terhadap rasio spur/pinion (z_spur / z_pinion).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_max = (n_motor / FDR) · (2π · r_roda) / 60 (m/s); T_motor ∝ 1 / FDR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mobil RC memakai spur 70T, rasio internal 2,6, roda r = 0,032 m, dan motor RS-540SH-6527 (9,6 V) berputar di 19.500 rpm. Dengan pinion 20T, FDR = 2,6 × (70/20) = 9,10 sehingga v_max = (19.500/9,10) × (2π×0,032)/60 = 7,18 m/s (25,8 km/jam). Latihan: Hitung FDR dan v_max baru bila pinion diganti 25T (anggap beban menaikkan arus dan menurunkan n_motor menjadi 18.000 rpm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada girboks roda gigi lurus/heliks standar RC tanpa diferensial slip terbatas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A dan Bab 8D. Menjadi input termal Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar gigi pinion terus-menerus untuk mengejar kecepatan puncak hingga motor RS-540 overheat dalam 3 menit.</p>
  </details>
  <details>
  <summary><h3>C. ESC Brushed, Manajemen Baterai, dan Proteksi Cut-Off</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan Electronic Speed Controller (ESC) brushed dengan proteksi tegangan rendah untuk baterai mainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan spesifikasi arus ESC kontinu/puncak dan ambang Low-Voltage Cutoff (LVC) yang aman.</p>
  <h4>Poin bahasan</h4><p>Kriteria rating arus ESC brushed dibanding arus stall motor [S5]; integrasi BEC 5 V untuk servo kemudi dan penerima radio [S5]; fungsi LVC mencegah sel LiPo rusak di bawah 3,0–3,2 V/sel [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>BEC (Battery Eliminator Circuit): regulator tegangan di dalam ESC yang menurunkan tegangan baterai utama menjadi 5 V–6 V untuk elektronik kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>LVC_LiPo_2S = 2 × 3,2 = 6,4 V; LVC_LiPo_3S = 3 × 3,2 = 9,6 V (diukur saat beban rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540RH-6530 (6,0 V) memiliki arus efisiensi maks 6,45 A dan stall 32,0 A [S1]. Dipilih ESC brushed kontinu 30 A / puncak 60 A agar tahan lonjakan start berulang serta manuver maju–mundur. Bila memakai baterai LiPo 2S (7,4 V nominal), LVC wajib aktif di 6,4 V. Latihan: Tentukan LVC dan rating arus minimum ESC untuk RS-540SH-5045 pada baterai LiPo 3S.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan protokol sinyal radio RC 2,4 GHz berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10 dan 11D. Terhubung dengan Bab 12 (EMI dan PTC).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan mainan RC bertenaga LiPo dengan mode ESC NiMH karena lupa mengaktifkan LVC sehingga baterai rusak permanen.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Mainan Arah Ganda dan Keamanan Anak</h3></summary>
  <p><strong>Catatan:</strong> Menilai batas suhu permukaan sentuh, ketahanan terhadap stall roda, dan desain kompartemen baterai mainan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang fitur keselamatan mekanis dan elektrik agar mainan aman bagi anak-anak.</p>
  <h4>Poin bahasan</h4><p>Bahaya motor terjebak saat mainan menabrak tembok atau roda terlilit rambut/benang [S6]; pemakaian kopling selip (slipper clutch) atau PTC resettable [S5]; pemilihan motor neutral-timed untuk keseimbangan maju–mundur [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Slipper clutch: kopling gesek pembatas torsi puncak mekanis sebelum menggerus gigi plastik atau membuat rotor stall lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas suhu aman casing logam yang dapat disentuh kulit secara singkat umumnya dijaga di bawah 60–65 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mainan mobil anak 6 V memakai motor RS-380 dengan PTC I_hold = 2,5 A. Saat roda terganjal kursi dan arus melonjak ke 9,0 A, PTC memutus dalam ~4 detik sebelum casing logam mencapai suhu berbahaya. Latihan: Jelaskan mengapa slipper clutch sangat efektif sekaligus menghemat gigi nilon saat ban RC mendarat dari lompatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses sertifikasi regulasi mainan penuh seperti SNI/EN 71/ASTM F963.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9B dan 12B. Melengkapi aspek keselamatan aplikasi mainan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan motor shifted CCW+ pada mobil mainan dua arah sehingga mundur jauh lebih lemah dan berpercikan berat.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Optimasi Mobil RC Kelas 540</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh langkah perhitungan dari daya baterai hingga estimasi suhu dan runtime mobil RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun laporan pemilihan motor–baterai–girboks lengkap untuk purwarupa mobil RC kelas RS-540.</p>
  <h4>Poin bahasan</h4><p>Pemilihan RS-540SH-5045 vs RS-540SH-6527 [S1]; estimasi waktu pakai baterai NiMH/LiPo dengan faktor siklus 60% [S5]; evaluasi kenaikan suhu casing pada suhu lingkungan 30 °C [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor beban lintasan: rasio energi rata-rata terhadap energi puncak saat berkendara kombinasi lurus, tikungan, dan rem.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_in,rata = V_nom · I_rata; E_pakai = P_in,rata · t_main (Wh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mobil RC memakai RS-540SH-6527 (9,6 V) dengan arus rata-rata lintasan 7,5 A dan baterai 3.600 mAh (3,6 Ah). Dengan DoD 80% dan η_kap = 0,85, waktu main t = (3,6 × 0,80 × 0,85) / 7,5 = 0,326 jam (19,6 menit). Rugi daya rata-rata motor kira-kira 18 W; dengan bantuan pendingin udara kendaraan aktif (R_th turun menjadi ~2,5 °C/W), ΔT casing ≈ 45 °C (aman di ~75 °C). Latihan: Hitung ulang waktu main bila arus rata-rata diturunkan ke 5,5 A melalui pengurangan ukuran pinion.</p>
  <h4>Batas Cakupan</h4><p>Angka beban lintasan merupakan perkiraan tipikal permukaan aspal rata.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan beralih ke beban fluida cair pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menguji suhu mobil RC dalam keadaan diam di atas meja (tanpa aliran udara) lalu menganggap hasilnya sama dengan kondisi melaju di lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Pompa Air Mini dan Beban Fluida Cair</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik torsi–kecepatan pompa sentrifugal dan diafragma mini, perhitungan head–debit, serta strategi penyekatan air dan keselamatan listrik.</p>
  <details>
  <summary><h3>A. Karakteristik Beban Pompa Sentrifugal versus Diafragma Mini</h3></summary>
  <p><strong>Catatan:</strong> Membedakan profil torsi kuadratis pompa impeller dari torsi berdenyut pompa diafragma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis pompa mini dan mengantisipasi kebutuhan torsi start pada masing-masing tipe.</p>
  <h4>Poin bahasan</h4><p>Hukum afinitas pompa sentrifugal (Q ∝ n, H ∝ n², P ∝ n³) [S5]; torsi start tinggi dan pulsa arus pada pompa diafragma/piston mini [S5]; risiko dry-run (berjalan kering) yang merusak seal mekanis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Debit Q (L/min atau m³/s); Head total H (m): tinggi angkat ekuivalen gabungan elevasi statis dan gesekan pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum afinitas: Q₂/Q₁ = n₂/n₁; H₂/H₁ = (n₂/n₁)²; P₂/P₁ = (n₂/n₁)³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa sentrifugal mini menghasilkan Q₁ = 2,4 L/min dan H₁ = 1,8 m pada 6.000 rpm dengan daya poros 4,5 W. Jika tegangan dinaikkan sehingga putaran menjadi 7.500 rpm (rasio 1,25), maka Q₂ = 2,4 × 1,25 = 3,0 L/min, H₂ = 1,8 × 1,25² = 2,81 m, dan daya poros naik menjadi 4,5 × 1,25³ = 8,79 W. Latihan: Hitung daya poros baru bila putaran diturunkan 20% menjadi 4.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pompa industri bertekanan tinggi (>10 bar).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan 5E. Dasar pemilihan motor Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tegangan pompa 20% hanya menambah beban daya motor 20% (padahal naik 1,2³ = 1,73 kali lipat!).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Daya Hidrolik dan Kebutuhan Motor RS-380/540</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi target debit–head ke daya poros mekanis dan arus motor dengan memasukkan efisiensi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih motor kelas RS-380 atau RS-540 untuk sistem pengairan mini, dispenser, atau pendingin cair.</p>
  <h4>Poin bahasan</h4><p>Rumus daya hidrolik P_hid = ρ·g·Q·H [S5]; efisiensi tipikal pompa impeller plastik mini 20–45% [S5]; verifikasi bahwa beban kontinu pompa berada di bawah rating S1 motor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>ρ = 998 kg/m³ (air 20 °C); g = 9,81 m/s²; efisiensi hidrolik-mekanis pompa η_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_poros = (ρ · g · Q · H) / η_p (W); Q [m³/s] = Q [L/min] / 60.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa dispenser membutuhkan Q = 3,0 L/min (5,0 × 10⁻⁵ m³/s) pada head total H = 2,5 m dengan efisiensi pompa η_p = 0,30. Daya hidrolik P_hid = 998 × 9,81 × 5×10⁻⁵ × 2,5 = 1,22 W; daya poros motor yang diperlukan P_poros = 1,22 / 0,30 = 4,08 W. Motor RS-380-12V (efisiensi maks ~6,7 W) sangat mencukupi. Latihan: Hitung P_poros yang dibutuhkan untuk Q = 8,0 L/min, H = 4,0 m, dan η_p = 0,35.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kehilangan gesek fiting pipa Darcy–Weisbach secara rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14A dan Bab 8C. Terhubung ke kurva kerja pompa Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran motor hanya dari daya hidrolik ideal P_hid tanpa membagi dengan efisiensi pompa kecil yang rendah.</p>
  </details>
  <details>
  <summary><h3>C. Titik Kerja Kurva Pompa, Kavitasi, dan Kondisi Tercekik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan arus motor pompa sentrifugal saat katup keluaran ditutup rapat atau pipa tersumbat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku arus pompa sentrifugal saat shut-off dari bahaya tekanan berlebih pada pompa diafragma.</p>
  <h4>Poin bahasan</h4><p>Penurunan debit menyebabkan torsi dan arus pompa sentrifugal turun (berlawanan dengan anggapan awam) [S5]; bahaya kenaikan arus dan pecahnya selang saat pompa diafragma ditutup [S5]; tanda kavitasi akibat sisi isap terlalu sempit [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Shut-off head: tekanan/head maksimum pompa saat aliran Q = 0; kavitasi: pembentukan gelembung uap akibat tekanan isap turun di bawah tekanan uap air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya hidrolik = 0 saat Q = 0, tetapi air yang berputar di dalam impeller tetap memicu rugi sirkulasi dan memanaskan fluida di dalam rumah pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa sentrifugal mini 12 V menarik 1,6 A saat mengalirkan air penuh 5 L/min; ketika katup keluaran ditutup sesaat (Q = 0), arus justru turun menjadi 0,95 A namun suhu air terperangkap naik perlahan. Sebaliknya, pompa diafragma 12 V yang sama akan melonjakkan arus hingga stall apabila katup ditutup. Latihan: Sebutkan komponen pengaman wajib pada keluaran pompa diafragma bertekanan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi fluida cair viskositas rendah (air bersih).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14B. Mengarah ke keselamatan kebocoran air Subbab 14D.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus motor pompa sentrifugal akan melonjak ke arus stall bila keran keluarannya ditutup penuh.</p>
  </details>
  <details>
  <summary><h3>D. Penyekatan Poros (Seal), Rating IP, dan Korosi Air</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi pemisahan ruang kering motor PMDC bersikat dari ruang basah impeller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai pilihan lip seal, o-ring, dan kopling magnetik (mag-drive) untuk mencegah rembesan air ke sikat karbon.</p>
  <h4>Poin bahasan</h4><p>Mengapa motor PMDC bersikat tidak boleh terendam langsung tanpa housing kedap [S5]; konsep rating perlindungan IP (IPX4 percikan vs IP67/68 celup) [S6]; lubang buang air (weep hole) sebagai deteksi dini kebocoran seal [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Weep hole: celah kecil di antara seal pompa dan muka motor agar air bocoran langsung menetes keluar, bukan masuk ke bantalan motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan gaya gesek lip seal mini menambah rugi torsi tetap ΔT_seal ≈ 1–5 mN·m (meningkatkan arus tanpa beban pompa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-380-12V (I_0 kering = 0,32 A, K_t = 8,0 mN·m/A), pemasangan lip seal karet menambah torsi gesek ΔT_seal = 2,8 mN·m sehingga arus tanpa beban rakitan kering naik sebesar 2,8 / 8,0 = 0,35 A (total 0,67 A). Latihan: Hitung daya mekanis tambahan yang hilang akibat gesek seal pada 6.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas material elastis khusus untuk bahan kimia agresif atau pelarut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14C. Berhubungan dengan perawatan seal Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menutup weep hole dengan lem silikon karena mengira lubang itu cacat produksi, padahal memicu air masuk ke dalam lilitan.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Pompa Penyiram Tanaman Otomatis 12 V</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian penggerak pompa mini 12 V bertenaga adaptor SMPS dengan proteksi kering dan PTC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi menyeluruh pompa penyiram otomatis dari debit hingga pemilihan MOSFET dan PTC.</p>
  <h4>Poin bahasan</h4><p>Pemilihan motor kelas RS-380-12V atau pompa siap pakai untuk Q = 2 L/min dan H = 2,0 m [S5]; soft-start PWM untuk menghindari trip adaptor 12 V 2 A [S5]; pengaman PTC, dioda flyback, dan sensor level air [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus S3 penyiraman: pompa menyala 20 detik tiap 2 jam (ED &lt; 0,3%), sehingga motor bekerja sangat dingin meski arus puncak sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total volume per siklus V = Q · t_on = (2,0 L/min) × (20/60 min) = 0,667 L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa penyiram 12 V menarik arus tunak 1,35 A dengan arus start 4,8 A selama 25 ms. Dirancang rangkaian: adaptor SMPS 12 V / 2,5 A, MOSFET logic-level IRLZ44N (R_DS(on) = 25 mΩ, rugi hanya 0,046 W), dioda flyback SS54, PTC 2,0 A hold, dan soft-start ramp 150 ms. Latihan: Hitung total energi listrik (dalam Wh) per 24 jam jika pompa menyala 12 kali sehari selama masing-masing 20 detik.</p>
  <h4>Batas Cakupan</h4><p>Perancangan logika sensor kelembapan tanah berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan beralih ke beban aerodinamis pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan papan driver MOSFET tepat di bawah selang pompa tanpa kotak pelindung kedap tetesan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Kipas Angin Mini dan Beban Aerodinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas interaksi motor PMDC dengan baling-baling kipas aksial/sentrifugal, kontrol kebisingan akustik PWM, dan optimasi aliran udara versus konsumsi daya.</p>
  <details>
  <summary><h3>A. Hukum Afinitas Kipas: Aliran Udara, Tekanan, dan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hubungan pangkat satu, dua, dan tiga antara kecepatan kipas, CFM, tekanan statis, dan daya poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek penurunan kecepatan putar kipas terhadap penghematan daya dan suara.</p>
  <h4>Poin bahasan</h4><p>Hukum kesebandingan kipas Q ∝ n, ΔP ∝ n², P_poros ∝ n³ [S5]; perbedaan kurva beban kipas aliran bebas vs kipas di balik filter/heatsink rapat [S5]; dampak hambatan saringan debu terhadap arus [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CFM (Cubic Feet per Minute): satuan aliran udara (1 CFM = 1,699 m³/h); tekanan statis ΔP (Pa atau mmH₂O).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_kipas = (Q_m3s · ΔP) / η_kipas (W); pada resistansi saluran tetap, P₂ = P₁ · (n₂ / n₁)³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kipas meja menarik daya mekanis 3,6 W pada 3.600 rpm. Ketika kecepatan diturunkan dengan PWM ke 2.700 rpm (rasio 0,75), kebutuhan daya poros kipas turun menjadi 3,6 × 0,75³ = 1,52 W (hemat 57,8% daya mekanis!). Latihan: Hitung rasio penurunan daya bila kecepatan kipas dinaikkan dari 2.000 rpm menjadi 2.600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain profil airfoil CFD sudut serang bilah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan 5E. Dasar pemilihan motor kipas Subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas berdiameter terlalu besar pada motor RS-380 tanpa menguji arus beban sehingga motor langsung overheat.</p>
  </details>
  <details>
  <summary><h3>B. Mencocokkan Motor PMDC dengan Diameter dan Pitch Bilah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh diameter bilah (D^5 pada daya teoretis) dan sudut pitch terhadap titik kerja motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kecocokan beban baling-baling terhadap garis torsi–kecepatan motor RS-380/540.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi daya baling-baling terhadap diameter D (P ∝ n³ · D⁵) [S5]; peningkatan pitch menaikkan torsi seret dan risiko arus lebih [S5]; evaluasi arus kontinu pada titik operasi S1 kipas meja [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch baling-baling: sudut kemiringan bilah terhadap bidang putar (menentukan volume udara per putaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bilah serupa geometris pada kecepatan sama: P₂/P₁ ≈ (D₂/D₁)⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti bilah kipas dari diameter 10 cm menjadi 12 cm (rasio 1,2) pada kecepatan putar yang sama dapat menaikkan kebutuhan daya poros hingga 1,2⁵ = 2,49 kali lipat! Akibatnya pada tegangan tetap, kecepatan kipas turun dan arus motor naik tajam mendekati batas termal. Latihan: Hitung faktor kenaikan daya teoretis bila diameter bilah diperbesar 10% (rasio 1,10).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan diasumsikan ketebalan dan jumlah bilah proporsional serupa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A. Digunakan dalam pengendalian akustik Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bilah kipas patah dengan bilah pengganti sedikit lebih lebar/panjang tanpa mengukur ulang arus kerja.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Kebisingan: Aeroakustik, Dengung PWM, dan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tiga sumber utama bising pada kipas PMDC: turbulensi udara, switching PWM, dan resonansi rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber kebisingan utama kipas mini dan menerapkan langkah peredaman efektif.</p>
  <h4>Poin bahasan</h4><p>Penaikan tajam suara aerodinamis terhadap kecepatan (kira-kira +50·log₁₀(n₂/n₁) dB) [S5]; penghilangan dengung kumparan dengan f_pwm ≥ 20 kHz [S5]; peran bantalan karet (grommet) dan penyeimbangan baling-baling [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>SPL (Sound Pressure Level, dBA): ukuran tingkat kebisingan berbobot respons telinga manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan kebisingan aerodinamis ΔL ≈ 50 · log₁₀(n₂ / n₁) (dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan kecepatan kipas dari 4.000 rpm ke 3.000 rpm menurunkan kebisingan aerodinamis sekitar ΔL = 50 × log₁₀(3.000/4.000) = −6,2 dB (penurunan suara sangat terasa oleh telinga). Pada saat yang sama, mengubah PWM dari 1 kHz ke 25 kHz melenyapkan bunyi mendenging. Latihan: Hitung perkiraan penurunan dB jika putaran kipas dikurangi separuh dari 5.000 rpm ke 2.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Rumus ΔL berlaku untuk suara turbulensi baling-baling di ruang bebas, bukan bunyi sikat atau resonansi plastik tipis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B (frekuensi PWM). Berdampak pada pemasangan Subbab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan kipas dua kali lipat demi pendinginan ekstra tanpa menyadari bising aerodinamis melonjak sekitar +15 dB.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Diri Motor Kipas dan Operasi Kontinu S1</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keuntungan aliran udara paksa dari bilah kipas utama dalam menurunkan resistansi termal casing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperhitungkan penurunan R_th2 akibat airflow kipas dan risiko bila motor diletakkan di belakang hub buntu.</p>
  <h4>Poin bahasan</h4><p>Efek konveksi paksa pada casing luar RS-380/540 menurunkan R_th2 hingga 40–60% [S2]; bahaya menempatkan motor kipas di dalam wadah plastik kedap tanpa ventilasi [S5]; perbedaan umur sikat pada operasi S1 berjam-jam [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan udara pendingin v_air (m/s); penurunan ΔT casing akibat konveksi paksa dibanding konveksi alami diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara empiris untuk casing silinder logam: R_th2,paksa ≈ R_th2,diam / (1 + 0,5 · √v_air).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika R_th2 diam casing RS-380 adalah 10,0 °C/W dan aliran udara melintas di sepanjang casing dengan kecepatan v_air = 3,5 m/s, maka R_th2,paksa ≈ 10,0 / (1 + 0,5 × √3,5) = 5,17 °C/W, sehingga kapasitas rugi panas aman naik hampir dua kali lipat. Latihan: Hitung R_th2,paksa jika kecepatan aliran udara meningkat ke 6,0 m/s.</p>
  <h4>Batas Cakupan</h4><p>Untuk kipas yang beroperasi S1 beribu-ribu jam non-stop, motor BLDC (Buku 19) umumnya dipilih karena tidak mengalami aus sikat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C. Terhubung langsung dengan batas umur pakai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membungkus bodi belakang motor kipas dengan selotip atau busa peredam suara rapat hingga panas tidak bisa keluar.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Kipas Meja Portabel 6 V Multi-Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Merancang kipas meja tiga tingkat kecepatan berbasis motor PMDC 6 V, baterai isi ulang, dan PWM 22 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus, kecepatan, estimasi kebisingan relatif, dan waktu pakai baterai pada tiga mode kipas.</p>
  <h4>Poin bahasan</h4><p>Integrasi mode Pelan (45%), Sedang (70%), dan Kencang (100%) [S5]; verifikasi waktu pakai baterai Li-ion 4.000 mAh via regulator buck/PWM [S2]; pertimbangan kapan merekomendasikan BLDC sebagai alternatif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Profil beban kubik: I_beban ≈ I_0 + k_f · D² (pendekatan kasar untuk motor berbeban kipas pada PWM tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_baterai = (C_Ah · DoD · η_konv) / I_rata (jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas meja 6 V menarik 1,40 A pada mode Kencang (100%, 4.200 rpm), 0,72 A pada mode Sedang (70%, ~2.940 rpm), dan 0,34 A pada mode Pelan (45%, ~1.890 rpm). Dengan baterai 4.000 mAh (DoD 85%, η_konv = 0,88), runtime mode Pelan mencapai (4,0×0,85×0,88)/0,34 = 8,80 jam, Sedang 4,16 jam, dan Kencang 2,14 jam. Latihan: Hitung kenaikan daya input pada mode Kencang bila kipas tertutup debu hingga arus naik 20%.</p>
  <h4>Batas Cakupan</h4><p>Angka diasumsikan tanpa rugi lampu LED atau layar indikator tambahan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka bab pengujian parameter di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira umur sikat PMDC sama panjang dengan kipas BLDC modern saat digunakan 12 jam setiap hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengukuran Parameter dan Uji Bangku Motor PMDC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur laboratorium/bengkel untuk mengukur resistansi jangkar, konstanta K_e/K_t, arus tanpa beban, serta kurva torsi–kecepatan motor tanpa merusak lilitan.</p>
  <details>
  <summary><h3>A. Pengukuran Resistansi Jangkar (R_a) dengan Metode 4-Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan resistansi kabel probe dan posisi segmen komutator saat mengukur R_a bernilai kecil (&lt; 0,5 Ω).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur R_a secara akurat pada berbagai sudut rotor menggunakan metode Kelvin 4-kawat atau injeksi arus kecil.</p>
  <h4>Poin bahasan</h4><p>Mengapa multimeter ohmmeter 2-kawat standar meleset 0,1–0,3 Ω pada RS-540 [S3]; teknik menjepit poros di 4–6 sudut putar dan merata-ratakan [S5]; pencatatan suhu ruang untuk normalisasi ke 25 °C [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode 4-kawat (Kelvin): memisahkan jalur injeksi arus uji (I_uji) dan jalur pembacaan tegangan milivolt (V_ukur) tepat di terminal motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_a = V_ukur / I_uji (Ω); hindari I_uji &gt; 10% I_s terlalu lama agar tembaga tidak memanas saat diukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor RS-540RH-6530 (R_eff ≈ 0,188 Ω), kabel probe multimeter biasa beresistansi 0,25 Ω akan membuat pembacaan tampak 0,44 Ω (galat &gt;130%!). Dengan injeksi arus 1,00 A dan pembacaan voltmeter terpisah 189 mV, didapat R_a = 0,189 Ω secara akurat. Latihan: Tentukan nilai R_a rata-rata jika pembacaan tegangan pada 4 sudut rotor adalah 310 mV, 322 mV, 318 mV, dan 326 mV pada arus uji 1,00 A.</p>
  <h4>Batas Cakupan</h4><p>Resistansi sikat karbon bersifat sedikit non-linier terhadap arus; catat besar I_uji yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D. Menjadi langkah pertama uji parameter bangku.</p>
  <h4>Kesalahan umum</h4><p>Mengukur R_a dengan multimeter murah sambil memutar poros sedikit sehingga bacaan melompat-lompat tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Uji Tanpa Beban (No-Load Test) dan Pengukuran I_0, n_0</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan putar bebas dan arus tanpa beban menggunakan tachometer optik dan amperemeter DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan n_0, I_0, dan mengestimasi K_e secara akurat dari satu pengujian sederhana.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sepotong pita reflektif kecil di poros untuk tachometer optik [S5]; pemakaian catu daya stabil yang teregulasi tegangan tepat di terminal [S5]; pemanasan singkat (run-in) 2–5 menit sebelum pencatatan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>n_0 (rpm): kecepatan bebas; I_0 (A): arus tanpa beban pada tegangan nominal V_nom setelah kesetimbangan gesek awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>K_e = (V_nom − I_0 · R_a) / (2π · n_0 / 60) (V·s/rad).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran RS-540RH-5045 di terminal tepat 6,00 V mencatat n_0 = 11.580 rpm (1.212,7 rad/s) dan I_0 = 0,83 A, dengan R_a = 0,294 Ω. Nilai K_e = (6,00 − 0,83×0,294) / 1.212,7 = 0,00475 V·s/rad (sangat cocok dengan datasheet 0,00474). Latihan: Hitung K_e dan prediksi K_v (rpm/V) jika motor 12,0 V memiliki n_0 = 9.200 rpm, I_0 = 0,32 A, dan R_a = 2,00 Ω.</p>
  <h4>Batas Cakupan</h4><p>Pastikan tidak ada kipas/puli terpasang saat uji tanpa beban agar tidak mendistorsi I_0.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A. Dipakai bersama uji K_e generator Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan hanya pada layar catu daya, bukan tepat di terminal motor, sehingga melupakan jatuh tegangan kabel uji.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konstanta GGL Balik dengan Memutar Motor sebagai Generator</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi K_e murni secara langsung dengan memutar poros motor menggunakan bor/penggerak lain tanpa arus beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur tegangan rangkaian terbuka (V_oc) generator dan mengonversinya menjadi K_e maupun K_t tanpa terpengaruh resistansi sikat.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan jatuh tegangan sikat dan R_a karena arus jangkar nol [S2]; pembacaan osiloskop/multimeter AC+DC untuk mendeteksi pulsa komutator [S5]; pemeriksaan simetri tegangan saat diputar searah vs berlawanan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji back-EMF terbuka: V_oc = K_e · ω (V) saat terminal jangkar dibiarkan terbuka (I_a = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>K_e = V_oc / ω_uji (V·s/rad); K_t ≈ K_e (N·m/A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor PMDC diputar pada kecepatan tepat 3.000 rpm (314,16 rad/s) menggunakan motor penggerak. Voltmeter di terminal terbuka membaca 1,85 V DC stabil. Maka K_e = 1,85 / 314,16 = 0,00589 V·s/rad (K_t ≈ 5,89 mN·m/A). Latihan: Hitung nilai K_v (rpm/V) dari hasil pengukuran di atas.</p>
  <h4>Batas Cakupan</h4><p>Gunakan probe tegangan impedansi tinggi (≥1 MΩ) agar arus yang mengalir tetap mendekati nol.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B–4C. Memverifikasi hasil uji tanpa beban Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Membaca tegangan keluaran yang masih beriak tajam dengan multimeter AC saja sehingga nilai tidak tepat.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Torsi dengan Timbangan Lengan (Prony Brake) &amp; Uji Stall Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode pengujian torsi mekanis berbiaya rendah secara aman tanpa membakar lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merakit uji lengan torsi (balance scale) dan melakukan uji stall pulsa singkat &lt; 1 detik.</p>
  <h4>Poin bahasan</h4><p>Prinsip tuas T = F · L = m · g · L (N·m) [S5]; prosedur aman uji stall dengan tegangan dikurangi lalu diekstrapolasi linier ke V_nom [S2]; pengawasan suhu casing menggunakan termometer IR [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Prony brake sederhana: penekan gesek terukur pada puli poros yang dihubungkan ke lengan tuas di atas timbangan digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = (m_gram / 1000) · 9,81 · L_lengan (N·m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lengan pengunci panjang L = 0,10 m menekan timbangan digital dan mencatat beban m = 82 g saat uji torsi stall tegangan rendah 4,0 V pada motor 12 V. Maka T_s(4 V) = 0,082 × 9,81 × 0,10 = 0,0804 N·m (80,4 mN·m); ekstrapolasi linier ke 12,0 V memberi T_s(12 V) ≈ 3 × 80,4 = 241 mN·m. Latihan: Hitung torsi (mN·m) jika L = 0,08 m dan timbangan terbaca 45 g.</p>
  <h4>Batas Cakupan</h4><p>Ekstrapolasi tegangan rendah ke nominal mengabaikan sedikit efek reaksi jangkar di arus sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C. Memberi data nyata bagi kurva verifikasi Subbab 16E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji stall pada tegangan penuh 12 V selama lebih dari 3 detik hingga isolasi terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Kurva Torsi–Kecepatan dan Evaluasi Galat Model</h3></summary>
  <p><strong>Catatan:</strong> Memplot data uji bangku di atas garis lurus prediksi teoretis untuk memeriksa deviasi akibat sikat dan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi apakah motor di tangan masih memenuhi spesifikasi katalog atau sudah terdegradasi.</p>
  <h4>Poin bahasan</h4><p>Pembandingan titik uji (n, I, T) dengan model dari Bab 4F [S2]; evaluasi galat relatif dalam persen [S5]; pencatatan kondisi ambien dan tanggal uji untuk dokumentasi kontrol kualitas [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif e_r (%) = [(Nilai_uji − Nilai_model) / Nilai_model] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi wajar spesifikasi pabrikan motor PMDC massal berada di kisaran ±10–15% untuk n_0 dan I_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Datasheet RS-540SH-5045 (12 V) menyatakan n_0 = 17.500 rpm dan I_0 = 0,95 A [S1]. Pengukuran bangku menunjukkan n_0 = 16.900 rpm (galat −3,4%) dan I_0 = 1,02 A (galat +7,4%). Kedua angka masih di dalam toleransi ±10–15% produksi massal. Latihan: Nilai apakah sebuah motor dengan n_0 terukur 14.100 rpm masih memenuhi spesifikasi RS-540SH-5045 (17.500 rpm).</p>
  <h4>Batas Cakupan</h4><p>Untuk produksi massal industri, gunakan dinamometer otomatis dengan sensor torsi in-line.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan melanjutkan ke aspek mekanis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menolak motor yang selisih 4% dari angka katalog akibat variasi wajar temperatur ruang dan masa break-in sikat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemasangan Mekanis, Bantalan, Getaran, dan Pendinginan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas praktik rekayasa mekanis yang menjaga keawetan poros, bantalan, dan suhu casing motor PMDC selama operasional nyata.</p>
  <details>
  <summary><h3>A. Bantalan Luncur (Bushing) versus Bantalan Bola (Ball Bearing)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi gesek, batas beban radial, toleransi debu, dan umur pakai kedua jenis bantalan motor kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis bantalan berdasarkan beban sabuk/gigi samping dan target umur produk.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bushing perunggu sinter beroli pada seri standar ekonomis [S5]; keunggulan ball bearing untuk putaran tinggi &gt; 15.000 rpm dan beban radial besar [S2]; larangan melumasi bushing sinter dengan pelumas pelarut yang melunturkan oli pori [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban radial F_r (N): gaya tegak lurus sumbu poros (misalnya tegangan sabuk atau gaya tekan roda gigi); beban aksial F_a (N): gaya sejajar sumbu poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masa pakai L_10 ball bearing (juta putaran): L_10 = (C / P)³, dengan C rating beban dinamis dan P beban ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika beban radial P pada poros diturunkan menjadi separuh (P₂ = 0,5·P₁) dengan menggeser puli lebih dekat ke bodi motor, umur teoretis bantalan bola naik menjadi (1/0,5)³ = 8 kali lipat! Latihan: Hitung faktor perubahan umur bantalan jika beban radial meningkat 25% (P₂ = 1,25·P₁).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi umur fatigue ISO 281 dengan faktor pelumasan rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2E. Terkait langsung dengan ketegangan sabuk/kopling Subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Memukul pinion ke poros motor dengan palu secara langsung sehingga beban kejut aksial merusak bantalan belakang.</p>
  </details>
  <details>
  <summary><h3>B. Kopling Poros, Ketegangan Sabuk, dan Keselarasan (Alignment)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembebanan radial dan aksial berlebih akibat ketidaksejajaran poros motor dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang puli/pinion dengan alat press (puller) serta menyetel jarak bebas gigi (gear mesh).</p>
  <h4>Poin bahasan</h4><p>Risiko bending poros Ø3,17 mm (RS-540) akibat salah pasang [S1]; jarak bebas standar gigi (backlash) memakai selembar kertas tipis di antara pinion dan spur [S5]; keuntungan kopling fleksibel karet/silikon dibanding kopling kaku [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Backlash (mm): celah bebas kecil antar permukaan gigi pasangan agar tidak macet akibat eksentrisitas atau ekspansi termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi lentur poros M_b = F_r · l_overhang (N·m); minimalkan jarak l_overhang dari muka motor ke pusat roda gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika gaya radial pinion F_r = 12 N bekerja pada jarak overhang l = 15 mm dari bantalan depan, momen lentur pada poros M_b = 12 × 0,015 = 0,18 N·m. Memindahkan pinion ke jarak l = 6 mm memangkas momen lentur menjadi 0,072 N·m (turun 60%). Latihan: Jelaskan gejala arus motor dan suara yang timbul bila gear mesh terlalu rapat (nol backlash).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penyelarasan laser untuk poros industri besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A. Meminimalkan getaran pada Subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menekan roda gigi terlalu rapat hingga terdengar bunyi mengerang dan arus tanpa beban naik drastis.</p>
  </details>
  <details>
  <summary><h3>C. Getaran Mekanis, Keseimbangan Rotor, dan Peredaman Rangka</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh ketidakseimbangan massa (unbalance) bilah kipas atau puli terhadap getaran kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya sentrifugal akibat sedikit ketidakseimbangan pada putaran 10.000–20.000 rpm.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan gaya unbalance pada kuadrat kecepatan sudut (F_u = m_u · r · ω²) [S5]; pentingnya grommet karet pada braket motor kipas [S5]; pencegahan resonansi pelat plastik tipis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Unbalance U = m_u · r (g·mm): perkalian massa tidak seimbang dengan jaraknya dari sumbu putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_u = m_u · r · ω² (N), dengan m_u dalam kg, r dalam m, dan ω dalam rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebongkah debu atau lem seberat m_u = 0,20 g menempel di jari-jari r = 30 mm (0,030 m) pada bilah kipas yang berputar 6.000 rpm (628,3 rad/s). Gaya sentrifugal penggetar F_u = 0,0002 × 0,030 × 628,3² = 2,37 N (hampir seberat 240 gram!). Latihan: Hitung F_u yang sama bila motor adalah RS-540 pada 12.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada balancing statis dasar untuk bilah kecil dan puli.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15C. Mencegah retaknya sambungan kabel dan keausan sikat Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira getaran kencang hanya gangguan akustik; pada putaran tinggi ia langsung merusak bushing dan memantulkan sikat karbon.</p>
  </details>
  <details>
  <summary><h3>D. Heatsink Aluminium, Pasta Termal, dan Jalur Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kapasitas daya kontinu RS-540 melalui pendinginan pasif maupun aktif pada casing silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang heatsink jepit dan mengarahkan ventilasi agar panas keluar efisien dari lubang bodi motor.</p>
  <h4>Poin bahasan</h4><p>Penggunaan heatsink sirip clip-on diameter 36 mm dengan kipas mini untuk RS-540 RC [S5]; pentingnya celah pembersihan di kedua ujung lubang ventilasi casing [S1]; larangan menutup magnet dengan bahan isolator panas [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas pendinginan heatsink dinyatakan sebagai penurunan ΔR_th2 (°C/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss,maks = (T_j,maks − T_amb) / (R_th1 + R_th2,baru) (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RS-540 tanpa heatsink memiliki R_th1 = 3,0 °C/W dan R_th2 = 9,0 °C/W (total 12,0 °C/W). Pada T_amb = 30 °C dan batas T_j = 110 °C, rugi aman maks = 80/12,0 = 6,67 W. Memasang heatsink bersirip menurunkan R_th2 menjadi 4,5 °C/W (total 7,5 °C/W) sehingga rugi aman naik ke 80/7,5 = 10,67 W (+60%). Latihan: Hitung daya rugi aman jika kipas kecil tambahan menurunkan R_th2 menjadi 2,8 °C/W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pendingin cair (water cooling jacket) untuk perahu RC secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C dan 15D. Meningkatkan keandalan jangka panjang Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan heatsink aluminium hanya separuh kontak dengan celah udara lebar tanpa pelapis/pasta termal.</p>
  </details>
  <details>
  <summary><h3>E. Pengikatan Kabel, Strain Relief, dan Pencegahan Solder Retak</h3></summary>
  <p><strong>Catatan:</strong> Melindungi terminal tipis tembaga RS-380/540 dari patah lelah akibat getaran motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teknik penyolderan cepat dan pengikatan strain relief yang tahan getaran.</p>
  <h4>Poin bahasan</h4><p>Kerapuhan tab terminal motor bila tertekuk berulang oleh kawat kaku [S5]; risiko mencairkan plastik endbell jika menyolder lebih dari 3–5 detik [S1]; penggunaan selongsong heat-shrink dan zip-tie di bodi motor [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Strain relief: penahan mekanis pada kabel di dekat bodi motor sehingga gaya tarik/getar tidak diteruskan ke titik solder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas waktu penyolderan praktis: suhu ujung solder ~350 °C dengan waktu kontak ≤ 3 detik pada tab terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel AWG 16 fleksibel silikon disolder ke tab terminal RS-540, dibungkus heat-shrink, lalu diikat dengan zip-tie ke bodi casing sebelum masuk ke konektor XT60. Saat kabel ditarik gaya 15 N, beban sepenuhnya ditahan zip-tie sehingga tab terminal menerima gaya mendekati nol. Latihan: Jelaskan mengapa kawat tunggal kaku (solid core) tidak boleh dipakai untuk menyambung motor bergetar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar penyolderan IPC-J-STD-001 tingkat kedirgantaraan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka pembahasan pemeliharaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan tab terminal terlalu lama saat menyolder sehingga dudukan pegas sikat plastik di dalam endbell melumer dan macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diagnosis Kerusakan, Keausan Sikat, dan Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan panduan terstruktur mendeteksi, membedakan, dan mengatasi kerusakan umum motor PMDC kecil di lapangan.</p>
  <details>
  <summary><h3>A. Pola Keausan Sikat Karbon dan Estimasi Umur Pakai</h3></summary>
  <p><strong>Catatan:</strong> Memahami faktor yang mempercepat habisnya sikat karbon serta kriteria penggantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis apakah sikat aus secara normal atau terlalu cepat akibat arus lebih dan percikan.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan umur sikat pada arus, kecepatan, suhu, siklus start–stop, dan kualitas komutasi [S2]; debu karbon hitam di sekitar lubang ventilasi sebagai tanda normal keausan bertahap [S5]; tanda aus tidak rata akibat tekanan pegas lemah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan elektris (percikan/busur) vs keausan mekanis (gesekan permukaan komutator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara kasar, umur pakai sikat berbanding terbalik dengan arus kerja dan kecepatan: jam operasi menurun tajam saat arus melampaui rating I_ηmax.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor PMDC pompa yang berjalan 2 jam/hari pada arus ringan bertahan sekitar 1.500 jam (~2 tahun); bila motor yang sama dipaksa pada arus 2,5× lebih tinggi dengan start–stop sering, umur sikat dapat merosot menjadi di bawah 250–300 jam. Latihan: Jelaskan dua tanda visual pada ujung sikat yang menunjukkan adanya brush bounce (pantulan pegas).</p>
  <h4>Batas Cakupan</h4><p>Motor seri kaleng terlipat (crimped can) seperti RS-380/540 standar umumnya diganti utuh bila sikat habis, bukan dibongkar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D–3E dan 9C. Melengkapi pohon diagnosis Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengamplas sikat baru sembarangan hingga bentuk lengkung kontaknya tidak lagi cocok dengan diameter komutator.</p>
  </details>
  <details>
  <summary><h3>B. Pohon Diagnosis Gejala: Tidak Berputar, Lemah, dan Panas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur pemeriksaan berurutan dari sumber daya menuju gulungan internal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi penyebab kegagalan motor dalam kurang dari 5 menit menggunakan multimeter.</p>
  <h4>Poin bahasan</h4><p>Pemisahan masalah suplai (tegangan sag/sekering putus), masalah mekanis (poros macet/bearing kering), dan masalah internal (belitan putus/sikat habis) [S5]; pemeriksaan kontinyuitas antar-sudut putar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji isolasi casing: pengukuran resistansi antara tiap terminal ke bodi logam casing (nilai sehat harus terbuka / MΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika R_terminal–casing &lt; 10 kΩ, belitan jangkar sudah hubung singkat ke bodi (short-to-ground) dan motor wajib diganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas 12 V mendadak mati. Pengukuran tegangan di terminal motor membaca 12,1 V (suplai aman), poros berputar ringan dengan tangan (mekanis aman), namun resistansi antar-terminal terbaca OL (tak terhingga) pada semua sudut putar. Diagnosis: sikat karbon habis atau kawat riser komutator putus. Latihan: Susun diagnosis jika motor berputar pelan sambil menarik arus 3× normal dan cepat panas.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dilakukan saat daya dilepas terlebih dahulu untuk uji resistansi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16A. Diperluas ke kerusakan spesifik Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis motor rusak tanpa mengecek apakah konektor atau PTC sedang putus.</p>
  </details>
  <details>
  <summary><h3>C. Kerusakan Gulungan: Hubung Singkat Antar-Lilitan dan Putus</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas lilitan terbakar akibat stall maupun lilitan terputus akibat hentakan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan shorted turn dari open coil lewat arus tanpa beban dan keseragaman putaran.</p>
  <h4>Poin bahasan</h4><p>Gejala shorted turn: arus tanpa beban melonjak drastis, bodi panas cepat, dan bau kawat email gosong [S3]; gejala open coil: motor kadang gagal start dari sudut mati tertentu (dead spot) dan berpercikan hebat saat melewati segmen putus [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dead spot: posisi sudut rotor tempat satu-satunya jalur kumparan yang terhubung ke sikat dalam kondisi terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan nilai resistansi jangkar &gt; 20% dari spesifikasi normal merupakan indikasi kuat adanya lilitan terhubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada RS-540RH-6530 (R_a normal ≈ 0,188 Ω), motor terbakar memperlihatkan R_a turun ke 0,09 Ω dan arus tanpa beban melonjak dari 1,30 A menjadi 4,8 A sambil mengeluarkan bau sangit. Motor seperti ini tidak layak diperbaiki. Latihan: Jelaskan gejala yang terlihat pada tes putar lambat jika salah satu dari tiga kumparan jangkar terputus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses penggulungan ulang (rewinding) kawat mikro secara manual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18B. Berhubungan dengan batas termal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot cairan pembersih kontak berlebihan untuk 'menghidupkan kembali' lilitan yang isolasi emailnya sudah terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Pembersihan Aman, Run-In, dan Penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan praktik pembersihan debu karbon dan masa break-in awal untuk memaksimalkan umur sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pembersihan debu karbon dengan aman dan prosedur run-in ringan pada motor baru.</p>
  <h4>Poin bahasan</h4><p>Pembersihan debu karbon kering menggunakan udara bertekanan rendah (hindari menyemprot ke dalam bushing) [S5]; masa run-in tegangan rendah 30–50% selama beberapa menit agar lengkung sikat karbon menapak penuh [S5]; penyimpanan di ruang kering anti-korosi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Run-in (break-in): pengoperasian awal tanpa beban pada tegangan rendah untuk meratakan permukaan kontak sikat–komutator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi praktis run-in: 40% V_nom selama 5–10 menit tanpa beban hingga suara halus dan percikan minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor RS-540 baru untuk mobil RC dijalankan pada 3,0 V (bukan 7,2 V) bebas beban selama 8 menit sebelum dipasang di lintasan. Setelah run-in, area kontak sikat meningkat dari tepi garis sempit menjadi hampir 80% lebar permukaan, menurunkan rugi kontak awal. Latihan: Sebutkan dua alasan mengapa motor bekas tidak boleh disimpan di ruangan lembap dekat bahan kimia korosif.</p>
  <h4>Batas Cakupan</h4><p>Jangan menggunakan metode water break-in karena mempercepat korosi bantalan baja dan poros.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D dan 9E. Menjaga kesiapan stok motor cadangan.</p>
  <h4>Kesalahan umum</h4><p>Merendam motor RS-540 dalam air untuk break-in sikat lalu mengalami karat bantalan dalam beberapa minggu.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kapan Memilih BLDC dibanding PMDC Bersikat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria objektif batas kelayakan ekonomi–teknis PMDC versus BLDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi rekomendasi desain yang jujur apakah proyek sebaiknya tetap memakai PMDC atau beralih ke BLDC.</p>
  <h4>Poin bahasan</h4><p>Keunggulan PMDC: biaya sangat rendah, tanpa ESC untuk operasi langsung baterai/adaptor, mudah dikendalikan PWM sederhana [S5]; keunggulan BLDC: tanpa sikat aus, efisiensi &gt; 85%, umur ribuan jam kontinu, dan kebisingan sangat rendah [S5]; rujukan ke Buku 19 untuk detail BLDC.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Cost of Ownership (TCO): jumlah biaya beli awal ditambah biaya penggantian motor, energi baterai, dan perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika target jam operasi kontinu S1 &gt; 3.000 jam atau aplikasi rawan percikan di ruang gas mudah terbakar, PMDC bersikat tidak direkomendasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kipas meja berbiaya ekonomis yang menyala 1–2 jam/hari (≈500 jam/tahun), PMDC bersikat cukup memadai selama 2–3 tahun. Untuk pompa pendingin komputer atau kipas server yang menyala 24/7 (8.760 jam/tahun), BLDC adalah pilihan wajib. Latihan: Buat matriks perbandingan 3 alasan memilih PMDC vs 3 alasan memilih BLDC untuk produk penyiram tanaman otomatis.</p>
  <h4>Batas Cakupan</h4><p>Detail teori Hall effect, ESC 3-fasa, dan drive sinusoidal BLDC tidak dibahas di sini (lihat Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan mengantar proyek akhir terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan PMDC bersikat di lingkungan yang mengandung uap bahan bakar atau gas mudah terbakar meski bertegangan rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Proyek Integrasi: Desain Penggerak PMDC dari Beban ke Uji</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh tahapan rekayasa dalam satu lembar kerja terpadu dari perumusan spesifikasi beban hingga verifikasi uji bangku akhir.</p>
  <details>
  <summary><h3>A. Perumusan Lembar Spesifikasi Beban dan Batas Desain</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh input proyek: torsi, kecepatan, tegangan baterai/adaptor, siklus kerja, dan batas ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis lembar spesifikasi teknis yang bebas ambiguitas sebelum memilih komponen.</p>
  <h4>Poin bahasan</h4><p>Identifikasi profil beban (konstan, kuadratis, siklik S3) [S6]; penetapan tegangan nominal, minimum, dan maksimum penuh baterai [S5]; batas suhu lingkungan, dimensi ruang, target bising, dan anggaran biaya [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar spesifikasi (design spec sheet): daftar nilai target kuantitatif dan kriteria lulus/gagal proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh parameter wajib: V_nom, V_min/maks, T_beban, n_beban, ED (%), T_amb, L_maks, Ø_maks, I_baterai_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek purwarupa kipas pengering mini portabel 12 V menetapkan: bilah Ø100 mm, target 4.500 rpm (torsi 14 mN·m), operasi kontinu 30 menit (S2-30 mnt), T_amb maks 35 °C, bodi ruang Ø40×70 mm, dan baterai Li-ion 3S (11,1 V nom / 12,6 V penuh). Latihan: Lengkapi lembar spesifikasi untuk proyek pompa mini penyiram hidroponik bertenaga adaptor 12 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek skala besar maupun rantai pasok komponen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1–18. Langkah 1 proyek integrasi.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli motor secara acak lalu mencoba memaksa seluruh rancangan mekanis dan baterai menyesuaikan motor tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Kalkulasi Seleksi Motor, Tegangan, dan Rasio Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan perhitungan pemilihan varian motor RS-380 atau RS-540 menggunakan data terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara matematis kelayakan motor terpilih dengan margin torsi dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan kebutuhan daya mekanis poros P_L = T_L · ω_L [S3]; pemilihan varian terdekat RS-540/380 [S1]; verifikasi titik kerja terhadap kurva garis lurus motor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin keamanan: torsi tersedia pada kecepatan target harus ≥ 1,2× torsi beban terhitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_L = T_L · ω_L; n(T_L) = n_0 · (1 − T_L / T_s); I(T_L) = I_0 + (I_s − I_0) · (T_L / T_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Target kipas 4.500 rpm, 14 mN·m memiliki daya poros P_L = 0,014 × (4.500×2π/60) = 6,60 W. Model RS-380-12V (n_0 = 9.200 rpm, T_s = 48 mN·m, I_0 = 0,32 A, I_s = 6,0 A) pada T = 14 mN·m menghasilkan n = 9.200×(1−14/48) = 6.517 rpm (di atas 4.500 rpm, dapat diturunkan dengan PWM D ≈ 72%) dan arus penuh hanya I = 0,32 + (5,68×14/48) = 1,98 A. Latihan: Verifikasi kecukupan RS-540RH-5045 bila proyek menggunakan tegangan 6 V dan target torsi 22 mN·m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini berlaku untuk kondisi suhu kerja awal sebelum koreksi derating suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A. Input langsung ke desain termal dan driver Subbab 19C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan perbandingan kecepatan motor saat baterai hampir habis (cutoff tegangan minimum).</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Rangkaian Driver, Proteksi, dan Peredam EMI</h3></summary>
  <p><strong>Catatan:</strong> Menyusun skema lengkap catu daya, MOSFET/H-bridge, flyback, sekering/PTC, serta filter 3-kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat daftar komponen (BOM) proteksi dan driver lengkap dengan nilai rating aman.</p>
  <h4>Poin bahasan</h4><p>Pemilihan MOSFET logic-level dengan margin arus ≥ 2× [S5]; penetapan PTC/fuse, dioda flyback Schottky, dan kapasitor keramik 3-titik [S1]; pemilihan penampang kabel AWG agar rugi tegangan &lt; 4% [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>BOM (Bill of Materials): daftar rinci seluruh komponen kelistrikan, kode nilai, rating tegangan/arus, dan jumlah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi disipasi MOSFET: P_cond = D · I² · R_DS(on); target &lt; 0,5 W agar cukup tanpa heatsink tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk proyek kipas 12 V (I = 1,98 A, stall 6,0 A), BOM meliputi: 1× MOSFET logic-level R_DS(on) ≤ 30 mΩ (P_cond ≈ 0,08 W), 1× dioda Schottky SS54 (40 V/5 A), 1× PTC hold 2,5 A, 1× kapasitor 100 nF + 2× 47 nF ke casing, kabel AWG 20, dan PWM 22 kHz. Latihan: Lengkapi perubahan BOM bila proyek diubah menjadi mainan dua arah bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan tata letak PCB tembaga detail (ground plane dan lebar jalur).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19B dan Bab 10–12.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan dioda flyback atau kapasitor 3-titik pada purwarupa lalu heran mikrokontroler sering reset sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Audit Termal, Efisiensi, dan Estimasi Umur Baterai</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengecekan silang suhu belitan saat bekerja di suhu ruang tertinggi serta prediksi durasi baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan motor tetap di bawah batas kelas isolasi selama siklus target.</p>
  <h4>Poin bahasan</h4><p>Perhitungan total rugi daya P_loss = P_in − P_out [S2]; proyeksi suhu tunak dengan koreksi airflow kipas [S5]; estimasi waktu nyala baterai dengan faktor DoD dan η_kap [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_izin = T_isolasi,maks − T_amb,maks − margin_keamanan (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_belitan,pred = T_amb,maks + P_loss · (R_th1 + R_th2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proyek RS-380-12V di mode PWM efektif 72% (V_ef ≈ 8,6 V, I ≈ 1,98 A), daya input ≈ 17,0 W dan output mekanis ≈ 6,6 W sehingga P_loss ≈ 10,4 W (termasuk rugi tanpa beban tinggi; terlalu panas untuk casing kecil tanpa aliran udara!). Perhitungan ulang ini menunjukkan perlunya motor dengan efisiensi lebih baik di titik 6,6 W atau penurunan beban kipas. Latihan: Hitung ulang P_loss jika beban torsi diturunkan ke 9 mN·m dan motor dipilih tipe ber-R_a lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Audit termal awal wajib selalu dikonfirmasi melalui pengukuran suhu nyata pada Subbab 19E.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19C dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan audit panas hanya karena arus di bawah arus stall katalog.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Uji Purwarupa dan Daftar Periksa Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langkah pengujian bertahap sebelum produk diserahkan atau dipakai penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji fungsi, uji arus start, uji termal 30 menit, dan uji simulasi macet (stall).</p>
  <h4>Poin bahasan</h4><p>Urutan uji aman: (1) uji visual &amp; polaritas → (2) uji tanpa beban → (3) uji beban penuh &amp; ukur arus → (4) uji suhu casing 30 menit → (5) uji respon PTC/proteksi [S5]; pencatatan hasil pada log uji [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus (Pass/Fail): ambang kuantitatif terukur untuk suhu casing, arus, kecepatan, dan fungsi proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat minimal: V_terminal, I_start, I_tunak, n_beban, T_casing(t = 0, 10, 20, 30 mnt), dan waktu trip PTC saat stall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji purwarupa kipas, suhu casing diukur tiap 10 menit dengan termometer IR dan stabil di 58 °C (ambang &lt; 65 °C, LULUS), arus kerja 1,45 A (LULUS), dan saat baling-baling ditahan 5 detik PTC memutus arus aman (LULUS). Latihan: Tambahkan dua kriteria uji kebisingan dan uji baterai untuk kipas meja portabel.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kelayakan lingkungan ekstrem (getar panjang, hujan/debu) disesuaikan kebutuhan produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19D dan Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Langsung meninggalkan purwarupa baru menyala tanpa pengawasan pada pengujian jam pertama.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi Akhir dan Ringkasan Penguasaan Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arsitektur berkas desain akhir dan menjembatani ke buku lanjutan dalam rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dokumentasi paket desain PMDC siap produksi dan memetakan langkah lanjut ke motor stepper/BLDC.</p>
  <h4>Poin bahasan</h4><p>Kelengkapan dokumentasi: lembar spesifikasi, skema/BOM, hasil kalkulasi kurva n–T, laporan uji suhu, dan panduan perawatan [S5]; arah pembelajaran lanjutan ke Buku 16 (motor stepper), Buku 17 (servo), dan Buku 19 (BLDC) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Paket dokumentasi teknis (engineering dossier): kumpulan berkas final terverifikasi yang dapat direproduksi pihak lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai verifikasi tertutup: Spesifikasi → Model Bab 4–5 → Seleksi Bab 8 → Driver/Proteksi Bab 10–12 → Uji Bangku Bab 16 &amp; 19E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket akhir desain pompa penyiram memuat tabel perbandingan RS-380 vs pompa diafragma, skema driver IRLZ44N + SS54 + PTC 2,5 A, hasil uji debit 2,1 L/min, dan catatan perawatan seal setiap 6 bulan. Latihan: Susun daftar isi 1 halaman untuk paket dokumentasi proyek penggerak PMDC pilihan Anda sendiri.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 15: seluruh topik motor stepper (Buku 16), servo (Buku 17), universal (Buku 18), dan BLDC (Buku 19) tetap terpisah di berkas masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1–19 Blueprint Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan purwarupa berhasil tanpa mencatat nomor varian motor, panjang kabel, dan hasil uji suhu sehingga sulit direplikasi.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<p>Seluruh spesifikasi seri RS-540, penurunan rumus elektromekanis PMDC, klasifikasi siklus kerja, dan kaidah pengendalian merujuk pada daftar pustaka terverifikasi berikut.</p>
<ul>
  <li><strong>[S1]</strong> Mabuchi Motor Co., Ltd. (2020). RS-540RH/SH Series Carbon-Brush Motor Specification Sheets (RS-540RH-6530, RS-540RH-5045, RS-540SH-5045, RS-540SH-6527, RS-540SH-7520). Matsudo, Japan: Mabuchi Motor.</li>
  <li><strong>[S2]</strong> Maxon Motor AG. (2019). Maxon DC and EC Key Information: Power Conversion Guide, Speed-Torque Line, and Thermal Resistance. Sachseln, Switzerland: Maxon Motor AG.</li>
  <li><strong>[S3]</strong> Chapman, S. J. (2012). Electric Machinery Fundamentals (5th ed.). New York: McGraw-Hill.</li>
  <li><strong>[S4]</strong> Fitzgerald, A. E., Kingsley, C., & Umans, S. D. (2003). Electric Machinery (6th ed.). New York: McGraw-Hill.</li>
  <li><strong>[S5]</strong> Hughes, A., & Drury, B. (2019). Electric Motors and Drives: Fundamentals, Types and Applications (5th ed.). Oxford: Newnes/Elsevier.</li>
  <li><strong>[S6]</strong> International Electrotechnical Commission (IEC). (2017). IEC 60034-1: Rotating Electrical Machines — Part 1: Rating and Performance (Duty Types S1–S3, Thermal Class). Geneva: IEC.</li>
</ul>
</details>
