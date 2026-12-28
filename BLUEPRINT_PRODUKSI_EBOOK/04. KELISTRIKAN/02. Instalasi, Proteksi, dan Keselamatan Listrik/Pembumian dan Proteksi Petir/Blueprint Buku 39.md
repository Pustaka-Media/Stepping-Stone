<h1>Pengukuran Resistansi Tanah: Fall-of-Potential dan Clamp-On</h1>
<h2>Daftar Bab Buku 39</h2>
<p><strong>Batas Cakupan:</strong> Prinsip dasar resistansi tanah (R_E), resistivitas tanah (ρ), dan impedansi pembumian kompleks (Z_E); kerangka standar dan regulasi Indonesia (IEEE Std 81-2012, IEC 60364-6, IEC 61557-5:2019, ASTM G57, PUIL 2020 / SNI 0225:2020, Permen ESDM No. 7 Tahun 2021, serta Permenaker No. 12/2015 dan No. 31/2015); K3 pengujian lapangan dan isolasi tegangan liar; spesifikasi instrumen uji pembumian; metode 2-kutub (dead-earth); metode Fall-of-Potential 3-kutub dan aturan 62%; metode kemiringan (Slope Method / Tagg 0,2/0,4/0,6C); metode kurva berpotongan (intersecting curves) dan triangulasi 3-titik; metode 4-kutub (4-wire Kelvin); pengukuran selektif (3-kutub + klem arus); metode clamp-on / dual-clamp (stakeless); pengukuran resistivitas tanah Wenner 4-pin, Schlumberger, Barnes Layer, dan kotak tanah (soil box); interpretasi profil tanah berlapis dan variasi musim/korosivitas; pengukuran impedansi frekuensi tinggi dan uji impuls (4/10 &mu;s dan 10/350 &mu;s); pengukuran tegangan sentuh, tegangan langkah, dan staged fault test; kalibrasi SNI ISO/IEC 17025 dan ketidakpastian GUM; serta dokumentasi pelaporan SLO/Riksa Uji dan studi kasus terpadu. TIDAK membahas desain jaringan pembumian TN/TT/IT (Buku 34), derivasi dimensi fisik elektroda batang/pelat (Buku 35), perancangan proteksi petir eksternal (Buku 36), koordinasi SPD Tipe 1/2/3 (Buku 37), prinsip dan aplikasi GFCI/ELCB 30 mA (Buku 38), maupun survei geofisika eksplorasi dalam (Bidang 09 Ilmu Lingkungan).</p>

<details>
<summary><h2>Bab 1: Prinsip Dasar Pengukuran Resistansi Tanah dan Impedansi Pembumian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan fisika pengukuran pembumian dengan membedakan resistansi elektroda bumi, resistivitas tanah, dan impedansi frekuensi tinggi serta menetapkan batas cakupan buku terhadap Buku 34–38 dan kajian geofisika Bidang 09.</p>

  <details>
  <summary><h3>A. Perbedaan resistansi tanah, resistivitas tanah, dan impedansi pembumian</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ketiga besaran listrik utama yang sering tertukar saat pengujian lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara kuantitatif definisi, satuan SI, dan fungsi pengukuran antara resistansi tanah (R_E), resistivitas tanah (ρ), dan impedansi pembumian (Z_E).</p>
  <h4>Poin bahasan</h4><p>Konsep R_E sebagai hambatan total antara elektroda dan tanah jauh; ρ sebagai sifat intrinsik medium tanah homogen; Z_E yang memasukkan komponen reaktansi induktif pada arus transien; hubungan dasar dari model elektroda batang tunggal di tanah seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>R_E: resistansi tanah (Ω); ρ: resistivitas tanah (Ω·m); Z_E = R_E + jωL_E: impedansi tanah kompleks (Ω); ω = 2πf: frekuensi sudut (rad/s); L_E: induktansi diri elektroda (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk uji frekuensi rendah (50 Hz hingga beberapa kHz pendek), Z_E ≈ R_E = V_ES / I_EH. Untuk elektroda batang vertikal panjang L dan jari-jari r di tanah seragam: R_E ≈ (ρ / 2πL) · [ln(4L/r) − 1]. Langkah identifikasi: (1) tentukan apakah objek berupa tanah asli (ukur ρ) atau elektroda terpasang (ukur R_E/Z_E); (2) pilih rentang frekuensi uji sesuai tujuan proteksi (daya 50 Hz vs petir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tembaga L = 3 m, r = 0,008 m pada tanah ρ = 100 Ω·m memiliki R_E ≈ (100 / (2π·3)) · [ln(12/0,008) − 1] ≈ 5,305 · (7,313 − 1) ≈ 33,5 Ω. Latihan: hitung R_E teoretis jika ρ turun menjadi 40 Ω·m dan bandingkan dengan syarat 5 Ω; nyatakan berapa persen perubahan Z_E jika f = 50 Hz dan L_E = 5 µH (X_L = 0,00157 Ω, diabaikan).</p>
  <h4>Batas Cakupan</h4><p>Membahas definisi dan klasifikasi besaran uji [S1][S2]. Tidak mengulang derivasi desain fisik pelat/kisi/pondasi (dibahas di Buku 35).</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menjadi fondasi istilah untuk seluruh Bab 2–18 dan menyambung prasyarat konsep pembumian dari Buku 34–35.</p>
  <h4>Kesalahan umum</h4><p>Menyebut nilai Ω·m untuk hasil uji earth resistance tester atau menyamakan resistansi 50 Hz dengan impedansi impuls petir.</p>
  </details>

  <details>
  <summary><h3>B. Konsep area resistansi dan tanah jauh (remote earth)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distribusi jatuh potensial radial di sekitar elektroda bumi dan syarat jarak referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi resistansi kumulatif di sekitar elektroda hemisferis dan menentukan jarak efektif menuju zona tanah jauh.</p>
  <h4>Poin bahasan</h4><p>Model elektroda hemisferis berjari-jari r_0; distribusi rapat arus J(r) = I / (2πr²); akumulasi potensial V(r) dari r_0 hingga tak hingga; definisi resistance area (zona pengaruh) dan tumpang tindih dua area resistansi.</p>
  <h4>Definisi &amp; notasi</h4><p>r_0: jari-jari hemisfer ekuivalen (m); r: jarak radial dari pusat elektroda (m); J(r): rapat arus (A/m²); V(r): potensial terhadap tanah jauh (V); R(r): fraksi resistansi dalam radius r (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan hukum Ohm diferensial E = ρJ, potensial di permukaan bumi: V(r) = ρI / (2πr). Resistansi antara r_0 dan jarak x adalah R(x) = (ρ / 2π) · (1/r_0 − 1/x). Fraksi resistansi total: f(x) = R(x)/R_total = 1 − r_0/x. Pada x = 10·r_0 tercapai 90% resistansi total; pada x = 20·r_0 tercapai 95%. Prosedur lapangan: pastikan probe bantu ditempatkan di luar area resistansi elektroda uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektroda ekuivalen r_0 = 0,5 m di tanah ρ = 80 Ω·m memiliki R_total = 80/(2π·0,5) = 25,46 Ω. Pada jarak x = 5 m (10·r_0), R(5) = 22,92 Ω (90%). Latihan: tentukan jarak radial minimum agar 98% dari R_total sudah tercapai untuk elektroda berdiameter 1,2 m.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada model tanah homogen isotropik semi-tak-terbatas [S1]. Perhitungan elektroda kisi kompleks diserahkan ke Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menjadi dasar teoretis aturan penempatan probe pada Bab 6 (Fall-of-Potential) dan Bab 7 (Slope Method).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh resistansi tanah terkumpul tepat pada permukaan logam elektroda sehingga probe diletakkan terlalu dekat.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip injeksi arus dan pengukuran rasio tegangan V/I pada arus bolak-balik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan penggunaan sinyal AC frekuensi non-50 Hz dan pemisahan jalur arus-tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan pemilihan arus bolak-balik untuk mencegah polarisasi elektrolitik dan memisahkan jalur injeksi arus dari jalur sensor potensial.</p>
  <h4>Poin bahasan</h4><p>Fenomena polarisasi galvanik dan tegangan DC tanah pada uji searah; prinsip sumber arus AC terisolasi; penghindaran frekuensi jaringan 50/60 Hz beserta harmonisanya (misal 94 Hz, 105 Hz, 128 Hz, 1470 Hz); impedansi masukan tinggi pada voltmeter uji.</p>
  <h4>Definisi &amp; notasi</h4><p>I_test: arus injeksi AC uji (A); V_meas: tegangan terukur antara E dan S (V); Z_in: impedansi masukan voltmeter (Ω); R_S: resistansi kontak probe potensial S (Ω); e_pol: kesalahan pembagian tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian voltmeter membentuk pembagi tegangan dengan R_S sehingga tegangan terbaca V_meas = V_asli · Z_in / (Z_in + R_S). Galat pembagian tegangan: e_pol ≈ −(R_S / Z_in) × 100%. Prosedur desain uji: gunakan alat dengan Z_in &ge; 1 MΩ (umumnya lebih dari 10 MΩ) dan pilih frekuensi uji f_test yang tidak berimpit dengan 50 Hz atau harmonisa ke-n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila R_S = 10 kΩ dan Z_in = 1 MΩ, maka e_pol ≈ −(10.000/1.000.000)×100% = −1,0%. Jika Z_in hanya 100 kΩ (alat murah), galat membesar menjadi −9,1%. Latihan: hitung Z_in minimum agar galat akibat R_S = 25 kΩ tetap di bawah 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip elektris pengukuran lapangan [S1][S3]. Desain elektronik internal PCB alat tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Melanjutkan prinsip fisika Bab 1.B dan mendasari spesifikasi instrumen IEC 61557-5 pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan multimeter DC biasa untuk mengukur resistansi tanah sehingga bacaan rusak akibat tegangan polarisasi dan arus liar.</p>
  </details>

  <details>
  <summary><h3>D. Kurva potensial permukaan bumi dan karakteristik zona dataran (plateau)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk kurva R terhadap jarak probe potensial pada pengujian lurus dan cara membaca plateau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kurva jatuh potensial ideal (memiliki plateau horizontal) versus kurva miring akibat tumpang tindih probe bantu.</p>
  <h4>Poin bahasan</h4><p>Kurva sigmoidal potensial di antara E dan H; gradien tegangan tinggi dekat E dan H; daerah netral di tengah (gradien dV/dx → 0); dampak jarak E–H terlalu pendek terhadap hilangnya zona datar; perubahan bentuk kurva pada tanah berlapis.</p>
  <h4>Definisi &amp; notasi</h4><p>x: jarak probe S dari elektroda uji E (m); D: jarak total dari E ke probe arus H (m); dR/dx: kemiringan kurva resistansi semu (Ω/m); ΔR_rel: deviasi relatif antar bacaan uji (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi kurva: (1) ukur R pada posisi S = 10%, 20%, …, 90% dari D; (2) plot grafik R terhadap x; (3) periksa kemiringan relatif ΔR_rel = |R_i − R_ref| / R_ref × 100% di sekitar 50%–70% D; (4) jika kurva membentuk plateau dengan variasi kurang dari 10% (atau kurang dari 5% untuk pengujian presisi), nilai rata-rata plateau diterima sebagai R_E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada D = 40 m, bacaan di x = 16 m, 20 m, 24 m, 28 m berturut-turut 4,10 Ω, 4,18 Ω, 4,22 Ω, dan 4,26 Ω. Variasi terhadap 24 m (60% D) hanya −2,8% hingga +0,9%, menandakan plateau valid dengan R_E ≈ 4,2 Ω. Latihan: evaluasi dataset D = 20 m dengan R = [2,1; 3,4; 4,8; 6,2] Ω dan jelaskan mengapa belum valid.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada interpretasi geometris kurva 3-kutub [S1][S2]. Algoritma numerik Tagg dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menghubungkan model radial Bab 1.B ke verifikasi lapangan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil 1 titik bacaan di 62% tanpa mengecek titik kiri-kanannya untuk membuktikan keberadaan plateau.</p>
  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dalam rumpun Pembumian dan Proteksi Petir</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara pengukuran pembumian Buku 39 dengan buku tetangga 34–38 dan survei geofisika Bidang 09.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku rujukan yang tepat untuk setiap kebutuhan proyek: arsitektur sistem, desain elektroda, LPS, SPD, RCCB, atau pengukuran lapangan.</p>
  <h4>Poin bahasan</h4><p>Peran Buku 34 (sistem TN/TT/IT), Buku 35 (desain/konstruksi elektroda fisik), Buku 36 (LPS eksternal), Buku 37 (SPD internal), Buku 38 (GFCI/ELCB 30 mA), dan Buku 39 (verifikasi/pengukuran resistansi, resistivitas, impedansi, dan tegangan permukaan); batas pemisah dari geofisika dalam Bidang 09.</p>
  <h4>Definisi &amp; notasi</h4><p>LPS: Lightning Protection System; SPD: Surge Protection Device; GFCI/RCCB: proteksi arus sisa 30 mA; ERT: Electrical Resistivity Tomography (geofisika dalam, di luar cakupan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks rujukan proyek: (1) tentukan jenis sistem TN/TT/IT → rujuk Buku 34; (2) rancang ukuran &amp; jumlah batang/kisi → rujuk Buku 35; (3) rancang penangkap petir eksternal → rujuk Buku 36; (4) ukur dan verifikasi nilai R_E, ρ dangkal (&le; 30–50 m), serta tegangan langkah/sentuh → gunakan Buku 39; (5) eksplorasi akuifer/tambang kedalaman lebih dari 50–100 m → rujuk Bidang 09.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang teknisi diminta memverifikasi apakah tahanan tanah gedung kantor yang sudah terpasang memenuhi syarat &le; 5 Ω setelah musim kemarau panjang; tugas ini sepenuhnya berada dalam cakupan Buku 39 (Bab 6, 11, dan 18). Latihan: petakan 5 tugas commissioning gardu induk baru ke nomor buku 34–39 yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan bawah permukaan untuk eksplorasi mineral, geoteknik dalam, atau hidrogeologi (Bidang 09 Ilmu Lingkungan).</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menjadi panduan navigasi lintas buku sebelum memasuki standar dan regulasi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai buku pengukuran ini untuk menentukan jumlah down conductor petir atau kapasitas arus hubung singkat SPD tanpa merujuk Buku 36–37.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kerangka Standar, Regulasi Indonesia, dan Kriteria Penerimaan Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan standar teknis internasional (IEEE, IEC, ASTM) dan regulasi nasional Indonesia yang mengatur metode pengukuran serta ambang nilai resistansi tanah yang wajib dipenuhi.</p>

  <details>
  <summary><h3>A. IEEE Std 81-2012: panduan utama pengukuran resistivitas, impedansi, dan potensial bumi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur klausul dan metode uji yang diakui dalam IEEE Std 81-2012.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap jenis pengukuran lapangan (resistivitas, impedansi tanah, tegangan sentuh/langkah) ke bagian relevan IEEE Std 81-2012.</p>
  <h4>Poin bahasan</h4><p>Ruang lingkup IEEE Std 81-2012 (revisi dari edisi 1983); pengelompokan metode arus rendah vs arus tinggi (staged fault); panduan pemilihan titik referensi dan koreksi interferensi; rujukan silang dengan IEEE Std 80-2013 untuk batas keselamatan gardu induk.</p>
  <h4>Definisi &amp; notasi</h4><p>GPR: Ground Potential Rise (V); I_f: arus gangguan tanah aktual (A); V_touch: tegangan sentuh (V); V_step: tegangan langkah (V); ρ_a: resistivitas semu (Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penggunaan IEEE Std 81-2012: (1) lakukan survei resistivitas Wenner 4-pin sebelum desain; (2) pilih metode FoP/Slope/Intersecting Curves sesuai ukuran kisi saat komisioning; (3) jika arus uji rendah tak cukup, pertimbangkan injeksi terisolasi frekuensi geser atau staged fault; (4) ukur V_touch dan V_step pada titik kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gardu induk 150 kV dengan diagonal kisi 90 m memerlukan jarak C minimum 450 m untuk FoP konvensional; jika lahan tidak cukup, IEEE Std 81-2012 mengarahkan ke Slope Method atau pengujian injeksi arus tinggi. Latihan: identifikasi 3 metode uji dalam IEEE Std 81-2012 untuk lokasi perkotaan tanpa akses tanah terbuka.</p>
  <h4>Batas Cakupan</h4><p>Merujuk pedoman uji IEEE Std 81-2012 [S1]. Perhitungan batas tegangan sentuh/langkah yang diizinkan berdasarkan berat badan 50/70 kg mengacu Buku 34–35 dan IEEE Std 80.</p>
  <h4>Keterkaitan</h4><p>Sumber: SNI 0225:2020 (PUIL 2020) / Permen ESDM 7/2021 [S4] dan Permenaker 12/2015 &amp; 31/2015 [S5]. Menjadi acuan teknis internasional utama yang diterjemahkan ke spesifikasi instrumen pada Bab 4 dan prosedur Bab 6–16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan IEEE Std 81 sebagai pengganti batas ambang hukum lokal Indonesia tanpa mengecek PUIL 2020 dan Permenaker.</p>
  </details>

  <details>
  <summary><h3>B. IEC 60364-6 dan ketentuan verifikasi instalasi tegangan rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban pengujian resistansi elektroda bumi dalam tahap verifikasi awal dan berkala IEC 60364-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prosedur verifikasi resistansi elektroda bumi serta batas toleransi pergeseran probe sesuai IEC 60364-6.</p>
  <h4>Poin bahasan</h4><p>Peran Bagian 6 IEC 60364 (verifikasi awal dan periodik); uji kontinuitas PE sebelum uji resistansi; ketentuan pergeseran probe S ±6 m dengan batas variasi &le; 10%; alternatif pengukuran impedansi lingkar gangguan (loop impedance Z_s) untuk sistem TT pada kondisi darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_s: impedansi lingkar gangguan tanah (Ω); I_a: arus pemutusan gawai proteksi (A); U_L: batas tegangan sentuh konvensional (50 V AC normal / 25 V lingkungan lembap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria koordinasi sistem TT sesuai IEC 60364-4-41/6: R_A × I_a &le; 50 V (di mana R_A adalah jumlah resistansi elektroda dan konduktor PE). Langkah verifikasi: (1) buka hubungan ke PE/PEN bila mengukur R_E terisolasi; (2) lakukan 3 pengukuran dengan pergeseran S ±6 m; (3) pastikan selisih tiap bacaan terhadap nilai tengah &le; 10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalasi TT diproteksi RCD I_Δn = 30 mA (I_a = 0,03 A), maka batas teoretis R_A &le; 50 / 0,03 = 1.667 Ω (praktik tetap jauh lebih rendah, misal &le; 5 Ω atau &le; 100 Ω sesuai kebijakan lokal). Jika tanpa RCD, menggunakan MCB 16 A kurva C (I_a = 160 A), batas R_A &le; 50/160 = 0,31 Ω (sangat sulit tercapai tanpa RCD). Latihan: hitung R_A maksimum untuk RCD 300 mA pada area konstruksi (U_L = 25 V).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi tegangan rendah IEC 60364-6 [S2]. Pemilihan kurva MCB/RCD dibahas rinci di buku proteksi lain.</p>
  <h4>Keterkaitan</h4><p>Sumber: SNI 0225:2020 (PUIL 2020) / Permen ESDM 7/2021 [S4] dan Permenaker 12/2015 &amp; 31/2015 [S5]. Menghubungkan teori plateau Bab 1.D ke standar verifikasi resmi instalasi gedung.</p>
  <h4>Kesalahan umum</h4><p>Mengukur R_E pada sistem TN tanpa melepas ikatan ke netral PLN sehingga yang terbaca sebenarnya impedansi jaringan utilitas.</p>
  </details>

  <details>
  <summary><h3>C. ASTM G57 dan standar uji resistivitas tanah lapangan maupun laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cakupan standar ASTM G57 untuk metode Wenner 4-elektroda dan soil box.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penerapan ASTM G57 di lapangan (in-situ) dan di laboratorium (soil box) serta kaitannya dengan analisis korosi.</p>
  <h4>Poin bahasan</h4><p>Ketentuan ASTM G57-06 (2017/2020) untuk pengukuran resistivitas tanah; spasi elektroda seragam dan syarat kedalaman tanam pin &le; 1/20 spasi; penggunaan kotak tanah (soil box) untuk sampel terganggu/tak terganggu; klasifikasi korosivitas tanah berdasarkan resistivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>a: spasi antar-pin Wenner (cm atau m); b: kedalaman penanaman pin (cm atau m); R: resistansi terbaca (Ω); ρ: resistivitas tanah (Ω·cm atau Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi satuan praktis: 1 Ω·m = 100 Ω·cm. Pada tanah homogen dengan b &le; a/20: ρ (Ω·m) = 2πaR (a dalam meter) atau ρ (Ω·cm) = 191,5 × a(ft) × R(Ω). Dalam ASTM G57, untuk pengukuran in-situ lakukan pembacaan pada serangkaian spasi standar dan catat kadar air serta suhu sampel bila menggunakan soil box.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan Wenner dengan a = 3 m menghasilkan R = 2,65 Ω, sehingga ρ = 2π × 3 × 2,65 = 49,95 Ω·m ≈ 5.000 Ω·cm (kategori tanah korosif sedang menurut rentang 3.000–5.000 Ω·cm AWWA). Latihan: konversikan ρ = 1.850 Ω·cm ke Ω·m dan nilai tingkat risiko korosi terhadap pipa/elektroda baja galvanis.</p>
  <h4>Batas Cakupan</h4><p>Menetapkan standar uji ρ menurut ASTM G57 [S3]. Analisis katodik dan kimia korosi lanjutan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sumber: SNI 0225:2020 (PUIL 2020) / Permen ESDM 7/2021 [S4] dan Permenaker 12/2015 &amp; 31/2015 [S5]. Menjadi dasar prosedural Bab 12 (Wenner 4-pin) dan Bab 13 (Barnes Layer &amp; Soil Box).</p>
  <h4>Kesalahan umum</h4><p>Menancapkan pin Wenner terlalu dalam (misal 30 cm saat spasi a = 1 m) sehingga rumus sederhana 2πaR menjadi bias.</p>
  </details>

  <details>
  <summary><h3>D. Regulasi Indonesia: PUIL 2020 (SNI 0225:2020) dan Permenaker No. 12/2015 serta No. 31/2015</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ambang batas nilai resistansi pembumian dalam regulasi ketenagalistrikan dan K3 di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai batas resistansi pembumian yang berlaku pada proyek instalasi listrik umum, proteksi petir, dan peralatan khusus di Indonesia.</p>
  <h4>Poin bahasan</h4><p>Kewajiban SNI 0225:2020 (PUIL 2020) melalui Permen ESDM No. 7 Tahun 2021; ketentuan K3 listrik Permenaker RI No. 12 Tahun 2015; ambang &le; 5 Ω untuk sistem pembumian instalasi listrik dan sistem proteksi petir (Permenaker RI No. 31 Tahun 2015 perubahan atas Per.02/MEN/1989); target lebih ketat (&le; 1–2 Ω) untuk ruang server/telekomunikasi sesuai spesifikasi teknis pemilik.</p>
  <h4>Definisi &amp; notasi</h4><p>R_E,max: ambang resistansi pembumian maksimum sesuai regulasi (Ω); SLO: Sertifikat Laik Operasi; Riksa Uji: pemeriksaan dan pengujian K3 berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penentuan kriteria lulus/gagal proyek Indonesia: (1) identifikasi peruntukan (gedung umum, industri, LPS, gardu PLN, pusat data); (2) terapkan ambang terketat di antara regulasi pemerintah (&le; 5 Ω untuk pembumian umum/LPS) dan spesifikasi kontrak (misal &le; 1 Ω untuk telekomunikasi); (3) wajibkan pengujian berkala minimal setahun sekali pada pemeriksaan K3 petir sesuai Permenaker.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalasi pabrik memiliki 2 sistem pembumian: panel daya utama terukur 3,8 Ω (memenuhi &le; 5 Ω), sedangkan penangkal petir eksternal terukur 6,4 Ω (gagal terhadap batas &le; 5 Ω Permenaker No. 31/2015 dan wajib diperbaiki/ditambah elektroda). Latihan: susun daftar kriteria penerimaan untuk pusat data yang memuat panel LV, UPS, LPS, dan menara telekomunikasi.</p>
  <h4>Batas Cakupan</h4><p>Menyoroti batas nilai ukur untuk kepatuhan di Indonesia [S4][S5]. Prosedur administratif penerbitan SLO dibahas penuh pada Buku 32.</p>
  <h4>Keterkaitan</h4><p>Sumber: SNI 0225:2020 (PUIL 2020) / Permen ESDM 7/2021 [S4] dan Permenaker 12/2015 &amp; 31/2015 [S5]. Menghubungkan aturan IEC/IEEE Bab 2.A–B ke kewajiban hukum nasional dan format laporan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan angka 25 Ω dari rujukan luar negeri (misal NEC pasal elektroda tunggal tanpa syarat) pada proyek di Indonesia yang mewajibkan &le; 5 Ω.</p>
  </details>

  <details>
  <summary><h3>E. Klasifikasi nilai target pembumian berdasarkan fungsi sistem dan kondisi khusus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan praktis rentang nilai resistansi target lintas jenis fasilitas tanpa menyamaratakan semua kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan desain &le; 5 Ω, &le; 2 Ω, &le; 1 Ω, hingga kurang dari 0,5 Ω beserta implikasi biaya dan kompleksitas pengukurannya.</p>
  <h4>Poin bahasan</h4><p>Target pembumian gardu induk tegangan tinggi/ekstra tinggi (kurang dari 0,5 Ω–1 Ω); gardu distribusi/transformator TM (&le; 1–5 Ω sesuai SPLN/spesifikasi utilitas); instalasi gedung &amp; LPS (&le; 5 Ω); fasilitas telekomunikasi/data center (&le; 1–2 Ω); alasan teknis pengukuran presisi 4-kutub saat target kurang dari 1 Ω.</p>
  <h4>Definisi &amp; notasi</h4><p>R_target: target resistansi rancangan (Ω); R_kontak: resistansi sambungan klem/kabel uji (Ω); ΔR_margin: cadangan keamanan musiman terhadap batas regulasi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menentukan margin komisioning musiman: jika pengukuran dilakukan saat musim hujan, terapkan margin desain R_uji_hujan &le; 0,6 × R_target (atau berbasis faktor koreksi musiman lokal) agar saat musim kemarau nilai tidak melampaui R_target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target akhir tahun sebuah pabrik adalah &le; 5,0 Ω. Jika uji dilakukan setelah hujan lebat dengan faktor koreksi kering lokal 1,45, maka bacaan musim hujan harus &le; 5,0 / 1,45 = 3,45 Ω. Latihan: hitung batas lulus musim hujan untuk target telekomunikasi &le; 1,0 Ω jika faktor musiman kering mencapai 1,6.</p>
  <h4>Batas Cakupan</h4><p>Menekankan target operasional untuk verifikasi [S1][S4]. Teknik penurunan resistansi fisik (bentonit/deep rod) dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: SNI 0225:2020 (PUIL 2020) / Permen ESDM 7/2021 [S4] dan Permenaker 12/2015 &amp; 31/2015 [S5]. Menjembatani standar Bab 2.D dengan strategi kompensasi musiman Bab 14 dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem lulus karena terukur 4,8 Ω tepat setelah hujan deras tanpa mempertimbangkan lonjakan nilai di musim kemarau.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Keselamatan Kerja (K3), Tegangan Liar, dan Isolasi Sebelum Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan protokol keselamatan kerja saat pengujian pembumian di fasilitas aktif maupun baru, mencakup risiko GPR, arus liar, prosedur LOTO, kategori keselamatan instrumen, dan APD.</p>

  <details>
  <summary><h3>A. Bahaya kenaikan potensial tanah (GPR) dan tegangan kejut saat pengujian</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi skenario tegangan mematikan pada kabel uji panjang saat terjadi gangguan di sistem tenaga terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis risiko GPR ketika kabel probe potensial atau arus direntangkan keluar pagar gardu induk dan menerapkan zona aman.</p>
  <h4>Poin bahasan</h4><p>Mekanisme GPR = I_g × R_grid selama gangguan hubung singkat ke tanah di gardu aktif; tegangan transfer yang terbawa melalui kabel uji berisolasi dari tanah jauh ke tangan operator; bahaya sentuh simultan antara elektroda uji yang dilepas ikatannya dan struktur bangunan.</p>
  <h4>Definisi &amp; notasi</h4><p>GPR: Ground Potential Rise (V); I_g: arus gangguan ke tanah yang mengalir lewat kisi (A); V_transfer: tegangan beda potensial antara tanah jauh dan kisi aktif (V); U_safe: batas aman kerja sesaat (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terjadi gangguan 1-fasa ke tanah dengan I_g = 2.000 A pada kisi R_grid = 1,5 Ω, maka GPR mencapai 3.000 V terhadap tanah jauh di probe H/S. Prosedur pengendalian: (1) pastikan koordinasi operasi gardu; (2) jangan pernah memegang logam telanjang probe dan struktur kisi bersamaan; (3) gunakan alas isolasi/sepatu dielektrik dan sarung tangan isolasi saat melepas/memasang sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama uji pada gardu distribusi dengan R_grid = 4,0 Ω, arus gangguan 800 A menimbulkan GPR = 3.200 V pada kabel probe jarak 60 m. Latihan: identifikasi 3 titik kontak paling berbahaya pada meja uji teknisi saat kabel H dan S terpasang pada gardu aktif.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada keselamatan personel saat pengukuran [S1][S5]. Tidak membahas analisis koordinasi relai atau desain pemutus tenaga.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], IEC 61010-1 / IEC 61557-5:2019 [S3], dan Permenaker 12/2015 [S5]. Melanjutkan prasyarat regulasi K3 Bab 2.D dan wajib dijalankan sebelum seluruh prosedur lapangan Bab 5–16.</p>
  <h4>Kesalahan umum</h4><p>Menggulung atau memegang ujung konektor probe H/S dengan tangan kosong saat kondisi jaringan gardu berada dalam beban puncak tanpa APD.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur pemutusan, penguncian/pelabelan (LOTO), dan pelepasan test link</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kerja aman saat membuka hubungan elektroda bumi dari sistem pembumian utama untuk pengukuran 3-kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa LOTO yang benar sebelum membuka disconnection bar / test link pada sistem TN maupun TT.</p>
  <h4>Poin bahasan</h4><p>Risiko putusnya jalur proteksi PE saat test link dibuka pada instalasi bertegangan; tahapan pemadaman sumber daya, penguncian, pemasangan label, pengujian bebas tegangan (LOTO/LOTOTO); prosedur penutupan kembali dan verifikasi torsi baut test link setelah uji selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>MET: Main Earthing Terminal (Terminal Pembumian Utama); LOTO: Lockout-Tagout; T_bolt: torsi pengencangan baut tembaga (N·m); R_cont: resistansi sambungan setelah dipasang kembali (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan wajib 7 langkah: (1) peroleh izin kerja (PTW) dan informasi beban; (2) padamkan sirkuit terkait bila test link memutus proteksi utama; (3) pasang LOTO; (4) ukur tegangan AC/DC antara kedua sisi test link sebelum dibuka (harus ≈ 0 V / aman); (5) buka baut test link; (6) lakukan pengukuran; (7) pasang kembali dengan torsi pabrikan dan uji kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat baut test link tembaga M10 dilepas tanpa memadamkan panel utama pada sistem TT yang mengalami arus bocor 15 A ke tanah, operator membuka rangkaian bertegangan berbahaya dan berpotensi menimbulkan busur listrik serta tegangan sentuh pada bodi panel. Latihan: buat checklist LOTO 7 poin untuk uji elektroda tunggal gedung 3 lantai.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pengoperasian test link pengukuran [S2][S5]. Prosedur pemadaman sistem tegangan tinggi PLN diatur SOP utilitas setempat.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], IEC 61010-1 / IEC 61557-5:2019 [S3], dan Permenaker 12/2015 [S5]. Mendahului seluruh metode pemutusan kabel pada Bab 5, 6, 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Membuka baut test link langsung saat panel masih menyala hanya demi menghemat waktu pemadaman.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran awal tegangan liar (stray voltage) AC dan DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber arus liar bawah tanah dan langkah skrining awal sebelum menekan tombol uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi keberadaan tegangan interferensi AC/DC di antara elektroda uji dan probe bantu serta menentukan tindakan mitigasi.</p>
  <h4>Poin bahasan</h4><p>Sumber arus liar: arus kembali tak seimbang jaringan distribusi, sistem proteksi katodik pipa gas, rel kereta listrik DC, serta VFD/harmonisa industri; batas maksimum tegangan noise yang masih dapat ditolak instrumen IEC 61557-5 (biasanya 10–100 V rms tergantung model).</p>
  <h4>Definisi &amp; notasi</h4><p>V_n: tegangan interferensi/noise antara E dan S (V); V_n,max: batas noise maksimum yang diizinkan pabrikan alat (V); SNR: perbandingan sinyal uji terhadap noise (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum pengukuran resistansi: (1) aktifkan mode voltmeter AC/DC pada earth tester; (2) catat nilai V_n antara E–S dan E–H; (3) jika V_n lebih dari V_n,max (misal lebih dari 20 V atau lebih dari 40 V sesuai manual), hentikan uji, periksa sumber arus bocor atau pindah sudut arah lintasan probe; (4) jika tersedia, ubah frekuensi uji (misal dari 128 Hz ke 111 Hz atau 1470 Hz) untuk menghindari frekuensi gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skrining awal menunjukkan tegangan AC 50 Hz sebesar 18,5 V antara E dan H akibat kebocoran isolasi kabel terdekat; alat memiliki batas noise 20 V, sehingga bacaan bisa tidak stabil. Setelah mengubah arah lintasan probe 90° menjauhi jalur kabel daya, V_n turun menjadi 1,2 V. Latihan: tentukan apakah alat berbatas V_n,max = 10 V aman digunakan bila V_n terukur 14 V.</p>
  <h4>Batas Cakupan</h4><p>Membahas skrining pra-uji tegangan liar [S1][S3]. Perbaikan kebocoran instalasi dan harmonisa jaringan dibahas di buku kualitas daya.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], IEC 61010-1 / IEC 61557-5:2019 [S3], dan Permenaker 12/2015 [S5]. Menjadi input langsung pada keputusan pemilihan frekuensi instrumen di Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol START uji resistansi tanpa membaca indikator peringatan noise tinggi pada layar instrumen.</p>
  </details>

  <details>
  <summary><h3>D. Kategori pengukuran (CAT III/CAT IV) dan keselamatan instrumen IEC 61010-1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna rating CAT III/IV pada alat ukur pembumian dan risiko ledakan busur listrik akibat salah kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rating kategori instrumen dan kabel uji yang sesuai untuk lingkungan gardu induk, panel distribusi, maupun titik uji terpencil.</p>
  <h4>Poin bahasan</h4><p>Konsep transien tegangan lebih berdasarkan lokasi jaringan (CAT II, CAT III 300/600 V, CAT IV 300/600 V); perlindungan sekering/varistor internal earth tester; bahaya kerusakan isolasi kabel gulungan yang terseret di tanah kasar atau aspal basah.</p>
  <h4>Definisi &amp; notasi</h4><p>CAT III: kategori instalasi distribusi gedung tetap; CAT IV: kategori sumber listrik utilitas/gardu luar; U_imp: tegangan impuls uji ketahanan isolasi instrumen (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: (1) uji pada panel utama masuk bangunan, gardu PLN, atau kabel luar wajib memakai alat minimal CAT IV 300 V / CAT III 600 V; (2) periksa keutuhan selubung ganda kabel uji, klip buaya, dan soket pisang terisolasi (shrouded banana plug) sebelum setiap shift kerja; (3) jangan gunakan probe retak atau kabel sambungan darurat tanpa isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: earth tester dengan rating hanya CAT II 300 V dipakai untuk mengukur klem pada panel hubung bagi utama gedung (area CAT IV/III); bila terjadi transien surja 6 kV dari jaringan luar, alat dapat mengalami flashover internal. Latihan: tentukan rating CAT minimum untuk uji clamp-on di tiang transformator distribusi TM/TR.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi rating IEC 61010-1 bagi earth tester [S3]. Perancangan internal rangkaian pengaman instrumen tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], IEC 61010-1 / IEC 61557-5:2019 [S3], dan Permenaker 12/2015 [S5]. Melengkapi pemahaman teknis alat pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rating CAT hanya berlaku pada multimeter tegangan, bukan pada earth tester atau clamp-on ground tester.</p>
  </details>

  <details>
  <summary><h3>E. Alat pelindung diri (APD), barikade area uji, dan komunikasi tim lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengaturan keselamatan fisik di lapangan agar kabel rentangan panjang tidak membahayakan publik maupun teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur tata letak barikade, penempatan pengawas kabel panjang, dan kombinasi APD listrik untuk pengujian luar ruang.</p>
  <h4>Poin bahasan</h4><p>APD minimum (helm isolasi kelas E, sepatu keselamatan dielektrik, sarung tangan isolasi tegangan rendah kelas 0 / 1.000 V saat melepas test link, kacamata pengaman); risiko tersandung/terputus oleh kendaraan pada kabel uji jarak 50–300 m; komunikasi radio dua arah antar operator di titik E dan penjaga probe H/S.</p>
  <h4>Definisi &amp; notasi</h4><p>APD: Alat Pelindung Diri; Kelas 0: sarung tangan isolasi hingga 1.000 V AC; JSA: Job Safety Analysis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur area uji terbuka: (1) susun JSA singkat sebelum memasang probe; (2) beri kerucut lalu lintas dan pita pengaman pada setiap probe S dan H di area publik; (3) tempatkan penjaga di dekat probe H bila melintasi jalan proyek; (4) gunakan aba-aba radio 'clear' sebelum injeksi tegangan uji tinggi atau staged fault.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian gardu pabrik memerlukan bentangan kabel H sepanjang 150 m melintasi akses truk forklift; solusi aman adalah menggunakan pelindung kabel (cable ramp), penjaga visual, dan radio komunikasi sebelum mengaktifkan injeksi arus 25–50 V. Latihan: buat matriks APD dan barikade untuk uji 3-kutub di lahan parkir mall yang aktif.</p>
  <h4>Batas Cakupan</h4><p>Menekankan keselamatan kerja pengujian lapangan [S5]. Tidak mencakup analisis busur listrik panel aktif (dibahas di Buku 17).</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], IEC 61010-1 / IEC 61557-5:2019 [S3], dan Permenaker 12/2015 [S5]. Menutup kerangka K3 Bab 3 sebelum membahas spesifikasi instrumen pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan probe logam tajam dan kabel melintang tanpa tanda di area pejalan kaki atau jalur kendaraan berat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Instrumen Uji Pembumian dan Spesifikasi IEC 61557-5</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jenis-jenis earth resistance tester, parameter teknis penting menurut IEC 61557-5 (edisi 2019), pengaruh frekuensi dan arus injeksi, serta batas pembacaan yang sah.</p>

  <details>
  <summary><h3>A. Klasifikasi earth resistance tester dan fitur pengukuran modern</h3></summary>
  <p><strong>Catatan:</strong> Membedakan alat ukur 2/3/4-kutub konvensional, tester multifungsi selektif, clamp-on stakeless, dan impulse tester.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kapabilitas masing-masing kelas instrumen terhadap kebutuhan uji komisioning, pemeliharaan rutin, dan audit.</p>
  <h4>Poin bahasan</h4><p>Perbandingan alat analog hand-crank (engkol) generasi lama vs digital otomatis; alat 3/4-kutub standar (misal rentang 0,01 Ω–19,9 kΩ); alat 4-kutub + klem arus selektif; dual-clamp stakeless tester; impulse/high-frequency earth tester untuk menara transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>m.v.: measured value (nilai terukur); dgt: digit terkecil layar; IP: Ingress Protection rating (misal IP54/IP65).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist seleksi instrumen: (1) rentang ukur wajib mencakup resolusi 0,01 Ω bila target kurang dari 1 Ω; (2) periksa kemampuan menolak tegangan interferensi hingga 20–100 V; (3) periksa fitur diagnostik otomatis resistansi probe bantu R_H dan R_S; (4) untuk kerja lapangan berdebu/lembap pilih minimal IP54.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat A menampilkan resolusi 0,1 Ω dengan akurasi ±(3% m.v. + 3 dgt), sehingga pada bacaan 0,5 Ω toleransinya ±(0,015 + 0,3) = ±0,315 Ω (63%!). Alat B beresolusi 0,01 Ω (±2% + 2 dgt) memberi toleransi ±0,03 Ω (6%) pada bacaan 0,5 Ω. Latihan: bandingkan kelayakan alat A dan B untuk memverifikasi gardu target &le; 1,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Membahas spesifikasi fungsional dan metrologis instrumen [S3]. Tidak mempromosikan atau membandingkan merek dagang secara komersial.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan IEEE Std 81-2012 [S1]. Menghubungkan prinsip fisik Bab 1.C dengan pilihan metode di Bab 5–15.</p>
  <h4>Kesalahan umum</h4><p>Membeli alat beresolusi kasar (0,1 Ω) untuk komisioning gardu induk target &le; 0,5 Ω.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan frekuensi uji, tegangan injeksi, dan penolakan harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana frekuensi kerja alat (non-50 Hz) serta tegangan 25 V vs 50 V menjaga akurasi di lingkungan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pengaturan frekuensi uji dan tegangan injeksi yang tepat saat menghadapi tanah beresistivitas tinggi maupun derau industri.</p>
  <h4>Poin bahasan</h4><p>Standar IEC 61557-5 yang mewajibkan frekuensi uji tidak sama dengan frekuensi jala-jala 50/60 Hz atau harmonisanya; tegangan uji selektif 25 V (area ternak/lembap) atau 50 V (tanah kering); fitur pemindaian frekuensi otomatis (*auto-frequency selection*); arus injeksi lebih dari 200 mA untuk uji kontinuitas dan resistansi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>f_test: frekuensi sinyal uji (Hz); U_N: tegangan uji nominal (V); I_max: arus injeksi puncak/efektif (mA); CMRR: Common Mode Rejection Ratio (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penentuan parameter: (1) gunakan U_N = 25 V sebagai default aman pada lingkungan basah atau dekat fasilitas umum; (2) naikkan ke U_N = 50 V bila R_H terlalu tinggi sehingga arus uji turun; (3) jika bacaan berfluktuasi akibat harmonisa VFD/gardu, pilih mode frekuensi geser (misal 94, 105, 111, atau 128 Hz) hingga pembacaan stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pabrik dengan banyak penggerak frekuensi variabel (VFD), uji di 100 Hz (harmonisa ke-2 dari 50 Hz) berfluktuasi ±1,8 Ω. Saat digeser ke 128 Hz, fluktuasi turun menjadi ±0,02 Ω. Latihan: jelaskan mengapa frekuensi uji 150 Hz tidak ideal untuk jaringan 50 Hz (harmonisa ke-3/triplen).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada parameter sinyal alat uji IEC 61557-5 [S3]. Metode uji impuls petir frekuensi sangat tinggi dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan IEEE Std 81-2012 [S1]. Langsung terkait dengan skrining noise Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan uji 50 V selalu lebih baik dari 25 V meskipun di area basah atau dekat ternak.</p>
  </details>

  <details>
  <summary><h3>C. Persyaratan akurasi maksimum IEC 61557-5 dan spesifikasi pengaruh</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan intrinsik pabrikan dari kesalahan operasional maksimum (operating uncertainty) menurut IEC 61557-5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas kesalahan maksimum operasional suatu alat ukur di bawah kondisi suhu, baterai, dan resistansi probe bantu yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Batas kesalahan operasional maksimum E_oper menurut IEC 61557-5 (±30% dari nilai terukur pada kondisi batas pengaruh); perbedaan antara intrinsic uncertainty (A) dan pengaruh resistansi elektroda bantu (E_4/E_5), interferensi (E_3), tegangan baterai (E_1), posisi/suhu (E_2); cakupan edisi IEC 61557-5:2019 untuk klem uji loop tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>A: ketidakpastian intrinsik (% m.v. + digit); B: kesalahan operasional maksimum (&le; ±30%); E_1–E_5: komponen kesalahan akibat kondisi pengaruh sesuai IEC 61557-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan gabungan operasional: B = ±√(A² + E_1² + E_2² + E_3² + E_4² + E_5²) atau penjumlahan konservatif sesuai standar. Prosedur verifikasi: (1) pastikan rentang ukur efektif dimulai dari batas yang memenuhi |B| &le; 30% (misal alat menampilkan 0,00 Ω namun sertifikasi IEC 61557-5 baru mulai berlaku dari 0,30 Ω atau 0,53 Ω); (2) catat suhu kerja dan tegangan baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah alat memiliki A = ±2%, E_1 = 2%, E_2 = 3%, E_3 = 5%, E_4 = 10%, E_5 = 10%, maka kesalahan operasional gabungan akar kuadrat B = √(4+4+9+25+100+100) = √242 ≈ ±15,6% (lolos syarat &le; 30%). Latihan: mengapa suatu alat memiliki tampilan digital 0,01 Ω namun catatan IEC 61557-5 menyatakan rentang patuh dimulai dari 0,53 Ω?</p>
  <h4>Batas Cakupan</h4><p>Mengacu struktur evaluasi kesalahan IEC 61557-1/-5 [S3]. Perhitungan ketidakpastian GUM formal dibahas rinci di Bab 17.B.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan IEEE Std 81-2012 [S1]. Menjadi landasan metrologis sebelum membahas verifikasi kalibrasi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka akurasi intrinsik di katalog (misal ±2%) sebagai jaminan mutlak di lapangan saat R_H mencapai 15 kΩ.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh resistansi elektroda bantu (R_H dan R_S) serta cara menurunkannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak buruk R_H/R_S yang terlalu tinggi di tanah berbatu atau aspal kering beserta teknik praktis menurunkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi indikator R_H/R_S pada layar alat dan menurunkan resistansi kontak probe bantu tanpa merusak keaslian hasil uji R_E.</p>
  <h4>Poin bahasan</h4><p>Peran R_H terhadap pembatasan arus injeksi I = U_N / (R_E + R_H + R_kabel); peran R_S terhadap pembagian tegangan di voltmeter; batas tipikal R_H/R_S (19,9 kΩ hingga 50 kΩ); teknik penurunan: menancapkan lebih dalam, menyiram air tawar, menambah pin paralel sementara, atau memakai keset konduktif basah di atas aspal/beton.</p>
  <h4>Definisi &amp; notasi</h4><p>R_H: resistansi kontak probe arus H (Ω); R_S: resistansi kontak probe potensial S (Ω); R_kontak_maks: batas toleransi probe bantu dari manual alat (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan jika indikator 'R_H HIGH' menyala: (1) pastikan pin terpasang kuat di tanah padat, bukan humus kering/pasir lepas; (2) siram air bersih secukupnya di sekitar pin H/S (hindari air garam berlebih pada zona korosi); (3) bila tetap tinggi, tancapkan 2–3 pin bantu tambahan berjarak &ge; 1 m dan paralelkan; (4) untuk lantai beton, gunakan pelat tembaga dengan spons basah bertekanan (bukan untuk E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tanah berkerikil kering, U_N = 50 V dengan R_H = 25 kΩ hanya menghasilkan arus injeksi ≈ 2 mA sehingga pembacaan sangat rentan derau. Dengan menyiram 2 liter air dan memparalelkan 3 pin H, R_H turun menjadi 2,1 kΩ dan arus naik ke 23,8 mA. Latihan: mengapa menyiram air di sekitar probe H dan S tidak mengubah nilai asli R_E yang sedang diukur?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbaikan kontak probe bantu sementara [S1]. Perlakuan permanen tanah di sekitar elektroda utama E dibahas pada Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan IEEE Std 81-2012 [S1]. Langsung digunakan saat troubleshooting lapangan pada Bab 6, 7, 9, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menyiram air garam ke sekitar elektroda utama E tepat sebelum pengujian agar hasil terlihat lulus sesaat.</p>
  </details>

  <details>
  <summary><h3>E. Aksesori kabel gulung, pin baja, klem arus, dan manajemen data ukur</h3></summary>
  <p><strong>Catatan:</strong> Meninjau perangkat pendukung pengukuran termasuk gulungan kabel, desain pin, klem fleksibel/kaku, dan fitur pencatatan digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih panjang/penampang kabel gulung, meminimalkan kopling induktif, dan mengelola pencatatan hasil uji digital (GPS/RTC/Bluetooth).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi gulungan kabel uji (20 m, 40 m, 100 m; isolasi PVC/silikon lentur); pin baja tahan karat/berlapis tembaga berbentuk T; klem uji arus (TX/RX) dengan diameter rahang (32–120 mm); memori internal, jam waktu nyata (RTC), penandaan lokasi GPS, serta ekspor laporan.</p>
  <h4>Definisi &amp; notasi</h4><p>ℓ: panjang kabel uji (m); R_lead: resistansi konduktor kabel uji (Ω); φ_jaw: diameter rahang maksimum klem (mm); M_ind: induktansi mutual antar kabel paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penanganan kabel uji: (1) uraikan gulungan kabel sepenuhnya bila menggunakan sinyal AC agar tidak membentuk kumparan induktor; (2) pisahkan jalur kabel arus H dan kabel potensial S minimal beberapa decimeter bila panjang lebih dari 50 m untuk menekan kopling induktif; (3) bersihkan rahang ferit klem dari debu dan karat sebelum pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua kabel H dan S sepanjang 100 m yang dililit rapat bersama meningkatkan kopling induktif sebesar ratusan µH dan memicu galat fase pada bacaan rendah kurang dari 0,5 Ω. Dengan memisahkan kedua kabel sejauh 1–2 m di atas tanah, galat induktif ditekan hingga di bawah resolusi alat. Latihan: tentukan perlengkapan kabel minimum untuk menguji gardu dengan diagonal 35 m menggunakan aturan 5× diagonal.</p>
  <h4>Batas Cakupan</h4><p>Membahas praktik pemilihan aksesori dan perawatan lapangan [S3]. Desain perangkat lunak pelaporan enterprise berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan IEEE Std 81-2012 [S1]. Menutup persiapan instrumen Bab 4 sebelum memasuki metode uji pertama pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sisa kabel 80 m tetap tergulung di dalam reel plastik saat menguji dengan arus bolak-balik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Metode 2-Kutub (Dead-Earth) dan Uji Kontinuitas Ikatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengukuran paling sederhana untuk lokasi perkotaan tanpa ruang tanam probe bantu serta pengujian kontinuitas konduktor proteksi (PE) dan ikatan penyama potensial.</p>

  <details>
  <summary><h3>A. Konfigurasi 2-kutub (dead-earth) dan syarat referensi tanah jauh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja metode 2-kutub dengan memanfaatkan elektroda referensi eksternal beresistansi sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan metode 2-kutub dapat dipakai sebagai estimasi awal dan memahami batas akurasinya terhadap nilai sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Pemasangan terminal E pada elektroda uji dan penggabungan terminal S+H ke referensi tanah eksternal (misal pipa air logam terhubung ke tanah luas yang terverifikasi kontinu, atau netral sistem multi-grounded jauh); persamaan seri R_ukur = R_E + R_ref + R_lead.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ukur: nilai terbaca alat (Ω); R_E: resistansi elektroda uji (Ω); R_ref: resistansi elektroda referensi eksternal (Ω); R_lead: resistansi total kedua kabel uji (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat penggunaan sah: R_ref ≪ R_E dan R_ref berada di luar area resistansi E. Langkah kerja: (1) pastikan tidak ada sambungan pipa plastik/isolator di antara titik jepit dan tanah; (2) ukur R_lead dengan menghubungkan kedua ujung kabel dan lakukan auto-null; (3) hubungkan E dan S+H lalu baca nilai (hasil merupakan batas atas konservatif dari R_E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran 2-kutub memberi hasil R_ukur = 4,8 Ω. Jika R_lead sudah di-null dan R_ref jaringan pipa diketahui &le; 0,3 Ω, maka nilai R_E sebenarnya berada pada kisaran 4,5–4,8 Ω. Latihan: mengapa bacaan 2-kutub pada tanah berbatu tanpa mengetahui nilai R_ref berisiko salah menyimpulkan sistem gagal?</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk skrining cepat atau lokasi padat perkotaan yang benar-benar tak dapat menancapkan probe [S1][S2]. Tidak disarankan sebagai bukti final komisioning SLO.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Memperkenalkan pengukuran dasar sebelum metode presisi 3-kutub pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pipa air PVC modern atau struktur besi pondasi terisolasi sebagai referensi dead-earth yang valid.</p>
  </details>

  <details>
  <summary><h3>B. Kompensasi resistansi kabel uji (lead nulling) dan pengaruh sambungan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pengukuran dan peniadaan resistansi kabel uji serta kontak klip buaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengompensasi resistansi kabel uji dengan benar agar tidak menaikkan bacaan resistansi elektroda rendah atau uji kontinuitas.</p>
  <h4>Poin bahasan</h4><p>Resistansi spesifik kawat tembaga 1,5 mm² (~12,1 Ω/km); perhitungan R_lead untuk panjang kabel 20–100 m; fungsi tombol ZERO/NULL pada instrumen digital; batas maksimum R_lead yang dapat di-null (umumnya hingga 5–10 Ω).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_Cu: resistivitas tembaga ≈ 0,0172 Ω·mm²/m (20 °C); L_total: panjang kabel pergi-pulang (m); A: luas penampang konduktor (mm²); R_lead = ρ_Cu · L_total / A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur nulling: (1) hubung singkatkan ujung klip merah dan hitam langsung di permukaan bersih; (2) aktifkan mode uji kontinuitas/2-kutub dan tekan NULL/ZERO; (3) pastikan nilai berubah menjadi 0,00 Ω; (4) bila menggunakan kabel berbeda panjang dari sebelumnya, ulangi proses nulling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sepasang kabel uji 1,0 mm² masing-masing sepanjang 30 m (L_total = 60 m) memiliki R_lead = 0,0172 × 60 / 1,0 = 1,03 Ω. Tanpa kompensasi, elektroda yang sebenarnya 0,80 Ω akan terbaca 1,83 Ω (galat +129%). Latihan: hitung galat mutlak akibat lupa melakukan lead nulling pada kabel uji 1,5 mm² sepanjang 2 × 50 m.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada metode 2-kutub dan uji kontinuitas [S3]. Untuk metode 4-kutub (Bab 9), kompensasi kabel diatasi secara elektrik tanpa null manual.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Mendukung akurasi uji kontinuitas pada subbab 5.C berikut.</p>
  <h4>Kesalahan umum</h4><p>Melakukan nulling dengan klip yang masih kotor/berkarat sehingga menghasilkan kompensasi negatif saat menjepit terminal bersih.</p>
  </details>

  <details>
  <summary><h3>C. Uji kontinuitas konduktor proteksi (PE) dan ikatan penyama potensial (IEC 61557-4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip pengujian kontinuitas jalur logam dari MET ke BKT/BKE dengan arus minimal 200 mA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan uji kontinuitas ikatan (Ω rendah) dari uji resistansi tanah ke bumi dan menilai kelulusannya.</p>
  <h4>Poin bahasan</h4><p>Beda tujuan: uji kontinuitas memeriksa keutuhan jalur kabel/baut (R_PE umumnya kurang dari 0,05–0,5 Ω), bukan disipasi ke tanah; syarat arus uji &ge; 200 mA DC/AC dan tegangan terbuka 4–24 V menurut IEC 61557-4; pembalikan polaritas arus untuk meniadakan efek termoelektrik; pemetaan BKT (Bagian Konduktif Terbuka) dan BKE (Bagian Konduktif Ekstra).</p>
  <h4>Definisi &amp; notasi</h4><p>I_cont: arus uji kontinuitas (&ge; 200 mA); U_o: tegangan sirkit terbuka (4–24 V); R_PE: resistansi konduktor proteksi (Ω); R_eq: resistansi ikatan penyama potensial (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: (1) pastikan instalasi tidak bertegangan; (2) lakukan lead nulling; (3) hubungkan satu ujung ke MET dan ujung lainnya ke rangka panel, bodi mesin, pipa air logam, dan struktur baja; (4) ukur pada kedua arah polaritas bila instrumen manual dan ambil nilai tertinggi; (5) bandingkan terhadap nilai hitung teoretis kabel sesuai panjang dan penampangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel PE tembaga 16 mm² sepanjang 45 m seharusnya memiliki R_teori = 0,0172 × 45 / 16 = 0,048 Ω (ditambah toleransi sambungan misal kurang dari 0,10 Ω). Jika alat menampilkan 1,45 Ω, berarti ada baut terminal kendor atau sambungan korosi. Latihan: hitung R_teori maksimum kabel PE 6 mm² sepanjang 28 m dan evaluasi bacaan 0,32 Ω.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji kontinuitas tegangan rendah IEC 61557-4/60364-6 [S2]. Ukuran penampang minimum PE mengikuti aturan PUIL/IEC pada Buku 34.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Pelengkap wajib sebelum mengukur resistansi tanah di titik terminal utama pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontinuitas yang baik (0,05 Ω) otomatis berarti nilai tahanan pembumian ke tanah sudah rendah.</p>
  </details>

  <details>
  <summary><h3>D. Pengujian resistansi sambungan eksotermis, klem, dan inspeksi degradasi kontak</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode deteksi awal sambungan elektroda yang terkorosi atau longgar menggunakan micro-ohmmeter/continuity tester.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mutu sambungan antara batang elektroda, kabel konduktor, dan busbar pembumian.</p>
  <h4>Poin bahasan</h4><p>Perbandingan resistansi sambungan las eksotermis vs klem baut mekanis; pengaruh korosi galvanik (tembaga–baja galvanis) di lingkungan pesisir/asam; metode uji beda tegangan rendah (4-wire Kelvin) untuk sambungan busbar/klem.</p>
  <h4>Definisi &amp; notasi</h4><p>R_j: resistansi sambungan/joint (mΩ atau µΩ); ΔV_j: jatuh tegangan tepat di seberang sambungan (mV); I_j: arus uji injeksi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inspeksi sambungan: (1) bersihkan permukaan logam di kedua sisi klem/las; (2) tempatkan dua probe arus di luar sambungan dan dua probe tegangan sedekat mungkin di kedua sisi batas klem; (3) catat R_j; (4) bandingkan antar sambungan sejenis (kenaikan lebih dari 20–50% dibanding sambungan referensi mengindikasikan pelonggaran atau korosi internal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi pada bak kontrol menemukan 3 klem baut U memiliki R_j sebesar 0,08 mΩ, 0,09 mΩ, dan 1,65 mΩ. Sambungan ketiga wajib dibongkar, dibersihkan, dan diganti atau di-exothermic weld. Latihan: sebutkan mengapa klem mekanis dalam tanah lembap wajib memiliki bak kontrol terbuka untuk pemeriksaan berkala.</p>
  <h4>Batas Cakupan</h4><p>Membahas pengujian elektrik kualitas sambungan. Spesifikasi kimia bubuk las eksotermis dan torsi baut pabrikan dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Mendukung verifikasi awal saat nilai R_E tiba-tiba melonjak pada uji Bab 6 atau Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengecek sambungan berkarat hanya dengan pengamatan visual tanpa menguji resistansi kontak.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan metode 2-kutub dan kriteria peralihan ke 3-kutub/4-kutub</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas penggunaan metode 2-kutub agar pembaca tidak menyalahgunakannya pada pengujian resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan argumen teknis kapan metode 2-kutub harus dihentikan dan diganti dengan Fall-of-Potential 3-kutub atau selektif.</p>
  <h4>Poin bahasan</h4><p>Risiko kesalahan ganda: ketidakpastian nilai R_ref dan potensi sambungan paralel ke sistem utilitas; ketidakmampuan mendeteksi tumpang tindih area resistansi; tidak adanya bukti kurva plateau untuk auditor/inspektur SLO.</p>
  <h4>Definisi &amp; notasi</h4><p>R_ref_max: batas maksimum resistansi referensi yang dapat diabaikan; e_sys: galat sistematis akibat mengabaikan R_ref (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat sistematis akibat mengabaikan R_ref adalah e_sys = (R_ref / R_E) × 100%. Aturan praktis: jika R_ref lebih dari 0,1 × R_E atau jika R_ref sama sekali tidak diketahui/tak terverifikasi, metode 2-kutub tidak sah untuk penerimaan proyek dan wajib diganti metode 3-kutub (Bab 6) atau selektif (Bab 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah elektroda gedung baru diperkirakan R_E = 2,0 Ω, sedangkan pipa referensi eksternal ternyata memiliki R_ref = 1,2 Ω. Galat sistematis mencapai +60% (terbaca 3,2 Ω). Latihan: buat tabel perbandingan cepat 2-kutub vs 3-kutub berdasarkan 4 kriteria: ruang lahan, kebutuhan pemutusan, bukti validitas, dan status penerimaan SLO.</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis metode 2-kutub [S1][S2]. Metode 3-kutub dibahas penuh pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Berfungsi sebagai jembatan keputusan langsung menuju Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil pengukuran 2-kutub untuk sertifikasi SLO atau riksa uji K3 sebagai pengganti metode 3-kutub.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Fall-of-Potential 3-Kutub (3-Point) dan Aturan 62%</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas metode standar emas Fall-of-Potential (FoP) 3-kutub, termasuk penurunan aturan 61,8%, perhitungan jarak minimum E–H, protokol verifikasi pergeseran probe S, dan penyusunan grafik plateau.</p>

  <details>
  <summary><h3>A. Konfigurasi fisik E–S–H dan prinsip keseimbangan potensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemasangan ketiga titik (elektroda uji E, probe potensial S/P, dan probe arus H/C) dalam satu garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang konfigurasi 3-kutub dengan benar sesuai penamaan terminal alat (E–S–H atau E–P–C) dan memahami distribusi arus injeksi.</p>
  <h4>Poin bahasan</h4><p>Topologi rangkaian injeksi arus E–H dan loop pengukuran tegangan E–S; konvensi penamaan IEC/Metrel (E, S, H) vs IEEE/Megger (X/E, P, C); mengapa ketiga titik wajib diletakkan pada satu garis lurus atau sudut alternatif untuk mendeteksi anomali bawah tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>E (atau X): elektroda uji; S (atau P): probe potensial; H (atau C): probe arus; D: jarak total E–H (m); x: jarak E–S (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan lapangan: (1) pastikan elektroda E telah diisolasi dari jaringan utilitas bila mengukur elektroda tunggal; (2) ukur garis lurus menjauhi utilitas logam bawah tanah; (3) tancapkan H pada jarak D dan S pada posisi x = 0,62D (sebagai titik uji awal); (4) sambungkan kabel E ke elektroda, S ke probe tengah, dan H ke probe terjauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menguji elektroda batang tunggal sepanjang 3 m, dipilih D = 30 m (10× kedalaman). Maka titik awal S diletakkan pada 0,62 × 30 = 18,6 m dari E. Latihan: sebutkan dampak perubahan bacaan jika teknisi tidak sengaja menukar kabel S dan H pada jarak 18,6 m dan 30 m.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak standar 3-kutub tanah terbuka [S1][S2]. Varian 4-kutub dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menerapkan model potensial Bab 1.B–D dan LOTO Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan probe S dan H secara acak membentuk sudut sempit tanpa garis lurus sehingga kopling antar area resistansi sulit diprediksi.</p>
  </details>

  <details>
  <summary><h3>B. Derivasi matematis aturan 61,8% (aturan 62%) pada tanah homogen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis mengapa posisi x ≈ 0,618·D memberikan nilai resistansi tepat sama dengan R_E sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan potensial total akibat superposisi elektroda E dan H sehingga memahami syarat berlakunya aturan 62%.</p>
  <h4>Poin bahasan</h4><p>Superposisi potensial V_S(x) dari injeksi +I di E dan −I di H pada tanah homogen isotropik; syarat jarak besar terhadap ukuran elektroda (D ≫ r_0); penyelesaian persamaan kuadrat rasio jarak yang menghasilkan nilai rasio emas x/D = (√5 − 1)/2 ≈ 0,618.</p>
  <h4>Definisi &amp; notasi</h4><p>r_E: jari-jari hemisfer ekuivalen E (m); D: jarak E–H (m); x: jarak E–S (m); V_ES: beda potensial terukur antara E dan S (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial di E: V_E = (ρI / 2π)·(1/r_E − 1/D). Potensial di S(x): V_S = (ρI / 2π)·(1/x − 1/(D − x)). Maka resistansi terbaca R(x) = (V_E − V_S)/I = (ρ/2π)·[1/r_E − 1/D − 1/x + 1/(D − x)]. Nilai tepat R(x) = R_E = ρ/(2πr_E) tercapai ketika −1/D − 1/x + 1/(D − x) = 0, yang disederhanakan menjadi x² + Dx − D² = 0. Akar positifnya: x/D = (√5 − 1)/2 ≈ 0,61803 (dibulatkan 62%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada D = 50 m, posisi teoretis tepat adalah x = 0,618 × 50 = 30,9 m (sering dipasang di 31 m). Jika teknisi salah meletakkan S pada 25 m (50% D), suku koreksi menjadi −1/50 − 1/25 + 1/25 = −0,02 m⁻¹, menghasilkan pembacaan terlalu rendah. Latihan: hitung besar suku galat geometris pada posisi x = 0,80·D untuk D = 40 m dan ρ = 100 Ω·m.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk tanah seragam homogen dan elektroda hemisferis kecil dibanding D [S1]. Tanah berlapis dapat menggeser titik tepat dari 61,8%.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menjelaskan asal angka 62% sebelum menentukan prosedur jarak minimum pada subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memercayai 62% sebagai angka sakti yang selalu benar pada tanah berlapis ekstrem atau kisi pembumian sangat besar.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan jarak minimum D berdasarkan dimensi diagonal dan kedalaman elektroda</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak bentangan kabel arus D agar area resistansi E dan H tidak saling tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak D minimum baik untuk elektroda batang tunggal, ring, maupun kisi pembumian (grid) persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis jarak D &ge; 5 × dimensi terbesar (diagonal D_L) untuk sistem ring/grid; aturan D &ge; 8–10 × kedalaman batang tunggal; perhitungan diagonal D_L = √(a² + b²); konsep pergeseran titik nol ke tepi vs pusat listrik elektroda.</p>
  <h4>Definisi &amp; notasi</h4><p>a, b: panjang dan lebar area pembumian (m); D_L: diagonal terpanjang sistem (m); L_rod: kedalaman tanam batang (m); D_min: jarak minimum E ke H (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan D_min: (1) untuk batang tunggal atau batang paralel berdekatan, gunakan D_min = max(30 m, 8–10 × L_rod); (2) untuk kisi/ring gedung dimensi a × b, hitung D_L = √(a² + b²), lalu tetapkan D_min = 5 × D_L (diukur dari pusat atau tepi sesuai panduan alat/IEEE 81); (3) bila lahan tidak mencukupi D_min, beralih ke metode kemiringan (Bab 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kisi pembumian rumah pompa berukuran 6 m × 8 m memiliki D_L = √(6² + 8²) = 10 m, sehingga D_min = 5 × 10 = 50 m dan titik awal S berada pada 0,62 × 50 = 31 m. Latihan: hitung D_min dan posisi S untuk gedung 20 m × 15 m; apakah mungkin dilakukan di kavling yang hanya menyisakan lahan 60 m?</p>
  <h4>Batas Cakupan</h4><p>Mengacu panduan praktis IEC 60364-6 dan IEEE Std 81-2012 [S1][S2]. Solusi untuk lahan kurang dari D_min dibahas di Bab 7 dan 8.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menghubungkan geometri elektroda (Buku 35) ke pengaturan bentangan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak D dari tepi pagar bukan dari pusat kisi sehingga posisi 62% menjadi terlampau dekat dengan elektroda.</p>
  </details>

  <details>
  <summary><h3>D. Protokol verifikasi pergeseran probe potensial (±10% dan ±6 m IEC 60364-6)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara empiris di lapangan bahwa nilai di 62% berada pada zona plateau yang valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi tiga pembacaan verifikasi (S_0, S_−, S_+) dan menyatakan lulus/ulangi berdasarkan toleransi IEC 60364-6.</p>
  <h4>Poin bahasan</h4><p>Aturan pergeseran IEC 60364-6 (±6 m dari titik tengah dengan batas perubahan &le; 10%); aturan manual pabrikan (±3 m atau ±10% dari D); perhitungan rata-rata dan deviasi relatif maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>R_0: bacaan di titik tengah (x_0); R_−: bacaan digeser mendekati E; R_+: bacaan digeser mendekati H; δ_max: deviasi relatif maksimum (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) catat R_0 di x_0 = 0,62D (misal 31 m); (2) geser S sebesar 6 m (atau 10% D bila jarak pendek) mendekati E dan catat R_−; (3) geser S sebesar 6 m menjauhi E dan catat R_+; (4) hitung R_avg = (R_− + R_0 + R_+)/3 dan deviasi δ_max = max|R_i − R_avg| / R_avg × 100%; (5) jika δ_max &le; 10% (atau &le; 5% untuk presisi), hasil valid; bila lebih dari 10%, perpanjang D dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D = 50 m memberi R_−(25 m) = 3,75 Ω, R_0(31 m) = 3,88 Ω, R_+(37 m) = 4,02 Ω. R_avg = 3,883 Ω; deviasi maksimum = |4,02 − 3,883| / 3,883 = 3,5% (&le; 10%, VALID). Latihan: uji data R_− = 3,1 Ω, R_0 = 4,2 Ω, R_+ = 5,5 Ω dan simpulkan tindakan lapangan berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pembuktian validitas metode 3-kutub di lapangan [S2].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Mengoperasionalkan konsep plateau Bab 1.D menjadi prosedur standar kerja.</p>
  <h4>Kesalahan umum</h4><p>Mencatat hanya 1 angka bacaan di lapangan tanpa melakukan uji geser kiri-kanan S.</p>
  </details>

  <details>
  <summary><h3>E. Pemetaan kurva lengkap (multipoint) untuk memvalidasi anomali tanah berlapis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pengambilan data 9–11 titik untuk menggambar profil jatuh potensial penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kurva naik terus, kurva turun mendadak, atau kurva datar dari hasil multipoint dan menentukan akar penyebabnya.</p>
  <h4>Poin bahasan</h4><p>Titik sampel standar: 10%, 20%, 30%, 40%, 50%, 60%, 62%, 70%, 80%, 90% dari D; deteksi utilitas logam bawah tanah (penurunan potensial lokal/cekungan pada kurva); pembandingan dua arah lintasan (misal Utara dan Timur, sudut 90°–120°).</p>
  <h4>Definisi &amp; notasi</h4><p>k_i: rasio posisi x_i/D; R(k_i): resistansi terbaca pada posisi ke-i (Ω); θ: sudut antara dua lintasan uji (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik anomali: (1) plot seluruh titik R(k_i) terhadap k_i; (2) bila terdapat cekungan tajam di satu titik (misal 40% D), curigai pipa/kabel logam melintang; (3) putar arah lintasan H/S sebesar 90° dan ulangi; (4) jika kedua arah menghasilkan plateau yang selisihnya kurang dari 10%, keandalan hasil tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintasan Timur, kurva pada 30%–70% D menunjukkan nilai [3,1; 3,2; 1,9; 3,3; 3,4] Ω (cekungan di 50% D). Setelah diputar ke arah Utara, kurva halus [3,15; 3,22; 3,28; 3,31; 3,35] Ω. Latihan: gambarkan interpretasi kurva jika nilai terus menanjak linier dari 10% ke 90% D tanpa bagian datar.</p>
  <h4>Batas Cakupan</h4><p>Membahas diagnostik kurva FoP [S1]. Pemodelan inversi resistivitas berlapis dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menjadi prasyarat bagi pengolahan data tiga titik pada Slope Method (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata dari semua titik 10%–90% D termasuk titik di dekat E dan H sehingga hasil menjadi rusak.</p>
  </details>

  <details>
  <summary><h3>F. Pengaruh elektroda uji yang terhubung paralel dengan netral atau pipa logam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gejala bacaan 'terlalu bagus untuk jadi kenyataan' akibat ikatan paralel yang tidak disengaja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi keberadaan jalur paralel tersembunyi (besi tulangan pondasi, pipa hydrant, netral trafo) saat melakukan uji 3-kutub.</p>
  <h4>Poin bahasan</h4><p>Mengapa R_ukur dapat tampak kurang dari 0,5 Ω di tanah berpasir bila elektroda masih terikat dengan struktur bangunan; bahaya menyimpulkan lulus padahal elektroda terisolasi rusak; prosedur pemeriksaan dengan klem arus tambahan atau inspeksi visual bak kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>R_par: resistansi jalur paralel tersembunyi (Ω); R_E_asli: resistansi murni elektroda target (Ω); R_tot = (R_E_asli · R_par) / (R_E_asli + R_par).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi isolasi: (1) pastikan test link dilepas penuh dan tidak ada jumper paralel lain di atas/bawah bak kontrol; (2) periksa kembali apakah nilai terukur masuk akal terhadap perkiraan teoretis tanah setempat (cek ρ); (3) jika R_ukur jauh di bawah perkiraan teoretis ρ/2πL, periksa jalur logam paralel yang menyentuh elektroda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tanah berpasir ρ = 300 Ω·m, batang 3 m seharusnya ~95 Ω. Jika alat 3-kutub membaca 1,2 Ω, sangat mungkin batang masih terhubung ke tulangan beton atau pipa air logam gedung. Latihan: hitung R_tot jika elektroda rusak (R_E_asli = 45 Ω) masih terikat ke jaringan pipa R_par = 1,5 Ω.</p>
  <h4>Batas Cakupan</h4><p>Membahas verifikasi isolasi saat uji 3-kutub [S1][S2]. Bila tidak mungkin memutus paralel, beralihlah ke metode selektif (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 60364-6 [S2]. Menghubungkan batas metode 3-kutub langsung ke motivasi penggunaan metode selektif (Bab 10) dan clamp-on (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Merasa senang dan langsung meluluskan hasil 0,8 Ω di tanah berbatu tanpa mengecek apakah test link benar-benar terbuka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Metode Kemiringan (Slope Method / Tagg) untuk Area Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode Tagg Slope Method yang memungkinkan pengukuran sistem pembumian luas pada jarak bentangan probe arus lebih pendek daripada syarat 5× diagonal.</p>

  <details>
  <summary><h3>A. Masalah tumpang tindih area resistansi pada instalasi besar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi lapangan yang membuat aturan 62% gagal dan memunculkan kebutuhan metode kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas ketika Fall-of-Potential konvensional tidak lagi menghasilkan plateau akibat keterbatasan jarak lahan.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan panjang lahan pabrik/gardu perkotaan; pergeseran titik nol listrik akibat ukuran kisi yang besar dibanding jarak D; kurva FoP yang terus menanjak tanpa dataran.</p>
  <h4>Definisi &amp; notasi</h4><p>C (atau D): jarak probe arus H dari tepi/pusat kisi (m); D_L: diagonal kisi pembumian (m); rasio C/D_L: ukuran kecukupan jarak bentangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi awal: bila C &ge; 5·D_L, gunakan FoP biasa (Bab 6). Bila 2·D_L &le; C kurang dari 5·D_L sehingga area resistansi saling tumpang tindih dan kurva tidak memiliki plateau datar, terapkan Tagg Slope Method (IEEE Std 81) dengan syarat tambahan tanah relatif seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gardu induk berukuran 40 m × 30 m (D_L = 50 m) memerlukan C = 250 m untuk FoP penuh, tetapi batas pagar/jalan hanya menyediakan ruang 120 m (2,4·D_L). Kondisi ini merupakan kandidat utama Slope Method. Latihan: sebutkan mengapa aturan 62% akan memberi nilai salah pada C = 120 m tersebut.</p>
  <h4>Batas Cakupan</h4><p>Membahas motivasi dan batas penerapan Tagg Slope Method [S1][S6]. Untuk area yang lebih ekstrem tanpa akses tanah, tinjau Bab 8 atau 10.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan Martínez-Lozano (2026) [S6]. Melanjutkan langsung dari kegagalan plateau Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan aturan 62% pada jarak pendek (misal C = 1,5·D_L) sehingga R_E terbaca jauh di bawah nilai sebenarnya.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur pengambilan data tiga titik: 0,2C, 0,4C, dan 0,6C</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan lapangan untuk mencatat tiga nilai resistansi R₁, R₂, dan R₃ secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan dan mengeksekusi tiga posisi probe potensial standar untuk metode kemiringan IEEE Std 81.</p>
  <h4>Poin bahasan</h4><p>Penetapan jarak C sejauh mungkin pada garis lurus bebas utilitas (disarankan &ge; 100 m untuk gardu besar bila memungkinkan); posisi tetap probe potensial P₁ = 0,2C, P₂ = 0,4C, dan P₃ = 0,6C; pencatatan akurat R₁, R₂, R₃; pengulangan dengan arah lintasan alternatif.</p>
  <h4>Definisi &amp; notasi</h4><p>P_1 = 0,2C, P_2 = 0,4C, P_3 = 0,6C: jarak probe potensial dari elektroda uji (m); R_1, R_2, R_3: resistansi terbaca pada masing-masing titik (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lapangan: (1) rentangkan kabel arus H sejauh C dan pastikan R_H memadai; (2) ukur R_1 pada jarak 0,2C dari batas/pusat kisi; (3) pindah S ke 0,4C dan catat R_2; (4) pindah S ke 0,6C dan catat R_3; (5) pastikan urutan logis R_1 kurang dari R_2 kurang dari R_3 sebelum menghitung kemiringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan jarak C = 100 m, posisi probe S berturut-turut di 20 m, 40 m, dan 60 m, menghasilkan bacaan R_1 = 1,85 Ω, R_2 = 2,25 Ω, dan R_3 = 2,52 Ω. Latihan: hitung lokasi penempatan P_1, P_2, P_3 jika jarak lurus maksimum di lokasi hanya C = 75 m.</p>
  <h4>Batas Cakupan</h4><p>Mengikuti varian 0,2/0,4/0,6C yang diadopsi dalam IEEE Std 81 [S1][S6].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan Martínez-Lozano (2026) [S6]. Menyediakan input data bagi perhitungan koefisien μ pada subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak dari titik awal yang berbeda antara R_1, R_2, dan R_3 sehingga rasio 0,2/0,4/0,6 tidak konsisten.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan koefisien variasi kemiringan (μ) dan tabel koreksi Tagg</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rumus koefisien μ dan cara mengonversinya menjadi posisi probe potensial tepat P_T/C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien μ dari data R₁, R₂, R₃ dan menentukan jarak P_T tempat pembacaan R_E yang benar harus dilakukan.</p>
  <h4>Poin bahasan</h4><p>Definisi koefisien kemiringan μ = (R₃ − R₂) / (R₂ − R₁); penggunaan tabel koreksi Tagg / Tabel 5 IEEE Std 81 (contoh nilai: μ=0,40→0,643; μ=0,50→0,629; μ=0,75→0,589; μ=1,00→0,542; μ=1,50→0,389; μ=1,59→0,341); interpretasi bila μ berada di luar rentang tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>μ: koefisien variasi kemiringan (tanpa dimensi); P_T/C: rasio posisi koreksi probe potensial terhadap jarak C; P_T: jarak pembacaan final R_E (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung Δ_1 = R_2 − R_1 dan Δ_2 = R_3 − R_2; (2) hitung μ = Δ_2 / Δ_1; (3) cari rasio P_T/C di tabel Tagg/IEEE Std 81 menggunakan interpolasi linear bila perlu; (4) kalikan P_T = (P_T/C) × C; (5) pasang probe S tepat di jarak P_T dan lakukan pengukuran akhir R_E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data subbab 7.B (R_1 = 1,85 Ω, R_2 = 2,25 Ω, R_3 = 2,52 Ω): μ = (2,52 − 2,25)/(2,25 − 1,85) = 0,27/0,40 = 0,675. Interpolasi antara μ=0,50 (0,629) dan μ=0,75 (0,589): P_T/C ≈ 0,629 − [(0,675−0,50)/0,25]×(0,629−0,589) = 0,601. Maka P_T = 0,601 × 100 = 60,1 m. Latihan: hitung μ dan P_T untuk C = 120 m dengan R_1 = 0,90 Ω, R_2 = 1,30 Ω, R_3 = 1,70 Ω.</p>
  <h4>Batas Cakupan</h4><p>Berbasis solusi tertutup Tagg 1964 dalam IEEE Std 81 [S1][S6].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan Martínez-Lozano (2026) [S6]. Melanjutkan pengolahan data tiga titik Bab 7.B ke validasi akhir Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi tabel saat μ lebih dari 1,6 tanpa menyadari bahwa jarak C sudah terlalu pendek untuk memberi solusi sah.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi silang hasil slope dengan jarak C yang diperpanjang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menguji keandalan hasil Slope Method dengan mengulang prosedur pada dua nilai jarak C berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi bahwa nilai R_E dari metode kemiringan tidak berubah drastis saat jarak C diperpanjang atau diputar.</p>
  <h4>Poin bahasan</h4><p>Pengulangan pengukuran pada C dan C' (misal 1,2C atau 1,5C) bila memungkinkan; batas kesepakatan hasil antar jarak C; indikasi ketidaksesuaian jika R_E berubah lebih dari 10% (menandakan tanah berlapis atau gangguan logam).</p>
  <h4>Definisi &amp; notasi</h4><p>R_E(C), R_E(C'): hasil akhir R_E pada dua bentangan arus berbeda (Ω); Δ_silang: selisih relatif hasil silang (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) catat P_T dan R_E pada bentangan C; (2) perpanjang probe arus ke C' (misal dari 80 m ke 110 m) dan ulangi 0,2/0,4/0,6C'; (3) hitung Δ_silang = |R_E(C') − R_E(C)| / R_E(C') × 100%; (4) jika Δ_silang &le; 10%, nilai rata-rata diterima; jika lebih dari 10%, curigai tanah berlapis kuat atau pusat listrik yang salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji di C = 80 m memberi R_E = 1,42 Ω, sedangkan uji di C' = 110 m memberi R_E = 1,48 Ω. Selisih relatif hanya 4,1% (valid). Latihan: jika C = 80 m memberi 1,42 Ω dan C' = 110 m memberi 2,05 Ω, tindakan korektif apa yang wajib dilakukan?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi konsistensi internal metode Tagg [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan Martínez-Lozano (2026) [S6]. Memastikan keandalan sebelum dipakai dalam laporan resmi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu seri bacaan 0,2/0,4/0,6 sudah bebas galat meskipun dilakukan di atas tanah berbatu berlapis.</p>
  </details>

  <details>
  <summary><h3>E. Asumsi tanah homogen, keterbatasan Tagg klasik, dan catatan koreksi FEM modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas fisik metode Tagg pada tanah non-homogen dan elektroda berukuran relatif besar terhadap jarak C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi di mana Tagg Slope Method klasik memiliki bias sistematis dan memerlukan penyesuaian titik asal atau metode lain.</p>
  <h4>Poin bahasan</h4><p>Pengabaian jari-jari hemisfer pada perumusan awal Tagg 1964 yang menimbulkan galat sistematis saat C pendek; sensitivitas terhadap tanah 2-lapis berbanding kontras tinggi; temuan penelitian modern (misal koreksi berbasis Finite Element Method / kurva fit IEEE 81 mutakhir).</p>
  <h4>Definisi &amp; notasi</h4><p>K: faktor refleksi kontras resistivitas tanah 2-lapis; r_eq: jari-jari ekuivalen elektroda (m); C/r_eq: rasio jarak terhadap ukuran fisik elektroda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi batas: (1) periksa hasil survei Wenner (Bab 12) apakah tanah relatif seragam atau kontras ekstrem (ρ₁/ρ₂ lebih dari 3); (2) bila kontras ekstrem atau C sangat dekat, jangan bergantung tunggal pada Tagg klasik—gunakan verifikasi dengan Intersecting Curves (Bab 8) atau pemodelan komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: literatur terbaru metrologi menunjukkan pada jarak pendek dengan rasio C/r_eq kecil, mengabaikan dimensi fisik elektroda menggeser lokasi P_T teoretis beberapa persen dari tabel Tagg klasik. Latihan: sebutkan 2 kondisi lapangan yang secara tegas melarang penggunaan Slope Method tunggal.</p>
  <h4>Batas Cakupan</h4><p>Mengacu literatur ilmiah Tagg &amp; IEEE Std 81 serta catatan batas FEM [S6]. Pemodelan FEM 3D lengkap tidak diajarkan dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan Martínez-Lozano (2026) [S6]. Membuka jalan ke metode alternatif Intersecting Curves dan Blavier pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Slope Method selalu akurat bahkan pada jarak C hanya setengah diagonal kisi di tanah berlapis karang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Metode Kurva Berpotongan (Intersecting Curves) dan Metode 3-Titik Segitiga (Blavier)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan dua metode analitis tambahan dalam IEEE Std 81: metode kurva berpotongan saat pusat listrik tidak diketahui dan metode tiga-titik segitiga (Blavier/triangulasi) untuk tiga elektroda berdekatan.</p>

  <details>
  <summary><h3>A. Metode kurva berpotongan (intersecting curves) saat pusat listrik tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pengukuran kurva dari beberapa titik awal acuan sembarang hingga berpotongan pada nilai R_E sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih beberapa titik acuan pengukuran untuk sistem pembumian tidak beraturan dan mencari titik potong kurva pada grafik.</p>
  <h4>Poin bahasan</h4><p>Masalah penentuan electrical center pada kisi bentuk L, U, atau jaringan terhubung gedung; pembuatan 3 kurva FoP dari posisi titik referensi berbeda (misal d₁, d₂, d₃ relatif terhadap tepi pagar); penentuan titik perpotongan yang merepresentasikan R_E bebas bias posisi asal.</p>
  <h4>Definisi &amp; notasi</h4><p>d_1, d_2, d_3: jarak pergeseran asumsi titik pusat listrik dari tepi fisik kisi (m); R_x: kurva resistansi terhadap jarak D_x (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) tetapkan tepi fisik kisi sebagai titik 0 sementara; (2) ukur satu seri kurva FoP lengkap (R terhadap x); (3) pilih 3–4 asumsi jarak pusat listrik (misal masuk ke dalam kisi 0 m, 5 m, 10 m, 15 m); (4) plot kurva hasil koreksi rasio x/D (atau kurva untuk berbagai nilai jarak H yang berlainan); (5) baca nilai R pada koordinat perpotongan kurva.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kisi berbentuk L tidak beraturan menghasilkan bacaan R yang naik melengkung. Dengan mengasumsikan offset pusat listrik 0 m, 10 m, dan 20 m ke dalam kisi dan memplot terhadap posisi teoretis (0,62D), ketiga kurva memotong satu titik pada R_E ≈ 0,82 Ω. Latihan: kapan metode ini lebih unggul daripada Slope Method biasa?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi kisi kompleks tidak simetris menurut IEEE Std 81 [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan panduan uji lapangan [S8]. Melengkapi keterbatasan penentuan titik pusat pada Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kisi berbentuk huruf L seolah-olah persegi simetris dan langsung menempatkan offset di tengah sisi luar.</p>
  </details>

  <details>
  <summary><h3>B. Metode 3-titik segitiga (three-point / triangulation method)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip persamaan simultan tiga pasang elektroda (r₁₂, r₁₃, r₂₃) untuk mencari nilai r₁.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur ketiga pasangan resistansi antar-elektroda secara benar dan memecahkan persamaan untuk memperoleh resistansi elektroda target r₁.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi segitiga dari elektroda target (1) dan dua elektroda bantu (2 dan 3); pengukuran seri r₁₂ = r₁ + r₂, r₁₃ = r₁ + r₃, dan r₂₃ = r₂ + r₃; rumus solusi tertutup r₁ = (r₁₂ + r₁₃ − r₂₃) / 2.</p>
  <h4>Definisi &amp; notasi</h4><p>r_1: resistansi elektroda target (Ω); r_2, r_3: resistansi elektroda bantu (Ω); r_12, r_13, r_23: resistansi seri terukur antar pasangan (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengukuran: (1) isolasi elektroda 1 dari jaringan; (2) tancapkan elektroda bantu 2 dan 3 membentuk segitiga dengan jarak sisi &ge; 3× kedalaman batang; (3) ukur resistansi 2-kutub (kabel sudah di-null) untuk ketiga pasangan (1–2), (1–3), dan (2–3); (4) substitusi ke r₁ = (r₁₂ − r₂₃ + r₁₃) / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: terukur r₁₂ = 28,4 Ω, r₁₃ = 31,2 Ω, dan r₂₃ = 48,0 Ω. Maka r₁ = (28,4 + 31,2 − 48,0) / 2 = 11,6 / 2 = 5,8 Ω. Sebagai pengecekan silang: r₂ = 28,4 − 5,8 = 22,6 Ω dan r₃ = 31,2 − 5,8 = 25,4 Ω (keduanya &ge; 0 dan konsisten). Latihan: hitung r₁, r₂, dan r₃ jika r₁₂ = 14,5 Ω, r₁₃ = 16,2 Ω, r₂₃ = 21,9 Ω.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk elektroda kecil/batang tunggal berjarak cukup [S1]. Tidak disarankan untuk kisi gardu induk besar.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan panduan uji lapangan [S8]. Menjadi alternatif darurat ketika jalur garis lurus FoP terhalang bangunan atau jurang.</p>
  <h4>Kesalahan umum</h4><p>Menyambung ketiga elektroda terlalu dekat sehingga muncul hasil mustahil bernilai nol atau negatif.</p>
  </details>

  <details>
  <summary><h3>C. Syarat jarak pemisahan dan penyebab munculnya nilai resistansi negatif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek resistansi mutual antar elektroda yang memicu hasil tak masuk akal pada metode segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis penyebab nilai r₁ &le; 0 pada perhitungan segitiga dan menghitung batas pemisahan minimumnya.</p>
  <h4>Poin bahasan</h4><p>Sifat resistansi mutual R_m lebih dari 0 yang menurunkan tegangan jatuh efektif saat dua elektroda berdekatan; syarat pemisahan minimum &ge; 3× kedalaman batang (IEEE Std 81); dampak kedalaman tanam elektroda bantu yang tidak boleh lebih dalam dari elektroda uji.</p>
  <h4>Definisi &amp; notasi</h4><p>R_m: resistansi mutual antar pasangan elektroda (Ω); s: jarak antar elektroda pada segitiga (m); L: kedalaman elektroda uji (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil perhitungan menghasilkan r₁ &le; 0, artinya asumsi r₁₂ = r₁ + r₂ gagal akibat tumpang tindih area resistansi atau kesalahan penulisan angka. Prosedur perbaikan: (1) pastikan tidak ada salah catat pasangan kabel; (2) perbesar sisi segitiga menjadi 5–10× kedalaman L; (3) periksa apakah probe bantu lebih pendek dari L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga batang masing-masing panjang 3 m dipasang dalam segitiga sisi hanya 3 m (1× L). Karena kopling mutual besar, hasil r₁₂ = 15 Ω, r₁₃ = 16 Ω, r₂₃ = 33 Ω → r₁ = (15 + 16 − 33)/2 = −1,0 Ω (gagal!). Latihan: tentukan jarak sisi segitiga minimum yang disyaratkan IEEE Std 81 untuk elektroda batang sepanjang 6 m.</p>
  <h4>Batas Cakupan</h4><p>Menganalisis keterbatasan fisik triangulasi [S1]. Solusi pemodelan matriks mutual penuh dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan panduan uji lapangan [S8]. Langsung terkait dengan propagasi galat pada subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai mutlak dari hasil negatif (|−1,0 Ω| = 1,0 Ω) dan melaporkannya sebagai hasil valid.</p>
  </details>

  <details>
  <summary><h3>D. Propagasi dan amplifikasi kesalahan bila resistansi elektroda bantu jauh lebih besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa elektroda bantu beresistansi tinggi merusak presisi metode segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung amplifikasi ketidakpastian hasil r₁ jika r₂ dan r₃ jauh melebihi r₁.</p>
  <h4>Poin bahasan</h4><p>Turunan kesalahan mutlak dan relatif dari kombinasi linear (r₁₂ + r₁₃ − r₂₃)/2; perbandingan saat r₂ ≈ r₃ ≈ r₁ versus r₂ ≈ r₃ ≈ 20·r₁; syarat praktis kesetaraan orde besaran elektroda bantu.</p>
  <h4>Definisi &amp; notasi</h4><p>δr_12, δr_13, δr_23: kesalahan ukur masing-masing pasangan (Ω); δr_1: kesalahan maksimum hasil akhir r₁ (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan propagasi galat kuadrat rata-rata: δr₁ = 0,5 · √(δr₁₂² + δr₁₃² + δr₂₃²). Jika instrumen memiliki galat relatif ±2%, maka semakin besar r₂ dan r₃, semakin besar nilai mutlak δr₁₂, δr₁₃, δr₂₃ — sehingga galat relatif terhadap r₁ yang kecil membengkak drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika r₁ = 2 Ω sedangkan r₂ = r₃ = 40 Ω, maka r₁₂ = 42 Ω, r₁₃ = 42 Ω, r₂₃ = 80 Ω. Galat alat ±2% memberi δr₁₂ ≈ 0,84 Ω, δr₁₃ ≈ 0,84 Ω, δr₂₃ ≈ 1,60 Ω → δr₁ = 0,5·√(0,706+0,706+2,56) = ±1,00 Ω (±50% terhadap r₁ = 2 Ω!). Latihan: hitung galat relatif pada r₁ jika r₂ dan r₃ berhasil diturunkan menjadi 4 Ω.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis galat numerik metode segitiga [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan panduan uji lapangan [S8]. Mempersiapkan pemahaman propagasi ketidakpastian formal GUM pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai obeng kecil sebagai elektroda bantu r₂/r₃ saat mengukur sistem pembumian gedung beresistansi 2 Ω.</p>
  </details>

  <details>
  <summary><h3>E. Studi perbandingan pemilihan: FoP 62% vs Slope vs Intersecting Curves vs Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis memilih di antara keempat metode berbasis tanah terbuka (stake-based).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu metode paling tepat dan efisien berdasarkan bentuk kisi, ketersediaan lahan, dan tingkat keseragaman tanah.</p>
  <h4>Poin bahasan</h4><p>Matriks evaluasi keempat metode berdasarkan 5 parameter: ukuran/geometri elektroda, ruang bentangan yang dibutuhkan, toleransi tanah berlapis, ketahanan terhadap amplifikasi galat, dan tingkat pengakuan auditor/SLO.</p>
  <h4>Definisi &amp; notasi</h4><p>FoP: Fall-of-Potential; TSM: Tagg Slope Method; IC: Intersecting Curves; 3P-Δ: Triangulasi 3-titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan ringkas: (1) elektroda kecil &amp; lahan D &ge; 5·D_L → gunakan FoP 62% + verifikasi ±6 m; (2) kisi besar, lahan terbatas 2·D_L &le; C kurang dari 5·D_L, tanah seragam → Slope Method; (3) kisi tak beraturan/offset pusat tak diketahui → Intersecting Curves; (4) elektroda kecil tanpa garis lurus tapi ada 2 titik segitiga berjarak → 3P-Δ (pastikan r₂, r₃ rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalasi panel penerangan jalan terpencil dengan 1 batang 2,4 m di pinggir lapangan kosong langsung memakai FoP 62% (D = 25–30 m). Sebaliknya, gardu induk kota berbentuk huruf L dengan batas lahan sempit memilih Slope Method yang divalidasi Intersecting Curves. Latihan: pilih metode terbaik untuk 3 skenario situs berbeda dan tulis justifikasinya.</p>
  <h4>Batas Cakupan</h4><p>Merangkum metode berbasis pemutusan/tanah terbuka Bab 6–8. Metode tanpa melepas sambungan dibahas di Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan panduan uji lapangan [S8]. Menutup kelompok metode 3-kutub sebelum beralih ke akurasi 4-kutub (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memilih metode segitiga untuk menguji kisi gardu induk hanya karena lebih cepat daripada membentangkan kabel lurus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Metode 4-Kutub (4-Wire) untuk Eliminasi Resistansi Kabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengukuran 4-kutub (E, ES, S, H) berbasis prinsip Kelvin untuk menguji elektroda beresistansi sangat rendah (kurang dari 1 Ω) tanpa terganggu resistansi kabel maupun jepit terminal.</p>

  <details>
  <summary><h3>A. Prinsip pengukuran Kelvin 4-kutub (E, ES, S, H)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan jalur arus dan tegangan tepat di terminal elektroda uji E untuk menghilangkan jatuh tegangan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar skema pengawatan 4-kutub (E–ES–S–H) dan membuktikan mengapa resistansi kabel E dan kontak jepitnya tidak memengaruhi bacaan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dua kabel terpisah pada elektroda target: E (jalur arus) dan ES (jalur sensor tegangan); jalur arus E–H dan jalur tegangan ES–S; impedansi masukan voltmeter tinggi pada jalur ES sehingga arus pada kabel ES ≈ 0 A.</p>
  <h4>Definisi &amp; notasi</h4><p>E: terminal arus ke elektroda uji; ES: terminal sensor tegangan ke elektroda uji; S: probe potensial; H: probe arus; R_cE: resistansi kabel + kontak jepit E (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tidak ada arus signifikan mengalir pada kabel ES (I_ES ≈ 0), jatuh tegangan I_ES · R_cES ≈ 0 V. Maka voltmeter membaca tepat beda potensial murni antara permukaan elektroda target dan probe S, sehingga R_E = V_ES−S / I_E−H bebas dari R_cE. Langkah pemasangan: jepit kabel E dan ES secara terpisah di busbar bersih (jangan menjepit kabel ES di atas rahang klip E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur kisi gardu target 0,25 Ω menggunakan kabel sepanjang 10 m dengan R_cE = 0,45 Ω. Pada mode 3-kutub (tanpa ES terpisah), hasil melonjak menjadi 0,70 Ω (+180%!). Pada mode 4-kutub, hasil tetap tepat 0,25 Ω. Latihan: gambarkan letak titik jepit E dan ES yang benar vs salah pada baut busbar tembaga.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eliminasi R_lead elektroda E [S1][S3]. Berbeda dari konfigurasi 4-pin Wenner untuk resistivitas tanah (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menyempurnakan akurasi metode 3-kutub Bab 6 untuk objek target kurang dari 1 Ω.</p>
  <h4>Kesalahan umum</h4><p>Menjepit klip ES di permukaan luar bodi klip E atau memakai jumper pendek di terminal alat sehingga keunggulan 4-kutub hilang.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan pengawatan 4-kutub resistansi elektroda vs 4-pin Wenner resistivitas</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan paling sering di lapangan ketika teknisi mencampuradukkan dua mode 4-terminal pada earth tester.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan, posisi pin, dan rumus akhir antara mode 4-pole R_E dan mode 4-pin ρ (Wenner).</p>
  <h4>Poin bahasan</h4><p>Mode 4-pole R_E: dua kabel (E &amp; ES) menuju elektroda terpasang yang sama, S di 62% D, H di 100% D, satuan Ω; Mode 4-pin Wenner: keempat kabel menuju 4 pin terpisah di tanah berjarak sama a (C1–P1–P2–C2), satuan Ω·m.</p>
  <h4>Definisi &amp; notasi</h4><p>R_E: resistansi elektroda terpasang (Ω); ρ: resistivitas tanah (Ω·m); a: spasi seragam Wenner (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi cepat sebelum menekan START: (1) pastikan sakelar mode alat cocok dengan pengawatan (tampilan Ω vs Ω·m); (2) bila mengukur R_E kurang dari 1 Ω, cek apakah 2 kabel benar-benar terpasang ke objek uji yang sama dan 2 kabel terpasang ke S &amp; H; (3) bila mengukur ρ, cek apakah jarak a antar keempat pin sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang teknisi lupa memindahkan jumper E–ES ke mode Wenner sehingga alat membaca nilai R terlalu rendah dan menghasilkan nilai ρ keliru di laporan survei tanah. Latihan: buat tabel komparasi 4 baris (jumlah titik tanah, objek terhubung, satuan, rumus) antara 4-pole R_E dan Wenner 4-pin.</p>
  <h4>Batas Cakupan</h4><p>Berfokus mencegah kesalahan pengawatan di lapangan [S3]. Detail pengukuran Wenner dibahas penuh di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menjadi jembatan pembeda sebelum beralih ke bab resistivitas tanah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap istilah '4-pole test' selalu berarti uji resistivitas tanah Wenner.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi khusus pada kisi pembumian gardu induk (kurang dari 1 Ω) dan pembumian peralatan sensitif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pengujian 4-kutub wajib diterapkan pada target resistansi ultra-rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar penurunan kesalahan yang dicapai metode 4-kutub dibanding 3-kutub saat menguji kisi 0,1–0,5 Ω.</p>
  <h4>Poin bahasan</h4><p>Kisi gardu induk 150/500 kV dengan R_target kurang dari 0,5 Ω; pengaruh oksidasi ringan pada klem jepit (0,1–0,3 Ω); penempatan titik E dan ES terpisah pada riser kisi berbeda untuk memeriksa kontinuitas sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>R_grid: resistansi kisi pembumian gardu (Ω); ΔR_contact: resistansi tambahan dari permukaan oksidasi/kotoran jepit (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gardu induk: (1) amplas/bersihkan dua area terpisah di riser tembaga kisi; (2) jepit E pada titik 1 dan ES pada titik 2; (3) bentangkan kabel S dan H sesuai FoP/Slope; (4) gunakan resolusi alat 0,01 Ω atau 0,001 Ω dan catat stabilitas minimal 3 pembacaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji kisi 0,32 Ω dengan jepit kotor (R_contact = 0,18 Ω), metode 3-kutub melaporkan 0,50 Ω (tampak nyaris gagal), sedangkan 4-kutub melaporkan nilai sebenarnya 0,32 Ω. Latihan: hitung rasio galat akibat R_contact = 0,10 Ω pada tiga target berbeda: 10 Ω, 2 Ω, dan 0,2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk uji arus rendah 4-kutub [S1][S3]. Pengujian arus tinggi staged fault dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menghubungkan syarat margin rendah Bab 2.E dengan instrumen resolusi tinggi Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemisahan E dan ES saat target kurang dari 0,5 Ω sehingga biaya perbaikan kisi terbuang akibat salah baca.</p>
  </details>

  <details>
  <summary><h3>D. Penanganan kabel panjang, kopling mutual, dan tata letak lintasan terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menekan kesalahan induktansi mutual ketika arus uji mengalir di kabel H dan sensor di kabel S terbentang ratusan meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur geometri peletakan kabel H dan S pada pengujian 4-kutub jarak jauh untuk meminimalkan kesalahan fasa induktif.</p>
  <h4>Poin bahasan</h4><p>Kopling induktif M antar kabel H dan S paralel (tegangan induksi V_m = jωMI); efek makin parah pada frekuensi tinggi dan resistansi target rendah (kurang dari 0,5 Ω); aturan sudut pemisahan kabel (90° atau jarak paralel &ge; 2–5 m); teknik koreksi dengan pengukuran arus rendah frekuensi ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>M: induktansi mutual kabel paralel (H/m); ω = 2πf: frekuensi sudut uji (rad/s); Z_error = jωMℓ: impedansi galat kopling (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi lapangan: (1) jangan mengikat atau menyelipkan kabel H dan S dalam satu saluran panjang; (2) arahkan kabel H dan S membentuk sudut besar (misal 60°–90°) bila ruang memungkinkan pada kisi sangat rendah, atau jaga jarak paralel antar kabel; (3) periksa apakah bacaan berubah saat posisi kabel S digeser ke samping sejauh 3 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada f = 128 Hz, panjang paralel 100 m dengan kopling M = 0,5 µH/m menimbulkan reaktansi galat X_m = 2π·128·(50×10⁻⁶) = 0,040 Ω (galat signifikan 20% untuk kisi 0,20 Ω!). Latihan: hitung X_m jika frekuensi uji dinaikkan ke 1.470 Hz pada panjang paralel yang sama.</p>
  <h4>Batas Cakupan</h4><p>Membahas gangguan induktif kabel pada pengujian AC [S1]. Fenomena induktansi tanah impuls dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Melengkapi pemahaman pengelolaan aksesori kabel Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kabel H dan S berdampingan rapat di dalam satu selang atau di sepanjang pagar logam sepanjang 100 m.</p>
  </details>

  <details>
  <summary><h3>E. Diagnosa kesalahan pembacaan pada mode 4-kutub (bacaan tak stabil atau terlalu tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan troubleshooting terstruktur ketika pengujian 4-kutub menampilkan pesan kesalahan atau angka tidak wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi penyebab kegagalan uji 4-kutub secara cepat: kabel ES putus, jumper tertinggal, R_H tinggi, atau interferensi tegangan liar.</p>
  <h4>Poin bahasan</h4><p>Tabel gejala vs akar masalah: bacaan 'Err/OL' (kabel ES atau E terbuka), bacaan nol/sangat kecil (jumper tidak dilepas atau korting ES–E), bacaan berfluktuasi (V_n tinggi/frekuensi bentrok), bacaan jauh lebih tinggi dari perkiraan (kontak oksidasi atau R_H/R_S melebihi batas).</p>
  <h4>Definisi &amp; notasi</h4><p>OL: Overload / Open Loop; V_n: tegangan noise terukur (V); R_loop_test: pengecekan kontinuitas loop E–H dan ES–S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek cepat 5 menit: (1) periksa apakah jumper E–ES benar-benar dicabut; (2) cek indikator R_H dan R_S; (3) ukur tegangan liar AC/DC pada terminal ES–S; (4) tukar atau cek kontinuitas masing-masing kabel gulung secara terpisah dengan ohmmeter; (5) geser frekuensi uji satu tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: layar menampilkan 'OL' padahal R_H = 1,2 kΩ dan R_S = 1,5 kΩ. Pemeriksaan menemukan klip kabel ES terlepas dari baut busbar saat ditarik angin, sehingga loop tegangan terbuka. Latihan: susun diagram alir troubleshooting 4 langkah jika bacaan 4-kutub berosilasi antara 0,15 Ω dan 1,80 Ω.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok metode kabel/tanah terbuka 2/3/4-kutub [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menjadi prasyarat sebelum masuk ke pengujian tanpa melepas sambungan (Bab 10–11).</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan elektroda tanah rusak padahal penyebab utamanya kabel gulung ES putus di dalam isolasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengukuran Selektif (3-Kutub + Klem Arus)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode selektif (ART / Attached Rod Technique) yang menggabungkan probe bantu H/S dengan klem arus untuk mengukur satu cabang elektroda paralel tanpa melepas baut atau mematikan sistem.</p>

  <details>
  <summary><h3>A. Prinsip dasar isolasi cabang paralel dengan klem arus (ART)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penambahan klem arus memisahkan arus cabang elektroda target dari arus jalur paralel lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus resistansi cabang selektif R_E = V_ES / I_E dan menjelaskan syarat klem dapat mengukur elektroda tanpa memutus test link.</p>
  <h4>Poin bahasan</h4><p>Pada sistem terhubung paralel (misal beberapa menara/panel/batang), arus injeksi total I_total terbagi menjadi I_E (melalui elektroda target) dan I_par (melalui jalur paralel lain); sensor tegangan tetap mengukur V_ES antara elektroda target dan probe S; klem arus hanya melingkari konduktor turun menuju elektroda target.</p>
  <h4>Definisi &amp; notasi</h4><p>I_total: arus injeksi alat dari E ke H (A); I_E: arus yang benar-benar mengalir ke tanah lewat elektroda target (A); I_par: arus bocor ke jalur paralel lain (A); V_ES: potensial antara E dan S (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan hukum Ohm pada cabang elektroda target: R_E = V_ES / I_E. Klem arus hanya mengukur I_E sehingga arus I_par yang lari ke pipa, netral, atau batang lain diabaikan oleh perhitungan resistansi. Prosedur pemasangan: (1) tancapkan H dan S sesuai aturan FoP Bab 6; (2) jepit kabel E pada konduktor menuju elektroda; (3) pasang klem arus tepat di bawah titik jepit E, di atas masuk ke tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: injeksi alat I_total = 25 mA menghasilkan V_ES = 0,12 V. Jika 20 mA lari lewat ikatan netral (I_par) dan hanya 5 mA benar-benar turun lewat batang target (I_E), maka metode 3-kutub biasa salah membaca 0,12/0,025 = 4,8 Ω, sedangkan metode selektif benar membaca 0,12/0,005 = 24,0 Ω! Latihan: hitung R_E sebenarnya jika V_ES = 0,20 V, I_total = 40 mA, dan klem arus membaca I_E = 16 mA.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada isolasi satu cabang paralel dengan probe bantu tetap [S1][S3]. Untuk metode tanpa probe bantu sama sekali, lihat Bab 11.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menjawab keterbatasan jalur paralel yang diidentifikasi pada Bab 6.F.</p>
  <h4>Kesalahan umum</h4><p>Memasang klem arus di atas titik jepit kabel E sehingga klem membaca I_total atau I_par, bukan I_E.</p>
  </details>

  <details>
  <summary><h3>B. Geometri penempatan klem arus terhadap titik sambungan E dan ikatan tanah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tata letak fisik yang wajib diikuti agar tidak terjadi salah ukur akibat pembagian arus sebelum klem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi lokasi pemasangan klem arus dan jarak minimumnya dari titik jepit E maupun cabang paralel terdekat.</p>
  <h4>Poin bahasan</h4><p>Aturan urutan fisik dari atas ke bawah (panel → ikatan paralel → titik jepit kabel E → klem arus → batang elektroda tanah); pencegahan posisi terbalik pada riser tembaga kembar; jarak pemisahan rahang klem dari kabel lain untuk menekan medan elektromagnetik pengganggu.</p>
  <h4>Definisi &amp; notasi</h4><p>x_clamp: jarak klem arus terhadap titik injeksi E (cm); R_riser: resistansi fisik riser di antara titik E dan klem (mΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan posisi: (1) telusuri jalur kabel dari bak kontrol hingga ke batang; (2) pastikan klem melingkari seluruh konduktor tunggal menuju batang target dan tidak ikut melingkari jumper paralel atau kabel E; (3) beri jarak minimal 5–10 cm antara klip E dan rahang klem agar tidak terjadi induksi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bak kontrol dua batang yang disatukan busbar tembaga, menjepit kedua batang bersamaan tidak mengisolasi batang mana pun. Untuk menguji batang 1 saja, klem dipasang melingkari konduktor batang 1 di bawah busbar penyatu. Latihan: gambar posisi titik E, titik S/H, dan klem arus pada gardu dengan 3 down conductor LPS yang diikat ring atas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi geometri klem selektif [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Melanjutkan prinsip pembagian arus Bab 10.A ke troubleshooting akurasi Bab 10.C–E.</p>
  <h4>Kesalahan umum</h4><p>Memasang klem di atas busbar penyatu paralel sehingga arus seluruh sistem ikut terbaca.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi akurasi dan batas rasio pembagian arus I_E / I_total</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan metode selektif kehilangan sensitivitas akibat arus cabang I_E yang terlalu kecil dibanding I_total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio arus cabang dan menentukan apakah nilai arus I_E masih berada di atas batas noise dan ambang bawah klem.</p>
  <h4>Poin bahasan</h4><p>Jika R_E sangat besar dibanding R_par, sebagian besar arus I_total lari ke jalur paralel (I_E → sangat kecil); keterbatasan sensitivitas klem arus pada sinyal arus kurang dari 0,1–0,5 mA; batas bawah rentang IEC 61557-5 selektif (sering dimulai dari 0,12 Ω atau 0,44 Ω).</p>
  <h4>Definisi &amp; notasi</h4><p>k_div = I_E / I_total: fraksi arus yang melewati cabang uji; I_clamp,min: batas deteksi arus valid klem arus (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria kelayakan bacaan: hitung perkiraan I_E = I_total × [R_par / (R_E + R_par)]. Jika I_E kurang dari 2 × batas derau klem (misal kurang dari 0,5 mA), pembacaan berisiko tidak stabil atau melenceng jauh. Tindakan perbaikan: tingkatkan tegangan uji U_N dari 25 V ke 50 V, turunkan R_H, atau putus sementara jalur paralel bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila R_E = 50 Ω terhubung paralel dengan jaringan netral R_par = 0,5 Ω, maka hanya ≈ 1% arus yang turun lewat E. Untuk I_total = 20 mA, I_E hanya 0,2 mA — sangat dekat dengan batas noise klem arus. Latihan: hitung rasio k_div jika R_E = 4 Ω dan R_par = 1 Ω, lalu evaluasi keandalannya.</p>
  <h4>Batas Cakupan</h4><p>Membahas batas metrologis metode selektif [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Mendasari pemilihan antara selektif (Bab 10) dan pemutusan penuh 3/4-kutub (Bab 6/9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode selektif selalu memiliki akurasi sama tinggi tanpa peduli sekecil apa arus yang terbaca klem.</p>
  </details>

  <details>
  <summary><h3>D. Pengujian menara transmisi dan sistem LPS multi-down-conductor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode selektif untuk menguji satu kaki menara transmisi atau satu down conductor LPS tanpa membongkar ring pembumian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi integritas setiap kaki menara atau tiap titik turun LPS secara individual.</p>
  <h4>Poin bahasan</h4><p>Pengujian empat kaki menara saluran udara tanpa melepas OPGW/ground wire (masing-masing kaki diklem di bawah titik sambung); pemeriksaan 4–8 down conductor gedung bertingkat; penggunaan klem fleksibel (Rogowski/flex clamp) untuk profil baja siku atau struktur kaki beton lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>R_leg1–R_leg4: resistansi tiap kaki menara (Ω); R_tower_eff: resistansi paralel gabungan kaki menara (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menara: (1) rentangkan kabel S dan H menjauhi garis transmisi (usahakan sudut 60°–90° untuk menekan induksi); (2) pasang E di bagian atas kaki menara di atas klem; (3) lingkarkan klem fleksibel mengelilingi satu kaki baja; (4) ukur R_leg1 hingga R_leg4 bergantian dan bandingkan keseimbangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji selektif pada 4 kaki menara menghasilkan R_leg = [3,2; 3,5; 3,4; 18,9] Ω. Kaki ke-4 langsung terdeteksi mengalami putus klem atau korosi parah meskipun nilai total gabungan menara tampak baik (~1,1 Ω). Latihan: hitung nilai paralel keempat kaki menara tersebut dan jelaskan mengapa inspeksi total tidak akan menangkap kerusakan kaki ke-4.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk uji frekuensi rendah selektif [S1]. Uji menara dengan gelombang impuls petir dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menghubungkan pemeliharaan struktur luar ke format laporan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melepas kawat tanah puncak menara saat jaringan transmisi masih beroperasi untuk melakukan uji 3-kutub biasa.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi klem, pengaruh cross-talk elektromagnetik, dan perawatan rahang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber kesalahan akibat celah udara rahang klem, debu besi, dan medan magnet dari konduktor tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keutuhan rahang klem arus sebelum dipakai dan mencegah kesalahan cross-talk di ruang panel sempit.</p>
  <h4>Poin bahasan</h4><p>Prinsip celah udara (µm) pada inti ferit yang menurunkan induktansi dan sensitivitas klem; pengaruh getaran/benturan jatuh terhadap pergeseran nol; efek cross-talk dari kabel berarus tinggi 50 Hz di dekat klem; verifikasi berkala dengan loop kalibrasi pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>g_air: celah udara pada sambungan rahang ferit (µm); B_ext: medan magnet eksternal (mT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi harian klem: (1) bersihkan kedua permukaan ferit rahang dengan kain kering bebas serat; (2) pastikan rahang menutup rapat tanpa bunyi/celah saat dikunci; (3) jauhkan klem minimal 15–20 cm dari kabel fasa berarus beban tinggi; (4) lakukan pengecekan fungsi terhadap resistor kalibrasi standar (misal 1 Ω, 5 Ω, 10 Ω).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sehelai pasir/serpihan cat tipis sebesar 0,1 mm di celah rahang klem menyebabkan bacaan arus turun 8–15%, sehingga nilai R_E = V/I terbaca lebih tinggi palsu hingga 18%. Latihan: jelaskan mengapa klem fleksibel memerlukan penandaan pengunci yang tepat agar lingkaran tertutup tanpa bocor fluks.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mutu perangkat klem arus selektif [S3]. Verifikasi kalibrasi lab formal SNI ISO/IEC 17025 dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan IEC 61557-5:2019 [S3]. Menjadi prasyarat kualitas sebelum memasuki metode dual-clamp Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sambil menekan gagang klem kuat-kuat dengan tangan atau membiarkan permukaan rahang berkerak oksidasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Metode Clamp-On / Stakeless (2-Klem / Dual-Clamp)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tuntas pengujian tanpa probe tanah (stakeless/clamp-on) menggunakan prinsip induksi dua transformator, pemodelan loop paralel, syarat aplikasi sah, serta keterbatasan fatalnya.</p>

  <details>
  <summary><h3>A. Prinsip kerja dual-clamp: transformator induksi (TX) dan sensor arus (RX)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme induksi tegangan konstan ke dalam loop pembumian tertutup dan pembacaan arus sirkulasi yang dihasilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara elektris cara kerja clamp-on ground resistance tester (baik model rahang tunggal terpadu maupun 2 klem terpisah).</p>
  <h4>Poin bahasan</h4><p>Susunan dua kumparan inti ferit dalam satu rahang (atau dua klem terpisah berjarak): kumparan pemancar (TX) menginduksi tegangan E_ind frekuensi tinggi (umumnya ~1,6–3,2 kHz) ke konduktor tanah; kumparan penerima (RX) mengukur arus I_loop yang mengalir akibat E_ind; perhitungan R_loop = E_ind / I_loop.</p>
  <h4>Definisi &amp; notasi</h4><p>E_ind: tegangan induksi frekuensi uji TX (V); I_loop: arus sirkulasi terukur RX (A); R_loop: resistansi total loop tertutup (Ω); f_clamp: frekuensi kerja klem (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena E_ind dijaga tetap oleh rangkaian osilator instrumen, besar arus I_loop berbanding terbalik terhadap resistansi total loop tertutup. Alat menampilkan R_loop = E_ind / I_loop langsung dalam Ω tanpa perlu menancapkan satu pun probe bantu ke tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klem menginduksi E_ind = 20 mV pada konduktor tiang listrik multi-grounded. Jika kumparan RX membaca arus sirkulasi I_loop = 4,0 mA, maka tampilan layar menunjukkan R_loop = 0,020 / 0,004 = 5,0 Ω. Latihan: berapa arus I_loop yang harus dideteksi RX jika R_loop sistem bernilai 100 Ω dengan E_ind = 20 mV?</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip elektromagnetik clamp-on sesuai edisi IEC 61557-5:2019 [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Menjadi dasar pemahaman model rangkaian paralel subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira klem dapat 'menembak' sinyal ke tanah langsung dari satu batang terisolasi tanpa memerlukan jalur balik tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Pemodelan rangkaian paralel loop tertutup dan asumsi R_par ≪ R_E</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan resistansi loop terukur pada jaringan multi-grounded dan menghitung galat akibat nilai R_par yang tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar bias konservatif yang selalu melekat pada bacaan dual-clamp terhadap nilai R_E sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Model listrik jaringan N elektroda paralel: R_E terhubung seri dengan paralel sisa jaringan R_par = (1/R₁ + 1/R₂ + … + 1/R_n)⁻¹; persamaan R_ukur = R_E + R_par; kondisi validitas bila R_par jauh lebih kecil daripada R_E (misal 20–100 tiang terhubung netral).</p>
  <h4>Definisi &amp; notasi</h4><p>R_E: resistansi elektroda target (Ω); R_1…R_n: resistansi elektroda paralel lain dalam jaringan (Ω); R_par: resistansi ekuivalen paralel sisa jaringan (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan dasar: R_ukur = R_E + R_par. Karena R_par selalu bernilai positif (lebih dari 0 Ω), metode clamp-on selalu memberikan hasil sedikit lebih tinggi (konservatif) dari R_E sebenarnya. Bila terdapat 25 elektroda masing-masing ≈ 10 Ω dalam jaringan, maka R_par ≈ 10/24 ≈ 0,42 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jaringan tiang listrik dengan 30 batang paralel (rata-rata 9 Ω/batang), R_par ≈ 9/29 = 0,31 Ω. Jika batang target sebenarnya R_E = 4,5 Ω, clamp-on menampilkan R_ukur ≈ 4,81 Ω (galat +6,9%, konservatif). Latihan: hitung bacaan clamp-on jika hanya terdapat 2 elektroda paralel masing-masing 5 Ω dan 5 Ω — mengapa hasilnya tampak 10 Ω (galat +100%)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi jaringan paralel murni [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Menjadi argumen utama pembatasan penggunaan pada subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan clamp-on pada gedung yang hanya memiliki 2–3 batang terhubung lalu menganggap bacaan 10 Ω berarti kedua batang buruk.</p>
  </details>

  <details>
  <summary><h3>C. Kondisi aplikasi yang sah vs larangan penggunaan pada elektroda terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan skenario tepat guna clamp-on dari kondisi di mana metode ini mutlak dilarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak penggunaan clamp-on secara tepat pada komisioning situs baru, elektroda tunggal, atau loop logam penuh.</p>
  <h4>Poin bahasan</h4><p>Aplikasi sah: jaringan tiang distribusi PLN (multi-grounded neutral), menara telekomunikasi terhubung banyak kabel, pemeliharaan rutin cepat sistem terpasang yang telah diuji FoP. Larangan mutlak: elektroda tunggal tanpa jalur balik (tampil OL), komisioning instalasi baru tanpa netral, serta jalur balik logam penuh tanpa lewat tanah (tampil kurang dari 0,1 Ω palsu!).</p>
  <h4>Definisi &amp; notasi</h4><p>R_loop_metal: resistansi jalur logam tertutup yang memintas tanah (Ω); OL: indikasi rangkaian terbuka (loop terputus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas pemeriksaan cepat: (1) periksa apakah konduktor yang diklem benar-benar bagian dari loop tanah paralel yang kembali lewat bumi; (2) bila layar menampilkan angka sangat kecil (kurang dari 0,1 Ω), curigai adanya loop logam tertutup (seperti pagar/rangka baja/busbar terikat di atas dan bawah) yang memintas tanah; (3) bila layar OL, berarti tidak ada jalur balik atau konduktor putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi menjepit kabel pembumian panel yang ternyata membentuk loop tertutup dengan rangka baja gedung dan netral PLN melalui jalur kabel tanpa benar-benar menguji resistansi bumi; alat membaca 0,04 Ω. Ini adalah bacaan palsu (shorted metallic loop). Latihan: sebutkan 3 skenario di mana clamp-on wajib diganti dengan FoP 3-kutub.</p>
  <h4>Batas Cakupan</h4><p>Mengacu peringatan IEEE Std 81 dan praktik industri [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Melengkapi matriks keputusan pemilihan metode di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan komisioning SLO gedung baru menggunakan clamp-on agar tidak repot menancapkan probe bantu.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan dua klem terpisah (dual-clamp) untuk kabel besar dan busbar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan konfigurasi dua klem terpisah dibanding clamp-on satu rahang terpadu pada konduktor tak beraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan klem TX dan RX terpisah dengan jarak minimum yang benar untuk mencegah kopling langsung.</p>
  <h4>Poin bahasan</h4><p>Mengapa rahang terpadu terbatas pada kabel/batang berdiameter &le; 32–50 mm; pemakaian dua klem fleksibel/besar terpisah pada strip tembaga lebar atau pipa; jarak minimum antar klem (biasanya &ge; 10–30 cm) agar medan magnet TX tidak langsung terinduksi ke RX di udara.</p>
  <h4>Definisi &amp; notasi</h4><p>d_TX_RX: jarak pemisahan minimum antar klem TX dan RX (cm); R_strip: resistansi strip konduktor yang berada di antara kedua klem (mΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan dua klem terpisah: (1) pasangkan klem TX (injeksi) dan klem RX (sensor) pada konduktor yang sama; (2) beri jarak &ge; 10 cm (atau sesuai manual alat, sebagian model &ge; 30 cm) dengan posisi sumbu miring 90° bila sempit; (3) pastikan kedua klem menutup rapat dan berada di bawah titik cabang paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengujian ground riser strip tembaga 50 × 5 mm di gardu, rahang terpadu 35 mm tidak cukup lebar; digunakan dua klem berdiameter rahang 100 mm berjarak 20 cm. Latihan: apa yang akan tampil di layar jika klem TX dan RX ditempelkan terlalu rapat hingga saling bersentuhan?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi fisik dua klem terpisah [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Berhubungan erat dengan perawatan rahang klem pada Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan klem TX dan RX sejajar rapat sehingga terjadi kopling udara langsung yang menurunkan bacaan secara palsu.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran arus bocor RMS ke tanah sebagai diagnostik tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fungsi fitur tambahan clamp-on ground tester untuk memantau arus bocor (earth leakage current) pada kondisi aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur arus bocor/sirkulasi RMS di konduktor pembumian dan menilai dampaknya terhadap validitas bacaan R_loop.</p>
  <h4>Poin bahasan</h4><p>Rentang umum deteksi arus bocor (0,1 mA hingga 20–30 A RMS); bahaya arus bocor tinggi yang menjenuhkan inti ferit klem atau mengganggu frekuensi sensor; identifikasi sumber kebocoran isolasi gedung atau harmonisa netral 50 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>I_leak: arus bocor atau arus sirkulasi ke tanah (mA atau A RMS); I_noise,max: batas arus pengganggu maksimum pada konduktor agar pengukuran R_loop tetap akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) alihkan clamp-on ke mode arus (A RMS) terlebih dahulu sebelum mode Ω; (2) catat besar arus yang mengalir; (3) bila arus melebihi batas spesifikasi pabrikan (misal lebih dari 2 A atau lebih dari 10 A tergantung model), hentikan interpretasi Ω karena inti ferit dapat jenuh dan gunakan metode 3/4-kutub saat padam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran awal arus pada kabel grounding panel utama menunjukkan 4,2 A RMS — jauh di atas batas interferensi 2 A dari alat clamp-on tersebut. Pemeriksaan lebih lanjut menemukan kebocoran isolasi pada motor pompa atau kesalahan ikatan N–PE di subpanel. Latihan: mengapa pemeriksaan arus bocor wajib dilakukan sebelum mencatat angka Ω pada clamp-on?</p>
  <h4>Batas Cakupan</h4><p>Membahas fitur diagnostik arus bocor pada alat clamp-on [S3]. Analisis trip RCD 30 mA dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Terkait dengan skrining interferensi Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan arus pengganggu (noise icon) saat layar tetap menampilkan angka Ω.</p>
  </details>

  <details>
  <summary><h3>F. Efek frekuensi tinggi (1,6–3,2 kHz) pada komponen induktif loop</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa frekuensi kerja klem yang jauh lebih tinggi dari 50 Hz dapat membuat bacaan lebih besar daripada nilai 50 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tambahan reaktansi induktif akibat jalur konduktor loop yang panjang dan membedakannya dari kenaikan resistansi tanah.</p>
  <h4>Poin bahasan</h4><p>Karena E_ind bekerja pada frekuensi tinggi (~1,6–3,2 kHz), setiap induktansi kabel loop L_loop menghasilkan reaktansi X_L = 2πfL_loop yang 32–64 kali lebih besar dibandingkan pada 50 Hz; dampak pada jaringan loop udara yang sangat panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>X_L(f): reaktansi induktif loop pada frekuensi kerja klem (Ω); Z_loop = √(R_loop² + X_L²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung reaktansi induktif X_L = 2π·f_clamp·L_loop pada frekuensi injeksi klem (1,6–3,2 kHz), (2) bandingkan terhadap nilai X_L pada 50 Hz, (3) hitung impedansi terukur Z_loop = √(R_loop² + X_L²), dan (4) evaluasi persentase kenaikan relatif terhadap R_loop murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila suatu jalur kabel loop udara panjang memiliki L_loop = 100 µH, pada f = 50 Hz nilai X_L = 0,031 Ω (bisa diabaikan). Namun pada f_clamp = 3.200 Hz, X_L = 2π·3.200·100×10⁻⁶ = 2,01 Ω. Jika R_loop murni = 3,0 Ω, clamp-on akan menampilkan Z_loop = √(3² + 2,01²) = 3,61 Ω (+20% lebih besar). Latihan: hitung besar persentase kenaikan pembacaan impedansi clamp-on f = 1.600 Hz pada loop L_loop = 150 µH jika resistansi tanah murni R_loop = 2,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Membahas sifat fisika frekuensi kerja dual-clamp [S1][S3]. Pengujian impedansi surja impuls petir dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3] dan panduan uji lapangan [S8]. Menutup analisis metode dual-clamp dan menyiapkan perbandingan menyeluruh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menuntut kesamaan angka mutlak hingga 0,01 Ω antara bacaan clamp-on 3 kHz dengan FoP 128 Hz pada jaringan kabel panjang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pengukuran Resistivitas Tanah dengan Metode Wenner 4-Pin (ASTM G57)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode standar industri Wenner 4-pin untuk memetakan resistivitas tanah dangkal (hingga ~30–50 m) sebagai data masukan perancangan pembumian.</p>

  <details>
  <summary><h3>A. Susunan simetris 4-pin Wenner (C1–P1–P2–C2) dan asumsi dasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan empat elektroda lurus berjarak seragam dan fungsi masing-masing pin arus serta tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang lintasan Wenner 4-pin dengan benar sesuai penandaan terminal instrumen (C1–P1–P2–C2 atau H–S–ES–E).</p>
  <h4>Poin bahasan</h4><p>Pin terluar C1 dan C2 (atau H dan E) menginjeksi arus AC; pin dalam P1 dan P2 (atau S dan ES) mengukur beda potensial; jarak ketiga interval sama persis (spasi a); syarat bebas benda logam bawah tanah sejajar lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>a: spasi seragam antar pin berdekatan (m); b: kedalaman tanam pin ke tanah (m); C1, C2: pin arus luar; P1, P2: pin potensial dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lapangan: (1) pastikan jumper E–ES pada alat sudah dilepas; (2) bentangkan pita ukur lurus sejauh 3·a; (3) tancapkan 4 pin tepat di titik 0, a, 2a, dan 3a dengan kedalaman sama b &le; a/20; (4) hubungkan kabel sesuai urutan terminal; (5) pastikan nilai resistansi R terbaca stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk spasi a = 4 m, total bentangan adalah 3 × 4 = 12 m, dengan pin di posisi 0 m, 4 m, 8 m, dan 12 m. Kedalaman tanam maksimum b &le; 4/20 = 0,20 m (20 cm). Latihan: tentukan posisi keempat pin dan batas kedalaman tanam maksimum untuk spasi a = 1 m dan a = 10 m.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada survei resistivitas dangkal untuk keperluan pembumian listrik [S1][S3]. Bukan untuk eksplorasi tambang/akuifer dalam (Bidang 09).</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3], IEEE Std 81-2012 [S1], dan klasifikasi AWWA [S7]. Membedakan secara operasional dari konfigurasi 4-pole R_E pada Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa melepas jumper E–ES atau menukar posisi kabel pin arus dengan pin tegangan.</p>
  </details>

  <details>
  <summary><h3>B. Rumus resistivitas Wenner sederhana vs rumus koreksi kedalaman pin b</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan membandingkan rumus ρ = 2πaR dengan rumus penuh bila syarat b &le; a/20 tidak terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus yang tepat dan menghitung besar kesalahan sistematis apabila pin ditanam terlalu dalam pada spasi pendek.</p>
  <h4>Poin bahasan</h4><p>Rumus umum penuh Wenner: ρ = 4πaR / [1 + 2a/√(a² + 4b²) − a/√(a² + b²)]; penyederhanaan menjadi ρ = 2πaR ketika b ≪ a (b &le; a/20); kesalahan relatif bila b/a = 0,2 atau 0,3.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ: resistivitas semu rata-rata (Ω·m); R: nilai resistansi terbaca (Ω); a: spasi antar pin (m); b: kedalaman tanam pin (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus sederhana ρ = 2πaR hanya bila b &le; a/20 (5% dari a). Pada spasi sangat pendek (misal a = 0,5 m atau 1 m), jika pin perlu ditancapkan sedalam b = 0,2 m agar kontak stabil, wajib gunakan rumus penuh agar nilai ρ tidak terlalu kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada a = 1,0 m, b = 0,30 m, terukur R = 10,0 Ω. Rumus sederhana memberi ρ = 2π(1)(10) = 62,83 Ω·m. Namun rumus penuh: penyebut = 1 + 2/√(1+0,36) − 1/√(1+0,09) = 1 + 1,715 − 0,958 = 1,757, sehingga ρ_eksak = 4π(1)(10)/1,757 = 71,52 Ω·m (rumus sederhana meleset −12,1%!). Latihan: hitung rasio koreksi jika a = 2 m dan b = 0,4 m.</p>
  <h4>Batas Cakupan</h4><p>Berbasis ASTM G57 dan IEEE Std 81-2012 [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3], IEEE Std 81-2012 [S1], dan klasifikasi AWWA [S7]. Menjadi landasan ketelitian perhitungan sebelum menyusun tabel Barnes Layer (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memukul pin sejauh 40 cm saat menguji spasi a = 1 m lalu langsung mengalikan 2πaR.</p>
  </details>

  <details>
  <summary><h3>C. Kedalaman investigasi efektif dan pemilihan seri spasi a</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara spasi a dengan kedalaman rata-rata tanah yang terukur untuk menyusun rencana survei.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang deret spasi a yang mencakup lapisan atas hingga kedalaman elektroda target.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi kedalaman investigasi efektif ≈ a (hingga ~0,75a–1,0a tergantung stratifikasi); rekomendasi seri spasi (misal a = 0,5; 1; 2; 3; 4; 6; 8; 10; 15; 20; 30 m); batas survei gardu induk vs rumah tinggal.</p>
  <h4>Definisi &amp; notasi</h4><p>z_eff: kedalaman investigasi efektif (m); a_max: spasi maksimum survei (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman pemilihan: (1) untuk desain elektroda batang dangkal (3 m), uji minimal spasi 0,5; 1; 2; 3; 4; dan 6 m; (2) untuk kisi gardu induk/gedung besar, perluas spasi hingga sekitar 1× hingga 1,5× panjang diagonal rencana atau kedalaman lapisan kritis (misal hingga 20–30 m); (3) pertahankan titik tengah lintasan tetap sama saat memperbesar spasi a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rencana menanam batang sepanjang 6 m di area pabrik memerlukan seri spasi a = [1, 2, 3, 4, 6, 8, 12] m sehingga profil tanah di atas, tepat di sekitar, dan di bawah ujung batang terekam jelas. Latihan: susun jadwal posisi keempat pin terhadap titik tengah x = 0 untuk a = 2, 4, 6, dan 10 m.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penyelidikan tanah dangkal teknik listrik [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3], IEEE Std 81-2012 [S1], dan klasifikasi AWWA [S7]. Menjadi input langsung pada penafsiran tanah 2-lapis di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih hanya satu spasi (misal a = 3 m) lalu mengasumsikan nilai ρ sama di seluruh kedalaman hingga 20 m.</p>
  </details>

  <details>
  <summary><h3>D. Tata letak dua lintasan tegak lurus (traverses) untuk mendeteksi anisotropi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa survei resistivitas lapangan wajib dilakukan pada minimal dua arah yang saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tata letak silang (Utara–Selatan dan Timur–Barat) dan menilai konsistensi hasil antar lintasan.</p>
  <h4>Poin bahasan</h4><p>Sumber variasi lateral: pipa air terpendam, pondasi lama, urugan tanah tak merata, atau batuan miring; pola silang 90° untuk memverifikasi keseragaman lateral; perataan geometris/logaritmik untuk merangkum data.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_NS(a), ρ_EW(a): resistivitas semu pada dua lintasan saling tegak lurus (Ω·m); Δ_lat: deviasi lateral (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lapangan: (1) lakukan satu seri penuh spasi a pada sumbu A (misal Utara–Selatan); (2) putar lintasan 90° berpusat di titik tengah yang sama dan ulangi seri spasi pada sumbu B (Timur–Barat); (3) bandingkan kedua kurva: bila deviasi lebih dari 25–30%, tandai anomali lateral dan tambahkan satu lintasan alternatif di zona lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada spasi a = 6 m, lintasan NS memberi 82 Ω·m sedangkan EW memberi 34 Ω·m. Penyelidikan site plan mengungkap adanya pipa baja hydrant berdiameter 200 mm sejajar lintasan EW. Lintasan EW harus digeser menjauh dari pipa. Latihan: hitung rata-rata geometris dari data bersih [82 Ω·m, 76 Ω·m] untuk estimasi lapisan awal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validitas lateral survei site pembumian [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3], IEEE Std 81-2012 [S1], dan klasifikasi AWWA [S7]. Terkait langsung dengan identifikasi kesalahan sistematis utilitas logam di Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Membentangkan satu lintasan tunggal sejajar tepat di atas jalur kabel atau pipa drainase logam.</p>
  </details>

  <details>
  <summary><h3>E. Pengolahan data mentah Wenner menjadi grafik kurva resistivitas semu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel kerja lapangan standar untuk mengubah data R(a) menjadi kurva profil ρ_a terhadap log(a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh kolom tabel uji Wenner secara rapi dan memvisualisasikannya untuk analisis lanjutan.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib lembar kerja: spasi a (m), kedalaman b (m), b/a, R terbaca (Ω), V_n awal (V), R_C1/R_C2 (Ω), ρ_a terhitung (Ω·m); pemilihan sumbu grafik (skala linear vs semi-logaritmik).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_a(a): resistivitas semu sebagai fungsi spasi (Ω·m); R_avg: rata-rata R dari dua lintasan bersih (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengolahan: (1) verifikasi tiap baris b/a &le; 0,05 (bila lebih dari 0,05 gunakan rumus penuh); (2) hitung ρ_a untuk tiap spasi di lintasan A dan B; (3) periksa dan buang outlier akibat kontak buruk/pipa logam; (4) plot grafik ρ_a terhadap a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh dataset: a = [1, 2, 4, 8] m dengan R = [18,5; 7,8; 3,2; 1,4] Ω menghasilkan ρ_a = [116,2; 98,0; 80,4; 70,4] Ω·m — menunjukkan profil tanah yang makin konduktif di kedalaman lebih dalam (lapisan bawah lebih lembap/lempung). Latihan: hitung ρ_a untuk a = [1, 3, 6, 12] m dengan R = [9,2; 4,5; 3,1; 2,4] Ω dan simpulkan kecenderungan lapisan tanah.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan data mentah terstruktur. Pemodelan 2-lapis dan faktor lingkungan dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3], IEEE Std 81-2012 [S1], dan klasifikasi AWWA [S7]. Menghubungkan pengujian lapangan Bab 12 ke Barnes Layer dan Soil Box pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data mentah hanya dalam bentuk foto layar alat tanpa mencatat spasi a dan kedalaman tanam b.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Metode Schlumberger, Barnes Layer, dan Uji Kotak Tanah (Soil Box)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan varian susunan Schlumberger yang efisien untuk lahan luas, teknik Barnes Layer untuk menafsirkan lapisan tanah dari data Wenner, serta pengujian sampel tanah laboratorium dengan soil box.</p>

  <details>
  <summary><h3>A. Susunan Schlumberger asimetris: keunggulan efisiensi dan rumus resistivitas semu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konfigurasi jarak pin dalam (b atau 2ℓ) tetap sementara hanya pin arus luar yang dipindahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistivitas semu metode Schlumberger dan menjelaskan mengapa metode ini lebih hemat tenaga dibanding Wenner pada spasi besar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan geometri Wenner (4 pin pindah tiap pengukuran) vs Schlumberger (pin potensial tengah tetap di jarak d, hanya pin arus luar digeser ke jarak jarak L/2); syarat c &ge; 2d atau L &ge; 5·(2d) untuk penyederhanaan rumus; ketahanan terhadap noise lokal di sekitar pin potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>d (atau a_p): setengah jarak pin potensial P1–P2 (m); c (atau s): jarak P1 ke C1 atau P2 ke C2 (m); L = 2c + 2d (atau MN = a, AB = 2c+a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan notasi IEEE Std 81 (jarak P1–P2 = b_p, jarak P1–C1 = c): ρ_a = π · c · (c + b_p) · R / b_p. Bila memakai notasi jarak total AB dan MN: ρ_a = π · [(AB/2)² − (MN/2)²] · R / MN. Prosedur: tancapkan P1–P2 di tengah (misal jarak 1 m), lalu pindahkan C1 dan C2 simetris menjauh secara bertahap (misal c = 2, 4, 8, 12, 20 m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan jarak P1–P2 = b_p = 1,0 m dan jarak C1–P1 = c = 5,0 m, terukur R = 2,15 Ω. Maka ρ_a = π × 5 × (5 + 1) × 2,15 / 1 = 202,6 Ω·m. Latihan: hitung nilai ρ_a jika c diperbesar menjadi 10 m (b_p tetap 1 m) dan R terbaca 0,48 Ω.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi Schlumberger untuk data pembumian listrik [S1]. Survei VES eksplorasi air tanah dalam berada di Bidang 09.</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3] dan pemetaan korosi tanah [S7]. Menjadi alternatif efisien selain Wenner 4-pin pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jarak b_p terlalu kecil dibanding c hingga tegangan di P1–P2 jatuh di bawah resolusi alat.</p>
  </details>

  <details>
  <summary><h3>B. Metode Barnes Layer untuk mengestimasi resistivitas tiap lapisan kedalaman</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan algoritma pengurangan konduktansi antar-spasi Wenner untuk memperkirakan nilai ρ spesifik setiap lapisan tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel Barnes Layer dari hasil uji Wenner seri a dan menafsirkan lapisan mana yang paling konduktif untuk kedalaman tanam batang.</p>
  <h4>Poin bahasan</h4><p>Asumsi bahwa volume tanah hingga kedalaman a₁ paralel dengan lapisan antara a₁ dan a₂; rumus resistansi lapisan R_L = (R₁·R₂)/(R₁ − R₂); rumus resistivitas lapisan ρ_L = 2π·(a₂ − a₁)·R_L; syarat urutan bacaan R₁ lebih dari R₂.</p>
  <h4>Definisi &amp; notasi</h4><p>R_1, R_2: resistansi Wenner pada spasi berturut-turut a_1 dan a_2 (Ω); R_L: resistansi lapisan di antara kedalaman a_1 dan a_2 (Ω); ρ_L: resistivitas lapisan Barnes (Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) urutkan spasi a dari kecil ke besar beserta bacaan R(a); (2) lapisan ke-1 (0 s.d. a₁): ρ_L1 = 2π·a₁·R₁; (3) lapisan ke-k (a_{k−1} s.d. a_k): hitung R_Lk = (R_{k−1}·R_k) / (R_{k−1} − R_k), lalu ρ_Lk = 2π·(a_k − a_{k−1})·R_Lk; (4) abaikan/tandai anomali bila R_k &ge; R_{k−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data a₁ = 1 m (R₁ = 16,0 Ω) dan a₂ = 2 m (R₂ = 6,5 Ω): lapisan 0–1 m memiliki ρ_L1 = 2π(1)(16) = 100,5 Ω·m. Lapisan 1–2 m: R_L2 = (16×6,5)/(16−6,5) = 10,95 Ω, sehingga ρ_L2 = 2π(2−1)(10,95) = 68,8 Ω·m. Latihan: lanjutkan perhitungan lapisan 2–4 m jika pada a₃ = 4 m terukur R₃ = 2,8 Ω.</p>
  <h4>Batas Cakupan</h4><p>Metode aproksimasi empiris cepat ASTM G57 [S3][S7]. Untuk desain gardu tegangan ekstra tinggi tetap diperlukan pemodelan perangkat lunak 2-lapis/multi-lapis eksak.</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3] dan pemetaan korosi tanah [S7]. Mengolah lebih jauh data mentah Wenner Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Barnes ketika R₂ lebih dari R₁ (menghasilkan R_L negatif yang tidak fisik).</p>
  </details>

  <details>
  <summary><h3>C. Uji laboratorium kotak tanah (soil box) sesuai ASTM G57 / G187</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran resistivitas sampel tanah terambil menggunakan soil box 4-terminal (misal tipe Miller) di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur pengukuran soil box termasuk faktor sel (cell constant) serta pengaruh pemadatan dan kadar air.</p>
  <h4>Poin bahasan</h4><p>Konstruksi kotak non-konduktif dengan 2 pelat arus ujung (C1, C2) dan 2 pin potensial dalam (P1, P2); hubungan ρ = R · (A/L) atau faktor kotak = 1 cm sehingga Ω langsung setara Ω·cm; pengujian kurva kelembaban vs resistivitas (kondisi asli vs jenuh air suling).</p>
  <h4>Definisi &amp; notasi</h4><p>A: luas penampang dalam soil box (cm²); L_p: jarak antara kedua pin potensial (cm); K_box = A/L_p: konstanta sel kotak (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: (1) bersihkan dan keringkan soil box; (2) isi tanah lapis demi lapis sambil dipadatkan merata agar tidak ada rongga udara; (3) ratakan permukaan dan catat massa jenis serta kadar air; (4) hubungkan 4 kabel ke soil resistivity meter dan baca R; (5) hitung ρ = R · K_box; (6) bila diminta, ulangi dalam kondisi jenuh air suling untuk nilai batas minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soil box memiliki A = 12,0 cm² dan jarak pin potensial L_p = 12,0 cm (K_box = 1,0 cm). Pembacaan resistansi R = 2.450 Ω langsung menunjukkan ρ = 2.450 Ω·cm = 24,5 Ω·m. Latihan: hitung ρ (dalam Ω·m) jika soil box lain memiliki penampang 5 cm × 4 cm dan jarak pin 10 cm dengan R = 1.800 Ω.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pengujian sampel kecil di laboratorium atau area sempit yang tak bisa ditancap pin [S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3] dan pemetaan korosi tanah [S7]. Pelengkap data saat sampel inti pengeboran (soil boring) tersedia dari survei geoteknik.</p>
  <h4>Kesalahan umum</h4><p>Memakai air keran berklorin/garam tinggi saat menjenuhkan sampel sehingga resistivitas tampak jauh lebih rendah dari tanah asli.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi korosivitas tanah berdasarkan nilai resistivitas (klasifikasi AWWA)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data resistivitas tanah yang diukur dengan risiko korosi terhadap elektroda baja galvanis dan konduktor telanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan tingkat korosivitas tanah berdasarkan nilai ρ (Ω·cm / Ω·m) untuk menentukan rekomendasi material elektroda.</p>
  <h4>Poin bahasan</h4><p>Rentang klasifikasi korosivitas tanah (AWWA / literatur terkait): kurang dari 1.000 Ω·cm (sangat korosif), 1.000–3.000 Ω·cm (korosif tinggi), 3.000–5.000 Ω·cm (sedang), 5.000–10.000 Ω·cm (ringan), lebih dari 10.000 Ω·cm (rendah/minimal); pengaruh gabungan pH dan kadar air.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_cm: resistivitas tanah dalam Ω·cm (= 100 × ρ dalam Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menyusun laporan survei tanah (Bab 18): (1) konversikan hasil ρ_a/ρ_L dangkal ke Ω·cm; (2) petakan terhadap kategori korosivitas; (3) cantumkan peringatan bila ρ kurang dari 2.000–3.000 Ω·cm agar tim perancang menghindari baja galvanis tipis dan mempertimbangkan tembaga murni/clad atau proteksi tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanah pesisir di area gardu memiliki ρ = 8,5 Ω·m (850 Ω·cm). Berdasarkan klasifikasi AWWA, ini tergolong sangat korosif — konduktor baja galvanis berisiko cepat putus sehingga laporan uji merekomendasikan bahan tahan korosi. Latihan: klasifikasikan tiga lokasi dengan ρ = 15 Ω·m, 42 Ω·m, dan 180 Ω·m.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai indikator awal berbasis resistivitas [S7]. Analisis elektrokimia penuh (pH, sulfat, klorida) ditangani disiplin korosi/kimia.</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3] dan pemetaan korosi tanah [S7]. Memberi nilai tambah praktis dari data Wenner/Soil Box sebelum dianalisis musiman di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tanah beresistivitas rendah (kurang dari 10 Ω·m) hanya menguntungkan tanpa memperingatkan bahaya korosi logam elektroda.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan praktis: Wenner vs Schlumberger vs Barnes vs Soil Box</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan pemilihan metode uji resistivitas sesuai tahap proyek, ruang lahan, dan kebutuhan kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi metode uji resistivitas paling tepat untuk rumah tinggal, gardu induk, atau lokasi reklamasi berbatu.</p>
  <h4>Poin bahasan</h4><p>Evaluasi berdasarkan 4 aspek: jumlah pin yang digeser, panjang bentangan maksimum, kemampuan membedakan lapisan, dan kecocokan kondisi lahan sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>W4P: Wenner 4-Pin; SCH: Schlumberger; BL: Barnes Layer; SB: Soil Box.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pilih: (1) survei umum pembumian gedung/pabrik standar → Wenner 4-pin + interpretasi awal Barnes Layer; (2) lahan luas dengan kebutuhan kedalaman besar &amp; tim terbatas → Schlumberger; (3) pengecekan sampel tanah urug/bentonit/lahan aspal penuh → Soil Box.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek gardu induk di lahan urug pantai menggunakan Wenner 4-pin hingga a = 20 m untuk desain kisi, dilengkapi Soil Box terhadap sampel tanah urug baru untuk menguji kesesuaian material pengisi. Latihan: buat rekomendasi metode uji resistivitas untuk lokasi tiang tower di lereng berbatu sempit.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok metode pengukuran resistivitas Bab 12–13.</p>
  <h4>Keterkaitan</h4><p>Sumber: ASTM G57 [S3] dan pemetaan korosi tanah [S7]. Menjadi jembatan menuju interpretasi profil tanah berlapis dan faktor lingkungan (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengganti survei Wenner lapangan sepenuhnya hanya dengan satu sampel Soil Box dari permukaan tanah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Interpretasi Profil Tanah Berlapis dan Faktor Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan struktur tanah 2-lapis dari kurva resistivitas semu, serta dampak kelembaban musiman, suhu, dan salinitas terhadap hasil pengukuran di lapangan.</p>

  <details>
  <summary><h3>A. Pengenalan model tanah 2-lapis dan faktor refleksi (K)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter dasar model 2-lapis (ρ₁, ρ₂, kedalaman batas h) yang digunakan dalam perangkat lunak perancangan pembumian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor refleksi K dari perkiraan ρ₁ dan ρ₂ serta memprediksi arah lengkungan kurva resistivitas semu.</p>
  <h4>Poin bahasan</h4><p>Parameter tanah 2-lapis (lapisan atas ρ₁ setebal h, lapisan bawah ρ₂ semi-tak-terbatas); definisi faktor refleksi K = (ρ₂ − ρ₁)/(ρ₂ + ρ₁) dengan rentang −1 kurang dari K kurang dari +1; kurva turun (K kurang dari 0, lapisan bawah lebih konduktif) vs kurva naik (K lebih dari 0, lapisan bawah berbatu).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_1: resistivitas lapisan atas (Ω·m); ρ_2: resistivitas lapisan bawah (Ω·m); h: ketebalan lapisan atas (m); K: faktor refleksi (−1 sampai +1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembacaan cepat grafik ρ_a(a): (1) bila ρ_a menurun seiring membesarnya a, maka K kurang dari 0 (tanah dalam lebih lembap/lempung → elektroda batang dalam sangat efektif); (2) bila ρ_a meningkat tajam seiring membesarnya a, maka K lebih dari 0 (ada lapisan batu keras/pasir kering di bawah → sistem kisi horizontal/konduktor dangkal lebih efektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanah atas ρ₁ = 150 Ω·m (h = 2,5 m) di atas lempung basah ρ₂ = 30 Ω·m memiliki K = (30 − 150)/(30 + 150) = −120/180 = −0,67 (kurva turun kuat). Latihan: hitung K untuk kondisi lapisan atas lempung 40 Ω·m di atas granit 400 Ω·m dan rekomendasikan strategi penanaman elektroda.</p>
  <h4>Batas Cakupan</h4><p>Membahas interpretasi kualitatif dan parameter awal model 2-lapis [S1]. Algoritma inversi iteratif nonlinear perangkat lunak komersial tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], ICOMDEN / AWWA [S7], dan panduan musim/kelembaban [S8]. Menerjemahkan data mentah Bab 12–13 menjadi wawasan teknik untuk desain Buku 35.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika seluruh bacaan ρ_a saat kurva menunjukkan kontras 2-lapis ekstrem (misal K = +0,8).</p>
  </details>

  <details>
  <summary><h3>B. Dampak kadar air dan siklus kelembaban musiman (hujan vs kemarau)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi seberapa besar resistivitas tanah berubah akibat variasi kadar air di iklim tropis Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis risiko lonjakan nilai R_E saat musim kemarau dibandingkan hasil uji saat musim hujan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme konduksi ionik dalam pori tanah yang bergantung kadar air; kenaikan resistivitas drastis saat kelembaban turun di bawah 10–15%; laporan literatur bahwa musim kering dapat menaikkan resistansi tanah hingga 200%–300% pada tanah pasir/dangkal; pencatatan riwayat curah hujan 3–7 hari pra-uji.</p>
  <h4>Definisi &amp; notasi</h4><p>w: kadar air tanah (% berat); k_season: faktor koreksi musiman kering/basah (&ge; 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian laporan: (1) catat kondisi tanah permukaan (kering/lembap/becek) dan cuaca hari uji beserta riwayat hujan 3 hari terakhir; (2) untuk komisioning yang jatuh pada puncak musim hujan, pertimbangkan faktor koreksi lokal (atau penjadwalan uji ulang pada puncak kemarau); (3) elektroda yang menembus lapisan air tanah permanen memiliki fluktuasi jauh lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektroda dangkal 1,5 m terukur 3,9 Ω saat musim hujan. Data pemantauan menunjukkan di lokasi berpasir tersebut, k_season mencapai 1,65 saat puncak kemarau, memproyeksikan R_E musim kemarau ≈ 6,4 Ω (melampaui batas 5 Ω!). Latihan: mengapa batang sedalam 6 m jauh lebih tahan terhadap variasi musim dibanding batang 1,5 m?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis tren lingkungan Indonesia (iklim tropis basah–kering) [S8]. Topik tanah beku (permafrost) hanya dibahas singkat sebagai perbandingan literatur.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], ICOMDEN / AWWA [S7], dan panduan musim/kelembaban [S8]. Langsung terkait dengan margin desain Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tahanan tanah tepat saat hujan turun dan melaporkannya tanpa catatan cuaca.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh suhu tanah dan koreksi suhu pada laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara temperatur tanah dengan mobilitas ionik larutan elektrolit dalam pori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan estimasi koreksi suhu ketika membandingkan hasil uji sampel atau uji lapangan di kondisi suhu berbeda.</p>
  <h4>Poin bahasan</h4><p>Penurunan resistivitas saat suhu naik akibat turunnya viskositas air dan meningkatnya mobilitas ion (sekitar −2% per °C di atas titik beku); perilaku suhu di tanah tropis Indonesia (fluktuasi permukaan ~24–35 °C) dibanding suhu standar referensi 20 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>T: suhu tanah (°C); T_ref = 20 °C: suhu referensi standar; α_T: koefisien suhu resistivitas tanah (≈ 0,02 /°C di sekitar 20 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koreksi pendekatan kecil di sekitar 20 °C (di atas 0 °C): ρ(T) ≈ ρ(20) / [1 + α_T·(T − 20)]. Pada suhu tanah dangkal Indonesia 30 °C, resistivitas cenderung ~17% lebih rendah dibanding kondisi 20 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel soil box pada suhu ruang AC 20 °C menunjukkan ρ = 60 Ω·m. Jika ditanam pada suhu tanah tropis siang hari 30 °C, perkiraan ρ(30) ≈ 60 / [1 + 0,02·(30−20)] = 60 / 1,2 = 50 Ω·m. Latihan: hitung proyeksi nilai pada suhu 15 °C jika terukur 40 Ω·m pada suhu 25 °C.</p>
  <h4>Batas Cakupan</h4><p>Membahas koreksi suhu praktis di atas titik beku [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], ICOMDEN / AWWA [S7], dan panduan musim/kelembaban [S8]. Mendukung konsistensi uji soil box laboratorium (Bab 13.C).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung data laboratorium 20 °C dengan data lapangan tropis panas 35 °C tanpa mencatat suhu.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh jenis tanah, pemadatan, dan kandungan garam terlarut</h3></summary>
  <p><strong>Catatan:</strong> Meninjau spektrum resistivitas berbagai tipe tanah serta pengaruh stabilisasi dan waktu pemadatan pasca-instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan kewajaran angka resistivitas terukur terhadap deskripsi geologi lokasi.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal ρ: rawa/lempung basah (10–50 Ω·m), tanah pertanian/lempung berpasir (50–150 Ω·m), pasir kering/kerikil (200–1.000 Ω·m), batuan kapur/granit (lebih dari 1.000 Ω·m); fenomena penurunan R_grid gardu secara alami setelah 1 tahun akibat pemadatan tanah alami (IEEE Std 81).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_range: rentang kewajaran nilai resistivitas tanah (Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan kewajaran (sanity check): bandingkan ρ terhitung dari data lapangan dengan deskripsi visual tanah (misal lempung hitam vs pasir putih). Jika tanah pasir kering menghasilkan ρ = 5 Ω·m, segera curigai adanya utilitas logam, air laut terinfiltrasi, atau kesalahan faktor 2πa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proyek gardu induk yang baru selesai ditimbun tanah gembur, R_grid awal terukur 1,15 Ω. Setelah 12 bulan hujan dan pemadatan alami, uji ulang menghasilkan 0,92 Ω (−20%) sesuai catatan IEEE Std 81 bahwa stabilisasi pemadatan menurunkan resistansi. Latihan: sebutkan 3 penyebab mengapa tanah urug pasir bisa memiliki resistivitas kurang dari 15 Ω·m di kawasan pantai.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada interpretasi kewajaran data lapangan [S1][S8]. Formulasi kimia backfill (bentonit/GEM) dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], ICOMDEN / AWWA [S7], dan panduan musim/kelembaban [S8]. Memperkuat kemampuan audit kewajaran data pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai uji tahanan tanah gagal atau berhasil hanya dari satu angka tanpa mengaitkannya dengan jenis tanah setempat.</p>
  </details>

  <details>
  <summary><h3>E. Program pemantauan berkala dan deteksi tren degradasi elektroda</h3></summary>
  <p><strong>Catatan:</strong> Merancang jadwal pencatatan longitudinal untuk membedakan variasi musiman normal dari kerusakan fisik sistem pembumian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun grafik pemantauan R_E tahunan guna mendeteksi dini korosi atau klem putus sebelum terjadi gangguan.</p>
  <h4>Poin bahasan</h4><p>Kewajiban pemeriksaan berkala tahunan (minimal 1×/tahun sesuai Permenaker No. 31/2015 untuk LPS); konsistensi titik ukur, metode, spasi probe, dan bulan pengujian yang sama setiap tahun; ambang peringatan dini (kenaikan lebih dari 20–30% dibanding baseline pada musim yang sama).</p>
  <h4>Definisi &amp; notasi</h4><p>R_base: nilai baseline komisioning (Ω); ΔR_trend: persen kenaikan terhadap baseline (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis tren: (1) lakukan pengujian tahunan pada bulan yang sama (disarankan puncak musim kemarau); (2) gunakan lintasan dan jarak E–S–H yang persis sama dengan laporan awal; (3) jika R_E naik lebih dari 20% dibanding baseline pada kondisi cuaca serupa, jadwalkan inspeksi bak kontrol dan uji kontinuitas klem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai R_E menara telekomunikasi pada Agustus (kemarau) berturut-turut: tahun 1 = 2,1 Ω; tahun 2 = 2,2 Ω; tahun 3 = 2,3 Ω; tahun 4 = 3,4 Ω (+62% dari baseline). Lonjakan tajam ini memicu inspeksi galian yang mengungkap sambungan klem tembaga mulai korosi parah. Latihan: rancang formulir pencatatan tren 5 tahun untuk fasilitas rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi data berkala [S5][S8].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1], ICOMDEN / AWWA [S7], dan panduan musim/kelembaban [S8]. Menjadi jembatan menuju pelaporan Riksa Uji dan audit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil Agustus (kemarau) dengan hasil Februari (hujan) lalu langsung menyimpulkan kerusakan elektroda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengukuran Impedansi Tanah Frekuensi Tinggi dan Uji Impuls</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku elektroda pada arus transien petir, perbedaan antara resistansi daya 50 Hz dan impedansi impuls (Z_imp), serta prosedur pengukuran menggunakan impulse earth tester.</p>

  <details>
  <summary><h3>A. Mengapa resistansi 50 Hz tidak sama dengan impedansi impuls petir</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan efek induktansi diri dan kapasitansi/ionisasi tanah ketika gelombang arus petir ber-di/dt tinggi mengalir ke elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua fenomena berlawanan pada arus impuls petir: kenaikan akibat induktansi (jωL) dan penurunan akibat ionisasi tanah di arus sangat besar.</p>
  <h4>Poin bahasan</h4><p>Konduktor pembumian panjang (menara/down conductor) bertindak sebagai induktor (sekitar 1–1,5 µH/m); tegangan jatuh induktif V = L·(di/dt) pada muka gelombang curam 10/350 atau 8/20 µs; efek ionisasi tanah ketika medan listrik E melampaui kekuatan tembus tanah E_c (≈ 300–400 kV/m).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_imp = max|V(t)| / max|I(t)|: impedansi impuls tanah (Ω); di/dt: laju kenaikan arus petir (kA/µs); E_c: kuat medan ionisasi tanah (kV/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sederhana: untuk konduktor sepanjang 10 m dengan L ≈ 12 µH dan arus petir di/dt = 10 kA/µs, tegangan jatuh induktif pada konduktor saja mencapai V_L = 12×10⁻⁶ × 10×10⁹ = 120 kV! Maka pengujian 50 Hz/128 Hz tidak menangkap komponen induktif petir yang signifikan ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk konduktor vertikal sepanjang 10 m dengan L ≈ 12 µH dan laju arus petir di/dt = 10 kA/µs, tegangan jatuh induktif mencapai V_L = 12×10⁻⁶ × 10×10⁹ = 120 kV; demikian pula elektroda horizontal 25 m (counterpoise) ber-R_DC = 4 Ω mengalami Z_imp awal lebih tinggi dari 4 Ω akibat panjang efektif awal saat muka gelombang curam. Latihan: hitung tegangan jatuh induktif pada down conductor 15 m (1,2 µH/m) saat dilewati di/dt = 15 kA/µs.</p>
  <h4>Batas Cakupan</h4><p>Membahas fisika pengukuran impedansi frekuensi tinggi/impuls [S1][S3]. Perancangan LPS eksternal penuh berada di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan standar proteksi petir/impuls [S5]. Menjawab keterbatasan frekuensi rendah Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektroda sangat panjang (misal 100 m counterpoise) pasti seefektif ukuran fisiknya terhadap sambaran petir curam.</p>
  </details>

  <details>
  <summary><h3>B. Metode uji impedansi tanah dengan gelombang impuls (4/10 µs dan 10/350 µs)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja impulse earth tester yang menginjeksi pulsa arus cepat menyerupai sambaran petir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tujuan gelombang 4/10 µs, 8/20 µs, dan 10/350 µs pada instrumen uji impedansi pembumian modern.</p>
  <h4>Poin bahasan</h4><p>Konvensi notasi gelombang t₁/t₂ (waktu muka / waktu ekor setengah puncak); alat uji impuls portabel (biasanya mengukur 0,0–200 Ω pada pulsa arus rendah aman); pembacaan puncak tegangan dan puncak arus untuk menentukan Z_imp.</p>
  <h4>Definisi &amp; notasi</h4><p>t_1: waktu muka pulsa (µs); t_2: waktu ekor 50% (µs); Z_imp: impedansi impuls terukur (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur umum: (1) pastikan tidak ada personel menyentuh elektroda selama injeksi pulsa; (2) sambungkan terminal E, S, H sesuai panjang kabel standar pabrikan; (3) pilih bentuk gelombang uji (misal 4/10 µs untuk studi petir dekat atau 10/350 µs untuk evaluasi sambaran langsung); (4) catat nilai Z_imp dan bandingkan dengan R_E 128 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian menara listrik di tanah berbatu menghasilkan R_E (128 Hz) = 7,2 Ω, tetapi uji impuls 4/10 µs menunjukkan Z_imp = 11,8 Ω akibat tingginya komponen induktif panjang kabel riser dan elektroda horizontal. Latihan: jelaskan arti notasi 10/350 µs dibanding 8/20 µs pada energi pulsa yang diinjeksikan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengujian impedansi pulsa aman berarus rendah [S3]. Pengujian impuls tegangan tinggi destruktif di laboratorium tegangan tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan standar proteksi petir/impuls [S5]. Melengkapi pemahaman frekuensi uji Bab 4.B dan 11.F.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai Z_imp pada impulse tester portabel sudah mencakup efek penurunan resistansi akibat ionisasi tanah arus petir nyata (kA).</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi pada menara transmisi tanpa melepas overhead ground wire (OHGW)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pulsa impuls frekuensi tinggi mampu mengisolasi impedansi kaki menara meski kawat tanah puncak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme 'isolasi induktif' dari bentangan kawat tanah menara terhadap pulsa cepat.</p>
  <h4>Poin bahasan</h4><p>Pada frekuensi uji pulsa tinggi (~100 kHz–MHz komponen depan), impedansi lonjakan (surge impedance) kawat tanah antarmenara (≈ 300–500 Ω) sangat besar dibanding impedansi kaki menara (5–20 Ω); sehingga arus pulsa memaksa turun melalui kaki menara target sebelum sempat mencapai menara tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_0: impedansi karakteristik kawat tanah udara (Ω); v_prop: kecepatan rambat gelombang (≈ 300 m/µs); τ_travel: waktu tempuh gelombang ke menara tetangga (µs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu tempuh bolak-balik ke menara tetangga berjarak 300 m adalah τ = 2 × 300 / 300 = 2,0 µs. Selama jendela waktu awal sebelum pantulan kembali, impedansi yang terbaca terutama mencerminkan kaki menara lokal yang diuji tanpa harus memutus OHGW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menara berjarak span 450 m memiliki waktu tempuh pantulan 2 × 450 / 300 = 3,0 µs; sinyal uji ber-muka cepat dapat mengukur karakter lokal kaki menara tanpa gangguan besar menara sebelah. Latihan: hitung waktu tempuh pantulan untuk span 240 m.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pengujian pemeliharaan menara saluran udara [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan standar proteksi petir/impuls [S5]. Membandingkan alternatif selain metode selektif klem pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil uji frekuensi tinggi menara dengan nilai 50 Hz tanpa mengecek rasio induktif riser.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh induktansi kabel uji dan teknik koreksi tata letak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak besar geometri bentangan kabel S dan H saat menggunakan sinyal frekuensi tinggi/impuls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meminimalkan galat induktif kabel saat menguji impedansi frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Kopling udara antar kabel yang meningkat sebanding frekuensi (X = ωM); kewajiban meletakkan kabel S dan H membentuk sudut terpisah (misal 90°); penggunaan kabel koaksial/terpilin sesuai manual alat bila ditentukan pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>M_loop: induktansi mutual rangkaian kabel E–S–H (H); f_eq: frekuensi ekuivalen muka gelombang (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) pastikan tidak ada gulungan kabel tersisa di reel; (2) bentangkan kabel arus dan kabel tegangan terpisah jauh satu sama lain; (3) ulangi pembacaan dengan menggeser sedikit arah kabel S — bila nilai berubah drastis, koreksi geometri kabel sebelum mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel sepanjang 50 m yang berdampingan rapat memiliki kesalahan reaktansi yang dapat menggelembungkan bacaan impedansi impuls dari 6 Ω menjadi lebih dari 10 Ω. Latihan: mengapa efek kopling antar kabel pada uji impuls jauh lebih kritis dibanding pada uji 128 Hz?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat instrumen pulsa [S1][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan standar proteksi petir/impuls [S5]. Melengkapi analisis kopling kabel Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menggelar kabel S dan H sejajar menempel di tanah sepanjang bentangan saat menjalankan uji impuls.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi gabungan R_E (50/128 Hz) dan Z_imp untuk evaluasi proteksi petir</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan membandingkan data resistansi rendah dan impedansi impuls guna mengambil keputusan perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan selisih besar antara Z_imp dan R_E untuk menentukan apakah perbaikan harus menyasar tanah atau panjang konduktor.</p>
  <h4>Poin bahasan</h4><p>Bila Z_imp ≈ R_E: sistem bersifat resistif baik (konduktor pendek, sambungan erat). Bila Z_imp ≫ R_E: ada kontribusi induktif tinggi (down conductor panjang/berbelok tajam atau counterpoise terlalu panjang tanpa elektroda vertikal). Bila keduanya tinggi: resistivitas tanah atau jumlah batang kurang.</p>
  <h4>Definisi &amp; notasi</h4><p>r_Z_R = Z_imp / R_E: rasio impedansi impuls terhadap resistansi frekuensi rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan diagnostik: (1) ukur keduanya pada titik uji yang sama; (2) jika r_Z_R &le; 1,3, profil pembumian baik; (3) jika r_Z_R lebih dari 1,5–2,0, evaluasi jalur riser (kurangi tekukan tajam, perpendek kabel, tambahkan elektroda batang vertikal dekat titik sambung).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fasilitas telekomunikasi memiliki R_E (128 Hz) = 2,1 Ω namun Z_imp (4/10 µs) = 4,8 Ω (rasio 2,29). Pemeriksaan menunjukkan kabel grounding berbelok tajam sepanjang 18 m sebelum mencapai bak kontrol. Latihan: rekomendasikan langkah perbaikan jika R_E = 12 Ω dan Z_imp = 13 Ω.</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis impedansi transien Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan standar proteksi petir/impuls [S5]. Melengkapi laporan verifikasi sistem proteksi petir pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan angka R_E = 2 Ω tanpa memperhatikan panjang dan induktansi kabel riser petir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengukuran Tegangan Sentuh, Tegangan Langkah, dan Staged Fault Test</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur lapangan IEEE Std 81 untuk memverifikasi keamanan potensial permukaan bumi (step &amp; touch voltage), GPR, serta pengujian gangguan buatan berarus tinggi (staged fault test).</p>

  <details>
  <summary><h3>A. Prinsip pengukuran potensial permukaan bumi dengan arus injeksi rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode menskalakan tegangan sentuh dan langkah terukur dari arus uji kecil ke arus gangguan tanah maksimum aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung proyeksi tegangan sentuh dan langkah saat gangguan penuh berdasarkan hasil pengukuran injeksi arus uji rendah.</p>
  <h4>Poin bahasan</h4><p>Pengukuran rasio V/I pada permukaan tanah menggunakan sumber arus uji terisolasi (misal 1–50 A AC) yang dialirkan antara kisi gardu dan elektroda bantu jauh; penskalaan linear ke arus gangguan tanah desain I_g aktual (faktor skala SF = I_g / I_test).</p>
  <h4>Definisi &amp; notasi</h4><p>I_test: arus uji injeksi lapangan (A); I_g: arus gangguan ke tanah desain yang mengalir lewat kisi (A); V_m,touch: tegangan sentuh terukur (V); V_touch,proj: proyeksi tegangan sentuh saat gangguan penuh (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus penskalaan: V_touch,proj = V_m,touch × (I_g / I_test) dan V_step,proj = V_m,step × (I_g / I_test). Langkah: (1) pastikan injeksi memakai frekuensi geser (di luar 50 Hz) atau metode polaritas balik agar bebas noise 50 Hz; (2) ukur V_m pada titik kritis (sudut kisi, pagar, pintu panel, area pejalan kaki).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan I_test = 10 A, terukur tegangan sentuh pada sudut pagar gardu V_m,touch = 0,85 V. Jika arus gangguan maksimum kisi adalah I_g = 4.000 A, maka V_touch,proj = 0,85 × (4.000/10) = 340 V. Latihan: hitung proyeksi V_step jika V_m,step = 0,42 V saat I_test = 20 A dan I_g = 3.500 A.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prosedur pengujian IEEE Std 81 [S1]. Perhitungan ambang batas tegangan yang diizinkan (50 kg/70 kg) mengacu IEEE Std 80 / Buku 34–35.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan persyaratan K3 ketenagalistrikan [S5]. Menghubungkan teori GPR Bab 3.A dengan verifikasi keselamatan nyata gardu induk.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan sentuh dengan voltmeter tanpa menginjeksi arus dan mengira angka 0 V berarti gardu aman saat gangguan.</p>
  </details>

  <details>
  <summary><h3>B. Simulasi beban kaki (pelat 200 cm²) dan resistansi tubuh manusia (1.000 Ω)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konfigurasi fisik elektroda kaki standar dan resistor shunt 1.000 Ω saat mengukur tegangan sentuh/langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merakit alat uji permukaan tanah sesuai dimensi standar kaki manusia dan membedakan pembacaan terbuka vs berbeban.</p>
  <h4>Poin bahasan</h4><p>Elektroda uji kaki (pelat logam luas 200 cm² ditekan beban &ge; 250 N / 25 kg per kaki untuk meniru tekanan berdiri); jarak 1 m antar pelat untuk tegangan langkah; jarak horizontal 1 m dari struktur vertikal setinggi jangkauan tangan (1,0–1,8 m) untuk tegangan sentuh; resistor paralel 1.000 Ω (mewakili resistansi tubuh manusia R_B).</p>
  <h4>Definisi &amp; notasi</h4><p>A_plate: luas pelat uji kaki (200 cm²); F_load: beban tekan minimum (&ge; 250 N); R_B = 1.000 Ω: resistor simulasi tubuh manusia; s_step = 1,0 m: jarak langkah standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mengapa memakai resistor 1.000 Ω: voltmeter berimpedansi tinggi (10 MΩ) membaca tegangan sirkit terbuka (tanpa efek resistansi permukaan tanah/krikil), sedangkan pemasangan shunt 1.000 Ω mensimulasikan pembagian tegangan nyata saat tubuh manusia berdiri di atas lapisan batu split isolasi (R_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan sentuh tanpa beban terbaca 620 V di atas hamparan batu krikil kering (resistansi kontak kaki 3.000 Ω). Dengan shunt 1.000 Ω, tegangan nyata melintasi tubuh manusia turun menjadi 620 × [1.000 / (1.000 + 3.000)] = 155 V. Latihan: mengapa pelat kaki wajib ditekan beban minimal 25 kg?</p>
  <h4>Batas Cakupan</h4><p>Mengacu konfigurasi uji lapangan IEEE Std 81 [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan persyaratan K3 ketenagalistrikan [S5]. Melanjutkan prinsip penskalaan subbab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Menancapkan paku tipis ke tanah krikil saat mengukur tegangan langkah sehingga melewati efek isolasi lapisan permukaan.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran Ground Potential Rise (GPR) langsung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran selisih potensial total antara kisi pembumian gardu terhadap elektroda referensi tanah jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata jalur kabel arus balik jauh dan referensi tegangan jauh secara terpisah untuk mendapatkan GPR yang akurat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan arah kabel injeksi arus (remote return) dan kabel sensor potensial (remote earth reference) dengan sudut &ge; 90° untuk menghindari kopling mutual; pengukuran tegangan V_GPR saat I_test disuntikkan; penghitungan R_grid = V_GPR / I_test.</p>
  <h4>Definisi &amp; notasi</h4><p>V_GPR: tegangan kenaikan potensial kisi terhadap tanah jauh (V); θ_sep: sudut pemisahan jalur arus dan tegangan (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lapangan: (1) pastikan kabel potensial S ditempatkan di tanah jauh pada arah tegak lurus terhadap jalur injeksi arus; (2) ukur V_GPR dengan voltmeter selektif frekuensi; (3) verifikasi dengan memindah probe potensial lebih jauh 20–50 m dan pastikan V_GPR stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat uji injeksi 15 A pada sudut pemisahan 90°, V_GPR stabil di 4,20 V (bergeser hanya 0,04 V saat probe dijauhkan 30 m). Maka R_grid = 4,20 / 15 = 0,28 Ω. Pada arus gangguan desain I_g = 6.000 A, GPR puncak = 1.680 V. Latihan: mengapa mengukur GPR ke pagar luar yang terhubung ke kisi akan memberi hasil 0 V?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengukuran GPR tegangan rendah/menengah aman [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan persyaratan K3 ketenagalistrikan [S5]. Menjadi landasan sebelum pengujian gangguan berarus tinggi (subbab 16.D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanah tepat di sebelah pagar logam gardu sebagai titik referensi tanah jauh GPR.</p>
  </details>

  <details>
  <summary><h3>D. Staged fault test arus tinggi dengan CT, VT, dan perekam gangguan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konsep pengujian gangguan terencana (staged fault) ketika hasil uji arus rendah perlu dikonfirmasi secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perangkat pengukuran, rangkaian atenuasi, dan persyaratan keselamatan pada uji gangguan terencana.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan trafo arus (CT), trafo tegangan (VT/pembagi tegangan), dan kanal cadangan fault recorder (DFR) untuk merekam tegangan dan arus gangguan; pemilihan tegangan penuh atau tegangan reduksi; syarat impedansi masukan perekam jauh lebih tinggi dari resistansi sumber; kalibrasi saluran PT/pembagi tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>CT: Current Transformer; VT/PT: Voltage/Potential Transformer; DFR: Digital Fault Recorder; k_CT, k_VT: rasio transformasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan umum (dikoordinasikan ketat oleh utilitas): (1) estimasi dulu tegangan puncak dengan uji FoP arus rendah; (2) siapkan rangkaian atenuasi CT/VT terkalibrasi; (3) atur pemicu (trigger) perekam DFR; (4) lakukan eksekusi gangguan singkat aman (kurang dari beberapa siklus hingga 0,2–0,5 detik); (5) analisis bentuk gelombang arus dan tegangan terrekam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hasil FoP memperkirakan R_grid = 0,35 Ω pada gangguan 5.000 A, estimasi V_GPR = 1.750 V. Maka dipilih rasio VT/divider yang mampu membaca minimal 3.000 V puncak secara linear tanpa saturasi. Latihan: sebutkan 2 keunggulan staged fault test dibanding metode arus rendah, dan 2 risikonya.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai gambaran prinsip tingkat lanjut IEEE Std 81 [S1]. Eksekusi staged fault tegangan tinggi berada di bawah kewenangan penuh operator jaringan PLN.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan persyaratan K3 ketenagalistrikan [S5]. Menghubungkan pengujian arus rendah ke verifikasi penuh gardu induk besar.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan osiloskop standar langsung ke kabel probe jauh tanpa pembagi tegangan/isolasi galvani saat staged fault.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi keselamatan pagar, pipa, dan potensi transfer keluar batas gardu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan titik-titik pemeriksaan wajib di sekeliling perimeter gardu untuk memastikan tidak ada tegangan sentuh berbahaya keluar pagar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar titik uji perimeter gardu (pagar terikat vs terisolasi, pintu gerbang, pipa logam, kabel komunikasi).</p>
  <h4>Poin bahasan</h4><p>Perbedaan bahaya tegangan transfer pada pagar kawat terhubung kisi vs pagar terpisah; pengujian beda potensial antara pagar, tiang lampu luar, dan tanah luar berjarak 1 m; rekomendasi pemisah isolasi (isolation joint) bila terdapat pipa logam atau kabel kontrol keluar gardu.</p>
  <h4>Definisi &amp; notasi</h4><p>V_fence: tegangan sentuh pagar perimeter (V); V_trans: tegangan transfer pada konduktor eksternal keluar gardu (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inspeksi perimeter: (1) lakukan pemindaian di setiap sudut pagar, pintu masuk, dan setiap titik utilitas keluar pagar; (2) ukur tegangan antara logam dan pelat kaki 1 m di sisi luar pagar; (3) tandai titik tertinggi untuk pemasangan lapisan batu split tambahan atau perbaikan ikatan kisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran menunjukkan tegangan sentuh pada pintu gerbang baja 1,4× lebih tinggi daripada sisi pagar lain karena engsel tidak memiliki kabel jumper fleksibel ke kisi. Pemasangan jumper fleksibel menyamakan potensial secara instan. Latihan: sebutkan 3 utilitas eksternal yang berisiko membawa tegangan transfer berbahaya keluar batas gardu.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok pengujian potensial permukaan tanah Bab 16 [S1].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEEE Std 81-2012 [S1] dan persyaratan K3 ketenagalistrikan [S5]. Menyediakan data keselamatan esensial untuk laporan riksa uji gardu pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur bagian dalam pagar gardu dan mengabaikan titik sentuh masyarakat di luar pagar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kalibrasi, Ketidakpastian Pengukuran (GUM), dan Sumber Kesalahan Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan mutu metrologis setiap data uji melalui ketertelusuran kalibrasi SNI ISO/IEC 17025:2017, anggaran ketidakpastian GUM, verifikasi klem, dan daftar mitigasi kesalahan lapangan.</p>

  <details>
  <summary><h3>A. Kalibrasi tertelusur SNI ISO/IEC 17025:2017 dan interval kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban kalibrasi berkala earth resistance tester pada laboratorium terakreditasi KAN untuk keperluan SLO dan K3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keabsahan sertifikat kalibrasi alat (tanggal, rentang terkalibrasi, nilai koreksi, ketidakpastian) sebelum turun ke lapangan.</p>
  <h4>Poin bahasan</h4><p>Ketertelusuran ke standar nasional/SI melalui laboratorium SNI ISO/IEC 17025:2017; periode kalibrasi lazim 12 bulan (atau lebih pendek bila jatuh/terkena transien); pembacaan tabel koreksi (offset/error) dan keputusan lulus pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>C_cal: nilai koreksi kalibrasi (Ω); U_cal: ketidakpastian diperluas dari sertifikat kalibrasi (Ω); k: faktor cakupan (umumnya k = 2, tingkat kepercayaan ~95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi sertifikat sebelum uji: (1) pastikan nomor seri sertifikat sama dengan badan alat; (2) periksa masa berlaku kalibrasi masih aktif; (3) pastikan rentang ukur yang dipakai di lapangan (misal 0–20 Ω) ikut terkalibrasi; (4) cek apakah koreksi + U_cal masih memenuhi batas kebutuhan proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sertifikat kalibrasi pada titik 5,00 Ω melaporkan pembacaan alat 5,18 Ω (koreksi −0,18 Ω) dengan U_cal = ±0,06 Ω. Bila alat membaca 4,90 Ω di lapangan, estimasi terkoreksi adalah 4,72 ± 0,06 Ω. Latihan: mengapa alat yang terjatuh keras di lapangan wajib dicek ulang meskipun sertifikat kalibrasinya masih berlaku 8 bulan lagi?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemanfaatan sertifikat kalibrasi untuk alat ukur pembumian [S3]. Manajemen mutu laboratorium penuh dibahas pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Melengkapi pemahaman spesifikasi akurasi Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Membawa alat yang sudah kedaluwarsa kalibrasi 3 tahun untuk keperluan sertifikasi resmi SLO/Riksa Uji.</p>
  </details>

  <details>
  <summary><h3>B. Anggaran ketidakpastian pengukuran (GUM) untuk uji resistansi tanah</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penyusunan ketidakpastian baku gabungan (u_c) dan diperluas (U) sesuai panduan GUM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung anggaran ketidakpastian sederhana untuk bacaan resistansi tanah sehingga mampu membuat keputusan lulus/gagal berbasis guard-band.</p>
  <h4>Poin bahasan</h4><p>Sumber ketidakpastian Tipe A (simpangan baku pengulangan n bacaan: u_A = s/√n) dan Tipe B (akurasi/resolusi alat, kalibrasi, resistansi probe bantu, variasi posisi S); kombinasi u_c = √(u_A² + Σu_Bi²); ketidakpastian diperluas U = k · u_c (k = 2 untuk ~95%).</p>
  <h4>Definisi &amp; notasi</h4><p>u_A: ketidakpastian Tipe A (Ω); u_B: ketidakpastian Tipe B (Ω); u_c: ketidakpastian baku gabungan (Ω); U: ketidakpastian diperluas (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung ringkas: (1) ambil n = 3–5 bacaan berulang dan hitung rata-rata serta u_A = s/√n; (2) ubah batas toleransi katalog ±a menjadi u_B1 = a/√3 (distribusi seragam); (3) masukkan u_cal/2 sebagai u_B2 dan resolusi d/(2√3) sebagai u_B3; (4) gabungkan u_c dan kalikan k = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 bacaan ulang [4,42; 4,48; 4,54] Ω memiliki rata-rata 4,48 Ω, s = 0,06 Ω → u_A = 0,035 Ω. Akurasi alat ±0,10 Ω → u_B1 = 0,058 Ω. Sertifikat U_cal = 0,06 Ω → u_B2 = 0,030 Ω. Resolusi 0,01 Ω → u_B3 = 0,003 Ω. Maka u_c = √(0,035²+0,058²+0,030²+0,003²) = 0,074 Ω → U = 2 × 0,074 = ±0,15 Ω. Hasil akhir dilaporkan: 4,48 ± 0,15 Ω (masih aman di bawah 5,00 Ω!). Latihan: jika rata-rata 4,92 ± 0,15 Ω terhadap batas 5,00 Ω, jelaskan mengapa status menjadi 'meragukan/indeterminate' (zona guard-band).</p>
  <h4>Batas Cakupan</h4><p>Menyajikan penerapan praktis GUM untuk lapangan [S3]. Derivasi statistik lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Meningkatkan mutu pelaporan dibandingkan hanya menulis 1 angka tanpa batas keraguan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka 4,99 Ω sebagai 'LULUS' tegas padahal ketidakpastian alat mencapai ±0,20 Ω.</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi lapangan cepat (field check) dengan resistor/loop kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengujian fungsional harian menggunakan resistor standar atau calibration loop sebelum memulai pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dini penurunan performa alat atau kabel uji yang mulai putus di lokasi proyek.</p>
  <h4>Poin bahasan</h4><p>Penggunaan check-loop resistansi tetap (misal 1 Ω, 5 Ω, 10 Ω, 25 Ω) untuk clamp-on tester; penggunaan resistor presisi berdaya rendah (misal 10 Ω ±0,5%) untuk verifikasi cepat 3/4-kutub dan kontinuitas kabel; pencatatan log verifikasi pra-uji.</p>
  <h4>Definisi &amp; notasi</h4><p>R_std: nilai acuan loop/resistor verifikasi (Ω); δ_check: selisih bacaan alat terhadap nilai acuan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pra-shift: (1) sambungkan alat ke resistor acuan (atau jepitkan rahang klem pada loop acuan 1 Ω / 10 Ω); (2) pastikan selisih bacaan masih di dalam batas akurasi alat; (3) bila melenceng lebih dari 2× batas spesifikasi, hentikan penggunaan dan tandai alat 'Out of Service'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: clamp-on diuji pada loop kalibrasi 10,0 Ω dan terbaca 10,2 Ω (+2%, normal). Pada alat lain terbaca 13,8 Ω (+38%, gagal) akibat rahang ferit retak saat pengiriman. Latihan: mengapa pengecekan lapangan ini tetap penting meski alat baru saja dikalibrasi 2 bulan lalu?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi fungsional antara dua jadwal kalibrasi formal.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Mendukung kesiapan instrumen Bab 4 dan klem Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengukur proyek penting tanpa pengecekan fungsional cepat pada pagi hari.</p>
  </details>

  <details>
  <summary><h3>D. Katalog sumber kesalahan sistematis lapangan dan cara mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tujuh penyebab paling umum hasil pengukuran pembumian melenceng jauh dari realitas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dan menghilangkan setiap sumber bias lapangan utama sebelum merilis laporan uji.</p>
  <h4>Poin bahasan</h4><p>Daftar 7 jebakan lapangan: (1) jalur utilitas logam bawah tanah sejajar lintasan; (2) tumpang tindih area resistansi E–S–H; (3) arus liar/harmonisa 50 Hz; (4) kopling induktif kabel gulung panjang; (5) kontak jepit terkorosi/oksida; (6) tanah disiram garam/air tepat sebelum uji E; (7) ikatan paralel tak terlepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias: penyimpangan sistematis satu arah terhadap nilai sebenarnya (Ω atau %).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist mitigasi: (1) periksa denah utilitas (pipa/kabel) dan putar lintasan 90° bila ada cekungan kurva; (2) buktikan plateau ±6 m; (3) skrining V_n sebelum uji; (4) uraikan gulungan dan pisahkan kabel H/S; (5) sikat/amplas titik jepit; (6) catat hujan/kelembaban; (7) cek kontinuitas test link terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengujian pabrik minuman, nilai R_E tiba-tiba terbaca 0,7 Ω dari desain 4 Ω. Pemeriksaan mengungkap kabel uji S direntangkan tepat 20 cm di atas pipa air baja stainless bawah tanah menuju sumur produksi. Setelah lintasan digeser 45° ke lapangan rumput, bacaan kembali normal ke 3,8 Ω. Latihan: pasangkan masing-masing dari 7 kesalahan di atas dengan 1 gejala utama yang tampak di layar/grafik.</p>
  <h4>Batas Cakupan</h4><p>Merangkum seluruh sumber galat dari Bab 3–16 [S1][S2][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Menjadi daftar periksa akhir sebelum masuk ke studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengulang pengujian di lokasi yang sama tanpa memindahkan arah lintasan ketika hasil tampak janggal.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi pengulangan (repeatability) dan reproduksibilitas (reproducibility)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan variasi akibat alat/operator yang sama dengan variasi ketika operator atau lintasan berbeda melakukan pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan uji konsistensi silang sederhana untuk meningkatkan kepercayaan laporan audit independen.</p>
  <h4>Poin bahasan</h4><p>Uji repeatability (3× bacaan berturut-turut tanpa mengubah susunan); uji reproducibility (perbandingan dua operator/dua arah lintasan atau dua metode berbeda, misal FoP vs selektif).</p>
  <h4>Definisi &amp; notasi</h4><p>s_r: simpangan baku pengulangan (Ω); R_M1, R_M2: hasil dari dua metode atau dua lintasan berbeda (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selisih antara dua arah lintasan atau antara dua metode (misal FoP vs selektif) &le; 10%, data memiliki reproduksibilitas baik. Bila lebih dari 15–20%, wajib lakukan investigasi akar masalah sebelum mengeluarkan kesimpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian di sebuah menara dengan metode FoP memberi 3,65 Ω, sedangkan verifikasi silang dengan metode selektif memberi 3,82 Ω (selisih +4,7%, reproduksibilitas tinggi). Latihan: jelaskan mengapa perbedaan 4,7% dapat diterima sedangkan perbedaan 35% harus ditolak.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendali mutu data lapangan tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Menyiapkan standar verifikasi silang untuk studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 3 kali menekan tombol START tanpa menggeser probe sebagai bukti bahwa posisi probe sudah benar.</p>
  </details>

  <details>
  <summary><h3>F. Pengelolaan arsip digital dan ketertelusuran bukti foto pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar dokumentasi visual lapangan agar laporan tahan terhadap audit inspektur SLO maupun auditor K3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun paket bukti visual minimum untuk setiap titik uji pembumian.</p>
  <h4>Poin bahasan</h4><p>Foto wajib: tampilan layar alat (angka + satuan + mode), posisi test link terbuka/tertutup, posisi fisik probe S &amp; H beserta pembacaan meteran jarak, kondisi cuaca/tanah, dan label stiker kalibrasi alat.</p>
  <h4>Definisi &amp; notasi</h4><p>EXIF/GPS: metadata lokasi dan waktu pada foto digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan bukti audit: setiap titik ukur diberi ID unik (misal E-PANEL-01, E-LPS-02). Pastikan foto tidak kabur, bebas pantulan matahari di layar LCD, dan mencantumkan tanggal pengujian otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penolakan laporan audit SLO sering terjadi karena hanya melampirkan tabel angka Excel tanpa foto layar alat dan foto pita ukur jarak E–S–H. Menambahkan 4 foto terstruktur per titik uji mempercepat verifikasi inspektur. Latihan: buat daftar 6 foto wajib untuk dokumentasi pengujian 1 elektroda LPS.</p>
  <h4>Batas Cakupan</h4><p>Menutup kerangka mutu dan dokumentasi teknis Bab 17.</p>
  <h4>Keterkaitan</h4><p>Sumber: IEC 61557-5:2019 [S3], SNI ISO/IEC 17025, dan kerangka ketidakpastian GUM [S1][S8]. Berintegrasi langsung dengan template berita acara Bab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan foto angka di layar tanpa terlihat kabel apa yang sedang dihubungkan atau di mana posisi probe.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Dokumentasi, Pelaporan Riksa Uji, dan Studi Kasus Lapangan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh materi buku menjadi template berita acara pengujian resmi, matriks keputusan pemilihan metode, tiga studi kasus lapangan lengkap, dan panduan audit kepatuhan SLO/Permenaker.</p>

  <details>
  <summary><h3>A. Struktur wajib laporan / berita acara pengukuran resistansi tanah</h3></summary>
  <p><strong>Catatan:</strong> Merancang dokumen laporan resmi yang lengkap, tertelusur, dan langsung diterima oleh inspektur SLO maupun pengawas K3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun satu berita acara pengujian pembumian lengkap yang mencakup seluruh parameter teknis dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Komponen wajib laporan: (1) identitas fasilitas &amp; tanggal; (2) tujuan &amp; standar acuan (PUIL 2020/Permenaker/IEEE 81); (3) data alat uji, nomor seri, dan masa berlaku kalibrasi; (4) sketsa denah lintasan E–S–H terhadap bangunan/utilitas; (5) kondisi cuaca, suhu, &amp; kelembaban tanah; (6) tabel data mentah &amp; grafik plateau/Wenner; (7) ketidakpastian U &amp; kesimpulan lulus/gagal; (8) tanda tangan penguji &amp; saksi.</p>
  <h4>Definisi &amp; notasi</h4><p>BA: Berita Acara Pengujian; ID-E: kode identifikasi unik elektroda uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahasa faktual: bedakan secara jelas 'Nilai Terukur', 'Ketidakpastian Diperluas (U)', 'Ambang Regulasi', dan 'Status Akhir (LULUS / GAGAL / PERLU TINDAK LANJUT)'. Lampirkan foto bukti (Bab 17.F) dan salinan sertifikat kalibrasi terbaru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ringkasan eksekutif laporan, tulis: 'E-LPS-01 | Metode: FoP 3-kutub (D=50 m, S=31 m, verifikasi ±6 m deviasi 3,2%) | Hasil: 3,42 ± 0,14 Ω | Batas Permenaker 31/2015: &le; 5,0 Ω | Status: LULUS'. Latihan: audit contoh laporan singkat yang tidak memuat jarak D dan masa kalibrasi alat, lalu daftar kekurangannya.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan struktur dokumen teknis pelaporan uji [S4][S5]. Form administratif perizinan SLO dibahas penuh di Buku 32.</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Menyintesiskan seluruh persyaratan data dari Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Membuat laporan hanya berupa satu kalimat 'Nilai grounding bagus: 3 Ohm' tanpa denah, jarak probe, atau data kalibrasi.</p>
  </details>

  <details>
  <summary><h3>B. Matriks keputusan pemilihan metode pengukuran lapangan terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh metode dari Bab 5 sampai Bab 16 dalam satu panduan keputusan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode paling sah dan efisien dalam hitungan menit berdasarkan kondisi situs nyata.</p>
  <h4>Poin bahasan</h4><p>Pemetaan kondisi (elektroda terisolasi baru vs paralel lama; ruang luas vs sempit/aspal; target &ge; 1 Ω vs kurang dari 0,5 Ω; daya 50 Hz vs petir impuls) ke metode: 2-kutub, 3-kutub FoP, 4-kutub Kelvin, Slope/Tagg, Intersecting Curves, Selektif (3P+klem), Dual-Clamp, Wenner/Schlumberger, Impuls, dan Staged Fault.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks Keputusan: panduan pemetaan kondisi situs → metode utama → metode cadangan/verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas: (1) komisioning baru wajib metode berbasis probe tanah (FoP/4-kutub/Slope); (2) bila tak boleh memutus sistem terpasang multi-grounded → pilih Selektif terlebih dahulu (lebih akurat daripada Dual-Clamp); (3) bila tanah penuh beton/aspal dan jaringan multi-grounded → Dual-Clamp untuk pemeliharaan rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian gardu induk baru 150 kV (kisi luas, target kurang dari 0,5 Ω, lahan terbatas) memakai kombinasi Wenner (desain) + 4-kutub Slope Method (verifikasi R_grid) + uji tegangan langkah/sentuh (Bab 16). Latihan: tentukan metode utama dan verifikasi untuk 4 kasus: (a) rumah tinggal baru, (b) ruko aspal padat, (c) menara transmisi berenergi, (d) pabrik kimia eksisting.</p>
  <h4>Batas Cakupan</h4><p>Merangkum seluruh cakupan metode dalam buku [S1][S2][S3].</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Menjadi referensi cepat harian teknisi sebelum terjun ke 3 studi kasus berikut.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu metode favorit (misal selalu dual-clamp) untuk semua jenis proyek tanpa memeriksa kecocokan kondisinya.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 1: Verifikasi gedung komersial perkotaan lahan terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pengambilan keputusan dan perhitungan pada gedung kantor 8 lantai dengan halaman parkir beraspal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan kendala minimnya lahan tanah terbuka dengan kombinasi metode selektif, uji kontinuitas, dan pemeriksaan bak kontrol.</p>
  <h4>Poin bahasan</h4><p>Profil situs: gedung 8 lantai di pusat kota, 3 bak kontrol elektroda terhubung ring, batas tanah terbuka hanya jalur taman 18 m di sisi samping; data uji awal clamp-on pada 1 riser (3,1 Ω), verifikasi kontinuitas ikatan (0,06 Ω), dan uji selektif 3P+klem di jalur taman (2,75 Ω pada D=18 m, verifikasi ±1,8 m).</p>
  <h4>Definisi &amp; notasi</h4><p>E-COM-01..03: kode tiga bak kontrol gedung; R_ring: resistansi gabungan sistem ring gedung (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian kasus: (1) pastikan tidak ada loop logam pendek yang memalsukan bacaan clamp-on; (2) periksa arus bocor RMS (kurang dari 0,3 A, aman); (3) lakukan verifikasi silang selektif di jalur taman; (4) catat batas keterbatasan jarak 18 m dan rekomendasikan titik ukur permanen pada area taman terdekat untuk inspeksi tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil evaluasi: ketiga bak kontrol menunjukkan nilai selektif [2,75; 2,92; 3,18] Ω dan nilai clamp-on gabungan 3,10 Ω (konsisten!). Seluruhnya berada di bawah batas 5,0 Ω Permenaker/PUIL meski dengan catatan ruang probe terbatas. Latihan: bila bacaan clamp-on tiba-tiba 0,08 Ω sementara selektif 2,9 Ω, apa kesimpulan diagnosis Anda?</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan integrasi nyata Bab 3, 5, 10, 11, dan 17.</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Berfokus pada skenario urban komersial.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemukulan probe menembus pipa utilitas bawah tanah di halaman aspal tanpa peta jalur utilitas.</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 2: Komisioning gardu distribusi/pabrik besar (Wenner + 4-Kutub Slope)</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan alur penuh mulai dari survei resistivitas tanah, verifikasi R_grid target kurang dari 1 Ω, hingga uji sentuh/langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi pengolahan data survei Wenner dua lintasan, Tagg Slope Method pada C = 110 m, dan penskalaan tegangan sentuh.</p>
  <h4>Poin bahasan</h4><p>Profil situs: pabrik manufaktur baru dengan gardu kisi 20 m × 15 m (D_L = 25 m, syarat FoP penuh 125 m, lahan lurus tersedia 110 m); hasil Wenner a = [1, 2, 4, 8, 12] m dua lintasan; uji 4-kutub Slope Method C = 110 m (P₁=22 m, P₂=44 m, P₃=66 m) → R₁=0,68 Ω, R₂=0,81 Ω, R₃=0,90 Ω.</p>
  <h4>Definisi &amp; notasi</h4><p>μ: koefisien kemiringan Tagg; P_T: titik pembacaan final (m); V_touch,proj: proyeksi tegangan sentuh penuh (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengolahan: (1) hitung rasio kemiringan Tagg μ = (R₃ − R₂)/(R₂ − R₁), (2) interpolasi rasio P_T/C dari tabel Tagg dan tentukan titik probe P_T, (3) ukur nilai akhir R_grid di P_T beserta ketidakpastian diperluas U, dan (4) lakukan penskalaan tegangan sentuh V_touch,proj = V_m,touch × (I_g / I_test).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data R₁ = 0,68 Ω, R₂ = 0,81 Ω, R₃ = 0,90 Ω pada C = 110 m diperoleh μ = (0,90 − 0,81)/(0,81 − 0,68) = 0,09/0,13 = 0,692; interpolasi tabel Tagg (μ = 0,50 → 0,629; μ = 0,75 → 0,589) menghasilkan P_T/C ≈ 0,598 sehingga P_T = 65,8 m. Pengukuran akhir di 65,8 m memberi R_grid = 0,89 Ω (U = ±0,04 Ω, lulus target kurang dari 1,0 Ω). Uji injeksi 15 A di sudut pagar memberi V_m,touch = 0,32 V sehingga untuk I_g = 2.500 A diperoleh V_touch,proj = 53,3 V. Latihan: hitung nilai μ dan P_T jika pembacaan di lokasi lain pada C = 100 m adalah R₁ = 0,52 Ω, R₂ = 0,70 Ω, R₃ = 0,84 Ω.</p>
  <h4>Batas Cakupan</h4><p>Menyatukan materi Bab 7, 9, 12, 14, 16, dan 17.</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Menunjukkan contoh lengkap pengolahan kuantitatif untuk laporan komisioning industri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 3-kutub biasa tanpa ES pada target 0,89 Ω sehingga resistansi kabel uji 0,35 Ω membuat gardu gagal palsu.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus 3: Pemeliharaan jaringan tiang distribusi TM (Dual-Clamp + Selektif)</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan inspeksi massal tiang pembumian jaringan distribusi tanpa memadamkan listrik serta audit sampel dengan metode selektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur inspeksi cepat ratusan tiang menggunakan dual-clamp sekaligus menentukan kapan harus diverifikasi dengan metode selektif.</p>
  <h4>Poin bahasan</h4><p>Profil situs: jalur distribusi 20 kV sepanjang 12 km dengan 60 titik pembumian netral/arrester terhubung multi-grounded; skrining awal arus bocor &amp; dual-clamp pada seluruh tiang; kriteria tindak lanjut untuk tiang dengan bacaan lebih dari 5 Ω atau OL.</p>
  <h4>Definisi &amp; notasi</h4><p>R_pole: resistansi pembumian tiang (Ω); R_par_line: resistansi paralel sisa jaringan tiang (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur efisiensi tim: (1) lakukan skrining dual-clamp di seluruh 60 tiang tanpa pemadaman (termasuk cek I_leak); (2) tandai tiang normal (&le; 4,0 Ω) vs anomali (lebih dari 5,0 Ω atau OL); (3) pilih sampel 10% tiang normal + 100% tiang anomali untuk verifikasi ulang menggunakan metode selektif 3P+klem guna mengonfirmasi kerusakan klem vs tanah kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil: dari 60 tiang, 54 tiang terbaca 1,8–4,2 Ω; 4 tiang terbaca 7,5–14,2 Ω (terbukti tanah berpasir kering saat uji selektif); 2 tiang terbaca 'OL' (setelah dicek fisik, kabel konduktor pembumian putus akibat gesekan/pencurian). Latihan: hitung perkiraan batas atas R_par_line bila rata-rata 54 tiang normal adalah 3,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Menggabungkan Bab 3.D (CAT IV), Bab 10, dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Menunjukkan implementasi inspeksi pemeliharaan jaringan listrik utilitas.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggali tanah di tiang yang terbaca 'OL' oleh clamp-on tanpa terlebih dahulu memeriksa kontinuitas kabel konduktor turun.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa akhir audit kepatuhan SLO dan Riksa Uji K3 pembumian</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen audit satu halaman untuk meninjau kelengkapan pengujian pembumian sebelum diserahkan ke instansi pengawas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit berkas laporan pengujian pembumian secara mandiri dan memastikan tidak ada celah teknis yang menyebabkan penolakan SLO/Riksa Uji.</p>
  <h4>Poin bahasan</h4><p>Verifikasi 10 poin akhir: (1) identitas &amp; sketsa titik uji jelas; (2) metode sesuai kondisi situs; (3) test link/isolasi terverifikasi; (4) verifikasi plateau ±6 m atau Tagg μ terdokumentasi; (5) sertifikat kalibrasi SNI ISO/IEC 17025 aktif; (6) skrining V_n &amp; arus bocor tercatat; (7) kondisi cuaca &amp; musim dicantumkan; (8) ketidakpastian U dihitung; (9) nilai dibandingkan ke ambang resmi PUIL 2020/Permenaker (&le; 5 Ω); (10) bukti foto dan tanda tangan saksi lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>SLO: Sertifikat Laik Operasi; Riksa Uji: Pemeriksaan dan Pengujian K3 Ketenagalistrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 10 poin sebagai gerbang QA internal (pass/fail) sebelum dokumen ditandatangani oleh penanggung jawab teknis dan dikirim ke Lembaga Inspeksi Teknik (LIT) atau Pengawas K3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat audit internal ditemukan poin (5) sertifikat kalibrasi sudah kedaluwarsa 2 minggu dan poin (7) kondisi hujan tidak dicatat; laporan ditahan hingga alat terverifikasi/dikalibrasi ulang dan kondisi cuaca dilampirkan. Latihan: gunakan 10 poin ini untuk menilai laporan proyek terakhir di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh Blueprint Buku 39 dengan kontrol mutu akhir siap produksi.</p>
  <h4>Keterkaitan</h4><p>Sumber: PUIL 2020 / Permen ESDM 7/2021 [S4], Permenaker 12/2015 &amp; 31/2015 [S5], dan IEEE Std 81-2012 [S1]. Merangkum keterkaitan Buku 39 dengan proses perizinan SLO (Buku 32) dan K3 kelistrikan (Buku 17).</p>
  <h4>Kesalahan umum</h4><p>Menandatangani dan menyerahkan laporan uji tanpa peninjauan kelengkapan bukti foto, kalibrasi, dan batas regulasi.</p>
  </details>

</details>

<details>
<summary><strong>Daftar Pustaka dan Standar Acuan Primer</strong></summary>
<ol>
<li>[S1] IEEE. (2012). <em>IEEE Std 81-2012: IEEE Guide for Measuring Earth Resistivity, Ground Impedance, and Earth Surface Potentials of a Grounding System</em>. IEEE Standards Association (standar resmi).</li>
  <li>[S2] IEC. <em>IEC 60364-6: Low-voltage electrical installations — Part 6: Verification</em> (metode verifikasi resistansi elektroda bumi dengan pergeseran probe S &plusmn;6 m / &plusmn;10%). https://indelec.com/en/blog-en/fall-of-potential-test/ dan https://www.metrel.si/en/solutions/low-voltage-earthing-and-lightning-protection/earthing-measurement-with-fall-of-potential-method/</li>
  <li>[S3] IEC &amp; ASTM. <em>IEC 61557-5:2019</em> (alat ukur resistansi ke tanah termasuk klem uji loop tanah, batas kesalahan operasi &plusmn;30%, kategori pengukuran CAT III/IV sesuai IEC 61010-1) dan <em>ASTM G57</em> (pengukuran resistivitas tanah Wenner 4-pin dan soil box). https://ionio.nl/en/blog/iec-61557-5-equipment-for-testing-measuring-monitoring-of-protective-measures/ dan https://ionio.nl/en/blog/wenner-method-measuring-soil-resistivity/</li>
  <li>[S4] BSN &amp; Kementerian ESDM RI. (2020–2021). <em>SNI 0225:2020 (PUIL 2020)</em> dan <em>Peraturan Menteri ESDM No. 7 Tahun 2021 tentang Standardisasi di Bidang Ketenagalistrikan dan Pembubuhan Tanda SNI dan/atau Tanda Keselamatan</em>. https://peraturan.bpk.go.id/Details/180040/permen-esdm-no-7-tahun-2021</li>
<li>[S5] Kementerian Ketenagakerjaan RI. (2015). <em>Permenaker No. 12 Tahun 2015</em> (K3 Listrik di Tempat Kerja; diubah dengan Permenaker No. 33 Tahun 2015) dan <em>Permenaker No. 31 Tahun 2015</em> (Pengawasan Instalasi Penyalur Petir — ambang batas &le; 5 &Omega;). https://peraturan.bpk.go.id/Details/145984/permenaker-no-12-tahun-2015</li>
  <li>[S6] Martínez-Lozano, M. (2026). <em>Improving the Tagg's slope method for large-scale grounding systems through finite element method simulations</em>. Metrology and Measurement Systems, 33(1), DOI: 10.24425/mms.2026.158373. https://www.researchgate.net/publication/403126514_IMPROVING_THE_TAGG'S_SLOPE_METHOD_FOR_LARGE-SCALE_GROUNDING_SYSTEMS_THROUGH_FINITE_ELEMENT_METHOD_SIMULATIONS</li>
  <li>[S7] Prosiding ICOMDEN. <em>Mapping Soil Corrosion Using Wenner 4-Pin and Barnes Layer Methods</em> (ASTM G57 dan klasifikasi korosivitas tanah AWWA). https://proceedings.unimal.ac.id/icomden/article/view/1024/791</li>
<li>[S8] Fluke Corporation / AEMC Instruments. <em>Ground Resistance Testing: Seasonal Moisture, Soil Temperature, and Field Best Practices</em> (panduan teknis pabrikan instrumen uji pembumian; lihat pula referensi IEEE Std 81-2012 [S1]).</li>
</ol>
</details>
