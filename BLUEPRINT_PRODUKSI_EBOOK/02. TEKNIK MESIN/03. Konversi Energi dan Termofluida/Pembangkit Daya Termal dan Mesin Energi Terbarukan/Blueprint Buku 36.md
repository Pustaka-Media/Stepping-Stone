<h1>Ketel dan HRSG: Ruang Uap Pembangkit</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN &rsaquo; Cabang 03. Konversi Energi dan Termofluida &rsaquo; Rumpun Pembangkit Daya Termal dan Mesin Energi Terbarukan &rsaquo; Buku 36 (Versi 1 — Blueprint Terverifikasi).</p>
<p><strong>Batas Cakupan:</strong> Ketel (boiler) dan HRSG sebagai komponen pembangkit uap: jenis fire-tube, water-tube, once-through, dan fluidized bed; dinding air membran, steam drum, mud drum, superheater, reheater, economizer, dan air preheater; sirkulasi alami versus paksa dan rasio sirkulasi; drum boiler versus HRSG pada GTCC (diagram T–Q, pinch point, approach temperature, 1P/2P/3P-RH); burner dan pengaturan pembakaran operasional (rasio udara–bahan bakar dan BMS); efisiensi ketel metode langsung dan tidak langsung (stack loss sebagai pengukuran); pengolahan air umpan dan blowdown (neraca TDS); pengendalian level drum (shrink–swell dan kontrol tiga elemen); perangkat keselamatan (safety valve dan low-water cutout); start-up, beban parsial, dan audit kinerja. Buku ini TIDAK menghitung stoikiometri kimia lengkap, temperatur nyala adiabatik, dan kinetika pembakaran (milik Buku 69), TIDAK membahas ekonomi proyek/LCOE penuh (milik Buku 35), dan TIDAK membahas perancangan bilah turbin uap atau siklus Rankine penuh.</p>

<h2>Daftar Bab Buku 36</h2>

<details>
<summary><h2>Bab 1: Peta Ketel, HRSG, dan Peran Ruang Uap Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kedudukan ketel uap dan HRSG sebagai generator uap di dalam pembangkit daya termal dan industri.</p>
  <details>
  <summary><h3>A. Fungsi Utama Ruang Uap pada Siklus Rankine dan Industri</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ketel dan HRSG sebagai pemasok entalpi uap bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran ketel pembangkit listrik bertekanan tinggi dan ketel proses industri berdasarkan keluaran uap serta beban termalnya.</p>
  <h4>Poin bahasan</h4><p>1) Konversi energi kimia bahan bakar atau panas buang turbin gas menjadi entalpi uap. 2) Perbandingan kebutuhan uap jenuh industri vs uap superpanas pembangkit listrik. 3) Parameter kunci spesifikasi ruang uap: kapasitas (t/jam atau kg/s), tekanan, dan suhu keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>m_s = laju aliran massa uap (kg/s atau t/jam); P_s = tekanan uap (bar atau MPa); T_s = suhu uap (degC); h_s = entalpi uap keluar (kJ/kg); h_fw = entalpi air umpan masuk (kJ/kg); Q_uap = beban penyerapan panas (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban panas bersih: Q_uap = m_s x (h_s - h_fw). Prosedur spesifikasi awal: (1) tetapkan kondisi uap keluaran (P_s, T_s); (2) tentukan suhu air umpan dari deaerator/pemanas; (3) hitung beban penyerapan panas total dalam MW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel industri memasok m_s = 12,5 kg/s (45 t/jam) uap superpanas dengan h_s = 3.280 kJ/kg dari air umpan h_fw = 460 kJ/kg. Diperoleh Q_uap = 12,5 x (3.280 - 460) = 35.250 kW = 35,25 MW. Latihan: hitung Q_uap jika aliran massa uap naik menjadi 15 kg/s pada entalpi sama. (Kunci: 42,30 MW).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi bahasan pada peran ketel sebagai komponen penyedia uap dan tidak menurunkan efisiensi termal siklus Rankine penuh. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: hukum pertama termodinamika dasar. Kelanjutan: klasifikasi konstruksi ketel pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan beban panas air-uap (Q_uap) dengan konsumsi energi bahan bakar (Q_in) tanpa memperhitungkan efisiensi ruang bakar.</p>
  </details>
  <details>
  <summary><h3>B. Neraca Energi Makro pada Ketel dan HRSG</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan aliran massa dan energi di batas sistem ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun batas sistem kontrol (control volume) untuk ketel berbahan bakar dan HRSG tanpa pembakaran tambahan.</p>
  <h4>Poin bahasan</h4><p>1) Aliran masuk: air umpan, bahan bakar, udara pembakaran (atau gas buang turbin gas). 2) Aliran keluar: uap utama, blowdown, gas cerobong, dan rugi radiasi/konveksi. 3) Bentuk neraca energi keadaan tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>m_f = laju bahan bakar (kg/s); HHV = nilai kalor atas (kJ/kg); m_g = laju gas buang turbin gas (kg/s); Q_loss = total rugi panas (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ketel berbahan bakar: Q_in = m_f x HHV = Q_uap + Q_loss. Untuk HRSG tanpa supplementary firing: Q_in = m_g x c_p,g x (T_g,in - T_g,out). Prosedur: (1) gambar batas sistem; (2) catat semua aliran massa; (3) pastikan satuan konsisten dalam kW atau MW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Q_uap = 35,25 MW dan Q_loss = 9,38 MW, maka masukan bahan bakar Q_in = 44,63 MW (efisiensi 78,99%). Latihan: tentukan Q_loss jika masukan Q_in = 40 MW dan Q_uap = 34 MW. (Kunci: 6 MW atau 15%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stoikiometri pembakaran rinci maupun perhitungan temperatur nyala adiabatik (milik Buku 69). Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Kelanjutan: dirinci menjadi metode efisiensi langsung (Bab 13) dan tidak langsung (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mencampur basis nilai kalor bawah (LHV) dan atas (HHV) saat membandingkan efisiensi ketel dari pabrikan berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Ketel Berbahan Bakar Langsung dan Generator Uap Pemulih Panas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sumber panas radiatif tinggi vs konvektif rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengontraskan mekanisme perpindahan panas dominan pada ketel berbahan bakar dengan HRSG.</p>
  <h4>Poin bahasan</h4><p>1) Dominasi radiasi nyala api (1.200–1.600 degC) di dinding air ketel konvensional. 2) Dominasi konveksi paksa pada gas buang turbin gas (500–650 degC) di HRSG. 3) Konsekuensi penggunaan pipa bersirip (finned tubes) pada HRSG.</p>
  <h4>Definisi &amp; notasi</h4><p>T_nyala = suhu nyala ruang bakar (degC); T_g,in = suhu masuk gas buang HRSG (degC); U = koefisien perpindahan panas menyeluruh (W/m^2.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perpindahan panas konveksi: Q = U x A x LMTD. Karena selisih suhu gas-uap HRSG jauh lebih kecil dari nyala api ketel, HRSG memerlukan luas permukaan A jauh lebih besar melalui sirip pipa. Prosedur: (1) identifikasi sumber panas; (2) pilih mekanisme dominan; (3) tetapkan geometri pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: HRSG memanfaatkan gas buang 600 degC sehingga beda suhu ke air jenuh 250 degC hanya 350 K, jauh di bawah ketel batu bara (beda suhu di atas 1.000 K). Latihan: sebutkan mengapa pipa bersirip jarang dipakai di dinding radiasi ruang bakar utama. (Kunci: sirip cepat mengalami overheating, terak, dan erosi abu pada fluks radiasi tinggi).</p>
  <h4>Batas Cakupan</h4><p>Perancangan korelasi Nusselt pipa bersirip rinci dibahas pada rumpun Perpindahan Kalor dan Massa. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B. Kelanjutan: perbandingan mendalam drum boiler vs HRSG pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa bersirip pada zona nyala atau flue gas kotor berabu tinggi yang menyebabkan fouling dan penyumbatan.</p>
  </details>
  <details>
  <summary><h3>D. Peta Standar Desain dan Keselamatan Ruang Uap (ASME BPVC)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kerangka kode rekayasa untuk bejana tekan dan boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peran ASME BPVC Section I, Section VIII, dan pedoman pengujian ASME PTC 4.</p>
  <h4>Poin bahasan</h4><p>1) Lingkup ASME BPVC Section I untuk Power Boilers (tekanan di atas 15 psig / ~1 bar gauge). 2) Peran ASME PTC 4 untuk uji kinerja efisiensi ketel. 3) Kepatuhan regulasi keselamatan nasional (pesawat uap).</p>
  <h4>Definisi &amp; notasi</h4><p>MAWP = Maximum Allowable Working Pressure (bar gauge); PTC = Performance Test Code; BPVC = Boiler and Pressure Vessel Code.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kepatuhan kode: (1) klasifikasikan tekanan dan kapasitas uap; (2) pilih bagian kode (Section I vs IV untuk pemanas tekanan rendah); (3) tentukan jadwal hidrotest dan inspeksi katup pengaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel uap pembangkit bertekanan 40 bar gauge wajib dirancang menurut kode Power Boilers (seperti ASME BPVC Section I) lengkap dengan inspeksi sambungan las dan katup pengaman bersertifikat. Latihan: sebutkan perbedaan tujuan ASME BPVC Section I dan ASME PTC 4. (Kunci: Section I mengatur desain/konstruksi keselamatan tekanan; PTC 4 mengatur prosedur pengujian kinerja termal).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen desain bersertifikat atau aturan perundang-undangan lokal secara hukum. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pengenalan ruang uap Subbab 1A–1C. Kelanjutan: perangkat keselamatan katup pengaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua ketel bertekanan di bawah 100 bar cukup memakai standar perpipaan umum tanpa sertifikasi bejana tekan.</p>
  </details>
  <details>
  <summary><h3>E. Navigasi Struktur Buku dan Batas terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca agar tidak mencari bahasan siklus atau stoikiometri rinci di tempat yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cakupan Buku 36 dibandingkan buku lain dalam Cabang Konversi Energi dan Termofluida.</p>
  <h4>Poin bahasan</h4><p>1) Posisi Buku 36 terhadap Buku 35 (ekonomi transisi energi). 2) Posisi Buku 36 terhadap Buku 69 (stoikiometri dan temperatur nyala). 3) Rujukan silang ke sistem turbin gas dan turbin uap.</p>
  <h4>Definisi &amp; notasi</h4><p>GTCC = Gas Turbine Combined Cycle; HRSG = Heat Recovery Steam Generator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca: (1) Bab 1–7 fokus pada ketel berbahan bakar dan sirkulasi; (2) Bab 8–11 fokus pada HRSG; (3) Bab 12–14 pada pembakaran operasional dan efisiensi; (4) Bab 15–20 pada kualitas air, kontrol, keselamatan, dan audit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghitung suhu nyala adiabatik batubara secara rinci, pembaca dirujuk ke Buku 69, sedangkan cara menjaga excess air dan membaca efisiensi stack loss diukur di Bab 12–14 buku ini. Latihan: petakan bab mana yang relevan untuk masalah carry-over akibat TDS tinggi. (Kunci: Bab 15 dan Bab 16).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan agar tidak terjadi duplikasi dengan Buku 35 dan Buku 69. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: tidak ada. Kelanjutan: klasifikasi ketel pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencari detail perancangan baling-baling turbin uap di buku yang berfokus pada ruang uap dan HRSG.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Klasifikasi Ketel Fire-Tube, Water-Tube, dan Once-Through</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan arsitektur ketel berdasarkan jalur gas panas/air serta batas tekanan operasinya.</p>
  <details>
  <summary><h3>A. Ketel Pipa Api (Fire-Tube Boiler): Desain dan Batas Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip gas panas mengalir di dalam pipa yang terendam air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi keunggulan dan batas tekanan/kapasitas ketel pipa api (Scotch marine, package boiler).</p>
  <h4>Poin bahasan</h4><p>1) Jalur gas 2-pass, 3-pass, dan 4-pass. 2) Volume air besar yang memberikan ketahanan fluktuasi beban. 3) Keterbatasan tebal dinding cangkang pada tekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>D_shell = diameter cangkang luar (m); t = tebal pelat dinding (m); P = tekanan dalam (MPa); S = tegangan izin material (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan keliling bejana tekan tipis (pendekatan): sigma = P x D_shell / (2 x t). Karena diameter cangkang besar menampung seluruh air dan tekanan, tekanan kerja fire-tube umumnya terbatas di bawah sekitar 20–25 bar. Prosedur pemilihan: (1) periksa kapasitas (umumnya di bawah 25–30 t/jam); (2) periksa tekanan; (3) pilih konfigurasi pass.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik tekstil membutuhkan 10 t/jam uap jenuh 10 bar (1 MPa) dengan beban fluktuatif. Ketel fire-tube 3-pass sangat cocok karena cadangan airnya meredam penurunan tekanan saat lonjakan beban. Latihan: mengapa menaikkan tekanan fire-tube ke 80 bar tidak ekonomis? (Kunci: ketebalan pelat cangkang dan tube-sheet menjadi terlalu besar dan mahal).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung sambungan las tube-sheet secara analisis elemen hingga. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1. Kelanjutan: perbandingan dengan water-tube pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memilih ketel fire-tube untuk memasok uap turbin pembangkit bertekanan tinggi di atas 40 bar.</p>
  </details>
  <details>
  <summary><h3>B. Ketel Pipa Air (Water-Tube Boiler): Arsitektur Drum Tunggal dan Ganda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konfigurasi air mengalir di dalam pipa sementara gas panas mengelilinginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketel water-tube tipe D, A, O untuk industri serta tipe radiant/utility untuk pembangkit.</p>
  <h4>Poin bahasan</h4><p>1) Keunggulan tekanan tinggi karena diameter pipa kecil. 2) Respons beban cepat akibat inventori air lebih kecil dari fire-tube. 3) Susunan drum uap (steam drum) dan drum lumpur (mud drum).</p>
  <h4>Definisi &amp; notasi</h4><p>d_tube = diameter luar pipa (m); P_op = tekanan operasi (bar); A_wall = luas dinding pipa membran (m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan diameter pipa jauh lebih kecil daripada cangkang fire-tube, ketebalan dinding pipa tetap kecil meski P_op mencapai 100–170 bar. Prosedur evaluasi: (1) cocokkan kapasitas dan tekanan; (2) periksa kebutuhan superheater; (3) evaluasi ruang instalasi dan fondasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembangkit industri membutuhkan 80 t/jam uap superpanas pada 42 bar dan 450 degC. Arsitektur water-tube tipe-D dengan superheater terpadu memenuhi kebutuhan tersebut secara ringkas. Latihan: bandingkan respons start-up water-tube vs fire-tube. (Kunci: water-tube lebih cepat panas karena massa air per MW lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Detail sirkulasi air-uap di dalam pipa riser dan downcomer dibahas khusus di Bab 6. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A. Kelanjutan: ketel once-through pada Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan kemurnian air umpan yang jauh lebih ketat pada ketel water-tube dibandingkan fire-tube.</p>
  </details>
  <details>
  <summary><h3>C. Ketel Once-Through (Superkritis dan Subkritis Tanpa Drum)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus steam drum untuk operasi tekanan sangat tinggi di atas titik kritis air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan termodinamika tidak adanya pemisahan fasa uap-air pada ketel once-through superkritis.</p>
  <h4>Poin bahasan</h4><p>1) Titik kritis air (P_c = 22,064 MPa / 220,64 bar, T_c = 373,95 degC). 2) Transisi langsung air ke uap dalam satu lintasan pipa panjang. 3) Kebutuhan kendali rasio air umpan terhadap bahan bakar (feedwater-to-fuel ratio) yang sangat presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_c = tekanan kritis air (220,64 bar); T_c = suhu kritis air (373,95 degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada P di atas P_c, massa jenis cair dan uap menyatu sehingga panas laten penguapan menjadi nol dan steam drum tidak dapat memisahkan fasa. Prosedur operasi: (1) kendalikan laju air umpan sebanding dengan laju pembakaran; (2) jaga kualitas air umpan ultra-murni (konduktivitas di bawah 0,1 uS/cm); (3) gunakan separator sementara hanya saat start-up beban rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTU superkritis modern beroperasi di tekanan uap utama 240–260 bar dan suhu 566–600 degC untuk mendongkrak efisiensi termal siklus. Latihan: mengapa setiap pengotor terlarut di air umpan boiler once-through menjadi masalah fatal? (Kunci: karena tidak ada drum blowdown untuk membuang padatan terlarut, pengotor langsung mengendap di pipa atau terbawa ke turbin).</p>
  <h4>Batas Cakupan</h4><p>Analisis metalurgi paduan austenitik dan nikel untuk suhu ultra-superkritis dibahas di bidang Material. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Kelanjutan: sistem sirkulasi paksa dan once-through pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan boiler once-through menggunakan prosedur kualitas air boiler drum konvensional.</p>
  </details>
  <details>
  <summary><h3>D. Fluidized Bed Boiler (BFBC dan CFBC) untuk Bahan Bakar Padat Beragam</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lapisan pasir terfluidisasi untuk membakar batubara kalori rendah dan biomassa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan Bubbling Fluidized Bed (BFB) dan Circulating Fluidized Bed (CFB) dari kecepatan gas dan pengendalian emisi.</p>
  <h4>Poin bahasan</h4><p>1) Suhu pembakaran rendah (800–900 degC) yang menekan pembentukan NOx termal. 2) Penambahan batu kapur (limestone) in-situ untuk menangkap SO2. 3) Peran cyclone pemisah padatan pada CFBC.</p>
  <h4>Definisi &amp; notasi</h4><p>U_f = kecepatan fluidisasi dangkal (m/s); T_bed = suhu unggun (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan CFBC: (1) evaluasi variasi nilai kalor dan kadar abu/air bahan bakar (biomassa/batubara muda); (2) pastikan ketersediaan batu kapur bila sulfur tinggi; (3) perhitungkan erosi refraktori dan pipa siklon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTU mulut tambang di Indonesia sering memilih CFBC karena mampu membakar batubara kalori rendah (4.200 kcal/kg) dengan fluktuasi kadar air tanpa nyala padam. Latihan: mengapa NOx termal rendah pada CFBC? (Kunci: suhu pembakaran 850 degC berada jauh di bawah ambang pembentukan NOx termal ~1.300 degC).</p>
  <h4>Batas Cakupan</h4><p>Dinamika hidrodinamika partikel multi-fasa tingkat lanjut tidak diturunkan di sini. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Kelanjutan: perbandingan kinerja pembakaran Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ketel fluidized bed bebas dari risiko erosi pipa karena suhu operasinya lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Seleksi Tipe Ketel Berdasarkan Kapasitas, Tekanan, dan Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat menentukan arsitektur ketel dari spesifikasi proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tipe ketel yang tepat untuk skenario pabrik kecil, pembangkit industri, maupun PLTU skala besar.</p>
  <h4>Poin bahasan</h4><p>1) Rentang tekanan dan kapasitas khas tiap tipe ketel. 2) Sensitivitas terhadap kualitas air dan bahan bakar. 3) Kompromi biaya modal vs kemudahan operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>CAP = kapasitas uap (t/jam); P_des = tekanan desain (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi 4 langkah: (1) plot titik (CAP, P_des); (2) saring tipe ketel berdasarkan jenis bahan bakar; (3) verifikasi kesiapan fasilitas pengolahan air (WTP); (4) evaluasi kecepatan respons perubahan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik kertas dengan kebutuhan 120 t/jam, 65 bar, 480 degC dari biomassa cangkang sawit mengarah ke water-tube tipe traveling grate atau BFBC/CFBC. Latihan: tentukan tipe ketel terbaik untuk hotel yang butuh 3 t/jam uap jenuh 8 bar. (Kunci: fire-tube package boiler).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung harga tender vendor spesifik. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A–2D. Kelanjutan: anatomi komponen internal ketel pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya memakai kriteria biaya investasi termurah tanpa menghitung biaya pengolahan air dan efisiensi jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Anatomi Ruang Bakar, Drum Uap, dan Pipa Air</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen utama pembentuk ruang uap pada ketel pipa air konvensional.</p>
  <details>
  <summary><h3>A. Dinding Air Membran (Membrane Waterwall) dan Ruang Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi dinding pipa bersirip las kedap gas untuk menyerap radiasi nyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi sirip las (membrane bar) pada dinding ruang bakar terhadap kebocoran gas dan penyerapan panas.</p>
  <h4>Poin bahasan</h4><p>1) Susunan pipa riser vertikal paralel yang dilas dengan strip baja. 2) Pendinginan nyala api sekaligus pembentukan uap jenuh. 3) Pengaruh bukaan burner dan hopper abu di bagian bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>q_rad = fluks panas radiasi dinding (kW/m^2); FEGT = Furnace Exit Gas Temperature (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan desain ruang bakar: (1) pastikan luas dinding cukup agar FEGT turun di bawah titik leleh abu (ash softening temperature); (2) periksa rasio pitch-to-diameter pipa; (3) jaga sirkulasi air memadai untuk mencegah film boiling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batubara memiliki titik leleh abu 1.150 degC, desainer membatasi FEGT sekitar 1.000–1.050 degC agar abu tidak menempel menjadi kerak (slagging) di superheater. Latihan: apa akibat langsung jika kebocoran gas panas terjadi lewat celah waterwall? (Kunci: korosi rangka luar, kehilangan efisiensi, dan bahaya keselamatan operator).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan struktural baja penopang (buckstay). Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2. Kelanjutan: fungsi drum uap pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain ruang bakar terlalu kompak sehingga FEGT tinggi dan memicu slagging berat pada susunan pipa konveksi.</p>
  </details>
  <details>
  <summary><h3>B. Steam Drum: Pemisah Uap–Air, Baffle, dan Cyclone Separator</h3></summary>
  <p><strong>Catatan:</strong> Membedah isi internal drum uap yang menjaga kemurnian uap sebelum masuk superheater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan fungsi pemisah primer (baffle/cyclone) dan pemisah sekunder (chevron/wire mesh dryer) di dalam steam drum.</p>
  <h4>Poin bahasan</h4><p>1) Pemisahan fase cair-uap akibat perbedaan massa jenis dan gaya sentrifugal. 2) Pengeringan uap (scrubbing/demisting) untuk menurunkan kelembaban keluar. 3) Posisi pipa distribusi air umpan, injeksi bahan kimia, dan blowdown kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>rho_l = massa jenis air jenuh (kg/m^3); rho_v = massa jenis uap jenuh (kg/m^3); x_out = kualitas uap keluar drum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kemurnian uap tinggi (target kelembaban di bawah 0,1%) krusial karena tetesan air membawa garam terlarut yang mengendap di superheater. Prosedur evaluasi drum: (1) cek volume cadangan air antara level normal dan low-water cutout; (2) periksa kecepatan uap naik di ruang uap drum; (3) pastikan tidak ada kebocoran pada penyekat cyclone.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan 100 bar, perbedaan massa jenis air dan uap (rho_l - rho_v) jauh lebih kecil dibanding pada 10 bar, sehingga pemisahan gravitasi saja tidak cukup dan wajib menggunakan cyclone separator. Latihan: sebutkan lokasi ideal pipa pengambilan blowdown kontinu di dalam drum. (Kunci: beberapa sentimeter di bawah permukaan air normal tempat konsentrasi garam tertinggi).</p>
  <h4>Batas Cakupan</h4><p>Kontrol dinamis level drum dan shrink-swell dibahas tersendiri pada Bab 17. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A. Kelanjutan: mud drum dan header pada Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerusakan chevron dryer yang mengakibatkan carry-over air ke pipa superheater dan menyebabkan kegagalan pipa akibat kerak.</p>
  </details>
  <details>
  <summary><h3>C. Mud Drum, Lower Header, Downcomer, dan Riser</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jalur balik air dingin dan jalur naik campuran uap-air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan peran teknis downcomer tak terpemanasi dan riser terpemanasi dalam rangkaian sirkulasi.</p>
  <h4>Poin bahasan</h4><p>1) Downcomer berdiameter besar di luar zona nyala api (tidak dipanasi). 2) Mud drum/lower header sebagai distributor air ke riser dan tempat pengendapan lumpur. 3) Riser sebagai tempat penyerapan panas dan pembentukan gelembung uap.</p>
  <h4>Definisi &amp; notasi</h4><p>A_dc = total luas penampang downcomer (m^2); A_r = total luas penampang riser (m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan jalur: (1) pastikan downcomer terisolasi dari gas panas agar tidak terjadi boiling dini (steam blanketing); (2) verifikasi rasio luas downcomer terhadap riser memadai; (3) jadwal pembersihan lumpur melalui blowdown intermiten dari mud drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika uap terbentuk di dalam downcomer akibat isolasi rusak, massa jenis rata-rata downcomer turun dan memperlambat seluruh sirkulasi alami ketel. Latihan: mengapa blowdown intermiten dilakukan dari titik terendah mud drum? (Kunci: endapan padatan tersuspensi/lumpur mengendap karena gravitasi di titik berkecepatan rendah paling bawah).</p>
  <h4>Batas Cakupan</h4><p>Formulasi numerik gaya dorong hidrostatik dibahas mendalam pada Bab 6. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B. Kelanjutan: pipa konveksi dan baffle gas pada Subbab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fungsi blowdown intermiten (membuang lumpur) dengan blowdown kontinu (mengendalikan TDS terlarut).</p>
  </details>
  <details>
  <summary><h3>D. Susunan Pipa Konveksi (Convection Bank) dan Baffle Gas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan aliran silang gas panas melewati berkas pipa air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan susunan pipa segaris (in-line) dan selang-seling (staggered) dalam aspek perpindahan panas dan fouling.</p>
  <h4>Poin bahasan</h4><p>1) Susunan staggered memberi koefisien perpindahan panas lebih tinggi tetapi pressure drop gas lebih besar. 2) Susunan in-line lebih mudah dibersihkan dengan sootblower pada gas berabu. 3) Fungsi baffle gas untuk mengarahkan aliran tanpa short-circuiting.</p>
  <h4>Definisi &amp; notasi</h4><p>S_T = pitch transversal (m); S_L = pitch longitudinal (m); dP_g = penurunan tekanan sisi gas (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan susunan pipa: (1) gunakan staggered untuk gas bersih (gas alam/solar); (2) gunakan in-line dengan jarak lebar untuk gas berabu atau biomassa; (3) cek kebutuhan ruang untuk sootblower.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel batubara menempatkan pipa konveksi dan superheater secara in-line agar abu terbang tidak menjembatani celah antar pipa. Latihan: apa dampak kebocoran pada baffle gas internal terhadap suhu cerobong? (Kunci: gas panas memintas permukaan perpindahan panas sehingga suhu cerobong naik dan efisiensi turun).</p>
  <h4>Batas Cakupan</h4><p>Korelasi Zukauskas lengkap untuk perhitungan h_o berada di rumpun Perpindahan Kalor. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C. Kelanjutan: dinding penutup dan isolasi pada Subbab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak pipa terlalu rapat pada bahan bakar biomassa sehingga cepat tersumbat terak abu.</p>
  </details>
  <details>
  <summary><h3>E. Casing, Refraktori, Isolasi Termal, dan Ekspansi Termal</h3></summary>
  <p><strong>Catatan:</strong> Melindungi struktur dan personel sambil mengakomodasi pemuaian panjang pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besarnya pemuaian termal pipa baja vertikal saat ketel naik dari suhu ruang ke suhu operasi.</p>
  <h4>Poin bahasan</h4><p>1) Susunan top-supported (digantung dari atas agar memuai ke bawah) vs bottom-supported. 2) Fungsi lapisan refraktori dan insulasi wol mineral untuk menekan rugi radiasi permukaan. 3) Segel ekspansi (expansion joint) antara casing dan ducting.</p>
  <h4>Definisi &amp; notasi</h4><p>dL = pemuaian panjang (mm); alpha = koefisien muai termal baja (~12e-6 /K); L_0 = panjang awal (m); dT = kenaikan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>dL = alpha x L_0 x dT x 1.000. Prosedur pengecekan ekspansi: (1) hitung dL maksimum pada suhu desain; (2) periksa kebebasan gerak hanger dan expansion joint; (3) pantau indikator ekspansi selama start-up.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dinding air tinggi L_0 = 25 m yang memanas dari 30 degC ke 310 degC (dT = 280 K) memuai sebesar dL = 12e-6 x 25 x 280 x 1.000 = 84 mm. Latihan: hitung pemuaian pipa 15 m untuk dT = 250 K. (Kunci: 45 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung analisis fleksibilitas pipa perpipaan ASME B31.1 secara rinci. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A–3D. Kelanjutan: komponen superheater dan reheater pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengunci pipa atau casing tanpa ruang muai sehingga menimbulkan tekuk (buckling) dan retak las saat ketel dipanaskan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Superheater dan Reheater — Pengatur Suhu Uap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komponen pemanas lanjut uap untuk menaikkan entalpi dan mencegah kondensasi di turbin.</p>
  <details>
  <summary><h3>A. Superheater Radiatif, Konvektif, dan Platen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku suhu uap superheater radiatif vs konvektif saat beban berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa suhu keluar superheater konvektif naik seiring naiknya beban, sedangkan radiatif cenderung turun.</p>
  <h4>Poin bahasan</h4><p>1) Penempatan radiant SH dekat zona nyala vs convective SH di lintasan gas lebih dingin. 2) Kombinasi keduanya untuk menghasilkan profil suhu uap datar terhadap beban. 3) Pipa platen dengan jarak lebar untuk mencegah bridging abu.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sh = suhu uap keluar superheater (degC); Q_sh = serapan panas superheater (kW); m_s = laju aliran uap (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_sh,out = T_sh,in + Q_sh / (m_s x c_p,s). Pada SH konvektif, Q_sh naik lebih cepat daripada m_s saat beban naik sehingga suhu naik; pada SH radiatif, Q_sh naik lebih lambat dari m_s sehingga suhu cenderung turun. Prosedur desain: (1) gabungkan tahap primer konvektif dan sekunder radiatif; (2) pantau suhu logam pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan radiant dan convective superheater secara seri membuat suhu uap utama stabil di kisaran 535–540 degC pada beban 60%–100%. Latihan: apa fungsi spasi lebar pada platen superheater? (Kunci: mencegah abu cair saling menempel menjembatani antar panel pipa).</p>
  <h4>Batas Cakupan</h4><p>Analisis creep rupture metalurgi jangka panjang tidak diuraikan penuh. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3. Kelanjutan: reheater pada Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan superheater sebelum aliran uap terbentuk cukup saat start-up sehingga pipa terbakar (dry overheating).</p>
  </details>
  <details>
  <summary><h3>B. Reheater pada Pembangkit Listrik Tekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memanaskan kembali uap keluaran turbin tekanan tinggi sebelum masuk turbin tekanan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kondisi operasi reheater (tekanan lebih rendah, volume spesifik lebih besar) dari superheater utama.</p>
  <h4>Poin bahasan</h4><p>1) Tujuan reheat: meningkatkan efisiensi siklus dan menjaga kualitas uap akhir turbin tekanan rendah. 2) Diameter pipa reheater lebih besar untuk menekan jatuh tekanan. 3) Risiko perlindungan reheater saat turbin trip (aliran uap berhenti).</p>
  <h4>Definisi &amp; notasi</h4><p>P_rh = tekanan reheater (bar); dP_rh = jatuh tekanan melintasi reheater (bar); v_s = volume spesifik uap (m^3/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kontrol jatuh tekanan: jaga dP_rh sekitar 5–8% dari P_rh agar rugi efisiensi siklus tetap kecil. Saat start-up tanpa aliran reheater, suhu gas di zona reheater wajib dibatasi di bawah batas suhu logam pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reheater menerima uap pada 35 bar, 330 degC dan memanaskannya kembali ke 540 degC. Karena v_s sekitar 4 kali lebih besar dari uap utama 160 bar, saluran pipa reheater berdiameter jauh lebih besar. Latihan: mengapa jatuh tekanan di reheater harus dijaga kecil? (Kunci: setiap penurunan tekanan mengurangi kerja ekspansi yang tersedia di turbin IP dan LP).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan efisiensi siklus Rankine reheat secara lengkap berada di buku Termodinamika/Siklus Termal. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Kelanjutan: pengaturan suhu uap pada Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan air pendingin berlebihan ke reheater yang langsung memangkas efisiensi siklus lebih tajam daripada desuperheater superheater utama.</p>
  </details>
  <details>
  <summary><h3>C. Desuperheater (Attemperator) Tipe Semprot dan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan suhu uap berlebih agar tidak merusak pipa superheater maupun bilah turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran air semprot (spray water) yang dibutuhkan attemperator tipe injeksi langsung.</p>
  <h4>Poin bahasan</h4><p>1) Posisi attemperator idealnya di antara primary SH dan secondary SH (interstage). 2) Persyaratan kemurnian ekstrem air semprot (air umpan sebelum injeksi kimia padat). 3) Risiko kejut termal (thermal shock) bila tetesan air mengenai dinding pipa panas.</p>
  <h4>Definisi &amp; notasi</h4><p>m_sp = laju air semprot (kg/s); h_sp = entalpi air semprot (kJ/kg); h_1, h_2 = entalpi uap sebelum dan sesudah attemperator (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca entalpi pencampuran adiabatik: m_1 x h_1 + m_sp x h_sp = (m_1 + m_sp) x h_2, sehingga m_sp = m_1 x (h_1 - h_2) / (h_2 - h_sp). Prosedur: (1) pastikan nozzle menghasilkan kabut halus; (2) pasang thermal liner di dinding pipa; (3) batasi suhu turun agar uap tetap superpanas di atas titik jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uap m_1 = 50 kg/s pada h_1 = 3.250 kJ/kg diinginkan turun ke h_2 = 3.150 kJ/kg dengan air semprot h_sp = 650 kJ/kg. Diperoleh m_sp = 50 x (3.250 - 3.150) / (3.150 - 650) = 2,00 kg/s. Latihan: hitung m_sp jika target penurunan entalpi adalah 50 kJ/kg (h_2 = 3.200 kJ/kg). (Kunci: 0,98 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis katup kontrol spray tidak dirinci. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A–4B. Kelanjutan: metode kontrol alternatif pada Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil air semprot setelah titik injeksi fosfat/garam kimia sehingga langsung mengendapkan kerak di dalam superheater.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Suhu Uap Non-Semprot: Burner Tilt dan Gas Recirculation</h3></summary>
  <p><strong>Catatan:</strong> Mengatur distribusi panas di dalam ruang bakar tanpa penalti efisiensi akibat semprotan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas burner tilt, gas recirculation, dan excess air dalam mengendalikan suhu uap dan reheat.</p>
  <h4>Poin bahasan</h4><p>1) Pengarahan sudut burner ke atas untuk menaikkan FEGT dan serapan panas SH/RH. 2) Resirkulasi gas buang dingin ke hopper untuk menggeser porsi panas radiasi ke konveksi. 3) Penggunaan damper pemisah gas (gas biasing damper) pada lintasan belakang.</p>
  <h4>Definisi &amp; notasi</h4><p>theta_b = sudut kemiringan burner (derajat); R_gr = rasio resirkulasi gas buang (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi: (1) utamakan pengaturan burner tilt dan damper gas sebelum membuka katup semprot reheater; (2) batasi excess air karena menaikkan rugi cerobong (Bab 14); (3) pantau keseimbangan suhu kiri-kanan pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan sudut burner tilt sebesar 10 derajat memperluas zona radiasi ke waterwall sehingga suhu uap keluar superheater turun tanpa membuang air semprot. Latihan: mengapa gas biasing damper populer untuk mengatur reheat? (Kunci: tidak memerlukan semprotan air ke reheater sehingga efisiensi siklus lebih terjaga).</p>
  <h4>Batas Cakupan</h4><p>Dinamika kontrol otomatis PID/MPC dibahas di rumpun Sistem Kendali. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C. Kelanjutan: batasan metalurgi pipa pada Subbab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan excess air secara terus-menerus hanya untuk menaikkan suhu superheater tanpa menyadari lonjakan rugi gas buang.</p>
  </details>
  <details>
  <summary><h3>E. Ketahanan Material, Suhu Logam Pipa, dan Pengukuran Temperatur</h3></summary>
  <p><strong>Catatan:</strong> Menjaga temperatur dinding luar pipa di bawah batas oksidasi dan creep baja paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan suhu uap bulk dengan suhu dinding pipa luar akibat fluks panas dan fouling internal.</p>
  <h4>Poin bahasan</h4><p>1) Transisi baja karbon, baja paduan rendah (T11, T22, T91), hingga baja tahan karat (TP304H, TP347H). 2) Efek kerak internal yang bertindak sebagai isolator dan mendongkrak suhu logam pipa. 3) Pemantauan termokopel pad-welded di atap boiler (penthouse).</p>
  <h4>Definisi &amp; notasi</h4><p>T_metal = suhu dinding logam pipa (degC); T_uap = suhu uap di dalam pipa (degC); R_scale = tahanan termal kerak internal (m^2.K/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_metal = T_uap + q&#x27;&#x27; x (R_scale + R_wall + 1/h_steam). Prosedur perlindungan: (1) pastikan aliran uap merata antar pipa paralel; (2) batasi kenaikan suhu logam di bawah batas oksidasi uap (steam-side exfoliation); (3) inspeksi ketebalan oksida berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan kerak tipis 0,5 mm di sisi dalam pipa superheater pada fluks panas tinggi dapat menaikkan suhu logam luar 40–80 K dan memangkas umur creep pipa hingga kurang dari separuhnya. Latihan: sebutkan dua gejala awal terjadinya aliran uap tidak merata di superheater. (Kunci: deviasi suhu tinggi pada beberapa termokopel tabung individu dan pembengkakan lokal/blistering).</p>
  <h4>Batas Cakupan</h4><p>Data kurva Larson-Miller spesifik paduan mengacu pada kode material ASME. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A–4D. Kelanjutan: economizer dan pemanas udara pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca termokopel uap header keluaran gabungan sehingga overheating pada satu pipa terisolasi tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Economizer dan Air Preheater — Pemulihan Panas Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peralatan di lintasan belakang ketel untuk menurunkan suhu gas buang sebelum menuju cerobong.</p>
  <details>
  <summary><h3>A. Economizer: Pemanas Awal Air Umpan dengan Gas Buang</h3></summary>
  <p><strong>Catatan:</strong> Menyerap panas sisa gas buang untuk menaikkan suhu air umpan mendekati suhu jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besarnya penghematan bahan bakar dan kenaikan suhu air umpan oleh economizer.</p>
  <h4>Poin bahasan</h4><p>1) Konfigurasi aliran lawan arah (counter-flow) untuk memaksimalkan LMTD. 2) Pencegahan steaming economizer dengan menjaga subcooling (approach temperature). 3) Pipa polos vs bersirip berdasarkan kebersihan gas buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_eco = penyerapan panas economizer (kW); c_p,w = kalor jenis air (~4,2–4,5 kJ/kg.K); T_fw,in, T_fw,out = suhu air umpan masuk dan keluar (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_eco = m_fw x c_p,w x (T_fw,out - T_fw,in). Aturan praktis: setiap kenaikan suhu air umpan sebesar ~6 degC (sekitar 11 degF) melalui pemulihan panas gas buang biasanya meningkatkan efisiensi ketel sekitar 1%. Prosedur: (1) pastikan T_fw,out masih di bawah T_sat; (2) jaga kecepatan air cukup untuk menghindari pengendapan oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel 12,5 kg/s menaikkan suhu air umpan dari 110 degC ke 170 degC (dT = 60 degC) memakai panas sisa. Q_eco = 12,5 x 4,3 x 60 = 3.225 kW = 3,23 MW. Latihan: perkirakan penurunan suhu gas buang jika m_g = 18 kg/s dan c_p,g = 1,08 kJ/kg.K. (Kunci: 3.225 / (18 x 1,08) = 165,9 K).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan LMTD counter-flow detail ada pada rumpun Perpindahan Kalor. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4. Kelanjutan: pemanas udara pada Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain economizer tanpa ruang aman subcooling sehingga air mendidih di pipa (water hammer dan penyumbatan uap).</p>
  </details>
  <details>
  <summary><h3>B. Air Preheater (APH): Recuperative vs Regenerative (Ljungstrom)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan gas buang terendah untuk memanaskan udara pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan air preheater tipe tubular/pelat (recuperative) dengan tipe putar Ljungstrom (regenerative).</p>
  <h4>Poin bahasan</h4><p>1) Recuperative: tidak ada kebocoran silang udara ke gas, ruang lebih besar. 2) Regenerative: kompak untuk pembangkit besar, matriks berputar, memiliki seal leakage (~5–12%). 3) Dampak pemanasan udara terhadap kestabilan nyala pembakaran.</p>
  <h4>Definisi &amp; notasi</h4><p>T_air,in, T_air,out = suhu udara masuk dan keluar APH (degC); T_g,exit = suhu gas keluar APH (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: penurunan suhu gas buang sebesar ~20–22 degC di air preheater menaikkan efisiensi ketel sekitar 1%. Prosedur: (1) pantau selisih O2 masuk vs keluar APH untuk mendeteksi kebocoran segel; (2) bersihkan elemen dari deposit abu/jelaga secara rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan suhu gas buang dari 165 degC ke 125 degC (turun 40 K) menurunkan rugi panas gas buang kering dari 6,01% menjadi 4,23% (penghematan 1,78 poin persen). Latihan: mengapa O2 terukur di sisi keluar APH regeneratif biasanya lebih tinggi daripada sisi masuk? (Kunci: kebocoran udara pembakaran bertekanan lebih tinggi masuk ke sisi gas buang).</p>
  <h4>Batas Cakupan</h4><p>Analisis kebocoran segel mekanis detail mengacu pada manual OEM. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A. Kelanjutan: korosi titik embun asam pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan segel radial Ljungstrom aus sehingga beban kipas ID/FD melonjak akibat sirkulasi ulang udara bocor.</p>
  </details>
  <details>
  <summary><h3>C. Korosi Titik Embun Asam (Acid Dew Point) dan Suhu Logam Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bawah suhu gas buang agar uap asam sulfat tidak mengembun dan menggerus pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kaitan kandungan sulfur bahan bakar dengan batas minimum suhu logam ujung dingin (cold-end metal temperature).</p>
  <h4>Poin bahasan</h4><p>1) Pembentukan SO2 dan oksidasi parsial menjadi SO3 yang bereaksi dengan H2O membentuk H2SO4. 2) Suhu logam rata-rata ujung dingin: T_metal,ce kira-kira rata-rata T_g,out dan T_air,in. 3) Penggunaan pemanas awal udara uap (steam coil air heater) saat suhu lingkungan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>T_adp = acid dew point (degC); T_metal,ce = suhu logam ujung dingin APH (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_metal,ce ≈ (T_g,out + T_air,in) / 2. Prosedur pencegahan: (1) tentukan T_adp berdasarkan kadar sulfur bahan bakar; (2) jaga T_metal,ce minimal 10–15 K di atas T_adp; (3) gunakan elemen berlapis enamel atau baja tahan korosi pada cold-end.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada minyak bakar bersulfur tinggi, T_adp bisa mencapai 130–145 degC, sedangkan gas alam bersih memiliki T_adp air murni sekitar 55–60 degC. Latihan: bila T_g,out = 130 degC dan T_air,in = 30 degC, berapakah perkiraan T_metal,ce? (Kunci: ~80 degC — berbahaya untuk bahan bakar bersulfur).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kesetimbangan kimia fasa uap SO3/H2O secara rinci. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5B. Kelanjutan: pengendalian jelaga dan erosi abu pada Subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan suhu gas cerobong serendah mungkin untuk mengejar efisiensi semu hingga menghancurkan elemen economizer dan APH.</p>
  </details>
  <details>
  <summary><h3>D. Fouling, Sootblowing, dan Erosi Abu Terbang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kebersihan permukaan perpindahan panas belakang tanpa merusak ketebalan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun strategi operasi sootblower uap atau sonic horn berbasis indikasi suhu gas dan jatuh tekanan.</p>
  <h4>Poin bahasan</h4><p>1) Pemantauan tren kenaikan T_g,out dan dP_gas sebagai indikator fouling. 2) Penempatan sootblower retracting dan rotary sesuai zona suhu. 3) Risiko erosi akibat semprotan uap basah atau kecepatan gas berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>dP_clean, dP_foul = jatuh tekanan gas kondisi bersih dan kotor (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sootblowing: (1) pastikan saluran uap sootblower sudah dikeringkan (drain condensate) agar uap basah tidak mengikis pipa; (2) jalankan berurutan mengikuti arah aliran gas; (3) evaluasi efektivitas dengan membandingkan T_g,out sebelum dan sesudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan dP melintasi economizer dari 400 Pa menjadi 650 Pa disertai kenaikan T_g,out 15 K menandakan perlunya siklus sootblowing atau pemeriksaan jembatan abu. Latihan: mengapa drainase kondensat wajib dilakukan sebelum sootblowing? (Kunci: tetesan air kecepatan tinggi memicu erosi logam pipa dan retak kejut termal).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak nozzle sootblower spesifik vendor. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A–5C. Kelanjutan: sistem kipas draft pada Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan sootblower terlalu sering pada tekanan uap berlebih yang justru menipiskan pipa lebih cepat daripada fouling.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Draft Alami, Forced Draft (FD), dan Induced Draft (ID)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur pergerakan udara dan gas buang dengan keseimbangan tekanan ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sistem pressurized furnace (hanya FD fan) dengan balanced draft (FD + ID fan).</p>
  <h4>Poin bahasan</h4><p>1) Peran FD fan mendorong udara pembakaran lewat APH ke burner. 2) Peran ID fan menarik gas buang melewati economizer, APH, dan ESP/baghouse ke cerobong. 3) Menjaga tekanan ruang bakar sedikit negatif (-25 hingga -100 Pa) pada balanced draft.</p>
  <h4>Definisi &amp; notasi</h4><p>P_fur = tekanan ruang bakar (Pa gauge); P_stack = draft cerobong (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengaturan draft: (1) kendalikan aliran udara melalui VFD/damper FD fan; (2) atur kecepatan ID fan untuk mempertahankan P_fur sedikit negatif; (3) pantau beban arus motor saat suhu lingkungan berubah (perubahan massa jenis udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang bakar balanced draft dijaga pada -50 Pa agar bila operator membuka lubang intip (peephole), udara luar masuk ke dalam dan bukan nyala api menyembur keluar. Latihan: apa kelemahan operasi tekanan ruang bakar terlalu negatif? (Kunci: masuknya udara liar/tramp air yang menurunkan efisiensi pembakaran dan membebani ID fan).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kurva karakteristik kipas sentrifugal dibahas di bidang Mekanika Fluida. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A–5D. Kelanjutan: prinsip sirkulasi alami ketel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan debit volumetrik kipas di pagi dingin dan siang panas tanpa mengoreksi massa jenis udara terhadap aliran massa oksigen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sirkulasi Alami (Natural Circulation) dan Rasio Sirkulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme dorongan hidrostatik pada ketel drum bertekanan subkritis.</p>
  <details>
  <summary><h3>A. Prinsip Hidrostatik Penggerak Sirkulasi Alami</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana selisih massa jenis air dan campuran uap-air menciptakan aliran tanpa pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong hidrostatik (driving head) sirkulasi alami dari tinggi kolom dan massa jenis.</p>
  <h4>Poin bahasan</h4><p>1) Perbedaan massa jenis air jenuh di downcomer (rho_d) terhadap campuran dua fasa di riser (rho_m). 2) Peran tinggi vertikal ketel H dalam menciptakan head dorong. 3) Keseimbangan antara gaya dorong dan total rugi gesek aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>dP_drive = beda tekanan penggerak (Pa atau kPa); rho_d = massa jenis air downcomer (kg/m^3); rho_m = massa jenis rata-rata riser (kg/m^3); g = 9,81 m/s^2; H = tinggi sirkuit efektif (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>dP_drive = (rho_d - rho_m) x g x H. Pada kondisi tunak: dP_drive = dP_friction + dP_accel + dP_minor. Prosedur: (1) tetapkan tekanan operasi untuk memperoleh rho_l dan rho_v; (2) hitung rho_m rata-rata sepanjang riser; (3) bandingkan dP_drive terhadap total tahanan hidrolik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel drum bertekanan 100 bar memiliki tinggi efektif H = 22 m, rho_d = 680 kg/m^3, dan rho_m = 420 kg/m^3. Maka dP_drive = (680 - 420) x 9,81 x 22 = 56.113 Pa = 56,11 kPa. Latihan: hitung dP_drive jika H dikurangi menjadi 16 m dengan massa jenis sama. (Kunci: 40,81 kPa).</p>
  <h4>Batas Cakupan</h4><p>Asumsi massa jenis rata-rata homogen tanpa integrasi profil fraksi hampa lokal. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3 dan 5. Kelanjutan: rasio sirkulasi pada Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ketinggian ketel yang besar selalu cukup tanpa memeriksa rugi gesek lokal di header dan tekukan pipa.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Sirkulasi (Circulation Ratio) dan Kualitas Uap Riser</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi berapa kali lipat air bersirkulasi dibandingkan uap yang keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio sirkulasi (CR) dan kualitas uap keluaran riser (x_exit).</p>
  <h4>Poin bahasan</h4><p>1) Hubungan timbal balik CR = 1 / x_exit. 2) Rentang operasi aman sirkulasi alami (CR tipikal 4–12 tergantung tekanan). 3) Risiko kenaikan x_exit terlalu tinggi terhadap dryout dinding pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>CR = rasio sirkulasi (tanpa satuan); m_circ = laju aliran air masuk riser (kg/s); m_steam = laju uap keluar riser (kg/s); x_exit = fraksi massa uap di puncak riser.</p>
  <h4>Rumus &amp; prosedur</h4><p>CR = m_circ / m_steam = 1 / x_exit. Prosedur: (1) tentukan batas kualitas uap aman pada tekanan desain (makin tinggi tekanan, CR boleh lebih rendah tetapi harus hati-hati); (2) hitung m_circ yang dibutuhkan; (3) pastikan kecepatan air masuk riser cukup membasahi seluruh dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika uap meninggalkan puncak riser dengan kualitas x_exit = 0,25 (25% massa berupa uap, 75% air cair), maka rasio sirkulasi CR = 1 / 0,25 = 4,0. Latihan: bila ketel beroperasi pada CR = 8,0 dan menghasilkan 20 kg/s uap, berapakah aliran air total m_circ di downcomer? (Kunci: 160 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Korelasi slip ratio antar fasa tidak diturunkan lengkap. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Kelanjutan: batas tekanan operasi Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran air yang besar di riser membuang energi, padahal sirkulasi berlebih justru melindungi pipa dari overheating.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Tekanan Operasi terhadap Gaya Dorong Sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan melemahnya sirkulasi alami saat tekanan mendekati titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mengapa selisih (rho_l - rho_v) menyusut tajam di atas 160–180 bar.</p>
  <h4>Poin bahasan</h4><p>1) Tren penurunan rho_l dan kenaikan rho_v seiring naiknya tekanan jenuh. 2) Batas praktis ketel drum sirkulasi alami (~165–185 bar). 3) Peralihan ke sirkulasi berbantu atau once-through di atas ambang tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>P_sat = tekanan jenuh (bar); d_rho = rho_l - rho_v (kg/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) baca tabel uap untuk P_sat = 10, 50, 100, 170, dan 220 bar; (2) hitung d_rho pada tiap tekanan; (3) evaluasi penurunan dP_drive relatif terhadap rugi gesek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih massa jenis air-uap turun dari ~950 kg/m^3 pada 10 bar menjadi ~540 kg/m^3 pada 100 bar dan menjadi nol tepat di 220,64 bar. Latihan: sebutkan dampak langsung penurunan d_rho terhadap diameter downcomer yang diperlukan. (Kunci: diperlukan penampang downcomer lebih besar dan tinggi ketel lebih tinggi agar gesekan turun dan head dorong cukup).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tabel sifat termodinamika fluida superkritis. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B. Kelanjutan: fenomena DNB/dryout pada Subbab 6D.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan desain sirkulasi alami pada tekanan operasi di atas 190 bar tanpa memperhitungkan melemahnya gaya dorong saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>D. Departure from Nucleate Boiling (DNB) dan Dryout pada Riser</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme hilangnya lapisan cairan pembasah yang memicu pipa pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan DNB (kualitas rendah, fluks panas tinggi) dari dryout (kualitas tinggi, lapisan film menipis).</p>
  <h4>Poin bahasan</h4><p>1) Pendidihan nukleat yang sangat efektif vs film boiling yang mengisolasi dinding. 2) Lonjakan drastis suhu logam pipa saat koefisien perpindahan panas anjlok. 3) Penggunaan pipa berulir dalam (rifled tubing) untuk menjaga air membasahi dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>CHF = Critical Heat Flux (kW/m^2); q&#x27;&#x27; = fluks panas lokal (kW/m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) jaga q&#x27;&#x27; lokal di bawah CHF desain dengan margin aman; (2) tingkatkan laju massa air di riser; (3) hindari pemanasan tak simetris (hot spot nyala api) pada sisi riser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat terjadi DNB di zona burner tertinggi, lapisan uap mengisolasi dinding pipa sehingga suhu logam baja karbon dapat melompat di atas 550 degC dan mengalami kegagalan pecah singkat. Latihan: mengapa pipa rifled (beralur heliks dalam) membantu mencegah dryout? (Kunci: gaya sentrifugal mendorong cairan lebih berat tetap menempel di dinding pipa).</p>
  <h4>Batas Cakupan</h4><p>Korelasi CHF empiris spesifik berada di literatur perpindahan panas dua fasa. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6C. Kelanjutan: aliran macet dan flow reversal pada Subbab 6E.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ketebalan dinding pipa yang lebih tebal otomatis mencegah overheating saat DNB terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakstabilan Sirkulasi: Flow Stagnation dan Flow Reversal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gangguan distribusi aliran antar pipa riser paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala sirkulasi terbalik saat beberapa pipa menerima panas terlalu sedikit atau terlalu banyak.</p>
  <h4>Poin bahasan</h4><p>1) Pipa kurang panas mengalami densitas tinggi dan aliran melambat/terbalik. 2) Pipa terlalu panas mengalami lonjakan kualitas uap sehingga rugi gesek meningkat dan aliran justru tercekik. 3) Efek distribusi tekanan tidak merata di lower header.</p>
  <h4>Definisi &amp; notasi</h4><p>v_in = kecepatan masuk air di dasar riser (m/s); dP_header = perbedaan tekanan di header (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) pantau indikasi termokopel dinding riser pada titik kritis; (2) evaluasi keseimbangan distribusi nyala burner; (3) periksa kemungkinan penyumbatan parsial oleh kerak/lumpur di lubang masuk riser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa riser sudut (corner tube) yang menerima fluks panas jauh lebih kecil daripada pipa tengah rentan mengalami stagnation selama start-up bertekanan rendah. Latihan: sebutkan dampak penumpukan kotoran di satu ujung lower header terhadap sirkulasi pipa terdekat. (Kunci: menghambat pasokan air dingin ke riser tersebut dan meningkatkan risiko dryout).</p>
  <h4>Batas Cakupan</h4><p>Analisis osilasi gelombang densitas (density wave oscillation) tingkat lanjut tidak diuraikan. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6D. Kelanjutan: variasi tinggi kolom dan geometri downcomer pada Subbab 6F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan beban panas sisi kiri dan kanan ruang bakar saat membaca sirkulasi rata-rata.</p>
  </details>
  <details>
  <summary><h3>F. Geometri Downcomer, Isolasi Panas, dan Pencegahan Cavitation</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar air downcomer tetap cair jenuh tanpa terbentuknya gelembung uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci cara menjaga margin subcooling di downcomer dan mencegah pemisahan aliran vortex di dasar drum.</p>
  <h4>Poin bahasan</h4><p>1) Penambahan air umpan dingin yang diarahkan dekat pintu masuk downcomer untuk memberi sedikit subcooling. 2) Penggunaan vortex breaker di mulut downcomer drum. 3) Isolasi downcomer eksternal terhadap panas ruang bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>dT_sub = derajat subcooling air downcomer (K); h_sub = selisih entalpi subcooling (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain downcomer: (1) pasang vortex breaker berbentuk salib di dalam drum; (2) pastikan penurunan tekanan mendadak (flashing) tidak terjadi di tekukan atas downcomer; (3) hitung rasio luas penampang downcomer yang meminimalkan rugi kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada start-up atau trip mendadak ketika tekanan drum turun cepat, air jenuh di downcomer rentan mengalami flashing menjadi uap yang memangkas aliran sirkulasi alami. Latihan: apa fungsi vortex breaker di pintu masuk downcomer drum? (Kunci: mencegah pusaran yang menarik uap dari ruang uap drum ikut terhisap turun ke downcomer).</p>
  <h4>Batas Cakupan</h4><p>Detail pengelasan nozzle drum mengacu pada ASME Section I. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A–6E. Kelanjutan: perbandingan dengan sirkulasi paksa dan once-through pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melepas atau tidak memasang kembali vortex breaker saat inspeksi dalam drum uap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sirkulasi Paksa, Sirkulasi Berbantu, dan Boiler Once-Through</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alternatif mekanis ketika dorongan hidrostatik alami tidak lagi memadai.</p>
  <details>
  <summary><h3>A. Boiler Sirkulasi Paksa (Forced Circulation) dan Berbantu (Assisted)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pompa sirkulasi (BCP) untuk memaksa laju aliran air melalui riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketel sirkulasi berbantu (dengan drum pada ~180 bar) dan sirkulasi paksa penuh (LaMont/HRSG vertikal).</p>
  <h4>Poin bahasan</h4><p>1) Penggunaan Boiler Circulating Pump (BCP) bertekanan tinggi dan kedap bocor (wet-motor atau glandless). 2) Orifice pengatur aliran di setiap pintu masuk riser paralel. 3) Fleksibilitas ukuran pipa riser lebih kecil dan start-up lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>P_pump = kenaikan tekanan pompa sirkulasi (bar); CR_paksa = rasio sirkulasi pompa (umumnya 3–4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi BCP: (1) pastikan NPSH tersedia cukup agar pompa tidak kavitasi pada air jenuh; (2) cek daya parasitik pompa terhadap output pembangkit; (3) sediakan pompa cadangan (redundancy 2x100% atau 3x50%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: HRSG aliran gas vertikal dengan pipa evaporasi horizontal wajib memakai sirkulasi paksa agar gelembung uap terdorong keluar dan tidak terjebak di atap pipa (steam blanketing). Latihan: mengapa setiap pipa riser pada sirkulasi paksa diberi orifice di sisi masuk? (Kunci: menyamakan rugi tekanan dan mencegah aliran lebih hanya melewati pipa berhambatan kecil).</p>
  <h4>Batas Cakupan</h4><p>Analisis hidrodinamika pompa wet-motor internal berada di manual pabrikan. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6. Kelanjutan: ketel once-through Benson pada Subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mematikan seluruh pompa sirkulasi saat ruang bakar masih panas atau menyimpan bara tanpa aliran pendingin.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Boiler Once-Through (Benson dan Sulzer)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus sirkulasi ulang sehingga seluruh air umpan menguap dalam satu kali jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan desain boiler Benson (pipa spiral) dan desain pipa vertikal beralur (rifled).</p>
  <h4>Poin bahasan</h4><p>1) Konfigurasi spiral-wound untuk meratakan penyerapan panas tiap pipa paralel. 2) Peran separator start-up untuk beroperasi pada beban parsial subkritis (mode sliding pressure). 3) Ketiadaan drum berdinding sangat tebal yang mempercepat perubahan beban (ramp rate).</p>
  <h4>Definisi &amp; notasi</h4><p>m_fw = laju air umpan (kg/s); Q_in = beban panas ruang bakar (MW); T_sh = suhu uap keluar (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada once-through, titik berakhirnya penguapan (dryout/end-point) bergeser sesuai rasio bahan bakar terhadap air umpan. Prosedur kendali: (1) kunci rasio Q_in / m_fw agar entalpi keluar separator selalu superpanas pada beban penuh; (2) atur spray hanya untuk fine-tuning suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 100%, PLTU once-through dapat naik beban 3–5% per menit lebih cepat dibandingkan drum boiler super tebal karena risiko tegangan termal dinding drum hilang. Latihan: mengapa pipa dinding ruang bakar Benson sering dililit spiral? (Kunci: setiap pipa melewati zona panas tengah dan sudut dingin secara bergantian sehingga entalpi akhirnya seragam).</p>
  <h4>Batas Cakupan</h4><p>Detail kontrol koordinasi boiler-turbin (coordinated control) dibahas di Bidang 04/Sistem Kendali. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Kelanjutan: sliding pressure pada Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ketiadaan drum membuat boiler once-through lebih murah dalam biaya pengolahan air (padahal jauh lebih ketat).</p>
  </details>
  <details>
  <summary><h3>C. Operasi Tekanan Geser (Sliding Pressure) pada Beban Parsial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tekanan uap sebanding beban agar katup turbin terbuka lebar dan efisiensi parsial tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan efisiensi pompa air umpan (BFP) dan turbin HP saat memakai sliding pressure dibanding tekanan tetap.</p>
  <h4>Poin bahasan</h4><p>1) Perbandingan fixed pressure vs pure sliding vs modified sliding pressure. 2) Penurunan kerja pemompaan BFP saat beban turun ke 50%. 3) Penurunan beda suhu jenuh-superpanas yang melindungi turbin dari kejut termal.</p>
  <h4>Definisi &amp; notasi</h4><p>P_main = tekanan uap utama (bar); W_pump = daya pompa air umpan (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya pompa kira-kira sebanding dengan laju aliran x kenaikan tekanan. Pada sliding pressure beban 50%, baik aliran maupun tekanan turun hampir separuhnya sehingga daya BFP terpangkas signifikan. Prosedur: (1) ikuti kurva sliding OEM; (2) gunakan modified sliding (throttle margin ~5–10%) jika jaringan butuh respons frekuensi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTU superkritis yang turun beban dari 100% (250 bar) ke 50% menurunkan tekanan uap ke sekitar 130 bar (subkritis) dengan bantuan separator start-up. Latihan: apa kelemahan pure sliding pressure untuk pengaturan frekuensi jaringan? (Kunci: tidak memiliki cadangan throttling katup turbin untuk respons lonjakan daya instan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerugian throttling katup kendali turbin rinci. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7B. Kelanjutan: perbandingan kebutuhan air umpan pada Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan mode pure sliding pressure ketika pembangkit ditugaskan menjadi pengatur frekuensi primer (governor free).</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Kualitas Air dan Risiko Deposit pada Once-Through</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran kondensat polishing penuh untuk mencegah kerak garam di dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sistem pemurnian kondensat (condensate polisher) bersifat wajib pada boiler once-through.</p>
  <h4>Poin bahasan</h4><p>1) Ketiadaan blowdown berarti 100% padatan terlarut masuk akan mengendap di zona transisi atau terbawa ke turbin. 2) Pengendalian All-Volatile Treatment (AVT) atau Oxygenated Treatment (OT). 3) Ambang silika, natrium, dan kation konduktivitas ultra-rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>TDS = Total Dissolved Solids (ppb); kappa_c = konduktivitas kation (uS/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengawasan: (1) wajibkan pemantauan daring konduktivitas kation di bawah 0,1–0,15 uS/cm; (2) hentikan boiler bila terjadi kebocoran air laut di kondensor; (3) lakukan acid cleaning terjadwal sebelum deposit menghambat perpindahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kebocoran air pendingin sekecil beberapa liter per jam di kondensor langsung memaksa unit once-through membatasi beban atau trip jika melewati ambang polisher. Latihan: sebutkan mengapa bahan kimia padat (seperti fosfat) tidak boleh dipakai di boiler once-through. (Kunci: padatan akan mengkristal di zona penguapan dan menyumbat pipa atau mengotori turbin).</p>
  <h4>Batas Cakupan</h4><p>Kimia pengolahan air rinci ketel drum dibahas pada Bab 15. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7C. Kelanjutan: rangkuman pilihan sirkulasi pada Subbab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menunda perbaikan kebocoran kecil pipa kondensor pada unit once-through.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Komprehensif Sirkulasi Alami, Berbantu, dan Once-Through</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batasan desain, respons beban, daya parasitik, dan kompleksitas pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekomendasikan arsitektur sirkulasi terbaik untuk rentang tekanan 40 bar hingga 280 bar.</p>
  <h4>Poin bahasan</h4><p>1) Kriteria tekanan kerja optimal masing-masing teknologi. 2) Daya parasitik pompa sirkulasi vs kerumitan kontrol once-through. 3) Kecepatan start-up dingin/panas dan ketahanan terhadap fluktuasi beban.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_aux = beban daya bantu relatif (%); R_ramp = laju perubahan beban (%/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) di bawah 160 bar: utamakan sirkulasi alami (kecuali kendala ruang seperti HRSG vertikal); (2) 160–185 bar: pertimbangkan alami vs berbantu berdasarkan kebutuhan ramp rate; (3) di atas 220 bar: wajib once-through.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembangkit industri 65 bar memilih sirkulasi alami untuk menghindari biaya dan perawatan pompa sirkulasi bertekanan tinggi. Latihan: sebutkan alasan utama boiler subkritis 170 bar modern masih banyak memilih sirkulasi alami dibanding berbantu. (Kunci: keandalan lebih tinggi karena tanpa risiko trip pompa BCP dan daya parasitik lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan harga komponen spesifik vendor. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A–7D. Kelanjutan: peralihan ke dunia HRSG pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sirkulasi alami bertekanan tinggi dengan desain sekali-lewat (once-through).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Konsep Dasar HRSG pada Pembangkit Listrik Tenaga Gas dan Uap (GTCC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Heat Recovery Steam Generator sebagai jembatan energi turbin gas ke turbin uap.</p>
  <details>
  <summary><h3>A. Peran HRSG dalam Meningkatkan Efisiensi Termal GTCC</h3></summary>
  <p><strong>Catatan:</strong> Menangkap panas buang turbin gas bersuhu 500–650 degC menjadi daya listrik tambahan tanpa bahan bakar baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kontribusi HRSG dalam mendorong efisiensi siklus kombinasi dari ~38–42% (simple cycle) menjadi ~58–62%.</p>
  <h4>Poin bahasan</h4><p>1) Profil gas buang turbin gas: aliran massa sangat besar, suhu sedang, kadar O2 tinggi (~12–15%). 2) Pemanfaatan panas sisa secara bertingkat dari suhu tinggi ke suhu rendah. 3) Efek jatuh tekanan sisi gas (backpressure) terhadap daya turbin gas.</p>
  <h4>Definisi &amp; notasi</h4><p>m_g = laju massa gas buang (kg/s); T_g,in = suhu gas masuk HRSG (degC); T_g,out = suhu cerobong HRSG (degC); dP_hrsg = rugi tekan gas melintasi HRSG (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panas yang dipulihkan: Q_rec = m_g x c_p,g x (T_g,in - T_g,out). Prosedur desain: (1) pastikan dP_hrsg rendah (tipikal 2,0–3,5 kPa) karena tiap 1 kPa backpressure memangkas daya turbin gas sekitar 0,3–0,5%; (2) turunkan T_g,out serendah mungkin di atas titik embun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Turbin gas melepaskan m_g = 350 kg/s pada 600 degC dan HRSG mendinginkannya hingga 100 degC (c_p,g = 1,12 kJ/kg.K). Panas yang dipulihkan Q_rec = 350 x 1,12 x 500 = 196,0 MW termal. Latihan: hitung Q_rec jika T_g,out naik menjadi 150 degC akibat fouling. (Kunci: 176,4 MW — kehilangan 19,6 MW panas).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan efisiensi siklus Brayton dan turbin gas lengkap ada pada buku terkait. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1 dan 7. Kelanjutan: konfigurasi orientasi HRSG pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan gas di dalam HRSG secara berlebihan untuk mengejar kompak tanpa memperhitungkan penalti daya turbin gas.</p>
  </details>
  <details>
  <summary><h3>B. Orientasi Aliran Gas Horizontal vs Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua tata letak konstruksi utama HRSG di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara HRSG horizontal (sirkulasi alami) dan vertikal (sirkulasi paksa) berdasarkan luas lahan dan pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>1) Horizontal gas-flow: pipa air vertikal, sirkulasi alami mudah, membutuhkan jejak lahan (footprint) lebih panjang. 2) Vertical gas-flow: pipa air horizontal, butuh pompa sirkulasi atau desain draining khusus, lahan lebih kompak. 3) Kemudahan pengurasan (drainability) saat start-up dan shutdown.</p>
  <h4>Definisi &amp; notasi</h4><p>A_land = kebutuhan luas lahan (m^2); H_stack = tinggi total struktur (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) periksa luas lahan yang tersedia; (2) tinjau kebutuhan sirkulasi alami vs pompa; (3) periksa kemudahan inspeksi dan penggantian modul pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembangkit di lahan terbatas kota besar sering mengadopsi HRSG vertikal, sedangkan proyek lapangan hijau (greenfield) skala besar umumnya memilih HRSG horizontal bersirkulasi alami. Latihan: mengapa pipa horizontal pada HRSG vertikal lebih rentan menampung kondensat saat standby? (Kunci: tidak mengalir turun secara gravitasi sehingga berisiko water hammer atau korosi pitting jika tidak dikeringkan sempurna).</p>
  <h4>Batas Cakupan</h4><p>Analisis fondasi sipil dan ketahanan gempa tidak dibahas. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A. Kelanjutan: pipa bersirip (finned tubes) pada Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memilih konfigurasi vertikal tanpa menyediakan sistem ventilasi dan pengurasan kondensat lengkap pada pipa horizontal.</p>
  </details>
  <details>
  <summary><h3>C. Pipa Bersirip (Finned Tubes): Geometri Spiral Padat dan Bergerigi</h3></summary>
  <p><strong>Catatan:</strong> Memperbesar luas permukaan luar sisi gas untuk mengimbangi koefisien perpindahan panas gas yang rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan solid fin vs serrated fin serta efek kerapatan sirip terhadap fouling.</p>
  <h4>Poin bahasan</h4><p>1) Resistansi termal gas (h_g ~ 40–100 W/m^2.K) jauh lebih besar daripada sisi uap/air. 2) Penambahan sirip menaikkan rasio luas permukaan hingga 10–18 kali. 3) Penggunaan kerapatan sirip lebih rendah pada area berdebu atau saat memakai bahan bakar minyak.</p>
  <h4>Definisi &amp; notasi</h4><p>N_fin = jumlah sirip per inci atau per meter; h_f = tinggi sirip (mm); t_f = tebal sirip (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan sirip: (1) gas alam bersih membolehkan 6–7 sirip/inci bergerigi; (2) bahan bakar dual-fuel (gas/HSD) dibatasi sekitar 4–5 sirip/inci solid; (3) batasi suhu ujung sirip di bawah batas oksidasi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan pipa bersirip memungkinkan panjang modul HRSG jauh lebih ringkas dan menekan jatuh tekanan sisi gas dibanding tumpukan besar pipa polos. Latihan: apa yang terjadi bila sirip rapat dipasang pada HRSG yang sering membakar minyak diesel berat? (Kunci: jelaga cepat menutup celah antar sirip, dP_hrsg melonjak, dan perpindahan panas anjlok).</p>
  <h4>Batas Cakupan</h4><p>Rumus efisiensi sirip (fin efficiency) Bessel/hiperbolik dibahas pada buku Perpindahan Kalor. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B. Kelanjutan: supplementary firing (duct burner) pada Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan jumlah sirip maksimum dari katalog gas alam untuk HRSG yang memakai gas buang kotor.</p>
  </details>
  <details>
  <summary><h3>D. Pembakaran Tambahan (Duct Burner / Supplementary Firing)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sisa O2 tinggi di gas buang turbin gas untuk menambah daya puncak atau uap proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tambahan panas dan kenaikan suhu gas akibat duct burner di depan superheater atau evaporator.</p>
  <h4>Poin bahasan</h4><p>1) Gas buang turbin gas masih mengandung 12–15% oksigen sehingga tidak selalu perlu udara tambahan. 2) Pemasangan duct burner untuk menaikkan suhu gas dari ~600 degC ke ~750–850 degC. 3) Kompromi antara peningkatan output MW dan sedikit penurunan efisiensi siklus kombinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>T_db,out = suhu gas setelah duct burner (degC); Q_db = panas bahan bakar duct burner (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_db,out ≈ T_g,in + Q_db / (m_g x c_p,g). Prosedur pemeriksaan: (1) pastikan kadar O2 mencukupi (biasanya minimal ~12% sebelum burner); (2) pastikan dinding liner tahan suhu lebih tinggi; (3) cek kecukupan kapasitas turbin uap dan generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyalakan duct burner sebesar Q_db = 40 MW pada aliran gas m_g = 350 kg/s (c_p,g = 1,15 kJ/kg.K) menaikkan suhu gas sebesar 40.000 / (350 x 1,15) = 99,4 K. Latihan: mengapa efisiensi tambahan dari duct burner umumnya lebih rendah dari siklus GTCC tanpa firing? (Kunci: panas tambahan hanya masuk ke siklus Rankine bertekanan lebih rendah tanpa melewati ekspansi turbin gas).</p>
  <h4>Batas Cakupan</h4><p>Desain kontrol keselamatan gas burner dibahas ringkas di Bab 12 dan standar NFPA 85. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8C. Kelanjutan: diverter damper dan bypass stack pada Subbab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan duct burner di atas batas suhu maksimum desain logam pipa superheater yang sudah terpasang.</p>
  </details>
  <details>
  <summary><h3>E. Diverter Damper, Bypass Stack, dan SCR/CO Catalyst</h3></summary>
  <p><strong>Catatan:</strong> Mengelola fleksibilitas operasi siklus terbuka (open cycle) serta pengendalian emisi NOx/CO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi diverter damper dan jendela suhu optimal katalis SCR.</p>
  <h4>Poin bahasan</h4><p>1) Fungsi bypass stack agar turbin gas dapat beroperasi mandiri saat HRSG/turbin uap dalam pemeliharaan. 2) Sistem seal-air pada diverter damper untuk mencegah kebocoran gas panas ke pekerja pemeliharaan. 3) Penempatan SCR (Selective Catalytic Reduction) pada zona suhu ~300–400 degC di dalam HRSG.</p>
  <h4>Definisi &amp; notasi</h4><p>T_scr = jendela suhu kerja katalis SCR (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keselamatan bypass: (1) verifikasi penutupan rapat diverter damper; (2) aktifkan kipas seal air bertekanan lebih tinggi dari gas buang; (3) konfirmasi isolasi fisik sebelum mengizinkan entri personel ke dalam casing HRSG.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GTCC modern dengan batas NOx ketat, modul katalis SCR disisipkan di tengah-tengah bank evaporator HP agar selalu berada tepat pada jendela suhu 320–380 degC di berbagai beban. Latihan: apa akibat menempatkan SCR terlalu dekat cerobong (suhu ~120 degC)? (Kunci: reaksi reduksi amonia tidak aktif dan terbentuk endapan amonium bisulfat).</p>
  <h4>Batas Cakupan</h4><p>Kimia reaksi katalitik SCR rinci dibahas di bidang Teknik Kimia/Lingkungan. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A–8D. Kelanjutan: analisis profil temperatur pinch point dan approach pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu damper tanpa seal air untuk keselamatan pekerja yang masuk ke ruang HRSG saat turbin gas menyala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Profil Temperatur HRSG — Pinch Point dan Approach Temperature</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai neraca energi inti perancangan HRSG melalui diagram T–Q.</p>
  <details>
  <summary><h3>A. Diagram T–Q (Temperatur vs Panas Terpindahkan) pada HRSG</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan profil pendinginan gas buang berdampingan dengan profil pemanasan air/uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram T–Q tiga zona (economizer, evaporator, superheater) dan menandai titik silang minimum.</p>
  <h4>Poin bahasan</h4><p>1) Garis gas buang turun miring kontinu dari kiri ke kanan. 2) Garis air/uap memiliki tiga segmen: naik (economizer), datar konstan di T_sat (evaporator), dan naik lagi (superheater). 3) Larangan persilangan kurva (hukum kedua termodinamika).</p>
  <h4>Definisi &amp; notasi</h4><p>T_g = suhu gas buang (degC); T_w/s = suhu air atau uap (degC); Q = panas kumulatif terpindahkan (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan diagram T–Q: (1) tetapkan tekanan uap P_s untuk memperoleh T_sat; (2) hitung panas masing-masing zona (SH, Evap, Eco); (3) pastikan selalu ada selisih T_g &gt; T_w/s di seluruh titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan 40 bar (T_sat = 250,4 degC), kurva uap datar pada 250,4 degC di sepanjang bagian evaporator sehingga jarak terdekat ke garis gas terjadi tepat di pintu masuk air jenuh ke evaporator. Latihan: mengapa evaporasi tidak boleh digambar miring ke atas untuk air murni? (Kunci: pada tekanan konstan, perubahan fasa air murni berlangsung isothermal di T_sat).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil tekanan berubah akibat jatuh tekanan fluida yang kecil. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8. Kelanjutan: definisi pinch point pada Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain panas keluaran economizer tanpa mengecek apakah garis gas buang bersilangan dengan garis air jenuh di titik pinch.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Pinch Point dan Pengaruhnya terhadap Luas Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih suhu terkecil antara gas buang yang meninggalkan evaporator dan air jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kompromi antara pinch point kecil (pemulihan panas maksimal) dan luas permukaan/biaya HRSG.</p>
  <h4>Poin bahasan</h4><p>1) Rumus T_pinch = T_g,pinch - T_sat. 2) Rentang desain ekonomis tipikal 8–15 K. 3) Lonjakan tajam kebutuhan luas permukaan A jika T_pinch ditekan di bawah 5 K.</p>
  <h4>Definisi &amp; notasi</h4><p>T_pinch = pinch point (K atau degC); T_g,pinch = suhu gas keluar evaporator (degC); T_sat = suhu jenuh air/uap (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_pinch = T_g,pinch - T_sat. Prosedur iterasi desain: (1) pilih T_pinch awal (misal 10 K); (2) hitung produksi uap maksimum m_s; (3) periksa rasio luas permukaan evaporator terhadap tambahan uap yang didapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan T_sat = 250,4 degC dan T_pinch = 10 K, maka suhu gas meninggalkan zona evaporator adalah T_g,pinch = 260,4 degC. Latihan: bila T_pinch diperbesar dari 10 K menjadi 20 K, bagaimana perubahan produksi uap dan ukuran evaporator? (Kunci: produksi uap turun, namun ukuran dan biaya evaporator jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Optimasi biaya modal vs harga listrik dibahas singkat di konteks Buku 35. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A. Kelanjutan: approach temperature pada Subbab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menentukan laju uap target tanpa mengecek apakah T_pinch turun negatif (mustahil secara termodinamika).</p>
  </details>
  <details>
  <summary><h3>C. Approach Temperature pada Economizer HRSG</h3></summary>
  <p><strong>Catatan:</strong> Menjaga selisih suhu air umpan keluar economizer di bawah suhu jenuh drum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung T_fw,eco dan menjelaskan alasan diperlukannya approach temperature positif (5–15 K).</p>
  <h4>Poin bahasan</h4><p>1) Rumus T_appr = T_sat - T_fw,eco. 2) Pencegahan penguapan dini (steaming) di dalam pipa economizer saat beban berubah. 3) Dampak approach temperature kecil terhadap berkurangnya beban evaporator.</p>
  <h4>Definisi &amp; notasi</h4><p>T_appr = approach temperature (K atau degC); T_fw,eco = suhu air keluar economizer (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_appr = T_sat - T_fw,eco. Prosedur: (1) tetapkan T_appr tipikal 8–12 K pada desain beban dasar; (2) periksa kembali pada beban parsial agar tidak terjadi boiling; (3) hitung entalpi air masuk drum h_fw,eco.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk T_sat = 250,4 degC dan T_appr = 8 K, air keluar economizer bersuhu T_fw,eco = 242,4 degC (kkal ~1.051 kJ/kg dengan c_p,w ~4,5 kJ/kg.K). Latihan: apa risikonya jika desain memakai T_appr = 0 K? (Kunci: sedikit kenaikan beban atau penurunan tekanan drum langsung membuat air mendidih di economizer dan memicu water hammer).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan steaming economizer khusus hanya diizinkan pada desain pabrikan tertentu. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9B. Kelanjutan: perhitungan produksi uap pada Subbab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi pinch point (sisi gas-evaporator) dengan approach temperature (sisi air economizer-drum).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Neraca Energi dan Produksi Uap HRSG Satu Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju aliran uap dan suhu gas cerobong langkah demi langkah dari profil T_g,in, pinch, dan approach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan neraca energi HP evaporator+superheater untuk menemukan m_s serta suhu cerobong T_g,out.</p>
  <h4>Poin bahasan</h4><p>1) Menghitung panas gas dari T_g,in ke T_g,pinch. 2) Membagi panas tersebut dengan selisih entalpi (h_sh - h_fw,eco) untuk memperoleh m_s. 3) Menghitung panas economizer dan suhu gas keluar cerobong T_g,out.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_evap_sh = panas gabungan SH+evaporator (kW); Q_eco = panas economizer (kW); T_g,out = suhu cerobong HRSG (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>m_s = [m_g x c_p,g x (T_g,in - T_g,pinch)] / (h_sh - h_fw,eco). Q_eco = m_s x (h_fw,eco - h_fw,in). T_g,out = T_g,pinch - Q_eco / (m_g x c_p,g). Prosedur selalu dimulai dari titik pinch karena di sanalah kendala termodinamika berada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gas m_g = 350 kg/s, c_p,g = 1,12 kJ/kg.K, T_g,in = 600 degC, T_g,pinch = 260,4 degC (40 bar, pinch 10 K, approach 8 K), h_sh = 3.445 kJ/kg, h_fw,eco = 1.051 kJ/kg, h_fw,in = 460 kJ/kg. Didapat Q_evap_sh = 133,12 MW, m_s = 55,61 kg/s, Q_eco = 32,86 MW, dan T_g,out = 176,6 degC. Latihan: mengapa T_g,out masih cukup tinggi (~176,6 degC)? (Kunci: keterbatasan satu tingkat tekanan membuat sisa panas di bawah 260 degC tidak termanfaatkan penuh — ini mendorong desain multi-tekanan di Bab 10).</p>
  <h4>Batas Cakupan</h4><p>Asumsi c_p,g konstan rata-rata dan rugi radiasi HRSG kecil (~0,5–1%) diabaikan dalam perhitungan pengantar. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A–9C. Kelanjutan: pengaruh beban parsial pada Subbab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung m_s dengan langsung mengasumsikan T_g,out = 100 degC terlebih dahulu tanpa memeriksa apakah titik pinch dilanggar.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Perubahan Suhu Gas Buang dan Suhu Lingkungan pada Pinch Point</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perilaku HRSG saat suhu ambien tropis Indonesia naik atau beban turbin gas turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pergeseran titik pinch ketika suhu masuk gas buang dan laju massa m_g berubah.</p>
  <h4>Poin bahasan</h4><p>1) Suhu udara ambien tinggi menurunkan kerapatan udara sehingga m_g turun dan T_g,in cenderung sedikit naik. 2) Kondisi operasi di luar desain (off-design) memengaruhi keseimbangan luas permukaan SH, Evap, dan Eco. 3) Verifikasi titik pinch baru menggunakan metode efektivitas-NTU atau iterative rating.</p>
  <h4>Definisi &amp; notasi</h4><p>T_amb = suhu udara ambien (degC); m_s,off = produksi uap off-design (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi off-design: (1) kunci geometri luas permukaan A terpasang; (2) masukkan m_g dan T_g,in baru dari kurva turbin gas; (3) iterasi m_s dan tekanan geser (sliding) hingga seluruh neraca energi dan perpindahan panas terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika turbin gas dioperasikan di Indonesia pada siang hari terik (34 degC vs ISO 15 degC), laju massa gas turun ~6–8%, memangkas produksi uap HRSG meski suhu gas masuk sedikit lebih tinggi. Latihan: bagaimana cara mempertahankan suhu uap superpanas saat beban turun? (Kunci: beberapa HRSG memasang attemperator atau mengizinkan suhu uap sedikit turun sesuai toleransi turbin).</p>
  <h4>Batas Cakupan</h4><p>Simulasi off-design multi-tekanan penuh menggunakan perangkat lunak komersial khusus. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9D. Kelanjutan: pengaruh tekanan uap terhadap suhu cerobong pada Subbab 9F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai T_pinch desain konstan saat memodelkan operasi beban parsial tanpa mengunci luas permukaan pipa terpasang.</p>
  </details>
  <details>
  <summary><h3>F. Efek Pemilihan Tekanan Uap terhadap Suhu Cerobong HRSG</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara termodinamika mengapa menaikkan tekanan uap tunggal justru menaikkan T_g,out.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off antara kualitas entalpi uap (tekanan tinggi) dan kuantitas panas yang pulih (T_g,out rendah).</p>
  <h4>Poin bahasan</h4><p>1) Semakin tinggi P_s, semakin tinggi T_sat sehingga T_g,pinch ikut terdorong naik. 2) Lebih sedikit panas gas di bawah T_g,pinch yang bisa dipakai economizer tunggal. 3) Menjadi alasan utama perlunya HRSG dua dan tiga tekanan (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>P_s = tekanan uap tunggal (bar); T_g,out = suhu cerobong (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) ulangi hitungan Subbab 9D untuk P_s = 10, 40, dan 80 bar; (2) plot T_g,out dan total daya turbin uap terhadap P_s; (3) identifikasi tekanan optimum siklus tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada HRSG satu tekanan, menaikkan tekanan dari 40 bar (T_sat 250 degC) ke 80 bar (T_sat 295 degC) mengangkat T_g,pinch sekitar 45 K dan membiarkan suhu cerobong melonjak di atas 200 degC. Latihan: sebutkan solusi rekayasa utama untuk memulihkan panas gas sisa 200 degC ke 95 degC tanpa menurunkan tekanan uap utama. (Kunci: menambahkan drum/evaporator tingkat tekanan menengah dan rendah pada HRSG multi-tekanan).</p>
  <h4>Batas Cakupan</h4><p>Analisis eksergi siklus Rankine detail dirujuk ke literatur termodinamika lanjut. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9D–9E. Kelanjutan: HRSG multi-tekanan pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menaikkan tekanan uap setinggi mungkin pada HRSG satu tekanan selalu menaikkan output daya turbin uap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: HRSG Satu Tekanan, Dua Tekanan, dan Tiga Tekanan dengan Reheat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi pemulihan panas bertingkat untuk meminimalkan kehilangan eksergi di HRSG.</p>
  <details>
  <summary><h3>A. HRSG Satu Tekanan (Single-Pressure): Aplikasi dan Keterbatasan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan kesederhanaan HRSG satu tekanan lebih menguntungkan daripada efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan skenario industri kogenerasi yang tepat menggunakan HRSG satu tekanan.</p>
  <h4>Poin bahasan</h4><p>1) Kebutuhan uap proses tunggal (misal 10–40 bar) pada pabrik petrokimia atau kertas. 2) Biaya modal dan kompleksitas kontrol terendah. 3) Suhu cerobong tinggi (150–190 degC) yang sering diakali dengan condensate preheater.</p>
  <h4>Definisi &amp; notasi</h4><p>SP = Single Pressure; T_g,out = suhu cerobong (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) periksa apakah tersedia pemanfaatan panas langsung untuk air proses dingin; (2) bandingkan biaya modal vs nilai bahan bakar terbuang; (3) pilih satu tekanan bila kebutuhan industri hanya satu header uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik pupuk membutuhkan uap 20 bar terus-menerus dari turbin gas kecil 30 MW; HRSG satu tekanan cukup ekonomis dan mudah dioperasikan. Latihan: sebutkan kerugian termodinamika terbesar pada HRSG satu tekanan. (Kunci: jarak suhu lebar antara kurva gas buang dan kurva air di area ekonomizer serta suhu cerobong tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan harga gas alam lokal atau tarif penjualan listrik. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9. Kelanjutan: HRSG dua tekanan pada Subbab 10B.</p>
  <h4>Kesalahan umum</h4><p>Memasang HRSG satu tekanan untuk pembangkit GTCC utilitas besar &gt;200 MW yang memprioritaskan efisiensi termal maksimal.</p>
  </details>
  <details>
  <summary><h3>B. HRSG Dua Tekanan (Dual-Pressure): Menurunkan Suhu Cerobong</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan tingkat tekanan rendah (LP ~5–8 bar) di belakang HP untuk menangkap sisa panas gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan diagram T–Q bertingkat dua dan menghitung penurunan suhu cerobong.</p>
  <h4>Poin bahasan</h4><p>1) Urutan modul dari arah gas panas: HP SH -&gt; HP Evap -&gt; HP Eco -&gt; LP SH -&gt; LP Evap -&gt; LP Eco. 2) Penurunan T_g,out dari ~175 degC menuju ~100–120 degC. 3) Penggunaan uap LP untuk deaerator dan tahap akhir turbin uap.</p>
  <h4>Definisi &amp; notasi</h4><p>P_HP = tekanan tinggi (bar); P_LP = tekanan rendah (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) selesaikan neraca HP dari titik pinch HP; (2) gunakan suhu gas keluar HP sebagai T_g,in untuk blok LP; (3) hitung m_s,LP dan T_g,out akhir dari pinch LP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan tingkat LP 6 bar (T_sat ~159 degC) memungkinkan HRSG memanen kembali panas gas buang antara 175 degC dan 105 degC menjadi tambahan daya turbin uap sekitar 10–15%. Latihan: apa dampak penambahan tekanan LP pada profil eksergi? (Kunci: garis air-uap mengikuti garis penurunan suhu gas jauh lebih rapat sehingga ireversibilitas perpindahan panas mengecil).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan turbin uap dual-admission dibahas pada buku turbin uap. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A. Kelanjutan: HRSG tiga tekanan reheat pada Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengira uap LP memiliki entalpi sama dengan HP sehingga dijumlahkan langsung saat menghitung kerja turbin.</p>
  </details>
  <details>
  <summary><h3>C. HRSG Tiga Tekanan dengan Reheat (Triple-Pressure Reheat)</h3></summary>
  <p><strong>Catatan:</strong> Standar emas pembangkit GTCC modern berkapasitas besar untuk efisiensi di atas 60%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan fisik bank pipa (coil arrangement) dari masukan gas panas hingga cerobong pada HRSG 3P-RH.</p>
  <h4>Poin bahasan</h4><p>1) Integrasi tiga tingkat tekanan: HP (~120–170 bar), IP (~25–35 bar), dan LP (~4–6 bar). 2) Penempatan bank reheater bersisian dengan HP superheater di zona gas terpanas. 3) Pencampuran uap cold reheat (keluar HP turbine) dengan uap superpanas IP.</p>
  <h4>Definisi &amp; notasi</h4><p>CRH = Cold Reheat; HRH = Hot Reheat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan urutan pipa: mulai dari sisi panas (HP SH &amp; RH -&gt; HP Evap -&gt; IP SH &amp; HP Eco -&gt; IP Evap -&gt; LP SH &amp; IP Eco -&gt; LP Evap -&gt; Condensate Preheater). Selalu letakkan suhu tertinggi berdekatan dengan gas terpanas untuk efisiensi eksergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: GTCC kelas H modern menggunakan HRSG 3P-RH untuk mengekstrak panas gas buang 630 degC hingga ~85–95 degC di cerobong. Latihan: mengapa uap keluar IP superheater sering digabung dengan cold reheat sebelum masuk reheater? (Kunci: kedua aliran memiliki tekanan yang setara dan suhu dekat sehingga memaksimalkan pemulihan panas tanpa kehilangan pencampuran besar).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan simulasi termodinamika 3P-RH lengkap secara manual. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10B. Kelanjutan: condensate preheater pada Subbab 10D.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan bank LP evaporator di zona gas terlalu panas yang merusak eksergi dan membuat biaya katup/pipa membengkak.</p>
  </details>
  <details>
  <summary><h3>D. Condensate Preheater dan Pengaturan Suhu Ujung Dingin HRSG</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suhu cerobong di bawah 100 degC sekaligus mencegah korosi asam dan air mengembun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema resirkulasi air di condensate preheater untuk mengontrol suhu masuk pipa.</p>
  <h4>Poin bahasan</h4><p>1) Peran condensate preheater memanaskan air kondensat dari ~35 degC ke ~60–110 degC. 2) Pencegahan titik embun air (~55 degC pada gas alam) dan asam (~120 degC pada HSD). 3) Penggunaan recirculation pump atau bypass valve untuk mengatur T_in.</p>
  <h4>Definisi &amp; notasi</h4><p>T_cp,in = suhu kondensat masuk preheater (degC); T_dew = suhu titik embun gas buang (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perlindungan ujung dingin: (1) jika berbahan bakar gas alam murni, jaga T_cp,in minimal ~55–60 degC; (2) jika beralih ke HSD/minyak, buka bypass atau naikkan T_cp,in di atas ~120 degC untuk mencegah korosi asam sulfat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembangkit dual-fuel gas/HSD memprogram katup 3-arah condensate preheater otomatis mengalihkan resirkulasi saat mendeteksi perintah perpindahan bahan bakar ke HSD. Latihan: apa akibat membiarkan air kondensat 35 degC langsung masuk ke tabung preheater gas buang lembab? (Kunci: uap air mengembun di permukaan luar pipa, memicu korosi eksternal dan penumpukan lumpur kotoran).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan keseimbangan kimia SO3 tidak diuraikan. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10C. Kelanjutan: perbandingan pemilihan konfigurasi pada Subbab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu air masuk condensate preheater terlalu tinggi saat gas bersih sehingga membuang potensi efisiensi ~1% tanpa alasan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Ekonomi dan Operasional Memilih 1P, 2P, atau 3P-RH</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan termodinamika HRSG dengan faktor kapasitas dan ukuran proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan rekomendasi konfigurasi HRSG untuk proyek peaker, kogenerasi industri, maupun baseload GTCC.</p>
  <h4>Poin bahasan</h4><p>1) Kompromi kenaikan efisiensi (dan penghematan gas) vs kenaikan CAPEX, luas lahan, dan waktu start-up. 2) Kompleksitas tiga drum, tiga set pompa umpan, dan instrumentasi pada 3P-RH. 3) Kecocokan peaker siklus cepat vs pembangkit baseload.</p>
  <h4>Definisi &amp; notasi</h4><p>CF = faktor kapasitas (fraksi/tahun); N_drum = jumlah steam drum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) untuk baseload (CF di atas 65%) dan kapasitas besar: pilih 3P-RH; (2) untuk kapasitas menengah atau dual-purpose: pertimbangkan 2P; (3) untuk peaker jam operasi singkat atau uap proses tunggal: pilih 1P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: GTCC baseload berkapasitas 500 MW beroperasi 7.000 jam/tahun akan balik modal cepat pada tambahan biaya HRSG 3P-RH karena penghematan bahan bakar gas jangka panjang sangat besar. Latihan: sebutkan alasan operasional mengapa HRSG 1P sering lebih disukai untuk pabrik kecil tanpa tim insinyur banyak. (Kunci: perawatan lebih sederhana, lebih sedikit katup/drum, dan start-up lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Analisis NPV dan LCOE proyek dibahas penuh pada Buku 35. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A–10D. Kelanjutan: perbandingan komprehensif drum boiler vs HRSG pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengadopsi HRSG 3P-RH secara otomatis untuk proyek turbin gas kecil di bawah 50 MW tanpa menguji kelayakan ekonominya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Drum Boiler Konvensional vs HRSG</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengontraskan perilaku termal, mekanis, dan operasional ketel berbahan bakar langsung dengan HRSG.</p>
  <details>
  <summary><h3>A. Perbandingan Mekanisme Perpindahan Panas dan Fluks Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengontraskan dominasi radiasi nyala api dengan konveksi paksa gas buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa dinding air boiler konvensional memakai pipa polos, sedangkan HRSG memakai pipa bersirip.</p>
  <h4>Poin bahasan</h4><p>1) Fluks panas radiasi puncak boiler konvensional (250–450 kW/m^2) vs fluks panas HRSG (20–60 kW/m^2). 2) Sensitivitas terhadap fouling dan abu. 3) Kebutuhan ruang permukaan total per MW uap.</p>
  <h4>Definisi &amp; notasi</h4><p>q_conv = fluks panas konveksi (kW/m^2); q_rad = fluks panas radiasi (kW/m^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) bandingkan suhu gas sumber panas; (2) periksa rasio luas permukaan per kapasitas uap; (3) tentukan kebutuhan pembersih jelaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada HRSG gas alam bersih tanpa api langsung, risiko DNB di evaporator sangat rendah sehingga pipa bersirip berdiameter kecil dapat digunakan secara aman. Latihan: sebutkan mengapa pipa polos tetap wajib di dinding ruang bakar boiler batubara. (Kunci: fluks radiasi tinggi dan potensi penempelan abu cair/slagging).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perpindahan panas radiasi gas tiga-atom CO2/H2O secara rinci. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3 dan Bab 10. Kelanjutan: perbandingan inventori air dan respons beban pada Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan margin fluks panas boiler batubara secara mentah pada desain evaporator HRSG.</p>
  </details>
  <details>
  <summary><h3>B. Inventori Air, Kecepatan Start-Up, dan Ketahanan Transien</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan inersia termal drum boiler konvensional vs HRSG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan keterbatasan waktu start-up dingin/panas pada kedua jenis generator uap.</p>
  <h4>Poin bahasan</h4><p>1) Pemanasan bertahap drum tebal untuk menekan tegangan termal (thermal stress). 2) Peran suhu gas buang turbin gas yang sudah tinggi sejak awal start pada HRSG. 3) Penggunaan fast-start attemperator dan bypass stack pada GTCC siklus cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>dt_start = waktu start-up (menit atau jam); dT_drum = beda suhu atas-bawah dinding drum (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian transien: (1) pantau selisih suhu logam atas-bawah drum agar tetap dalam batas OEM; (2) kendalikan laju kenaikan suhu jenuh (tipikal 1,5–3 K/menit untuk drum tebal); (3) gunakan pengurasan kondensat penuh sebelum membuka aliran uap utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: HRSG modern mampu start panas dalam 30–60 menit sejalan dengan ramp-up turbin gas, sedangkan PLTU batubara kapasitas besar memerlukan beberapa jam dari kondisi dingin. Latihan: mengapa bagian atas dan bawah drum uap dapat mengalami beda suhu saat start-up? (Kunci: uap lebih ringan terkumpul di atas sementara air dingin mengendap di bawah).</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan termal siklik (low-cycle fatigue) detail mengacu pada ASME Section I/VIII. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A. Kelanjutan: sistem kontrol dan proteksi pada Subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mempercepat laju pemanasan melampaui kurva OEM saat mengejar target sinkronisasi yang memicu keretakan nozzle drum.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Sistem Kendali Pembakaran vs Mengikuti Turbin Gas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan boiler mandiri dengan HRSG yang bersifat pasif terhadap sumber panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa output uap HRSG tanpa duct burner ditentukan oleh beban turbin gas.</p>
  <h4>Poin bahasan</h4><p>1) Pada boiler konvensional: bahan bakar dan udara diatur untuk menjaga tekanan header uap. 2) Pada HRSG: tekanan uap menggeser (sliding) atau diatur katup turbin uap mengikuti aliran gas buang turbin gas. 3) Respons beban ketika jaringan meminta tambahan MW cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>P_set = setpoint tekanan uap (bar); m_g,gt = laju gas buang turbin gas (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasi: (1) pada boiler mandiri, aktifkan kontrol koordinasi fuel-air ratio terhadap demand beban; (2) pada HRSG tanpa duct burner, atur beban melalui setpoint turbin gas; (3) gunakan steam bypass untuk menyerap lonjakan uap saat turbin uap trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat beban listrik GTCC turun 20%, operator mengurangi bukaan IGV/bahan bakar turbin gas, yang otomatis memangkas suhu dan debit gas masuk HRSG serta produksi uapnya. Latihan: bagaimana cara mempertahankan produksi uap HRSG konstan saat beban turbin gas turun pada pabrik kogenerasi? (Kunci: menyalakan duct burner/supplementary firing).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma kontrol DCS tidak diuraikan. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11B. Kelanjutan: perbandingan kebutuhan kualitas air dan blowdown pada Subbab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator HRSG dapat menaikkan tekanan uap sekehendak hati seperti menyetel laju bahan bakar pada boiler konvensional.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Kebutuhan Pengolahan Air, Blowdown, dan Sootblowing</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti konsekuensi tidak adanya abu padat di HRSG berbahan bakar gas alam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan beban pemeliharaan sootblowing dan kimia air antara boiler batubara vs HRSG gas alam.</p>
  <h4>Poin bahasan</h4><p>1) HRSG gas alam bersih hampir bebas sootblowing rutin (kecuali pembersihan sirip periodik). 2) Sensitivitas kimia air pada HRSG tekanan tinggi tetap ketat karena risiko korosi aliran (FAC — Flow Accelerated Corrosion). 3) Peran pengelolaan pH dan oksigen pada evaporator LP/IP HRSG.</p>
  <h4>Definisi &amp; notasi</h4><p>FAC = Flow Accelerated Corrosion; pH = ukuran keasaman air umpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan FAC: (1) jaga pH air umpan HRSG dalam kisaran 9,2–9,6 (tergantung sistem AVT); (2) hindari operasi oksigen ultra-rendah tanpa kontrol pH; (3) inspeksi ketebalan dinding pipa tikungan economizer LP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Banyak kegagalan dini pada HRSG modern justru terjadi bukan di bagian HP terpanas, melainkan di tikungan economizer/evaporator LP akibat FAC pada suhu ~130–180 degC. Latihan: mengapa sootblowing harian jarang diperlukan pada HRSG gas alam murni? (Kunci: pembakaran gas alam tidak menghasilkan abu terbang maupun jelaga tebal seperti batubara/MFO).</p>
  <h4>Batas Cakupan</h4><p>Kimia air detail ketel drum dibahas pada Bab 15–16. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11C. Kelanjutan: matriks perbandingan lengkap pada Subbab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan inspeksi ketebalan ultrasonik pada pipa LP HRSG karena menganggap tekanan rendah selalu bebas risiko kerusakan.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Ringkas Pemilihan Arsitektur Generator Uap</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kriteria perbandingan drum boiler konvensional vs HRSG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kecocokan sistem boiler mandiri vs GTCC+HRSG untuk proyek pembangkit baru.</p>
  <h4>Poin bahasan</h4><p>1) Perbandingan efisiensi bersih, ketersediaan bahan bakar, jejak lahan, dan fleksibilitas operasi. 2) Implikasi emisi karbon per MWh listrik. 3) Panduan rujukan cepat ke bab lanjutan (Bab 12–20).</p>
  <h4>Definisi &amp; notasi</h4><p>HR = Heat Rate bersih (kJ/kWh); EF = faktor emisi (kg CO2/kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penilaian: (1) verifikasi pasokan bahan bakar jangka panjang (gas vs batubara vs biomassa); (2) bandingkan heat rate dan biaya modal; (3) periksa kesiapan infrastruktur jaringan dan beban puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pembangkit baseload dengan akses pipa gas alam andal, GTCC+HRSG 3P-RH memberikan efisiensi termal ~60% dan emisi CO2 per kWh sekitar separuh PLTU batubara subkritis. Latihan: sebutkan satu keunggulan utama boiler batubara/biomassa dibanding HRSG gas alam dalam ketahanan pasokan lokal. (Kunci: dapat memanfaatkan bahan bakar padat lokal tanpa ketergantungan pada jaringan pipa gas).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung keekonomian LCOE proyek secara penuh (milik Buku 35). Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A–11D. Kelanjutan: pembakaran dan kontrol rasio udara-bahan bakar pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi HRSG semata dengan efisiensi boiler mandiri tanpa menyertakan efisiensi siklus gabungan keseluruhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Burner dan Pengaturan Rasio Udara–Bahan Bakar Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan pembakaran di ruang bakar dari sisi operasional untuk menjaga efisiensi dan keselamatan.</p>
  <details>
  <summary><h3>A. Jenis Burner Gas, Minyak, dan Batubara Serbuk (Pulverized Coal)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali arsitektur dasar burner sesuai fasa bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kebutuhan atomisasi pada burner minyak, pencampuran turbulen pada burner gas, dan transportasi udara primer pada burner batubara.</p>
  <h4>Poin bahasan</h4><p>1) Burner gas: ring/spud gas dengan pengatur swirl udara sekunder. 2) Burner minyak (HSD/MFO): atomisasi uap/udara/mekanis dan pemanasan awal MFO. 3) Burner batubara serbuk (PC): udara primer pembawa debu dan udara sekunder/tersier pembentuk nyala.</p>
  <h4>Definisi &amp; notasi</h4><p>R_turndown = rasio beban maksimum terhadap minimum burner yang stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi nyala: (1) periksa rasio turndown burner terhadap beban minimum pabrik; (2) jaga viskositas MFO dengan pemanas agar pengabutan halus; (3) pastikan kehalusan gilingan batubara (pulverizer) merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Burner minyak MFO yang kurang dipanaskan menghasilkan tetesan kasar yang tidak terbakar sempurna, menimbulkan asap hitam tebal dan jelaga cepat di pipa konveksi. Latihan: apa fungsi swirl vane (baling-baling pengarah) di mulut burner gas? (Kunci: menciptakan pusaran resirkulasi untuk menstabilkan nyala api dan mempercepat pencampuran udara-bahan bakar).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan stoikiometri, temperatur nyala adiabatik, dan reaksi kinetik pembakaran rinci dirujuk ke Buku 69. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11. Kelanjutan: konsep excess air operasional pada Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan burner minyak berat dengan suhu terlalu rendah sehingga terjadi pembakaran tak sempurna dan coking pada nozzle.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan Excess Air (Udara Berlebih) dan Pengukuran O2 Cerobong</h3></summary>
  <p><strong>Catatan:</strong> Mencari titik operasi emas antara rugi gas buang kering dan rugi bahan bakar tak terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva efisiensi terhadap kadar O2 gas buang dan menentukan target excess air operasional.</p>
  <h4>Poin bahasan</h4><p>1) Excess air terlalu rendah memicu CO tinggi, jelaga, dan risiko ledakan bahan bakar tak terbakar. 2) Excess air terlalu tinggi membuang panas lewat gas nitrogen/oksigen berlebih ke cerobong. 3) Hubungan praktis kadar O2 kering terhadap % excess air.</p>
  <h4>Definisi &amp; notasi</h4><p>EA = excess air (%); O2_k = persentase oksigen gas buang kering (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan praktis: EA ≈ [O2_k / (21 - O2_k)] x 100% (valid untuk gas buang dengan CO sangat kecil). Target tipikal: gas alam ~2–3% O2 (~10–15% EA); minyak bakar ~3–4% O2 (~15–25% EA); batubara serbuk ~3,5–5% O2 (~20–30% EA). Prosedur tuning: (1) ukur O2 dan CO serentak; (2) turunkan udara bertahap hingga CO mulai naik (~100–200 ppm); (3) beri margin aman +0,5% O2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan oksigen kering di cerobong sebesar O2_k = 3,5% menghasilkan perkiraan excess air EA ≈ [3,5 / (21 - 3,5)] x 100% = 20,0%. Jika O2_k naik ke 6,0%, EA melompat menjadi 40,0% dan menggerus efisiensi. Latihan: hitung perkiraan EA jika O2_k = 2,5% pada ketel gas alam. (Kunci: 13,5%).</p>
  <h4>Batas Cakupan</h4><p>Rumus pasti stoikiometri per komposisi bahan bakar lengkap dihitung di Buku 69. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A. Kelanjutan: low-NOx burner dan staged combustion pada Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengejar angka O2 nol persen tanpa alat ukur CO aktif sehingga ruang bakar menghasilkan asap berbahaya dan risiko ledakan.</p>
  </details>
  <details>
  <summary><h3>C. Low-NOx Burner dan Pembakaran Bertahap (Overfire Air)</h3></summary>
  <p><strong>Catatan:</strong> Menekan pembentukan oksida nitrogen (NOx) langsung dari desain ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip pembakaran bertahap (staged combustion) dalam menurunkan puncak suhu nyala.</p>
  <h4>Poin bahasan</h4><p>1) Pembentukan NOx termal meningkat tajam di atas ~1.300 degC. 2) Zona awal kaya bahan bakar (fuel-rich, miskin O2) diikuti injeksi Overfire Air (OFA) untuk pembakaran tuntas. 3) Kompromi terhadap potensi korosi sisi air atau CO/karbon tak terbakar di abu (UBC).</p>
  <h4>Definisi &amp; notasi</h4><p>OFA = Overfire Air; UBC = Unburned Carbon in ash (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi LNB: (1) pantau penurunan emisi NOx terhadap ambang baku mutu lingkungan; (2) periksa agar CO cerobong tidak melonjak melampaui batas; (3) periksa kadar karbon sisa di abu terbang pada boiler batubara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasangan Overfire Air membagi sekitar 15–25% udara pembakaran ke atas zona burner utama, menurunkan NOx hingga 30–50% namun menuntut pemantauan oksigen lokal agar dinding waterwall tidak terkena korosi sulfida. Latihan: mengapa nyala api Low-NOx burner umumnya tampak lebih panjang? (Kunci: pencampuran udara diperlambat sengaja untuk menurunkan suhu puncak nyala).</p>
  <h4>Batas Cakupan</h4><p>Detail kinetika Zeldovich tidak diturunkan di sini (Buku 69). Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B. Kelanjutan: kontrol cross-limiting dan oksigen trim pada Subbab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menutup udara sekunder berlebihan untuk menekan NOx hingga merusak dinding waterwall akibat atmosfer reduktif.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Kontrol Rasio Cross-Limiting dan O2 Trim</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kondisi bahan bakar mendahului udara saat beban ketel berubah cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan logika lead-lag (cross-limiting) pada kenaikan dan penurunan beban.</p>
  <h4>Poin bahasan</h4><p>1) Saat beban naik: udara naik lebih dulu, bahan bakar menyusul (air leads fuel). 2) Saat beban turun: bahan bakar turun lebih dulu, udara menyusul (fuel leads air). 3) Fungsi O2 trim otomatis untuk mengkompensasi perubahan suhu udara ambien atau nilai kalor gas.</p>
  <h4>Definisi &amp; notasi</h4><p>SP_O2 = setpoint oksigen gas buang (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian logika: (1) uji sinyal naik beban simulasi dan pastikan damper udara terbuka sebelum katup gas naik; (2) pastikan batas otoritas O2 trim dibatasi (±5–10% aliran udara) agar kegagalan sensor O2 tidak mematikan api.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika terjadi gangguan transien sinyal sensor O2 yang terbaca salah 0%, pembatasan authority ±5% mencegah damper udara terbuka penuh secara membabi buta. Latihan: mengapa pada penurunan beban mendadak katup bahan bakar wajib menutup lebih dulu dibanding kipas udara? (Kunci: agar sisa bahan bakar selalu punya cukup oksigen untuk terbakar habis tanpa ledakan di lintasan belakang).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci pemrograman PLC atau diagram blok DCS vendor tertentu. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B–12C. Kelanjutan: burner management system (BMS) pada Subbab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor O2 di belakang air preheater regeneratif yang bocor sebagai acuan kontrol O2 trim ruang bakar.</p>
  </details>
  <details>
  <summary><h3>E. Burner Management System (BMS), Purge, dan Flame Scanner</h3></summary>
  <p><strong>Catatan:</strong> Menjamin urutan penyalaan dan pemadaman burner aman dari bahaya ledakan ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan wajibnya prosedur purging sebelum penyalaan (light-off).</p>
  <h4>Poin bahasan</h4><p>1) Standar keselamatan NFPA 85 untuk sistem pembakaran pembangkit. 2) Persyaratan pra-purge minimum (umumnya minimal 25–30% aliran udara beban penuh selama waktu pergantian volume ruang bakar minimal 5 menit). 3) Deteksi nyala api (UV/IR flame scanner) dan pemutusan cepat bahan bakar (MFT — Master Fuel Trip).</p>
  <h4>Definisi &amp; notasi</h4><p>MFT = Master Fuel Trip; BMS = Burner Management System.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyalaan aman: (1) verifikasi katup bahan bakar tertutup rapat; (2) lakukan purge penuh hingga seluruh gas mudah terbakar tersapu keluar cerobong; (3) nyalakan igniter lalu burner secara bertahap sambil diawasi flame scanner; (4) jika api padam, jalankan MFT otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seluruh burner mendadak padam (loss of flame) tanpa MFT cepat, gas alam terus mengisi ruang bakar panas dan memicu ledakan dahsyat ketika menyentuh dinding panas kembali. Latihan: sebutkan mengapa katup pemutus ganda (double block and bleed) digunakan pada jalur gas burner. (Kunci: menjamin tidak ada gas bocor merembes ke ruang bakar saat boiler standby).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain kelistrikan SIL-2/SIL-3 BMS dibahas di bidang Instrumentasi/Kelistrikan. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A–12D. Kelanjutan: pengukuran efisiensi langsung ketel pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memintas (bypass) sinyal flame scanner atau mempersingkat waktu purge untuk mempercepat proses restart ketel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Efisiensi Ketel Metode Langsung (Input–Output)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pengukuran efisiensi paling intuitif melalui perbandingan keluaran energi uap terhadap masukan bahan bakar.</p>
  <details>
  <summary><h3>A. Formulasi Efisiensi Langsung Berbasis HHV dan LHV</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio panas yang terserap air-uap terhadap energi kimia bahan bakar yang masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi ketel metode langsung menggunakan nilai kalor atas (HHV) maupun bawah (LHV) serta membedakan keduanya.</p>
  <h4>Poin bahasan</h4><p>1) Rumus eta_dir = [m_s x (h_s - h_fw)] / [m_f x HHV] x 100%. 2) Mengapa efisiensi berbasis LHV selalu tampak lebih tinggi dari HHV (perbedaan panas laten penguapan air hasil pembakaran). 3) Konvensi Amerika/ASME PTC 4 (umumnya HHV) vs Eropa (umumnya LHV).</p>
  <h4>Definisi &amp; notasi</h4><p>eta_dir = efisiensi langsung (%); m_s = laju uap (kg/s); m_f = laju bahan bakar (kg/s); HHV = nilai kalor atas (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_dir = [m_s x (h_s - h_fw)] / (m_f x HHV) x 100%. Prosedur: (1) pastikan sistem pada kondisi tunak (steady-state); (2) catat rata-rata aliran dan suhu uap, air umpan, serta bahan bakar selama minimal 1–4 jam; (3) cantumkan basis HHV atau LHV secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel menghasilkan m_s = 12,5 kg/s uap (h_s = 3.280 kJ/kg) dari air umpan h_fw = 460 kJ/kg dengan laju minyak bakar m_f = 1,05 kg/s (HHV = 42.500 kJ/kg). Didapat Q_out = 35.250 kW, Q_in = 44.625 kW, sehingga eta_dir = 78,99% (basis HHV). Latihan: hitung efisiensi bila laju bahan bakar turun menjadi 0,98 kg/s untuk output uap sama. (Kunci: 84,63%).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kredit panas dari daya kipas atau pemanas luar. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12. Kelanjutan: sumber ketidakpastian pengukuran pada Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan garansi efisiensi vendor berbasis LHV (~90%) dengan hasil uji berbasis HHV (~81%) tanpa konversi basis.</p>
  </details>
  <details>
  <summary><h3>B. Instrumentasi Pengukuran dan Ketidakpastian Metode Langsung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa metode langsung rentan eror besar pada ketel berbahan bakar padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber eror pengukuran terbesar pada m_f, m_s, dan HHV.</p>
  <h4>Poin bahasan</h4><p>1) Pengukuran laju bahan bakar gas/minyak cukup akurat (Coriolis/orifice), tetapi penimbangan batubara/biomassa basah kurang akurat. 2) Variasi kadar air dan nilai kalor batubara secara real-time. 3) Eror meter aliran uap bila kondisi tekanan/suhu menyimpang dari kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>u_eta = ketidakpastian efisiensi gabungan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian kualitas data: (1) koreksi pembacaan meter aliran uap terhadap densitas aktual (P, T); (2) ambil sampel bahan bakar komposit di sepanjang waktu uji; (3) hindari pengujian saat ada perubahan level drum drastis atau sootblowing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan pembacaan 2% pada aliran uap dan 2% pada HHV batubara dapat menggeser nilai efisiensi metode langsung sebesar ±3 poin persen, jauh melampaui toleransi garansi kontrak. Latihan: sebutkan mengapa metode langsung tidak memberikan informasi mengenai bagian mana yang boros panas. (Kunci: karena hanya membandingkan input dan output makro tanpa merinci besaran masing-masing rugi).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan propagasi ketidakpastian ASME PTC 19.1 lengkap di luar lingkup bab ini. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A. Kelanjutan: koreksi energi blowdown dan kondisi tunak pada Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kalor desain spesifikasi kontrak selama uji aktual tanpa uji laboratorium sampel bahan bakar.</p>
  </details>
  <details>
  <summary><h3>C. Peran Blowdown dan Air Semprot dalam Neraca Metode Langsung</h3></summary>
  <p><strong>Catatan:</strong> Menjamin seluruh aliran keluar dan masuk batas sistem terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku energi blowdown pada pembilang efisiensi langsung saat laju blowdown signifikan.</p>
  <h4>Poin bahasan</h4><p>1) Aliran keluar bukan hanya uap utama, melainkan juga air jenuh blowdown (h_bd = h_f pada P_drum). 2) Perlakuan aliran air semprot attemperator jika diambil dari luar batas air umpan utama. 3) Menjaga level drum tetap sama di awal dan akhir pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>m_bd = laju aliran blowdown (kg/s); h_bd = entalpi air jenuh drum (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan dikoreksi: Q_out = m_s x (h_s - h_fw) + m_bd x (h_bd - h_fw) (ketika menghitung energi terserap fluida kerja, meski blowdown sebenarnya adalah kerugian panas sistem). Untuk efisiensi berguna bersih ke pengguna uap, tetap hanya hitung energi uap utama m_s. Prosedur: catat bukaan katup blowdown dan idealnya tutup blowdown intermiten selama pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika m_bd = 0,25 kg/s dengan h_bd = 1.087 kJ/kg dan h_fw = 460 kJ/kg, panas terbuang lewat blowdown adalah 0,25 x 627 = 156,75 kW (~0,44% dari Q_out 35,25 MW). Latihan: mengapa blowdown intermiten dilarang dibuka saat pengujian efisiensi? (Kunci: mengacaukan neraca massa dan level drum secara tiba-tiba).</p>
  <h4>Batas Cakupan</h4><p>Neraca TDS blowdown dibahas rinci pada Bab 16. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13B. Kelanjutan: perbandingan dengan metode tidak langsung pada Subbab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan panas terbuang blowdown sebagai output berguna ketika menilai efisiensi penyampaian uap ke turbin.</p>
  </details>
  <details>
  <summary><h3>D. Pengolahan Data Log Operasi untuk Pelacakan Efisiensi Harian</h3></summary>
  <p><strong>Catatan:</strong> Membangun tren pemantauan kinerja ketel di ruang kontrol (DCS/historian).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penurunan efisiensi akibat beban rendah dari penurunan akibat fouling permukaan pipa.</p>
  <h4>Poin bahasan</h4><p>1) Menyaring data transien saat start-up atau load ramping. 2) Membandingkan efisiensi aktual terhadap kurva referensi beban desain (benchmark curve). 3) Memadukan tren efisiensi langsung dengan pemantauan T_stack dan O2.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_ref = efisiensi acuan pada beban tertentu (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tren harian: (1) rata-ratakan data per jam dalam kondisi beban stabil; (2) plot eta_dir terhadap % beban; (3) picu pemeriksaan lebih mendalam jika selisih terhadap kurva acuan melebihi 1,5–2,0 poin persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tren efisiensi langsung yang merosot perlahan dari 84% ke 81% selama dua bulan pada beban sama sambil dibarengi kenaikan T_stack 25 K menjadi bukti kuat perlunya pembersihan jelaga atau perbaikan segel APH. Latihan: mengapa efisiensi ketel cenderung sedikit turun pada beban sangat rendah (25%)? (Kunci: rugi radiasi permukaan tetap konstan dalam kW sehingga porsinya terhadap Q_in membesar).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma machine learning deteksi anomali berada di bidang Ilmu Komputer. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C. Kelanjutan: penutup Bab 13 pada Subbab 13E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi harian hari ini (beban 45%) langsung dengan minggu lalu (beban 90%) tanpa normalisasi kurva beban.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Metode Langsung vs Metode Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Memberikan aturan keputusan pemilihan metode uji kinerja di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode efisiensi yang sesuai untuk audit cepat ketel gas kecil vs uji terima PLTU skala besar.</p>
  <h4>Poin bahasan</h4><p>1) Metode langsung ideal untuk ketel gas/solar bersih dengan meter aliran terkalibrasi. 2) Metode tidak langsung (heat loss) jauh lebih presisi untuk batubara/biomassa dan diagnosis penyebab kerugian. 3) Rekomendasi menjalankan keduanya bersama bila instrumen lengkap untuk uji silang.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_eta = selisih antara efisiensi langsung dan tidak langsung (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) periksa keakuratan pengukuran m_f; (2) jika eror m_f diperkirakan di atas 1,5%, prioritaskan metode tidak langsung (Bab 14); (3) selisih uji silang kedua metode menjadi indikator kualitas instrumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk uji serah terima (performance test) PLTU batubara 300 MW, kode ASME PTC 4 mengandalkan metode kehilangan panas (heat loss) karena jauh lebih akurat daripada menimbang ribuan ton batubara per jam. Latihan: sebutkan syarat utama agar metode langsung cukup dapat diandalkan pada ketel minyak/gas pabrik. (Kunci: meter aliran bahan bakar dan uap terkalibrasi serta nilai kalor bahan bakar stabil).</p>
  <h4>Batas Cakupan</h4><p>Rincian rumus kerugian tidak langsung diuraikan di Bab 14. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A–13D. Kelanjutan: efisiensi tidak langsung (metode rugi-rugi) pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan metode langsung sebagai satu-satunya acuan kontrak pada ketel biomassa berkadar air fluktuatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Efisiensi Ketel Metode Tidak Langsung (Rugi-Rugi Gas Buang)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode rugi-rugi panas (heat loss method) yang akurat untuk diagnosis akar pemborosan energi.</p>
  <details>
  <summary><h3>A. Kerangka Umum Metode Tidak Langsung (eta = 100% - Total Rugi)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi secara presisi dengan mengukur kerugian-kerugian kecil dibandingkan energi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan propagasi eror metode tidak langsung dibanding metode langsung.</p>
  <h4>Poin bahasan</h4><p>1) Pengukuran rugi total (~10–20%) dengan eror 5% hanya menghasilkan eror efisiensi ~0,5–1,0 poin persen. 2) Daftar komponen kerugian utama: gas buang kering (L_dfg), penguapan air (L_h2o + L_h), tak terbakar (L_co + L_ubc), serta radiasi/konveksi casing (L_rad). 3) Kemampuan langsung menunjuk pos kerugian terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>L_total = jumlah seluruh persentase kerugian panas (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>eta_ind = 100% - (L_dfg + L_h2o + L_h + L_co + L_ubc + L_rad + L_unacc). Prosedur: (1) kumpulkan data suhu cerobong, suhu ambien, O2, dan CO; (2) ambil analisis proksimat/ultimat bahan bakar; (3) hitung tiap pos rugi satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila ketel memiliki rugi terhitung L_dfg = 6,01%, L_h = 4,5%, L_h2o = 0,4%, L_co = 0,2%, L_rad = 0,8%, dan L_unacc = 0,5%, maka total rugi 12,41% dan efisiensi tidak langsung eta_ind = 87,59%. Latihan: mengapa metode tidak langsung lebih kebal terhadap ketidakpastian kecil aliran bahan bakar? (Kunci: karena efisiensi dihitung dari sisa 100% dikurangi rugi yang relatif kecil).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail stoikiometri pembakaran kimia untuk m_dfg berada di Buku 69. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13. Kelanjutan: perhitungan rugi gas buang kering pada Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan salah satu pos kerugian besar seperti hidrogen dalam gas alam sehingga efisiensi tampak di atas 95% (HHV).</p>
  </details>
  <details>
  <summary><h3>B. Rugi Panas Gas Buang Kering (Dry Flue Gas Loss, L_dfg)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pos kerugian panas terbesar yang paling mudah dioptimasi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung L_dfg dari massa gas buang kering, kalor jenis, beda suhu cerobong–ambien, dan HHV.</p>
  <h4>Poin bahasan</h4><p>1) Rumus L_dfg = [m_dfg x c_p,dfg x (T_stack - T_amb) / HHV] x 100%. 2) Dua pengungkit utama operator: menurunkan T_stack (pembersihan/economizer/APH) dan menurunkan excess air (memperkecil m_dfg). 3) Efek kenaikan suhu lingkungan siang hari terhadap pembacaan T_stack.</p>
  <h4>Definisi &amp; notasi</h4><p>m_dfg = kg gas buang kering per kg bahan bakar; c_p,dfg = kalor jenis rata-rata gas (~1,04 kJ/kg.K); T_stack = suhu cerobong (degC); T_amb = suhu udara masuk (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_dfg = [m_dfg x c_p,dfg x (T_stack - T_amb) / HHV] x 100%. Prosedur: (1) pastikan T_stack diukur setelah alat pemulihan panas terakhir; (2) ukur T_amb pada masukan kipas FD; (3) uji dampak penurunan T_stack terhadap L_dfg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan m_dfg = 18,2 kg/kg fuel, c_p,dfg = 1,04 kJ/kg.K, HHV = 42.500 kJ/kg, T_amb = 30 degC, dan T_stack = 165 degC, diperoleh L_dfg = [18,2 x 1,04 x 135 / 42.500] x 100% = 6,01%. Jika APH menurunkan T_stack menjadi 125 degC, L_dfg turun menjadi 4,23% (hemat 1,78 poin persen). Latihan: hitung L_dfg jika T_stack naik ke 200 degC akibat fouling (Kunci: 7,57%).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran langsung laju CO2/O2 terkalibrasi diperlukan untuk akurasi tinggi m_dfg. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14A. Kelanjutan: rugi panas akibat kelembaban dan hidrogen pada Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau nilai T_stack tanpa mengukur O2 cerobong (rugi L_dfg bisa tinggi meski T_stack rendah jika udara berlebih sangat besar).</p>
  </details>
  <details>
  <summary><h3>C. Rugi Panas Akibat Kadar Air Bahan Bakar dan Pembakaran Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bahan bakar basah (biomassa) dan gas alam kaya hidrogen memiliki rugi laten tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kerugian energi akibat penguapan air dari bahan bakar dan reaksi H2 + 1/2 O2 -&gt; H2O.</p>
  <h4>Poin bahasan</h4><p>1) Penguapan air dalam bahan bakar (M) hingga menjadi uap di suhu cerobong. 2) Pembentukan 9 kg uap air per 1 kg hidrogen (H) yang terbakar. 3) Alasan rugi H2 pada gas alam (~9–11% basis HHV) sulit dihilangkan tanpa boiler kondensasi.</p>
  <h4>Definisi &amp; notasi</h4><p>M = fraksi massa air dalam bahan bakar (kg/kg); H = fraksi massa hidrogen (kg/kg); h_lv = panas laten penguapan (~2.442 kJ/kg pada 25 degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_h2o = M x [h_lv + c_p,v x (T_stack - T_amb)] / HHV x 100%. L_h = (9 x H) x [h_lv + c_p,v x (T_stack - T_amb)] / HHV x 100%. Prosedur: (1) periksa kadar air as-received pada biomassa/batubara; (2) periksa perbedaan ini sebagai penyebab efisiensi HHV gas alam terlihat lebih rendah dari LHV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gas alam mengandung sekitar 23–24% hidrogen sehingga membentuk lebih dari 2 kg uap air per kg gas, menimbulkan kerugian laten ~10% pada basis HHV jika gas buang tidak dikondensasikan. Latihan: mengapa pengeringan biomassa (cangkang/woodchip) di udara terbuka sebelum dibakar langsung menaikkan efisiensi ketel? (Kunci: menurunkan nilai M sehingga panas bahan bakar tidak habis menguapkan air di ruang bakar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kondensasi uap cerobong (condensing boiler). Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14B. Kelanjutan: rugi pembakaran tidak sempurna pada Subbab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator karena efisiensi HHV ketel gas alam 83% padahal rugi laten hidrogen bersifat fisik tak terhindarkan di atas titik embun.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Pembakaran Tidak Sempurna (CO Cerobong dan Karbon dalam Abu)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur energi kimia yang lepas sia-sia akibat pencampuran udara buruk atau kurang oksigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerugian CO gas buang (semua bahan bakar) dan unburned carbon (bahan bakar padat).</p>
  <h4>Poin bahasan</h4><p>1) Oksidasi karbon hanya sampai CO melepas ~10.100 kJ/kg C, jauh di bawah CO2 (~32.800 kJ/kg C). 2) Kehilangan abu terbang/dasar (LOI — Loss on Ignition) pada batubara dan biomassa. 3) Pemeriksaan warna api dan kebersihan cerobong.</p>
  <h4>Definisi &amp; notasi</h4><p>LOI = Loss on Ignition (%); CO_ppm = konsentrasi karbon monoksida cerobong (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pantau CO terus-menerus dan jaga di bawah 100–200 ppm; (2) pada batubara, uji sampel fly ash dan bottom ash untuk LOI (target tipikal di bawah 3–5%); (3) periksa kehalusan pulverizer dan distribusi udara burner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap kenaikan 1% karbon tak terbakar di abu pada batubara berkadar abu 15% bisa membuang sekitar 0,2–0,3% total panas bahan bakar. Latihan: sebutkan penyebab umum lonjakan CO tinggi padahal kadar O2 cerobong terukur tinggi (&gt;5%). (Kunci: pencampuran udara-bahan bakar buruk di burner atau kebocoran udara liar masuk setelah ruang bakar).</p>
  <h4>Batas Cakupan</h4><p>Rumus detail komposisi karbon gas kering mengacu pada ASME PTC 4 dan Buku 69. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14C. Kelanjutan: rugi radiasi dan blowdown pada Subbab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan udara berlebih total tanpa mengecek apakah terjadi kerusakan baffle atau nozzle burner yang menyebabkan CO lokal.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Radiasi/Konveksi Casing dan Rugi Panas Blowdown</h3></summary>
  <p><strong>Catatan:</strong> Menutup sisa komponen kerugian dalam neraca metode tidak langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rugi radiasi casing dari grafik ABMA dan membandingkannya dengan rugi blowdown.</p>
  <h4>Poin bahasan</h4><p>1) Rugi radiasi/konveksi casing hampir konstan dalam kW sehingga persentasenya naik pada beban parsial. 2) Pengukuran suhu permukaan isolasi dengan kamera termal (thermography) untuk menemukan hot spot. 3) Perhitungan kerugian blowdown berdasarkan persentase laju blowdown.</p>
  <h4>Definisi &amp; notasi</h4><p>L_rad = rugi radiasi &amp; konveksi casing (%); T_surf = suhu permukaan luar casing (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi radiasi ketel skala utilitas modern pada beban penuh umumnya ~0,3–1,0%, sedangkan ketel kecil bisa mencapai ~1,5–2,5%. Prosedur: (1) inspeksi isolasi menggunakan termografi IR (perbaiki titik di atas 60–70 degC); (2) manfaatkan flash steam blowdown ke deaerator untuk memulihkan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban 100%, rugi radiasi casing 1,0% setara 0,4 MW pada ketel 40 MW; saat ketel turun beban menjadi 25% (10 MW), rugi radiasi 0,4 MW yang sama melonjak menjadi 4,0%. Latihan: bagaimana cara memanfaatkan kembali energi panas air blowdown kontinu? (Kunci: mengalirkan ke flash tank untuk menghasilkan uap tekanan rendah ke deaerator dan heat exchanger pemanas air make-up).</p>
  <h4>Batas Cakupan</h4><p>Standar grafik ABMA tidak direproduksi sebagai gambar penuh. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14D. Kelanjutan: studi kasus audit rugi-rugi lengkap pada Subbab 14F.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan isolasi pipa uap dan pintu inspeksi boiler rusak atau terbuka tanpa memperhitungkan kerugian energi terus-menerus.</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus Rekapitulasi Audit Panas (Sankey Balance Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan akhir neraca panas ketel lengkap beserta prioritas perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan aksi perbaikan efisiensi berdasarkan potensi poin persen penghematan dan kemudahan biaya.</p>
  <h4>Poin bahasan</h4><p>1) Tabulasi seluruh komponen kerugian (L_dfg, L_h, L_h2o, L_co, L_ubc, L_rad). 2) Penentuan perbaikan tanpa modal (tuning O2/sootblowing) vs perbaikan investasi (economizer/APH/isolasi). 3) Estimasi penghematan bahan bakar tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>S_fuel = penghematan bahan bakar tahunan (USD/tahun atau ton/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kurangi total rugi dari 100% untuk mendapat eta_ind; (2) bandingkan tiap pos terhadap tolok ukur desain; (3) dahulukan proyek perbaikan pada pos L_dfg (O2 trim dan T_stack) sebelum investasi besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit menunjukkan L_dfg = 6,01% akibat O2 tinggi (5,5%) dan T_stack tinggi (165 degC). Tuning burner dan perbaikan pembersihan APH menurunkan L_dfg ke 4,23%, menghemat 1,78 poin persen efisiensi tanpa penggantian ketel. Latihan: sebutkan dua perbaikan tanpa investasi besar (no/low cost) yang dapat langsung menaikkan efisiensi ketel. (Kunci: menurunkan excess air berlebih ke titik aman dan memperbaiki isolasi casing yang terlepas).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ROI finansial rinci proyek retrofit. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14A–14E. Kelanjutan: pengolahan air umpan ketel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan penggantian burner mahal padahal kerugian utama berasal dari T_stack tinggi akibat pipa kotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengolahan Air Umpan, Oksigen Terlarut, dan Pencegahan Kerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjaga umur panjang pipa ruang uap melalui kontrol kimia air umpan yang ketat.</p>
  <details>
  <summary><h3>A. Dampak Kerak (Scaling) terhadap Suhu Logam dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya endapan mineral kalsium/magnesium/silika pada sisi air pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan bagaimana kerak tipis bertindak sebagai isolator termal dan memicu overheating lokal.</p>
  <h4>Poin bahasan</h4><p>1) Senyawa pembentuk kerak: CaCO3, CaSO4, Mg(OH)2, dan silika (SiO2). 2) Konduktivitas termal kerak sangat rendah (~0,5–2 W/m.K dibanding baja ~45 W/m.K). 3) Penurunan efisiensi termal dan risiko pipa menggelembung/pecah (blistering/rupture).</p>
  <h4>Definisi &amp; notasi</h4><p>k_scale = konduktivitas termal kerak (W/m.K); t_scale = tebal kerak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan suhu dinding akibat kerak: dT_scale = q&#x27;&#x27; x (t_scale / k_scale). Prosedur pencegahan: (1) pastikan kesadahan total (hardness) air umpan mendekati nol (&lt;0,1–0,5 ppm CaCO3 sesuai tekanan); (2) jaga rasio alkalinitas dan pH; (3) inspeksi deposit saat shutdown tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kerak setebal 1,0 mm dengan k = 1,0 W/m.K pada fluks panas q&#x27;&#x27; = 150 kW/m^2 menyebabkan lonjakan suhu logam dinding pipa sebesar dT_scale = 150.000 x (0,001 / 1,0) = 150 K! Ini sudah cukup melemahkan baja karbon hingga pecah. Latihan: hitung dT_scale bila ketebalan kerak dijaga hanya 0,1 mm (Kunci: 15 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi produk kimia proprietary vendor. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14. Kelanjutan: pemurnian air make-up pada Subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap air PDAM atau air sumur jernih sudah cukup aman langsung dimasukkan ke ketel tanpa pelunakan atau demineralisasi.</p>
  </details>
  <details>
  <summary><h3>B. Pengolahan Eksternal: Softener, RO, dan Demineralizer</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknologi pemurnian air baku sesuai tekanan operasi ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan softener ion-exchange cukup dan kapan wajib memakai RO atau mixed-bed demineralizer.</p>
  <h4>Poin bahasan</h4><p>1) Softener (resin Na+): menukar Ca2+/Mg2+ dengan Na+ (aman untuk fire-tube tekanan rendah, tidak menurunkan TDS/silika). 2) Reverse Osmosis (RO): menurunkan 95–99% TDS dan silika. 3) Demineralizer (kation-anion-mixed bed): menghasilkan air ultra-murni untuk ketel tekanan tinggi &gt;60 bar dan once-through.</p>
  <h4>Definisi &amp; notasi</h4><p>TDS_mu = TDS air make-up (ppm); SiO2 = kadar silika (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) di bawah 20 bar: softener memadai bila silika rendah; (2) 20–60 bar: RO atau demineralizer; (3) di atas 60 bar: wajib demineralizer (konduktivitas &lt;0,1–1 uS/cm) dan kontrol silika sangat ketat agar tidak menguap menjadi kerak di bilah turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel 100 bar yang hanya memakai softener akan tetap memicu foaming hebat dan carry-over silika ke turbin uap karena natrium dan silika tidak disaring oleh softener. Latihan: apa perbedaan utama efek softener vs RO terhadap kadar TDS air? (Kunci: softener tidak menurunkan TDS total, sedangkan RO membuang sebagian besar garam terlarut).</p>
  <h4>Batas Cakupan</h4><p>Perancangan hidrolik membran RO dibahas di bidang Teknik Kimia. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A. Kelanjutan: pengendalian oksigen terlarut pada Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kadar silika terlarut pada ketel tekanan tinggi yang dapat menyublim bersama uap dan melapisi bilah turbin.</p>
  </details>
  <details>
  <summary><h3>C. Deaerator Mekanis dan Pengendalian Oksigen Terlarut (DO)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan gas korosif (O2 dan CO2) sebelum air masuk economizer dan drum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip hukum Henry pada pemanasan air di deaerator dan batas aman oksigen terlarut.</p>
  <h4>Poin bahasan</h4><p>1) Korosi lubang jarum (oxygen pitting) yang cepat melubangi pipa economizer dan dinding drum. 2) Deaerator mekanis (spray/tray) memanaskan air ke ~105 degC (tekanan sedikit di atas atmosfer) untuk menurunkan DO hingga ~7 ppb. 3) Pembersih oksigen kimia (oxygen scavenger: sulfit/hidrazin/carbohydrazide) untuk menghapus sisa DO.</p>
  <h4>Definisi &amp; notasi</h4><p>DO = Dissolved Oxygen (ppb); T_da = suhu kerja deaerator (degC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasi deaerator: (1) pastikan aliran uap ventilasi (vent plume) tetap terbuka tipis agar O2/CO2 benar-benar keluar; (2) pantau suhu air keluar deaerator tepat pada suhu jenuh tekanannya; (3) sesuaikan dosis oxygen scavenger berdasarkan bacaan DO daring.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa pemanasan deaerator, air dingin 30 degC membawa sekitar 7–8 ppm (7.000–8.000 ppb) oksigen terlarut, seribu kali lipat di atas target aman ketel (&lt;7–20 ppb). Latihan: mengapa saluran vent di puncak deaerator tidak boleh ditutup rapat untuk menghemat uap? (Kunci: oksigen dan gas tak terkondensasi akan terjebak dan kembali larut ke air umpan).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis tray internal mengacu pada manual pabrikan. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15B. Kelanjutan: perlakuan kimia internal pada Subbab 15D.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan dosis bahan kimia oxygen scavenger berlebihan untuk menutupi deaerator mekanis yang rusak.</p>
  </details>
  <details>
  <summary><h3>D. Pengolahan Kimia Internal: Kontrol pH, Fosfat, dan AVT</h3></summary>
  <p><strong>Catatan:</strong> Melindungi lapisan pasivasi oksida besi (magnetit, Fe3O4) di dalam pipa air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan program fosfat (coordinated/congruent) untuk boiler drum dan AVT (All-Volatile Treatment) untuk tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>1) Lapisan pelindung magnetit stabil pada rentang pH basa (~9–10,5 di air boiler). 2) Program fosfat mengendapkan sisa kesadahan kecil menjadi lumpur lunak agar terbuang lewat blowdown. 3) AVT memakai amonia/amina menguap agar tidak ada padatan tertinggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fe3O4 = magnetit (lapisan pasif pelindung pipa baja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan: (1) ukur pH dan konduktivitas harian dari sampel berpendingin (sample cooler); (2) pastikan alkalinitas bebas (caustic) tidak terlalu tinggi agar tidak memicu caustic gouging/embrittlement; (3) pastikan tidak ada sisa oksigen masuk saat boiler offline (wet/dry layup).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pH air ketel jatuh ke kondisi asam (&lt;6–7) akibat kontaminasi kebocoran, lapisan magnetit langsung larut dan baja terkorosi cepat oleh serangan hidrogen atau asam. Latihan: mengapa pengambilan sampel air ketel wajib melalui sample cooler (pendingin sampel)? (Kunci: tanpa pendinginan, sebagian air panas langsung menguap/flashing dan membuat hasil ukur TDS/pH tidak akurat).</p>
  <h4>Batas Cakupan</h4><p>Panduan batas angka spesifik mengikuti konsensus EPRI/ASME sesuai kelas tekanan. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15C. Kelanjutan: korosi kondensat dan pengembalian uap pada Subbab 15E.</p>
  <h4>Kesalahan umum</h4><p>Menjaga pH setinggi mungkin (&gt;11,5) pada ketel tekanan tinggi sehingga justru memicu korosi kaustik di bawah kerak.</p>
  </details>
  <details>
  <summary><h3>E. Pemulihan Kondensat dan Perlindungan Korosi Jalur Balik</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan air kondensat panas kembali ke deaerator untuk menghemat energi dan bahan kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber kontaminasi kondensat (minyak, besi, kesadahan) yang membahayakan ketel.</p>
  <h4>Poin bahasan</h4><p>1) Setiap liter kondensat panas yang kembali menggantikan air dingin make-up. 2) Bahaya kebocoran minyak/gula/kimia proses di heat exchanger pabrik yang langsung memicu foaming dan overheating di ketel. 3) Penggunaan monitoring konduktivitas &amp; dump valve otomatis pada jalur kondensat.</p>
  <h4>Definisi &amp; notasi</h4><p>R_cond = rasio pengembalian kondensat (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perlindungan kondensat: (1) pasang sensor konduktivitas/turbidity daring sebelum tangki kondensat; (2) alihkan otomatis ke saluran buang bila terkontaminasi; (3) gunakan amina penetral bila terdapat korosi asam karbonat pada pipa kondensat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik minyak sawit atau petrokimia wajib memasang separator minyak dan monitor konduktivitas sebelum kondensat masuk ke deaerator agar sisa lemak tidak melapisi permukaan pipa boiler. Latihan: sebutkan dua keuntungan utama menaikkan pengembalian kondensat dari 40% ke 80%. (Kunci: menghemat biaya bahan bakar pemanasan air make-up dan memangkas konsumsi air/kimia WTP).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain jebakan uap (steam trap) tidak diuraikan. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A–15D. Kelanjutan: kontrol blowdown dan neraca TDS pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kembali seluruh kondensat dari proses industri berisiko tinggi tanpa deteksi kebocoran kontaminan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Blowdown Kontinu, Blowdown Intermiten, dan Neraca TDS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi pembuangan air drum untuk menjaga batas padatan terlarut (TDS) tanpa membuang energi berlebihan.</p>
  <details>
  <summary><h3>A. Tujuan Blowdown dan Perbedaan Kontinu vs Intermiten</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan fungsi pembuangan garam terlarut dan pembuangan endapan lumpur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lokasi pengambilan, frekuensi, dan tujuan blowdown kontinu vs intermiten (bottom blowdown).</p>
  <h4>Poin bahasan</h4><p>1) Blowdown kontinu (surface blowdown): diambil dari dekat permukaan air steam drum untuk menjaga TDS konstan. 2) Blowdown intermiten (bottom blowdown): dibuka singkat berkala dari titik terendah mud drum untuk menguras lumpur tersuspensi. 3) Efek samping pemborosan energi dan air bila bukaan berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>TDS = Total Dissolved Solids (ppm); CoC = Cycles of Concentration.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian: (1) kendalikan laju blowdown kontinu memakai konduktivitas meter daring; (2) batasi durasi bottom blowdown (biasanya beberapa detik per shift sesuai akumulasi lumpur); (3) hindari bottom blowdown pada beban puncak ekstrem agar sirkulasi pipa tidak terganggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuka katup blowdown kontinu dua kali lebih besar dari kebutuhan menjaga TDS aman hanya akan membuang air panas jenuh berharga mahal dan meningkatkan kebutuhan bahan bakar. Latihan: mengapa blowdown intermiten yang terlalu lama dapat membahayakan pipa riser ketel? (Kunci: tekanan dan aliran lokal di mud drum terganggu sehingga pasokan air ke riser terdekat bisa berkurang).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran fisik katup blowdown manual. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15. Kelanjutan: neraca massa TDS dan rumus persen blowdown pada Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan bottom blowdown manual satu kali per hari sambil mematikan blowdown kontinu pada ketel bertekanan menengah.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Persentase Blowdown dan Cycles of Concentration</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju blowdown minimum yang dibutuhkan agar TDS drum tidak melampaui batas desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan neraca massa TDS untuk menemukan persen blowdown (%BD) dan Cycles of Concentration (CoC).</p>
  <h4>Poin bahasan</h4><p>1) Uap murni meninggalkan hampir nol TDS sehingga garam terlarut tertumpuk di air drum. 2) Rumus %BD = [TDS_fw / (TDS_max - TDS_fw)] x 100%. 3) Hubungan CoC = TDS_max / TDS_fw dan pengaruh kenaikan kualitas air umpan (RO).</p>
  <h4>Definisi &amp; notasi</h4><p>BD_pct = persentase laju blowdown terhadap aliran uap (%); TDS_fw = TDS air umpan (ppm); TDS_max = batas maksimum TDS drum (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca massa garam: m_fw x TDS_fw = m_bd x TDS_max, dengan m_fw = m_s + m_bd. Maka BD_pct = (m_bd / m_s) x 100% = [TDS_fw / (TDS_max - TDS_fw)] x 100%. Prosedur: (1) ukur TDS_fw rata-rata; (2) tetapkan TDS_max sesuai tekanan ketel dan panduan pabrikan; (3) hitung BD_pct dan m_bd.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel memiliki TDS_fw = 15 ppm dan batas drum TDS_max = 1.500 ppm. Didapat Cycles of Concentration CoC = 1.500 / 15 = 100 kali dan laju blowdown BD_pct = [15 / (1.500 - 15)] x 100% = 1,01% dari laju uap. Latihan: hitung BD_pct jika TDS_fw melonjak menjadi 150 ppm (air make-up jelek) dengan TDS_max sama. (Kunci: 11,11% — pemborosan energi naik sepuluh kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kelembaban carry-over uap sangat kecil (~0%). Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A. Kelanjutan: fenomena foaming, priming, dan carry-over pada Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persen blowdown dengan membagi TDS_fw terhadap TDS_max saja tanpa dikurangi TDS_fw (galat kecil pada CoC tinggi namun besar pada CoC rendah).</p>
  </details>
  <details>
  <summary><h3>C. Foaming, Priming, dan Carry-Over ke Superheater/Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kegagalan pengendalian TDS dengan kerusakan parah di hilir ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan carry-over mekanis (tetesan air akibat busa/level tinggi) dari carry-over uap/kimia (volatilitas silika).</p>
  <h4>Poin bahasan</h4><p>1) Foaming: busa stabil akibat TDS tinggi, alkalinitas, atau kontaminasi minyak. 2) Priming: lonjakan air ke pipa uap akibat level terlalu tinggi atau lonjakan beban mendadak. 3) Dampak deposit di superheater dan erosi/kerak bilah turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>ppm_Na = kadar natrium dalam uap jenuh/superpanas (ppb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan: (1) jaga TDS dan silika air drum di bawah batas tekanan operasi; (2) pertahankan level drum normal saat perubahan beban; (3) pantau kemurnian uap melalui sampel kondensat uap jenuh/superpanas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila minyak bocor masuk ke air ketel, busa dapat mengisi ruang uap drum meski level gelas duga tampak normal, mengirimkan tetesan garam langsung ke pipa superheater. Latihan: sebutkan dua gejala fisik terjadinya carry-over berat pada turbin uap. (Kunci: penurunan daya/kapasitas aliran turbin akibat kerak di bilah dan kenaikan suhu lokal superheater).</p>
  <h4>Batas Cakupan</h4><p>Korelasi volatilitas silika vs tekanan mengacu pada diagram EPRI/B&amp;W. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16B. Kelanjutan: pemulihan panas blowdown pada Subbab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setpoint level drum di atas batas normal untuk berjaga-jaga yang justru memperpendek ruang pemisahan uap dan memicu priming.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Flash Tank dan Penukar Panas Pemulihan Blowdown</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kembali energi termal dari aliran blowdown kontinu agar tidak terbuang ke selokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pemanfaatan flash steam di deaerator dan sisa cairan panas untuk pemanasan air make-up.</p>
  <h4>Poin bahasan</h4><p>1) Air jenuh tekanan tinggi diturunkan tekanannya ke tekanan deaerator sehingga sebagian langsung menguap (flash steam). 2) Sisa air panas dialirkan lewat penukar panas (blowdown heat exchanger) untuk menghangatkan air baku sebelum dibuang aman ke saluran limbah. 3) Penurunan suhu limbah cair di bawah batas regulasi lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>x_flash = fraksi uap flash (%); h_f1 = entalpi air drum; h_f2, h_fg2 = sifat jenuh di tekanan flash tank.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi flash: x_flash = (h_f1 - h_f2) / h_fg2. Prosedur evaluasi: (1) pastikan flash tank memiliki katup pengaman dan isolasi; (2) arahkan flash steam ke header uap tekanan rendah/deaerator; (3) dinginkan sisa cairan sebelum dibuang ke drainase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada boiler 40 bar (h_f1 = 1.087 kJ/kg) yang di-flash ke deaerator 1,5 bar (h_f2 = 467 kJ/kg, h_fg2 = 2.226 kJ/kg), fraksi uap flash x_flash = (1.087 - 467) / 2.226 = 27,9%. Latihan: sebutkan manfaat lingkungan dari pemasangan heat exchanger di hilir flash tank. (Kunci: menurunkan suhu air limbah blowdown sehingga tidak menimbulkan polusi termal pada saluran pembuangan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tebal pelat bejana tekan flash tank. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16B–16C. Kelanjutan: kontrol otomatis blowdown pada Subbab 16E.</p>
  <h4>Kesalahan umum</h4><p>Membuang air blowdown bertekanan langsung ke saluran pembuangan terbuka tanpa flash tank/pendinginan (bahaya ledakan uap bagi pekerja).</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Otomatis Blowdown dan Audit Kerugian Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan penghematan air dan bahan bakar lewat kontrol berbasis konduktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi penghematan bila ketel berpindah dari blowdown manual ke otomatis.</p>
  <h4>Poin bahasan</h4><p>1) Pengukuran konduktivitas daring dikompensasi suhu pada jalur blowdown kontinu. 2) Menjaga TDS stabil tepat di dekat margin atas aman (menghindari over-blowdown). 3) Integrasi sinyal aliran air make-up sebagai indikator dini kebocoran atau blowdown berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>kappa = konduktivitas listrik air boiler (uS/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) kalibrasi probe konduktivitas secara rutin terhadap sampel laboratorium; (2) bandingkan persentase blowdown aktual vs nilai teoretis Subbab 16B; (3) telusuri selisih jika aktual melebihi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pabrik menemukan konduktivitas air drum rata-rata hanya 600 ppm padahal batas aman 1.500 ppm; dengan menaikkan target dan memasang kontrol otomatis, laju blowdown turun lebih dari separuhnya. Latihan: sebutkan koreksi penting saat mengubah pembacaan konduktivitas (uS/cm) menjadi perkiraan TDS (ppm). (Kunci: koreksi faktor suhu sampel dan penetralan hidroksida).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma PID katup modulasi tidak dibahas. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A–16D. Kelanjutan: kontrol level drum dan shrink-swell pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menentukan laju blowdown berdasarkan rutinitas jam kerja tanpa melihat hasil ukur konduktivitas air aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengendalian Level Drum, Fenomena Shrink–Swell, dan Tiga Elemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai dinamika terpenting keselamatan operasi steam drum pada beban berfluktuasi.</p>
  <details>
  <summary><h3>A. Fenomena Shrink dan Swell pada Steam Drum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku respons balik semu (inverse response) level air di dalam drum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa naiknya beban uap mendadak justru membuat level drum tampak NAIK sesaat (swell).</p>
  <h4>Poin bahasan</h4><p>1) Saat beban uap naik, tekanan drum turun sedikit sehingga gelembung uap di pipa riser mengembang cepat dan mendorong air ke atas drum (swell). 2) Sebaliknya saat beban turun, tekanan naik sehingga gelembung menyusut dan level tampak jatuh (shrink). 3) Bahaya kontrol satu-elemen yang salah menutup katup air umpan saat terjadi swell.</p>
  <h4>Definisi &amp; notasi</h4><p>V_bubble = volume gelembung uap di riser; L_drum = ketinggian permukaan air drum (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan operator: (1) jangan terkejut bila level naik sesaat setelah katup uap dibuka cepat; (2) awasi laju aliran uap dan tekanan bersamaan dengan level; (3) gunakan kontrol tiga-elemen pada ketel kapasitas sedang-besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika turbin naik beban mendadak, swell menaikkan level drum +50 mm. Jika kontrol satu-elemen langsung menutup katup air umpan, sesaat kemudian ketika gelembung stabil, level drum justru anjlok memicu low-water trip. Latihan: apa yang terjadi pada level drum sesaat setelah boiler mengalami penurunan beban uap cepat? (Kunci: fenomena shrink membuat level air tampak turun mendadak meski massa air total tidak hilang).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ruang-keadaan nonlinier Åström–Bell dibahas di rumpun Sistem Kendali. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16. Kelanjutan: perbandingan kontrol 1, 2, dan 3 elemen pada Subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup air umpan secara manual ketika melihat lonjakan level singkat akibat swell saat kenaikan beban.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Level Satu-Elemen, Dua-Elemen, dan Tiga-Elemen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat kecanggihan kontrol air umpan berdasarkan dinamika beban ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sinyal input tambahan pada kontrol dua-elemen dan tiga-elemen.</p>
  <h4>Poin bahasan</h4><p>1) Satu-elemen: hanya memakai level drum (cukup untuk ketel kecil beban stabil). 2) Dua-elemen: level drum + aliran uap (mengantisipasi kenaikan beban). 3) Tiga-elemen: level drum + aliran uap + aliran air umpan (mengatasi fluktuasi tekanan air umpan dan shrink-swell secara optimal).</p>
  <h4>Definisi &amp; notasi</h4><p>m_s = aliran uap keluar; m_fw = aliran air umpan masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan tiga-elemen: (1) umpan-maju (feedforward) menyeimbangkan m_fw agar sama dengan m_s; (2) umpan-balik (feedback) error level drum hanya melakukan koreksi halus di atas neraca massa tersebut; (3) sediakan mode perpindahan halus (bumpless transfer) ke satu-elemen saat beban sangat rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada boiler pembangkit 100 t/jam, kontrol tiga-elemen segera meningkatkan m_fw begitu m_s melonjak meski level drum tampak sedang swell tinggi, sehingga mencegah trip kekurangan air. Latihan: mengapa kontrol tiga-elemen biasanya dikembalikan ke satu-elemen saat start-up beban rendah (&lt;15%)? (Kunci: pembacaan meter aliran uap dan air umpan pada laju rendah sangat tidak akurat).</p>
  <h4>Batas Cakupan</h4><p>Detail tuning gain PI/PID dibahas di bidang Sistem Kendali. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A. Kelanjutan: kompensasi densitas transmitter level pada Subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontrol tiga-elemen di bawah rentang aliran minimum orifice meter sehingga kesalahan bacaan aliran mengacaukan level.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Level Drum: Gelas Duga, DP Transmitter, dan Koreksi Densitas</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan bacaan level akibat perbedaan massa jenis air di tekanan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pentingnya kompensasi tekanan/densitas pada pengukuran DP transmitter dan fungsi kolom kondensasi referensi.</p>
  <h4>Poin bahasan</h4><p>1) Gelas duga (sight glass) sebagai acuan langsung lokal. 2) Transmitter tekanan diferensial (DP) dengan reference leg berisi kondensat dingin. 3) Karena densitas air jenuh dan uap berubah terhadap tekanan, sinyal DP wajib dikompensasi tekanan drum.</p>
  <h4>Definisi &amp; notasi</h4><p>dP_drum = beda tekanan kaki referensi terhadap kaki variabel (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi level: (1) bandingkan pembacaan DCS terhadap gelas duga lokal setiap shift; (2) pastikan isolasi reference leg benar (tidak menguap atau mendidih); (3) terapkan rumus kompensasi densitas untuk operasi sliding pressure.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada start-up tekanan rendah menuju 100 bar, penurunan densitas air jenuh dari 995 kg/m^3 ke 680 kg/m^3 menyebabkan transmitter tanpa kompensasi tekanan menunjukkan selisih level nyata puluhan milimeter. Latihan: mengapa reference leg pada DP transmitter level drum diisi air penuh dan dibiarkan dingin? (Kunci: agar tinggi kolom dan densitas referensi tetap konstan sebagai patokan tekanan hidrostatik).</p>
  <h4>Batas Cakupan</h4><p>Skema pengawatan transmitter 4-20 mA/HART tidak dirinci. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17B. Kelanjutan: bahaya level terlalu rendah dan terlalu tinggi pada Subbab 17D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan tinggi antara beberapa instrumen level (redundant voting 2-out-of-3) tanpa mengkalibrasi ulang.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Level Terlalu Rendah vs Terlalu Tinggi pada Steam Drum</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan skenario kegagalan fatal akibat penyimpangan batas alarm dan trip level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan risiko mekanis low-water (pipa terbakar) dan high-water (kerusakan turbin).</p>
  <h4>Poin bahasan</h4><p>1) Level terlalu rendah (Low-Low Water): pipa riser dan downcomer kehilangan air, suhu logam melonjak, berisiko pecah/meledak. 2) Level terlalu tinggi (High-High Water): ruang pemisahan uap penuh, air mengalir masuk superheater dan menghantam bilah turbin (water induction).</p>
  <h4>Definisi &amp; notasi</h4><p>NWLL = Normal Water Level; LWCO = Low-Water Cutout; HWT = High-Water Trip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengaturan alarm: susun pita bertingkat dari NWL (±25 mm normal), alarm L/H (±75–100 mm), hingga trip LL/HH (±150–200 mm) dengan margin aman terhadap puncak pipa downcomer dan dasar cyclone separator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika air cair masuk ke turbin uap yang berputar 3.000 rpm (water induction), perbedaan suhu dan gaya impak air dapat langsung membengkokkan poros dan merusak sudu turbin secara permanen. Latihan: tindakan apa yang dilarang dilakukan bila operator menemukan level drum sudah hilang di bawah batas rendah terlihat dan pipa diduga panas kering? (Kunci: dilarang menyuntikkan air dingin mendadak karena dapat memicu kejut termal dan ledakan uap instan; matikan bahan bakar terlebih dahulu dan dinginkan sesuai prosedur darurat).</p>
  <h4>Batas Cakupan</h4><p>Prosedur darurat spesifik mengacu pada SOP unit pembangkit. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17C. Kelanjutan: perawatan instrumen level pada Subbab 17E.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan air umpan penuh untuk menyelamatkan ketel saat level sudah hilang dan pipa dalam kondisi kering merah membara.</p>
  </details>
  <details>
  <summary><h3>E. Pengurasan (Blowdown) Kolom Level dan Redundansi Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan instrumen level sebagai garda depan keselamatan boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun jadwal pengujian fungsi gelas duga dan pembersihan jalur sensing line.</p>
  <h4>Poin bahasan</h4><p>1) Pengurasan rutin gelas duga untuk membuang endapan lumpur dan memastikan jalur bebas sumbat. 2) Skema voting 2-out-of-3 pada transmitter level keselamatan untuk mencegah trip palsu akibat 1 sensor rusak. 3) Verifikasi berkala alarm LWCO.</p>
  <h4>Definisi &amp; notasi</h4><p>2oo3 = arsitektur voting dua-dari-tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji harian: (1) lakukan blowdown gelas duga secara perlahan untuk melihat air cepat kembali ke posisi semula; (2) periksa jika satu transmitter melenceng jauh dari dua lainnya (deviasi); (3) laporkan segera bila ada kebocoran valve manifold.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan sistem voting 2oo3, satu transmitter yang membeku nilainya akibat sensing line tersumbat akan memicu alarm deviasi tanpa mematikan pembangkit secara sia-sia. Latihan: apa bahaya langsung dari sensing line gelas duga yang tersumbat lumpur di bagian bawah? (Kunci: air tidak dapat bergerak keluar masuk sehingga gelas duga menampilkan level palsu seolah aman padahal drum sudah kering).</p>
  <h4>Batas Cakupan</h4><p>Prosedur penguncian isolasi (LOTO) saat perbaikan dibahas di Bab 18. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A–17D. Kelanjutan: perangkat keselamatan mekanis dan katup pengaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kebocoran kecil pada keran pembuang gelas duga yang membuat indikasi level lebih rendah dari kondisi asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perangkat Keselamatan Ketel — Safety Valve dan Low-Water Cutout</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sistem pelindung mekanis terakhir yang mencegah ledakan bejana tekan.</p>
  <details>
  <summary><h3>A. Katup Pengaman (Safety Valve): Prinsip Kerja dan Set Pressure</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tekanan berlebih selalu dapat dilepas otomatis tanpa membutuhkan listrik maupun udara instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan pembukaan (staggering) safety valve drum vs superheater.</p>
  <h4>Poin bahasan</h4><p>1) Prinsip keseimbangan gaya pegas vs gaya tekan uap di atas cakram (spring-loaded pop-action valve). 2) Aturan ASME Section I: safety valve superheater diset lebih rendah daripada drum agar saat terbuka uap tetap mengalir mendinginkan pipa superheater. 3) Minimal dua katup pengaman pada ketel luas pemanasan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>P_set = tekanan set pembukaan katup (bar gauge); P_MAWP = tekanan kerja maksimum diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan set pressure: (1) katup superheater diset paling rendah (di bawah MAWP); (2) katup drum pertama diset tepat atau sedikit di bawah MAWP; (3) katup drum berikutnya dapat diset bertahap hingga maksimal 103% MAWP sesuai kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel dengan MAWP drum 44 bar dan operasi 40 bar dapat menyetel safety valve superheater di 42,5 bar agar terbuka lebih dulu saat terjadi trip turbin, menjaga aliran uap pendingin melewati pipa superheater terpanas. Latihan: mengapa safety valve tidak boleh diset lebih tinggi dari MAWP? (Kunci: melanggar batas keselamatan kekuatan bejana tekan dan berisiko pecah).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kapasitas pelepasan uap nozzle rinci mengacu pada ASME BPVC Section I. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17. Kelanjutan: blowdown safety valve dan pengujian pop test pada Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menahan tuas atau mengikat pegas safety valve agar berhenti bocor/desis saat operasi.</p>
  </details>
  <details>
  <summary><h3>B. Blowdown Safety Valve, Simmer, dan Pengujian Pop Test</h3></summary>
  <p><strong>Catatan:</strong> Memahami selisih antara tekanan membuka dan tekanan menutup kembali katup pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase blowdown mekanis katup pengaman serta membedakan pop test penuh vs uji bantu angkat.</p>
  <h4>Poin bahasan</h4><p>1) Tekanan tutup (reseating pressure) lebih rendah ~2–4% dari P_set agar katup tidak bergetar buka-tutup (chattering). 2) Risiko kebocoran kecil (weeping/simmering) yang mengikis permukaan dudukan katup (seat erosion). 3) Pelaksanaan uji pop test berkala dan pencatatan sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>BD_sv = selisih persen (P_set - P_reseat) / P_set x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji keselamatan: (1) verifikasi kesiapan alat pelindung telinga dan area bebas personel di sekitar cerobong pelepas; (2) naikkan tekanan perlahan hingga katup membuka tegas (pop); (3) catat P_set dan P_reseat aktual lalu segel ulang oleh inspektor berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup pengaman dengan P_set = 44,0 bar yang menutup kembali di P_reseat = 42,2 bar memiliki blowdown katup sebesar (44,0 - 42,2) / 44,0 x 100% = 4,09%. Latihan: apa akibatnya jika operasi tekanan normal terlalu dekat dengan P_set katup (misal margin hanya 1%)? (Kunci: katup mudah mengalami simmering yang cepat merusak dudukan logam katup).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi inspektor pesawat uap resmi. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18A. Kelanjutan: sistem Low-Water Cutout pada Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai blowdown pada katup pengaman (selisih tekanan buka-tutup) dengan blowdown air drum (pembuangan TDS).</p>
  </details>
  <details>
  <summary><h3>C. Low-Water Cutout (LWCO): Mekanisme Float, Probe, dan Independensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perangkat pemutus bahan bakar otomatis terakhir ketika level air membahayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pentingnya jalur listrik dan sensor independen bagi LWCO.</p>
  <h4>Poin bahasan</h4><p>1) Tipe pelampung (float chamber) dan tipe konduktivitas (probe elektroda) yang mendeteksi kehilangan air. 2) Kewajiban LWCO langsung memutus bahan bakar (MFT/fuel shutoff) secara hardwired tanpa bergantung komputer DCS utama. 3) Penggunaan dua LWCO independen pada banyak regulasi modern.</p>
  <h4>Definisi &amp; notasi</h4><p>LWCO = Low-Water Cutout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji LWCO: (1) uji pengurasan ruang pelampung berkala untuk memastikan pelampung tidak macet oleh lumpur; (2) verifikasi bahwa aktivasi LWCO langsung menutup katup bahan bakar utama; (3) catat log pengujian keselamatan setiap minggu/bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila probe konduktivitas kehilangan kontak dengan air karena level jatuh di bawah titik minimum, rangkaian listrik langsung terbuka (fail-safe) dan memutus daya katup solenoid gas burner. Latihan: mengapa LWCO harus bersifat fail-safe saat kabel sensor putus? (Kunci: putusnya kabel atau hilang daya listrik wajib langsung mematikan pembakaran, bukan membiarkan boiler menyala tanpa pengawasan level).</p>
  <h4>Batas Cakupan</h4><p>Diagram kelistrikan relay interlock berada di bidang Kelistrikan/Instrumentasi. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18B. Kelanjutan: perlindungan tekanan lebih/kurang ruang bakar pada Subbab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur pemutus bahan bakar LWCO lewat satu PLC non-safety yang bisa hang saat dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Tekanan Ruang Bakar (Furnace Implosion/Explosion)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga struktur dinding membran agar tidak kembung (ledakan) atau penyok (implosi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pemicu implosi ruang bakar pada sistem balanced draft setelah MFT.</p>
  <h4>Poin bahasan</h4><p>1) Penurunan tekanan cepat setelah MFT karena api mendadak padam sementara kipas ID masih menyedot kuat. 2) Batas tekanan transien struktur buckstay ruang bakar (tipikal ±3–5 kPa atau sesuai desain). 3) Penggunaan trip MFT akibat tekanan ruang bakar terlalu tinggi/rendah serta damper interlock.</p>
  <h4>Definisi &amp; notasi</h4><p>P_fur,trip = ambang trip tekanan ruang bakar (Pa gauge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan implosi: (1) pasang minimal 3 transmitter tekanan ruang bakar (voting 2oo3); (2) pastikan kontrol kipas ID segera membatasi hisapan (runback/override) saat terjadi MFT; (3) pastikan pintu masuk udara aman saat pembersihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika api mati seketika setelah MFT, gas panas 1.200 degC menyusut volumenya drastis dalam hitungan detik; bila kipas ID terus menghisap penuh, vakum ruang bakar bisa mencapai -3 kPa dan menarik dinding pipa air ke dalam. Latihan: sebutkan perbedaan utama pemicu ledakan ruang bakar vs implosi ruang bakar. (Kunci: ledakan dipicu penyalaan mendadak akumulasi gas/bahan bakar tak terbakar; implosi dipicu hisapan kipas ID berlebihan atau penyusutan gas dingin mendadak).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung analisis tekuk pelat struktur buckstay. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18C. Kelanjutan: prosedur isolasi dan inspeksi keselamatan pada Subbab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menutup semua damper udara FD sementara kipas ID masih berjalan penuh setelah MFT.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Isolasi (LOTO), Hydrotest, dan Izin Masuk Ruang Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin keselamatan manusia saat pemeliharaan di dalam drum dan ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa isolasi energi sebelum personel memasuki ketel uap.</p>
  <h4>Poin bahasan</h4><p>1) Penerapan Lockout/Tagout (LOTO) dan double-block/blind flange pada seluruh jalur uap, air umpan, blowdown, dan bahan bakar. 2) Pengukuran suhu ruang kerja (&lt;40 degC) dan uji gas (O2 19,5–23,5%, bebas CO/H2S/gas mudah terbakar). 3) Pelaksanaan hydrostatic test pada tekanan 1,5x MAWP (sesuai kode) setelah perbaikan pengelasan tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_hydro = tekanan uji hidrostatik (bar gauge).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur entri ruang terbatas: (1) dinginkan dan kuras penuh boiler; (2) pasang blind flange fisik ke header uap bersama; (3) lakukan verifikasi gas dan sediakan penjaga (standby attendant) di luar lubang orang (manhole).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembangkit dengan beberapa boiler terhubung ke satu header uap bersama, menutup satu katup manual saja tidak cukup aman untuk masuk ke steam drum — wajib isolasi ganda dan bleed terbuka ke atmosfer atau pasang blind flange. Latihan: mengapa uji tekan berkala setelah perbaikan las selalu memakai air (hydrotest) dan bukan udara terkompresi (pneumatic test)? (Kunci: air hampir tak termampatkan sehingga bila terjadi pecah tidak menimbulkan gelombang ledakan energi besar seperti gas terkompresi).</p>
  <h4>Batas Cakupan</h4><p>Aturan lokal K3/OSHA/Disnaker tetap berlaku sebagai acuan hukum utama. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18A–18D. Kelanjutan: dinamika beban parsial dan start-up pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan satu katup isolasi manual tertutup tanpa blind flange saat bekerja di dalam boiler yang terhubung header uap aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Operasi Beban Parsial, Start-Up, dan Pencegahan Kerusakan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan seluruh prinsip desain dan keselamatan menjadi panduan operasi harian yang andal.</p>
  <details>
  <summary><h3>A. Tahapan Start-Up Dingin, Hangat, dan Panas</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan laju kenaikan suhu dan tekanan agar tegangan termal tetap dalam batas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan urutan langkah penting dari pengisian air hingga sinkronisasi ke header uap utama.</p>
  <h4>Poin bahasan</h4><p>1) Pengisian drum di bawah NWL (mengantisipasi ekspansi termal air). 2) Purge ruang bakar, nyala burner minimum secara intermiten/bertahap, dan ventilasi udara dari superheater. 3) Penutupan vent drum pada tekanan ~2–3 bar setelah uap jenuh menyapu udara keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>dT/dt = laju kenaikan suhu jenuh air drum (K/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur start-up aman: (1) jaga laju kenaikan suhu jenuh ~1,5–2,5 K/menit pada drum tebal; (2) buka drain superheater agar selalu ada aliran uap kecil mendinginkan pipa; (3) pantau indikator ekspansi termal casing dan selisih suhu logam atas-bawah drum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyalakan boiler terlalu cepat pada beban tinggi saat drum masih dingin membuat permukaan dalam drum memanas jauh lebih cepat dari permukaan luar, menimbulkan tegangan termal tinggi dan kebocoran roll/las pipa. Latihan: mengapa pengisian awal drum saat start-up dingin sering diset sedikit di bawah level normal? (Kunci: karena saat suhu air naik dari 30 degC ke 250 degC, volume jenis air memuai sekitar 25% sehingga level akan naik sendiri).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual operasi OEM masing-masing tipe ketel. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18. Kelanjutan: tantangan operasi beban parsial pada Subbab 19B.</p>
  <h4>Kesalahan umum</h4><p>Menutup semua katup vent dan drain superheater sebelum turbin uap mulai menyerap uap selama proses start-up.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan Operasi Beban Minimum dan Turndown</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ketidakstabilan pembakaran, kondensasi korosif, dan penurunan efisiensi di beban rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi batas teknis beban minimum (minimum environmental/technical load) pada ketel dan HRSG.</p>
  <h4>Poin bahasan</h4><p>1) Kestabilan nyala burner dan peningkatan kebutuhan excess air pada beban rendah. 2) Penurunan T_stack mendekati titik embun asam pada beban parsial. 3) Penurunan suhu uap keluar superheater konvektif yang mengurangi efisiensi turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>P_min = beban minimum stabil (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menjaga stabilitas beban rendah: (1) matikan sebagian burner secara simetris agar burner yang aktif tetap bekerja di beban sehat; (2) aktifkan pemanas awal udara uap (steam coil air heater) untuk melindungi APH; (3) perhatikan pergeseran batas kontrol level ke mode satu-elemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ketel 4 burner, beroperasi di beban 25% dengan keempat burner aktif pada bukaan terlalu kecil berisiko nyala padam; lebih stabil mematikan dua burner simetris dan menjalankan dua burner tersisa pada 50% kapasitasnya. Latihan: mengapa suhu logam cold-end APH harus dipantau lebih ketat saat beban turun? (Kunci: suhu gas buang turun mendekati titik embun asam sulfat).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ekonomi penalti efisiensi parsial dibahas di Buku 35. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A. Kelanjutan: shutdown normal dan layup pada Subbab 19C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua burner bekerja setengah stabil di beban sangat rendah sehingga memicu pulsa nyala dan getaran ruang bakar.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Shutdown Normal dan Penyimpanan (Wet/Dry Layup)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah korosi oksigen yang sangat merusak saat ketel sedang tidak beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi penyimpanan basah (wet layup) untuk standby pendek dan kering (dry layup) untuk shutdown panjang.</p>
  <h4>Poin bahasan</h4><p>1) Pendinginan terkendali (hindari pendinginan paksa terlalu cepat dengan membuka pintu sebelum panas turun). 2) Wet layup: isi penuh dengan air ber-pH tinggi + oxygen scavenger berlebih (standby &lt;2–4 minggu). 3) Dry layup: kuras total, keringkan dengan udara panas atau selimut gas nitrogen (outage panjang).</p>
  <h4>Definisi &amp; notasi</h4><p>t_outage = perkiraan durasi berhenti operasi (hari/bulan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur layup: (1) jika durasi berhenti tidak pasti namun singkat, terapkan wet layup dan pantau tekanan/kualitas air mingguan; (2) jika lebih dari 1 bulan, lakukan pengurasan panas (drain while slightly pressurized ~2–3 bar) agar air menguap kering lalu beri nitrogen/desikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketel yang dibiarkan basah setengah kosong dan terbuka ke udara lembab selama tiga bulan dapat mengalami korosi pitting parah yang jauh lebih merusak daripada lima tahun operasi normal. Latihan: mengapa pengisian nitrogen sering dipilih pada dry layup HRSG? (Kunci: mengusir oksigen dan kelembaban dari dalam pipa horizontal yang sulit dikuras total).</p>
  <h4>Batas Cakupan</h4><p>Kimia bahan pengawet spesifik mengacu pada vendor pengolahan air. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19B. Kelanjutan: diagnosis kegagalan pipa umum pada Subbab 19D.</p>
  <h4>Kesalahan umum</h4><p>Menguras boiler saat sudah dingin penuh sehingga air tersisa terperangkap di dasar pipa dan memicu karat lokal.</p>
  </details>
  <details>
  <summary><h3>D. Pola Umum Kegagalan Pipa Ketel (Tube Failure Mechanisms)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri fisik pipa pecah untuk menentukan akar masalah secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan short-term overheating, long-term overheating (creep), dan korosi/erosi dari bentuk bibir retakan.</p>
  <h4>Poin bahasan</h4><p>1) Short-term overheating: bibir retakan tipis seperti ujung pisau (thin-lipped fishmouth) akibat penyumbatan atau DNB. 2) Long-term overheating (creep): bibir retakan tebal disertai retak memanjang halus dan pembengkakan perlahan akibat kerak tipis atau suhu uap berlebih. 3) Erosi abu terbang dan korosi bawah kerak (under-deposit corrosion).</p>
  <h4>Definisi &amp; notasi</h4><p>thin-lip = ciri pecah panas cepat; thick-lip = ciri creep jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur investigasi awal: (1) potret posisi, orientasi sisi api vs belakang, dan bentuk bibir retakan; (2) periksa ketebalan sisa dinding dan ada tidaknya kerak di sisi dalam; (3) korelasikan dengan tren suhu termokopel sebelum kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika satu pipa waterwall pecah dengan bukaan melebar dan bibir sangat tipis tajam, penyelidikan diarahkan pada penyumbatan aliran air masuk, benda asing pasca-perbaikan, atau fluks nyala berlebihan (impingement). Latihan: apa ciri khas kegagalan akibat erosi abu terbang di area tikungan economizer? (Kunci: penipisan dinding halus mengkilap di sisi yang menghadap aliran gas tanpa pembengkakan termal).</p>
  <h4>Batas Cakupan</h4><p>Uji metalografi laboratorium berada di bidang Teknik Material. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19C. Kelanjutan: pencegahan cycling damage pada Subbab 19E.</p>
  <h4>Kesalahan umum</h4><p>Langsung memotong dan mengganti pipa yang pecah tanpa memeriksa apakah ada kerak atau sumbatan pada pipa tetangga.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Cycling/Peaking dan Pengurangan Umur Termal</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pemeliharaan ketel pembangkit tua yang dipaksa sering start-stop mengikuti penetrasi EBT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dampak meningkatnya frekuensi start-stop terhadap kelelahan termal header dan sambungan las.</p>
  <h4>Poin bahasan</h4><p>1) Pergeseran peran PLTU/GTCC dari baseload ke penyeimbang beban EBT (cycling). 2) Siklus pemuaian-penyusutan berulang memicu retak kelelahan termal pada header superheater dan sambungan nozzle drum. 3) Peningkatan strategi inspeksi NDT (UT/MT/PT) pada komponen tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>N_cyc = jumlah siklus start-stop kumulatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur adaptasi cycling: (1) pertahankan suhu boiler selama jeda malam (bottle-up) dengan menutup rapat damper; (2) pantau histori laju pemanasan dan jumlah siklus start; (3) perketat frekuensi inspeksi las di header suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mematikan damper ruang bakar sepenuhnya saat unit berhenti malam hari membantu menahan tekanan drum tetap hangat hingga pagi, sehingga memangkas stres termal saat restart. Latihan: sebutkan dampak utama start-stop harian terhadap kualitas air umpan ketel saat pagi hari. (Kunci: lonjakan pelepasan oksida besi/karat dari sistem kondensat akibat perubahan aliran dan suhu).</p>
  <h4>Batas Cakupan</h4><p>Kaitan ekonomi integrasi EBT dan fleksibilitas dibahas pada Buku 35. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A–19D. Kelanjutan: audit kinerja dan peta jalan lanjutan pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan boiler tua desain baseload dengan jadwal start-stop agresif tanpa menyesuaikan jadwal inspeksi kelelahan termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Audit Kinerja, Pemeliharaan Ruang Uap, dan Peta Jalan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur evaluasi teknis menyeluruh untuk menjaga keandalan dan efisiensi ketel serta HRSG.</p>
  <details>
  <summary><h3>A. Daftar Periksa Audit Kinerja Tahunan Ketel dan HRSG</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan indikator termal, aliran gas, kimia air, dan keselamatan dalam satu lembar kerja audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol audit tahunan dari pengambilan data operasional hingga verifikasi instrumen.</p>
  <h4>Poin bahasan</h4><p>1) Parameter termal: T_stack, O2, CO, T_fw,in/out, dP gas, dan suhu uap utama. 2) Parameter kimia: TDS, pH, DO, silika, dan % blowdown. 3) Parameter mekanis: kebocoran segel APH, kondisi refraktori/isolasi, dan sertifikasi katup pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>KPI = Key Performance Indicator operasional ruang uap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) bandingkan setiap KPI terhadap garis dasar (baseline) komisioning; (2) prioritaskan temuan yang menyangkut keselamatan tekanan terlebih dahulu; (3) kuantifikasi nilai kehilangan energi dari setiap penyimpangan efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Temuan kombinasi kebocoran segel APH (O2 naik 2% melintasi APH) dan kerak economizer (T_fw,out turun 12 K) segera ditindaklanjuti dalam jadwal shutdown terdekat. Latihan: sebutkan tiga alat ukur portabel penting saat melakukan audit lapangan singkat pada boiler industri. (Kunci: flue gas analyzer O2/CO, kamera termal IR, dan alat ukur konduktivitas/pH air terkalibrasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur audit ISO 50001 administratif. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1–19. Kelanjutan: pemeliharaan prediktif dan inspeksi NDT pada Subbab 20B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan audit efisiensi hanya di atas kertas menggunakan data log DCS tanpa memeriksa kalibrasi sensor di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Pemeliharaan Preventif dan Inspeksi NDT Saat Shutdown</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi penipisan dinding dan keretakan dini sebelum menyebabkan forced outage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih teknik pengujian tak merusak (NDT) yang sesuai untuk area berisiko tinggi ketel dan HRSG.</p>
  <h4>Poin bahasan</h4><p>1) Pengukuran ketebalan ultrasonik (UT) pada pipa rawan erosi dan FAC. 2) Pengujian partikel magnetik (MT) atau penetran (PT) pada sambungan las header dan nozzle drum. 3) Inspeksi visual borescope internal header untuk mendeteksi kotoran dan sumbatan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_act, t_min = ketebalan dinding pipa aktual dan minimum izin (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur shutdown inspeksi: (1) bersihkan deposit abu dari luar pipa agar pengukuran UT akurat; (2) petakan laju penipisan tahunan (mm/tahun) untuk memperkirakan sisa umur pipa; (3) perbaiki atau ganti pipa yang mendekati t_min sebelum periode operasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peta ketebalan UT di area tikungan economizer menunjukkan laju penipisan 0,4 mm/tahun; dengan sisa ketebalan 1,2 mm di atas t_min, pipa masih aman sekitar 2 tahun sebelum wajib diganti. Latihan: di area mana pada HRSG tekanan rendah inspeksi UT wajib diprioritaskan? (Kunci: tikungan pipa dan area turbulen pada suhu ~130–180 degC yang rentan Flow Accelerated Corrosion).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi operator NDT mengikuti standar ASNT/ISO 9712. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 20A. Kelanjutan: kesiapan dekarbonisasi pada Subbab 20C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemetaan ketebalan UT pada pipa tikungan belakang yang tampak bersih dari luar.</p>
  </details>
  <details>
  <summary><h3>C. Co-firing Biomassa, Hidrogen pada HRSG, dan Adaptasi Masa Depan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau modifikasi teknis yang dibutuhkan saat ruang uap mulai beralih ke bahan bakar rendah karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kendala teknis utama co-firing biomassa di ketel batubara dan co-firing hidrogen di turbin gas/HRSG.</p>
  <h4>Poin bahasan</h4><p>1) Co-firing biomassa: risiko slagging/korosi klorida lebih tinggi akibat abu alkali, kapasitas gilingan/feeder lebih besar. 2) Pembakaran campuran H2 pada GTCC/HRSG: kenaikan kadar air gas buang, sedikit perubahan suhu gas dan titik embun air, serta pengendalian NOx. 3) Peran digital twin untuk mengoptimasi jadwal sootblowing dan start-up.</p>
  <h4>Definisi &amp; notasi</h4><p>f_bio = fraksi energi biomassa co-firing (%); f_H2 = fraksi volume hidrogen (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kesiapan bahan bakar baru: (1) analisis komposisi abu dan titik leleh biomassa; (2) verifikasi batas korosi logam superheater terhadap klorida; (3) periksa ulang profil T–Q HRSG bila komposisi gas buang berubah signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembakaran gas dengan kandungan hidrogen tinggi menaikkan kandungan H2O di gas buang sehingga menggeser titik embun air ke suhu lebih tinggi yang harus diwaspadai pada condensate preheater HRSG. Latihan: sebutkan mengapa biomassa kayu umumnya lebih berisiko menimbulkan slagging jika dicampur sembarangan di boiler batubara. (Kunci: kandungan kalium dan natrium yang tinggi menurunkan titik leleh abu).</p>
  <h4>Batas Cakupan</h4><p>Ekonomi dan kebijakan transisi dibahas pada Buku 35. Sumber: Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 20B. Kelanjutan: ringkasan lintas bab pada Subbab 20D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan co-firing biomassa persentase tinggi tanpa memeriksa batas korosi klorida di superheater.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis Hubungan Termofluida, Kimia Air, Kontrol, dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh subsistem ruang uap agar dipahami sebagai satu kesatuan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri rantai sebab-akibat ketika satu parameter (misal kualitas air atau excess air) menyimpang.</p>
  <h4>Poin bahasan</h4><p>1) Satu gangguan kimia air (TDS/O2 naik) -&gt; kerak/korosi -&gt; suhu logam naik -&gt; risiko DNB/creep -&gt; kegagalan pipa. 2) Satu gangguan pembakaran (excess air tinggi) -&gt; suhu cerobong/m_dfg naik -&gt; efisiensi turun + suhu SH berubah -&gt; konsumsi semprot naik. 3) Integrasi keselamatan fisik (ASME) dan kendali otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai ketergantungan: Kimia &lt;-&gt; Perpindahan Panas &lt;-&gt; Hidrodinamika &lt;-&gt; Keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis akar masalah lintas disiplin: (1) jangan berhenti pada gejala lokal (pipa pecah atau T_stack naik); (2) telusuri hulu kimia air, aliran bahan bakar, dan catatan kontrol; (3) perbaiki akar penyebab agar masalah tidak berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan kebutuhan air semprot attemperator yang terus-menerus sering kali bukan akibat kerusakan katup semprot, melainkan akibat dinding waterwall kotor (slagging) yang mendorong lebih banyak panas ke zona superheater. Latihan: telusuri rantai dampak apabila deaerator kehilangan uap pemanas selama 2 minggu. (Kunci: DO naik -&gt; oxygen pitting di economizer/drum -&gt; pelepasan karat besi -&gt; penyumbatan/kerak di pipa panas).</p>
  <h4>Batas Cakupan</h4><p>Merupakan sintesis konseptual seluruh isi Buku 36. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: seluruh bab sebelumnya. Kelanjutan: rujukan studi lanjutan pada Subbab 20E.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan tim operasi pembakaran dari tim kimia air seolah keduanya tidak saling memengaruhi keandalan ruang uap.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Studi Lanjutan dan Referensi Primer</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 36 dengan panduan arah pendalaman ke buku tetangga dan referensi profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan buku atau standar primer mana yang harus dibuka untuk proyek desain nyata.</p>
  <h4>Poin bahasan</h4><p>1) Pendalaman stoikiometri, nyala adiabatik, dan analisis gas buang -&gt; Buku 69. 2) Pendalaman ekonomi transisi energi, LCOE, dan portofolio pembangkit -&gt; Buku 35. 3) Rujukan kode rekayasa resmi ASME BPVC Section I, ASME PTC 4, dan NFPA 85.</p>
  <h4>Definisi &amp; notasi</h4><p>ASME BPVC, ASME PTC 4, NFPA 85.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengembangan kompetensi: (1) kuasai perhitungan dasar neraca energi dan pinch/approach pada Buku 36; (2) lanjutkan ke buku siklus termodinamika dan turbin uap; (3) gunakan kode ASME/NFPA edisi terbaru saat terlibat dalam desain konstruksi nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur junior yang ditugaskan menyiapkan spesifikasi pengadaan HRSG 2P dapat memakai kerangka diagram T–Q Bab 9–10 sebagai estimasi awal sebelum memverifikasinya dengan penawaran vendor dan kode ASME PTC 4.4. Latihan: sebutkan sumber referensi klasik yang menjadi rujukan utama industri untuk desain ruang uap dan HRSG. (Kunci: Babcock &amp; Wilcox Steam: Its Generation and Use dan V. Ganapathy Industrial Boilers and HRSG).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas buku sebagai cetak biru edukasi teknis dan bukan pengganti sertifikasi kode desain berlisensi. Sumber: The Babcock &amp; Wilcox Company (2015), Steam: Its Generation and Use (42nd ed.), ISBN 978-0-9634570-2-8; Ganapathy, V. (2003), Industrial Boilers and Heat Recovery Steam Generators, Marcel Dekker / CRC Press, ISBN 978-0-8493-3754-3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 20A–20D. Kelanjutan: selesai (akhir Buku 36).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan contoh angka buku pengantar secara langsung sebagai parameter konstruksi bejana tekan tanpa verifikasi standar resmi.</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
<li>The Babcock &amp; Wilcox Company (2015). <em>Steam: Its Generation and Use</em> (42nd ed., G. L. Tomei, Ed.). Babcock &amp; Wilcox. ISBN 978-0-9634570-2-8.</li>
<li>Ganapathy, V. (2003). <em>Industrial Boilers and Heat Recovery Steam Generators: Design, Applications, and Calculations</em>. Marcel Dekker / CRC Press. ISBN 978-0-8493-3754-3.</li>
</ul>
