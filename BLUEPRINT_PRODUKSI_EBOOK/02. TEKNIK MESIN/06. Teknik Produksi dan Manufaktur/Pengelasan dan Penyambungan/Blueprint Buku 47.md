<h1>Selain Las: Brazing, Soldering, dan Perekat</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Batas Cakupan:</strong> Penyambungan non-fusion: brazing (perak, tembaga-fosfor, baja/nikel) dan furnace/vakum/dip brazing; soldering mekanik bebas timbal sesuai ISO 9453:2020 (antarmuka elektronik dirujuk ke Bidang 04 KELISTRIKAN); perekat struktural dan aplikasinya (mekanika overlap Volkersen, ASTM D1002-10(2019), persiapan permukaan, keselamatan kerja); sambungan hibrida mekanik-perekat; serta pemilihan metode berdasarkan suhu layanan, kekuatan, dan biaya siklus hidup. TIDAK membahas sintesis kimia polimer perekat secara mendalam (milik rumpun Polimer, Keramik, dan Komposit di Material dan Metalurgi), tidak membahas manufaktur PCB/SMT penuh (milik Bidang 04 KELISTRIKAN), dan tidak membahas las fusion (milik Buku 42–46 Teknik Produksi dan Manufaktur). Rujukan inti buku ini meliputi Groover (2020), O'Brien (2004), Kou (2020), AWS C3.4, AWS C3.5, ISO 9453:2020, dan ASTM D1002-10(2019).</p>

<p>Ringkasan arsitektur buku: 18 bab dan 91 subbab (Bab 1: 6 subbab; Bab 2–18: 5 subbab), memadukan perhitungan teknik mesin, contoh numerik terverifikasi, serta batas disiplin lintas buku.</p>

<ol>
<li>Bab 1: Peta Penyambungan Non-Fusion dan Batas Termal (6 subbab)</li>
<li>Bab 2: Fisika Pembasahan, Sudut Kontak, dan Aliran Kapiler (5 subbab)</li>
<li>Bab 3: Metalurgi Antarmuka Brazing dan Lapisan Intermetalik (5 subbab)</li>
<li>Bab 4: Logam Pengisi Brazing Perak, Tembaga-Fosfor, dan Baja/Nikel (5 subbab)</li>
<li>Bab 5: Fluks, Atmosfer Pelindung, dan Kontrol Oksida Brazing (5 subbab)</li>
<li>Bab 6: Torch Brazing dan Induction Brazing (5 subbab)</li>
<li>Bab 7: Furnace Brazing, Dip Brazing, dan Brazing Vakum (5 subbab)</li>
<li>Bab 8: Desain Sambungan Brazing dan Perhitungan Kekuatan (5 subbab)</li>
<li>Bab 9: Paduan Soft Solder dan Sistem Bebas Timbal (ISO 9453:2020) (5 subbab)</li>
<li>Bab 10: Fluks Soldering, Profil Termal, dan Antarmuka Bidang 04 (5 subbab)</li>
<li>Bab 11: Klasifikasi Perekat Struktural Mekanik (5 subbab)</li>
<li>Bab 12: Persiapan Permukaan dan Kinerja Adesif (5 subbab)</li>
<li>Bab 13: Mekanika Sambungan Overlap Perekat (Volkersen dan ASTM D1002) (5 subbab)</li>
<li>Bab 14: Geometri Sambungan Perekat dan Pencegahan Peel/Cleavage (5 subbab)</li>
<li>Bab 15: Aplikasi, Curing, dan Keselamatan Kerja Perekat (5 subbab)</li>
<li>Bab 16: Sambungan Hibrida Mekanik-Perekat (Bonded-Bolted dan Weldbonded) (5 subbab)</li>
<li>Bab 17: Pengujian, Inspeksi, dan Degradasi Layanan (5 subbab)</li>
<li>Bab 18: Seleksi Metode Non-Fusion Berdasarkan Suhu, Kekuatan, dan Biaya (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Penyambungan Non-Fusion dan Batas Termal</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan posisi brazing, soldering, dan perekat struktural di antara seluruh teknik penyambungan logam tanpa melelehkan logam induk, sekaligus menegaskan batas terhadap las fusion (Buku 42–46) dan penyolderan elektronik penuh (Bidang 04).</p>
  <details>
  <summary><h3>A. Taksonomi Penyambungan Non-Fusion vs Las Fusion</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pembeda fisik utama berdasarkan pelelehan logam induk dan suhu likuidus bahan pengisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan proses penyambungan ke dalam kategori las fusion, brazing, soldering, atau perekat struktural berdasarkan suhu proses dan mekanisme ikatan.</p>
  <h4>Poin bahasan</h4><p>Definisi AWS dan ISO untuk brazing (likuidus bahan pengisi di atas 450 °C) dan soldering (di bawah 450 °C); karakter ikatan metalurgi tanpa pelelehan logam induk; ikatan kimia-fisik perekat polimer; pohon keputusan awal antara proses termal dan nontermal.</p>
  <h4>Definisi &amp; notasi</h4><p>T_L adalah suhu likuidus bahan pengisi (°C atau K); T_S adalah suhu solidus logam induk (°C); batas transisi klasik brazing–soldering ditetapkan pada T_L = 450 °C menurut Groover (2020) dan O'Brien (2004). Suhu homolog θ_H = T_L / T_S dalam skala Kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi mengikuti syarat ganda: untuk brazing, T_L ≥ 450 °C sekaligus T_L &lt; T_S logam induk; untuk soldering, T_L &lt; 450 °C dan T_L &lt; T_S; untuk perekat struktural, tidak ada pelelehan logam dan ikatan terjadi lewat polimerisasi/pengeringan pada rentang suhu kamar hingga sekitar 180 °C (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batas 450 °C setara dengan 723.15 K atau 842.0 °F. Untuk paduan perak dengan T_L = 650 °C (923,15 K) yang menyambung tembaga (T_S = 1085 °C = 1358,15 K), suhu homolognya θ_H = 923,15 / 1358,15 = 0.680. Karena T_L ≥ 450 °C dan θ_H &lt; 1,0, proses ini tergolong brazing. Latihan: Tentukan kategori proses untuk paduan Sn96,5Ag3,0Cu0,5 (T_L ≈ 220 °C) pada terminal kuningan (T_S ≈ 900 °C) dan hitung θ_H.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika busur, kolam las, dan metalurgi zona fusi las (milik Buku 42–46) maupun sintesis kimia resin perekat (milik rumpun Polimer, Keramik, dan Komposit).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan klasifikasi bagi Bab 2 (pembasahan kapiler) hingga Bab 18 (seleksi metode terpadu).</p>
  <h4>Kesalahan umum</h4><p>Menyebut brazing sebagai 'las kuningan' secara keliru padahal logam induk sama sekali tidak meleleh dalam brazing murni.</p>
  </details>
  <details>
  <summary><h3>B. Batas Cakupan Terhadap Las Fusion dan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan antarmuka materi dengan Buku 42–46 (las fusion), Bidang 04 (elektronika), dan Material dan Metalurgi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan referensi buku lain yang tepat saat menghadapi masalah kolam las, diagram fasa paduan kompleks, atau standar perakitan PCB.</p>
  <h4>Poin bahasan</h4><p>Perbedaan braze welding (non-kapiler) vs brazing (kapiler); batas serah terima soldering mekanik ke Bidang 04 untuk IPC-A-610 dan keandalan PCB; batas pembahasan polimer yang hanya meninjau performa mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Braze welding adalah penyambungan logam pengisi di atas 450 °C yang mengendap pada alur sambungan tanpa aksi kapiler dominan; capillary brazing memanfaatkan celah sempit c (umumnya 0,025–0,20 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemilahan cepat: (1) periksa apakah logam induk meleleh; (2) periksa apakah celah sambungan mengisi lewat gaya kapiler; (3) periksa apakah fungsi utama sambungan adalah jalur arus mikroelektronika atau beban mekanik/kedap fluida (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan rangka sepeda krom-moli yang menggunakan pengisi perak di dalam lug dengan celah 0,08 mm dikerjakan secara capillary brazing (tercakup di buku ini), sedangkan pengisian alur las SMAW baja karbon masuk ke Buku 42–46. Latihan: Kelompokkan 3 kasus nyata (pipa HVAC tembaga, sambungan IC SMT di PCB, dan bodi mobil perekat epoksi) ke cakupan buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kimia pengawet amina/isiosianat, korosi elektrokimia lanjut, dan desain sirkuit cetak dikeluarkan dari buku ini.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas dari Bab 1.A dan merujuk ke Bab 10.E saat menyentuh antarmuka solder elektrik-mekanik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap standar penerimaan las fusion ISO 5817 berlaku langsung bagi sambungan perekat atau brazing kapiler tanpa penyesuaian.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Rentang Suhu Proses dan Distorsi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa proses non-fusion unggul dalam menjaga presisi dimensi dan sifat logam induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan risiko distorsi termal dan perubahan struktur mikro antara brazing, soldering, dan perekat terhadap suhu layanan.</p>
  <h4>Poin bahasan</h4><p>Spektrum suhu proses 20–1200 °C; efek panas terhadap logam peka perlakuan panas; ekspansi termal diferensial saat menyambung logam tak sejenis.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan termal linier bebas ε_th = α · ΔT, dengan α koefisien muai panjang (1/K) dan ΔT beda suhu dari suhu kamar ke suhu proses (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi distorsi awal: (1) hitung ΔT untuk masing-masing logam induk; (2) bandingkan ε_th = α · ΔT pada panjang sambungan L; (3) periksa apakah suhu proses melampaui suhu temper atau penuaan (aging) material (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat aluminium 6061-T6 (α = 23,6 × 10⁻⁶ /K) dipanaskan untuk perekat epoksi pada ΔT = 100 K memiliki ε_th = 2,36 × 10⁻³ (0,236%), sedangkan saat dipanaskan mendekati 580 °C (ΔT = 555 K) untuk brazing, ε_th melonjak menjadi 13,1 × 10⁻³ dan berpotensi menghilangkan sifat T6. Latihan: Hitung selisih perpindahan termal pada L = 200 mm antara baja tahan karat 304 (α = 17,2 × 10⁻⁶ /K) dan tembaga (α = 16,5 × 10⁻⁶ /K) untuk brazing 700 °C.</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan sisa tiga dimensi berbasis elemen hingga dibahas di rumpun mekanika lanjut, bukan di bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan suhu proses pada Bab 4 (logam pengisi) dan Bab 18 (seleksi akhir).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan α saat mendinginkan sambungan keramik–logam sehingga terjadi retak getas pascabrazing.</p>
  </details>
  <details>
  <summary><h3>D. Energi Ikatan, Gaya Geser, dan Karakter Mekanisme Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kekuatan kohesif logam pengisi, ikatan intermetalik, dan ikatan sekunder/kovalen perekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan orde besaran kekuatan geser dan mekanisme transfer beban pada brazing, soldering, dan perekat struktural.</p>
  <h4>Poin bahasan</h4><p>Orde kekuatan geser nominal: brazing (100–350 MPa pada desain optimal), soldering (15–55 MPa), perekat struktural (10–40 MPa); peran luas kontak A terhadap kapasitas beban F.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata τ_avg = F / A, dengan F gaya tarik aksial (N) dan A = b · L_o luas tumpang tindih (mm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan metode dengan tegangan izin berbeda, hitung luas tumpang tindih minimum A_min = F_req / τ_izin dan periksa kelayakannya terhadap ruang geometri rakitan (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu sambungan tumpang tindih memiliki lebar b = 25 mm dan memikul gaya geser F = 4,0 kN, dengan perekat epoksi τ_izin = 12 MPa diperlukan A_min = 4000 / 12 = 333,3 mm² (L_o ≥ 13,3 mm). Untuk brazing perak τ_izin = 120 MPa, secara teori cukup A_min = 33,3 mm², namun praktik memerlukan overlap ≥ 3t logam tertipis agar gagal di logam induk. Rasio luas perekat dibanding ASTM D1002 pada sampel 25 × 100 mm terhadap 25 × 12,7 mm adalah 7.87. Latihan: Tentukan L_o minimum untuk beban 6,5 kN dengan lebar 30 mm pada soldering τ_izin = 18 MPa.</p>
  <h4>Batas Cakupan</h4><p>Distribusi tegangan puncak shear-lag yang tidak merata baru dimodelkan rinci pada Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat dasar Bab 1.A dengan perhitungan desain Bab 8 (brazing) dan Bab 13 (perekat).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sambungan non-fusion lemah hanya karena angka tegangan geser perekat lebih kecil daripada baja karbon.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Awal Volume Pengisi pada Sambungan Tubular dan Lap</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan cepat kebutuhan bahan pengisi untuk perencanaan biaya dan pencegahan kekurangan filler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung volume dan massa teoritis bahan pengisi brazing/soldering untuk sambungan pipa konsentris.</p>
  <h4>Poin bahasan</h4><p>Volume celah kapiler; faktor penyusutan dan filet tepi; massa jenis tipikal paduan perak (~9,4 g/cm³) dan tembaga-fosfor (~8,0 g/cm³).</p>
  <h4>Definisi &amp; notasi</h4><p>V_filler ≈ π · D · L_o · c · (1 + k_f), dengan D diameter luar pipa dalam (mm), L_o panjang masuk (mm), c celah radial (mm), dan k_f faktor tambahan filet (biasanya 0,2–0,4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke massa dalam gram: m = (V_filler / 1000) · ρ, dengan V_filler dalam mm³ dan ρ dalam g/cm³. Gunakan faktor keamanan konsumsi 1,15–1,25 untuk kehilangan akibat pemotongan dan oksidasi permukaan (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa tembaga D = 25 mm, L_o = 15 mm, celah radial c = 0,10 mm, tanpa faktor filet memiliki volume celah V = π × 25 × 15 × 0,10 = 117.8 mm³ (0.118 cm³). Untuk pengisi perak ρ = 9,4 g/cm³, massa teoritisnya m = 1.11 g; dengan tambahan filet 30% menjadi 1.44 g per sambungan. Latihan: Hitung massa pengisi untuk 50 sambungan pipa D = 19,05 mm, L_o = 12,7 mm, c = 0,075 mm, dan k_f = 0,25 memakai paduan ρ = 8,0 g/cm³.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan aliran berlebih (over-penetration) ke dalam rongga pipa akibat gravitasi atau overheating.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar estimasi biaya bahan pada Bab 4 (logam pengisi) dan Bab 18 (LCC).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selisih diameter (celah diametral) langsung sebagai celah radial sehingga kebutuhan filler terhitung dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip Keselamatan Umum Proses Non-Fusion</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bahaya utama asap logam, fluks korosif, pelarut mudah terbakar, dan paparan VOC sebelum masuk ke detail proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber bahaya kesehatan dan keselamatan kerja utama pada area brazing, soldering, dan perekatan industri.</p>
  <h4>Poin bahasan</h4><p>Bahaya kadmium pada paduan perak lama; asap seng/timah; uap fluks fluorida/klorida; bahaya kebakaran pelarut pembersih dan gas bakar torch; ventilasi lokal (LEV).</p>
  <h4>Definisi &amp; notasi</h4><p>TLV-TWA (Threshold Limit Value – Time Weighted Average) menyatakan batas paparan rata-rata 8 jam kerja (mg/m³ atau ppm); laju ekstraksi lokal Q_LEV (m³/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian risiko hierarkis: (1) eliminasi bahan berbahaya (ganti filler ber-kadmium ke seri BAg bebas Cd); (2) substitusi solder timbal ke bebas timbal sesuai ISO 9453:2020; (3) rekayasa ventilasi LEV; (4) APD pernapasan dan mata (Groover, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang kerja bengkel berukuran 6 m × 5 m × 3 m (V = 90 m³) membutuhkan pergantian udara minimum 10 ACH untuk penanganan pelarut pembersih ringan, sehingga laju aliran udara minimum Q = 90 × 10 = 900 m³/jam. Latihan: Jika tangki pembersih terbuka menghasilkan emisi pelarut di area meja 1,2 m × 0,6 m dan kecepatan tangkap minimum LEV adalah 0,5 m/s, hitung debit hisap minimum dalam m³/jam.</p>
  <h4>Batas Cakupan</h4><p>Protokol K3 spesifik bahan kimia perekat dibahas terfokus pada Bab 15.E dan tidak menggantikan SDS pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebijakan keselamatan Bab 1 dengan Bab 5 (fluks), Bab 9 (solder bebas timbal), dan Bab 15 (K3 perekat).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kipas angin ruangan umum untuk mengusir asap brazing fluorida alih-alih ekstraksi lokal di sumber.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Pembasahan, Sudut Kontak, dan Aliran Kapiler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik di balik naiknya logam pengisi cair atau mengalirnya perekat basah ke dalam celah sambungan melalui tegangan permukaan dan hukum aliran kapiler.</p>
  <details>
  <summary><h3>A. Persamaan Young dan Kriteria Pembasahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keseimbangan energi antar-muka padat, cair, dan gas/fluks yang menentukan apakah pengisi mau membasahi substrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menginterpretasikan sudut kontak kesetimbangan θ berdasarkan tegangan antarmuka γ_sv, γ_sl, dan γ_lv.</p>
  <h4>Poin bahasan</h4><p>Tegangan permukaan γ_lv; energi permukaan substrat γ_sv; energi antarmuka padat-cair γ_sl; kondisi wetting (θ &lt; 90°) vs non-wetting (θ &gt; 90°) vs penyebaran sempurna (θ → 0°).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Young: cos θ = (γ_sv − γ_sl) / γ_lv, satuan γ dalam N/m atau J/m². Pembasahan baik untuk brazing umumnya menuntut θ &lt; 30°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pembasahan: (1) pastikan lapisan oksida disingkirkan agar γ_sv logam murni tinggi; (2) pilih fluks/atmosfer yang menurunkan γ_lv dan γ_sl; (3) uji sebaran tetes (sessile drop) pada suhu proses (Kou, 2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika baja bersih memiliki γ_sv = 1,45 N/m, γ_sl = 0,66 N/m, dan pengisi cair memiliki γ_lv = 0,85 N/m, maka cos θ = (1,45 − 0,66) / 0,85 = 0.929, sehingga θ = 21.7°. Karena θ &lt; 30°, pembasahan sangat baik. Latihan: Hitung sudut kontak baru jika oksida tipis menurunkan γ_sv menjadi 0,90 N/m dengan γ_sl dan γ_lv tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika pembasahan reaktif non-kesetimbangan akibat pelarutan cepat substrat.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis bagi kebutuhan pembersihan permukaan Bab 5 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka menaikkan suhu setinggi mungkin selalu memperbaiki pembasahan, padahal penguapan unsur aktif dan oksidasi justru memperburuk θ.</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan Kapiler dan Tekanan Laplace pada Celah Sempit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri celah sambungan h dengan kemampuan logam cair melawan gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan kapiler ΔP dan tinggi kenaikan kesetimbangan h_eq pada sambungan pelat sejajar.</p>
  <h4>Poin bahasan</h4><p>Tekanan Laplace; pengaruh kerapatan cairan ρ; peran gravitasi pada pengisian vertikal; alasan mengapa celah brazing terlalu lebar gagal menarik filler.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua pelat sejajar berjarak celah h: ΔP = (2 · γ_lv · cos θ) / h, dan tinggi kenaikan kapiler kesetimbangan H_cap = (2 · γ_lv · cos θ) / (ρ · g · h), dengan g = 9,81 m/s².</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan SI murni: h dalam meter (100 µm = 10⁻⁴ m), γ_lv dalam N/m, ρ dalam kg/m³. Verifikasi bahwa H_cap jauh lebih besar dari panjang overlap L_o bila pengisian dilakukan melawan gravitasi (Kou, 2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengisi brazing cair (γ_lv = 0,85 N/m, ρ = 8400 kg/m³, θ = 22°) di dalam celah h = 0,05 mm (5 × 10⁻⁵ m) menghasilkan tekanan kapiler ΔP = 31.5 kPa dan tinggi kenaikan teoritis H_cap = 382.6 mm. Jika celah diperlebar menjadi 0,5 mm, H_cap turun menjadi sepersepuluhnya (38.3 mm). Latihan: Hitung H_cap untuk solder cair (γ_lv = 0,50 N/m, ρ = 7400 kg/m³, θ = 25°) pada celah 0,08 mm.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan celah seragam tanpa sumbatan gelembung gas atau terak fluks.</p>
  <h4>Keterkaitan</h4><p>Memandu penentuan toleransi celah desain sambungan brazing pada Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan eksentrisitas pipa di dalam soket sehingga satu sisi berjarak 0,02 mm dan sisi berlawanan 0,25 mm.</p>
  </details>
  <details>
  <summary><h3>C. Kinetika Pengisian Aliran Kapiler (Persamaan Washburn)</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan waktu yang dibutuhkan cairan untuk menembus seluruh panjang overlap L_o.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pengisian kapiler t sebagai fungsi panjang L_o, celah h, dan viskositas μ.</p>
  <h4>Poin bahasan</h4><p>Hukum Poiseuille dalam celah paralel; dinamika Washburn; peran viskositas terhadap suhu (hubungan Arrhenius); risiko pembekuan dini (premature solidification).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengisian celah sejajar mendatar: t = (3 · μ · L_o²) / (h · γ_lv · cos θ), dengan μ viskositas dinamis (Pa·s), L_o panjang penetrasi (m), dan h celah (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa t lebih kecil daripada waktu dwell/soaking pada suhu di atas likuidus. Bila celah h terlalu rapat, viskositas dan hambatan aliran membuat waktu pengisian memanjang kuadratis terhadap L_o (Kou, 2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk L_o = 12 mm (0,012 m), h = 0,08 mm (8 × 10⁻⁵ m), μ = 0,004 Pa·s, γ_lv = 0,80 N/m, dan θ = 20°, waktu pengisian teoritis adalah t = 0.029 detik. Jika L_o digandakan menjadi 24 mm, waktu pengisian naik menjadi 4× lipat (0.115 detik). Latihan: Hitung waktu pengisian bila viskositas meningkat menjadi 0,010 Pa·s akibat suhu sedikit turun di dekat solidus.</p>
  <h4>Batas Cakupan</h4><p>Model Washburn mengabaikan pengaruh gravitasi dan perubahan komposisi/viskositas akibat pelarutan logam induk.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan lamanya waktu tahan (soaking) pada Bab 6 (induksi) dan Bab 7 (tungku).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan celah nol (press fit ketat) dengan harapan sambungan paling kuat, padahal cairan tidak dapat mengalir masuk.</p>
  </details>
  <details>
  <summary><h3>D. Kekasaran Permukaan dan Efek Wenzel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tekstur permesinan membantu atau justru menghambat aliran pembasahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh kekasaran permukaan R_a dan arah goresan terhadap pembasahan efektif.</p>
  <h4>Poin bahasan</h4><p>Faktor kekasaran Wenzel r; alur mikro sejajar arah aliran vs tegak lurus aliran; perangkap udara (air pocket) pada perekat kental.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Wenzel: cos θ* = r · cos θ, dengan r = A_aktual / A_proyeksi ≥ 1 dan θ* sudut kontak tampak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk brazing, pertahankan kekasaran moderat sekitar R_a 0,8–3,2 µm agar alur mikro membantu kapiler tanpa menjebak fluks. Untuk perekat struktural, gunakan kekasaran terarah untuk interlock mekanik dan hindari lembah terlalu tajam bagi resin viskositas tinggi (Kou, 2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika logam dasar hidrofilik/wettable memiliki θ = 30° (cos θ = 0,866) dan perlakuan permukaan menaikkan faktor Wenzel ke r = 1,12, maka cos θ* = 1,12 × 0,866 = 0.970, sehingga θ* = 14.1° (semakin membasahi). Latihan: Jelaskan secara kuantitatif apa yang terjadi jika θ awal 105° diberi kekasaran r = 1,2.</p>
  <h4>Batas Cakupan</h4><p>Bila udara terjebak di dasar alur (rezim Cassie-Baxter), pembasahan efektif justru turun drastis.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan prosedur persiapan permukaan perekat pada Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengilapkan permukaan brazing sehalus cermin atau sebaliknya membiarkan permukaan terlalu kasar hingga menahan kantong fluks.</p>
  </details>
  <details>
  <summary><h3>E. Energi Permukaan Substrat Polimer vs Logam dan Uji Wetting</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani perbedaan karakter pembasahan logam berenergi tinggi terhadap perekat pada plastik/komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tegangan permukaan kritis γ_c antar-substrat dan menerapkan uji sebar praktis sebelum produksi.</p>
  <h4>Poin bahasan</h4><p>Energi permukaan tinggi (logam &gt; 500 mN/m) vs rendah (PP/PE ~29–31 mN/m); syarat γ_perekat ≤ γ_substrat; uji water-break dan dyne pen.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat penyebaran spontan sederhana: γ_sv − γ_lv − γ_sl ≥ 0, atau pendekatan praktis γ_perekat &lt; tegangan permukaan kritis substrat γ_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bengkel: (1) bersihkan permukaan; (2) lakukan water-break test — film air mulus bertahan ≥ 30 detik menandakan bebas minyak; (3) untuk plastik, verifikasi dengan dyne pen sesuai ambang minimum 38–42 mN/m sebelum perekatan struktural (Kou, 2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perekat epoksi dengan γ_lv ≈ 40 mN/m membasahi baja bersih (γ_sv tinggi) tetapi membentuk tetesan bulat pada polipropilena (γ_c ≈ 30 mN/m) kecuali diberi perlakuan plasma/korona untuk menaikkan γ_c di atas 42 mN/m. Latihan: Mengapa aluminium anodized yang baru dibilas mudah lulus uji water-break tetapi gagal bila disentuh jari?</p>
  <h4>Batas Cakupan</h4><p>Kajian kimia gugus fungsi plasma dibahas pada rumpun material polimer, bukan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kendali mutu permukaan pada Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perekatan epoksi langsung pada permukaan yang gagal uji water-break hanya karena tampak bersih secara visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metalurgi Antarmuka Brazing dan Lapisan Intermetalik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada fenomena mikroskopik saat logam pengisi cair bertemu logam induk padat: difusi, pelarutan, pertumbuhan senyawa intermetalik (IMC), dan erosi.</p>
  <details>
  <summary><h3>A. Difusi Keadaan Padat dan Kinetika Pertumbuhan Lapisan Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tebal zona difusi dan lapisan intermetalik sebagai fungsi suhu dan waktu tahan brazing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi ketebalan zona difusi x menggunakan hukum Fick kedua dan mengendalikan waktu tahan (dwell time).</p>
  <h4>Poin bahasan</h4><p>Koefisien difusi D(T); pertumbuhan parabolik terhadap waktu √t; perbedaan ketebalan lapisan yang memberi ikatan kuat vs lapisan getas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan jarak difusi karakteristik: x ≈ 2 · √(D · t), dengan D koefisien difusi (m²/s) dan t waktu (s). Hubungan suhu: D = D₀ · exp(−Q / (R · T)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan waktu tahan t sesingkat mungkin yang masih menjamin pengisian kapiler penuh dan pembasahan menyeluruh untuk membatasi ketebalan lapisan antarmuka (Kou, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika koefisien difusi efektif unsur brazing ke logam induk adalah D = 2,5 × 10⁻¹⁴ m²/s selama t = 600 s (10 menit), maka tebal zona difusi x ≈ 2 × √(2,5 × 10⁻¹⁴ × 600) = 7.75 µm. Latihan: Hitung waktu maksimum t (dalam detik) agar ketebalan lapisan tidak melampaui 10 µm bila D = 1,0 × 10⁻¹⁴ m²/s (jawaban eksak: 2500 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan diagram fasa terner/kuarterner secara detail (lihat Kou, 2020 atau rumpun Metalurgi Fisik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan profil termal tungku Bab 7 dengan kualitas mekanik sambungan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menahan suhu brazing terlalu lama untuk 'memastikan matang' padahal justru menumbuhkan zona getas berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan Senyawa Intermetalik (IMC) dan Efek Kegetasan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan IMC menjadi kunci ikatan dan kapan ia berubah menjadi bidang retak getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai risiko kegetasan IMC pada kombinasi logam seperti baja–tembaga, aluminium–baja, atau solder Sn–Cu.</p>
  <h4>Poin bahasan</h4><p>IMC tipis kontinu (1–5 µm) sebagai bukti ikatan metalurgi; retak transgranular pada IMC tebal (&gt; 10–15 µm); penggunaan barrier layer nikel atau perak.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan kritis k_c merupakan ambang empiris ketahanan impak/geser antarmuka (µm); laju pertumbuhan parabolik x = k · √t dengan k konstanta laju (µm/s⁰·⁵).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi metalografi: (1) potong melintang sambungan; (2) ukur ketebalan IMC rata-rata dan maksimum di 5 lokasi; (3) bandingkan dengan batas spesifikasi pabrikan (umumnya ≤ 5 µm untuk layanan getaran/kejut) (Kou, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu sambungan brazing dengan k = 0,25 µm/s⁰·⁵, menahan 64 s memberi x = 0,25 × 8 = 2,0 µm (aman), tetapi menahan 10 menit (600 s) memberi x = 0,25 × 24,49 = 6,12 µm (mulai menurunkan ketahanan impak). Latihan: Berapa waktu tahan maksimum agar x ≤ 4,0 µm jika k = 0,25 µm/s⁰·⁵?</p>
  <h4>Batas Cakupan</h4><p>Kinetika nukleasi fasa spesifik Fe-Al atau Cu-Sn secara kristalografi dibahas di Metalurgi Fisik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan untuk membandingkan IMC soldering Cu₆Sn₅/Cu₃Sn pada Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sambungan dengan lapisan IMC sangat tebal selalu lebih kuat padahal ketangguhan retaknya turun tajam.</p>
  </details>
  <details>
  <summary><h3>C. Erosi Logam Induk oleh Pengisi Cair</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penipisan dinding pipa tipis akibat pelarutan berlebihan oleh logam pengisi agresif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko erosi (base metal dissolution), terutama pada baja tahan karat tipis dengan pengisi nikel-boron/fosfor.</p>
  <h4>Poin bahasan</h4><p>Mekanisme disolusi; pengaruh overheating dan rasio volume filler/logam induk; peran celah berlebih yang memperparah pengikisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase penipisan dinding E% = (Δt_dinding / t_awal) × 100%, dengan Δt_dinding pengurangan ketebalan lokal (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan erosi: (1) kurangi jumlah filler berlebih; (2) batasi puncak suhu 15–30 °C di atas likuidus; (3) percepat pemanasan dan pendinginan pada area sambungan dinding tipis (Kou, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja tahan karat tebal t_awal = 0,80 mm yang mengalami erosi lokal Δt = 0,16 mm di bibir soket mengalami penipisan E% = (0,16 / 0,80) × 100% = 20,0%. Pada aplikasi tekanan tinggi, hal ini menurunkan kekuatan meledak secara langsung. Latihan: Hitung tebal sisa dinding jika pipa 1,2 mm mengalami erosi 12%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan CFD pengikisan fluida termal di dalam tungku.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemilihan paduan BNi dan BCuP pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kawat filler ekstra di bagian luar soket pada pipa tipis karena mengira filet besar menambah keamanan.</p>
  </details>
  <details>
  <summary><h3>D. Solidifikasi Isotermal (TLP) pada Brazing Presisi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep difusi unsur penurun titik leleh (depressant) seperti boron atau silikon agar suhu leleh ulang naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat transient liquid phase (TLP) bonding untuk komponen bersuhu layanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Peran melting point depressant (B, Si, P); homogenisasi komposisi selama hold time; keunggulan remelt temperature yang lebih tinggi dari suhu brazing awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas difusi homogenisasi t_h ∝ (c / 2)² / D, dengan c lebar celah (m) dan D koefisien difusi depressant pada suhu brazing (m²/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur TLP dasar: (1) kendalikan celah sangat tipis (10–30 µm); (2) tahan pada suhu isotermal hingga depressant berdifusi ke logam induk; (3) verifikasi kenaikan suhu remelt lewat uji DSC atau uji panas (Kou, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperkecil celah c dari 50 µm menjadi 25 µm memangkas waktu homogenisasi isotermal sebesar faktor (50/25)² = 4× lebih singkat. Latihan: Jika c = 30 µm membutuhkan 120 menit pada suhu tertentu, berapa estimasi waktu pada c = 15 µm dengan D konstan?</p>
  <h4>Batas Cakupan</h4><p>Kajian termo-kinetika paduan super nikel dirgantara tingkat lanjut hanya disinggung konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pilihan brazing vakum ber-siklus panjang pada Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh sambungan brazing vakum otomatis mampu dipakai ulang pada suhu yang sama dengan suhu brazingnya.</p>
  </details>
  <details>
  <summary><h3>E. Rongga Penyusutan, Inklusi Fluks, dan Retak Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cacat antarmuka utama yang bersumber dari metalurgi pembekuan dan residu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cacat shrinkage void, flux entrapment, dan retak akibat beda ekspansi termal.</p>
  <h4>Poin bahasan</h4><p>Rentang pembekuan lebar (mushy zone) vs sempit; gerak relatif bagian saat membeku; jebakan fluks di sambungan buntu (blind joint).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih suhu leleh ΔT_sl = T_L − T_S; paduan eutektik memiliki ΔT_sl ≈ 0 °C sehingga risiko liquation dan hot tearing minimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi dan pencegahan: (1) rancang lubang ventilasi pada sambungan buntu; (2) jaga jig tetap kaku sampai suhu turun jauh di bawah solidus T_S; (3) pilih paduan ber-ΔT_sl sempit untuk celah presisi (Kou, 2020; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paduan pengisi dengan T_S = 620 °C dan T_L = 710 °C memiliki rentang mushy ΔT_sl = 90 °C, jauh lebih rentan terhadap gangguan getaran saat pendinginan dibandingkan paduan hampir eutektik (T_S = 645 °C, T_L = 655 °C, ΔT_sl = 10 °C). Latihan: Bandingkan risiko cacat penyusutan kedua paduan tersebut untuk sambungan celah sempit 0,04 mm.</p>
  <h4>Batas Cakupan</h4><p>Standar NDT dan klasifikasi cacat las fusion terperinci ada di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dengan kontrol fluks Bab 5 dan pengujian sambungan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan pipa sebelum filler benar-benar membeku di bawah solidus sehingga menghasilkan sambungan keruh dan retak mikro.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Logam Pengisi Brazing Perak, Tembaga-Fosfor, dan Baja/Nikel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pemilihan keluarga logam pengisi berdasarkan standar AWS A5.8 / ISO 17672, rentang leleh, kesesuaian logam induk, dan risiko unsur paduan seperti fosfor atau kadmium.</p>
  <details>
  <summary><h3>A. Paduan Perak Seri BAg (Bebas Kadmium vs Lama)</h3></summary>
  <p><strong>Catatan:</strong> Membahas komposisi, rentang solidus-likuidus, dan alasan industri beralih ke seri BAg bebas kadmium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih logam pengisi seri BAg yang sesuai untuk baja tahan karat, tembaga, kuningan, dan logam karbida.</p>
  <h4>Poin bahasan</h4><p>Paduan BAg-1/BAg-1a (mengandung Cd, beracun) vs BAg-5, BAg-7, BAg-24 (bebas Cd); peran Zn dan Sn menurunkan titik leleh; peran Ni menambah ketahanan korosi celah pada stainless.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu brazing tipikal T_b = T_L + (20 hingga 50 °C); celah diametral rekomendasi biasanya 0,05–0,15 mm (radial 0,025–0,075 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) tolak paduan ber-kadmium untuk keamanan K3 dan kepatuhan RoHS; (2) periksa kebutuhan warna dan ketahanan korosi; (3) pastikan suhu brazing tidak melebihi batas temper logam induk (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada paduan BAg-7 (56Ag–22Cu–17Zn–5Sn, bebas Cd) dengan T_S ≈ 618 °C dan T_L ≈ 652 °C, jendela suhu kerja brazing adalah 672–702 °C. Paduan BCuP tertentu memiliki rentang ΔT = 60 °C (645–705 °C), lebih lebar dari BAg-7 (34 °C). Latihan: Jika BAg-24 memiliki T_L = 705 °C, tentukan rentang suhu brazing rekomendasi untuk benda kerja baja tahan karat.</p>
  <h4>Batas Cakupan</h4><p>Daftar komposisi kimia lengkap seluruh kelas AWS A5.8 dirujuk langsung ke standar atau O'Brien (2004).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 4.B (tembaga-fosfor) dan Bab 5 (pemilihan fluks perak).</p>
  <h4>Kesalahan umum</h4><p>Memakai BAg-1 karena suhu lelehnya rendah tanpa menyadari bahaya uap kadmium yang sangat toksik bagi operator.</p>
  </details>
  <details>
  <summary><h3>B. Paduan Tembaga-Fosfor Seri BCuP dan Larangan pada Baja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sifat self-fluxing fosfor pada tembaga dan bahaya kegetasan parah bila dipakai pada paduan besi atau nikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seri BCuP pada sambungan HVAC/pipa tembaga secara benar dan menghindari kontaminasi besi/nikel.</p>
  <h4>Poin bahasan</h4><p>Kandungan P (5–7,5%); mekanisme reduksi oksida tembaga oleh fosfor membentuk terak fosfat cair; pengaruh penambahan Ag (2%, 5%, 15%) terhadap daktilitas dan gap-filling.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keras kompatibilitas: BCuP HANYA untuk Cu–Cu (tanpa fluks) dan Cu–kuningan/perunggu (dengan fluks); DILARANG untuk baja, stainless, atau paduan nikel karena membentuk fosfida rapuh (Fe₃P, Ni₃P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi HVAC: (1) gunakan BCuP-2 (0% Ag) untuk celah ketat Cu–Cu murah; (2) gunakan BCuP-3 (5% Ag) atau BCuP-5 (15% Ag) saat celah agak lebar atau butuh ketahanan getaran tinggi (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan pipa Cu–Cu D = 19,05 mm, L_o = 12,7 mm, c = 0,075 mm memiliki volume celah V = 57.0 mm³. Dengan massa jenis BCuP-5 ρ ≈ 8,0 g/cm³, kebutuhan teoritisnya hanya 0.46 g per sambungan (sebelum faktor filet 1,3). Latihan: Jelaskan mengapa teknisi yang menyambung pipa tembaga ke nipple baja menggunakan BCuP-5 pasti mengalami patah getas saat uji getar.</p>
  <h4>Batas Cakupan</h4><p>Detail diagram fasa Cu–P dibahas pada literatur metalurgi khusus (O'Brien, 2004).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 3.B (IMC rapuh) dan menjadi dasar studi kasus HVAC Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghemat biaya dengan memakai batang BCuP sisa untuk mem-brazing braket baja karbon.</p>
  </details>
  <details>
  <summary><h3>C. Pengisi Tembaga Murni (BCu) dan Nikel (BNi) untuk Baja/Tungku</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan aplikasi suhu tinggi dengan pengisi BCu di atmosfer reduktor serta BNi untuk ketahanan korosi/panas ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih BCu untuk furnace brazing baja karbon dan BNi untuk komponen tahan panas seperti penukar panas stainless.</p>
  <h4>Poin bahasan</h4><p>BCu-1 (titik leleh ~1083 °C, celah sangat sempit 0–0,05 mm); BNi-2/BNi-5 (tahan oksidasi dan korosi, mengandung Cr, Si, B); peran celah tipis mencegah fasa getas sentral.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi celah BCu: c ≤ 0,05 mm (bahkan press-fit ringan 0–0,025 mm) karena tembaga cair sangat encer di atas 1100 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) periksa apakah tungku mampu mencapai 1120 °C dengan atmosfer H₂/vakum bebas oksigen; (2) untuk komponen turbin/penukar panas korosif, pilih BNi bebas boron jika erosi dinding tipis menjadi kendala (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja karbon berdinding 2,0 mm disambung dalam tungku sabuk pada 1120 °C dengan pasta BCu-1 pada celah radial 0,02 mm. Karena suhu jauh di atas titik leleh Cu (1083 °C), viskositas sangat rendah memungkinkan pengisian kapiler penuh tanpa fluks. Latihan: Mengapa celah 0,20 mm membuat BCu-1 gagal mengisi atau menghasilkan sambungan berongga?</p>
  <h4>Batas Cakupan</h4><p>Kualifikasi prosedur brazing dirgantara AWS C3.7 berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 7 (furnace &amp; vacuum brazing).</p>
  <h4>Kesalahan umum</h4><p>Memilih celah BCu sebesar celah brazing perak (0,10 mm) sehingga pengisi mengalir keluar dari sambungan.</p>
  </details>
  <details>
  <summary><h3>D. Rentang Solidus-Likuidus dan Fenomena Liquation</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak lebar rentang leleh terhadap pemilihan metode pemanasan dan bentuk sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi risiko pemisahan fasa (liquation) pada paduan pengisi ber-rentang leleh lebar.</p>
  <h4>Poin bahasan</h4><p>Definisi T_S (solidus), T_L (likuidus), dan ΔT_sl; pemanasan lambat menyebabkan fasa bertitik leleh rendah mengalir dulu dan meninggalkan kerangka kaya logam bertitik leleh tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks lebar rentang leleh ΔT_sl = T_L − T_S. Klasifikasi praktis: sempit (≤ 20 °C), sedang (20–60 °C), lebar (&gt; 60 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kerja: (1) gunakan pemanasan cepat (induksi/torch terkendali) untuk paduan ΔT_sl lebar agar tidak terjadi liquation; (2) pilih paduan eutektik/sempit untuk preforms dalam furnace brazing ber-ramp lambat (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika paduan B memiliki T_S = 635 °C dan T_L = 718 °C, maka ΔT_sl = 83 °C (lebar). Bila laju pemanasan tungku hanya 5 °C/menit, waktu berada di zona mushy mencapai 83 / 5 = 16,6 menit — berisiko tinggi mengalami liquation. Latihan: Hitung waktu berada di zona mushy jika laju pemanasan dinaikkan menjadi 25 °C/menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva fraksi padat Scheil dari termodinamika paduan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa profil ramp tungku di Bab 7 harus diselaraskan dengan pilihan paduan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan paduan BAg ber-rentang leleh 100 °C pada tungku lambat tanpa mempertimbangkan pemisahan terak padat.</p>
  </details>
  <details>
  <summary><h3>E. Bentuk Pengisi: Batang, Kawat, Ring Preform, dan Pasta</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk fisik logam pengisi dengan volume produksi dan keterulangan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih format pengisi optimal untuk pekerjaan manual, semi-otomatis, hingga tungku massal.</p>
  <h4>Poin bahasan</h4><p>Rod/wire untuk hand-fed torch; ring/washer/foil preform untuk induksi &amp; tungku; paste (bubuk logam + binder + opsional fluks) untuk dispensing otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kandungan logam dalam pasta brazing tipikal: w_m = 70–90% massa logam, sisanya binder organik (10–30%). Massa logam m_m = m_pasta × w_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dosis produksi: hitung massa logam teoritis m_m dari Bab 1.E, lalu bagi dengan w_m untuk menetapkan setelan dispenser pasta per titik (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 1 sambungan membutuhkan 0,80 g paduan nikel murni dan pasta yang dibeli memiliki kandungan logam w_m = 82%, maka massa pasta yang harus didispens adalah m_pasta = 0,80 / 0,82 = 0,98 g. Latihan: Hitung massa total pasta per shift 8 jam jika laju produksi 120 unit/jam dengan kebutuhan logam 0,45 g/unit dan w_m = 78%.</p>
  <h4>Batas Cakupan</h4><p>Teknik pencampuran serbuk atomisasi gas berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan biaya operasional pada Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel berat dispenser pasta sama persis dengan berat logam teoritis sehingga sambungan kekurangan 15–25% pengisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fluks, Atmosfer Pelindung, dan Kontrol Oksida Brazing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana oksida penghalang pembasahan disingkirkan atau dicegah — baik melalui fluks kimia pada udara terbuka maupun atmosfer reduktor dan vakum di dalam tungku.</p>
  <details>
  <summary><h3>A. Kimia Fungsional Fluks Brazing dan Jendela Suhu Aktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran ganda fluks: melarutkan oksida logam induk dan melindungi permukaan selama pemanasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan rentang aktif fluks (seperti AWS FB3A, FB3C) dengan suhu solidus–likuidus logam pengisi.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi fluks AWS A5.31; komponen borat/fluorida/borat-asam; syarat suhu aktif bawah fluks &lt; T_S dan suhu aktif atas &gt; T_brazing.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tumpang tindih suhu: T_fluks,min ≤ (T_S − 50 °C) dan T_fluks,max ≥ (T_L + 50 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) identifikasi oksida tersulit (misal Cr₂O₃ pada stainless); (2) pastikan rentang aktif fluks mencakup seluruh jendela dari pemanasan awal hingga pembasahan; (3) perhatikan risiko pengeringan dini fluks (O'Brien, 2004; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika paduan perak bekerja pada T_S = 620 °C dan T_L = 655 °C, maka fluks ideal harus aktif dari paling tinggi 570 °C hingga sekurangnya 705 °C (misalnya fluks tipe FB3A dengan rentang 565–870 °C). Volume pasta fluks untuk pipa D = 22 mm, L_o = 14 mm, tebal olesan 0,05 mm (ρ ≈ 1,8 g/cm³) adalah sekitar 0.09 g. Latihan: Mengapa fluks FB3A tidak layak untuk BCu-1 yang dibrazing pada 1120 °C?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis kimia garam fluoroborat secara industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan wajib Bab 4 (logam pengisi) dan Bab 6 (pemanasan torch/induksi).</p>
  <h4>Kesalahan umum</h4><p>Memanaskan logam langsung sampai merah sebelum mengoleskan fluks sehingga oksida tebal kadung terbentuk.</p>
  </details>
  <details>
  <summary><h3>B. Pembersihan Residu Fluks dan Pencegahan Korosi Pascabrazing</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa residu fluks fluorida/klorida bersifat higroskopis dan memicu korosi celah bila dibiarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang urutan penghilangan residu fluks yang aman tanpa menyebabkan retak termal pada sambungan.</p>
  <h4>Poin bahasan</h4><p>Kelarutan fluks berbasis air panas (60–80 °C); waktu pendinginan sebelum quenching; uji kualitatif residu konduktivitas/pH.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pendinginan aman sebelum pencelupan air panas: tunggu hingga suhu sambungan turun di bawah T_S (umumnya &lt; 250–300 °C untuk baja/karbida) agar tidak memicu thermal shock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur standar: (1) biarkan sambungan membeku dan mendingin udara; (2) rendam/sikat dalam air panas 60–80 °C; (3) bilas air mengalir dan keringkan segera dengan udara tekan bebas minyak (O'Brien, 2004; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada komponen katup kuningan yang direndam air bilas 70 °C selama 5 menit, kelarutan residu borat jauh lebih cepat daripada air dingin 25 °C; bila konduktivitas air bilas akhir naik melebihi ambang pabrik (misal &gt; 50 µS/cm di atas air masuk), rendaman wajib diganti. Latihan: Sebutkan 2 cacat yang timbul bila rakitan baja–karbida langsung dicelup air dingin tepat setelah torch dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan air limbah kimia fluorida diatur dalam standar lingkungan industri terkait.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5.A dan mencegah kegagalan prematur pada Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kerak fluks kaca yang mengkilap bertindak sebagai pelapis tahan korosi permanen.</p>
  </details>
  <details>
  <summary><h3>C. Atmosfer Pelindung Gas Reduktor dan Titik Embun</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kekeringan gas hidrogen/nitrogen/amonia terdisosiasi yang diperlukan untuk mereduksi oksida krom atau besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan konsep titik embun (dew point) untuk menilai kelayakan atmosfer tungku tanpa fluks.</p>
  <h4>Poin bahasan</h4><p>Reaksi kesetimbangan oksidasi–reduksi logam/uap air; rasio p_H2O/p_H2; titik embun tipikal baja karbon vs baja tahan karat.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan kualitatif: semakin stabil oksida logam (seperti Cr₂O₃ pada stainless dibandingkan FeO), semakin rendah titik embun (semakin kering) yang disyaratkan pada suhu tertentu. Contoh urutan: baja karbon &lt; −20 °C, baja tahan karat &lt; −40 hingga −60 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi atmosfer: (1) ukur titik embun di keluaran tungku (bukan hanya di botol gas masuk); (2) pastikan tekanan positif ringan di tungku agar udara luar tidak tersedot masuk (O'Brien, 2004; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu tungku sabuk untuk baja tahan karat menampilkan titik embun −18 °C di zona keluar akibat kebocoran tirai gas. Walaupun cukup kering untuk baja karbon (target ≤ −20 °C nyaris tercapai), nilai ini gagal mereduksi Cr₂O₃ pada stainless yang memerlukan ≤ −45 °C sehingga filler menolak membasahi. Latihan: Mengapa titik embun wajib diukur sedekat mungkin dengan zona panas tungku?</p>
  <h4>Batas Cakupan</h4><p>Diagram Ellingham kuantitatif diturunkan secara termodinamika di buku metalurgi fisik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat operasional bagi Bab 7 (furnace brazing).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya kemurnian tabung gas pemasok tanpa memantau kebocoran kelembapan pada tirai tungku.</p>
  </details>
  <details>
  <summary><h3>D. Brazing Vakum dan Tekanan Uap Unsur Paduan</h3></summary>
  <p><strong>Catatan:</strong> Membahas tingkat kevakuman yang dibutuhkan dan risiko penguapan unsur bertekanan uap tinggi seperti Zn, Cd, atau Mn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas tekanan vakum aman dan menghindari pemilihan filler yang menguap di tungku vakum.</p>
  <h4>Poin bahasan</h4><p>Rentang vakum brazing baja tahan karat (10⁻⁴ hingga 10⁻⁵ Torr / 10⁻² hingga 10⁻³ Pa); bahaya volatilisasi Zn/Mg/Cd; kontaminasi dinding tungku.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan parsial uap p_v naik eksponensial terhadap suhu. Bila tekanan ruang P_vak &lt; p_v unsur pada suhu brazing, unsur tersebut mendidih keluar dari paduan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain proses: (1) jangan pernah memakai filler mengandung Zn atau Cd di tungku vakum tanpa prosedur khusus; (2) pakai pengisi BNi, BCu, atau BAg rendah Zn/Au-Ni yang bertekanan uap rendah (O'Brien, 2004; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu 750 °C, seng (Zn) memiliki tekanan uap jauh lebih tinggi daripada perak (Ag) atau tembaga (Cu). Bila perak dengan 20% Zn dipanaskan di vakum 10⁻³ Pa, seng menguap, mengotori elemen pemanas tungku, dan menaikkan titik leleh sisa pengisi di celah. Latihan: Sebutkan 1 logam pengisi pengganti yang stabil pada vakum 10⁻³ Pa untuk sambungan stainless 316L.</p>
  <h4>Batas Cakupan</h4><p>Desain pompa difusi dan turbomolekuler vakum merupakan ranah teknik vakum terpisah.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai saat merancang siklus vakum pada Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rakitan brazing perak standar pabrik torch ke dalam tungku vakum tanpa memeriksa kandungan sengnya.</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan Awal Mekanik dan Kimia Pra-Brazing</h3></summary>
  <p><strong>Catatan:</strong> Menjamin permukaan bebas minyak, gemuk, dan kerak oksida tebal sebelum fluks atau atmosfer bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan pembersihan mekanik–kimia untuk baja, tembaga, dan baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Degreasing pelarut/alkalin; sikat kawat tahan karat (jangan karbon untuk stainless); amplas halus tanpa menjebak partikel abrasif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontaminasi minyak membentuk residu karbon pirolitik yang tidak dapat dilarutkan oleh fluks standar maupun gas reduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan standar 4 langkah: (1) bersihkan oli/gemuk dengan degreasing; (2) hilangkan oksida mekanik atau pickling ringan; (3) bilas dan keringkan bebas sidik jari; (4) pasang dan oleskan fluks/mulai siklus sesegera mungkin (O'Brien, 2004; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operator mengamplas pipa baja tahan karat memakai roda gerinda bekas baja karbon; partikel besi bebas menempel, beroksidasi lebih cepat saat brazing, dan merusak sifat tahan karat di dekat sambungan. Penggantian ke sikat stainless khusus mengatasi cacat korosi titik. Latihan: Susun SOP pembersihan 4 langkah untuk rakitan pipa tembaga HVAC yang baru dipotong dan di-deburr.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik anodisasi dekoratif atau elektroplating industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol oksida Bab 5 dan sejajar dengan disiplin kebersihan perekat Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan suhu torch tinggi untuk 'membakar habis' sisa oli pemotongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Torch Brazing dan Induction Brazing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua metode pemanasan lokal yang paling luas di bengkel maupun lini produksi: torch brazing (mengacu AWS C3.4) dan pemanasan induksi elektromagnetik (mengacu AWS C3.5).</p>
  <details>
  <summary><h3>A. Peralatan dan Pengaturan Nyala Torch Brazing (AWS C3.4)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jenis gas bahan bakar, pemilihan tip torch, dan penyesuaian nyala netral–sedikit reduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi gas–oksigen dan menyetel nyala yang mencegah oksidasi saat torch brazing.</p>
  <h4>Poin bahasan</h4><p>Oksi-asetilen, oksi-propana, udara-gas alam; nyala netral vs sedikit reduktor (sedikit kelebihan bahan bakar) untuk melindungi daerah panas; pemanasan tak langsung pada logam induk (bukan langsung ke kawat filler).</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi standar: AWS C3.4 (Specification for Torch Brazing). Prinsip transfer panas: logam induk harus mencapai T_b agar menarik pengisi lewat aksi kapiler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur torch brazing: (1) setel tekanan regulator sesuai tabel tip; (2) nyalakan dan atur nyala netral/sedikit reduktor; (3) panaskan secara merata dengan gerakan menyapu pada bagian yang lebih tebal lebih dulu; (4) sentuhkan kawat filler hanya setelah logam induk melelehkan filler (AWS C3.4; AWS C3.5; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memanaskan sambungan tembaga bermassa total m = 0,35 kg (c_p = 0,385 kJ/kg·K) dari 25 °C ke 720 °C, energi termal bersih yang dibutuhkan adalah Q = 0,35 × 0,385 × 695 = 93.65 kJ. Dengan efisiensi pindah panas torch η = 42% dan target waktu 25 s, laju energi torch minimum adalah P = 93.65 / (25 × 0,42) = 8.92 kW. Latihan: Berapa waktu pemanasan jika efisiensi turun menjadi 30% dengan daya burner tetap?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik las oksi-asetilen untuk melelehkan pelat baja (milik Buku 42).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman suhu pengisi Bab 4 dan menjadi pembanding terhadap induksi pada Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan nyala oksidasi tepat ke kawat pengisi agar cepat cair sementara logam induk masih dingin.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Pemanasan Induksi dan Kedalaman Kulit (AWS C3.5)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arus pusar (eddy current), pemanasan Joule I²R, dan pemilihan frekuensi kerja berdasarkan ukuran benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman penetrasi arus (skin depth) δ untuk memilih frekuensi generator induksi.</p>
  <h4>Poin bahasan</h4><p>Arus pusar dan histeresis magnetik (di bawah suhu Curie baja ~770 °C); hubungan frekuensi f vs kedalaman kulit δ; efisiensi tinggi dan keterulangan siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus kedalaman kulit elektromagnetik: δ = √(ρ / (π · f · μ₀ · μ_r)), dengan ρ resistivitas (Ω·m), f frekuensi (Hz), μ₀ = 4π × 10⁻⁷ H/m, dan μ_r permeabilitas relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain koil: untuk pemanasan merata pada batang atau dinding pipa tebal t, pilih frekuensi sehingga δ ≈ 0,2–0,4 × t atau gunakan waktu soak lebih lama agar konduksi meratakan suhu (AWS C3.4; AWS C3.5; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga (ρ = 1,72 × 10⁻⁸ Ω·m, μ_r = 1) pada frekuensi f = 100 kHz, kedalaman kulitnya δ = 0.21 mm. Sebaliknya, pada baja feromagnetik di bawah suhu Curie (ρ = 1,6 × 10⁻⁷ Ω·m, μ_r = 100) pada f = 25 kHz, δ hanya 0.13 mm. Latihan: Hitung δ baru untuk tembaga bila frekuensi diturunkan ke 25 kHz.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan medan elektromagnetik 3D elemen hingga tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke desain koil Bab 6.C dan otomasi produksi Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Memilih frekuensi sangat tinggi (&gt; 300 kHz) untuk memanaskan poros baja tebal sehingga permukaan luar panas berlebih sedangkan inti tetap dingin.</p>
  </details>
  <details>
  <summary><h3>C. Geometri Koil Induksi dan Distribusi Panas pada Logam Tidak Sama</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan bentuk koil heliks, solenoid, atau pancake untuk menyeimbangkan laju pemanasan dua logam berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur jarak kopling (coupling gap) dan posisi koil guna meminimalkan ketimpangan suhu sambungan.</p>
  <h4>Poin bahasan</h4><p>Koil heliks luar vs koil dalam; kerapatan fluks berbanding terbalik dengan kuadrat jarak; penyesuaian kopling lebih dekat ke logam non-magnetik/bermassa besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara praktis, rapat daya terinduksi berkurang tajam seiring bertambahnya celah kopling g_c antara konduktor koil dan benda kerja; jaga g_c seragam (umumnya 1,5–4 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tuning: (1) posisikan koil lebih dekat atau dengan lilitan lebih rapat di sisi yang lebih dingin; (2) pantau keseragaman warna pijar atau gunakan pirometer inframerah dua warna; (3) catat waktu dan daya dalam resep PLC (AWS C3.4; AWS C3.5; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mem-brazing batang baja karbon ke fiting kuningan dengan koil solenoid, baja memanas jauh lebih cepat karena μ_r tinggi. Untuk menyeimbangkan suhu, koil digeser 3–5 mm lebih dekat ke sisi kuningan dan daya diramp bertahap. Latihan: Mengapa celah kopling terlalu rapat (&lt; 0,5 mm) berbahaya pada produksi otomatis?</p>
  <h4>Batas Cakupan</h4><p>Pendinginan internal air deionisasi pada pipa koil tembaga disinggung sebatas syarat keselamatan operasional.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan fisika Bab 6.B dengan keberhasilan aliran kapiler Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kedua sisi sambungan simetris di tengah koil saat mem-brazing baja dan tembaga sehingga baja terbakar sementara tembaga belum cukup panas.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pemanasan Merata dan Pencegahan Overheating</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan laju ramp daya agar fluks tidak mendidih kering sebelum pengisi sempat mengalir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun profil daya bertahap (preheat – soak – ramp – cool) untuk torch dan induksi.</p>
  <h4>Poin bahasan</h4><p>Siklus dua tahap (preheat untuk aktivasi fluks lalu ramp ke suhu brazing); risiko blistering dan pembakaran oksida; pemakaian pirometer atau termokopel uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pemanasan rata-rata R_h = (T_b − T_0) / t_p (°C/s). Jaga suhu permukaan tidak melampaui T_brazing + 30 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji validasi siklus: (1) tempelkan termokopel tipe K pada 2 titik (sisi tebal dan sisi tipis); (2) pastikan kedua titik masuk ke jendela T_b selama minimal 5–10 s sebelum daya diputus; (3) lakukan uji kupas/potong silang (AWS C3.4; AWS C3.5; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus induksi 18 detik dari 25 °C ke 685 °C, laju rata-rata R_h = (685 − 25) / 18 = 36,7 °C/s. Jika titik luar mencapai 760 °C sementara bagian dalam baru 610 °C, kurangi daya puncak 20% dan tambah waktu tahan 6 detik agar konduksi menyamakan suhu. Latihan: Hitung selisih energi total bila siklus diubah dari 10 kW × 12 s menjadi 7 kW × 20 s.</p>
  <h4>Batas Cakupan</h4><p>Algoritma kontrol PID generator induksi berada di lingkup sistem kendali otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju profil termal tungku yang lebih terkendali di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menilai suhu cukup hanya dari pancaran cahaya mata saat bekerja di bawah lampu pabrik yang terlalu terang.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Torch vs Induksi untuk Volume Produksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya modal, fleksibilitas geometri, keterampilan operator, dan waktu siklus kedua proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan analisis titik impas (break-even) sederhana antara investasi torch brazing dan sel induksi.</p>
  <h4>Poin bahasan</h4><p>Biaya tetap (CAPEX generator + koil) vs biaya variabel (gas, tenaga kerja, tingkat cacat); keunggulan induksi untuk produksi tinggi berulang; keunggulan torch untuk ukuran besar dan batch kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik impas unit: N_BEP = (CAPEX_ind − CAPEX_torch) / (c_var,torch − c_var,ind), dengan c_var biaya variabel per sambungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) estimasi biaya gas/energi dan waktu kerja per unit; (2) masukkan biaya ulang (rework) dari variasi operator; (3) bandingkan N_BEP terhadap proyeksi volume tahunan (AWS C3.4; AWS C3.5; O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sel induksi memiliki selisih investasi bersih $18.000 dibanding setup torch, tetapi menghemat biaya tenaga kerja, gas, dan scrap sebesar $0,45 per sambungan, maka titik impasnya N_BEP = 18.000 / 0,45 = 40.000 sambungan. Di atas volume itu, induksi lebih ekonomis. Latihan: Hitung N_BEP bila penghematan turun menjadi $0,30 per sambungan.</p>
  <h4>Batas Cakupan</h4><p>Depresiasi pajak dan pembiayaan aset tidak dimodelkan detail pada subbab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada matriks biaya siklus hidup di Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin induksi mahal untuk bengkel perbaikan job-shop yang menangani puluhan geometri berbeda tanpa standar koil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Furnace Brazing, Dip Brazing, dan Brazing Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proses pemanasan massal di dalam tungku sabuk jaring, bak garam (dip brazing), serta ruang vakum beserta kontrol beban termal fixture dan siklus pendinginan.</p>
  <details>
  <summary><h3>A. Furnace Brazing Sabuk Jaring Kontinyu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan zona preheat, soaking, brazing, dan cooling berpendingin air pada produksi volume tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan sabuk dan waktu tahan zona panas untuk siklus furnace brazing.</p>
  <h4>Poin bahasan</h4><p>Struktur zona tungku kontinyu; kapasitas panas sabuk dan komponen; kesesuaian pengisi BCu-1 atau BAg untuk ratusan hingga ribuan unit per jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tinggal di zona panas: t_res = L_zona / v_sabuk, dengan L_zona panjang zona efektif (m) dan v_sabuk kecepatan sabuk (m/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur v_sabuk sehingga t_res sedikit lebih lama daripada waktu minimum yang dibutuhkan inti rakitan paling tebal untuk melampaui T_L selama 1–3 menit (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika zona brazing efektif sepanjang L_zona = 4,5 m dan sabuk berjalan pada kecepatan v_sabuk = 0,15 m/menit, maka waktu tinggalnya t_res = 4,5 / 0,15 = 30 menit. Untuk komponen baja tipis dengan kebutuhan tahan 15 menit, kecepatan sabuk dapat dinaikkan hingga 0,30 m/menit. Latihan: Berapa panjang zona minimum jika target laju produksi menuntut v_sabuk = 0,25 m/menit dan t_res minimal 12 menit?</p>
  <h4>Batas Cakupan</h4><p>Konstruksi bata tahan api dan desain elemen pemanas listrik berada di ranah rekayasa termal tungku.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kontrol atmosfer titik embun dari Bab 5.C dan profil paduan BCu/BNi dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan sabuk terlalu tinggi tanpa mengecek suhu inti benda kerja lewat termokopel uji (trailing thermocouple).</p>
  </details>
  <details>
  <summary><h3>B. Profil Termal Empat Tahap dan Penyeimbangan Massa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara merancang kurva suhu terhadap waktu guna mencegah distorsi dan liquation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menyetel profil suhu 4 tahap (preheat, soak/equalize, peak braze, cool).</p>
  <h4>Poin bahasan</h4><p>Ramp-up terkendali untuk menghilangkan binder pasta; tahap equalize ~30–50 °C di bawah T_S agar bagian tebal dan tipis serempak; lonjakan singkat ke T_b; pendinginan terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kenaikan ΔT/Δt (°C/menit); waktu di atas likuidus (TAL, menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: pasang termokopel pada titik terdingin (massa terbesar) dan terpanas (dinding tertipis) rakitan. Pastikan keduanya mencapai puncak T_b ± 15 °C dan selisih suhu saat melewati T_S minimal (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan katup baja dengan binder organik membutuhkan tahan pada 450 °C selama 10 menit untuk burn-off sebelum naik ke suhu equalize 1040 °C (BCu-1, T_L = 1083 °C) dan puncak 1120 °C selama 3 menit. Total waktu pemanasan jika ramp 20 °C/menit dari 450 °C ke 1120 °C adalah (1120 − 450) / 20 = 33,5 menit. Latihan: Mengapa tahap equalize tepat di bawah T_S sangat penting bagi pengisi BNi?</p>
  <h4>Batas Cakupan</h4><p>Optimasi konsumsi gas/listrik berbasis kontrol prediktif lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip liquation pada Bab 4.D dan difusi antarmuka pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke suhu puncak sehingga bagian tipis sudah mengalami erosi sebelum inti tebal mencapai T_S.</p>
  </details>
  <details>
  <summary><h3>C. Brazing Vakum dan Pengendalian Distorsi</h3></summary>
  <p><strong>Catatan:</strong> Membedah siklus batch tungku vakum untuk penukar panas, komponen tahan karat, dan superalloy bebas oksida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan tahap pemompaan vakum, pemanasan bertingkat, dan quench gas inert.</p>
  <h4>Poin bahasan</h4><p>Keunggulan permukaan bersih mengilap bebas fluks; tahap degassing; pengisian balik gas nitrogen/argon bertekanan untuk mempercepat pendinginan; keterbatasan biaya batch.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan operasi vakum tipikal P_op = 10⁻² hingga 10⁻³ Pa (10⁻⁴ hingga 10⁻⁵ Torr). Laju kebocoran ruang (leak rate) umumnya dijaga ≤ 10 µmHg/jam sebelum produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur siklus batch: (1) uji vakum dan laju kebocoran; (2) ramp lambat sampai 500 °C untuk degassing; (3) tahan pra-brazing; (4) puncak T_b; (5) pendinginan radiasi/backfill N₂ (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam tungku vakum batch untuk penukar panas pelat stainless 316L menggunakan pengisi BNi-2, pengosongan mencapai 5 × 10⁻³ Pa sebelum pemanas aktif. Jika tekanan tiba-tiba melonjak di atas 1 × 10⁻¹ Pa pada 900 °C, siklus harus ditahan karena mengindikasikan kebocoran atau penguapan kontaminan. Latihan: Sebutkan 2 alasan teknis mengapa backfill gas N₂ baru dilakukan setelah pengisi membeku di bawah T_S.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perawatan mekanis pompa root/difusi atau desain heat shield molibdenum.</p>
  <h4>Keterkaitan</h4><p>Mengacu langsung pada larangan unsur volatil Zn/Cd pada Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lingkungan vakum dapat menggantikan pencucian oli pra-brazing.</p>
  </details>
  <details>
  <summary><h3>D. Dip Brazing (Garam Cair) untuk Geometri Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pencelupan rakitan aluminium atau baja dalam bak garam cair untuk keseragaman suhu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan dip brazing unggul atas furnace brazing untuk sirip pendingin dinding tipis.</p>
  <h4>Poin bahasan</h4><p>Medium garam cair berfungsi ganda sebagai pemanas cepat dan fluks pelindung; keseragaman suhu ±3 °C; tantangan pencucian sisa garam hingga benar-benar tuntas.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pindah panas konveksi bak garam cair jauh lebih tinggi daripada gas/radiasi tungku (h ≈ 500–2000 W/m²·K), sehingga waktu celup sangat singkat (1–5 menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan proses: (1) panaskan awal rakitan kering agar air tidak meledak saat masuk garam; (2) celup pada suhu kerja; (3) tiriskan dan dinginkan; (4) cuci menyeluruh dalam air panas hingga bebas klorida (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rakitan evaporator aluminium bersirip tebal 0,15 mm yang berisiko teroksidasi di udara dipanaskan awal di oven 540 °C lalu dicelup bak garam 595 °C selama 2 menit. Waktu celup pendek meminimalkan erosi sirip tipis. Latihan: Mengapa keberadaan sisa kelembapan sekecil apa pun di rakitan sangat berbahaya sebelum masuk bak garam cair?</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan kimia regenerasi bak garam sianida/klorida berada di ranah teknik kimia permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif pembanding untuk komponen penukar panas pada Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap pencucian lubang buntu sehingga sisa garam korosif melubangi sirip aluminium dalam beberapa bulan.</p>
  </details>
  <details>
  <summary><h3>E. Desain Fixture/Jig dan Beban Termal Parasit</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya merancang penahan benda kerja yang ringan, tahan mulur, dan tidak ikut terbrazing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi energi terbuang akibat massa jig dan memilih material penahan anti-lengket.</p>
  <h4>Poin bahasan</h4><p>Rasio massa jig terhadap benda kerja (jig-to-part ratio); material tahan panas (stainless 310, Inconel, grafit); stop-off paint untuk mencegah filler membasahi jig.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pemanasan total Q_tot = (m_part · c_p,part + m_jig · c_p,jig) · ΔT; fraksi energi produktif η_part = Q_part / Q_tot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Targetkan rasio m_jig / m_part serendah mungkin (&lt; 1,0 bila memungkinkan), beri bukaan agar gas/radiasi menembus bebas, dan sediakan kelonggaran ekspansi termal agar jig tidak menjepit sambungan hingga melengkung (O'Brien, 2004; Groover, 2020). Rujukan: Groover (2020) dan O'Brien (2004) Sumber: O'Brien (2004); Groover (2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus BCu 1120 °C (ΔT = 1095 K, c_p ≈ 0,50 kJ/kg·K), rakitan baja bermassa 0,6 kg yang dipegang jig baja tahan karat 1,8 kg (rasio jig/part = 3.0) menyerap energi total Q_tot = 1314.0 kJ. Hanya 0,6 / 2,4 = 25% energi yang benar-benar memanaskan produk! Latihan: Jika jig didesain ulang menjadi 0,6 kg, berapa persen penghematan energi pemanasan total per siklus?</p>
  <h4>Batas Cakupan</h4><p>Desain pegas kompensasi ekspansi tingkat lanjut untuk turbin dirgantara tidak diuraikan Sumber: Groover (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan siklus tungku Bab 7.A–C dan efisiensi biaya Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Merancang jig masif kaku tanpa ruang gerak ekspansi sehingga pipa melintir atau terlepas dari dudukannya saat dipanaskan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Desain Sambungan Brazing dan Perhitungan Kekuatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan mekanika sambungan menjadi aturan ukuran nyata: panjang overlap, geometri anti-kupas, toleransi celah radial pada suhu brazing, dan faktor koreksi suhu layanan.</p>
  <details>
  <summary><h3>A. Tipe Geometri Sambungan Brazing: Lap, Butt, Scarf, dan Soket</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapasitas beban dan kemudahan perakitan keempat geometri dasar brazing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih geometri sambungan yang memaksimalkan beban geser dan meminimalkan konsentrasi tegangan.</p>
  <h4>Poin bahasan</h4><p>Sambungan butt terbatas oleh luas penampang kecil dan risiko cacat mikro; sambungan lap dan soket memindahkan beban lewat geser; sambungan scarf memberi kompromi tanpa tonjolan tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sambungan lap dengan lebar b dan panjang L_o, luas geser A_s = b · L_o; untuk sambungan pipa soket berdiameter D, A_s ≈ π · D · L_o.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sambungan lap/soket untuk hampir semua rakitan bertekanan atau struktural. Pastikan panjang overlap dipilih agar logam induk luluh/patah sebelum filler mengalami geser (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja berdiameter luar D = 20 mm yang disambung soket dengan panjang masuk L_o = 12 mm memiliki luas geser A_s = π × 20 × 12 = 754.0 mm². Dengan kekuatan geser pengisi τ_b = 130 MPa, kapasitas geser ideal sambungan adalah F = 98.0 kN. Latihan: Bandingkan kapasitasnya dengan sambungan butt pada pipa berdinding 1,5 mm dan kekuatan tarik filler 300 MPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan kontak 3D pada sambungan ulir berlapis.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan panjang overlap optimum pada Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih sambungan tumpul (butt joint) murni pada pipa bertekanan getar karena mengira kekuatan filler sama dengan logam las penuh.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Panjang Overlap Optimum (L_o)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan panjang tumpang tindih agar kapasitas geser pengisi seimbang atau melampaui kekuatan tarik logam induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung L_o minimum dan desain menggunakan faktor keamanan SF.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya F_tarik,induk = F_geser,filler; peran faktor keamanan sambungan SF (umumnya 1,5–2,0) untuk memperhitungkan cacat mikro/porositas kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pelat datar tebal t, kekuatan tarik logam induk σ_u, dan kekuatan geser pengisi τ_b: L_o = (σ_u · t) / (SF · τ_b) untuk kriteria batas bawah, atau L_o,desain = (σ_u · t · SF_void) / τ_b dengan SF_void &gt; 1 untuk menjamin margin kegagalan di logam induk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagai aturan praktis AWS bila data τ_b terbatas, gunakan L_o = 3t sampai 4t (t = ketebalan komponen tertipis). Verifikasi bahwa L_o hasil rumus tidak melebihi batas aliran kapiler (Bab 2.C) (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja dengan t = 1,6 mm dan σ_u = 400 MPa dibrazing dengan pengisi perak τ_b = 140 MPa. Untuk keseimbangan eksak (100% efisiensi), L_o,min = (400 × 1,6) / 140 = 4.57 mm. Dengan aturan aman 3t, gunakan L_o = 4,8 mm; bila mengasumsikan pengisian efektif 67% (faktor 1,5), L_o = 6.86 mm. Latihan: Hitung L_o untuk pelat tembaga t = 2,0 mm, σ_u = 220 MPa, dan τ_b = 110 MPa dengan margin 1,5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup reduksi akibat beban siklik fatik tinggi (dibahas terpisah pada Bab 17.A).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kekuatan geser Bab 1.D dengan verifikasi cacat porositas Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Membuat L_o sangat panjang (misal 15t) yang tidak menambah kekuatan puncak justru menaikkan risiko rongga tak terisi dan pemborosan filler.</p>
  </details>
  <details>
  <summary><h3>C. Desain Peletakan Preform dan Jalur Aliran Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menjamin gas dan uap fluks bisa keluar ketika logam pengisi cair menyapu masuk ke dalam celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi ring preform, alur dalam (groove), dan lubang ventilasi pada sambungan buntu.</p>
  <h4>Poin bahasan</h4><p>Prinsip bottom-feeding atau gravity-assisted; bahaya air/flux entrapment pada sambungan dua sisi tertutup; penempatan preform di sisi yang lebih panas agar tertarik ke dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah umpan alur (preform groove) umumnya berdimensi kedalaman dan lebar yang menampung volume V_filler dari Bab 1.E dengan tambahan 15–20%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) pastikan selalu ada satu sisi terbuka menuju udara luar untuk pembuangan udara; (2) tempatkan ring pengisi di dalam alur atau bahu internal untuk konsistensi produksi; (3) hindari chamfer tajam yang menghambat kapiler (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada soket pipa berujung tertutup (blind hole), memotong alur buang aksial tipis selebar 0,5 mm atau memakai lubang ventilasi 1,0 mm di dasar rongga mencegah udara terperangkap pada 200 °C–700 °C yang tekanannya naik lebih dari 3× lipat (hukum gas ideal). Latihan: Gambarkan skema urutan penempatan ring BAg untuk sambungan flensa–pipa vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik aliran multifasa gas–fluks–logam cair.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan hukum Washburn dari Bab 2.C ke gambar teknik produksi.</p>
  <h4>Kesalahan umum</h4><p>Menyegel kedua ujung sambungan tumpang tindih dengan filler secara bersamaan sehingga udara panas terjebak di tengah membentuk void besar.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Celah pada Suhu Brazing untuk Logam Tak Sejenis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan celah radial akibat perbedaan koefisien muai termal antara pipa dalam dan soket luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan dimensi celah suhu kamar agar celah pada suhu brazing tepat berada di jendela optimum.</p>
  <h4>Poin bahasan</h4><p>Ekspansi diferensial Δc_rad; kasus pipa luar memuai lebih besar (celah melebar, filler bocor) vs pipa dalam memuai lebih besar (celah terjepit, kapiler gagal).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan celah radial saat dipanaskan sebesar ΔT: Δc_rad = ((α_luar − α_dalam) · D · ΔT) / 2, dengan D diameter antarmuka (mm) dan α dalam 1/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung celah kamar c_kamar = c_target(T_b) − Δc_rad. Periksa apakah c_kamar masih mudah dirakit (tidak interference fit berlebihan) sebelum pemanasan (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa baja karbon dalam (α = 12,0 × 10⁻⁶ /K) dimasukkan ke soket aluminium luar (α = 23,6 × 10⁻⁶ /K), D = 25 mm, dipanaskan ΔT = 575 K. Celah radial melebar sebesar Δc_rad = 0.083 mm! Bila celah kerja optimum yang diinginkan adalah 0,075 mm pada suhu proses, celah suhu kamar seharusnya sangat rapat (bahkan sedikit interference ~0,008 mm atau gunakan paduan pengisi khusus). Latihan: Hitung Δc_rad bila posisi logam dibalik (aluminium di dalam, baja di luar).</p>
  <h4>Batas Cakupan</h4><p>Deformasi plastis akibat tegangan jepit saat pemanasan/pendinginan tidak dimodelkan detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan regangan termal Bab 1.C dengan toleransi celah Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan celah gambar teknik hanya pada 20 °C tanpa menghitung pemuaian pada 600–1100 °C.</p>
  </details>
  <details>
  <summary><h3>E. Derating Kekuatan Terhadap Suhu Layanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan dini pada komponen panas akibat pelunakan pengisi dan penurunan kekuatan mulur (creep).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor reduksi suhu (temperature derating) saat memverifikasi beban kerja sambungan.</p>
  <h4>Poin bahasan</h4><p>Batas suhu layanan kontinu perak (~200–370 °C), tembaga-fosfor (~150–200 °C), tembaga murni (~450 °C), nikel BNi (~800–1000 °C); keamanan beban kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan geser izin efektif: τ_izin(T) = f_T · τ_izin(25 °C), dengan f_T faktor derating dari kurva pabrikan (0 &lt; f_T ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan suhu layanan maksimum komponen (termasuk lonjakan sesaat) tidak melampaui 50–65% dari suhu solidus pengisi T_S dalam skala Kelvin untuk menghindari kegagalan mulur (O'Brien, 2004; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paduan pengisi BAg-5 (T_S = 690 °C = 963 K) beroperasi kontinu pada 300 °C (573 K), rasio homolognya 573 / 963 = 0,595. Jika faktor derating f_T pada 300 °C adalah 0,65 dan τ_izin(25 °C) = 120 MPa, maka τ_izin(300 °C) = 0,65 × 120 = 78 MPa. Latihan: Tentukan rasio homolog layanan kontinu 200 °C untuk solder Sn99,3Cu0,7 (T_S = 227 °C) dan simpulkan kelayakannya.</p>
  <h4>Batas Cakupan</h4><p>Persamaan konstitutif mulur Larson-Miller di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada matriks pemilihan suhu Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka kekuatan tarik/geser katalog suhu kamar untuk merancang manifold gas buang 500 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Paduan Soft Solder dan Sistem Bebas Timbal (ISO 9453:2020)</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada aspek metalurgi dan mekanik paduan solder lunak (&lt; 450 °C) untuk sambungan pipa, radiator, dan terminasi mekanik menurut standar internasional ISO 9453:2020.</p>
  <details>
  <summary><h3>A. Klasifikasi Paduan Bebas Timbal Menurut ISO 9453:2020</h3></summary>
  <p><strong>Catatan:</strong> Memetakan komposisi, suhu solidus–likuidus, dan aplikasi utama sistem Sn–Cu, Sn–Ag–Cu, dan Sn–Sb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih paduan solder lunak bebas timbal standar ISO 9453:2020 untuk sambungan pipa air minum dan aplikasi mekanik.</p>
  <h4>Poin bahasan</h4><p>Penomoran dan kode paduan ISO 9453:2020: Sn99,3Cu0,7 (227 °C, ekonomis untuk pipa air), Sn99Cu0,7Ag0,3 (217/227 °C), Sn95Sb5 (235/240 °C, tahan suhu lebih tinggi), Sn96,5Ag3,0Cu0,5 / SAC305.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi ISO 9453:2020: soft solder adalah logam pengisi dengan suhu likuidus di bawah 450 °C yang membasahi logam induk tanpa melelehkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) pastikan kepatuhan bebas timbal (Pb ≤ 0,07% atau batas regulasi air minum); (2) sesuaikan T_L dengan ketahanan panas komponen sekitar; (3) pertimbangkan rentang beku untuk kemudahan pengisian celah (ISO 9453:2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Instalasi pipa tembaga air bersih perumahan memakai paduan Sn99,3Cu0,7 (eutektik 227 °C, bebas timbal) sesuai ISO 9453:2020, sedangkan sambungan yang memerlukan kekuatan geser lebih tinggi pada suhu kerja sedikit hangat (misal 100 °C) dapat beralih ke Sn95Sb5 (235–240 °C). Latihan: Bandingkan selisih suhu solidus–likuidus antara Sn99,3Cu0,7 dan Sn99Cu0,7Ag0,3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi RoHS per negara secara hukum penuh maupun kualifikasi keandalan PCB otomotif (lihat Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas termal Bab 1.A dengan fluks soldering Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh solder bebas timbal memiliki titik leleh yang sama rendahnya dengan Sn63Pb37 (183 °C).</p>
  </details>
  <details>
  <summary><h3>B. Transisi dari Sn–Pb ke Sistem Bebas Timbal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsekuensi kenaikan suhu proses 30–40 °C dan perubahan tegangan permukaan cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak penggantian solder Sn–Pb ke SAC/Sn–Cu terhadap pembasahan dan peralatan bengkel.</p>
  <h4>Poin bahasan</h4><p>Suhu eutektik Sn63Pb37 (183 °C) vs SAC305 (217–220 °C); tegangan permukaan solder bebas timbal lebih tinggi sehingga sudut kontak cenderung sedikit lebih besar; kebutuhan fluks lebih aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan jendela suhu proses: ΔT_proses = T_L,baru − T_L,lama (biasanya +34 hingga +44 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist migrasi bebas timbal: (1) naikkan setelan besi solder/tungku sekitar 35–40 °C; (2) periksa ulang ketahanan panas isolasi kabel atau seal karet terdekat; (3) verifikasi kesesuaian fluks dengan suhu baru (ISO 9453:2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti Sn63Pb37 (T_L = 183 °C) dengan Sn99,3Cu0,7 (T_L = 227 °C) menaikkan suhu likuidus sebesar ΔT_proses = 227 − 183 = 44 °C. Suhu kerja ujung solder pun harus disesuaikan dari ~315 °C menjadi ~360 °C agar pindah panas tetap memadai. Latihan: Jika solder lama memiliki T_L = 183 °C dan solder baru Sn95Sb5 memiliki T_L = 240 °C, berapa ΔT_proses?</p>
  <h4>Batas Cakupan</h4><p>Kajian daur ulang limbah timbal elektronik berada di bidang lingkungan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep sudut kontak Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai solder bebas timbal dengan suhu setrika lama sehingga menghasilkan sambungan dingin (cold joint) kusam dan rapuh.</p>
  </details>
  <details>
  <summary><h3>C. Solder Suhu Rendah (Sn–Bi) dan Aplikasi Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik step soldering menggunakan dua paduan ber-titik leleh berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang urutan penyambungan bertahap agar sambungan pertama tidak meleleh ulang saat menyolder sambungan kedua.</p>
  <h4>Poin bahasan</h4><p>Paduan eutektik Sn42Bi58 (T_L ≈ 138 °C); keunggulan mengurangi distorsi dan melindungi komponen peka panas; keterbatasan kegetasan bismut bila terkontaminasi timbal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan aman step soldering: T_S(tahap pertama) ≥ T_L(tahap kedua) + 40 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan proses dari suhu paling tinggi ke paling rendah: brazing → soldering Sn95Sb5 → soldering Sn99,3Cu0,7 → soldering Sn42Bi58. Pastikan kontaminasi Pb dihindari karena membentuk fasa eutektik terner sangat rendah (~96 °C) (ISO 9453:2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tahap pertama memakai Sn95Sb5 (T_S = 235 °C) dan tahap kedua memakai Sn42Bi58 (T_L = 138 °C), selisih keamanannya adalah 235 − 138 = 97 °C (sangat aman, jauh di atas 40 °C). Latihan: Apakah Sn99,3Cu0,7 (T_S = 227 °C) aman dipakai sebagai tahap pertama sebelum Sn96,5Ag3,0Cu0,5 (T_L ≈ 220 °C)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pasta solder bertemperatur ultra-rendah berbasis gallium cair.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi dengan urutan termal Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur solder Sn–Bi bebas timbal dengan sisa kawat Sn–Pb pada ujung solder yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Kekuatan Mekanik dan Sensitivitas Creep pada Solder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa solder bekerja pada suhu homolog tinggi bahkan di suhu kamar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suhu homolog θ_H solder dan menjelaskan mengapa sambungan solder tidak boleh memikul beban tarik statis terus-menerus.</p>
  <h4>Poin bahasan</h4><p>Definisi creep pada θ_H &gt; 0,5; perbandingan kekuatan tarik suhu kamar vs creep rupture; kebutuhan penopang mekanik (crimping/tab tekuk) sebelum disolder.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu homolog θ_H = T_operasi(K) / T_S(K). Pada suhu kamar 25 °C (298,15 K), solder sudah berada di atas 0,5 T_S sehingga mengalami creep lambat di bawah beban konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip desain mekanik: selalu kunci secara mekanis (lipatan logam, jepitan, atau pengait) sebelum menyolder agar solder berfungsi sebagai pengunci kedap/konduktor, bukan penahan beban struktural utama (ISO 9453:2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu kerja tinggi 125 °C (398,15 K), paduan SAC305 (T_S = 217 °C = 490,15 K) memiliki suhu homolog θ_H = 0.812, sedangkan Sn63Pb37 (T_S = 183 °C = 456,15 K) mencapai θ_H = 0.873. Keduanya berada di zona creep sangat tinggi. Latihan: Hitung θ_H untuk Sn99,3Cu0,7 pada suhu kamar 25 °C (298,15 K).</p>
  <h4>Batas Cakupan</h4><p>Model elemen hingga viscoplastic Anand tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas pemilihan soldering vs brazing pada Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan titik solder murni sebagai penahan gaya tarik kabel atau braket bergetar tanpa strain relief.</p>
  </details>
  <details>
  <summary><h3>E. Tin Whiskers, Penyimpanan, dan Umur Simpan Paduan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mekanisme risiko jangka panjang pada lapisan timah murni dan oksidasi permukaan batang/kawat solder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan praktik penyimpanan dan mitigasi dasar terhadap oksidasi serta tin whisker.</p>
  <h4>Poin bahasan</h4><p>Risiko pertumbuhan jarum timah (tin whisker) akibat tegangan tekan residu; penambahan elemen paduan/conformal coating; penyimpanan kering untuk menjaga kualitas fluks inti (cored wire).</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar kelembapan ruang simpan yang disarankan untuk solder/pasta umumnya RH &lt; 60% pada suhu ruang stabil (15–25 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Praktik bengkel: (1) simpan kawat berinti fluks dan pasta dalam wadah tertutup; (2) hindari penyepuhan timah murni tanpa perlakuan panas pelepas tegangan pada jarak celah konduktor rapat; (3) gunakan sistem FIFO (ISO 9453:2020; Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gulungan pasta solder yang disimpan pada 30 °C dan RH 80% mengalami serapan lembap pada fluks sehingga menimbulkan percikan bola solder (solder balling) saat dipanaskan cepat. Penyimpanan dingin terkontrol (5–10 °C) dan penyesuaian suhu ruang 2 jam sebelum dibuka mengatasi masalah. Latihan: Mengapa pasta solder yang baru keluar dari lemari pendingin tidak boleh langsung dibuka tutupnya?</p>
  <h4>Batas Cakupan</h4><p>Kajian mikroskopis dislokasi kristal penyebab whisker berada di ranah fisika zat padat dan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar keandalan jangka panjang Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Membuka wadah pasta solder saat masih dingin sehingga embun udara mengembun langsung ke dalam pasta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Fluks Soldering, Profil Termal, dan Antarmuka Bidang 04</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup bahasan soldering dari sisi teknik mesin dengan mengulas pemilihan fluks, siklus pemanasan, pertumbuhan IMC Cu–Sn, serta batas serah terima yang jelas menuju Bidang 04 KELISTRIKAN.</p>
  <details>
  <summary><h3>A. Jenis Fluks Soldering: Rosin, No-Clean, dan Water-Soluble</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aktivitas kimia fluks soldering dari yang lembut (elektronik) hingga agresif (pipa logam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kategori fluks berdasarkan logam induk dan kewajiban pembersihan pascasolder.</p>
  <h4>Poin bahasan</h4><p>Fluks rosin/resin (R, RMA, RA); fluks no-clean ber-residu rendah; fluks water-soluble/asam anorganik (ZnCl₂/NH₄Cl) khusus mekanik pipa — dilarang keras untuk elektronik.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi aktivitas J-STD-004 (L = low, M = moderate, H = high); akhiran 0 (bebas halida) vs 1 (mengandung halida).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: (1) untuk baja/kuningan teroksidasi pada pipa mekanik, gunakan fluks asam dan WAJIB bilas tuntas setelah selesai; (2) untuk terminal listrik/sensor, gunakan fluks rosin/no-clean (ORL0/ROL0) dan verifikasi tidak ada residu konduktif (ISO 9453:2020; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang teknisi menggunakan pasta fluks pipa berbahan ZnCl₂ untuk menyolder konektor sensor suhu pada mesin; dalam 3 minggu residu asam menyerap uap air dan memicu korosi hijau yang memutus sinyal. Penggantian ke fluks ROL0 menyelesaikan kegagalan. Latihan: Mengapa fluks no-clean tetap tidak menjamin kebersihan penuh bila jumlahnya disemprotkan berlebihan?</p>
  <h4>Batas Cakupan</h4><p>Metode uji korosi cermin tembaga dan SIR elektronik dibahas penuh di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan disiplin kebersihan fluks brazing Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai fluks korosif pipa air pada kabel atau papan sirkuit kontrol mesin.</p>
  </details>
  <details>
  <summary><h3>B. Metode Pemanasan Soldering Mekanik: Besi Solder, Torch, dan Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transfer panas dan kesesuaian alat terhadap massa termal sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih alat pemanas soldering yang mempertahankan suhu kerja tanpa merusak komponen di sekitarnya.</p>
  <h4>Poin bahasan</h4><p>Besi solder berpengendali suhu (closed-loop); torch propana nyala lembut untuk pipa tembaga; hot-air dan induksi untuk perakitan semi-otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu ujung besi solder umumnya disetel 80–120 °C di atas suhu likuidus solder (sekitar 330–370 °C untuk solder bebas timbal), bukan berdasarkan ukuran besar kecil ujung semata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan transfer panas: pilih geometri ujung (chisel/bevel) dengan luas kontak terbesar yang muat pada bantalan sambungan, lalu gunakan heat sink jepit sementara bila di dekat komponen peka panas (ISO 9453:2020; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyolder lug kabel tembaga 16 mm² menggunakan ujung kerucut runcing berdaya 30 W gagal melelehkan solder karena laju kehilangan panas konduksi kabel lebih besar dari daya masuk. Beralih ke ujung chisel lebar 5 mm pada stasiun 90 W menuntaskan sambungan dalam 4 detik. Latihan: Sebutkan 2 risiko jika waktu sentuh ujung solder pada pipa kecil diperpanjang lebih dari 10 detik.</p>
  <h4>Batas Cakupan</h4><p>Solder gelombang (wave soldering) dan oven reflow SMT multizona dibahas mendalam di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan profil panas Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel suhu besi solder ke 450 °C untuk mengompensasi ujung solder yang terlalu kecil/aus.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan Lapisan Intermetalik Cu₆Sn₅ dan Cu₃Sn</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme ikatan kimia soldering pada substrat tembaga dan batas waktu cair ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi ketebalan IMC hasil solder berdasarkan waktu di atas likuidus (TAL).</p>
  <h4>Poin bahasan</h4><p>Pembentukan Cu₆Sn₅ berbentuk scallop pada antarmuka cair-padat; pertumbuhan lanjutan Cu₃Sn di antara Cu dan Cu₆Sn₅ pada suhu layanan tinggi; ketebalan optimal 1–4 µm.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan empiris pertumbuhan parabolik: x = k · √t, dengan k bergantung kuat pada suhu puncak. Sebagai ilustrasi, k ≈ 0,08 µm/s⁰·⁵ pada suhu leleh dekat reflow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kendalikan waktu di atas likuidus (TAL) sekitar 40–90 detik pada proses massal atau 2–5 detik pada solder manual untuk memperoleh lapisan IMC tipis, kontinu, dan tidak rapuh (ISO 9453:2020; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan konstanta laju ilustrasi k = 0,08 µm/s⁰·⁵, waktu leleh t = 60 detik menghasilkan tebal IMC x = 0.62 µm (masih sangat baik di dalam rentang 1–4 µm). Jika komponen mengalami perbaikan ulang (rework) 3 kali dan suhu puncak tinggi menaikkan efektif t menjadi 240 s, tebal x naik dua kali lipat (1.24 µm). Latihan: Mengapa sambungan dengan ketebalan IMC 0 µm justru menunjukkan kegagalan pembasahan?</p>
  <h4>Batas Cakupan</h4><p>Kajian kinetika difusi Kirkendall void pada aging 1000 jam dibahas lebih jauh di literatur metalurgi elektronik.</p>
  <h4>Keterkaitan</h4><p>Merupakan kasus khusus dari prinsip IMC Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sambungan solder yang disolder ulang berkali-kali selalu semakin kuat.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Visual Sambungan Solder Mekanik dan Pipa</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan ciri fisik sambungan solder baik vs cacat dingin, kekurangan solder, atau dewetting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sambungan yang dapat diterima dari cacat umum lewat pemeriksaan visual dan uji tekan/bocor.</p>
  <h4>Poin bahasan</h4><p>Permukaan halus mengilap (atau satin halus untuk bebas timbal); filet cekung merata pada 360° keliling pipa/pin; cacat cold joint (butir kasar/kusam), bridging, dan pinholes.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kontak visual tampak yang baik umumnya θ &lt; 30°; pembasahan cekung menunjukkan aliran kapiler tuntas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol pemeriksaan: (1) pastikan penerangan miring agar tekstur terlihat; (2) periksa kelengkapan 360° cincin filet tanpa celah hitam; (3) untuk pipa, lakukan uji tekanan hidrostatik atau pneumatik aman (bukan langsung dipakai tanpa uji) (ISO 9453:2020; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji tekan pipa tembaga HVAC ber-tekanan kerja 1,0 MPa, sambungan yang memiliki celah parsial 40° pada sisi bawah luput dari inspeksi atas, namun langsung mengeluarkan gelembung air sabun pada uji bocor. Latihan: Jelaskan mengapa solder bebas timbal SAC305 yang sedikit buram (matte/satin) tidak otomatis merupakan cold joint.</p>
  <h4>Batas Cakupan</h4><p>Kriteria kelas 1/2/3 IPC-A-610 untuk PCB dirujuk langsung ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengujian penerimaan umum Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menolak sambungan bebas timbal hanya karena tampilannya tidak semengkilap solder timbal Sn63Pb37.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Antarmuka Menuju Bidang 04 KELISTRIKAN</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas profesional antara penyambungan solder mekanik dengan rekayasa keandalan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan persoalan solder harus diteruskan ke standar dan literatur Bidang 04.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fokus beban: mekanik/kedap fluida (buku ini) vs impedansi/termomekanik mikro/IPC-A-610/J-STD-001 (Bidang 04); kolaborasi tim desain mekanik dan elektro.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka mekanik–elektrik (mechatronic interface): konektor daya besar, busbar tembaga, dan braket pendingin yang memikul beban getaran sekaligus arus tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist antarmuka saat mendesain rumah sensor atau busbar: (1) tentukan siapa yang memikul beban getar mekanik (sebaiknya klem/baut, bukan solder); (2) pastikan suhu proses tidak merusak komponen SMT; (3) serahkan spesifikasi profil reflow PCB ke insinyur elektronik (ISO 9453:2020; Kou, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul penggerak motor memasang terminal tembaga arus 60 A dengan sambungan solder ke papan daya dan baut penahan ke sasis. Pembahasan baut/braket dan kekuatan geser lug masuk ranah buku ini, sedangkan geometri pad PCB dan standar IPC-J-STD-001 ditangani Bidang 04. Latihan: Sebutkan 3 parameter yang wajib diminta insinyur mesin dari tim elektronik sebelum merancang rumah pendingin untuk papan yang akan disolder.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang tata letak pad SMT, stencil printing, maupun uji thermal cycling papan elektronik.</p>
  <h4>Keterkaitan</h4><p>Menutup segmen soldering (Bab 9–10) dan membuka segmen perekat struktural (Bab 11–15).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan SOP pipa ledeng secara langsung pada modul elektronik kendaraan atau sebaliknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Klasifikasi Perekat Struktural Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada sifat mekanik, suhu kerja, dan cara pakai lima keluarga perekat struktural utama tanpa masuk ke sintesis kimia polimer.</p>
  <details>
  <summary><h3>A. Epoksi Dua Komponen (2K) dan Satu Komponen (1K)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perekat struktural ber-kekuatan geser dan ketahanan kimia tertinggi untuk beban statis maupun suhu sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan epoksi 2K (cure suhu ruang) vs 1K (cure termal) berdasarkan kebutuhan kekuatan dan waktu siklus.</p>
  <h4>Poin bahasan</h4><p>Kekuatan geser lap tipikal (15–30 MPa pada baja/Al bersih); kekakuan tinggi; ketahanan pelarut dan suhu (hingga 120–180 °C untuk tipe termal); ketahanan kupas (peel) lebih rendah kecuali dimodifikasi karet (toughened).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu transisi gelas T_g (°C): ambang pelunakan di mana modulus geser perekat turun drastis. Batas layanan kontinu umumnya T_layanan ≤ T_g − 20 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) gunakan epoksi 2K untuk perakitan besar tanpa oven; (2) gunakan epoksi 1K pasta untuk lini otomotif/dirgantara dengan oven cure 120–180 °C; (3) pilih versi toughened untuk sambungan kejut/getar (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan tumpang tindih pelat aluminium lebar b = 25 mm dan panjang L_o = 50 mm memakai epoksi toughened τ_izin = 22 MPa memiliki kapasitas ideal F = 25 × 50 × 22 = 27.5 kN. Jika epoksi memiliki T_g = 110 °C, suhu layanan kontinu amannya dibatasi pada 90 °C. Latihan: Mengapa ketahanan kupas (peel) epoksi murni jauh lebih rendah daripada kekuatan gesernya?</p>
  <h4>Batas Cakupan</h4><p>Reaksi pembukaan cincin epoksida dan sintesis resin bisphenol-A berada di rumpun Polimer, Keramik, dan Komposit.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan terhadap poliuretan (Bab 11.C) dan perhitungan Volkersen (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan perekat epoksi suhu ruang 2K di ruang mesin 130 °C karena mengira semua epoksi tahan panas tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Akrilik Struktural / Methyl Methacrylate (MMA)</h3></summary>
  <p><strong>Catatan:</strong> Membahas keunggulan MMA dalam mengikat logam berminyak ringan, plastik sulit, dan waktu kerja cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih perekat MMA saat persiapan permukaan tidak dapat seketat epoksi atau membutuhkan ketangguhan impak tinggi.</p>
  <h4>Poin bahasan</h4><p>Toleransi lebih baik terhadap lapisan oksida/minyak tipis (tidak menggantikan pembersihan total); kekuatan geser 15–25 MPa; waktu fixture cepat (5–20 menit); ketangguhan impak tinggi; bau tajam dan mudah terbakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Open time / working life (menit): waktu sejak pencampuran hingga perekat mulai mengeras sehingga tidak lagi membasahi substrat dengan baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan MMA untuk sambungan panel komposit–baja atau rangka transportasi bervolume menengah yang menuntut kecepatan lepas klem tanpa oven besar (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perakitan panel bodi fiberglass (FRP) ke rangka baja dengan MMA menghasilkan waktu lepas klem 15 menit pada 23 °C tanpa memerlukan oven curing, sekaligus menahan getaran jalan raya lebih baik dibanding epoksi kaku. Latihan: Mengapa komponen harus segera disatukan sebelum open time berakhir meski perekat masih terasa agak lunak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme polimerisasi radikal bebas secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan persiapan permukaan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai kelebihan 'toleransi minyak' MMA sebagai alasan untuk sama sekali tidak membersihkan gemuk tebal pada logam.</p>
  </details>
  <details>
  <summary><h3>C. Poliuretan (PU) Struktural dan Fleksibilitas Ekspansi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran perekat PU yang lebih lentur dalam meredam getaran dan perbedaan muai termal dua substrat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih PU struktural dibanding epoksi untuk sambungan kaca–logam, aluminium–komposit, atau panel panjang.</p>
  <h4>Poin bahasan</h4><p>Kekuatan geser lebih rendah (6–15 MPa) tetapi perpanjangan putus sangat tinggi (50–300%); kemampuan mengisi celah tebal (2–10 mm); sensitivitas kelembapan saat curing.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan geser efektif γ = δ_geser / h_lem; semakin tebal garis lem h_lem, semakin besar pergeseran diferensial δ_geser yang dapat diserap tanpa putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beda ekspansi ΔL = (α₁ − α₂) · L · ΔT; bila ΔL besar dan substrat tidak boleh melengkung, pilih PU fleksibel dengan tebal garis lem yang memadai (umumnya 1,5–5 mm) (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sambungan tumpang tindih 25 × 50 mm memakai PU struktural τ_izin = 10 MPa, kapasitasnya F = 12.5 kN (lebih rendah dari epoksi 27.5 kN), namun PU mampu menahan pergeseran termal besar pada panel sepanjang 2 m. Latihan: Jika perbedaan muai termal panel menimbulkan geser ΔL = 1,2 mm dan batas regangan geser PU adalah 40% (0,40), berapa ketebalan minimum garis lem h_lem?</p>
  <h4>Batas Cakupan</h4><p>Kimia poliisosianat dan sintesis poliol dibahas di rumpun kimia polimer.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pencegahan tegangan tepi Bab 14 dan keselamatan isosianat Bab 15.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan epoksi kaku tipis 0,1 mm untuk merekatkan pelat aluminium sepanjang 2 meter ke kaca.</p>
  </details>
  <details>
  <summary><h3>D. Siyanoakrilat (Instan) untuk Pengikatan Awal dan Komponen Kecil</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kekuatan dan batas serius perekat instan dalam lingkungan kelembapan dan beban kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membatasi pemakaian siyanoakrilat hanya pada area kecil, celah rapat, dan bukan sambungan struktural kritis.</p>
  <h4>Poin bahasan</h4><p>Curing dipicu kelembapan permukaan sangat cepat (detik); celah optimum sangat tipis (&lt; 0,05–0,10 mm); getas terhadap impak/peel kecuali tipe rubber-toughened; risiko blooming putih.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu fixture tipikal: 5–30 detik pada celah &lt; 0,05 mm dan kelembapan ruang 40–60% RH.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pakai aman: gunakan untuk tacking/penguncian sementara komponen ringan, O-ring karet, atau seal kecil; hindari untuk beban geser/kejut tinggi atau paparan air panas kontinu (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perekatan dua keping baja kecil dengan celah 0,03 mm mencapai fixture dalam 10 detik, tetapi jika diberi celah 0,5 mm karena permukaan tidak rata, perekat gagal mengeras sempurna dan menghasilkan kekuatan rendah. Latihan: Mengapa ruang kerja terlalu kering (&lt; 20% RH) memperlambat proses curing siyanoakrilat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perekat medis untuk penutupan jaringan biologis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel batas suhu dan kekuatan Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan siyanoakrilat untuk memperbaiki braket penahan beban pada mesin yang terkena getaran dan kelembapan luar ruang.</p>
  </details>
  <details>
  <summary><h3>E. Perekat Anaerobik untuk Poros, Bantalan, dan Ulir</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme curing tanpa udara dengan katalis ion logam pada sambungan silindris rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan perekat anaerobik (threadlocker, retaining compound) pada rakitan mesin presisi.</p>
  <h4>Poin bahasan</h4><p>Mekanisme cure: tidak adanya oksigen + kontak logam aktif (baja, kuningan, tembaga); kebutuhan aktivator/primer untuk logam pasif (stainless, aluminium, seng); pengisian celah kecil (0,05–0,25 mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu layanan tipikal 150–230 °C tergantung kelas kekuatan (rendah/ungu, sedang/biru, tinggi/merah). Celah diametral maksimum umumnya 0,15–0,25 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan: (1) bersihkan oli dari ulir/poros; (2) semprotkan primer bila memakai baja tahan karat atau aluminium; (3) rakit dan tunggu waktu cure penuh (24 jam untuk beban penuh pada suhu ruang) (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguncian bantalan ke rumah aluminium dengan celah diametral 0,12 mm membutuhkan retaining compound viskositas sedang + aktivator karena aluminium adalah logam pasif. Tanpa aktivator, waktu cure bisa molor dari 1 jam menjadi beberapa hari atau tidak penuh. Latihan: Mengapa tetesan anaerobik yang meluap keluar di udara terbuka tetap cair selamanya?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan torsi pengencangan baut struktural penuh (lihat elemen mesin).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju sambungan hibrida mekanik-perekat Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengecat seluruh ulir stainless dengan anaerobik tanpa primer lalu mengira baut sudah terkunci setelah 15 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Persiapan Permukaan dan Kinerja Adesif</h2></summary>
<p><strong>Catatan:</strong> Di industri perekatan berlaku prinsip bahwa sebagian besar kegagalan dini bukan disebabkan perekat yang lemah, melainkan persiapan permukaan yang tidak memadai.</p>
  <details>
  <summary><h3>A. Degreasing dan Penghilangan Kontaminan Silikon/Oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lapisan minyak tak kasatmata menghancurkan ikatan adesif dan cara membersihkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pelarut atau pembersih alkalin dan menerapkan metode lap dua arah yang tidak menyebarkan kontaminan.</p>
  <h4>Poin bahasan</h4><p>Bahaya minyak potong, sidik jari, dan release agent silikon pada cetakan komposit; metode dua kain (two-cloth wipe); risiko residu pelarut terperangkap di pori.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu penguapan (flash-off time): tunggu hingga pelarut benar-benar kering sebelum mengoles perekat (umumnya 5–15 menit di ruang berventilasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur two-cloth: (1) basahi kain bebas serat pertama dengan pelarut (misal IPA/aseton) dan usap satu arah; (2) segera keringkan dengan kain bersih kedua sebelum pelarut menguap meninggalkan residu oli kembali (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika operator memakai satu kain majun berulang-ulang untuk membersihkan 20 pelat baja, oli dari pelat pertama berpindah menjadi lapisan tipis merata di pelat ke-20. Uji lap shear menunjukkan penurunan kekuatan hingga 50% dibanding metode two-cloth. Latihan: Mengapa penggunaan cairan pembersih berbasis minyak (seperti solar atau WD-40) dilarang keras sebelum perekatan?</p>
  <h4>Batas Cakupan</h4><p>Sistem pencucian ultrasonik industri berskala pabrik hanya disinggung sebagai opsi lini produksi.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti syarat energi permukaan Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelarut aseton mengering sendiri di permukaan tanpa dilap kain bersih sehingga minyak terlarut mengendap kembali.</p>
  </details>
  <details>
  <summary><h3>B. Abrasi Mekanik dan Grit Blasting Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran kekasaran permukaan dalam memperluas kontak nyata dan menyingkirkan oksida lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan metode abrasi dan membersihkan debu sisa sebelum aplikasi perekat.</p>
  <h4>Poin bahasan</h4><p>Amplasan grade P80–P180 atau grit blasting aluminium oksida; risiko menanam partikel oli jika udara kompresor kotor; kewajiban pembersihan ganda sebelum dan sesudah abrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekasaran target tipikal untuk perekat struktural logam berkisar pada R_a ≈ 1,5–4,5 µm tergantung viskositas perekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan benar: (1) degrease dulu agar abrasi tidak mendorong oli masuk ke goresan; (2) amplas/grit blast merata; (3) tiup udara kering bebas oli atau vakum; (4) degrease akhir ringan dan rekatkan segera (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengujian pada pelat baja karbon menunjukkan bahwa urutan degrease → amplas P120 → degrease memberi kegagalan kohesif 90%, sedangkan langsung mengamplas pelat berminyak tanpa degrease awal menurunkan kegagalan kohesif di bawah 30%. Latihan: Mengapa amplasan yang terlalu halus (P1000) kurang efektif dibanding P120 untuk epoksi pasta kental?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profil penembakan shot-peening untuk penguatan fatik logam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efek Wenzel Bab 2.D dengan kekuatan ASTM D1002 Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Mengamplas permukaan baja atau aluminium sebelum mencuci oli sehingga minyak terjepit di dasar alur mikro.</p>
  </details>
  <details>
  <summary><h3>C. Perlakuan Kimia Ringan, Etsa, dan Primer</h3></summary>
  <p><strong>Catatan:</strong> Membahas perlakuan lanjutan bagi logam yang cepat membentuk oksida rapuh seperti aluminium dan baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi primer/etch primer dan silan dalam menjaga keawetan ikatan di lingkungan lembap.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan lapisan oksida alami aluminium saat terkena kelembapan jangka panjang; konsep umum etsa/anodisasi untuk standar dirgantara; peran coupling agent silan sebagai jembatan kimia logam–polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal lapisan primer sangat tipis (umumnya 2–10 µm); mengoles primer terlalu tebal justru menciptakan lapisan lemah yang mudah terkelupas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan primer sesuai batas waktu tunggu terbuka (open-time/dry-to-touch) yang ditentukan pabrikan sebelum mengaplikasikan perekat utama (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan aluminium–aluminium yang hanya diamplas lulus uji geser kering di hari pertama, namun turun lebih dari 40% setelah uji lembap panas 1000 jam. Penambahan primer silan tipis menjaga retensi kekuatan tetap di atas 85%. Latihan: Mengapa lapisan primer yang kadung tersentuh tangan harus dibuang/diulang?</p>
  <h4>Batas Cakupan</h4><p>Rincian mandi asam fosfat/kromat PAA dan CAA dirujuk pada spesifikasi dirgantara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan performa lingkungan Bab 17.B dengan desain permukaan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap primer tebal dapat menggantikan perekat atau menutupi oli sisa.</p>
  </details>
  <details>
  <summary><h3>D. Batas Waktu Tunggu (Floor Life) Pascaperlakuan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa permukaan logam bersih kembali teroksidasi dan terkontaminasi debu bila dibiarkan terlalu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan batas waktu maksimum antara persiapan permukaan dan perekatan (floor life).</p>
  <h4>Poin bahasan</h4><p>Konsep floor life untuk aluminium (2–4 jam), baja karbon (1–2 jam sebelum flash rust), stainless (&lt; 4 jam); penyimpanan tertutup bebas debu.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan sederhana produksi: t_tunggu = t_aplikasi − t_persiapan ≤ t_batas (spesifikasi pabrik atau SOP internal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lantai produksi: buat penandaan jam selesai pembersihan pada keranjang komponen; bila t_tunggu terlampaui, wajib ulangi minimal tahap pembersihan/abrasi ulang sebelum lem dioleskan (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim malam membersihkan 100 braket baja karbon pukul 22.00 tetapi tim pagi baru merekatkannya pukul 07.00 (t_tunggu = 9 jam pada udara lembap). Terjadi karat tipis tak kasatmata yang menyebabkan ikatan mengelupas di antarmuka logam. Latihan: Sebutkan 2 cara praktis memperpanjang jendela kerja bila proses tidak bisa langsung dilanjutkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang bersih (cleanroom) kelas ISO untuk semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Mendukung konsistensi SOP lantai produksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyiapkan stok pelat yang sudah diamplas untuk dipakai sepanjang minggu tanpa perlindungan primer.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Kebersihan dengan Uji Water-Break dan Dyne Pen</h3></summary>
  <p><strong>Catatan:</strong> Memberikan cara uji cepat dan murah untuk memastikan permukaan siap direkatkan sebelum lem dioleskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan dan menafsirkan uji water-break pada logam serta uji dyne pen pada polimer.</p>
  <h4>Poin bahasan</h4><p>Prinsip air terdestilasi membentuk lembaran kontinu (lulus) vs pecah menjadi butiran (gagal) pada logam; skala tegangan permukaan tinta dyne (mN/m) pada plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus water-break: lapisan air tidak pecah selama ≥ 30 detik pada posisi miring ringan. Kriteria dyne plastik struktural umumnya ≥ 38–42 mN/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji secara sampling pada bagian tepi atau kupon uji (bukan langsung membasahi area lem produksi jika tidak dikeringkan tuntas), catat hasil lulus/gagal pada lembar kendali mutu (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Permukaan polietilena tanpa perlakuan menunjukkan tinta dyne 32 mN/m langsung pecah menjadi titik-titik dalam 1 detik (gagal). Setelah perlakuan nyala api/korona singkat, tinta 40 mN/m bertahan kontinu &gt; 2 detik (lulus) dan siap direkatkan. Latihan: Mengapa air keran bermineral tinggi tidak disarankan untuk uji water-break presisi?</p>
  <h4>Batas Cakupan</h4><p>Uji spektroskopi XPS atau sudut kontak goniometer otomatis tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 12 dan menjadi gerbang mutu wajib sebelum masuk Bab 13 (pengujian ASTM D1002).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan penglihatan dan rabaan jari untuk menilai apakah suatu pelat cukup bersih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mekanika Sambungan Overlap Perekat (Volkersen dan ASTM D1002)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mengapa tegangan geser pada sambungan overlap perekat tidak merata, bagaimana model shear-lag Volkersen mengkuantifikasinya, serta cara membaca data lembar teknik ASTM D1002-10(2019).</p>
  <details>
  <summary><h3>A. Geometri dan Interpretasi Uji Geser ASTM D1002-10(2019)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan standar uji paling umum pada lembar data perekat struktural logam-ke-logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan geser tampak (apparent shear strength) ASTM D1002 dan menjelaskan batas pakainya dalam desain nyata.</p>
  <h4>Poin bahasan</h4><p>Spesimen standar: lebar 25,4 mm, panjang pelat 101,6 mm, tumpang tindih 12,7 ± 0,25 mm, luas 322,6 mm², tebal pelat 1,62 ± 0,125 mm; kecepatan uji sekitar 1,3 mm/menit (7,8–9,8 MPa/menit).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser tampak: τ_app = F_max / (b · L_o), dalam MPa (N/mm²). ASTM D1002 menegaskan nilai ini bersifat komparatif, bukan design allowable langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporan uji lengkap wajib mencantumkan: (1) F_max dan τ_app; (2) tebal garis lem; (3) jenis substrat dan persiapan permukaan; (4) persentase modus kegagalan (kohesif/adesif/substrat) (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesimen aluminium 2024-T3 standar ASTM D1002 (b = 25,4 mm, L_o = 12,7 mm, A = 322.58 mm²) gagal pada gaya puncak F_max = 5800 N. Tegangan geser tampaknya adalah τ_app = 5800 / 322.58 = 17.98 MPa. Latihan: Jika spesimen diuji dengan lebar 25,4 mm namun overlap diperpanjang ke 25,4 mm dan gagal pada 8900 N, hitung τ_app barunya dan jelaskan mengapa nilainya lebih rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji geser tekan blok ASTM D905 untuk kayu atau uji pelat tebal ASTM D5656.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data lembar katalog Bab 11 dengan analisis distribusi tegangan Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka τ_app ASTM D1002 langsung sebagai tegangan izin untuk sambungan overlap 100 mm tanpa faktor reduksi.</p>
  </details>
  <details>
  <summary><h3>B. Model Shear-Lag Volkersen dan Konsentrasi Tegangan Tepi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara analitis mengapa puncak tegangan geser selalu menumpuk di kedua ujung overlap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter shear-lag ω dan faktor konsentrasi tegangan geser K_s pada sambungan lap simetris.</p>
  <h4>Poin bahasan</h4><p>Regangan diferensial antar-adherend menyebabkan ujung overlap memikul beban jauh lebih besar daripada bagian tengah; efek kekakuan adherend E·t dan ketebalan perekat t_a.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Volkersen: ω = √[(G_a / t_a) · (1/(E₁·t₁) + 1/(E₂·t₂))], dengan G_a modulus geser perekat (MPa), t_a tebal lem (mm), E modulus adherend (MPa), dan t tebal pelat (mm). Untuk sambungan simetris, faktor puncak tepi K_s = (ω·L_o/2) / tanh(ω·L_o/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung ω; (2) hitung produk tak berdimensi ω·L_o/2; (3) hitung K_s = τ_max / τ_avg; (4) usahakan menekan K_s dengan mempertebal garis lem t_a, memilih perekat lebih lentur, atau menebalkan substrat (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua pelat aluminium (E₁ = E₂ = 70.000 MPa, t₁ = t₂ = 1,62 mm) direkatkan epoksi (G_a = 800 MPa, t_a = 0,20 mm) pada overlap L_o = 12,7 mm. Diperoleh ω = 0.2656 mm⁻¹ dan ω·L_o/2 = 1.687, sehingga faktor konsentrasi geser K_s = 1.81. Jika overlap diperpanjang menjadi 50 mm, ω·L_o/2 = 6.640 dan K_s melonjak menjadi 6.64! Latihan: Hitung K_s baru bila t_a dipertebal menjadi 0,80 mm pada L_o = 12,7 mm.</p>
  <h4>Batas Cakupan</h4><p>Model Volkersen mengabaikan tegangan kupas (peel) akibat lentur eksentris (dibahas pada Bab 14.A).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis fenomena hasil uji ASTM D1002 pada Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan panjang overlap L_o dari 50 mm ke 100 mm selalu menggandakan kapasitas beban tarik perekat kaku.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Ketebalan Garis Lem (Bondline Thickness)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan adanya jendela tebal lem optimal (sweet spot) antara tegangan puncak rendah dan cacat void.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih ketebalan garis lem desain yang menyeimbangkan penurunan shear-lag dan kekuatan kohesif.</p>
  <h4>Poin bahasan</h4><p>Garis lem terlalu tipis (&lt; 0,05 mm): berisiko starved bond dan K_s sangat tinggi; terlalu tebal (&gt; 0,5–1,0 mm untuk epoksi): berisiko void udara, eksoterm cure, dan penurunan kekuatan geser tampak; penggunaan glass beads/wire spacer.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang bondline optimal tipikal: epoksi struktural 0,10–0,25 mm; MMA/PU fleksibel 0,5–3,0 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang pengatur jarak (micro-glass beads 0,15–0,20 mm dicampur 1% berat atau shim kawat di tepi non-kritis) agar tekanan klem tidak memeras habis perekat keluar dari celah (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perhitungan Volkersen Bab 13.B, menaikkan t_a dari 0,05 mm ke 0,20 mm menurunkan nilai ω sebesar √4 = 2× lipat sehingga puncak tegangan geser di tepi turun tajam. Namun di atas 1,0 mm, gelembung udara dan tegangan susut cure mulai mendominasi. Latihan: Sebutkan 2 alasan mengapa penekanan klem sekuat tenaga justru melemahkan sambungan epoksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model plastisitas penuh Hart-Smith untuk bondline tebal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol tekanan jepit pada Bab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Merapatkan klem baut C hingga seluruh perekat terperas habis (starved joint).</p>
  </details>
  <details>
  <summary><h3>D. Panjang Overlap Efektif dan Batas Kejenuhan Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ada panjang overlap maksimum setelah mana penambahan panjang hampir tidak menambah beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan plateau kapasitas beban terhadap panjang overlap L_o dan kapan memperlebar b jauh lebih efektif.</p>
  <h4>Poin bahasan</h4><p>Grafik beban patah vs L_o yang melandai pada sambungan panjang; peran deformasi plastis perekat toughened; perbandingan strategi menambah lebar b vs menambah panjang L_o.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi geometri sederhana: menambah lebar b meningkatkan luas dan beban secara linier penuh (F ∝ b), sedangkan menambah L_o mengalami diminishing returns karena shear-lag.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memerlukan tambahan kapasitas beban 2× lipat pada sambungan epoksi yang sudah melewati panjang efektifnya, perlebar sambungan b atau gunakan double-lap joint daripada memanjangkan L_o (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengujian epoksi kaku dengan t_a = 0,2 mm, memperpanjang L_o dari 12,7 mm ke 50 mm menaikkan K_s dari 2,13 ke 7,96 — sebagian besar zona tengah nyaris tidak memikul beban geser. Sebaliknya, menggandakan lebar b dari 25 mm ke 50 mm pada L_o = 12,7 mm menggandakan kapasitas secara penuh. Latihan: Pada komponen rangka kotak sempit di mana lebar b tidak bisa diubah, strategi apa yang dapat menurunkan K_s?</p>
  <h4>Batas Cakupan</h4><p>Kajian kelelahan retak zona kohesif (CZM) berbasis FEM tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar optimasi geometri sambungan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah panjang overlap hingga 150 mm pada sambungan pelat tipis sambil berharap keamanan naik linier.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Modus Kegagalan: Kohesif, Adesif, dan Substrat</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis akar masalah kegagalan sambungan dari penampakan permukaan patahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kegagalan kohesif, adesif, dan adherend serta menentukan tindakan korektif yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kegagalan kohesif (CF): lem terbelah di tengah, tersisa di kedua substrat (target ideal mutu proses); kegagalan adesif (AF): terkelupas bersih di satu sisi (masalah persiapan permukaan/kontaminasi); kegagalan substrat/delaminasi komposit (SF).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria mutu industri umum: minimal ≥ 80–90% luas patahan harus berupa kegagalan kohesif (CF) pada uji kualifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah investigasi patah: (1) amati kedua permukaan tepat setelah patah tanpa menyentuhnya; (2) taksir persentase CF/AF/SF; (3) jika AF &gt; 20%, audit segera tahap pembersihan dan floor life Bab 12 (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 5 spesimen uji ASTM D1002 pada baja tahan karat, 4 spesimen menunjukkan 95% CF dengan τ_app = 21 MPa, namun 1 spesimen gagal pada 11 MPa dengan 80% AF di satu sisi. Diagnosis langsung mengarah pada kontaminasi oli/sidik jari lokal sebelum perekatan, bukan kerusakan batch lem. Latihan: Apa arti bila sambungan epoksi–FRP mengalami kegagalan 100% delaminasi serat permukaan?</p>
  <h4>Batas Cakupan</h4><p>Analisis fraktografi SEM mikroskopis di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus uji ASTM D1002 dan menjadi panduan inspeksi kegagalan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki kegagalan adesif (AF) dengan mengganti merek lem yang lebih mahal padahal masalah utamanya adalah permukaan berminyak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Geometri Sambungan Perekat dan Pencegahan Peel/Cleavage</h2></summary>
<p><strong>Catatan:</strong> Perekat struktural sangat kuat terhadap geser murni tetapi sangat rentan terhadap gaya kupas (peel) dan belah (cleavage). Bab ini membahas modifikasi bentuk sambungan untuk menekan komponen tegangan berbahaya tersebut.</p>
  <details>
  <summary><h3>A. Tegangan Kupas (Peel) dan Lentur Eksentris Single-Lap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya momen lentur lokal pada sambungan tumpang tindih tunggal akibat garis gaya yang tidak segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen lentur eksentris pada sambungan single-lap dan mengidentifikasi lokasi inisiasi retak kupas.</p>
  <h4>Poin bahasan</h4><p>Eksentrisitas garis gaya e = (t + t_a)/2; rotasi ujung overlap saat ditarik; munculnya tegangan tarik tegak lurus (peel) di tepi overlap yang jauh lebih berbahaya daripada tegangan geser.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen lentur per ujung pada single-lap sederhana: M = F · (t + t_a) / 2, dalam N·mm atau N·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas desain: (1) ubah beban peel/cleavage menjadi geser/tekan murni; (2) hindari tumpuan lentur bebas di ujung pelat yang menumpu pada perekat getas (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan single-lap pelat baja tebal t = 2,0 mm dengan garis lem t_a = 0,20 mm ditarik gaya F = 4000 N. Eksentrisitasnya e = (2,0 + 0,2) / 2 = 1,1 mm, menghasilkan momen lentur ujung M = 4.40 N·m. Pada pelat kaku yang lebih tebal, momen meningkat sehingga memicu retak peel di sudut lem. Latihan: Hitung momen ujung jika tebal pelat dinaikkan menjadi 4,0 mm dengan gaya yang sama.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitik lengkap persamaan diferensial orde-4 Goland-Reissner dirujuk ke literatur mekanika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi penggunaan double-lap dan scarf pada Bab 14.B–C.</p>
  <h4>Kesalahan umum</h4><p>Merancang siku/braket L yang menarik perekat secara tegak lurus pada sudut luar alih-alih menempatkan flensa penahan geser.</p>
  </details>
  <details>
  <summary><h3>B. Single-Lap vs Double-Lap Joint</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi geometri simetris yang menghilangkan momen eksentris keseluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keuntungan kapasitas beban dan penghilangan momen lentur pada sambungan double-lap.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya simetris pada double-lap (2 pelat luar tipis masing-masing t/2 mengapit pelat inti t); luas geser ganda (2·b·L_o); hilangnya rotasi ujung makroskopis.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata double-lap: τ_avg = F / (2 · b · L_o). Setiap bidang lem hanya memikul F/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan double-lap atau double-strap joint pada rakitan rangka beban tinggi atau komponen yang tidak boleh mengalami lentur keluar bidang (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti single-lap (b = 25 mm, L_o = 20 mm, A = 500 mm²) menjadi double-lap dengan dimensi b dan L_o yang sama menggandakan luas geser menjadi 1000 mm² sekaligus menghilangkan momen eksentris primer, sehingga kapasitas beban dapat naik lebih dari 2× lipat pada perekat getas. Latihan: Jika pelat inti memiliki tebal 4 mm, berapa tebal ideal masing-masing pelat penutup luar agar kekakuan aksialnya seimbang?</p>
  <h4>Batas Cakupan</h4><p>Kajian tegangan geser antar-lapis komposit berlapis dibahas pada mekanika komposit.</p>
  <h4>Keterkaitan</h4><p>Mengurangi secara nyata kerugian single-lap Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Membuat satu sisi pelat double-lap jauh lebih tebal dari sisi lainnya sehingga kembali menimbulkan ketidakseimbangan lentur.</p>
  </details>
  <details>
  <summary><h3>C. Geometri Ujung Meruncing: Bevel, Stepped, dan Scarf Lap</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kekakuan lokal di ujung adherend sehingga transfer tegangan berlangsung bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tingkat penurunan tegangan tepi antara ujung kotak (square end), bevel/taper, stepped, dan scarf joint.</p>
  <h4>Poin bahasan</h4><p>Pengurangan kekakuan lokal E·t secara progresif di ujung overlap; sudut scarf optimum (umumnya 3–10° untuk komposit/logam beban tinggi); kemudahan produksi vs performa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada scarf joint dengan sudut α terhadap sumbu tarik, luas bidang lem meningkat menjadi A_s = A_0 / sin α dan tegangan geser efektif τ = (F / A_0) · sin α · cos α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila permesinan sudut scarf penuh terlalu mahal, pakai bevel/taper luar sepanjang minimal 3×–5× tebal pelat di ujung overlap untuk meredam puncak tegangan kupas (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pelat tebal 2,0 mm dengan lebar 25 mm (A_0 = 50 mm²), membuat sambungan scarf bersudut α = 10° memperpanjang bidang sambung menjadi 2,0 / sin 10° = 11,5 mm (luas 288 mm²). Pada gaya 4000 N, tegangan normal bidang turun drastis dari 80 MPa menjadi 80 × sin² 10° = 2,4 MPa. Latihan: Hitung panjang bidang scarf bila sudut diperkecil menjadi 5°.</p>
  <h4>Batas Cakupan</h4><p>Biaya CNC permesinan scarf pada lembaran tipis sering membatasi pemakaiannya di luar dirgantara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi reduksi K_s Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Memotong sudut bevel terlalu curam (45°) pada pelat kaku dengan harapan hasil sama dengan taper landai 10°.</p>
  </details>
  <details>
  <summary><h3>D. Peran Fillet Perekat (Spew Fillet) di Tepi Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menyisakan luapan perekat berbentuk cekung mulus di tepi justru memperkuat sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ukuran dan bentuk fillet tepi untuk meredam retak awal dan melindungi celah dari air.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ujung kotak bersih vs spew fillet 45°/cekung; penurunan tegangan peel tepi 20–40%; fungsi ganda sebagai segel anti-korosi celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar dan tinggi kaki fillet ideal umumnya setara dengan tebal substrat t atau minimal 1–2 mm untuk sambungan tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengikis bersih seluruh luapan perekat (squeeze-out) yang baru keluar sampai rata permukaan; rapikan dengan spatula membentuk fillet cekung mulus sebelum curing (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengujian lap shear aluminium, sambungan dengan spew fillet rapi 45° secara konsisten mencatat beban patah 25–35% lebih tinggi dibandingkan spesimen yang tepinya dipotong rata siku. Latihan: Mengapa fillet terlalu besar dan berantakan di sisi tak terukur dapat menimbulkan celah pengumpul air pada lingkungan luar ruang?</p>
  <h4>Batas Cakupan</h4><p>Kajian tegangan sudut singular Williams di ujung bimaterial tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan proses dispensing Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan squeeze-out memakai pisau tajam sampai sedikit menggores lapisan permukaan di batas overlap.</p>
  </details>
  <details>
  <summary><h3>E. Kompatibilitas Kekakuan pada Sambungan Material Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan parameter kekakuan aksial E·t saat menyambung dua bahan seperti baja ke aluminium atau komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio kekakuan E₁·t₁ / (E₂·t₂) untuk menentukan sisi yang menjadi titik kegagalan kritis.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi tegangan selalu berpindah ke sisi ujung substrat yang lebih lentur (nilai E·t lebih kecil); cara penyeimbangan melalui penyesuaian ketebalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kekakuan aksial: R_k = (E₁ · t₁) / (E₂ · t₂). Ideal untuk sambungan seimbang adalah R_k ≈ 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila R_k sangat timpang (misal baja 2 mm ke aluminium 1 mm), perkuat sisi yang lebih lentur dengan taper/fillet ekstra atau pilih ketebalan pelat yang mendekatkan E₁·t₁ ≈ E₂·t₂ (ASTM D1002-10(2019); Groover, 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat baja (E = 200 GPa, t = 2 mm) disambung ke pelat aluminium (E = 70 GPa, t = 2 mm) memiliki rasio kekakuan R_k = (200×2)/(70×2) = 2,86. Untuk membuatnya seimbang (R_k ≈ 1), tebal aluminium perlu ditingkatkan ke ~5,7 mm. Latihan: Hitung R_k untuk sambungan baja 1,5 mm ke komposit CFRP kuasi-isotropik (E = 50 GPa, t = 3,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Model analisis pelat ortotropik penuh di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke sambungan hibrida Bab 16 dan aplikasi dissimilar logam Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sambungan dua material selalu gagal di sisi material yang lebih tebal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi, Curing, dan Keselamatan Kerja Perekat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pelaksanaan lantai produksi perekat: penakaran rasio campur, penekanan klem, siklus curing termal, serta pengendalian bahaya VOC, epoksi, dan isosianat.</p>
  <details>
  <summary><h3>A. Dispensing, Rasio Pencampuran, dan Static Mixer</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pencampuran yang menyebabkan perekat lengket permanen atau gagal mencapai kekuatan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi rasio campur berat vs volume dan prosedur purge awal pada cartridge 2K.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rasio berat (pbw) vs rasio volume (pbv); penyimpangan maksimum yang diizinkan (biasanya ±5%); fungsi static mixer heliks dan pembuangan shot pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio berat: m_B = m_A / R_w jika R_w = m_A : m_B; bila pabrik mencantumkan rasio volume dengan densitas berbeda, konversi memakai m = ρ · V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cartridge 2K: (1) ratakan kedua piston tanpa nozzle (equalizing purge); (2) pasang static mixer; (3) buang 10–15 ml pertama agar pencampuran benar-benar homogen; (4) oleskan secara merata dalam open time (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah epoksi 2K mensyaratkan rasio campur berat 2:1 (resin:hardener). Untuk 100 g resin A, diperlukan tepat m_B = 50.0 g hardener B. Bila operator mencampur menurut gelas ukur volume padahal densitas resin 1,2 g/cm³ dan hardener 1,0 g/cm³, rasio berat aktual menyimpang menjadi 2,4:1 (kelebihan resin 20%). Latihan: Hitung massa hardener untuk 150 g resin bila rasio beratnya 100:35.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi pompa gear servo meter-mix lini otomotif hanya dijelaskan prinsipnya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep open time Bab 11.B dan fillet Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengaplikasikan lem dari ujung static mixer pertama tanpa membuang porsi purge awal.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Penjepitan (Clamping) dan Pembuangan Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol arah penekanan dan besarnya gaya jepit untuk menghasilkan tebal garis lem seragam tanpa gelembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pola klem bertahap guna mencegah void udara dan keretakan akibat geseran saat gel time.</p>
  <h4>Poin bahasan</h4><p>Arah aplikasi klem dari tengah ke tepi (center-outward); hindari pergeseran relatif setelah melewati gel time; tekanan tipikal rendah-sedang (0,05–0,5 MPa untuk perekat pasta).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan jepit rata-rata P_c = F_klem / A_sambungan; pastikan F_klem cukup meratakan pelat tanpa memeras habis bondline di luar tebal spacer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan spacer atau glass beads (Bab 13.C), klem dari bagian tengah terlebih dahulu untuk mendorong udara keluar, lalu kunci pergerakan benda kerja sampai mencapai fixture strength (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat sambungan luas 25 × 100 mm (A = 2500 mm²) yang membutuhkan tekanan jepit P_c = 0,20 MPa cukup dijepit dengan gaya total F_klem = 0,20 × 2500 = 500 N (~51 kgf). Gaya jauh di atas itu hanya memeras habis lem tanpa menaikkan kekuatan. Latihan: Mengapa melepas klem lalu menggeser ulang posisi pelat tepat saat perekat mulai mengental merusak kekuatan secara permanen?</p>
  <h4>Batas Cakupan</h4><p>Kantong vakum autoclave dirgantara hanya dirujuk sebagai standar tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterulangan tebal bondline Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menggeser-geser dua pelat setelah epoksi melewati waktu gel karena posisi kurang presisi.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Curing Suhu Ruang vs Termal dan Derajat Konversi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan waktu–suhu terhadap kekuatan puncak dan suhu transisi gelas T_g akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan waktu fixture (handling), waktu beban penuh, serta manfaat post-cure termal.</p>
  <h4>Poin bahasan</h4><p>Kurva kekuatan vs waktu cure; aturan praktis Arrhenius (kenaikan 10 °C mempercepat reaksi sekitar 2× lipat); bahaya eksoterm pada penuangan massa tebal; efek post-cure menaikkan T_g.</p>
  <h4>Definisi &amp; notasi</h4><p>Handling time adalah saat sambungan mencapai ~10–20% kekuatan puncak (umumnya ≥ 1 MPa); full cure adalah ≥ 95% kekuatan puncak dan T_g desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat suhu benda kerja aktual (bukan sekadar suhu udara oven) selama curing termal; pastikan laju pendinginan dari oven tidak memicu retak tegangan sisa akibat beda α (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perekat epoksi yang memerlukan 24 jam pada 23 °C untuk full cure sering kali dapat selesai dalam sekitar 1–2 jam pada 60 °C, namun menaruh massa tebal 500 g dalam oven langsung dapat memicu thermal runaway/gosong. Latihan: Jelaskan perbedaan antara fixture time 30 menit dan full cure 24 jam pada jadwal pengujian kekuatan.</p>
  <h4>Batas Cakupan</h4><p>Kinetika DSC kurva konversi Kamal-Sourour tidak dibahas matematis.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas suhu layanan T_g Bab 11.A dan Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Mengirim produk ke pelanggan dan langsung membebani sambungan penuh begitu fixture time 30 menit tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpanan, Umur Simpan (Shelf Life), dan Penanganan Batch</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas bahan kimia perekat sebelum dipakai di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola rotasi FIFO, suhu simpan, dan pengkondisian pra-pakai perekat sensitif kelembapan.</p>
  <h4>Poin bahasan</h4><p>Batas shelf life (umumnya 6–24 bulan); bahaya kristalisasi resin epoksi pada suhu terlalu dingin; serapan air pada perekat PU/siyanoakrilat yang merusak kemasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan batch wajib mencakup: nomor lot, tanggal kedaluwarsa, viskositas tampak, dan uji kupon singkat bila mendekati batas umur simpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan wadah tertutup rapat di ruang kering 15–25 °C (kecuali instruksi khusus 2–8 °C). Bila perekat disimpan dingin, diamkan dalam wadah tertutup hingga mencapai suhu ruang sebelum dibuka agar embun tidak masuk (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu karton hardener poliuretan yang tutupnya lupa dirapatkan menyerap uap air ruangan sehingga berbuih hebat saat dicampur dan kehilangan lebih dari 40% kekuatan geser. Penerapan label tanggal buka + wadah desikan mencegah pemborosan serupa. Latihan: Apa tanda visual bahwa resin epoksi mengalami kristalisasi dingin, dan bagaimana memulihkannya dengan aman?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi penyimpanan bahan kimia berbahaya Gudang B3 secara hukum penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung konsistensi kendali mutu Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perekat kedaluwarsa dengan alasan warnanya masih terlihat cair.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Kerja Perekat: VOC, Dermatitis, dan Ventilasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kontrol paparan zat kimia aktif dari epoksi, MMA, isosianat PU, dan pelarut pembersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kontrol K3 sesuai lembar data keselamatan (SDS) untuk area perekatan industri.</p>
  <h4>Poin bahasan</h4><p>Risiko sensitisasi kulit (dermatitis alergi permanen) oleh resin/hardener epoksi; bahaya uap isosianat pada PU; sifat mudah terbakar uap MMA dan pelarut aseton; sarung tangan nitril (bukan lateks).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan paparan dasar: gunakan ventilasi ekstraksi lokal (LEV), sarung tangan nitril sekali pakai yang diganti berkala, kacamata pelindung percikan, dan larangan sumber api terbuka di dekat MMA/pelarut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur K3: (1) baca SDS Bagian 4, 7, dan 8 sebelum memakai bahan baru; (2) sediakan stasiun cuci mata; (3) tampung kain basah pelarut dalam tempat sampah logam tertutup anti-api; (4) tangani tumpahan limbah B3 sesuai prosedur (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sarung tangan lateks tipis hanya mampu menahan pelarut aseton dan resin epoksi selama hitungan menit sebelum tembus ke kulit, sehingga dapat memicu alergi permanen. Beralih ke sarung tangan nitril tebal (≥ 0,15 mm) dan penggantian rutin setiap 2 jam memberikan perlindungan jauh lebih baik. Latihan: Mengapa sumber percikan api seperti gerinda wajib dijauhkan minimal beberapa meter dari meja aplikasi MMA?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan penilaian higiene industri resmi atau pelatihan K3 bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip keselamatan umum Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Menyeka sisa lem dari kulit tangan menggunakan pelarut aseton yang justru mempercepat penyerapan zat kimia ke kulit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sambungan Hibrida Mekanik-Perekat (Bonded-Bolted dan Weldbonded)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana menggabungkan pengencang mekanik (baut, paku keling) atau las titik dengan perekat struktural menghasilkan sambungan paling aman dan tahan rambat retak di industri otomotif dan dirgantara.</p>
  <details>
  <summary><h3>A. Prinsip Pembagian Beban pada Bonded-Bolted Joint</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kekakuan awal yang tinggi dari perekat melindungi lubang baut dari beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi pembagian beban awal secara ideal antara perekat dan baut berbasis kekakuan pegas paralel.</p>
  <h4>Poin bahasan</h4><p>Dua jalur beban paralel: perekat (sangat kaku pada regangan kecil) dan baut/paku keling (mengalami slip awal lubang sebelum memikul beban penuh); peran masing-masing dalam rezim elastis vs pasca-retak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk model pegas paralel elastis linier: F_a / F_tot = K_a / (K_a + K_b) dan F_b / F_tot = K_b / (K_a + K_b), dengan K_a kekakuan geser perekat dan K_b kekakuan sambungan baut (kN/mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang sambungan hibrida, posisikan baut di ujung overlap untuk menekan tegangan kupas (peel) sekaligus mengambil alih sisa beban jika perekat rusak lokal (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu sambungan hibrida elastis, kekakuan lapisan perekat terukur K_a = 50 kN/mm sementara kekakuan baut dengan kelonggaran lubang kecil adalah K_b = 12 kN/mm. Sebelum perekat retak, perekat memikul 80.6% dari beban kerja! Jika perekat retak atau melunak karena suhu tinggi, baut mengambil alih sisa kapasitasnya sebagai penahan darurat. Latihan: Apa yang terjadi pada fraksi beban awal bila digunakan perekat PU yang jauh lebih lentur (K_a = 8 kN/mm)?</p>
  <h4>Batas Cakupan</h4><p>Model kontak baut–lubang nonlinier elastoplastis dibahas pada literatur elemen hingga lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat kekuatan Bab 11–14 dengan keandalan fail-safe Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung kapasitas patah puncak perekat + kapasitas patah puncak baut secara naif tanpa mengecek kompatibilitas regangannya.</p>
  </details>
  <details>
  <summary><h3>B. Pengurangan Konsentrasi Tegangan Lubang dan Peningkatan Umur Fatik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan manfaat utama perekat pada pelat berlubang yang terkena beban getar/siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sambungan hibrida memiliki umur fatik jauh lebih panjang dibanding sambungan baut murni.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi tegangan keliling lubang (K_t ≈ 3 pada pelat tak terbatas); peran perekat menyalurkan tegangan geser merata ke seluruh bidang sebelum mencapai tepi lubang; pengurangan fretting corrosion.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan beban lokal di tepi lubang baut secara drastis menurunkan rentang tegangan siklik Δσ sehingga menaikkan umur fatik N sesuai hukum Basquin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perekat struktural toughened ber-viskositas cukup agar tidak mengalir masuk ke celah bebas drat yang tidak diinginkan atau gunakan selongsong pelindung ulir (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada struktur panel aluminium dirgantara berbeban siklik, mengganti paku keling kering dengan paku keling + perekat struktural (bonded-riveted) meniadakan gerak gesek mikro (fretting) di sekitar lubang dan mampu memperpanjang umur fatik hingga beberapa kali lipat dibanding keling kering. Latihan: Mengapa perekat yang dipasang setelah baut dikencangkan dengan cara menyuntik ke tepi saja kurang efektif?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rambat retak Paris Law untuk panel sayap pesawat tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar evaluasi fatik Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Melubangi dan mengebor pelat pasca-curing dengan kecepatan terlalu tinggi hingga panas mata bor membakar perekat di sekeliling lubang.</p>
  </details>
  <details>
  <summary><h3>C. Filosofi Fail-Safe dan Penahan Rambat Retak (Crack Arrest)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran baut/paku keling sebagai penghenti fisik jika retak kupas atau degradasi lingkungan terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang penempatan pengencang untuk mencegah keruntuhan mendadak (zipper failure) pada perekat.</p>
  <h4>Poin bahasan</h4><p>Bahaya kegagalan getas mendadak pada sambungan perekat murni; fungsi klem tekan lokal dari baut di ujung overlap mencegah terbukanya retak peel; kriteria keselamatan wajib untuk struktur penahan beban primer.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip fail-safe: sambungan mekanik saja tetap mampu memikul beban batas layanan aman (atau beban darurat yang disyaratkan) bahkan jika diasumsikan 100% kekuatan perekat hilang akibat kebakaran atau kesalahan proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk komponen keselamatan kritis (sasis, jembatan, dirgantara), lakukan verifikasi ganda: kapasitas normal hibrida dan kapasitas sisa jika perekat rusak total (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kotak rangka kendaraan penumpang, lem epoksi menahan kekakuan torsi dan umur fatik selama pemakaian normal. Jika terjadi tabrakan atau korosi ekstrem yang melepaskan sebagian garis lem, barisan paku keling SPR/baut tetap menjaga rangka tidak terlepas mendadak. Latihan: Di mana lokasi paling efektif meletakkan 2 baut pada overlap panjang: di tengah atau dekat kedua ujung?</p>
  <h4>Batas Cakupan</h4><p>Regulasi sertifikasi kelaikan terbang CS/FAR 25.571 berada di ranah rekayasa dirgantara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas kelemahan perekat murni pada Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan baut pengaman hanya di bagian tengah overlap sehingga kedua ujung tetap bebas terkelupas.</p>
  </details>
  <details>
  <summary><h3>D. Weldbonding (Kombinasi Las Titik dan Perekat)</h3></summary>
  <p><strong>Catatan:</strong> Membahas proses penyambungan otomotif populer yang menggabungkan perekat pasta 1K dengan las titik resistansi (RSW).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan kerja weldbonding dan memahami toleransi panas lokal las terhadap perekat.</p>
  <h4>Poin bahasan</h4><p>Urutan: oles perekat → jepit panel → las titik menembus lapisan perekat (weld-through) → oven curing perekat; zona hangus lokal kecil di sekitar nugget las; penyegelan kedap air/anti-karat celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kritis: perekat harus tahan ditembus arus listrik tanpa menimbulkan percikan berlebih dan memiliki viskositas pasta yang mampu terdorong keluar dari titik kontak elektroda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali mutu: (1) pastikan tidak ada void besar di luar area nugget; (2) periksa diameter nugget dan penetrasi las sesuai standar RSW; (3) pastikan suhu oven cat (e-coat) memadai untuk cure penuh perekat 1K (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perakitan pintu mobil, teknik weldbonding mampu mengurangi jumlah titik las sekitar 30–50% dibanding las titik murni sekaligus menaikkan kekakuan panel bodi dan mencegah masuknya air penyebab karat di celah lipatan. Latihan: Mengapa perekat 2K cepat kering tidak cocok untuk proses weldbonding yang membutuhkan waktu antre di lini produksi?</p>
  <h4>Batas Cakupan</h4><p>Detail parameter arus, gaya elektroda, dan waktu las RSW berada pada buku pengelasan resistansi (Buku 42–46).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kompetensi Buku 42–46 dengan buku ini secara komplementer.</p>
  <h4>Kesalahan umum</h4><p>Memakai epoksi standar tidak-konduktif/terlalu tebal sehingga arus las titik gagal menembus pelat dan menyebabkan ledakan percikan.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Perakitan Bonded-Bolted di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan urutan kencang baut dan kontaminasi drat yang menurunkan mutu sambungan hibrida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan SOP perakitan bonded-bolted dari persiapan permukaan hingga pengencangan akhir.</p>
  <h4>Poin bahasan</h4><p>Waktu open time vs kecepatan perakitan baut; perlindungan ulir dari lem berlebih agar koefisien gesek torsi tidak kacau; pengencangan torsi tahap awal (snug) vs akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan torsi: bila perekat encer masuk ke ulir baut, koefisien gesek berubah drastis dan gaya klem (preload) aktual meleset jauh dari rumus T = K·F·d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman 5 langkah: (1) bersihkan/abrasi kedua pelat; (2) oles perekat secara merata menghindari area tepi lubang bila diperlukan; (3) pasang baut dengan bushing pelindung; (4) kencangkan merata untuk menjaga bondline konstan; (5) tunggu cure sebelum beban penuh (Groover, 2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim perakitan mengencangkan baut ke torsi penuh saat epoksi masih cair tanpa spacer sehingga ketebalan garis lem di sekitar baut hampir 0 mm (starved) sementara di tengah melengkung tebal 0,8 mm. Pemasangan spacer atau pengaturan klem merata memperbaiki keseragaman. Latihan: Apa bahaya jika perekat sudah setengah mengeras ketika baut mulai dikencangkan ke torsi akhir?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi preload baut geser-kritis konstruksi baja sipil.</p>
  <h4>Keterkaitan</h4><p>Merangkum disiplin aplikasi Bab 15 dalam konteks sambungan hibrida.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan ulang baut beberapa jam setelah fixture time yang justru mematahkan ikatan awal perekat di sekitar lubang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengujian, Inspeksi, dan Degradasi Layanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali insinyur dengan metode pengujian mekanik dasar, pemahaman degradasi lingkungan (lembap, panas, fatik), serta teknik inspeksi non-destruktif sederhana untuk sambungan non-fusion.</p>
  <details>
  <summary><h3>A. Uji Mekanik Lanjutan: T-Peel, Floating Roller, dan Fatik</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi uji geser ASTM D1002 dengan uji kepekaan kupas dan beban siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis uji mekanik yang paling sesuai untuk mendeteksi kerapuhan atau ketidakcocokan permukaan.</p>
  <h4>Poin bahasan</h4><p>Uji T-peel (ASTM D1876) untuk kelenturan/ketangguhan kupas; uji wedge/floating roller untuk durabilitas antarmuka; uji fatik siklus tinggi (kurva S–N) untuk beban bergetar.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan kekuatan kupas adalah gaya per satuan lebar (N/mm atau kN/m), berbeda dari kekuatan geser (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji dua perekat kandidat untuk rangka bergetar, jangan hanya melihat hasil ASTM D1002 statis; selalu padukan dengan uji kupas (peel) dan pengkondisian lembap-panas (ASTM D1002-10(2019); O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perekat A menunjukkan geser ASTM D1002 = 25 MPa tetapi T-peel hanya 0,8 kN/m (getas), sedangkan perekat B (toughened) memiliki geser 20 MPa namun T-peel mencapai 5,5 kN/m. Untuk sasis kendaraan yang mengalami benturan dan getaran, perekat B jauh lebih aman. Latihan: Mengapa kuat kupas tidak boleh dilaporkan dalam satuan MPa seperti kuat geser?</p>
  <h4>Batas Cakupan</h4><p>Detail perangkat kontrol hidraulik servo fatik berada di ranah pengujian material lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan ASTM D1002 pada Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih perekat murni berdasarkan angka lap shear katalog tertinggi tanpa membandingkan data peel atau ketangguhan impak.</p>
  </details>
  <details>
  <summary><h3>B. Degradasi Lingkungan: Kelembapan, Suhu Tinggi, dan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme penurunan kekuatan sambungan akibat difusi uap air ke antarmuka dan pelunakan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi retensi kekuatan sambungan pascapenuaan lingkungan (aging) dan menerapkan faktor desain aman.</p>
  <h4>Poin bahasan</h4><p>Absorpsi uap air menurunkan T_g (plastisisasi) dan melemahkan ikatan oksida logam–polimer; oksidasi termal pada suhu tinggi; ketahanan cairan otomotif (oli, bensin, glikol).</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase retensi kekuatan: R% = (τ_setelah_uji / τ_awal) × 100%. Target umum aplikasi struktural luar ruang adalah R% ≥ 70–80% setelah pengkondisian lembap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji kupon dengan merendam atau memasukkan sampel ke chamber panas-lembap (misal 60 °C / 85% RH selama 500–1000 jam) lalu uji segera sebelum air menguap kembali (ASTM D1002-10(2019); O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan epoksi aluminium tanpa primer memiliki τ_awal = 20,0 MPa. Setelah uji lembap panas 1000 jam, kekuatannya turun menjadi 15,6 MPa sehingga retensinya R% = 78.0%. Dengan primer silan, retensi naik ke atas 85%. Latihan: Hitung tegangan izin desain bila τ_awal = 22 MPa, retensi lingkungan 75%, dan faktor keamanan tambahan 2,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model difusi kelembapan Fickian 3D pada komposit.</p>
  <h4>Keterkaitan</h4><p>Menggarisbawahi pentingnya perlakuan permukaan Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengeringkan kupon hasil uji lembap di oven selama 24 jam sebelum ditarik sehingga efek plastisisasi air tersembunyi.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Non-Destruktif (NDT) Sederhana pada Sambungan Non-Fusion</h3></summary>
  <p><strong>Catatan:</strong> Memetakan teknik pemeriksaan praktis untuk mendeteksi rongga tak terisi (void) dan debonding tanpa merusak produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara inspeksi visual, uji ketuk (tap test), ultrasonik, dan uji tekan/bocor sesuai jenis sambungan.</p>
  <h4>Poin bahasan</h4><p>Brazing/soldering pipa: uji visual 360° + uji tekan hidrostatik/bocor; perekat struktural: visual fillet + coin tap test (perubahan bunyi tajam vs tumpul) + ultrasonik C-scan untuk sambungan kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip tap test: daerah terikat padat memantulkan suara jernih bernada tinggi, sedangkan daerah rongga/debonding menghasilkan bunyi redup bernada rendah (dead sound).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan inspeksi 100% non-destruktif (seperti uji bocor pipa) ditambah pengujian destruktif kupon berkala (witness coupon) di setiap awal dan akhir shift produksi (ASTM D1002-10(2019); O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel pintu berlapis aluminium–perekat, ketukan koin ringan sepanjang garis lem segera mendeteksi area 30 × 50 mm yang tidak terisi perekat lewat nada tumpulnya. Untuk pipa brazing HVAC, uji tekan N₂ dengan detektor busa sabun memastikan tidak ada lubang jarum. Latihan: Sebutkan 1 kelemahan utama uji NDT pada perekat — mengapa NDT sulit mendeteksi 'kissing bond' (kontak rapat tanpa kekuatan kimia)?</p>
  <h4>Batas Cakupan</h4><p>Standar NDT las fusion dan kriteria ISO 5817 dibahas lengkap di Buku 49.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan deteksi kegagalan kohesif/adesif Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira lulus uji ketuk atau ultrasonik otomatis membuktikan persiapan permukaan sudah bebas oli 100% (kissing bond tetap bisa lolos NDT).</p>
  </details>
  <details>
  <summary><h3>D. Uji Kupon Pengawal (Witness Coupon) dan Kendali Mutu Produksi</h3></summary>
  <p><strong>Catatan:</strong> Membangun sistem penjaminan mutu untuk proses khusus (special process) yang kekuatannya tak dapat diukur langsung secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jadwal pengambilan kupon uji guna memantau stabilitas proses brazing dan perekatan.</p>
  <h4>Poin bahasan</h4><p>Konsep special process: kekuatan sambungan akhir tidak dapat diverifikasi penuh tanpa merusak; kupon uji menggunakan bahan, lot filler/perekat, persiapan permukaan, dan siklus suhu yang persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi kupon uji tipikal: 1 set (3–5 kupon) per shift kerja, per pergantian lot perekat/filler, atau setelah perawatan mesin/oven.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tren rata-rata dan deviasi standar (SPC sederhana); hentikan lini dan investigasi bila hasil kupon turun di bawah batas kendali bawah atau modus kegagalan berubah ke AF (ASTM D1002-10(2019); O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 5 kupon epoksi rutin memiliki rata-rata τ = 21 MPa dan batas kendali bawah ditetapkan pada 16 MPa, satu hasil lot baru sebesar 14,5 MPa dengan 60% AF langsung memicu penahanan barang (quarantine) satu shift penuh untuk inspeksi ulang. Latihan: Mengapa kupon uji brazing harus ikut melewati zona panas tungku pada posisi yang mewakili rakitan terdingin?</p>
  <h4>Batas Cakupan</h4><p>Pembuatan peta kendali statistik lanjutan dibahas di buku kendali kualitas (Bab statistika industri).</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan proses Bab 6, Bab 7, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuat kupon uji di atas meja bersih laboratorium terpisah dari kondisi nyata lantai produksi.</p>
  </details>
  <details>
  <summary><h3>E. Perbaikan Lokal dan Pembongkaran (Disassembly) Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan praktis ketika sambungan brazing, soldering, atau perekat perlu dibongkar atau diperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode pembongkaran aman berdasarkan suhu leleh atau suhu degradasi termal sambungan.</p>
  <h4>Poin bahasan</h4><p>Brazing/soldering: pemanasan ulang merata untuk menarik keluar bagian (hati-hati erosi dan uap fluks); perekat struktural: pemanasan di atas T_g/suhu dekomposisi lokal untuk melemahkan ikatan lalu pengikisan bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip perbaikan brazing: bersihkan ulang celah, ganti filler baru, dan batasi jumlah siklus panas agar sifat logam induk tidak rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memperbaiki sambungan perekat, buang habis sisa lem lama secara mekanik tanpa melukai substrat, lalu ulangi seluruh prosedur degrease–abrasi–degrease Bab 12 (ASTM D1002-10(2019); O'Brien, 2004).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros bantalan yang dikunci perekat anaerobik kekuatan tinggi (merah) tidak dapat dilepas paksa pada suhu ruang tanpa merusak ulir. Pemanasan lokal ke ~250 °C dengan heat gun industri/torch ringan melunakkan polimer sehingga komponen terlepas mulus dengan torsi wajar. Latihan: Mengapa sambungan pipa brazing yang bocor tidak boleh sekadar 'ditambal' kawat filler di atas residu fluks lama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan ulang komposit termoplastik skala besar.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup pemeliharaan sebelum bab seleksi metode akhir (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mencoba melepas sambungan epoksi 1K atau anaerobik tinggi dengan kunci pipa paksa tanpa pemanasan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Seleksi Metode Non-Fusion Berdasarkan Suhu, Kekuatan, dan Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mensintesis seluruh buku menjadi matriks keputusan rekayasa, perbandingan biaya siklus hidup (LCC), serta tiga studi kasus industri nyata dari penukar panas hingga sasis otomotif.</p>
  <details>
  <summary><h3>A. Matriks Keputusan Brazing vs Soldering vs Perekat vs Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria penyaringan utama menjadi alat bantu pemilihan cepat yang dapat dipakai insinyur desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring metode non-fusion yang layak dan menyingkirkan opsi yang melanggar batas teknis proyek.</p>
  <h4>Poin bahasan</h4><p>Kriteria wajib (pass/fail): suhu layanan kontinu, logam induk sejenis/berbeda, kebutuhan konduktivitas listrik/termal, beban geser/kupas, dan batas suhu aman komponen sekitar.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot keputusan: S_j = Σ (w_i · s_ij), dengan Σ w_i = 1 dan s_ij nilai kinerja opsi j pada kriteria i (skala 1–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) eliminasi opsi yang gagal syarat wajib (misal perekat pada 400 °C atau soldering pada beban tarik struktural tinggi); (2) hitung skor terbobot pada opsi tersisa; (3) verifikasi dengan uji kupon nyata (Groover, 2020; O'Brien, 2004; ISO 9453:2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rakitan pipa radiator aluminium yang beroperasi pada 130 °C dan butuh konduktivitas termal tinggi serta kedap tekanan, brazing aluminium langsung lolos syarat wajib, sedangkan perekat gagal pada konduktivitas termal/panas dan soldering konvensional berisiko creep. Latihan: Susun bobot w_i dan beri skor untuk proyek pemasangan kaca laminasi ke rangka bus sepanjang 1,8 m.</p>
  <h4>Batas Cakupan</h4><p>Matriks ini adalah panduan seleksi awal; keputusan produksi akhir tetap wajib diverifikasi uji prototipe.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh parameter Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode termurah per gram bahan tanpa melakukan penyaringan syarat wajib suhu dan lingkungan.</p>
  </details>
  <details>
  <summary><h3>B. Batas Suhu Layanan dan Kapasitas Kekuatan Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta perbandingan kuantitatif antara suhu maksimum kontinu dan kekuatan geser tipikal semua metode buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan titik kerja proyeknya di dalam peta suhu–kekuatan untuk memastikan margin aman.</p>
  <h4>Poin bahasan</h4><p>Peta zona kerja: soldering (hingga ~100–125 °C kontinu, 15–55 MPa), perekat struktural (hingga ~90–180 °C, 10–35 MPa), brazing perak/BCuP (hingga ~200–350 °C, 100–300 MPa), brazing Cu/Ni (hingga ~450–1000 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin suhu desain: ΔT_aman = T_batas_metode − T_layanan_puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan suhu layanan puncak (termasuk kondisi abnormal singkat) saat membandingkan dengan peta, bukan suhu operasi rata-rata (Groover, 2020; O'Brien, 2004; ISO 9453:2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah braket sensor di dekat exhaust manifold mengalami suhu kontinu 240 °C dengan puncak 290 °C. Seluruh perekat epoksi standar (batas ≤ 180 °C) dan soft solder (batas ~125 °C) langsung gugur, menyisakan brazing perak (T_batas ~300–350 °C) atau brazing nikel sebagai pilihan aman. Latihan: Tentukan rentang metode yang aman untuk sambungan baja–kuningan bertekanan ringan pada suhu kerja 65 °C.</p>
  <h4>Batas Cakupan</h4><p>Angka tipikal bervariasi antar-pabrikan; rujuk lembar data resmi untuk desain final.</p>
  <h4>Keterkaitan</h4><p>Merangkum derating suhu Bab 8.E dan T_g Bab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih perekat suhu tinggi berdasar klaim 'tahan panas sesaat 250 °C' untuk operasi kontinu 24 jam.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Biaya Siklus Hidup (LCC) per Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya total kepemilikan sambungan dengan memasukkan modal alat, bahan, energi, tenaga kerja, dan tingkat cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan biaya efektif per sambungan antara brazing, soldering, dan perekatan pada volume produksi berbeda.</p>
  <h4>Poin bahasan</h4><p>Komponen biaya: CAPEX (tungku/induksi/dispenser/oven), bahan habis pakai (filler/fluks/lem/primer), tenaga kerja &amp; pembersihan pascaproses, energi listrik/gas, dan biaya rework/scrap.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya rata-rata per sambungan: C_unit = (CAPEX_amortisasi / N) + c_bahan + c_energi + c_tenaga + c_scrap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan berhenti pada harga per kg bahan pengisi; hitung biaya total per unit terpasang termasuk waktu siklus (takt time) dan pembersihan residu fluks (Groover, 2020; O'Brien, 2004; ISO 9453:2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batch N = 10.000 sambungan, skenario brazing memiliki alokasi modal/tooling $5.000 dengan biaya variabel $1,25/unit sehingga C_unit = 1.75 USD/unit. Skenario perekat struktural memiliki modal/fixture $3.000 dengan biaya variabel $0,85/unit sehingga C_unit = 1.15 USD/unit. Selisih biaya menjadi $0,60/unit ($6.000 untuk seluruh batch). Latihan: Pada volume berapakah tambahan modal $15.000 untuk otomasi dispensing terbayar bila menghemat $0,25/unit?</p>
  <h4>Batas Cakupan</h4><p>Pajak, bunga modal, dan depresiasi akuntansi tidak dimasukkan dalam formula sederhana ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas titik impas torch vs induksi Bab 6.E ke seluruh metode buku.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli sebatang kawat perak terhadap sebotol lem tanpa menghitung jam kerja pembersihan fluks.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Terpadu: Pipa HVAC, Penukar Panas, dan Sasis Kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh alur desain buku ini pada tiga contoh industri berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi singkat metode, bahan pengisi/perekat, persiapan permukaan, dan pengujian untuk kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: Pipa HVAC tembaga–tembaga (BCuP-5 tanpa fluks, torch/induksi, uji tekan N₂); Kasus 2: Penukar panas stainless 316L (furnace/vakum brazing BNi-2, celah ketat, bebas erosi); Kasus 3: Panel bodi aluminium–komposit sasis (epoksi/PU + paku keling hibrida, grit blast/primer).</p>
  <h4>Definisi &amp; notasi</h4><p>Format spesifikasi mini: [Pasangan Substrat] → [Metode &amp; Standar] → [Filler/Perekat] → [Celah/Tebal] → [Uji Penerimaan].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan studi kasus ini sebagai templat pemeriksaan desain (design review checklist) saat memulai proyek penyambungan non-fusion baru (Groover, 2020; O'Brien, 2004; ISO 9453:2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Kasus 1 (pipa HVAC D = 19,05 mm), dipilih BCuP-5 (self-fluxing pada Cu–Cu, daktilitas baik untuk getaran kompresor), celah radial 0,05–0,075 mm, torch brazing dengan purge gas nitrogen kering di dalam pipa untuk mencegah kerak oksida internal, lalu uji tekan bocor. Latihan: Susun spesifikasi mini serupa untuk menyambung kaca jendela bus ke rangka baja cat dasar.</p>
  <h4>Batas Cakupan</h4><p>Gambar kerja detail fabrikasi dan kode bejana tekan penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan aplikasi praktis Bab 4, 6, 7, 11, 12, 16, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan purge gas N₂ internal saat mem-brazing pipa pendingin tembaga sehingga serpihan oksida menyumbat katup ekspansi kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Standar Mutu dan Daftar Periksa Kesiapan Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan daftar periksa akhir terverifikasi sebelum rancangan non-fusion dilepas ke lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan dokumen desain, prosedur kerja, keselamatan, dan rencana uji mutu sambungan.</p>
  <h4>Poin bahasan</h4><p>Peta standar rujukan utama: AWS C3.4 (torch brazing), AWS C3.5 (induction brazing), ISO 9453:2020 (paduan soft solder), ASTM D1002-10(2019) (uji lap shear perekat); checklist 8 poin kesiapan produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan produksi (Production Readiness) berarti material, celah, kebersihan permukaan, profil termal/cure, K3, dan uji kupon telah terdokumentasi dan lulus uji prototipe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan akhir menggunakan 8 pertanyaan: (1) metode &amp; standar sudah ditetapkan? (2) batas suhu aman? (3) toleransi celah/bondline sesuai? (4) kompatibilitas logam induk dicek (misal tanpa BCuP pada baja)? (5) prosedur pembersihan &amp; floor life jelas? (6) profil panas/curing tervalidasi? (7) K3/LEV terpasang? (8) rencana uji NDT &amp; kupon terjadwal? (Groover, 2020; O'Brien, 2004; ISO 9453:2020; ASTM D1002-10(2019)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum produksi massal radiator 10.000 unit/bulan dimulai, audit 8 poin menemukan bahwa operator belum memiliki jadwal penggantian air bilas fluks dan belum memasang batas waktu tunggu pascapembersihan. Koreksi kedua butir tersebut mencegah potensi cacat korosi lapangan. Latihan: Terapkan checklist 8 poin pada salah satu rakitan sambungan di tempat kerja atau proyek Anda.</p>
  <h4>Batas Cakupan</h4><p>Standar sistem manajemen mutu korporat (ISO 9001) berada di luar pembahasan teknis buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri seluruh rangkaian Buku 47 dan merujuk kembali ke Buku 48 (stainless, Al, Ti) dan Buku 49 (cacat las &amp; NDT).</p>
  <h4>Kesalahan umum</h4><p>Langsung melepaskan rancangan prototipe yang berhasil dibuat tangan teknisi senior ke lini produksi massal tanpa SOP tertulis.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Groover, M. P. (2020). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (ed. ke-7). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-47531-6.</li>
<li>O'Brien, R. L. (Ed.). (2004). <em>Welding Handbook, Vol. 2: Welding Processes, Part 1</em> (ed. ke-9). Miami, FL: American Welding Society. ISBN 0-87171-729-8.</li>
<li>Kou, S. (2020). <em>Welding Metallurgy</em> (ed. ke-3). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-52481-6.</li>
<li>American Welding Society. <em>AWS C3.4: Specification for Torch Brazing</em>. Miami, FL: AWS.</li>
<li>American Welding Society. <em>AWS C3.5: Specification for Induction Brazing</em>. Miami, FL: AWS.</li>
<li>ISO 9453:2020. <em>Soft solder alloys — Chemical compositions and forms</em> (ed. ke-4). Geneva: International Organization for Standardization.</li>
<li>ASTM D1002-10(2019). <em>Standard Test Method for Apparent Shear Strength of Single-Lap-Joint Adhesively Bonded Metal Specimens by Tension Loading (Metal-to-Metal)</em>. West Conshohocken, PA: ASTM International.</li>
</ul>
