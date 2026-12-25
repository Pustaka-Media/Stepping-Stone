<h1>Aplikasi Material Maju: Implan, Bilah Turbin, dan Bantalan Rel</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memadukan seleksi multi-kriteria material maju pada empat ekosistem aplikasi nyata: implan pinggul (Ti-6Al-4V ELI, Co-Cr-Mo, pelapis HA, keramik), bilah turbin gas (superalloy nikel kristal tunggal dan pelapis TBC YSZ), bantalan dan rel kereta (baja perlit, bainit tanpa karbida, AISI 52100), serta foil elektronik tembaga murni tinggi. Pembahasan mencakup metode pemilihan, pengujian destruktif/NDT, analisis kegagalan, dan keberlanjutan. Sistem akreditasi laboratorium ISO/IEC 17025 dan ketidakpastian pengukuran dibahas tuntas pada Buku 48.</p>

<details>
<summary><h2>Bab 1: Peta Aplikasi Material Maju dan Seleksi Multi-Kriteria</h2></summary>
<p><strong>Catatan:</strong> Menempatkan komponen ekstrem sebagai integrasi lintas sifat mekanik, termal, kimia, dan biaya menggunakan metode Ashby.</p>
  <details>
  <summary><h3>A. Paradigma desain berbasis lingkungan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Paradigma desain berbasis lingkungan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi beban gabungan (mekanik, suhu, korosi, keausan, dan biokompatibilitas) pada komponen kritis.</p>
  <h4>Poin bahasan</h4><p>Aplikasi material maju jarang ditentukan oleh satu sifat saja, melainkan kombinasi kendala keras dan optimasi indeks kinerja. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Constraint = syarat minimum wajib; Objective = besaran yang diminimalkan/dimaksimalkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh beban layanan. 2. Tetapkan kendala wajib. 3. Pilih indeks material. 4. Saring kandidat pada peta Ashby.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah turbin jet harus menahan tegangan sentrifugal ~200 MPa sekaligus suhu gas di atas titik lebur nikel (~1455 °C), sehingga memadukan superalloy + pendinginan + TBC. Sebutkan dua kendala wajib utama bagi implan pinggul.</p>
  <h4>Batas Cakupan</h4><p>Gambaran integratif pembuka Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian teori Buku 36-46 ke penerapan makro.</p>
  <h4>Kesalahan umum</h4><p>Memilih material hanya dari nilai kekuatan tarik suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Indeks kinerja material Ashby</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Indeks kinerja material Ashby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks kekakuan spesifik dan kekuatan spesifik untuk perancangan komponen ringan dan kuat.</p>
  <h4>Poin bahasan</h4><p>Indeks material M = sigma_f / rho (kekuatan) atau M = E^(1/2) / rho (lentur batang) membantu membandingkan kelas material secara objektif. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_f = tegangan kegagalan (MPa); E = modulus Young (GPa); rho = densitas (kg/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi dan persamaan massa. 2. Eliminasi variabel geometri bebas. 3. Pisahkan kelompok sifat material.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan M = sigma_y / rho: Ti-6Al-4V (880 MPa / 4430 kg/m^3 = 0,199 MPa·m^3/kg) jauh mengungguli baja karbon sedang (400 / 7850 = 0,051). Hitung indeks M untuk paduan Al 7075-T6 (sigma_y = 503 MPa, rho = 2810 kg/m^3).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk geometri dan moda beban spesifik.</p>
  <h4>Keterkaitan</h4><p>Alat kuantitatif lintas Bab 2 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus indeks batang tarik (E/rho) untuk kasus balok lentur (E^(1/2)/rho).</p>
  </details>
  <details>
  <summary><h3>C. Empat kasus utama dalam buku ini</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Empat kasus utama dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan karakteristik unik implan pinggul, bilah turbin, bantalan rel kereta, dan foil elektronik.</p>
  <h4>Poin bahasan</h4><p>Keempat kasus mewakili empat ekosistem berbeda: tubuh manusia (korosi + kelelahan), mesin jet (suhu ekstrem + rangkak), rel kereta (kontak gelinding + aus), dan elektronik (konduktivitas + presisi). (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Biomaterial, Superalloy/TBC, Baja Bainit, Tembaga Murni Tinggi (OFHC/ED).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kelas material dominan. 2. Catat mekanisme kegagalan utama tiap kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap kasus memadukan material ruah dan rekayasa permukaan: Ti-6Al-4V + HA, superalloy Ni + TBC YSZ, baja bainit + perlakuan panas, serta foil Cu + pelapisan permukaan tipis. Mengapa satu paduan super mahal tidak cocok untuk bantalan rel?</p>
  <h4>Batas Cakupan</h4><p>Pengantar peta isi Bab 2 sampai Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke empat studi kasus besar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap prinsip pemilihan implan medis sama dengan pemilihan suku cadang otomotif.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan antara material maju dan pengujian standar</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Hubungan antara material maju dan pengujian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan peran standar internasional (ASTM, ISO) dalam kualifikasi komponen bernilai keselamatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Material untuk implan dan pesawat wajib memenuhi batas kimia, struktur mikro, dan uji mekanik terdokumentasi sesuai edisi standar berlaku. (Wagner et al., 2020; ASTM F136; ISO 5832-3)</p>
  <h4>Definisi &amp; notasi</h4><p>MTC = Mill Test Certificate; lot traceability = ketertelusuran nomor lebur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi nomor standar dan edisi terbaru. 2. Cocokkan hasil uji kimia dan tarik terhadap tabel batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemesanan titanium implan dengan label generik 'Grade 5' dapat melanggar syarat batas oksigen ekstra rendah (max 0,13% O) pada Ti-6Al-4V ELI menurut ASTM F136. Sebutkan satu risiko jika sertifikat tidak mencantumkan nomor heat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemahaman spesifikasi teknik; akreditasi lab rinci diulas di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian kualifikasi Bab 14 dan Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nama dagang umum setara dengan sertifikasi standar medis atau dirgantara.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap Buku 46 dan Buku 82</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Batas cakupan terhadap Buku 46 dan Buku 82.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan posisi Buku 47 pada integrasi empat kasus aplikasi material maju dan metodologi uji.</p>
  <h4>Poin bahasan</h4><p>Fenomena dasar skala nano dibahas pada Buku 46, sedangkan studi kasus material modern lain berada di cabang terkait tanpa mengulang dasar fisika kristal. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi multi-skala = ruah + pelapis + manufaktur + uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk buku dasar ketika memerlukan penurunan teori. 2. Fokuskan analisis pada desain komponen dan kegagalan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bab bilah turbin, prinsip rangkak tidak diturunkan ulang dari awal melainkan langsung diterapkan menggunakan parameter Larson-Miller untuk estimasi umur. Sebutkan dua informasi yang wajib dirujuk dari buku sifat dasar.</p>
  <h4>Batas Cakupan</h4><p>Menjaga bebas tumpang tindih lintas buku.</p>
  <h4>Keterkaitan</h4><p>Penghubung Buku 46 ke studi kasus Bab 2-17.</p>
  <h4>Kesalahan umum</h4><p>Mengulang teori atomistik panjang di dalam buku aplikasi komponen.</p>
  </details>
  <details>
  <summary><h3>F. Trade-off biaya, ketersediaan, dan risiko kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Trade-off biaya, ketersediaan, dan risiko kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi biaya siklus hidup (LCC) dibanding harga beli bahan baku awal.</p>
  <h4>Poin bahasan</h4><p>Untuk komponen kritis seperti bilah turbin atau implan, biaya kegagalan dan penggantian jauh melampaui harga paduan awal. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>LCC = biaya material + manufaktur + inspeksi + perawatan + risiko gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung biaya awal komponen. 2. Bandingkan interval perawatan/penggantian. 3. Pilih total LCC terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah turbin kristal tunggal berbiaya berkali-kali lipat bilah cor biasa, tetapi menaikkan efisiensi bahan bakar mesin jet dan memperpanjang jam terbang. Jelaskan mengapa bantalan rel tetap mengutamakan baja karbon-paduan hemat biaya.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif dan rasio sederhana ekonomi teknik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka kasus Implan Pinggul Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih material termurah per kilogram tanpa memperhitungkan biaya perbaikan dan keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Implan Pinggul: Kebutuhan Biomekanik dan Biokompatibilitas</h2></summary>
<p><strong>Catatan:</strong> Menganalisis lingkungan fisiologis tubuh manusia, beban siklik sendi, dan fenomena stress shielding.</p>
  <details>
  <summary><h3>A. Lingkungan kimia dan beban siklik sendi pinggul</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Lingkungan kimia dan beban siklik sendi pinggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi beban berjalan tahunan dan memahami sifat korosif cairan tubuh.</p>
  <h4>Poin bahasan</h4><p>Cairan fisiologis mengandung ion klorida (Cl-) pada 37 °C dan pH ~7,4, sementara sendi pinggul menerima sekitar 1 hingga 2 juta siklus beban per tahun. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>F_sendi ≈ 3 hingga 5 × berat badan saat berjalan/menaiki tangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya puncak sendi dari massa tubuh. 2. Kalikan siklus tahunan dengan target umur implan 15 hingga 20 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasien bermassa 75 kg (berat ~735 N), gaya puncak sendi 4× berat badan mencapai 2.940 N; selama 15 tahun (~1,5×10^6 siklus/tahun) total beban mencapai 22,5 juta siklus. Hitung gaya puncak jika beban mencapai 5× berat badan pada pasien 80 kg.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan biomekanik makro; tidak menggantikan diagnosis medis klinis.</p>
  <h4>Keterkaitan</h4><p>Pembuka rangkaian implan pinggul (Bab 2-4).</p>
  <h4>Kesalahan umum</h4><p>Menguji ketahanan lelah implan hanya sampai 1 juta siklus seperti komponen ringan non-medis.</p>
  </details>
  <details>
  <summary><h3>B. Definisi biokompatibilitas dan respons jaringan</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Definisi biokompatibilitas dan respons jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan material bioinert, bioaktif, dan biotoleran beserta respons seluler tubuh terhadap implan.</p>
  <h4>Poin bahasan</h4><p>Biokompatibilitas adalah kemampuan material bekerja sesuai fungsi tanpa memicu respons toksik, alergi, atau inflamasi kronis yang merusak. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Bioinert (Ti, Al2O3), Bioaktif (hidroksiapatit/HA), Biotoleran (baja 316L).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan interaksi permukaan implan-tulang. 2. Evaluasi potensi pelepasan ion logam (Ni, Cr, Co, V).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelapis hidroksiapatit merangsang pertumbuhan jaringan tulang langsung ke permukaan implan (osteointegrasi), sedangkan pelepasan ion nikel berlebih dari baja tahan karat dapat memicu reaksi hipersensitivitas. Sebutkan perbedaan utama bioinert dan bioaktif.</p>
  <h4>Batas Cakupan</h4><p>Konsep biomaterial dasar untuk rekayasa mesin/material.</p>
  <h4>Keterkaitan</h4><p>Landasan pemilihan paduan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua logam tahan karat dapur otomatis aman ditanam di tubuh manusia.</p>
  </details>
  <details>
  <summary><h3>C. Modulus elastisitas dan fenomena stress shielding</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Modulus elastisitas dan fenomena stress shielding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko resorpsi tulang ketika kekakuan batang implan jauh melampaui tulang kortikal.</p>
  <h4>Poin bahasan</h4><p>Sesuai hukum Wolff, jika batang implan terlalu kaku maka sebagian besar beban dialirkan melalui logam sehingga tulang sekitar melemah dan menipis. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>E_tulang kortikal ≈ 10 hingga 30 GPa; E_Ti-6Al-4V ≈ 110 GPa; E_CoCr ≈ 210 GPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan rasio E_implan / E_tulang. 2. Gunakan desain berpori atau paduan beta-Ti untuk menurunkan kekakuan efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio E_CoCr terhadap tulang (~20 GPa) adalah 10,5×, sedangkan Ti-6Al-4V adalah 5,5× sehingga titanium lebih ramah bagi distribusi beban tulang. Hitung rasio kekakuan jika batang memakai baja tahan karat 316L (E = 193 GPa).</p>
  <h4>Batas Cakupan</h4><p>Analisis perbandingan kekakuan aksial sederhana.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan titanium dibanding Co-Cr pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih material bermodulus tertinggi semata agar batang implan sama sekali tidak melentur.</p>
  </details>
  <details>
  <summary><h3>D. Korosi kelelahan dan fretting di sambungan modular</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Korosi kelelahan dan fretting di sambungan modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kerusakan pada leher modular kepala-batang implan akibat kombinasi gesekan mikro dan ion Cl-.</p>
  <h4>Poin bahasan</h4><p>Gerak mikro di sambungan kerucut (taper junction) merusak lapisan oksida pasif dan memicu pelepasan partikel keausan serta retak lelah. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Korosi celah (crevice); korosi fretting; MACC (Mechanically Assisted Crevice Corrosion).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kesesuaian toleransi taper. 2. Hindari pasangan logam tak sejenis yang memicu sel galvanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sambungan kepala Co-Cr dengan batang Ti-6Al-4V dapat mengalami korosi celah di area taper jika perakitan tidak rapat dan cairan tubuh masuk. Sebutkan satu alasan mengapa lapisan oksida pasif sangat menentukan ketahanan korosi titanium.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme kegagalan sambungan.</p>
  <h4>Keterkaitan</h4><p>Penghubung ke studi kegagalan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titanium tidak pernah mengalami korosi dalam kondisi gesekan celah tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Keausan artikulasi pasangan bola dan mangkuk sendi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Keausan artikulasi pasangan bola dan mangkuk sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju keausan pasangan Co-Cr/UHMWPE, keramik/UHMWPE, dan keramik/keramik.</p>
  <h4>Poin bahasan</h4><p>Partikel aus sub-mikron dari polietilena konvensional dapat memicu osteolisis (pelarutan tulang) yang melonggarkan implan dalam jangka panjang. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>UHMWPE = Ultra-High-Molecular-Weight Polyethylene; XLPE = Highly Cross-Linked PE.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih pasangan gesek rendah. 2. Minimalkan kekasaran permukaan bola R_a kurang dari 0,05 mikrometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan polietilena ikat-silang tinggi (XLPE) dengan bola keramik alumina atau zirkonia mampu memangkas laju keausan hingga lebih dari 50% dibanding pasangan logam/PE lama. Sebutkan satu kelemahan utama pasangan keramik/keramik.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tribologi medis tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar ke metalurgi implan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan kekuatan batang implan tanpa memperhatikan keausan bola sendi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Material Implan: Titanium, Co-Cr, dan Pelapis Hidroksiapatit</h2></summary>
<p><strong>Catatan:</strong> Membahas metalurgi, standar ASTM/ISO, dan proses pelapisan permukaan pada implan ortopedi modern.</p>
  <details>
  <summary><h3>A. Paduan Ti-6Al-4V ELI dan standar ASTM F136</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Paduan Ti-6Al-4V ELI dan standar ASTM F136.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa komposisi kimia, struktur alfa-beta, dan alasan pembatasan ketat atom interstisial oksigen.</p>
  <h4>Poin bahasan</h4><p>Grade ELI (Extra Low Interstitial) membatasi kadar oksigen maksimum 0,13% untuk mempertahankan keuletan dan ketangguhan retak pada beban siklik. (Wagner et al., 2020; ASTM F136; ISO 5832-3)</p>
  <h4>Definisi &amp; notasi</h4><p>Al (5,5-6,5% penstabil alfa); V (3,5-4,5% penstabil beta); O max 0,13%; H max 0,012%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan penunjukan standar ASTM F136 (wrought) atau ASTM F3001 (AM). 2. Verifikasi batas kimia dan sifat tarik arah longitudinal/transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang tempa Ti-6Al-4V ELI anil, kekuatan tarik minimum tipikal mencapai ~860 MPa dengan kekuatan luluh ~795 MPa dan elongasi ~10%. Jelaskan mengapa kelebihan oksigen menurunkan ketangguhan retak titanium.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada paduan tempa ortopedi sesuai standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2C ke spesifikasi bahan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan Ti-6Al-4V Grade 5 industri umum dengan Ti-6Al-4V ELI implan medis.</p>
  </details>
  <details>
  <summary><h3>B. Paduan kobalt-kromium (Co-Cr-Mo) untuk permukaan aus</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Paduan kobalt-kromium (Co-Cr-Mo) untuk permukaan aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan kekerasan dan ketahanan aus paduan Co-Cr-Mo cor maupun tempa.</p>
  <h4>Poin bahasan</h4><p>Karbida kromium halus dalam matriks Co-Cr memberi ketahanan aus dan kekuatan tinggi untuk kepala bola sendi dan komponen lutut. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM F75 (cor) vs ASTM F1537 (tempa); matriks FCC/HCP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Co-Cr-Mo di zona kontak gesek tinggi. 2. Gunakan titanium di batang yang menancap ke tulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi kepala Co-Cr-Mo berdiameter 32 mm pada batang Ti-6Al-4V memadukan kekerasan permukaan gesek dengan modulus batang yang lebih rendah. Mengapa paduan Co-Cr-Mo lebih sulit dikerjakan dengan mesin bubut dibanding titanium?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada peran fungsional komponen sendi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan titanium Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Co-Cr-Mo untuk seluruh batang bila risiko stress shielding tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pelapis bioaktif hidroksiapatit (HA)</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Pelapis bioaktif hidroksiapatit (HA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan proses penyemprotan plasma termal HA untuk mempercepat pengikatan tulang tanpa semen.</p>
  <h4>Poin bahasan</h4><p>Hidroksiapatit Ca10(PO4)6(OH)2 menyerupai mineral tulang alami sehingga mempercepat osteointegrasi pada minggu-minggu awal pasca-operasi. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal lapisan tipikal 50 hingga 100 mikrometer; kekuatan ikat geser/tarik substrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kasarkan permukaan Ti (grit blasting). 2. Semprotkan plasma HA secara terkontrol. 3. Uji kristalinitas dan daya rekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Plasma spraying berisiko menguraikan sebagian fasa HA kristalin menjadi fasa amorf yang lebih cepat larut dalam cairan tubuh. Mengapa kekuatan adhesi antara lapisan HA dan logam titanium menjadi titik kritis keberhasilan implan?</p>
  <h4>Batas Cakupan</h4><p>Konsep rekayasa permukaan implan dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan definisi bioaktif Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelapis HA yang lebih tebal (500 mikrometer) selalu lebih kuat dan tahan lama.</p>
  </details>
  <details>
  <summary><h3>D. Keramik oksida Al2O3 dan ZTA pada kepala sendi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Keramik oksida Al2O3 dan ZTA pada kepala sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau sifat sangat keras, tahan korosi, dan risiko patah getas keramik medis.</p>
  <h4>Poin bahasan</h4><p>Komposit alumina diperkuat zirkonia (ZTA) meningkatkan ketangguhan retak K_Ic dibanding alumina murni tanpa kehilangan ketahanan ausnya. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>K_Ic Al2O3 ≈ 3 hingga 4 MPa·m^1/2; ZTA ≈ 5 hingga 6 MPa·m^1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tidak ada cacat pori mikro lewat pemadatan HIP. 2. Uji bukti (proof testing) setiap kepala bola sebelum pengemasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Proses Hot Isostatic Pressing (HIP) menutup sisa pori internal sehingga meningkatkan kekuatan lentur keramik kepala sendi secara signifikan. Sebutkan satu alasan mengapa keramik tidak dipakai untuk batang implan panjang.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan keramik struktural medis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan gesek Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menjatuhkan atau membenturkan bola keramik pada logam keras saat pemasangan.</p>
  </details>
  <details>
  <summary><h3>E. Manufaktur aditif (EBM/LPBF) untuk implan berpori</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Manufaktur aditif (EBM/LPBF) untuk implan berpori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pencetakan 3D struktur kisi berpori Ti-6Al-4V untuk menyesuaikan modulus dan merangsang pertumbuhan tulang.</p>
  <h4>Poin bahasan</h4><p>Pori saling terhubung berukuran 300 hingga 600 mikrometer memudahkan vaskularisasi sekaligus menurunkan modulus efektif mendekati tulang trabekular. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM F3001 (serbuk Ti-6Al-4V ELI untuk AM); porositas 50 hingga 70%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kendalikan distribusi ukuran serbuk dan oksigen. 2. Lakukan stress relief dan HIP. 3. Bersihkan sisa serbuk lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur kisi titanium berpori dapat menurunkan modulus efektif dari 110 GPa menjadi sekitar 15 hingga 25 GPa sehingga mengurangi stress shielding secara dramatis. Sebutkan satu risiko fatal jika sisa serbuk logam lepas tertinggal di dalam pori implan.</p>
  <h4>Batas Cakupan</h4><p>Menyinggung standar AM khusus tanpa rincian mesin.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian integritas Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap spesifikasi ASTM F136 tempa langsung berlaku untuk produk cetak 3D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bilah Turbin Gas: Tantangan Suhu Ekstrem dan Rangkak</h2></summary>
<p><strong>Catatan:</strong> Membahas kondisi operasi mesin jet/pembangkit listrik, mekanisme rangkak, dan parameter Larson-Miller.</p>
  <details>
  <summary><h3>A. Profil suhu dan tegangan sentrifugal pada bilah turbin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Profil suhu dan tegangan sentrifugal pada bilah turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan tarik sentrifugal dasar pada akar bilah turbin berputar cepat.</p>
  <h4>Poin bahasan</h4><p>Bilah turbin tahap pertama berputar ribuan rpm di aliran gas 1400 hingga 1600 °C sambil menahan gaya sentrifugal besar di akar bilah. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_c ≈ rho × omega^2 × r_rata × L_bilah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah kecepatan putar rpm ke rad/s. 2. Hitung tegangan tarik rata-rata di pangkal bilah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bilah nikel (rho = 8500 kg/m^3), L = 0,10 m, jari-jari rata-rata r = 0,30 m pada 10.000 rpm (omega = 1047 rad/s): sigma_c ≈ 8500 × (1047)^2 × 0,30 × 0,10 ≈ 280 MPa. Hitung sigma_c jika kecepatan putar naik menjadi 12.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi penampang seragam; bilah nyata meruncing (tapered).</p>
  <h4>Keterkaitan</h4><p>Pembuka rangkaian bilah turbin (Bab 4-6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya aerodinamika gas selalu lebih besar dari gaya sentrifugal putaran.</p>
  </details>
  <details>
  <summary><h3>B. Deformasi rangkak (creep) di atas 0,4 T_m</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Deformasi rangkak (creep) di atas 0,4 T_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tiga tahap kurva rangkak (primer, sekunder, tersier) dan batas regangan desain.</p>
  <h4>Poin bahasan</h4><p>Pada suhu di atas 0,4 kali titik lebur mutlak (Kelvin), logam melar perlahan secara permanen di bawah beban tetap hingga patah. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>epsilon_dot_s = A × sigma^n × exp(-Q_c / RT).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi laju rangkak tunak tahap sekunder. 2. Tetapkan batas regangan total (misal max 1%) agar ujung bilah tidak bergesekan dengan casing.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bilah sepanjang 100 mm mengalami regangan rangkak 1%, panjangnya bertambah 1 mm sehingga celah ujung bilah (tip clearance) dapat hilang. Jelaskan mengapa tahap rangkak tersier wajib dihindari selama masa pakai mesin.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme rangkak makro dasar.</p>
  <h4>Keterkaitan</h4><p>Landasan untuk analisis umur Larson-Miller Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Merancang komponen turbin hanya dari kurva uji tarik suhu kamar.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Larson-Miller (LMP) untuk prediksi umur</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Parameter Larson-Miller (LMP) untuk prediksi umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan LMP untuk menukar waktu uji panjang dengan kenaikan suhu uji laboratorium yang lebih singkat.</p>
  <h4>Poin bahasan</h4><p>Hubungan LMP = T × (C + log t_r) memungkinkan estimasi umur pecah ribuan jam dari pengujian laboratorium ratusan jam. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>T dalam Kelvin; t_r = waktu pecah (jam); C ≈ 20 untuk banyak superalloy Ni.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai LMP pada kondisi uji lab. 2. Masukkan suhu operasi layanan untuk memecahkan perkiraan umur t_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu superalloy pecah dalam t_r = 100 jam pada 1273 K (C=20), maka LMP = 1273×(20+2) = 28.006. Pada suhu layanan lebih rendah 1173 K, log t_r = 28006/1173 - 20 = 3,87 sehingga t_r ≈ 7.413 jam. Hitung perkiraan umur jika T_operasi = 1123 K.</p>
  <h4>Batas Cakupan</h4><p>Alat ekstrapolasi teknik; hati-hati bila terjadi perubahan fasa baru pada umur panjang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan mekanisme rangkak Bab 4B secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam Celsius alih-alih Kelvin ke rumus Larson-Miller.</p>
  </details>
  <details>
  <summary><h3>D. Oksidasi panas dan korosi panas (hot corrosion)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Oksidasi panas dan korosi panas (hot corrosion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan serangan oksigen serta endapan garam sulfat dari bahan bakar pada suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Oksidasi membentuk kerak oksida pelindung tipis (Al2O3 atau Cr2O3), sedangkan garam Na2SO4 dapat melarutkan kerak pelindung tersebut. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Al2O3 (tahan di atas 1000 °C) vs Cr2O3 (tahan korosi sulfat 700-900 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis degradasi dominan berdasarkan suhu. 2. Pilih kandungan Al dan Cr yang sesuai serta pelapis bond coat.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin gas laut yang menghisap udara bergaram sangat rentan terhadap hot corrosion pada 800 °C sehingga membutuhkan kadar Cr lebih tinggi dibanding turbin darat udara bersih. Mengapa kerak Al2O3 dipilih untuk bilah terpanas mesin jet?</p>
  <h4>Batas Cakupan</h4><p>Ulasan degradasi kimia suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke desain pelapis TBC Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira suhu tinggi hanya mengancam kekuatan mekanik tanpa serangan lingkungan.</p>
  </details>
  <details>
  <summary><h3>E. Kelelahan termomekanis (TMF) saat start-stop</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Kelelahan termomekanis (TMF) saat start-stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan siklus beban mekanis dan suhu sefasa (in-phase) versus berlawanan fasa (out-of-phase).</p>
  <h4>Poin bahasan</h4><p>Setiap kali mesin dinyalakan dan dimatikan, perbedaan suhu antara tepi tipis dan inti tebal bilah memicu tegangan termal siklik. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>TMF = Thermomechanical Fatigue; LCF = Low-Cycle Fatigue.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rentang regangan termal alpha × Delta T. 2. Identifikasi lokasi konsentrasi tegangan pada lubang pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah turbin pembangkit listrik beban puncak (peaker plant) mengalami jauh lebih banyak siklus start-stop per tahun dibanding pembangkit beban dasar sehingga lebih rawan retak TMF. Sebutkan satu dampak lubang pendingin terhadap umur TMF.</p>
  <h4>Batas Cakupan</h4><p>Konsep kelelahan siklus rendah suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke metalurgi superalloy Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan beban turbin gas start-stop dengan mesin uji beban konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Superalloy Berbasis Nikel dan Kristal Tunggal</h2></summary>
<p><strong>Catatan:</strong> Membahas mikrostruktur gamma/gamma-prime, pengecoran terarah, dan menghilangkan batas butir.</p>
  <details>
  <summary><h3>A. Struktur dua fasa gamma dan gamma-prime</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Struktur dua fasa gamma dan gamma-prime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan anomalinya kekuatan superalloy Ni yang justru naik atau bertahan hingga ~800 °C.</p>
  <h4>Poin bahasan</h4><p>Presipitat teratur gamma-prime (Ni3Al, struktur L1_2) dalam matriks gamma FCC memaksa dislokasi bergerak berpasangan sehingga tahan geser pada suhu tinggi. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi volume gamma-prime optimal ≈ 60 hingga 70%; ukuran kuboid ~0,3 hingga 0,5 mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga komposisi Al/Ti untuk membentuk fraksi gamma-prime tinggi. 2. Kendalikan suhu solutioning dan aging agar morfologi kuboid seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Anomali tegangan luluh Ni3Al membuat bilah turbin tetap kaku saat suhu ruang bakar melonjak melampaui kemampuan baja tahan karat biasa. Jelaskan apa yang terjadi bila suhu operasi melampaui solvus gamma-prime (~1250 °C).</p>
  <h4>Batas Cakupan</h4><p>Metalurgi fisik superalloy dasar.</p>
  <h4>Keterkaitan</h4><p>Penerapan penguatan presipitasi lanjutan dari Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua logam pasti melunak secara monoton saat dipanaskan.</p>
  </details>
  <details>
  <summary><h3>B. Peran unsur paduan berat (Re, W, Ta, Co)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Peran unsur paduan berat (Re, W, Ta, Co).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi penambahan renium dan wolfram dalam memperlambat difusi rangkak.</p>
  <h4>Poin bahasan</h4><p>Unsur refraktori berat seperti Re dan W memperlambat difusi atom dan menstabilkan jaringan gamma-prime terhadap penggumpalan (rafting). (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Generasi 1 (tanpa Re) → Gen 2 (~3% Re) → Gen 3 (~6% Re).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Seimbangkan tambahan unsur berat untuk menghindari fasa TCP getas. 2. Pantau kenaikan biaya bahan baku dan densitas bilah.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan 3% renium pada superalloy generasi kedua meningkatkan kemampuan suhu kerja sekitar 30 °C, tetapi menaikkan biaya paduan secara tajam. Sebutkan satu risiko negatif jika kadar unsur refraktori ditambahkan terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan komposisi paduan tingkat rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan harga renium ke analisis LCC Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan unsur refraktori sebanyak mungkin tanpa memedulikan fasa getas TCP.</p>
  </details>
  <details>
  <summary><h3>C. Evolusi coran: equiaxed, columnar, hingga kristal tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Evolusi coran: equiaxed, columnar, hingga kristal tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan penghapusan batas butir transversal untuk memperpanjang umur rangkak.</p>
  <h4>Poin bahasan</h4><p>Batas butir yang tegak lurus sumbu tegangan menjadi jalur utama kavitasi rangkak dan geser batas butir pada suhu tinggi. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>EQ (equiaxed) → DS (directionally solidified) → SX (single crystal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan cetakan spiral (grain selector) untuk memilih satu orientasi kristal [001]. 2. Verifikasi tidak ada cacat butir menyimpang lewat XRD Laue.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah kristal tunggal (SX) tidak membutuhkan unsur penguat batas butir (C, B, Zr) sehingga titik lebur awal (solidus) naik sekitar 50 hingga 80 °C dibanding paduan polikristalin. Mengapa arah pertumbuhan kristal dipilih sepanjang sumbu [001]?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada hubungan proses cor dan sifat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penerapan konsep batas butir Buku 03 Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bilah kristal tunggal tidak memiliki dislokasi sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Cacat pengecoran dan pengujian integritas SX</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Cacat pengecoran dan pengujian integritas SX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali cacat freckle, sliver, dan porositas mikro serta cara mendeteksinya sebelum dirakit.</p>
  <h4>Poin bahasan</h4><p>Cacat orientasi kristal di atas batas toleransi (umumnya ~10° hingga 15°) atau inklusi keramik inti dapat memicu retak dini. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>NDT wajib: radiografi sinar-X (X-ray), penetrant (FPI), dan difraksi Laue.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa penyimpangan orientasi sumbu [001]. 2. Tolak atau evaluasi ulang bilah dengan porositas melebihi kriteria terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu bintik korosi/pori di akar bilah atau retak rambut dari proses pendinginan dapat membuat seluruh bilah bernilai tinggi ditolak inspeksi mutu. Sebutkan dua metode NDT yang lazim dipakai untuk memeriksa saluran pendingin dalam bilah.</p>
  <h4>Batas Cakupan</h4><p>Pengantar kendali mutu pengecoran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke standar pengujian Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi kristal sekunder pada perakitan bilah berpasangan.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan internal film dan batas kemampuan logam</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Pendinginan internal film dan batas kemampuan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana udara kompresor dialirkan melalui saluran rumit di dalam bilah untuk menurunkan suhu logam.</p>
  <h4>Poin bahasan</h4><p>Saluran pendingin serpentin dan lubang film cooling di permukaan menjaga suhu logam tetap di bawah suhu gas pembakaran. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu gas masuk ~1500 °C vs suhu logam ~1000 °C (selisih ratusan derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Seimbangkan jumlah udara pendingin agar tidak memboroskan efisiensi kompresor. 2. Gunakan pelapis penghalang termal (Bab 6) sebagai lapis perlindungan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan kombinasi pendinginan film internal dan TBC memungkinkan turbin modern beroperasi di atas titik lebur paduan logamnya sendiri. Sebutkan satu tantangan manufaktur utama dalam mencetak inti keramik saluran pendingin.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan integrasi termal-material.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar ke pelapis TBC Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap superalloy bekerja sendirian tanpa bantuan pendinginan udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pelapis Penghalang Termal (TBC) dan Bond Coat</h2></summary>
<p><strong>Catatan:</strong> Membahas sistem pelapis multilapis keramik-logam yang melindungi bilah turbin dari panas gas ekstrem.</p>
  <details>
  <summary><h3>A. Arsitektur empat lapis sistem TBC</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Arsitektur empat lapis sistem TBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi substrat superalloy, bond coat, lapisan oksida TGO, dan top coat keramik YSZ.</p>
  <h4>Poin bahasan</h4><p>Top coat keramik menurunkan gradien suhu, bond coat menyamakan ekspansi dan menyediakan aluminium, sedangkan TGO menjadi perekat alami sekaligus titik rawan lepas. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>TGO = Thermally Grown Oxide (Al2O3); YSZ = Yttria-Stabilized Zirconia (7-8 wt% Y2O3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun urutan lapisan dari dalam ke luar. 2. Hitung penurunan suhu Delta T pada top coat: Delta T = q_flux × t / k.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan fluks panas q = 1 MW/m^2, tebal top coat t = 250 mikrometer (2,5×10^-4 m), dan konduktivitas termal k = 1,5 W/(m·K), penurunan suhu mencapai Delta T = 10^6 × 2,5×10^-4 / 1,5 ≈ 167 °C. Hitung Delta T jika tebal lapisan dinaikkan menjadi 300 mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Model konduksi 1D tunak sederhana.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4D dan Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lapisan keramik TBC dapat ditempel langsung ke superalloy tanpa bond coat.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa YSZ (7 hingga 8% Y2O3) menjadi standar</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Mengapa YSZ (7 hingga 8% Y2O3) menjadi standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rendahnya konduktivitas termal, ketangguhan stabilisasi fasa t', dan koefisien ekspansi termal tinggi YSZ.</p>
  <h4>Poin bahasan</h4><p>Penambahan 7 hingga 8% berat Y2O3 menstabilkan fasa tetragonal (t') tahan transformasi martensitik merusak saat siklus pemanasan-pendinginan. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>k_YSZ ≈ 1 hingga 2 W/(m·K); alpha_YSZ ≈ 10×10^-6 K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari zirkonia murni yang retak saat transisi fasa 1170 °C. 2. Pantau batas sintering di atas ~1200 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspansi termal YSZ yang relatif mendekati superalloy nikel (~14×10^-6 K^-1) menekan tegangan geser saat mesin dinyalakan. Mengapa lapisan TBC berpori lebih unggul secara isolasi panas dibanding keramik padat?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan material pelapis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan struktur pori dan konduktivitas termal.</p>
  <h4>Kesalahan umum</h4><p>Memakai zirkonia murni tanpa penstabil yttria pada pelapis suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Proses deposisi APS versus EB-PVD</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Proses deposisi APS versus EB-PVD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan struktur pipih berpori (APS) dan struktur kolom (EB-PVD) beserta aplikasinya.</p>
  <h4>Poin bahasan</h4><p>EB-PVD menumbuhkan kolom vertikal tahan regangan termal tinggi untuk bilah berputar, sedangkan APS lebih murah untuk dinding ruang bakar. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>APS = Air Plasma Spray; EB-PVD = Electron Beam Physical Vapor Deposition.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih EB-PVD untuk komponen berputar bertegangan ekstrem. 2. Pilih APS untuk komponen statis berarea luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur kolom mikro pada EB-PVD membuka celah halus saat memuai sehingga lebih tahan pengelupasan (spallation) saat siklus termal cepat. Sebutkan satu alasan mengapa biaya proses EB-PVD jauh lebih mahal daripada APS.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan proses manufaktur pelapis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan proses semprot plasma Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelapis APS tebal di bilah turbin putar berkecepatan ekstrem tanpa uji siklus termal.</p>
  </details>
  <details>
  <summary><h3>D. Peran bond coat (MCrAlY atau Pt-Al) dan pertumbuhan TGO</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Peran bond coat (MCrAlY atau Pt-Al) dan pertumbuhan TGO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana ketebalan oksida Al2O3 yang terus tumbuh memicu tegangan tekan dan retak delaminasi.</p>
  <h4>Poin bahasan</h4><p>Bond coat memasok ion Al untuk menumbuhkan TGO tipis yang melindungi substrat, namun bila tebal TGO melampaui batas kritis (sekitar 5 hingga 10 mikrometer) risiko lepas melonjak. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>MCrAlY (M = Ni/Co); tebal kritis TGO ~5 hingga 10 mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau kinetika pertumbuhan parabolik oksida h^2 = k_p × t. 2. Jadwalkan inspeksi ulang atau pelapisan ulang sebelum mencapai tebal kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pertumbuhan TGO terlalu cepat akibat difusi belerang atau suhu melebihi desain, tegangan tekan saat pendinginan akan melontarkan lapisan YSZ lepas dari bilah. Jelaskan fungsi penambahan platina (Pt) pada bond coat aluminida.</p>
  <h4>Batas Cakupan</h4><p>Prinsip degradasi antarmuka pelapis.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke analisis kegagalan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lapisan TGO merupakan kotoran yang harus dihindari sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Serangan CMAS dan tren pelapis suhu lebih tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Serangan CMAS dan tren pelapis suhu lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal ancaman debu silikat cair (CMAS) yang menempel di bilah pesawat dan alternatif selain YSZ.</p>
  <h4>Poin bahasan</h4><p>Debu pasir gurun dan abu vulkanik melebur sekitar 1200 °C, meresap ke pori TBC, lalu membuatnya kaku dan retak saat mesin mendingin. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>CMAS = Calcium-Magnesium-Alumino-Silicate.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pelapis generasi baru (misal gadolinium zirconate) untuk suhu lebih tinggi. 2. Evaluasi ketahanan infiltrasi debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesawat yang sering mendarat di wilayah gurun mengalami penurunan umur TBC lebih cepat karena infiltrasi CMAS ke dalam celah kolom EB-PVD. Sebutkan satu alasan mengapa suhu gas di masa depan menuntut alternatif pengganti YSZ.</p>
  <h4>Batas Cakupan</h4><p>Gambaran tren mutakhir pelapis termal.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Bilah Turbin (Bab 4-6).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji TBC di udara laboratorium bersih tanpa mempertimbangkan kontaminan debu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bantalan Rel Kereta: Beban Kontak dan Baja Bainit</h2></summary>
<p><strong>Catatan:</strong> Membahas tegangan kontak Hertzian, kelelahan kontak gelinding (RCF), dan alasan keunggulan baja bainit modern.</p>
  <details>
  <summary><h3>A. Tegangan kontak Hertzian roda-rel</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Tegangan kontak Hertzian roda-rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsentrasi tegangan tekan sangat tinggi pada area kontak kecil antara roda baja dan kepala rel.</p>
  <h4>Poin bahasan</h4><p>Area kontak sebesar koin menanggung beban gandar puluhan ton sehingga menghasilkan tegangan kontak di atas 1 GPa tepat di bawah permukaan. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>p_0 = tekanan kontak maksimum Hertzian (GPa); kedalaman geser maksimum ≈ 0,78 × a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban gandar dan jari-jari kelengkungan roda/rel. 2. Evaluasi risiko luluh plastis bawah permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta barang beban berat (axle load 25 ton atau ~122 kN per roda) dapat memicu tegangan kontak puncak 1,2 hingga 1,5 GPa pada rel baja. Jelaskan mengapa retak sering berawal sedikit di bawah permukaan kontak, bukan selalu tepat di atas.</p>
  <h4>Batas Cakupan</h4><p>Konsep mekanika kontak makro tanpa penurunan penuh integral eliptik.</p>
  <h4>Keterkaitan</h4><p>Pembuka rangkaian Bantalan/Rel Kereta (Bab 7-9).</p>
  <h4>Kesalahan umum</h4><p>Merancang rel hanya memakai analisis tegangan lentur balok sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Kelelahan kontak gelinding (RCF) dan head checking</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Kelelahan kontak gelinding (RCF) dan head checking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fenomena retak mikro dangkal akibat gesekan gelinding-selip berulang di tikungan.</p>
  <h4>Poin bahasan</h4><p>Kombinasi beban normal besar dan traksi tangensial memicu deformasi plastis berulang (ratcheting) hingga lahir retak miring head checking dan spalling. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>RCF = Rolling Contact Fatigue; spalling = pelepasan serpihan logam permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau tanda retak halus berkala di sisi dalam rel tikungan. 2. Lakukan penggerindaan preventif sebelum retak merambat dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Rel di tikungan tajam kereta api mengalami laju RCF jauh lebih tinggi daripada rel lurus karena gaya lateral roda. Mengapa menggerinda lapisan atas tipis secara rutin justru memperpanjang umur pakai rel?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme kegagalan permukaan rel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke uji NDT Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua patah rel selalu berasal dari cacat pabrik internal.</p>
  </details>
  <details>
  <summary><h3>C. Baja perlit versus baja bainit tanpa karbida</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Baja perlit versus baja bainit tanpa karbida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketangguhan retak, kekerasan, dan ketahanan RCF antara baja perlit konvensional dan bainit modern.</p>
  <h4>Poin bahasan</h4><p>Baja bainit tanpa karbida (carbide-free bainite) memadukan bilah ferit halus dengan austenit sisa stabil yang bertransformasi menjadi martensit saat tertekan (efek TRIP). (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Bainit = struktur jarum ferit + film austenit sisa; efek TRIP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan nilai kekerasan (HB/HRC) dan ketangguhan impak Charpy. 2. Evaluasi ketahanan las sambungan rel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengerasan permukaan alami akibat efek TRIP membuat baja bainit modern tahan aus sekaligus jauh lebih ulet dibanding perlit berkadar karbon tinggi. Sebutkan satu alasan mengapa baja martensit getas tidak langsung dipakai untuk rel panjang.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan metalurgi mikrostruktur tingkat aplikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diagram TTT (rumpun metalurgi fisik) ke rel nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekerasan tinggi otomatis dengan ketahanan benturan roda kereta.</p>
  </details>
  <details>
  <summary><h3>D. Kebersihan baja dan bahaya inklusi non-logam</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Kebersihan baja dan bahaya inklusi non-logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran inklusi oksida/sulfida keras sebagai titik awal retak lelah di bawah permukaan.</p>
  <h4>Poin bahasan</h4><p>Inklusi Al2O3 kaku bertindak sebagai pemusat tegangan internal yang memicu retak lelah bawah permukaan pada tekanan kontak tinggi. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Degassing vakum; penilaian kebersihan inklusi standar ASTM E45.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kendalikan kadar oksigen total serendah mungkin saat peleburan. 2. Gunakan pengujian ultrasonik pabrik untuk menolak cacat besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan kadar inklusi oksida kasar terbukti meningkatkan umur lelah bantalan gelinding dan rel hingga berkali-kali lipat. Mengapa inklusi yang keras dan bersudut tajam lebih berbahaya daripada inklusi lunak bulat?</p>
  <h4>Batas Cakupan</h4><p>Konsep mutu peleburan baja bersih.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kontrol kualitas Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa komposisi kimia karbon/mangan tanpa memeriksa kebersihan inklusi.</p>
  </details>
  <details>
  <summary><h3>E. Bantalan gelinding (bearing) kereta dan baja 52100/bainit</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Bantalan gelinding (bearing) kereta dan baja 52100/bainit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau spesifikasi baja bantalan as roda kereta (baja krom karbon tinggi AISI 52100 dan bainit).</p>
  <h4>Poin bahasan</h4><p>Bantalan as roda membutuhkan kekerasan tinggi (~58 hingga 62 HRC) untuk menahan beban kontak sekaligus ketangguhan agar tidak pecah saat benturan sambungan rel. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 52100 (1% C, 1,5% Cr); L_10 = umur lelah (90% bertahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih austempering bainit bila diperlukan ketangguhan retak dan toleransi kontaminasi lebih tinggi. 2. Jaga pelumasan bebas air.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur kereta berkecepatan tinggi, kegagalan satu bantalan as roda akibat kelelahan atau pelumas kering dapat memicu panas berlebih dan anjloknya gerbong. Contoh terhitung: jika beban dinamis ekuivalen P diturunkan separuh (faktor 0,5) pada bantalan rol (p = 10/3), maka umur teoritis L_10 meningkat sebesar (2)^(10/3) ≈ 10,08 kali lipat. Hitung rasio peningkatan L_10 jika P diturunkan menjadi 0,8 kali semula.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sisi material bantalan kereta.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka strategi manufaktur Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelumasan hanya soal mengurangi panas tanpa pengaruh pada ketahanan lelah kontak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perlakuan Panas dan Rekayasa Permukaan Rel dan Bantalan</h2></summary>
<p><strong>Catatan:</strong> Membahas austempering, pendinginan terarah kepala rel, dan pengaruh tegangan sisa tekan.</p>
  <details>
  <summary><h3>A. Pendinginan terarah kepala rel (head-hardening)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Pendinginan terarah kepala rel (head-hardening).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proses pendinginan udara bertekanan pada kepala rel panas untuk memperoleh perlit sangat halus.</p>
  <h4>Poin bahasan</h4><p>Kepala rel yang keras tahan aus dipadukan dengan badan dan kaki rel yang lebih lunak namun tangguh menahan beban lentur dan getaran. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan kepala rel tipikal ~350 hingga 400 HBW.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Panaskan ulang atau gunakan panas sisa pengerolan. 2. Semprotkan pendingin terkontrol hanya pada kepala rel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak antar-lamela perlit yang sangat halus di kepala rel mampu menaikkan ketahanan aus hingga dua kali lipat dibanding rel pendinginan udara biasa. Mengapa kaki rel tidak ikut dikeraskan secara ekstrem?</p>
  <h4>Batas Cakupan</h4><p>Konsep perlakuan panas industri skala besar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan rel baja karbon tinggi dengan air cepat hingga terbentuk martensit getas.</p>
  </details>
  <details>
  <summary><h3>B. Austempering untuk memperoleh struktur bainit</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Austempering untuk memperoleh struktur bainit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan profil suhu penahanan isotermal di atas suhu M_s untuk menghasilkan bainit ulet.</p>
  <h4>Poin bahasan</h4><p>Pendinginan cepat ke bak garam atau penahanan terprogram (sekitar 220 hingga 350 °C) mencegah pembentukan perlit maupun martensit getas. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>M_s = suhu awal transformasi martensit; B_s = suhu awal bainit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Austenitisasi sempurna. 2. Quench cepat melewati hidung perlit ke zona bainit. 3. Tahan hingga transformasi tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan rel atau komponen suspensi yang menerima beban kejut, bainit hasil austempering memiliki ketangguhan impak jauh lebih baik dari martensit temper keras bertegangan serupa. Sebutkan satu kendala biaya proses austempering pada komponen sangat besar.</p>
  <h4>Batas Cakupan</h4><p>Prinsip praktis perlakuan panas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori TTT ke produksi bantalan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan penahanan terlalu cepat sehingga terbentuk martensit getas saat pendinginan akhir.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan sisa tekan dan shot peening</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Tegangan sisa tekan dan shot peening.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran tegangan sisa tekan permukaan dalam menghambat pembukaan dan perambatan retak lelah.</p>
  <h4>Poin bahasan</h4><p>Lapisan permukaan bertegangan tekan memaksa beban tarik luar bekerja lebih keras sebelum menghasilkan tegangan tarik netto. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_efektif = sigma_aplikasi + sigma_sisa (negatif untuk tekan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tembakkan bola baja kecil (shot peening) secara terkontrol. 2. Pastikan cakupan merata dan kedalaman terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila tegangan tarik puncak komponen adalah +300 MPa namun diberi tegangan sisa tekan -200 MPa di permukaan, tegangan netto pembuka retak turun menjadi +100 MPa. Sebutkan satu kondisi suhu tinggi yang dapat menghilangkan manfaat shot peening.</p>
  <h4>Batas Cakupan</h4><p>Konsep rekayasa tegangan sisa dasar.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi ketahanan lelah rel dan komponen turbin.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggerindaan agresif hingga menimbulkan panas lokal dan tegangan sisa tarik.</p>
  </details>
  <details>
  <summary><h3>D. Pengelasan sambungan rel dan risiko zona HAZ</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Pengelasan sambungan rel dan risiko zona HAZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perubahan mikrostruktur pada las termit dan las flash-butt di sepanjang jalur kereta.</p>
  <h4>Poin bahasan</h4><p>Zona pengaruh panas (HAZ) yang terlalu lunak akan cepat cekung (battered weld), sedangkan zona terlalu keras rawan retak getas. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>HAZ = Heat-Affected Zone; las flash-butt vs las termit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemanasan awal (preheating) dan pendinginan lambat terkendali. 2. Periksa setiap sambungan las memakai ultrasonik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kualitas las flash-butt yang terkontrol secara otomatis umumnya menghasilkan keandalan lelah jauh lebih baik dibanding las termit manual di lapangan. Jelaskan mengapa sambungan las merupakan titik paling sering mengalami patah rel.</p>
  <h4>Batas Cakupan</h4><p>Pengantar metalurgi las pada rel.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke inspeksi lapangan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan sambungan las rel panas dengan menyiramkan air langsung.</p>
  </details>
  <details>
  <summary><h3>E. Pelapisan keras dan manajemen gesekan jalan rel</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Pelapisan keras dan manajemen gesekan jalan rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi penggunaan pelumas modifikasi gesekan (friction modifier) untuk menekan keausan roda-rel.</p>
  <h4>Poin bahasan</h4><p>Mengontrol koefisien gesekan di rentang optimal menjaga traksi pengereman tetap aman sekaligus memangkas keausan dan kebisingan di tikungan. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>mu_optimal puncak rel ≈ 0,30 hingga 0,35; sisi gauge dilumasi lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan pelumas hanya pada sisi gauge tikungan tajam. 2. Hindari pelumas menyebar ke puncak rel agar jarak pengereman tidak memanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan friction modifier terukur di jaringan rel barang menurunkan konsumsi bahan bakar lokomotif dan memperpanjang jadwal penggantian rel. Sebutkan satu bahaya keselamatan jika pelumas berlebihan melapisi permukaan atas rel.</p>
  <h4>Batas Cakupan</h4><p>Prinsip tribologi sistem rel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar ke foil elektronik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan gemuk tebal sembarangan di seluruh permukaan kontak rel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Foil Elektronik: Tembaga Murni Tinggi untuk PCB dan Baterai</h2></summary>
<p><strong>Catatan:</strong> Membahas kebutuhan konduktivitas, kelenturan tekuk, dan proses elektrodeposisi foil tembaga ultra-tipis.</p>
  <details>
  <summary><h3>A. Peran foil tembaga pada PCB dan kolektor arus baterai</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Peran foil tembaga pada PCB dan kolektor arus baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kebutuhan foil tembaga pada papan sirkuit cetak (PCB) versus kolektor arus anoda baterai litium-ion.</p>
  <h4>Poin bahasan</h4><p>PCB memerlukan daya rekat tinggi ke substrat resin dan ketahanan etsa halus, sedangkan baterai memerlukan ketipisan ekstrem (6 hingga 10 mikrometer) dan keseragaman ketebalan. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>IACS = International Annealed Copper Standard (100% IACS = 5,8×10^7 S/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan ketebalan target (oz/ft^2 untuk PCB atau mikrometer untuk baterai). 2. Periksa syarat konduktivitas dan kuat tarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baterai kendaraan listrik, memangkas tebal foil tembaga dari 10 mikrometer menjadi 6 mikrometer mengurangi massa tembaga mati sebesar 40% dan menaikkan rapat energi sel. Contoh terhitung: massa 1 m^2 foil Cu (rho = 8960 kg/m^3) setebal 6 mikrometer (6×10^-6 m) adalah 8960 × 6×10^-6 = 0,0538 kg (53,8 g/m^2). Bandingkan dengan massa 1 m^2 foil setebal 10 mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Pengantar aplikasi elektronik dalam Buku 47.</p>
  <h4>Keterkaitan</h4><p>Membuka studi kasus keempat (Bab 9-10).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan spesifikasi foil tembaga atap bangunan dengan foil elektronik presisi.</p>
  </details>
  <details>
  <summary><h3>B. Tembaga murni tinggi (OFHC dan electrolytic tough pitch)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Tembaga murni tinggi (OFHC dan electrolytic tough pitch).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh pengotor terlarut (P, Fe, As, O) terhadap lonjakan resistivitas listrik tembaga.</p>
  <h4>Poin bahasan</h4><p>Atom pengotor yang larut dalam kisi tembaga menghamburkan elektron konduksi sehingga menurunkan %IACS secara drastis sesuai aturan Matthiessen. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Cu-OFHC (kemurnian 99,99%+) vs Cu-ETP (99,90%+).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Batasi kadar fosfor/besi pada tingkat ppm. 2. Gunakan proses pemurnian elektrolitik berstandar tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahan pengotor fosfor hanya 0,04% berat dalam tembaga dapat memangkas konduktivitas listriknya hingga lebih dari 20%. Jelaskan mengapa ketahanan hidrogen embrittlement menjadikan OFHC penting untuk komponen vakum dan elektronik khusus.</p>
  <h4>Batas Cakupan</h4><p>Prinsip hubungan kemurnian-konduktivitas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penguatan larutan padat Buku 03 Bab 12 secara terbalik.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengotor kecil di bawah 0,1% tidak pernah mengganggu konduktivitas listrik.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan foil ED (Electrodeposited) dan RA (Rolled Annealed)</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Perbedaan foil ED (Electrodeposited) dan RA (Rolled Annealed).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan mikrostruktur butir kolom (ED) versus butir equiaxed/pipih (RA) pada ketahanan tekuk.</p>
  <h4>Poin bahasan</h4><p>Foil ED dibuat dengan pelapisan listrik kontinu pada drum titanium sehingga ekonomis dan tipis, sedangkan foil RA unggul pada kelelahan lentur sirkuit fleksibel. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>ED = Electrodeposited foil; RA = Rolled Annealed foil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ED untuk PCB kaku dan sebagian besar baterai. 2. Pilih RA untuk kabel pita fleksibel (FPC) yang sering dilipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Foil RA mengalami pengerolan berulang dan anil sehingga menghasilkan tekstur kristal yang mampu ditekuk jutaan kali pada engsel layar lipat tanpa retak. Mengapa sisi kasar (matte side) foil ED menguntungkan untuk ikatan resin PCB?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan proses manufaktur foil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur butir ke ketahanan lelah Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan foil ED standar getas pada aplikasi engsel lipat berulang tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian kekasaran permukaan dan efek kulit (skin effect)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Pengendalian kekasaran permukaan dan efek kulit (skin effect).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sinyal frekuensi tinggi (5G/radar) menuntut foil tembaga ultra-halus.</p>
  <h4>Poin bahasan</h4><p>Pada frekuensi GHz, arus listrik hanya mengalir di kulit luar konduktor sehingga kekasaran permukaan foil memperpanjang jalur arus dan menaikkan rugi sinyal. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>delta_s = akar(2 × rho / (omega × mu_0)); frekuensi GHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kedalaman kulit delta_s pada frekuensi operasi. 2. Pilih foil low-profile (VLP/HVLP) bila R_z melampaui delta_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi 10 GHz, kedalaman kulit tembaga hanya sekitar 0,66 mikrometer sehingga puncak kekasaran 3 mikrometer menyebabkan rugi daya sisipan yang besar. Hitung kedalaman kulit pada 40 GHz (setengah dari 20 GHz atau 1/akar(4) dari 10 GHz).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan antarmuka material-elektromagnetik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik mesin/material ke elektronik modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan foil berkekasaran tinggi standar pada papan sirkuit radar 24 hingga 77 GHz.</p>
  </details>
  <details>
  <summary><h3>E. Perlakuan permukaan anti-oksidasi dan promosi adhesi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Perlakuan permukaan anti-oksidasi dan promosi adhesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau pelapisan penghalang tipis (seng, nikel, kromat/silan) agar tembaga tidak teroksidasi dan menempel kuat pada resin.</p>
  <h4>Poin bahasan</h4><p>Oksida tembaga rapuh dapat menyebabkan delaminasi papan PCB saat proses penyolderan suhu tinggi (~260 °C). (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Peel strength (N/mm); uji ketahanan solder (thermal shock).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aplikasikan lapisan pasivasi tipis bebas toksik. 2. Uji kekuatan kupas sebelum dan sesudah siklus panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan PCB berlapis banyak wajib menjaga kekuatan kupas foil tetap tinggi setelah melewati oven reflow berulang. Sebutkan satu dampak jika lapisan anti-oksidasi terlalu tebal pada jalur konduktor.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 dan mengantar ke manufaktur presisi Bab 10.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian keandalan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan gulungan foil tembaga telanjang di udara lembap tanpa kemasan kedap udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Integritas Foil Elektronik dan Kegagalan Mikro</h2></summary>
<p><strong>Catatan:</strong> Membahas kerutan, robekan, kelelahan lentur, dan ketahanan elektrokimia foil tembaga ultra-tipis.</p>
  <details>
  <summary><h3>A. Pengaruh kekasaran dan lubang jarum (pinhole)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Pengaruh kekasaran dan lubang jarum (pinhole).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cacat pinhole pada foil 6 mikrometer yang memicu kebocoran pelarut atau hubungan singkat baterai.</p>
  <h4>Poin bahasan</h4><p>Satu lubang mikro berdiameter beberapa mikrometer dapat menggagalkan satu gulungan panjang foil kolektor arus. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi cacat optik otomatis (AOI); batas jumlah pinhole per m^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pantau kebersihan larutan elektrolit plating. 2. Gunakan inspeksi kamera garis kontinu di akhir drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Standar produksi foil baterai otomotif menuntut nol cacat sobek dan kontrol ketat terhadap variasi ketebalan lintas lebar gulungan. Sebutkan satu alasan mengapa partikel debu dalam bak elektrolit memicu terbentuknya pinhole.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada cacat manufaktur foil.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9C ke kontrol keandalan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketebalan foil rata-rata aman tanpa memantau ketebalan minimum lokal.</p>
  </details>
  <details>
  <summary><h3>B. Kelelahan lentur dan struktur tekstur kristal</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Kelelahan lentur dan struktur tekstur kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana orientasi butir (tekstur kubus) memperpanjang umur tekuk sirkuit fleksibel.</p>
  <h4>Poin bahasan</h4><p>Retak lelah pada foil tipis merambat sangat cepat mengikuti batas butir bila tegangan tarik lokal terlalu tinggi. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>R = jari-jari tekuk minimum; epsilon_lentur ≈ t / (2×R).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung regangan permukaan luar saat foil ditekuk. 2. Pilih jari-jari tekuk lebih besar daripada batas lelah plastik.</p>
  <h4>Contoh &amp; latihan</h4><p>Foil setebal 12 mikrometer yang ditekuk pada jari-jari R = 1 mm mengalami regangan permukaan 12×10^-6 / (2×10^-3) = 0,6%, sudah melampaui batas elastis tembaga anil. Hitung regangan jika jari-jari tekuk diperbesar menjadi 3 mm.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi lentur elastis-geometris murni.</p>
  <h4>Keterkaitan</h4><p>Menerapkan mekanika lentur ke foil RA Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menekuk kabel fleksibel melewati lipatan tajam 180° tanpa penyangga radius.</p>
  </details>
  <details>
  <summary><h3>C. Korosi galvanik dan migrasi ion tembaga</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Korosi galvanik dan migrasi ion tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis risiko pertumbuhan dendrit tembaga (CAF) pada papan PCB lembap bertegangan tinggi.</p>
  <h4>Poin bahasan</h4><p>Di bawah kelembapan tinggi dan medan listrik searah, ion Cu dapat bermigrasi antar-jalur dan membentuk filamen penyebab korsleting. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>CAF = Conductive Anodic Filament; uji bias suhu-kelembapan (THB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan pelapis konformal tahan lembap. 2. Pastikan jarak rambat (creepage) antar-jalur memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan elektronik kendaraan listrik di ruang mesin lembap wajib lolos uji keandalan bias suhu 85 °C dan kelembapan 85% RH selama ribuan jam. Jelaskan mengapa sisa fluks solder dapat mempercepat migrasi tembaga.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan keandalan elektronik dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi degradasi kimia Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebersihan ionik papan setelah penyolderan selesai.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi termal dan delaminasi PCB berlapis banyak</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Ekspansi termal dan delaminasi PCB berlapis banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan koefisien ekspansi termal (CTE) tembaga terhadap resin FR-4 arah sumbu Z.</p>
  <h4>Poin bahasan</h4><p>Perbedaan CTE memicu tegangan geser di lubang berlapis (via) setiap kali perangkat mengalami siklus panas-dingin. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_Cu ≈ 17 ppm/K vs alpha_FR4 arah-Z ≈ 50 hingga 70 ppm/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih resin ber-CTE rendah untuk PCB frekuensi tinggi. 2. Verifikasi keandalan lubang via lewat uji thermal cycling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus -40 °C hingga +125 °C (Delta T = 165 K), selisih ekspansi sumbu Z sebesar 40 ppm/K menimbulkan regangan termal 0,66% di sepanjang dinding lubang via tembaga. Mengapa ketebalan pelapisan tembaga di dalam via sangat menentukan umur lelahnya?</p>
  <h4>Batas Cakupan</h4><p>Analisis regangan termal 1D sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip kelelahan termomekanis Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kecocokan CTE arah datar (X-Y) tanpa memeriksa sumbu ketebalan (Z).</p>
  </details>
  <details>
  <summary><h3>E. Rekayasa daur ulang tembaga elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Rekayasa daur ulang tembaga elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kemudahan pemulihan dan pemurnian ulang tembaga murni tinggi dari limbah PCB dan baterai.</p>
  <h4>Poin bahasan</h4><p>Tembaga dari foil dapat didaur ulang dengan pemurnian elektrolitik hingga kembali mencapai standar 99,99% tanpa kehilangan sifat konduktivitas. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Ekonomi sirkular; efisiensi energi daur ulang dibanding peleburan bijih primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan foil dari resin atau pengikat karbon secara mekanis/termal. 2. Lakukan elektrorefining untuk menghilangkan pengotor Fe/Al.</p>
  <h4>Contoh &amp; latihan</h4><p>Daur ulang tembaga menghemat porsi besar energi dibanding menambang dan melebur bijih sulfida berkadar rendah. Sebutkan satu tantangan pemisahan foil tembaga sangat tipis dari lembaran anoda grafit baterai bekas.</p>
  <h4>Batas Cakupan</h4><p>Menutup rangkaian Foil Elektronik (Bab 9-10).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke keberlanjutan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampur limbah foil Cu dengan baja/aluminium tanpa pemilahan magnetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Lintas Empat Ekosistem Material Maju</h2></summary>
<p><strong>Catatan:</strong> Menyandingkan mekanisme penguatan, mode gagal, suhu kerja, dan biaya dari keempat komponen Buku 47.</p>
  <details>
  <summary><h3>A. Matriks perbandingan sifat dan lingkungan kerja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Matriks perbandingan sifat dan lingkungan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan kuantitatif antara implan, bilah turbin, bantalan rel, dan foil elektronik.</p>
  <h4>Poin bahasan</h4><p>Keempat komponen beroperasi pada rentang suhu (-40 °C hingga 1500 °C), tegangan, dan prioritas keandalan yang kontras. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter utama: T_kerja, mekanisme gagal dominan, syarat permukaan, standar uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan setiap komponen ke sumbu suhu kerja vs tegangan. 2. Identifikasi kesamaan peran lapisan permukaan fungsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat kasus sama-sama memakai arsitektur ruah + permukaan: Ti + HA, Ni-SX + TBC, bainit + head-hardened, serta Cu + pasivasi tipis. Mengapa tidak ada satu pun material tunggal yang sanggup memenuhi semua persyaratan sekaligus?</p>
  <h4>Batas Cakupan</h4><p>Sintesis komparatif lintas kasus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira inovasi paling mahal (seperti kristal tunggal) pasti optimal untuk aplikasi suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Kesamaan strategi rekayasa permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Kesamaan strategi rekayasa permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pola umum bahwa permukaan sering menanggung beban berbeda dari inti komponen.</p>
  <h4>Poin bahasan</h4><p>Memisahkan tugas inti (menahan beban/aliran arus) dari tugas permukaan (biokompatibel/tahan panas/tahan aus/tahan oksidasi) memberi solusi paling efisien. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen berlapis (graded/coated system).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban inti vs beban permukaan. 2. Cocokkan koefisien ekspansi termal (CTE) dan kekuatan adhesi antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan lapisan permukaan (lepasnya HA, spallation TBC, spalling rel, delaminasi foil) sering terjadi akibat ketidakcocokan tegangan di antarmuka. Sebutkan dua sifat antarmuka yang wajib diuji pada semua sistem berlapis.</p>
  <h4>Batas Cakupan</h4><p>Prinsip desain lintas bidang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C, Bab 6D, Bab 8C, dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan tebal lapisan permukaan tanpa mempertimbangkan tegangan antarmuka.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan filosofi desain aman (fail-safe vs safe-life)</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Perbedaan filosofi desain aman (fail-safe vs safe-life).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komponen yang tidak boleh gagal sama sekali dari komponen yang diinspeksi berkala.</p>
  <h4>Poin bahasan</h4><p>Bilah turbin dan implan mengutamakan desain safe-life dengan faktor keselamatan ketat, sedangkan rel kereta menggabungkan inspeksi NDT berkala (damage-tolerant). (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Safe-life; damage-tolerant; interval inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan konsekuensi kegagalan. 2. Pilih strategi pemeliharaan (ganti sebelum retak vs deteksi dini retak).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu patahnya bilah turbin di udara dapat merusak seluruh mesin sehingga diuji dan diganti berdasarkan batas jam terbang tetap. Mengapa strategi deteksi ultrasonik berkala realistis untuk jaringan rel ribuan kilometer?</p>
  <h4>Batas Cakupan</h4><p>Konsep manajemen risiko keandalan rekayasa.</p>
  <h4>Keterkaitan</h4><p>Landasan bagi Bab 14 (NDT) dan Bab 15 (kegagalan).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan jadwal inspeksi visual longgar pada komponen kritis berputar cepat.</p>
  </details>
  <details>
  <summary><h3>D. Dampak kemurnian bahan baku pada kinerja ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Dampak kemurnian bahan baku pada kinerja ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi mengapa pengotor tingkat ppm sangat menentukan pada implan, superalloy, baja bantalan, dan foil Cu.</p>
  <h4>Poin bahasan</h4><p>Oksigen berlebih merapuhkan titanium, belerang merusak adhesi TBC, oksida kasar memicu retak bantalan, dan fosfor menurunkan konduktivitas tembaga. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>ppm = parts per million; peleburan vakum (VIM/VAR).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi satu pengotor paling berbahaya di tiap ekosistem. 2. Tetapkan proses pemurnian vakum yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan Vacuum Induction Melting (VIM) diikuti Vacuum Arc Remelting (VAR) menjadi syarat wajib bagi banyak paduan dirgantara dan implan untuk menekan gas terlarut serta inklusi. Sebutkan satu dampak langsung belerang pada bilah turbin berlapis TBC.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan lintas disiplin tentang metalurgi bersih.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 3A, Bab 5B, Bab 7D, dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menghemat biaya dengan membeli bahan baku daur ulang tak terkontrol untuk aplikasi kritis.</p>
  </details>
  <details>
  <summary><h3>E. Strategi manufaktur presisi dan penghematan limbah</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Strategi manufaktur presisi dan penghematan limbah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan proses dekat bentuk akhir (near-net-shape) terhadap pemesinan subtraktif tradisional.</p>
  <h4>Poin bahasan</h4><p>Untuk paduan mahal seperti titanium dan superalloy, pemotongan balok besar menghasilkan rasio buy-to-fly tinggi dan limbah mahal. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Buy-to-fly ratio = massa bahan awal / massa komponen jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio buy-to-fly pada proses tempa/mesin. 2. Evaluasi alternatif pengecoran presisi, MIM, atau manufaktur aditif.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila 10 kg batang titanium dipotong menjadi implan seberat 1 kg, rasio buy-to-fly mencapai 10:1. Jelaskan mengapa metode cetak 3D atau pengecoran presisi sangat menarik bagi industri dirgantara dan medis.</p>
  <h4>Batas Cakupan</h4><p>Orientasi ekonomi manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar ke desain &amp; pemilihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya pembuangan/pemesinan saat membandingkan harga bahan baku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bagaimana Memilih Material Maju secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Menyusun alur kerja terstruktur dari spesifikasi fungsi hingga prototipe siap uji.</p>
  <details>
  <summary><h3>A. Tahap 1: Menerjemahkan kebutuhan sistem ke spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Tahap 1: Menerjemahkan kebutuhan sistem ke spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pernyataan kebutuhan kabur menjadi batas numerik yang dapat diuji.</p>
  <h4>Poin bahasan</h4><p>Ganti istilah kualitatif seperti 'tahan lama' menjadi target terukur seperti 'tahan 20 juta siklus pada 3 kN di larutan NaCl 0,9%'. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Function, Constraints, Objectives, Free Variables.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi utama komponen. 2. Kuantifikasi semua batas suhu, beban, lingkungan, dan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menuliskan syarat 'tidak boleh meleleh di mesin jet' tidak cukup bagi perancang; syarat harus diperjelas menjadi suhu logam maksimum, tekanan gas, dan batas regangan rangkak 1% pada 10.000 jam. Buat satu contoh kendala kuantitatif untuk bantalan rel.</p>
  <h4>Batas Cakupan</h4><p>Metodologi desain rekayasa terstruktur.</p>
  <h4>Keterkaitan</h4><p>Memperdalam kerangka Ashby Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan material sebelum angka beban dan lingkungan layanan jelas.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Penyaringan kandidat dan matriks keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Tahap 2: Penyaringan kandidat dan matriks keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pembobotan kriteria (weighted matrix) untuk memilih 2 hingga 3 kandidat final.</p>
  <h4>Poin bahasan</h4><p>Setelah menyaring bahan yang gagal memenuhi kendala wajib, gunakan bobot objektif untuk menimbang indeks kinerja, biaya, dan kemudahan pasokan. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor total = jumlah (bobot_i × skor_i); jumlah bobot = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Eliminasi kandidat yang gagal pada satu saja kendala wajib. 2. Beri bobot dan skor terukur pada kandidat tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pemilihan material batang implan, Ti-6Al-4V unggul atas Co-Cr pada bobot modulus rendah namun perlu dievaluasi pada sambungan modular terhadap fretting. Lakukan uji sensitivitas dengan menggeser bobot biaya untuk melihat apakah peringkat berubah.</p>
  <h4>Batas Cakupan</h4><p>Metode pengambilan keputusan teknik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1B ke seleksi praktis.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penjumlahan skor tanpa terlebih dahulu mengeliminasi kandidat yang melanggar syarat keselamatan.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Memeriksa kompatibilitas proses manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Tahap 3: Memeriksa kompatibilitas proses manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kandidat terpilih benar-benar dapat dibentuk menjadi geometri yang dirancang secara ekonomis.</p>
  <h4>Poin bahasan</h4><p>Paduan super kuat yang tidak bisa dicor, ditempa, atau dimesin pada toleransi gambar kerja bukan kandidat layak. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>DFM = Design for Manufacturing; toleransi dan kekasaran permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah ukuran dan bentuk komponen sesuai kapasitas mesin (pengecoran, pemesinan, sintering, pelapisan). 2. Perkirakan biaya alat bantu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan keramik padat untuk bilah turbin berpendingin berlubang kecil rumit terhambat oleh kesulitan pemesinan dan kerapuhan tinggi terhadap benturan benda asing. Sebutkan satu alternatif desain yang sering diambil insinyur.</p>
  <h4>Batas Cakupan</h4><p>Integrasi material-proses.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11E ke kelayakan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Merancang komponen dari spesifikasi katalog tanpa berkonsultasi dengan insinyur manufaktur.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Validasi pemasok dan rantai pasok</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Tahap 4: Validasi pemasok dan rantai pasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahan baku memenuhi spesifikasi konsisten dari pemasok tepercaya yang tersertifikasi.</p>
  <h4>Poin bahasan</h4><p>Material maju sering memiliki pemasok terbatas di seluruh dunia sehingga risiko kelangkaan (single source) harus dimitigasi sejak awal. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Dual sourcing; audit mutu pemasok; MTC EN 10204 3.1/3.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kapasitas produksi pemasok dan stabilitas harga unsur kritis (misal Co, Re, Y). 2. Wajibkan sertifikat pengujian tertelusur.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketergantungan tinggi pada satu sumber unsur langka dapat memaksa desain ulang paduan saat terjadi gangguan geopolitik. Sebutkan satu cara mitigasi teknis terhadap kelangkaan unsur renium pada turbin darat.</p>
  <h4>Batas Cakupan</h4><p>Orientasi manajemen risiko rantai pasok material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D ke keputusan pengadaan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pemasok sanggup memasok paduan khusus berstandar medis/dirgantara secara mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5: Prototipe, iterasi, dan dokumentasi desain</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Tahap 5: Prototipe, iterasi, dan dokumentasi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum proses uji coba prototipe bertahap sebelum pelepasan produksi massal.</p>
  <h4>Poin bahasan</h4><p>Catatan seluruh keputusan pemilihan, pengecualian standar, dan hasil uji menjadi basis pertanggungjawaban jika terjadi kegagalan di lapangan. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Design Review; FMEA (Failure Mode and Effects Analysis).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun prototipe mewakili proses akhir. 2. Jalankan uji dipercepat. 3. Perbarui dokumen FMEA bila ditemukan mode gagal baru.</p>
  <h4>Contoh &amp; latihan</h4><p>FMEA untuk sambungan implan pinggul mencatat risiko fretting di taper, memperkirakan dampaknya, dan menetapkan uji verifikasi kekasaran serta gaya perakitan. Jelaskan mengapa prototipe cetak 3D belum tentu mewakili sifat komponen tempa massal.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 dan mengantar ke metode pengujian Bab 13.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian kualifikasi Bab 13-14.</p>
  <h4>Kesalahan umum</h4><p>Melepas desain ke produksi tanpa dokumentasi alasan pemilihan material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Material Maju: Destruktif dan Dipercepat</h2></summary>
<p><strong>Catatan:</strong> Membahas pengujian mekanik, kelelahan, rangkak, dan biokompatibilitas yang memvalidasi desain.</p>
  <details>
  <summary><h3>A. Uji tarik, impak, dan ketangguhan retak (K_Ic)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Uji tarik, impak, dan ketangguhan retak (K_Ic).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat deformasi kuasistatik dari ketahanan terhadap perambatan retak cepat.</p>
  <h4>Poin bahasan</h4><p>Untuk komponen kritis seperti rel dan implan, nilai kekuatan tarik tinggi harus didampingi ketangguhan retak memadai agar tidak patah mendadak. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E8 (tarik); ASTM E23 (Charpy); ASTM E399 (K_Ic).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih geometri spesimen standar sesuai tebal produk. 2. Laporkan suhu uji dan arah orientasi spesimen (L/T).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran K_Ic memastikan ukuran retak kritis a_c = (K_Ic / [Y×sigma])^2 / pi masih cukup besar agar dapat dideteksi saat inspeksi berkala. Contoh terhitung: untuk K_Ic = 50 MPa·m^1/2, sigma = 400 MPa, dan Y = 1,12, diperoleh a_c = (50 / [1,12 × 400])^2 / pi = (0,1116)^2 / 3,1416 ≈ 0,00397 m (3,97 mm). Hitung a_c apabila tegangan kerja dinaikkan menjadi 500 MPa.</p>
  <h4>Batas Cakupan</h4><p>Pengantar parameter uji standar; kalibrasi alat dibahas di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11C secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketangguhan Charpy selalu berbanding lurus dengan elongasi tarik.</p>
  </details>
  <details>
  <summary><h3>B. Uji kelelahan siklus tinggi dan rendah (S-N &amp; epsilon-N)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Uji kelelahan siklus tinggi dan rendah (S-N &amp; epsilon-N).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva S-N untuk komponen berbeban tinggi berfrekuensi cepat serta uji korosi-lelah.</p>
  <h4>Poin bahasan</h4><p>Batas lelah logam dapat turun drastis ketika diuji di dalam larutan garam fisiologis atau pada suhu tinggi dibanding udara kering ruang. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>R = sigma_min / sigma_max; batas ketahanan lelah pada 10^7 siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan media uji dengan lingkungan layanan asli. 2. Gunakan frekuensi uji cukup rendah pada uji korosi-lelah agar waktu reaksi korosi memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian implan pinggul menurut ISO 7206 dilakukan dalam kondisi beban siklik yang meniru aktivitas berjalan jutaan siklus. Mengapa mempercepat frekuensi uji korosi-lelah terlalu tinggi dapat memberikan hasil yang menyesatkan?</p>
  <h4>Batas Cakupan</h4><p>Konsep perancangan uji kelelahan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung kebutuhan Bab 2A dan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data uji lelah udara kering untuk komponen yang terendam air laut.</p>
  </details>
  <details>
  <summary><h3>C. Uji rangkak dan simulasi siklus termal</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Uji rangkak dan simulasi siklus termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pengaturan tungku uji rangkak suhu tinggi serta uji ketahanan pengelupasan TBC (thermal shock).</p>
  <h4>Poin bahasan</h4><p>Pengujian siklus pemanasan-pendinginan berulang mengevaluasi umur lelah TGO dan ketahanan spallation sistem pelapis turbin. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E139 (uji rangkak logam); burner rig test untuk TBC.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga kestabilan suhu tungku dalam toleransi ketat (+/- 2 °C). 2. Catat regangan terhadap waktu hingga pecah atau batas 1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyimpangan suhu uji rangkak sebesar +10 °C saja dapat memangkas waktu pecah spesimen hingga separuhnya. Jelaskan mengapa akurasi termokopel dan kalibrasi tungku (Buku 48) mutlak dibutuhkan pada uji rangkak.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Bab 4B-C dan Bab 6D ke praktik laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke akreditasi laboratorium Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi data uji rangkak pendek lintas dua orde besar waktu tanpa memantau perubahan fasa.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian biokompatibilitas (seri ISO 10993)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Pengujian biokompatibilitas (seri ISO 10993).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tahapan evaluasi keselamatan biologis material implan sebelum uji klinis.</p>
  <h4>Poin bahasan</h4><p>Evaluasi meliputi sitotoksisitas, sensitisasi, iritasi, hemokompatibilitas, dan respons implantasi jaringan sesuai kontak serta durasi pakai. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 10993-1 (kerangka evaluasi biologis alat kesehatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kategori kontak jaringan dan durasi (permanen di atas 30 hari). 2. Lakukan uji ekstrak kimia dari produk jadi setelah sterilisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan kecil pada cairan pembersih sisa pemesinan atau proses sterilisasi dapat membuat implan titanium murni gagal pada uji sitotoksisitas. Mengapa pengujian harus dilakukan pada produk akhir tersterilisasi, bukan sekadar bahan baku batang?</p>
  <h4>Batas Cakupan</h4><p>Orientasi regulasi alat kesehatan dasar; bukan panduan uji klinis medis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar material Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lolos uji tarik ASTM F136 otomatis membuktikan implan bebas risiko biologis.</p>
  </details>
  <details>
  <summary><h3>E. Validasi keausan dan tribologi (pin-on-disk / simulator)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Validasi keausan dan tribologi (pin-on-disk / simulator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan uji skrining sederhana dengan simulator sendi atau roda-rel skala penuh.</p>
  <h4>Poin bahasan</h4><p>Laju keausan sangat sensitif terhadap kekasaran, pelumas, beban, dan kecepatan sehingga uji skrining awal harus diikuti uji simulator representatif. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Laju keausan spesifik k = V_aus / (F × s) (mm^3/N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur kehilangan volume/massa secara presisi. 2. Identifikasi mekanisme aus (abrasif, adhesif, lelah, korosif) melalui SEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulator sendi pinggul bergerak dalam tiga dimensi dengan pelumas serum sapi untuk mendekati kondisi tubuh nyata. Contoh terhitung: jika volume aus V = 0,5 mm^3 pada gaya normal F = 100 N sepanjang jarak geser s = 1000 m, maka k = 0,5 / (100 × 1000) = 5,0×10^-6 mm^3/(N·m). Hitung k bila jarak geser diperpanjang menjadi 2500 m dengan volume aus 1,0 mm^3.</p>
  <h4>Batas Cakupan</h4><p>Prinsip uji tribologi tingkat aplikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2E dan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi koefisien gesek uji kering ke kondisi terlumasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Inspeksi Tak Merusak (NDT) dan Pemantauan Kondisi</h2></summary>
<p><strong>Catatan:</strong> Membahas metode inspeksi lapangan tanpa merusak komponen pada pesawat, rel kereta, dan perangkat produksi.</p>
  <details>
  <summary><h3>A. Pengujian ultrasonik (UT) untuk cacat internal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Pengujian ultrasonik (UT) untuk cacat internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara gelombang suara frekuensi tinggi memantul dari retak bawah permukaan rel atau porositas bilah.</p>
  <h4>Poin bahasan</h4><p>UT memungkinkan pemeriksaan cepat rel kereta terpasang memakai kereta inspeksi khusus maupun pengecekan sambungan las. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tipikal 1 hingga 10 MHz; pulsa-gema (pulse-echo); PAUT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Oleskan kuplan gel untuk transmisi gelombang. 2. Kalibrasi memakai blok standar cacat buatan. 3. Peta lokasi dan kedalaman cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta inspeksi ultrasonik memindai ribuan kilometer rel setiap tahun untuk menemukan retak internal melintang sebelum memicu patah rel katastrofik. Sebutkan satu kelemahan utama metode UT saat memeriksa komponen berpermukaan sangat kasar.</p>
  <h4>Batas Cakupan</h4><p>Pengantar metode NDT; detail sertifikasi operator tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan strategi damage-tolerant Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak ada pantulan gema berarti bebas 100% dari retak berorientasi sejajar berkas suara.</p>
  </details>
  <details>
  <summary><h3>B. Radiografi sinar-X dan CT industri</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Radiografi sinar-X dan CT industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan rongga internal, inklusi padat, dan ketebalan dinding saluran pendingin bilah turbin.</p>
  <h4>Poin bahasan</h4><p>CT scan industri merekonstruksi citra 3D bagian dalam komponen cetak 3D atau coran rumit tanpa memotongnya. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>X-ray 2D vs Computed Tomography (CT) 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan energi sinar-X dengan densitas dan tebal material. 2. Evaluasi batas resolusi deteksi pori terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi sinar-X memverifikasi ketebalan dinding tipis di dalam bilah turbin SX dan memastikan tidak ada sisa inti keramik yang menyumbat saluran pendingin. Mengapa retak pipih sempit sulit terdeteksi radiografi bila arahnya tegak lurus berkas sinar?</p>
  <h4>Batas Cakupan</h4><p>Gambaran teknis NDT radiografi; mengutamakan keselamatan radiasi sesuai regulasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji mutu SX Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan radiografi untuk mendeteksi retak rambut tanpa mempertimbangkan sudut orientasi.</p>
  </details>
  <details>
  <summary><h3>C. Uji penetrant cair (FPI) dan partikel magnetik (MPI)</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Uji penetrant cair (FPI) dan partikel magnetik (MPI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pemeriksaan cacat terbuka permukaan pada logam non-magnetik vs feromagnetik.</p>
  <h4>Poin bahasan</h4><p>FPI efektif mendeteksi retak permukaan pada titanium dan superalloy nikel, sedangkan MPI sangat cepat untuk rel dan poros baja feromagnetik. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>FPI = Fluorescent Penetrant Inspection; MPI = Magnetic Particle Inspection.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan permukaan dari oli/karat. 2. Terapkan penetran atau magnetisasi sesuai arah cacat yang dicari. 3. Inspeksi di bawah lampu UV/putih.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah turbin setelah masa terbang diperiksa memakai FPI berpendar di ruang gelap untuk menemukan retak lelah termomekanis halus di tepi depan. Mengapa MPI tidak dapat dipakai untuk memeriksa implan titanium atau bilah nikel?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan pemilihan cepat metode permukaan.</p>
  <h4>Keterkaitan</h4><p>Praktik lapangan rutin Bab 5D dan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap pembersihan oli permukaan sehingga retak tertutup tidak terbaca.</p>
  </details>
  <details>
  <summary><h3>D. Uji arus eddy (ECT) untuk permukaan dan pelapis</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Uji arus eddy (ECT) untuk permukaan dan pelapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan induksi elektromagnetik untuk mendeteksi retak dangkal dan mengukur tebal pelapis tipis.</p>
  <h4>Poin bahasan</h4><p>ECT bekerja cepat tanpa kuplan cair dan mampu memeriksa lapisan TBC tipis serta retak tepi roda/rel dari dekat. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman penetrasi arus eddy terbatas oleh efek kulit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan frekuensi eksitasi untuk mengatur kedalaman baca. 2. Kalibrasi terhadap ketebalan lapisan standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus eddy sering dipakai untuk mendeteksi retak rambut di bawah lapisan cat tipis tanpa harus mengupas seluruh cat komponen pesawat. Sebutkan satu kendala utama bila jarak sensor ke permukaan (lift-off) tidak konstan.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar elektromagnetik NDT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke efek kulit Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ECT untuk mencari retak sangat dalam di tengah batang baja tebal.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan kondisi kontinu (SHM)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Pemantauan kondisi kontinu (SHM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran dari inspeksi terjadwal menuju pemantauan sensor langsung saat operasi.</p>
  <h4>Poin bahasan</h4><p>Sensor suhu inframerah, getaran, dan pendeteksi panas bantalan rel (hot box detector) memberi peringatan dini sebelum terjadi kegagalan. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>SHM = Structural Health Monitoring; sensor pirometer/akustik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang sensor di titik kritis suhu/getaran. 2. Tetapkan ambang alarm berdasarkan data operasi normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Detektor kotak panas (hot box detector) di pinggir rel kereta mendeteksi kenaikan suhu bantalan as roda yang mulai rusak sehingga kereta dapat dihentikan sebelum as putus. Sebutkan satu tantangan menjaga keandalan sensor di lingkungan getaran tinggi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 dan mengantar ke analisis kegagalan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Membuka jembatan ke studi kasus kegagalan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu alarm tunggal tanpa jadwal perawatan pencegahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kegagalan Nyata dan Pelajaran Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Mempelajari pola kegagalan implan, bilah turbin, dan rel kereta untuk mencegah pengulangan kesalahan.</p>
  <details>
  <summary><h3>A. Metodologi analisis kegagalan (root cause analysis)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Metodologi analisis kegagalan (root cause analysis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah sistematis dari pelestarian bukti patah hingga identifikasi akar masalah.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan dimulai dari dokumentasi lapangan, makro-fraktografi, mikro-fraktografi SEM, uji kimia/kekerasan, hingga simulasi ulang kondisi operasi. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>RCA = Root Cause Analysis; ciri garis pantai (beach marks) &amp; striations (lelah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan membersihkan atau merapatkan permukaan patah. 2. Tentukan lokasi inisiasi retak dan moda gagal (getas, ulet, lelah, rangkak, korosi).</p>
  <h4>Contoh &amp; latihan</h4><p>Garis pantai melengkung konsentris pada permukaan patah lelah menunjuk langsung ke titik awal retak seperti takik tajam atau inklusi oksida. Mengapa menyatukan kedua potongan patah secara paksa merusak bukti SEM?</p>
  <h4>Batas Cakupan</h4><p>Pengantar prinsip forensik material dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13-14 ke pembelajaran kegagalan.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan bahan baku sebelum memeriksa kondisi beban berlebih atau salah perakitan.</p>
  </details>
  <details>
  <summary><h3>B. Pelajaran kegagalan implan: korosi fretting dan osteolisis</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Pelajaran kegagalan implan: korosi fretting dan osteolisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kasus pelonggaran implan akibat partikel aus polietilena dan korosi celah taper.</p>
  <h4>Poin bahasan</h4><p>Temuan kegagalan historis mendorong peralihan dari PE konvensional ke XLPE serta peningkatan toleransi sambungan kerucut modular. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Aseptic loosening; metallosis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi integritas permukaan aus dan sambungan taper pada implan revisi. 2. Terapkan kontrol kekasaran dan pasangan material teruji.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kasus revisi sendi logam-ke-logam (metal-on-metal) generasi lama terjadi akibat pelepasan ion Co/Cr berlebih yang memicu reaksi jaringan merugikan. Sebutkan satu alasan mengapa uji simulator laboratorium wajib diikuti pemantauan pasca-pasar.</p>
  <h4>Batas Cakupan</h4><p>Studi pelajaran desain historis (edukasi teknik).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2D-E dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap desain baru tanpa catatan panjang lapangan otomatis bebas dari masalah jangka panjang.</p>
  </details>
  <details>
  <summary><h3>C. Pelajaran kegagalan bilah turbin: TGO, CMAS, dan resonansi</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Pelajaran kegagalan bilah turbin: TGO, CMAS, dan resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis faktor pemicu spallation TBC, panas berlebih lokal, dan getaran resonansi bilah.</p>
  <h4>Poin bahasan</h4><p>Penyumbatan lubang pendingin kecil oleh debu dapat menaikkan suhu logam lokal ratusan derajat dan memicu rangkak serta lepasnya bilah dalam waktu singkat. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Foreign Object Damage (FOD); over-temperature creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemeriksaan endoskopi (borescope) rutin pada saluran pendingin. 2. Pastikan filtrasi udara masuk sesuai kondisi lokasi operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Retak kecil akibat benturan batu/pasir (FOD) di tepi bilah bertindak sebagai takik tajam yang menurunkan umur lelah siklus tinggi secara drastis. Mengapa penyumbatan satu lubang pendingin sangat berbahaya bagi bilah turbin?</p>
  <h4>Batas Cakupan</h4><p>Pelajaran keandalan turbin gas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kerusakan satu bilah dapat diabaikan tanpa memeriksa dampak serpihan ke bilah hilir.</p>
  </details>
  <details>
  <summary><h3>D. Pelajaran kegagalan rel: patah getas dan inklusi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Pelajaran kegagalan rel: patah getas dan inklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau pelajaran insiden rel patah akibat retak kelelahan kontak (gauge corner cracking) yang tak terdeteksi.</p>
  <h4>Poin bahasan</h4><p>Kasus patah rel serius menegaskan pentingnya batas interval penggerindaan preventif, kebersihan baja, dan pengawasan ultrasonik sambungan las. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi dari retak dangkal ke patah getas melintang pada cuaca dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kombinasi suhu lingkungan rendah (penurunan ketangguhan) dan pertumbuhan retak RCF. 2. Perketat jadwal inspeksi di tikungan beban berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cuaca sangat dingin, ketangguhan retak baja karbon turun sehingga retak kritis a_c mengecil dan rel dapat patah tiba-tiba saat dilalui rangkaian kereta berat. Jelaskan mengapa penggerindaan kepala rel berkala menurunkan risiko tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pelajaran keselamatan perkeretaapian.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7-8 dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian rel berretak parah demi penghematan anggaran jangka pendek.</p>
  </details>
  <details>
  <summary><h3>E. Budaya belajar dari kegagalan dan standar keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Budaya belajar dari kegagalan dan standar keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan dokumentasi transparan dan pembaruan standar industri setelah investigasi kegagalan.</p>
  <h4>Poin bahasan</h4><p>Banyak standar ASTM, ISO, dan pedoman penerbangan lahir langsung dari pelajaran penyelidikan kegagalan masa lalu. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Post-mortem engineering review; pembaruan standar berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat akar masalah tanpa mencari kambing hitam. 2. Terjemahkan temuan menjadi pembaruan batas uji atau prosedur inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kewajiban pelaporan insiden di industri dirgantara dan alat kesehatan menciptakan basis data global yang terus menaikkan tingkat keselamatan generasi produk berikutnya. Sebutkan satu alasan mengapa standar teknis harus selalu diperiksa edisi terbarunya.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar ke tren masa depan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menekankan etika profesi rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan catatan kegagalan internal sehingga tim lain mengulangi kesalahan serupa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keberlanjutan, Regulasi, dan Daur Ulang Material Maju</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi jejak karbon, ketersediaan unsur kritis, dan tantangan ekonomi sirkular paduan tinggi.</p>
  <details>
  <summary><h3>A. Unsur kritis (critical raw materials) pada material maju</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Unsur kritis (critical raw materials) pada material maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko pasokan unsur seperti kobalt, renium, niobium, dan yttrium.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi penambangan unsur langka di sedikit negara menciptakan kerentanan harga dan pasokan bagi turbin serta alat kesehatan. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>CRM = Critical Raw Materials; risiko pasokan geopolitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan ketergantungan paduan terhadap CRM. 2. Kaji strategi substitusi atau pemulihan dari limbah.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan ketergantungan kobalt pada paduan tertentu serta program daur ulang serbuk dan bilah superalloy bekas kini menjadi prioritas besar produsen turbin. Sebutkan satu alasan mengapa pemulihan renium dari bilah turbin bekas sangat menguntungkan.</p>
  <h4>Batas Cakupan</h4><p>Orientasi ekonomi dan keberlanjutan material.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai kelimpahan kerak bumi tanpa melihat hambatan pengolahan dan geopolitik.</p>
  </details>
  <details>
  <summary><h3>B. Jejak energi primer (embodied energy) titanium dan superalloy</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Jejak energi primer (embodied energy) titanium dan superalloy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi produksi titanium (proses Kroll) terhadap baja dan aluminium.</p>
  <h4>Poin bahasan</h4><p>Pembuatan spons titanium memerlukan energi jauh lebih tinggi dibanding baja, namun penghematan berat pesawat sepanjang puluhan tahun dapat mengimbanginya. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Embodied energy (MJ/kg); break-even penggunaan energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total energi produksi vs energi yang dihemat selama masa pakai. 2. Hindari memakai titanium berlebih pada komponen statis tak peka berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Titanium memiliki energi terkandung di atas ~300 MJ/kg (jauh di atas baja ~25 MJ/kg), tetapi pada mesin jet penghematan bahan bakar selama puluhan ribu jam terbang menutupi biaya energi awalnya. Jelaskan kapan penggunaan titanium justru tidak ramah lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Analisis siklus hidup kualitatif-kuantitatif dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1F dari perspektif energi.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim material lebih ringan selalu otomatis memiliki jejak karbon total lebih rendah.</p>
  </details>
  <details>
  <summary><h3>C. Daur ulang superalloy dan pemisahan pelapis TBC</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Daur ulang superalloy dan pemisahan pelapis TBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tantangan pemisahan lapisan keramik dan bond coat sebelum peleburan ulang bilah turbin.</p>
  <h4>Poin bahasan</h4><p>Pencampuran kontaminan keramik atau oksida pada lelehan superalloy baru dapat merusak sifat rangkak secara fatal. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>Strip-coating; peleburan ulang vakum terkontrol (VAR/VIM).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kupas pelapis TBC dan oksida secara mekanis/kimia. 2. Verifikasi komposisi unsur jejak sebelum dicampur ulang ke charge baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah turbin bekas bernilai tinggi karena kandungan Ni, Co, Ta, dan Re, tetapi harus melewati pembersihan ketat sebelum masuk tanur vakum. Sebutkan satu akibat jika pengotor oksigen dan nitrogen lolos ke dalam coran baru.</p>
  <h4>Batas Cakupan</h4><p>Aspek ekonomi sirkular superalloy.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5-6 ke daur ulang.</p>
  <h4>Kesalahan umum</h4><p>Melebur ulang bilah turbin berlapis keramik secara langsung tanpa tahap pembersihan lapisan.</p>
  </details>
  <details>
  <summary><h3>D. Sterilisasi, keamanan, dan akhir pakai implan</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Sterilisasi, keamanan, dan akhir pakai implan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau regulasi ketat bahwa implan bekas eksplantasi tidak dipakai ulang secara langsung dan cara pengelolaan limbah medisnya.</p>
  <h4>Poin bahasan</h4><p>Implan bekas yang telah mengalami jutaan siklus lelah dan terpapar jaringan biologis wajib ditangani sebagai limbah medis sesuai regulasi sebelum potensi daur ulang logam. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Limbah infeksius; dekontaminasi; regulasi alat kesehatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ikuti protokol biohazard rumah sakit. 2. Prioritaskan perbaikan desain umur panjang dibanding pemakaian ulang implan bekas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelelahan tak terlihat dan potensi korosi mikro pada batang implan yang telah terpasang 15 tahun membuatnya tidak aman ditanam ulang pada pasien lain. Sebutkan satu cara industri alat kesehatan mengurangi limbah logam selama tahap produksi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada regulasi dan keselamatan umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 dan Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan penggunaan ulang implan logam penahan beban antar-pasien.</p>
  </details>
  <details>
  <summary><h3>E. Standar lingkungan dan kepatuhan produk masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Standar lingkungan dan kepatuhan produk masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali arah pembatasan zat berbahaya (RoHS, REACH) dan kewajiban paspor produk digital.</p>
  <h4>Poin bahasan</h4><p>Industri elektronik dan manufaktur berat semakin diwajibkan melacak asal material, kandungan zat terlarang, serta instruksi daur ulang. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>RoHS (pembatasan Pb, Cd, Cr6+); paspor produk digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa daftar zat terbatas pada negara tujuan pasar. 2. Dokumentasikan komposisi kimia paduan dan pelapis secara lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Peralihan pasivasi kromat heksavalen (Cr6+) menuju pelapis bebas kromat yang lebih aman pada foil elektronik dan komponen logam menjadi contoh nyata dorongan regulasi. Sebutkan satu manfaat utama pelacakan komposisi bahan bagi pabrik daur ulang.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 dan mengantar ke tren masa depan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Membuka konteks industri modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembatasan kimia negara tujuan saat merancang pelapis permukaan baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Masa Depan Aplikasi Material Maju</h2></summary>
<p><strong>Catatan:</strong> Meninjau inovasi generasi berikut untuk implan, turbin hidrogen/CMC, perkeretaapian, dan elektronik.</p>
  <details>
  <summary><h3>A. Biomaterial masa depan: beta-Ti modulus rendah dan logam terdegradasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Biomaterial masa depan: beta-Ti modulus rendah dan logam terdegradasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal paduan beta-titanium tanpa V/Al dan paduan magnesium yang larut bertahap di tubuh.</p>
  <h4>Poin bahasan</h4><p>Paduan beta-Ti (misal Ti-Nb-Ta-Zr) menekan modulus mendekati ~60 GPa, sementara implan Mg dirancang mendukung patah tulang lalu larut setelah tulang sembuh. (Wagner et al., 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Paduan beta-Ti bebas unsur toksik; biodegradable Mg alloys.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi laju korosi terkontrol pada implan terdegradasi. 2. Bandingkan pengurangan stress shielding beta-Ti terhadap Ti-6Al-4V.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan implan pen tulang yang larut aman menghindari operasi kedua untuk melepas sekrup logam. Sebutkan satu tantangan utama pada paduan magnesium murni di dalam cairan tubuh.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan riset mutakhir biomaterial.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari Bab 2-3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua implan permanen pinggul cocok diganti logam terdegradasi.</p>
  </details>
  <details>
  <summary><h3>B. Turbin generasi berikut: CMC SiC/SiC dan bahan bakar hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Turbin generasi berikut: CMC SiC/SiC dan bahan bakar hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan bobot ringan dan tahan suhu tinggi komposit matriks keramik di atas 1200 °C.</p>
  <h4>Poin bahasan</h4><p>CMC SiC/SiC menurunkan bobot hingga dua pertiga dibanding superalloy Ni sekaligus memangkas kebutuhan udara pendingin secara besar-besaran. (Reed, 2006)</p>
  <h4>Definisi &amp; notasi</h4><p>CMC = Ceramic Matrix Composite; EBC = Environmental Barrier Coating.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pelapis EBC untuk melindungi SiC dari uap air bertekanan tinggi. 2. Evaluasi tantangan sambungan CMC ke piringan logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin berbahan bakar hidrogen, kandungan uap air gas buang lebih tinggi sehingga membutuhkan pelapis EBC yang tahan penguapan silika. Sebutkan satu keunggulan utama CMC dibanding keramik monolitik biasa.</p>
  <h4>Batas Cakupan</h4><p>Arah pengembangan turbin masa depan.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari Bab 4-6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka CMC dapat dipakai telanjang tanpa pelapis EBC di dalam uap air panas.</p>
  </details>
  <details>
  <summary><h3>C. Kereta api masa depan dan pemeliharaan prediktif AI</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Kereta api masa depan dan pemeliharaan prediktif AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pemanfaatan baja bainit generasi baru, rel tahan korosi pesisir, dan prediksi umur berbasis data sensor.</p>
  <h4>Poin bahasan</h4><p>Kombinasi sensor getaran/suara dan model pembelajaran mesin memungkinkan penggantian rel tepat sebelum memasuki fase kritis retak. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Predictive maintenance; digital twin jalur rel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Padukan data beban gandar aktual dengan riwayat inspeksi ultrasonik. 2. Prioritaskan penggerindaan di segmen paling rawan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan kereta cepat modern mengintegrasikan pemantauan suhu bantalan dan profil roda otomatis untuk mencegah gangguan operasional mendadak. Sebutkan satu syarat kualitas data agar model prediksi kegagalan tetap akurat.</p>
  <h4>Batas Cakupan</h4><p>Integrasi material dan digitalisasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menggantikan inspeksi fisik sepenuhnya hanya dengan model statistik tanpa kalibrasi lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Foil ultra-tipis dan elektronik berdaya tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Foil ultra-tipis dan elektronik berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan transisi menuju foil Cu di bawah 5 mikrometer dan substrat konduktif termal tinggi untuk kendaraan listrik.</p>
  <h4>Poin bahasan</h4><p>Semakin rapatnya daya elektronik menuntut keseimbangan antara ketipisan foil, kuat tarik agar tidak sobek di mesin gulung, serta pembuangan panas efisien. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Foil Cu 4 hingga 5 mikrometer; interkoneksi daya tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Optimalkan aditif elektroplating agar butir halus tetap kuat meski sangat tipis. 2. Periksa ketahanan terhadap siklus suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan foil ultra-tipis menaikkan kepadatan energi baterai EV sekaligus menuntut presisi tegangan tarik mesin gulung (roll-to-roll) jauh lebih ketat. Sebutkan satu risiko mekanik utama saat ketebalan foil turun di bawah 5 mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Tren manufaktur elektronik presisi.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari Bab 9-10.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan ketebalan foil tanpa menaikkan kekuatan tarik dan keuletan.</p>
  </details>
  <details>
  <summary><h3>E. Sinergi manufaktur aditif dan desain berbasis data</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Sinergi manufaktur aditif dan desain berbasis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana cetak 3D logam dan simulasi mempercepat kustomisasi implan pasien serta saluran pendingin turbin.</p>
  <h4>Poin bahasan</h4><p>Bentuk organik internal yang mustahil dibuat lewat pengecoran atau pemesinan kini dapat dioptimalkan secara komputasi untuk memaksimalkan kinerja. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi topologi; kualifikasi sertifikasi AM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Validasi sifat mekanik setiap orientasi bangun. 2. Pastikan keterulangan antar-mesin dan antar-batch serbuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Implan pinggul berstruktur kisi cetak 3D dapat disesuaikan persis dengan anatomi tulang pasien sambil meniru kekakuan tulang alami. Mengapa standar sertifikasi untuk produk cetak 3D membutuhkan verifikasi ekstra ketat dibanding tempa tradisional?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju sintesis akhir Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh inovasi modern Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap desain optimasi topologi otomatis lebih murah dan lebih kuat saat dicetak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ringkasan Rumpun dan Transisi ke Buku 48</h2></summary>
<p><strong>Catatan:</strong> Menyintesis pembelajaran seluruh rumpun Metalurgi Serbuk dan Material Maju serta menjembatani ke pengujian terakreditasi Buku 48.</p>
  <details>
  <summary><h3>A. Sintesis empat studi kasus material maju</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kerja serta standar acuan relevan pada bahasan Sintesis empat studi kasus material maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hubungan antara beban kerja, pemilihan paduan, rekayasa permukaan, dan standar uji dari keempat kasus.</p>
  <h4>Poin bahasan</h4><p>Keberhasilan komponen kritis menuntut keselarasan penuh antara mikrostruktur inti, perlindungan permukaan, ketertelusuran standar, dan strategi inspeksi. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 4 ekosistem: Implan, Turbin, Rel/Bantalan, Foil Cu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji pemahaman dengan menyebutkan paduan inti, lapisan permukaan, dan mode gagal utama untuk masing-masing dari empat kasus tanpa melihat catatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Implan (Ti-6Al-4V ELI + HA, kelelahan/fretting), bilah turbin (Ni-SX + TBC, rangkak/TGO), rel/bantalan (bainit/52100 + head-hardened, RCF/inklusi), dan foil (Cu murni tinggi + pasivasi, lelah lentur/skin effect). Susun satu rekomendasi perbaikan bila salah satu pelapis mengalami kegagalan antarmuka.</p>
  <h4>Batas Cakupan</h4><p>Sintesis penutup Buku 47.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghafal daftar material tanpa memahami alasan teknis di balik setiap lapisan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa penentuan material sebelum produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti verifikasi teknis dan risiko kesalahan praktis pada Daftar periksa penentuan material sebelum produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan sepuluh pertanyaan wajib yang harus dijawab insinyur sebelum menyetujui gambar kerja.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan mencakup kejelasan standar edisi terbaru, batas pengotor, kompatibilitas manufaktur, metode NDT, bukti uji lingkungan asli, dan rencana akhir pakai. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist desain material pra-produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi tiap butir checklist terhadap dokumen MTC dan rencana inspeksi mutu. 2. Tahan pelepasan produksi jika ada persyaratan keselamatan belum tervalidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu celah seperti melewatkan syarat batas oksigen 0,13% pada pesanan Ti-6Al-4V ELI dapat menyebabkan penolakan seluruh lot produksi bernilai tinggi. Sebutkan tiga butir paling krusial untuk komponen berputar berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis siap pakai.</p>
  <h4>Keterkaitan</h4><p>Merangkum metodologi Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani spesifikasi material generik tanpa nomor standar dan edisi.</p>
  </details>
  <details>
  <summary><h3>C. Menutup rumpun Metalurgi Serbuk dan Material Maju</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterkaitan prinsip desain dengan bukti terukur untuk Menutup rumpun Metalurgi Serbuk dan Material Maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan seluruh buku rumpun dari prinsip serbuk, kompaksi, sintering, material nano (Buku 46), hingga aplikasi makro (Buku 47).</p>
  <h4>Poin bahasan</h4><p>Dari serbuk mikro-nano hingga komponen bernilai keselamatan tinggi, mutu akhir selalu dikendalikan oleh komposisi, struktur mikro, cacat, dan proses termal. (Callister &amp; Rethwisch, 2018)</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai: Serbuk (36-38) → Sintering/HIP (39-40) → Paduan/Komposit/Nano (41-46) → Aplikasi (47).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan bagaimana proses HIP digunakan baik pada metalurgi serbuk umum maupun pada penutupan pori keramik kepala sendi Buku 47.</p>
  <h4>Contoh &amp; latihan</h4><p>Kualitas akhir komponen maju merupakan hasil kumulatif rantai proses dari pemurnian bahan baku hingga perlakuan permukaan terakhir. Jelaskan secara singkat mengapa pengendalian porositas menjadi benang merah di seluruh rumpun ini.</p>
  <h4>Batas Cakupan</h4><p>Penanda penutup rumpun.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Buku 36 sampai Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari proses metalurgi serbuk terpisah dari dampaknya terhadap umur lelah produk jadi.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 48: pentingnya akreditasi laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan batas cakupan operasional dan pertimbangan rekayasa bagi Jembatan ke Buku 48: pentingnya akreditasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa seluruh angka sifat material, sertifikat MTC, dan hasil NDT harus berasal dari laboratorium tepercaya.</p>
  <h4>Poin bahasan</h4><p>Keputusan penerimaan implan, bilah turbin, atau rel tidak bernilai hukum dan teknis apabila data ujinya tidak memiliki ketertelusuran standar dan estimasi ketidakpastian. (ISO/IEC 17025:2017)</p>
  <h4>Definisi &amp; notasi</h4><p>ISO/IEC 17025; ketertelusuran metrologi; ketidakpastian pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tiga uji dari Buku 47 (misal uji tarik, XRD, K_Ic) yang hasilnya menentukan lolos/tidaknya produk. 2. Jelaskan risiko jika alat uji tersebut tidak terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kesalahan kalibrasi beban sebesar 5% pada mesin uji tarik dapat meloloskan lot baja rel yang sebenarnya berada di bawah batas spesifikasi minimum. Berikan satu contoh lain konsekuensi salah ukur suhu pada uji rangkak turbin.</p>
  <h4>Batas Cakupan</h4><p>Penjembatan langsung lintas rumpun.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 47 langsung ke Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua angka laporan pengujian dari laboratorium mana pun memiliki kredibilitas setara.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi integratif akhir Buku 47</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan parameter evaluasi utama dan batas penerapan dari Evaluasi integratif akhir Buku 47.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tugas ringkas merancang rekomendasi material, pelapis, proses, dan pengujian untuk satu skenario baru.</p>
  <h4>Poin bahasan</h4><p>Pembaca diminta memadukan metode seleksi Ashby, pemilihan material ruah/permukaan, identifikasi mode gagal, dan daftar uji kualifikasi standar. (Ashby, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus evaluasi mandiri menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu komponen kritis (misal cakram rem kereta cepat atau katup turbin uap). 2. Tetapkan dua kendala wajib, satu indeks kinerja, satu kandidat utama + pelapis, mode gagal utama, dan dua metode NDT/uji verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada fluks panas q = 1,2 MW/m^2, tebal t = 250 mikrometer (2,5×10^-4 m), dan k = 1,5 W/(m·K), diperoleh Delta T = (1,2×10^6 × 2,5×10^-4) / 1,5 = 200 °C (memenuhi target tepat di batas desain). Hitung tebal minimum apabila target penurunan suhu dinaikkan menjadi 240 °C.</p>
  <h4>Batas Cakupan</h4><p>Penutup keseluruhan Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Memberi rekomendasi material tunggal tanpa memikirkan risiko kegagalan dan metode verifikasinya.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Reed, R. C. (2006). The Superalloys: Fundamentals and Applications. Cambridge University Press. ISBN 978-0-521-85904-2.</li>
<li>Wagner, W. R., Sakiyama-Elbert, S. E., Zhang, G., &amp; Yaszemski, M. J. (Eds.). (2020). Biomaterials Science: An Introduction to Materials in Medicine (4th ed.). Academic Press/Elsevier. ISBN 978-0-12-816137-1.</li>
<li>Ashby, M. F. (2016). Materials Selection in Mechanical Design (5th ed.). Butterworth-Heinemann/Elsevier. ISBN 978-0-08-100599-6.</li>
<li>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018). Materials Science and Engineering: An Introduction (10th ed.). Wiley. ISBN 978-1-119-40549-8.</li>
<li>ASTM F136 / ISO 5832-3. Wrought Titanium-6Aluminum-4Vanadium ELI (Extra Low Interstitial) Alloy for Surgical Implant Applications.</li>
<li>ISO/IEC 17025:2017. General requirements for the competence of testing and calibration laboratories. ISO/IEC.</li>
<li>ASTM F75, F1537, &amp; F3001. Standar Paduan Co-Cr-Mo Cor/Tempa dan Ti-6Al-4V ELI untuk Manufaktur Aditif Implan Bedah.</li>
<li>ASTM E8/E8M, E23, E399, E139, &amp; E45. Standar Uji Tarik, Impak Charpy, Ketangguhan Retak K_Ic, Rangkak, dan Kebersihan Inklusi Baja.</li>
<li>ISO 7206 &amp; ISO 10993-1. Standar Uji Kelelahan Implan Sendi Pinggul dan Evaluasi Biologis Alat Kesehatan.</li>
<li>EN 10204:2004. Metallic products: Types of inspection documents (2.2, 3.1, 3.2).</li>
</ul>