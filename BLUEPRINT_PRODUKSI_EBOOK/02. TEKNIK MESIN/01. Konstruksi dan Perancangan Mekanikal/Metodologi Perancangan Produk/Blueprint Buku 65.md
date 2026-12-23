<h1>DfX: Keandalan, Lingkungan, dan Keamanan</h1>

<h2>Identitas Buku</h2>
<ul>
  <li><strong>Bidang</strong>: 02. TEKNIK MESIN</li>
  <li><strong>Cabang</strong>: 01. Konstruksi dan Perancangan Mekanikal</li>
  <li><strong>Rumpun</strong>: Metodologi Perancangan Produk</li>
  <li><strong>Nomor Buku</strong>: 65</li>
  <li><strong>Judul Buku</strong>: <em>DfX: Keandalan, Lingkungan, dan Keamanan</em></li>
  <li><strong>Jenis Dokumen</strong>: Blueprint Produksi Buku (bukan naskah jadi)</li>
  <li><strong>Target Pembaca</strong>: Mahasiswa Teknik Mesin, perancang produk mekanikal, dan praktisi rekayasa UMKM/industri kecil-menengah.</li>
  <li><strong>Prasyarat</strong>: Pemahaman dasar proses perancangan produk, gambar teknik, serta prinsip DFM dan DFA (Buku 64).</li>
  <li><strong>Satuan &amp; Standar Acuan</strong>: Satuan SI (<code>mm</code>, <code>m</code>, <code>kg</code>, <code>W</code>, <code>kW</code>, <code>MJ</code>, <code>kg CO₂e</code>, <code>°C</code>, <code>rpm</code>, <code>s</code>, <code>jam</code>); acuan keselamatan dan lingkungan ISO 12100:2010, ISO 13857:2019, dan ISO 14040:2006.</li>
  <li><strong>Struktur</strong>: 20 Bab, 102 Subbab, 102 Brief lengkap (8 label baku berurutan: 7 wajib + 1 opsional).</li>
  <li><strong>Variasi Rumpun</strong>: Buku 64 = 19 Bab | Buku 65 = 20 Bab | Buku 66 = 21 Bab.</li>
</ul>

<h2>Tujuan &amp; Ruang Lingkup Buku</h2>
<p>Buku ini membekali perancang mekanikal dengan kerangka <em>Design for Excellence</em> (DfX) terpadu di luar manufaktur dan perakitan dasar (Buku 64): mencakup keandalan tahap konsep (<em>derating</em>, redundansi, prinsip <em>fail-safe</em>, dan batas klaim MTBF/MTTF), desain berwawasan lingkungan (<em>embodied energy</em>, <em>Eco-Audit</em> ISO 14040:2006, <em>Design for Disassembly</em>, dan mono-material), kemudahan perawatan dan perbaikan bengkel kecil, serta keselamatan mesin berbasis penilaian risiko ISO 12100:2010 dan jarak aman ISO 13857:2019.</p>
<p>Fokus kendali mutu Teknik Mesin mencakup kejelasan kondisi operasi, margin beban dan suhu, ketersediaan komponen standar metrik lokal, substitusi dan penandaan bahan berbahaya, penghindaran bias pengguna ideal pada perlindungan anak/pengguna awam, serta keterlacakan bukti keputusan DfX menuju uji prototipe (Buku 66) dan tinjauan desain formal (Buku 69). Sertifikasi hukum penuh dan uji laboratorium destruktif berada di luar lingkup buku pengantar ini.</p>

<h2>Daftar Bab Buku 65</h2>

<details>
<summary><h2>Bab 1: Pengantar DfX dan Derating Komponen pada Tahap Konsep</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ruang lingkup Design for Excellence (DfX) untuk keandalan, lingkungan, dan keamanan di atas fondasi DFM/DFA (Buku 64), lalu memfokuskan prinsip derating beban mekanis dan termal sebagai langkah awal keandalan konsep.</p>
  <details>
  <summary><h3>A. Peta DfX dalam siklus perancangan produk mekanikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta dfx dalam siklus perancangan produk mekanikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan Design for Reliability (DfR), Design for Environment (DfE), Design for Maintainability, dan Design for Safety dalam alur pengembangan produk.</p>
  <h4>Poin bahasan</h4><p>Evolusi dari DFM/DFA menuju DfX menyeluruh; ketergantungan keputusan tahap konsep terhadap biaya siklus hidup, limbah, dan risiko kecelakaan; perbedaan fungsi DfX dengan tinjauan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>DfX = himpunan kaidah perancangan berorientasi sifat siklus hidup X ∈ {R, E, D, M, S}; R = reliability, E = environment, D = disassembly, M = maintainability, S = safety.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar sifat kritis produk sesuai profil pemakai dan regulasi. 2. Petakan titik konflik utama antara biaya produksi dan mutu siklus hidup. 3. Tetapkan indikator target awal untuk tiap sumbu DfX sebelum masuk ke gambar kerja detail (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada perancangan blender rumah tangga 450 W, sumbu DfR menargetkan poros tahan beban kejut es batu, DfE mendorong casing polimer mono-material PP, dan DfS menuntut sakelar interlock tutup. Latihan: petakan tiga prioritas DfX teratas untuk pompa air sumur dangkal 250 W.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan efisiensi perakitan dan biaya cetakan tetap berada pada Buku 64 (DFM dan DFA).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan disiplin manufaktur Buku 64 dan menyiapkan kerangka untuk Bab 2–20 buku ini (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan DfX sebagai daftar centang kosmetik setelah gambar CAD selesai dan perkakas cetak terlanjur dipesan.</p>
  </details>
  <details>
  <summary><h3>B. Konsep derating mekanis dan rasio tegangan izin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep derating mekanis dan rasio tegangan izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan beban kerja komponen di bawah batas nominal katalog untuk memperbesar margin ketahanan terhadap variasi beban nyata.</p>
  <h4>Poin bahasan</h4><p>Pengertian faktor derating (DF) mekanis; perbedaan beban nominal, beban puncak kejut, dan kekuatan luluh atau lelah material; peran variasi kualitas material dan perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>DF_mekanis = S_kerja / S_rating (target umum 0,50–0,80); margin keamanan MS = (1 / DF_mekanis) − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi beban operasi kontinu dan beban puncak maksimum. 2. Bandingkan terhadap rating katalog atau kekuatan luluh material. 3. Pilih komponen dengan rating lebih tinggi sehingga rasio kerja berada pada pita derating aman. 4. Catat bobot dan biaya tambahan akibat derating (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sabuk atau poros dengan kapasitas katalog 1.000 N yang dibebani kerja 650 N memiliki DF = 650/1.000 = 0,65 (margin keamanan MS = 1/0,65 − 1 = 0,54 atau +54%). Jika beban naik menjadi 900 N, DF = 0,90 (margin tinggal 11%). Latihan: tentukan kapasitas katalog minimum agar motor penarik beban 420 N bekerja pada DF ≤ 0,70.</p>
  <h4>Batas Cakupan</h4><p>Analisis fatik kurva S–N dan konsentrasi tegangan detail dirujuk ke rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar numerik sebelum membahas redundansi pada Bab 2 dan batas klaim keandalan pada Bab 3 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas puncak sesaat (peak rating) katalog sebagai acuan beban kerja kontinu sehingga komponen cepat rusak.</p>
  </details>
  <details>
  <summary><h3>C. Derating termal pada motor, bantalan, dan komponen polimer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada derating termal pada motor, bantalan, dan komponen polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan kemampuan kerja komponen mekanikal dan elektro-mekanikal ketika suhu lingkungan melampaui suhu acuan katalog.</p>
  <h4>Poin bahasan</h4><p>Suhu referensi katalog (umumnya 25 °C atau 40 °C); peningkatan suhu ruang mesin tropis atau kabin tertutup; pelunakan polimer dan penurunan viskositas pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>T_ruang = T_lingk + ΔT_kerja; K_derating = (T_maks − T_ruang) / (T_maks − T_ref).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur atau estimasi suhu ruang operasi tertinggi. 2. Cek batas suhu izin material atau isolasi motor (mis. kelas F 155 °C, rating dasar pada 40 °C). 3. Kurangi beban kerja izin proporsional terhadap faktor suhu. 4. Pertimbangkan ventilasi atau pendingin pasif sebelum memperbesar ukuran komponen (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah komponen polimer berbatas suhu 110 °C diberi rating pada T_ref = 25 °C dan dipasang di ruang 55 °C, faktor kapasitas tersisa secara linier adalah K = (110 − 55)/(110 − 25) = 55/85 ≈ 0,65 (turun 35%). Latihan: hitung sisa kapasitas termal bila suhu ruang naik menjadi 70 °C.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan perpindahan panas konveksi dan sirip pendingin rinci dibahas pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kondisi operasi nyata dengan pemilihan material dan perlindungan bahaya panas di Bab 11 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menguji prototipe hanya di ruang ber-AC 22 °C lalu terkejut ketika casing melengkung di lapangan bersuhu 50 °C.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan biaya, bobot, dan margin derating</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyeimbangkan biaya, bobot, dan margin derating.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai titik balik ekonomis antara memperbesar margin keamanan komponen terhadap kenaikan massa, ukuran produk, dan harga jual.</p>
  <h4>Poin bahasan</h4><p>Biaya kelebihan desain (over-engineering); biaya garansi dan pengembalian unit rusak; pengelompokan komponen kritis vs non-kritis untuk penerapan derating selektif.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = C_komponen + (p_gagal × C_garansi); pilih DF optimal yang meminimalkan C_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan komponen berisiko tinggi (poros penggerak, pegas rem) dari komponen non-kritis (tutup plastik kosmetik). 2. Terapkan DF ketat (0,50–0,65) hanya pada komponen kritis. 3. Bandingkan tambahan biaya material terhadap potensi penghematan klaim garansi (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meningkatkan poros baja dari Ø12 mm menjadi Ø14 mm menambah biaya Rp8.000/unit namun menurunkan peluang patah dari 4% ke 0,5% pada produk berbiaya klaim garansi Rp400.000/unit; ekspektasi biaya gagal turun dari Rp16.000 menjadi Rp2.000 (hemat bersih Rp6.000/unit). Latihan: hitung penghematan bersih bila biaya upgrade Rp12.000/unit.</p>
  <h4>Batas Cakupan</h4><p>Model aktuarial garansi multi-tahun tidak dibahas secara mendalam dalam buku tingkat konsep ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan logika trade-off yang akan diperluas pada Bab 19 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor derating tinggi secara seragam pada seluruh baut dan panel sehingga produk menjadi berat dan tidak kompetitif.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi asumsi derating untuk tinjauan desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dokumentasi asumsi derating untuk tinjauan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas asumsi beban, suhu, siklus kerja, dan faktor derating agar keputusan desain dapat ditelusuri oleh tim penguji.</p>
  <h4>Poin bahasan</h4><p>Atribut wajib tabel derating: nama komponen, fungsi, kondisi batas operasi, rating katalog, DF aktual, justifikasi, dan status verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel audit DfR: {Komponen, Beban Kerja, Rating, DF, T_maks, Status Lulus/Revisi}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat seluruh asumsi beban puncak dan lingkungan sebagai angka eksplisit. 2. Tandai data yang masih berupa estimasi katalog versus hasil ukur. 3. Lampirkan lembar ini pada dokumen tinjauan desain tahap konsep (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris tabel untuk motor pengaduk mencatat daya kerja 180 W, rating 300 W (DF = 0,60), suhu ruang 45 °C, status Lulus Konsep (perlu uji arus puncak saat prototipe Buku 66). Latihan: susun 3 baris tabel derating untuk sebuah kipas angin lantai.</p>
  <h4>Batas Cakupan</h4><p>Template penuh tinjauan desain lintas tim dirujuk ke Bab 20 dan Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi derating Bab 1 menuju strategi redundansi Bab 2 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan alasan pemilihan ukuran komponen hanya di ingatan perancang sehingga hilang saat pergantian anggota tim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Redundansi dan Prinsip Gagal Aman (Fail-Safe) pada Fungsi Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang arsitektur produk agar kegagalan satu komponen tidak langsung memicu kecelakaan atau berhentinya fungsi kritis, membedakan susunan seri dan paralel, serta menetapkan mode gagal aman.</p>
  <details>
  <summary><h3>A. Arsitektur seri versus paralel dalam keandalan konsep</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur seri versus paralel dalam keandalan konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak penambahan komponen dalam susunan seri dan efek perlindungan dari jalur paralel sederhana pada tingkat konsep.</p>
  <h4>Poin bahasan</h4><p>Sistem seri (seluruh komponen wajib bekerja agar produk berfungsi); sistem paralel aktif (cukup satu jalur bekerja); efek jumlah komponen terhadap peluang sukses sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>R_seri = Π R_i; R_paralel = 1 − Π (1 − R_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar diagram blok keandalan (RBD) sederhana dari input hingga output. 2. Tandai bagian yang membentuk rantai seri tunggal. 3. Untuk fungsi kritis dengan R rendah, evaluasi kelayakan jalur paralel (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga komponen seri masing-masing R = 0,95 memberi R_seri = 0,95³ = 0,857 (85,7%). Bila satu komponen kritis R = 0,90 diparalelkan dengan cadangan identik R = 0,90, maka R_paralel = 1 − (0,10)² = 0,99 (99,0%). Latihan: hitung R_sistem untuk dua jalur paralel R = 0,85 yang disusun seri dengan satu komponen R = 0,98.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem k-out-of-n berbobot maupun Markov repairable chain.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan target derating Bab 1 dengan arsitektur fungsional sebelum masuk ke prinsip fail-safe Subbab 2.B (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah satu sensor pengaman yang dipasang seri secara otomatis menaikkan keandalan fungsi utama tanpa menghitung penurunan R_seri.</p>
  </details>
  <details>
  <summary><h3>B. Redundansi aktif versus redundansi siaga (standby)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada redundansi aktif versus redundansi siaga (standby).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua pola redundansi utama berdasarkan keausan komponen cadangan dan kebutuhan sakelar pengalih.</p>
  <h4>Poin bahasan</h4><p>Redundansi aktif (kedua unit bekerja bersamaan sejak awal); redundansi siaga/standby (unit cadangan baru bekerja setelah unit utama gagal melalui sakelar/detektor); risiko titik gagal tunggal pada sakelar pengalih.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila sakelar pengalih memiliki keandalan R_sw, sistem standby sangat bergantung pada R_sw.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah komponen cadangan aus saat menunggu (mis. baterai vs pegas). 2. Periksa keandalan mekanisme pengalih. 3. Pada produk sederhana berbiaya rendah, utamakan redundansi pasif tanpa elektronik kompleks (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pegas kembali paralel pada tuas rem mesin kecil bekerja sebagai redundansi aktif sederhana tanpa sakelar pengalih; jika satu pegas patah, pegas kedua masih mampu menutup katup. Latihan: identifikasi apakah katup pelepas tekanan cadangan di tangki kompresor termasuk redundansi aktif atau siaga.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian kendali pengalih PLC otomatis dibahas pada rumpun Kontrol Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Memperluas model paralel Subbab 2.A menuju pemilihan perangkat fail-safe Subbab 2.C (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memasang unit cadangan mahal tetapi memakai satu katup pemisah bersama yang menjadi titik gagal tunggal (single point of failure).</p>
  </details>
  <details>
  <summary><h3>C. Prinsip fail-safe: fail-passive, fail-active, dan fail-operational</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip fail-safe: fail-passive, fail-active, dan fail-operational.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi akhir yang paling aman ketika daya listrik, tekanan udara, atau komponen utama mengalami kegagalan mendadak.</p>
  <h4>Poin bahasan</h4><p>Fail-passive (sistem berhenti dalam keadaan energi nol, mis. rem pegas terkunci saat listrik mati); fail-active (masuk kondisi aman aktif seperti alarm); fail-operational (tetap berfungsi sementara dengan kapasitas turun).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan dasar: kehilangan energi (listrik/hidrolik/pneumatik) harus mendorong mekanisme menuju keadaan risiko terendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan skenario hilang daya, kabel putus, atau pegas patah. 2. Tentukan status posisi akhir (membuka/menutup/berhenti) yang paling aman bagi manusia. 3. Pilih mekanisme mekanis murni (gravitasi atau pegas tekan) untuk memaksa status tersebut (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pintu oven industri atau rem lift, sistem wajib fail-passive (mengunci atau berhenti aman saat listrik padam). Sebaliknya pada lampu keluar darurat, kegagalan listrik memicu baterai menyala (fail-active). Latihan: tentukan mode fail-safe paling tepat untuk katup bahan bakar kompor gas otomatis.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi SIL/PLr keselamatan fungsional elektronik (IEC 61508 / ISO 13849) berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Hierarki Pengendalian Bahaya di Bab 10 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Merancang rem mesin penahan beban yang membutuhkan aliran listrik kontinu untuk mengunci sehingga beban jatuh bebas saat PLN padam.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari kegagalan sebab bersama (common-cause failure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghindari kegagalan sebab bersama (common-cause failure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali faktor lingkungan atau sumber daya tunggal yang mampu melumpuhkan dua jalur redundan sekaligus secara serentak.</p>
  <h4>Poin bahasan</h4><p>Definisi common-cause failure (CCF); contoh pemicu: panas berlebih di satu ruang, satu jalur kabel bersama, satu lot material cacat, atau kesalahan perakitan yang sama pada kedua baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang gagal paralel dengan CCF fraksi β: Q_total ≈ (1 − β) Q² + β Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah dua jalur cadangan berbagi pasokan daya, braket, atau lingkungan korosif yang sama. 2. Pisahkan jalur secara fisik (physical separation). 3. Bila memungkinkan, gunakan prinsip kerja berbeda (diversity) (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila jalur ganda memiliki peluang gagal Q = 0,05 per tahun tetapi fraksi CCF β = 0,20 (20% gangguan memukul kedua jalur sekaligus), maka peluang gagal aktual Q_total ≈ 0,80(0,0025) + 0,20(0,05) = 0,012 (hampir 5× lebih buruk daripada asumsi independen 0,0025!). Latihan: sebutkan satu cara memisahkan jalur kabel agar tidak terpotong oleh satu benda jatuh.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan statistik parameter beta-factor tingkat pabrik tidak dicakup dalam buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi optimisme rumus paralel Subbab 2.A menuju penilaian keandalan realistis Bab 3 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dua sakelar darurat berdekatan di satu papan tipis yang sama sehingga keduanya patah saat satu tuas terbentur.</p>
  </details>
  <details>
  <summary><h3>E. Daftar cek titik gagal tunggal pada mekanisme sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar cek titik gagal tunggal pada mekanisme sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi struktur konsep mekanikal untuk menemukan pin, baut, poros, atau kabel yang kegagalannya langsung memicu bahaya besar.</p>
  <h4>Poin bahasan</h4><p>Identifikasi Single Point of Failure (SPOF); klasifikasi konsekuensi (henti operasi ringan vs cedera parah); strategi mitigasi (derating ekstrem, penahan sekunder, atau redundansi).</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas = Dampak keselamatan tinggi + tidak ada jalur penahan cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri jalur gaya utama dari sumber energi hingga titik kerja. 2. Tanya untuk tiap elemen: 'jika bagian ini patah sekarang, apa yang jatuh/terlepas?'. 3. Tambahkan penahan mekanis cadangan atau tingkatkan DF secara tegas pada setiap SPOF berbahaya (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dudukan monitor gantung dinding, satu baut pengunci engsel merupakan SPOF; menambahkan kabel baja pengaman (safety tether) murah mencegah layar jatuh menimpa pengguna bila baut lepas. Latihan: temukan minimal dua SPOF pada dongkrak ulir mobil manual.</p>
  <h4>Batas Cakupan</h4><p>Analisis pohon kesalahan kuantitatif penuh (FTA) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan pembedaan keandalan konsep vs terhitung di Bab 3 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelindung plastik kosmetik mampu menahan beban mekanis jika poros utama baja patah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Keandalan Konsep versus Keandalan Terhitung: Batas Klaim Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan perbedaan antara estimasi keandalan berbasis asumsi tahap konsep dan keandalan terhitung hasil pengujian umur, sehingga perancang tidak membuat klaim MTBF atau garansi yang menyesatkan.</p>
  <details>
  <summary><h3>A. Arti dasar MTTF, MTBF, dan laju kegagalan konstan λ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arti dasar mttf, mtbf, dan laju kegagalan konstan λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami metrik waktu kegagalan dasar dan hubungannya dengan probabilitas bertahan hidup selama periode garansi tertentu.</p>
  <h4>Poin bahasan</h4><p>Mean Time To Failure (MTTF) untuk komponen sekali pakai; Mean Time Between Failures (MTBF) untuk sistem yang dapat diperbaiki; laju kegagalan konstan λ = 1/MTTF.</p>
  <h4>Definisi &amp; notasi</h4><p>R(t) = exp(−λ t) = exp(−t / MTTF); untuk λt ≤ 0,10 pendekatan R(t) ≈ 1 − λt.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan apakah komponen dibuang saat rusak (MTTF) atau diperbaiki (MTBF). 2. Konversi satuan waktu secara konsisten (jam operasi vs tahun kalender). 3. Hitung peluang bertahan hidup hingga akhir masa garansi t (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan λ = 5×10⁻⁵ jam⁻¹ (MTTF = 20.000 jam) dioperasikan 2.000 jam/tahun memiliki keandalan 1 tahun R(2.000) = exp(−0,10) = 0,9048 (90,5% lolos, 9,5% rusak di tahun pertama!). Latihan: hitung R(1.000 jam) untuk komponen ber-MTTF 10.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Distribusi Weibull dua/tiga parameter untuk analisis aus lanjutan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberi dasar kuantitatif untuk membedakan tahap konsep dan tahap uji prototipe Buku 66 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengira MTTF 20.000 jam berarti seluruh unit dijamin hidup tanpa rusak sedikit pun hingga jam ke-20.000.</p>
  </details>
  <details>
  <summary><h3>B. Kurva bak mandi (bathtub curve) dan dominasi mode kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kurva bak mandi (bathtub curve) dan dominasi mode kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga fase umur produk agar perancang dapat mengarahkan pencegahan cacat awal, kegagalan acak, dan keausan.</p>
  <h4>Poin bahasan</h4><p>Fase I kegagalan awal (infant mortality: cacat perakitan, toleransi ketat/longgar); Fase II umur berguna (laju konstan acak); Fase III keausan (wear-out: fatik, korosi, aus bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Total usia desain harus berakhir sebelum lutut kenaikan tajam Fase III (wear-out).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi penyebab dominan tiap fase pada produk target. 2. Cegah Fase I melalui kontrol mutu dan DFM/DFA (Buku 64). 3. Perpanjang batas Fase III melalui pelumasan, material tahan aus, dan akses servis Bab 7 (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bor tangan listrik, Fase I muncul akibat kabel solder lepas atau roda gigi salah rakit; Fase II akibat jatuh atau debu ekstrem; Fase III akibat sikat karbon (carbon brush) habis setelah ~250 jam pakai. Latihan: kelompokkan 3 gejala rusak kipas angin ke Fase I, II, atau III.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perencanaan uji burn-in statistik tingkat lini produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan fisik dengan jadwal pemeliharaan preventif di Bab 8 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus eksponensial λ konstan pada komponen yang jelas rusak karena keausan mekanis bertahap seperti ban atau sikat karbon.</p>
  </details>
  <details>
  <summary><h3>C. Batas klaim keandalan pada tahap desain konsep</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas klaim keandalan pada tahap desain konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan etika dan disiplin pelaporan angka keandalan sebelum adanya data uji umur fisik pada prototipe.</p>
  <h4>Poin bahasan</h4><p>Perbedaan angka estimasi konseptual (berdasar data katalog/analogi produk lama) vs klaim statistik teruji (membutuhkan sampel uji n, durasi, dan tingkat kepercayaan); larangan janji 'bebas perawatan' tanpa bukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Label wajib tahap konsep: 'Target desain / estimasi awal' bukan 'Terjamin'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan dengan tegas kolom 'Target Keandalan' dan 'Keandalan Terukur'. 2. Cantumkan asumsi profil pemakaian (jam/hari, beban, suhu). 3. Tandai klaim pemasaran agar ditinjau ulang setelah uji ketahanan Buku 66 (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyatakan 'bantalan diharapkan bertahan ≥ 4.000 jam pada beban radial 300 N dan 1.500 rpm berdasarkan katalog pabrikan' adalah sah pada tahap konsep; menyatakan 'mesin dijamin 10 tahun bebas rusak' tanpa uji adalah tidak etis dan berisiko hukum. Latihan: perbaiki satu kalimat klaim brosur yang terlalu berlebihan menjadi pernyataan teknis yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Metode perhitungan selang kepercayaan chi-kuadrat untuk uji tanpa gagal tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip kehati-hatian bukti sebelum masuk ke dokumentasi tinjauan desain Bab 20 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyalin angka MTBF dari datasheet satu chip elektronik lalu mengklaim angka tersebut sebagai MTBF seluruh mesin mekanikal.</p>
  </details>
  <details>
  <summary><h3>D. Profil beban pemakaian (mission profile) dan penyimpangan lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada profil beban pemakaian (mission profile) dan penyimpangan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan skenario pemakaian realistis mencakup pengguna normal dan penyalahgunaan wajar yang dapat diperkirakan.</p>
  <h4>Poin bahasan</h4><p>Mission profile: siklus nyala-mati, beban rata-rata vs puncak, suhu/kelembapan, debu, getaran transportasi; perbedaan pemakaian rumah tangga ringan vs komersial nonstop.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekuivalensi jam tahunan = jam/hari × hari/minggu × 52 minggu × faktor beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wawancara atau observasi pola pakai nyata (lihat kebutuhan pengguna Buku 60). 2. Pisahkan jam nyala kontinu dari jumlah siklus start-stop (sering lebih merusak). 3. Tambahkan rentang toleransi beban penyimpangan wajar (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin penggiling kopi rumahan rata-rata dipakai 0,05 jam/hari (≈ 18 jam/tahun), sedangkan versi kedai dipakai 3 jam/hari (≈ 1.095 jam/tahun — 60× lebih berat!). Komponen dengan umur 1.500 jam akan bertahan bertahun-tahun di rumah tetapi rusak dalam ~16 bulan di kedai. Latihan: hitung total siklus start-stop 5 tahun bila mesin dinyalakan 12 kali per hari.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan siklus uji percepatan (ALT / HALT) rinci dibahas pada rumpun Rekayasa Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan definisi kondisi batas mesin untuk ISO 12100:2010 di Bab 9 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Merancang mesin untuk pasar UMKM dengan profil pemakaian santai rumah tangga.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan metrik keandalan awal untuk buku spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan metrik keandalan awal untuk buku spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu blok ringkas metrik keandalan awal yang siap masuk ke dokumen spesifikasi produk dan rencana uji prototipe.</p>
  <h4>Poin bahasan</h4><p>Daftar minimum: umur desain target (jam/siklus), beban referensi, suhu ruang referensi, mode kegagalan dominan, dan rencana uji validasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok ringkas: {Umur Target, Mission Profile, DF Kritis, Mode Gagal Dominan, Uji Validasi}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi konsistensi angka target dengan faktor derating Bab 1. 2. Pastikan seluruh komponen berumur lebih pendek daripada umur produk terdaftar sebagai suku cadang habis pakai. 3. Serahkan rencana uji validasi awal ke tahap prototipe Buku 66 (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mesin pemeras tebu portabel, target umur rangka 5 tahun dengan rol utama 2.000 jam pakai, saringan dan seal sebagai komponen servis mudah ganti tiap 300 jam, dan uji awal berupa operasi beban penuh 20 jam tanpa lonjakan suhu bantalan. Latihan: susun blok spesifikasi keandalan awal untuk pompa dispenser air minum.</p>
  <h4>Batas Cakupan</h4><p>Prosedur manajemen suku cadang gudang pabrik berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok keandalan (Bab 1–3) sebelum masuk ke kelompok lingkungan DfE (Bab 4–6) (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan umur desain '5 tahun' tanpa menyebutkan asumsi berapa jam mesin bekerja setiap hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Design for Environment (DfE): Pemilihan Material Daur Ulang dan Energi Terpakai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan prinsip eco-informed material selection untuk menekan energi terpakai (embodied energy) dan jejak karbon produk mekanikal melalui efisiensi massa, pemilihan material daur ulang, dan penyederhanaan jenis bahan.</p>
  <details>
  <summary><h3>A. Konsep energi terpakai (embodied energy) dan jejak karbon material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep energi terpakai (embodied energy) dan jejak karbon material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi dasar massa material terhadap energi dan emisi produksi awal menggunakan basis data referensi Ashby.</p>
  <h4>Poin bahasan</h4><p>Embodied energy (MJ/kg) untuk produksi primer vs daur ulang; jejak karbon (kg CO₂e/kg); ketergantungan drastis pada jenis material (mis. aluminium primer sangat tinggi dibanding baja karbon).</p>
  <h4>Definisi &amp; notasi</h4><p>E_material = m × H_m (MJ); CO₂_material = m × C_m (kg CO₂e).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat daftar massa tiap komponen utama (BOM massa). 2. Kalikan massa tiap komponen dengan angka H_m primer atau daur ulang dari tabel data material. 3. Urutkan komponen penyumbang energi terbesar (aturan Pareto) untuk prioritas substitusi (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing pompa 2 kg dari baja karbon primer (~29 MJ/kg) memerlukan E ≈ 58 MJ, sedangkan 1 kg aluminium primer (~190–210 MJ/kg) memerlukan ~200 MJ — meski setengah lebih ringan, aluminium primer mengonsumsi energi jauh lebih tinggi kecuali memakai aluminium daur ulang (~20–30 MJ/kg). Latihan: hitung penghematan energi bila 1,5 kg aluminium primer diganti aluminium daur ulang (selisih ≈ 170 MJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Angka pasti H_m bervariasi menurut bauran listrik negara dan proses pabrik; gunakan rentang indikatif untuk penyaringan tahap konsep.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan Eco-Audit lengkap antara tahap produksi dan pakai di Bab 5 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua material yang 'ringan' otomatis lebih ramah lingkungan tanpa memeriksa energi peleburannya.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi material dan pengurangan massa (dematerialization)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada efisiensi material dan pengurangan massa (dematerialization).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan strategi struktural agar produk mampu menjalankan fungsi beban yang sama dengan massa bahan lebih sedikit.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rusuk penguat (ribs), profil berongga (hollow/tubular), dan integrasi fungsi untuk menggantikan pelat pejal tebal; pemangkasan sisa potong (scrap) pada lembaran logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pemanfaatan bahan η_mat = m_produk / m_bahan_baku; target lembaran logam ≥ 75%–85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi komponen terberat dalam BOM. 2. Uji apakah ketebalan dinding bisa dikurangi dengan menambahkan rusuk kaku. 3. Pastikan faktor derating (Bab 1) dan batas aman lenturan tetap terpenuhi sebelum menetapkan ketebalan baru (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti rangka pelat baja pejal tebal 6 mm seberat 8,0 kg menjadi profil pipa kotak berdinding 2 mm dengan bobot 4,2 kg mempertahankan kekakuan lentur utama sambil memangkas massa 47,5% dan menghemat bahan baku. Latihan: hitung ulang efisiensi bahan jika 10 kg pelat baja menghasilkan produk 7,2 kg dan sisa potong 2,8 kg.</p>
  <h4>Batas Cakupan</h4><p>Optimasi topologi elemen hingga (FEA) tingkat lanjut dirujuk ke rumpun Analisis Elemen Hingga.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan prinsip penghematan bahan DFM Buku 64 dengan tujuan lingkungan Bab 4 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Memangkas ketebalan pelat secara agresif demi 'hijau' hingga produk bergetar, melengkung, dan cepat patah (memicu limbah pengganti).</p>
  </details>
  <details>
  <summary><h3>C. Material primer versus material daur ulang (recycled content)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada material primer versus material daur ulang (recycled content).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang manfaat lingkungan dari pemakaian material sekunder/daur ulang terhadap potensi variasi sifat mekanik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan downcycling (penurunan mutu serat/polimer) vs closed-loop recycling (logam murni); keterbatasan polimer daur ulang (viskositas dan ketahanan impak menurun akibat siklus panas berulang); kebutuhan penandaan persentase kandungan daur ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penghematan energi R_E = (H_primer − H_daur) / H_primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah komponen memikul beban kritis/keselamatan atau beban ringan/non-kritis. 2. Tempatkan polimer daur ulang pada rumah luar/bantalan non-kritis dan utamakan material bersertifikat untuk komponen kritis. 3. Verifikasi konsistensi dimensi cetak bila menggunakan polimer sekunder (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai baja daur ulang pada rangka mesin las mempertahankan kekuatan luluh dengan energi jauh lebih rendah daripada baja bijih baru, sedangkan untuk roda gigi nilon berbeban tinggi lebih aman tetap memakai resin primer atau grade daur ulang terverifikasi. Latihan: sebutkan satu komponen produk rumah tangga yang aman memakai 50% PP daur ulang dan satu yang wajib material murni.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi rantai lacak daur ulang (mis. RCS/GRS) berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan bahan dengan pemisahan komponen akhir pakai di Bab 6 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Mencampur resin plastik daur ulang yang tidak diketahui sumbernya ke komponen penahan panas atau penahan beban jatuh.</p>
  </details>
  <details>
  <summary><h3>D. Strategi mono-material dan menghindari pelapisan sulit daur ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi mono-material dan menghindari pelapisan sulit daur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan jenis material dalam satu sub-rakitan agar nilai ekonomis dan teknis daur ulang tetap tinggi.</p>
  <h4>Poin bahasan</h4><p>Masalah polimer multi-lapis, overmolding karet pada plastik keras, cat logam berpelarut tebal, dan elektroplating pada plastik yang menghambat daur ulang; keuntungan penggunaan satu jenis polimer (mis. PP) dengan variasi tekstur permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Target awal: jumlah keluarga material berbeda per sub-rakitan ≤ 2 (bila tidak ada alasan termal/struktural kuat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung berapa jenis polimer dan logam berbeda pada rakitan luar produk. 2. Ganti cat kosmetik dengan pewarnaan resin dalam cetakan (mold-in color) atau tekstur cetakan. 3. Hindari lem permanen antara plastik dan karet bila snap-fit memungkinkan (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegangan alat berkebun yang memakai bodi ABS lalu di-overmold elastomer TPE sangat sulit didaur ulang bersama; mengubahnya menjadi bodi PP dengan tekstur grip cetakan memungkinkan seluruh gagang masuk satu aliran daur ulang PP. Latihan: identifikasi satu produk plastik sehari-hari yang gagal daur ulang akibat pelapisan atau penggabungan dua polimer.</p>
  <h4>Batas Cakupan</h4><p>Teknik daur ulang kimiawi (depolimerisasi) masih di luar cakupan buku metodologi perancangan dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi perancangan bongkar pasang di Bab 6 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan stiker vinil lebar dan cat mengilap hanya demi estetika tanpa memikirkan kontaminasi saat pencacahan daur ulang.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan identifikasi material standar (ISO 11469 / resin code)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penandaan identifikasi material standar (iso 11469 / resin code).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penandaan permanen jenis material langsung pada cetakan agar pekerja daur ulang dapat memilah komponen dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Simbol segitiga daur ulang polimer (&gt;PP&lt;, &gt;ABS&lt;, &gt;PA6-GF30&lt;) berdasarkan standar identifikasi plastik; penempatan timbul (embossed) pada sisi dalam komponen tanpa menambah biaya stiker.</p>
  <h4>Definisi &amp; notasi</h4><p>Format penandaan polimer cetakan: kode singkatan material + persentase pengisi (bila ada).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan setiap komponen plastik berberat ≥ 25 g memiliki kode material tercetak timbul. 2. Letakkan tanda di permukaan dalam yang terlindung dari aus tetapi terlihat saat casing dibuka. 3. Cantumkan kesesuaian kode pada gambar kerja CAD (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencetak timbul tanda <code>&gt;PA6-GF30&lt;</code> pada rumah bor listrik menjelaskan secara tegas bahwa bahan adalah poliamida 6 berpenguat serat kaca 30%, sehingga tidak boleh dicampur ke bak ABS atau PP. Latihan: tulis penandaan cetakan tepat untuk tutup kotak baterai berbahan polikarbonat murni.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum label limbah elektronik spesifik per negara dirujuk ke regulasi nasional setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum mengevaluasi perbandingan energi produksi vs tahap pakai di Bab 5 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Memakai kode segitiga generik tanpa nama polimer atau mengandalkan label kertas yang terkelupas selama pemakaian bertahun-tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dampak Lingkungan Tahap Pakai versus Tahap Produksi dalam Keputusan Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara berpikir siklus hidup berdasarkan ISO 14040:2006 secara ringkas (eco-audit), membandingkan produk dominan-produksi terhadap dominan-pakai untuk menghindari keputusan substitusi material yang salah sasaran.</p>
  <details>
  <summary><h3>A. Empat fase siklus hidup berdasarkan kerangka ISO 14040:2006</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada empat fase siklus hidup berdasarkan kerangka iso 14040:2006.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur penilaian siklus hidup produk dari pengambilan bahan baku hingga akhir pakai secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Fase LCA ISO 14040: (1) Penetapan tujuan dan ruang lingkup (goal &amp; scope), (2) Analisis inventori (LCI), (3) Penilaian dampak (LCIA), dan (4) Interpretasi; pengertian unit fungsional dan batas cradle-to-grave.</p>
  <h4>Definisi &amp; notasi</h4><p>Unit fungsional = ukuran layanan nyata (mis. memompa 1.000 m³ air atau 100.000 km jarak tempuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan unit fungsional yang sama sebelum membandingkan dua desain alternatif. 2. Gambar batas sistem (bahan → manufaktur → angkut → pakai → akhir pakai). 3. Pastikan semua perhitungan energi dan emisi mengacu pada unit fungsional yang identik (ISO 14040:2006).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan botol air minum sekali pakai terhadap botol guna ulang hanya sah bila memakai unit fungsional yang sama, misalnya 'menghantarkan 1.000 liter air minum'. Latihan: rumuskan unit fungsional yang adil untuk membandingkan dua desain pemanas air listrik.</p>
  <h4>Batas Cakupan</h4><p>Buku ini hanya membahas penyaringan tahap konsep (eco-audit), bukan laporan LCA tersertifikasi penuh sesuai ISO 14044.</p>
  <h4>Keterkaitan</h4><p>Menyediakan struktur pemikiran bagi perhitungan energi pakai vs produksi Subbab 5.B (ISO 14040:2006).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dampak lingkungan satu komponen ringan terhadap komponen berat tanpa menyamakan umur pakai dan fungsinya.</p>
  </details>
  <details>
  <summary><h3>B. Produk dominan tahap produksi versus dominan tahap pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada produk dominan tahap produksi versus dominan tahap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fase siklus hidup mana yang menyumbang energi terbesar agar upaya desain tidak terbuang di titik dampak kecil.</p>
  <h4>Poin bahasan</h4><p>Produk pasif (meja, rangka lemari, peralatan tangan non-listrik) umumnya dominan tahap material/produksi; produk aktif (motor listrik, pompa, kendaraan, pemanas) umumnya dominan tahap pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dominasi R_use = E_pakai / (E_material + E_manufaktur + E_pakai).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Estimasi daya listrik atau bahan bakar rata-rata produk (P_rata) dan total jam operasi sepanjang umur (t_umur). 2. Hitung E_pakai = P_rata × t_umur × 3,6 MJ/kWh. 3. Bandingkan dengan E_material dari Bab 4 untuk melihat fase dominan (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air listrik 0,5 kW yang bekerja 2.000 jam/tahun selama 5 tahun menghabiskan E_pakai = 0,5 × 10.000 × 3,6 = 18.000 MJ listrik! Bandingkan dengan E_material casing besi/baja ~150 MJ (dominasi tahap pakai lebih dari 99%). Latihan: hitung perbandingan E_pakai vs E_material untuk palu baja 1 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan faktor kehilangan transmisi pembangkit listrik nasional kecuali dinyatakan jelas sebagai energi primer.</p>
  <h4>Keterkaitan</h4><p>Menentukan arah optimasi utama pada Bab 5.C dan studi kasus Bab 17 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Fokus mengganti bahan casing produk bermotor listrik yang boros energi demi hemat 20 MJ produksi sambil mengabaikan kebocoran efisiensi motor 500 MJ.</p>
  </details>
  <details>
  <summary><h3>C. Titik impas energi (energy break-even) pada substitusi ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada titik impas energi (energy break-even) pada substitusi ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa lama waktu pakai atau jarak tempuh agar investasi energi ekstra material ringan terbayar penuh.</p>
  <h4>Poin bahasan</h4><p>Konsep energy payback time pada kendaraan, troli bergerak, atau lengan robot; penghematan energi per jam/km akibat pengurangan massa bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>t_impas = ΔE_produksi / Δe_hemat_pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih energi produksi ekstra ΔE_produksi = E_ringan − E_konvensional. 2. Estimasi energi operasi yang dihemat per tahun (atau per km) akibat penurunan bobot. 3. Bagi keduanya; substitusi layak bila t_impas jauh lebih pendek dari umur pakai produk (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti panel baja pintu mesin yang bergerak bolak-balik seberat 6 kg menjadi aluminium primer seberat 3 kg menambah energi produksi ΔE_produksi ≈ (3×200) − (6×29) = 426 MJ. Jika pengurangan massa menghemat 120 MJ/tahun energi motor, maka t_impas = 426/120 ≈ 3,55 tahun; layak bila umur mesin ≥ 8 tahun, tidak layak bila hanya 2 tahun. Latihan: hitung ulang t_impas bila menggunakan aluminium daur ulang (H_m = 30 MJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas tarif listrik dan nilai diskon ekonomi dihitung terpisah pada studi kelayakan bisnis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data Bab 4 dengan keputusan umur pakai Bab 3 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Mengganti komponen rangka diam (tidak bergerak) dari baja ke aluminium mahal atas nama 'hemat energi' padahal penghematan tahap pakai adalah nol.</p>
  </details>
  <details>
  <summary><h3>D. Dampak transportasi dan pengemasan dalam skenario distribusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak transportasi dan pengemasan dalam skenario distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh massa dan volume kemas (nestability/stackability) terhadap energi distribusi jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Energi angkut per ton-kilometer (truk vs kapal laut vs pesawat); desain produk ringkas/dapat ditumpuk (stackable/knock-down) untuk menekan jumlah kontainer; pengurangan busa styrofoam sekali pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>E_angkut = m_total_ton × d_km × EF_moda (MJ/ton·km).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio volume produk terakit vs knock-down (bongkar rakit). 2. Evaluasi apakah desain dapat disarang (nested) saat dikirim. 3. Bandingkan pengemasan karton bergelombang daur ulang terhadap busa EPS (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengiriman 1 ton komponen sejauh 1.000 km dengan truk (~1–2 MJ/ton·km) membutuhkan ~1.000–2.000 MJ; merancang rangka meja kerja agar dikirim datar (flat-pack) dapat menggandakan muatan per truk sehingga energi distribusi per unit turun hampir 50%. Latihan: identifikasi satu produk yang bentuk tonjolannya paling memboroskan ruang kardus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi rute logistik dan manajemen gudang penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tahap antara produksi dan pakai dalam diagram eco-audit Bab 5.A (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengirim casing mesin berongga besar berisi udara kosong dalam satu kardus permanen tanpa opsi knock-down.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun diagram batang Eco-Audit lima tahap sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyusun diagram batang eco-audit lima tahap sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil saringan energi tahap konsep ke dalam satu perbandingan lima tahap untuk mendukung pemilihan desain.</p>
  <h4>Poin bahasan</h4><p>Lima tahap Ashby Eco-Audit: Material, Manufaktur, Transportasi, Pakai, dan Akhir Pakai (kredit daur ulang); pembacaan visual batang dominan untuk rekomendasi aksi terarah.</p>
  <h4>Definisi &amp; notasi</h4><p>E_net = E_mat + E_manuf + E_trans + E_use − E_kredit_akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun kelima nilai energi (MJ) pada satu tabel dan satuan konsisten. 2. Beri kredit energi negatif secara konservatif hanya pada bagian yang realistis dapat dipisahkan (Bab 6). 3. Soroti satu tahap tertinggi sebagai fokus perbaikan utama desain (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Eco-Audit pemanas air 10 tahun menunjukkan tahap Pakai menyumbang 92% energi total, Material 6%, Manufaktur 1%, Transportasi 1%; sehingga fokus utama perancang harus pada isolasi termal tangki, bukan mengganti jenis baut rangka. Latihan: sketsa proporsi lima tahap Eco-Audit untuk lemari arsip besi perkantoran.</p>
  <h4>Batas Cakupan</h4><p>Hasil Eco-Audit tahap konsep bersifat komparatif antar-desain, bukan klaim emisi absolut untuk sertifikasi hijau publik.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi lingkungan Bab 5 sebelum masuk ke strategi bongkar akhir pakai Bab 6 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menghitung kredit daur ulang 100% pada produk yang masih direkat lem permanen sehingga mustahil dipilah di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Design for Disassembly (DfD): Pemisahan Material Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan sambungan, akses pengencang, dan tata letak modul agar produk dapat dibongkar cepat, aman, dan ekonomis baik untuk perbaikan tengah umur maupun pemilahan material pada akhir pakai.</p>
  <details>
  <summary><h3>A. Hierarki jenis sambungan berdasarkan kemudahan bongkar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hierarki jenis sambungan berdasarkan kemudahan bongkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penggabungan komponen yang memungkinkan pemisahan tanpa merusak nilai guna atau mencemari aliran daur ulang.</p>
  <h4>Poin bahasan</h4><p>Tingkatan bongkar: (1) dapat dilepas tanpa alat (snap-fit terarah, klem), (2) dapat dilepas dengan alat standar (baut/sekrup), (3) semi-permanen (paku keling/press-fit ringan), (4) permanen merusak (las, lem struktural, insert cetak tanam).</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas DfD: pilih tingkat tertinggi (1 atau 2) pada antarmuka beda material.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai seluruh sambungan antara dua material berbeda (mis. baja ke ABS, tembaga ke PP). 2. Ganti lem permanen atau las ultrasonik dengan snap-fit atau sekrup metrik. 3. Jika sambungan permanen mutlak diperlukan, upayakan hanya di antara material yang sejenis (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang pelat logam pemberat di dasar blender menggunakan 2 sekrup M4 alih-alih mengecornya ke dalam bodi plastik memungkinkan baja dan plastik dipisahkan dalam 10 detik saat akhir pakai. Latihan: urutkan 4 metode sambungan (baut, lem epoksi, las titik, snap-fit) dari paling mudah ke paling sulit dibongkar.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan tarik/geser sambungan baut dan las dibahas pada rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebijakan mono-material Bab 4.D dengan kemudahan servis di Bab 7 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menanamkan mur kuningan cetak (molded-in brass insert) secara permanen di puluhan titik plastik tipis tanpa jalur pemisahan mudah.</p>
  </details>
  <details>
  <summary><h3>B. Standarisasi pengencang dan pengurangan jenis mata obeng</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada standarisasi pengencang dan pengurangan jenis mata obeng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat waktu pembongkaran dengan menyeragamkan jenis kepala, ukuran ulir, dan jumlah pengencang pada satu produk.</p>
  <h4>Poin bahasan</h4><p>Beban waktu pergantian alat saat pembongkaran; keuntungan penggunaan satu ukuran ulir dominan (mis. M5 atau Torx T20/Phillips #2); akses garis lurus tanpa halangan penghalang.</p>
  <h4>Definisi &amp; notasi</h4><p>Target praktis: ≤ 2 jenis pengencang dalam satu unit produk konsumen menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inventarisasi seluruh ukuran dan tipe kepala sekrup pada desain CAD. 2. Gabungkan ukuran yang berdekatan (mis. M4 dan M5 menjadi satu ukuran M5) bila kekuatan mengizinkan. 3. Hindari sekrup keamanan khusus (tamper-proof) kecuali diwajibkan alasan keselamatan listrik/anak (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah casing alat listrik yang awalnya memakai 4 sekrup Phillips #1, 3 sekrup heksagonal 4 mm, dan 2 sekrup Torx T15 membutuhkan 3 kali ganti alat; menyeragamkan seluruhnya menjadi 8 sekrup Phillips #2 memangkas waktu bongkar hingga hampir setengahnya. Latihan: periksa satu peralatan rumah tangga dan hitung berapa jenis kepala baut berbeda yang digunakan.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan jumlah part untuk efisiensi perakitan pabrik awal telah dibahas rinci di Buku 64 (DFA).</p>
  <h4>Keterkaitan</h4><p>Mendukung akses perawatan cepat Bab 7 dan perbaikan bengkel kecil Bab 8 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sekrup di dalam lubang sempit dalam yang hanya bisa dijangkau obeng bermata super tipis sepanjang 200 mm.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan komponen elektronik, baterai, dan motor dari rangka</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan komponen elektronik, baterai, dan motor dari rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jalur akses terpisah bagi sub-rakitan bernilai tinggi atau berbahaya (baterai, PCB, kumparan tembaga) agar mudah diekstraksi.</p>
  <h4>Poin bahasan</h4><p>Nilai ekonomi pemulihan tembaga dan papan sirkuit; bahaya kebakaran bila baterai litium ikut tergilas mesin pencacah daur ulang; penempatan paket baterai di kompartemen pintu luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu ekstraksi komponen berisiko (baterai/kapasitor besar) ≤ 60 detik dengan alat umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan semua komponen listrik dalam satu modul terpisah dari rangka mekanis. 2. Gunakan konektor soket lepas (plug-in harness), bukan solder langsung antar-modul. 3. Sediakan pintu akses baterai bersekrup tunggal atau pengait jelas (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penyedot debu tanpa kabel, modul baterai yang bisa dilepas dengan 1 tombol tekan memudahkan penggantian baterai saat lemah sekaligus mengamankan unit saat rangka dibuang/didaur ulang. Latihan: buat diagram pemisahan 3 modul (rangka, motor, baterai) untuk sebuah kipas angin portabel.</p>
  <h4>Batas Cakupan</h4><p>Tata cara daur ulang limbah elektronik (e-waste) industri berskala besar tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan bahan berbahaya dan penandaannya di Bab 15 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menyolder atau mengelem paket baterai litium langsung di balik layar tanpa jalur lepas yang aman.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi waktu bongkar sederhana (indeks DfD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi waktu bongkar sederhana (indeks dfd).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur secara kuantitatif kemudahan bongkar produk menggunakan penjumlahan waktu aksi dasar sebelum masuk ke tahap prototipe.</p>
  <h4>Poin bahasan</h4><p>Konsep tabel waktu bongkar: lepas tutup, ganti alat, buka baut (detik/baut), lepas konektor, pisah komponen; identifikasi komponen hambatan utama (bottleneck).</p>
  <h4>Definisi &amp; notasi</h4><p>T_bongkar = Σ (n_i × t_i) + (N_alat × t_ganti_alat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan urutan langkah membongkar produk hingga ke material dasar. 2. Beri estimasi waktu standar (mis. 5 s/baut terakses, 3 s/snap-fit, 6 s/ganti alat). 3. Jumlahkan total dan periksa mana 2 langkah paling memakan waktu untuk didesain ulang (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: produk ber-6 baut sama (6 × 5 s = 30 s) + 1 konektor (4 s) + 2 snap-fit (6 s) = 40 s total bongkar. Jika sekrup tersebar dalam 3 ukuran berbeda dengan 2 kali ganti alat (12 s) dan 4 baut terhalang braket (+20 s), waktu melonjak menjadi 72 s (+80%). Latihan: hitung T_bongkar untuk membuka penutup belakang rice cooker atau kipas angin.</p>
  <h4>Batas Cakupan</h4><p>Metode waktu kerja baku industri (MTM/MOST) tingkat penuh berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan evaluatif langsung menuju modul servis di Bab 7 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim produk 'mudah didaur ulang' hanya karena bahannya PP tanpa menguji apakah pembongkaran membutuhkan waktu lebih dari 15 menit.</p>
  </details>
  <details>
  <summary><h3>E. Panduan desain snap-fit yang dapat dibuka ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada panduan desain snap-fit yang dapat dibuka ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kait plastik (cantilever snap-fit) yang kuat mengunci saat dipakai namun tetap dapat ditekan lepas tanpa patah saat servis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan snap-fit permanen (sudut pengembalian 90°) vs snap-fit lepas ulang (sudut landai 30°–45°); ruang akses jari atau ujung obeng pipih untuk menekan kait; tanda panah visual posisi tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kait lepas ulang θ_out ≈ 35°–45°; sudut pasang θ_in ≈ 25°–35°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah tutup casing perlu dibuka ulang untuk servis atau pembersihan. 2. Gunakan sudut kait landai (bukan tegak lurus 90°) agar tidak patah saat dicongkel. 3. Sediakan cekungan akses tipis dan simbol tekan/angkat di sisi casing (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tutup baterai remot atau filter penyedot debu menggunakan sudut kait ~40° dengan tekstur garis di tempat ibu jari mendorong, sehingga dapat dibuka ratusan kali tanpa retak. Latihan: sketsa perbandingan penampang kait permanen vs kait yang dapat dilepas ulang.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan lentur pangkal kait polimer (beam deflection) dirujuk ke buku Desain Plastik dan Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok DfE/DfD (Bab 4–6) menuju Maintainability Bab 7 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan kait snap-fit rapuh di celah tanpa petunjuk sehingga teknisi mematahkan casing saat membukanya pertama kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Design for Maintainability: Akses Perawatan, Modularitas, dan Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan kemudahan perawatan produk mekanikal agar waktu henti perbaikan (MTTR) singkat, modul yang sering gagal dapat diganti cepat tanpa membongkar seluruh mesin, serta kesalahan rakit ulang dapat dicegah.</p>
  <details>
  <summary><h3>A. Pengertian maintainability dan metrik MTTR serta ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengertian maintainability dan metrik mttr serta ketersediaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh kecepatan perbaikan (MTTR) terhadap ketersediaan operasional mesin sepanjang tahun.</p>
  <h4>Poin bahasan</h4><p>Mean Time To Repair (MTTR): rata-rata waktu mulai dari deteksi masalah, akses, ganti komponen, hingga uji jalan kembali; hubungan MTBF dan MTTR terhadap Ketersediaan (Availability).</p>
  <h4>Definisi &amp; notasi</h4><p>A = MTBF / (MTBF + MTTR); target mesin produksi ringan umumnya A ≥ 98%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan waktu bongkar-pasang murni dari waktu tunggu suku cadang. 2. Evaluasi nilai A dari target MTBF (Bab 3) dan estimasi MTTR (Subbab 6.D). 3. Bila produk mahal dihentikan (mesin usaha), memangkas MTTR dari 4 jam ke 30 menit sering lebih hemat daripada menaikkan MTBF drastis (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin dengan MTBF = 200 jam dan MTTR = 4 jam memiliki A = 200/204 = 98,04%. Jika desain modular memangkas MTTR menjadi 0,5 jam, A melonjak menjadi 200/200,5 = 99,75% (waktu henti turun 87,5%!). Latihan: hitung nilai A untuk mesin ber-MTBF 500 jam bila MTTR turun dari 10 jam ke 2 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen stok suku cadang dan jadwal shift teknisi pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keandalan Bab 3 dengan desain akses modul Subbab 7.B (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyusun desain yang hanya mudah dirakit di pabrik menggunakan robot tetapi membutuhkan 4 jam untuk mengganti satu seal karet di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Modularitas komponen yang sering gagal (line-replaceable unit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada modularitas komponen yang sering gagal (line-replaceable unit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan komponen aus cepat ke dalam satu modul kaset yang dapat dilepas-pasang sebagai satu kesatuan tanpa membongkar rangka utama.</p>
  <h4>Poin bahasan</h4><p>Prinsip onion design (komponen paling sering diservis berada di lapisan paling luar); batas modularitas (harga modul pengganti vs biaya jasa bongkar); pemisahan komponen umur pendek dari umur panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tata letak: urutan frekuensi servis berbanding terbalik dengan kedalaman lapisan bongkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh komponen aus cepat (filter, seal, sabuk, sikat karbon, sekering). 2. Rancang agar masing-masing dapat dicapai maksimal setelah melepas 1 panel akses. 3. Pastikan komponen umur panjang tidak menghalangi jalur keluar komponen umur pendek (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pencetak atau kompresor kecil, penempatan filter udara di balik tutup samping berkancing memungkinkan pembersihan 2 menit tanpa membuka rumah motor maupun tangki. Latihan: urutkan posisi lapisan luar-ke-dalam untuk filter, sabuk penggerak, dan poros utama pada mesin bubut mini.</p>
  <h4>Batas Cakupan</h4><p>Biaya investasi cetakan tambahan untuk arsitektur modular ditinjau seiring metode DFM Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil indeks bongkar Bab 6.D langsung ke arsitektur servis produk (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sikat karbon atau sabuk penggerak di sisi paling belakang yang menuntut pelepasan tangki air atau rangka utama untuk menggantinya.</p>
  </details>
  <details>
  <summary><h3>C. Geometri akses tangan dan perkakas pada ruang servis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada geometri akses tangan dan perkakas pada ruang servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan celah ruang bebas yang memadai agar tangan teknisi dan kunci pas dapat bekerja tanpa cedera gores atau terhalang.</p>
  <h4>Poin bahasan</h4><p>Jarak ayun kunci pas (swing arc ≥ 60° untuk kunci standar atau ruang soket ratchet); lebar bukaan akses minimal untuk satu tangan memegang baut (≈ 100–120 mm); tepi pelat akses diberi lipatan atau radius tumpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah akses minimum satu tangan pegang perkakas: ~100 mm; sudut ayun kunci pas praktis ≥ 30°–60°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simulasikan ruang gerak tangan dan panjang kunci pas di dalam model CAD (atau mock-up Buku 66). 2. Beri radius/lipatan pada seluruh tepi lubang akses pelat logam. 3. Pastikan teknisi dapat melihat baut yang sedang diputar (line-of-sight) (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut penguras oli di balik rangka baja yang hanya menyisakan ruang 25 mm di bawahnya memaksa teknisi melukai punggung tangan dan menumpahkan oli ke rangka; menggeser lubang baut ke tepi luar memberi ruang ayun kunci penuh. Latihan: periksa apakah ada ruang gerak tangan di sekitar katup pembuangan pada mesin cuci atau kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tabel antropometri ergonomis lengkap lintas populasi dirujuk ke buku Ergonomi dan Faktor Manusia.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan kemudahan servis dengan keselamatan luka sayat tepi tajam di Bab 11 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Merancang celah baut hanya berdasarkan ukuran kepala baut + 2 mm tanpa menghitung ketebalan soket dan jari manusia.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan salah pasang kembali (poka-yoke servis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencegahan salah pasang kembali (poka-yoke servis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah teknisi atau pengguna memasang kembali komponen ke arah terbalik, tertukar, atau kurang kencang setelah perawatan.</p>
  <h4>Poin bahasan</h4><p>Fitur pengunci bentuk asimetris (keying/polarizing); kode warna selang/kabel; panjang selang yang membatasi hanya bisa menjangkau port yang benar; tanda panah arah putar atau aliran fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: bila sebuah komponen simetris tetapi memiliki satu arah benar, buat dudukannya asimetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi setiap komponen lepas-pasang yang bisa terpasang terbalik (filter, tutup, konektor, sabuk). 2. Tambahkan pin panduan tak simetris atau perbedaan diameter port. 3. Cetak permanen arah aliran/putar tepat di samping komponen (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa sentrifugal kecil, membuat baut dudukan tutup berbentuk pola lubang tak simetris mencegah penutup terpasang terbalik 180° sehingga jalur hisap dan buang tidak tertukar. Latihan: rancang satu fitur poka-yoke sederhana untuk mencegah pemasangan filter udara secara terbalik.</p>
  <h4>Batas Cakupan</h4><p>Desain perangkat elektronik sensor posisi otomatis berada di luar lingkup bab mekanikal ini.</p>
  <h4>Keterkaitan</h4><p>Menurunkan risiko kegagalan Fase I (infant mortality Bab 3.B) akibat kesalahan servis ulang (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kalimat 'hati-hati jangan sampai terbalik' di buku manual untuk dua konektor listrik yang bentuknya persis sama.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik terpasang sederhana untuk mempercepat pencarian rusak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagnostik terpasang sederhana untuk mempercepat pencarian rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan indikator visual murah agar pengguna atau teknisi langsung mengetahui lokasi masalah tanpa membongkar produk.</p>
  <h4>Poin bahasan</h4><p>Jendela periksa (sight glass) oli dan filter; indikator mekanis keausan (garis batas/pin merah); titik uji tegangan atau tekanan berlabel jelas; tabel gejala–penyebab sederhana pada panel dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Target diagnostik: membedakan gangguan sederhana (macet, habis pelumas, sekering putus) dalam ≤ 2 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan 5 penyebab kerusakan/henti paling umum pada produk. 2. Rancang indikator pasif termurah untuk tiap gangguan (mis. jendela transparan, penanda arus/LED). 3. Tempatkan indikator di sisi depan yang terlihat tanpa membuka casing (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang jendela plastik bening pada bak penampung serbuk atau level oli memberi tanda visual langsung kapan waktunya dikosongkan/diisi ulang tanpa perlu membuka tutup baut. Latihan: rancang dua indikator diagnostik pasif tanpa mikrokontroler untuk sebuah kompresor angin bengkel.</p>
  <h4>Batas Cakupan</h4><p>Sistem telemetri IoT dan pemeliharaan prediktif berbasis AI dirujuk ke cabang Kontrol Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum membahas akses pelumasan dan bengkel kecil pada Bab 8 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan satu-satunya sekering pengaman di dalam casing bersekrup 8 buah tanpa label keterangan di bagian luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Akses Pelumasan, Inspeksi, dan Perbaikan di Bengkel Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan prinsip maintainability ke konteks lapangan Indonesia dan bengkel kecil: memastikan titik pelumasan dan pengurasan mudah dijangkau, inspeksi dapat dilakukan aman, serta perbaikan dapat memakai perkakas umum metrik.</p>
  <details>
  <summary><h3>A. Penempatan titik pelumasan (grease fitting) dan lubang kuras</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penempatan titik pelumasan (grease fitting) dan lubang kuras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang posisi nipple gemuk, lubang pengisian oli, dan baut pembuangan agar mudah dijangkau tanpa membongkar pelindung berat.</p>
  <h4>Poin bahasan</h4><p>Jalur pelumasan terpusat atau pipa ekstensi ke sisi luar rangka; posisi baut kuras di titik terendah bak oli tanpa mengenai kabel/pelat rangka; nampan penampung tetesan agar lantai tidak licin.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tata letak: jarak bebas ujung pompa gemuk ≥ 100 mm; sudut akses ≤ 30° terhadap sumbu nipple.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap bantalan dan roda gigi yang memerlukan pelumasan berkala. 2. Arahkan nipple gemuk menghadap sisi luar yang mudah dilihat dan dibersihkan dari debu. 3. Pastikan oli bekas mengalir lurus ke wadah penampung, bukan membasahi sabuk atau motor listrik (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan lubang pengisian gemuk bantalan belakang mesin pencacah melalui pipa pendek ke sisi luar casing membuat operator rutin melumasi tiap minggu tanpa pernah melepas penutup sabuk. Latihan: sebutkan dua risiko bila lubang penguras oli mesin diletakkan tepat di atas dudukan motor listrik.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jenis viskositas oli ISO VG dan aditif EP dibahas mendalam pada rumpun Tribologi dan Pelumasan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip aksesibilitas Bab 7.C pada rutinitas perawatan mesin mekanikal (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memasang nipple gemuk menghadap tepat ke dalam pelat rangka sehingga ujung pompa gemuk tidak dapat masuk.</p>
  </details>
  <details>
  <summary><h3>B. Akses inspeksi visual tanpa memaparkan operator ke zona bahaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada akses inspeksi visual tanpa memaparkan operator ke zona bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan celah atau jendela pemeriksaan untuk memantau sabuk, level oli, dan keausan komponen tanpa membuka pelindung saat mesin berputar.</p>
  <h4>Poin bahasan</h4><p>Jendela polikarbonat transparan tahan benturan pada tutup sabuk/rantai; kisi inspeksi berjarak aman ISO 13857; pelat inspeksi bertanda warna kontras agar mudah mendeteksi baut longgar atau kebocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kisi inspeksi: celah bukaan tidak mengizinkan jari menyentuh sabuk atau roda gigi di dalamnya (ISO 13857:2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar titik pemeriksaan mingguan (tegangan sabuk, level oli, kondisi bilah, baut pondasi). 2. Gunakan jendela transparan atau penanda visual yang aman diamati dari luar. 3. Pastikan mesin tetap memiliki prosedur penguncian daya (LOTO) saat tutup dibuka penuh (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti bagian tengah pelindung sabuk baja tertutup dengan jendela polikarbonat bening memungkinkan teknisi memeriksa retakan sabuk saat inspeksi awal tanpa membuka 6 baut pengaman. Latihan: jelaskan mengapa penggunaan kawat kasa berlubang 25 mm berjarak 30 mm dari sabuk tidak aman sebagai kisi inspeksi.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi ketahanan benturan polikarbonat khusus mesin bubut/CNC dirujuk ke standar tipe-C masing-masing mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan Bab 8 dengan jarak aman ISO 13857 pada Bab 11 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Membuat celah pengintip lebar tanpa kasa yang memicu operator memasukkan tangan saat mesin masih bergerak.</p>
  </details>
  <details>
  <summary><h3>C. Desain ramah perbaikan dengan perkakas umum metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain ramah perbaikan dengan perkakas umum metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih standar komponen dan pengencang agar mesin tetap dapat diperbaiki di bengkel umum tanpa memesan kunci khusus impor.</p>
  <h4>Poin bahasan</h4><p>Standarisasi ulir metrik ISO (M6, M8, M10, M12); penggunaan bantalan seri umum (mis. 6204, 6205) dan sabuk-V profil standar (A/B); menghindari pengencang bintang pengaman khusus atau sambungan press-fit tanpa alur penarik (puller groove).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar alat bengkel umum: kunci pas/ring 8–19 mm, obeng Phillips #2, kunci L 4–8 mm, tang snap-ring.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Audit BOM mekanikal terhadap ketersediaan komponen di toko teknik lokal. 2. Ganti baut inci atau kepala khusus dengan metrik umum. 3. Beri celah bahu atau alur pada poros agar bantalan dapat dilepas memakai puller kaki dua/tiga standar (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merancang rumah poros dengan bantalan seri 6205-2RS ber-baut pengunci M8 memberi waktu penggantian kurang dari 30 menit di bengkel desa mana pun; memakai ukuran bantalan khusus pabrikan membuat mesin menganggur berminggu-minggu menunggu impor. Latihan: periksa satu komponen mesin pertanian atau UMKM dan identifikasi satu bagian yang seharusnya memakai ukuran standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perkakas khusus (special service tools) untuk lini produksi otomotif besar.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan prinsip standarisasi DFM Buku 64 dengan daya tahan pakai jangka panjang di lapangan (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan bantalan terlalu rapat ke dinding bahu poros tanpa celah sehingga teknisi terpaksa memukulnya dengan pahat dan merusak poros.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan terhadap pemeliharaan tidak sempurna dan suku cadang alternatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketahanan terhadap pemeliharaan tidak sempurna dan suku cadang alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang toleransi dan perlindungan dasar sehingga keterlambatan pelumasan singkat atau pembersihan kasar tidak langsung memicu kerusakan fatal.</p>
  <h4>Poin bahasan</h4><p>Pemilihan bantalan tersegel ganda (2RS) dibanding terbuka pada lingkungan berdebu; penambahan penguras kondensat sederhana; penandaan batas maksimum-minimum yang jelas pada dipstick atau gelas ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan desain tangguh (robust): segel ganda + batas indikator jelas menurunkan dampak kelalaian pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi skenario pemakaian ketika jadwal servis molor 2× dari rekomendasi. 2. Gunakan bantalan tersegel pabrik (sealed-for-life) pada lokasi sulit dijangkau. 3. Beri batas pelumasan dan petunjuk visual piktogram di badan mesin (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengayak gabah di lingkungan penuh debu jauh lebih awet menggunakan bantalan 6205-2RS tertutup karet dengan pelindung debu tambahan dibanding bantalan terbuka yang harus dilumasi setiap hari. Latihan: sebutkan dua kesalahan pemeliharaan pengguna awam yang paling sering merusak pompa air rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Rekayasa eksperimen Taguchi penuh untuk desain tangguh berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kesalahan pengguna awam pada keselamatan produk Bab 14 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menulis jadwal pelumasan rumit setiap 2 jam kerja untuk produk yang ditujukan bagi operator non-teknis.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kartu perawatan satu halaman di badan mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan kartu perawatan satu halaman di badan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang stiker atau pelat instruksi perawatan ringkas yang tahan minyak dan panas agar informasi servis selalu tersedia di dekat mesin.</p>
  <h4>Poin bahasan</h4><p>Isi kartu: interval cek (harian/mingguan/bulanan), jenis pelumas/suku cadang standar (mis. Oli SAE 40, Bantalan 6205-2RS), dan tanda pengaman wajib matikan daya sebelum servis.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tata letak: ukuran huruf mudah dibaca jarak lengan (~500 mm), bahan aluminium etsa atau vinil tahan oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ringkas maksimal 5 butir perawatan paling kritis. 2. Cantumkan spesifikasi suku cadang standar lokal tanpa kode rahasia pabrikan. 3. Pasang pelat di permukaan datar terlindung dari gesekan tangan langsung (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat servis mesin kompresor kecil mencantumkan 3 poin saja: (1) buka keran buang air bawah tangki setiap hari, (2) cek kaca oli di antara garis min–maks mingguan, (3) bersihkan filter udara bulanan. Latihan: buat draf 4 butir kartu perawatan ringkas untuk mesin jahit industri atau mesin giling bumbu.</p>
  <h4>Batas Cakupan</h4><p>Penyusunan buku panduan servis lengkap 50 halaman berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok Maintainability (Bab 7–8) sebelum masuk ke kelompok Design for Safety ISO 12100 (Bab 9–15) (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menaruh informasi perawatan penting hanya di lembar kertas lepas di dalam kardus yang langsung dibuang pembeli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Design for Safety dan Kerangka Penilaian Risiko ISO 12100:2010</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metodologi resmi penilaian risiko mesin menurut ISO 12100:2010 sebelum prototipe dibuat: penetapan batas mesin, identifikasi bahaya, estimasi risiko (keparahan × peluang), serta pertimbangan penyalahgunaan yang wajar diperkirakan.</p>
  <details>
  <summary><h3>A. Tahap penetapan batas mesin (limits of the machine)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tahap penetapan batas mesin (limits of the machine).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan ruang lingkup fisik, waktu, penggunaan, dan pengguna mesin sebagai langkah pertama penilaian risiko ISO 12100:2010.</p>
  <h4>Poin bahasan</h4><p>Empat jenis batas ISO 12100:2010: batas penggunaan (intended use &amp; reasonably foreseeable misuse), batas ruang (ruang gerak dan akses), batas waktu (umur pakai &amp; interval servis), dan batas lingkungan (suhu, debu, basah).</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen awal wajib mencakup profil pengguna (teknisi terlatih vs awam) dan fase siklus hidup (rakit, operasi, servis, bongkar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan fungsi utama mesin beserta material yang boleh diproses. 2. Daftarkan penyalahgunaan yang wajar (mis. memasukkan bahan terlalu besar, menjangkau corong tanpa alat dorong). 3. Catat semua fase termasuk pembersihan dan perbaikan macet (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas mesin pencacah plastik menetapkan material hanya botol/pipa tipis (bukan logam), operator dewasa bersarung tangan tanpa bagian terjuntai, serta fase pembersihan macet wajib mematikan sumber daya. Latihan: rumuskan 2 contoh reasonably foreseeable misuse untuk mesin pemotong kertas guillotine kantor.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum nasional K3 dan perizinan operasi pabrik merujuk pada regulasi kementerian setempat.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang pembuka seluruh analisis bahaya pada Bab 10–18 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai risiko saat mesin bekerja normal sambil melupakan fase perawatan, pemasangan, dan pembersihan saat mesin macet.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi bahaya relevan dan zona bahaya sepanjang siklus hidup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi bahaya relevan dan zona bahaya sepanjang siklus hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan seluruh sumber bahaya mekanis, termal, listrik, bising, dan ergonomis menggunakan daftar periksa sistematis.</p>
  <h4>Poin bahasan</h4><p>Pengertian hazard (sumber bahaya), hazardous situation (keadaan terpapar), hazardous event (kejadian pemicu cedera), dan hazard zone (zona bahaya); pemetaan seluruh fase interaksi manusia–mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Format catatan: {Fase, Zona Bahaya, Jenis Bahaya, Kejadian Pemicu, Cedera Potensial}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tiap sub-sistem bergerak menggunakan kategori bahaya ISO 12100:2010 (himpit, potong, belit, tarik, bentur, panas, kejut listrik). 2. Tandai setiap titik di mana tangan atau pakaian operator mendekati zona tersebut. 3. Jangan melompat ke solusi sebelum seluruh daftar bahaya selesai (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin giling daging mini, zona bahaya bukan hanya ulir penggiling saat operasi, melainkan juga celah panas bodi motor dan tepi tajam pisau saat dicuci dengan tangan. Latihan: daftarkan 4 bahaya relevan pada sebuah blender rumah tangga termasuk fase pencucian pisau.</p>
  <h4>Batas Cakupan</h4><p>Analisis bahaya kimia proses industri besar (HAZOP) berada di luar lingkup buku perancangan produk mekanikal ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input untuk estimasi risiko Subbab 9.C dan latihan gergaji meja Bab 18 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan label umum 'bahaya mekanis' tanpa menjelaskan mekanisme cedera spesifik seperti jari terpotong atau rambut terbelit.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi risiko: kombinasi keparahan (S) dan peluang (P)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi risiko: kombinasi keparahan (s) dan peluang (p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tingkat risiko setiap bahaya teridentifikasi menggunakan matriks kualitatif sederhana agar prioritas tindakan desain objektif.</p>
  <h4>Poin bahasan</h4><p>Komponen risiko ISO 12100:2010: Severity of harm (S: ringan/dapat pulih, sedang, parah/cacat permanen, fatal) dan Probability of occurrence (P: paparan, peluang kejadian bahaya, serta kemungkinan menghindar cedera).</p>
  <h4>Definisi &amp; notasi</h4><p>R = S × P (contoh matriks 1–4 × 1–4 = skor 1–16; skor tinggi ≥ 9 wajib tindakan pengurangan segera).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan skala keparahan S dan peluang P yang disepakati tim sebelum menilai. 2. Nilai tiap bahaya sebelum ada tindakan mitigasi (initial risk). 3. Ulangi penilaian setelah rancangan diperbaiki untuk memperoleh residual risk (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bilah gergaji berputar terbuka, S = 4 (amputasi jari/cacat permanen) dan P = 3 (sering terjadi bila tangan tergelincir) menghasilkan R_awal = 12 (Tinggi/Tidak Diterima). Setelah dipasang pelindung bilah otomatis dan pisau belah (riving knife), P turun ke 1 sehingga R_sisa = 4 (Perlu pelengkap label &amp; alat dorong). Latihan: hitung R_awal dan R_sisa untuk permukaan knalpot genset sebelum dan sesudah diberi pelindung berlubang.</p>
  <h4>Batas Cakupan</h4><p>Skor matriks adalah alat pemeringkat internal tahap desain, bukan angka probabilitas kematian statistik aktual.</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria penentu kecukupan pengendalian risiko pada Bab 10 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan skor keparahan (S) hanya karena 'operator sudah berpengalaman' padahal keparahan luka amputasi tetap sama.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi risiko dan konsep risiko residual (residual risk)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi risiko dan konsep risiko residual (residual risk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah risiko yang tersisa setelah mitigasi desain sudah cukup rendah atau memerlukan tambahan pengamanan berlapis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan risiko awal (initial risk), risiko setelah langkah desain (designer residual risk), dan kewajiban menginformasikan risiko sisa yang tidak dapat dihilangkan sepenuhnya (mis. bilah potong aktif pada mesin gergaji).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria penerimaan: risiko tinggi tidak boleh dibiarkan; risiko residual wajib didokumentasikan beserta alasan teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau ulang seluruh baris ber-skor sedang/tinggi. 2. Pastikan pengurangan risiko mengikuti urutan hierarki Bab 10 (bukan langsung melompat ke label). 3. Jika bahaya tak dapat dieliminasi total karena fungsi kerja mesin, tuliskan panduan perlindungan sisa di buku manual (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pisau potong gergaji meja tetap harus terbuka sebagian saat memotong kayu (risiko sisa tak bisa menjadi nol); karena itu perancang menggabungkan tudung pelindung pegas, pisau belah, serta kewajiban memakai push stick dan kacamata pelindung. Latihan: bedakan antara risiko yang bisa dihilangkan total dan risiko residual pada mesin pemotong kertas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penerimaan risiko hukum oleh pengadilan produk di negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterlacakan dokumen risiko residual pada tinjauan desain Bab 20 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim mesin '100% aman bebas risiko' pada dokumentasi produk padahal masih terdapat mata pisau berputar atau energi listrik 220 V.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan umum penilaian risiko di tahap konsep</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesalahan umum penilaian risiko di tahap konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jebakan kognitif umum yang membuat perancang meremehkan potensi cedera nyata di lapangan.</p>
  <h4>Poin bahasan</h4><p>Bias 'pengguna ideal' (mengasumsikan semua orang membaca manual dan selalu waspada); mengabaikan kelelahan shift malam; menilai risiko hanya dengan satu contoh skenario terbaik; tidak menguji ulang saat desain berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip iteratif ISO 12100: setiap revisi desain yang mengubah dimensi, daya, atau pelindung wajib memicu penilaian ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Libatkan minimal satu orang di luar pembuat gambar saat memeriksa daftar bahaya. 2. Tanya: 'bagaimana anak, orang lelah, atau teknisi buru-buru bisa celaka oleh bagian ini?'. 3. Kunci tanggal revisi pada tabel penilaian risiko setiap kali desain diubah (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang perancang mengira operator tidak mungkin menyentuh roda gigi karena terhalang meja; saat meninjau bersama teknisi lapangan, terungkap operator harus merunduk ke bawah meja setiap hari untuk menyapu serbuk kayu saat mesin masih menyala. Latihan: identifikasi satu skenario salah asumsi 'pengguna ideal' pada produk rumah tangga pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Audit faktor psikologi kerja lintas organisasi dibahas pada cabang Ergonomi dan Keselamatan Kerja.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka ISO 12100:2010 Bab 9 sebelum menerapkan hierarki pengendalian Bab 10 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menutup dokumen penilaian risiko selamanya di awal proyek meski rangka mesin dan kecepatan motor sudah dinaikkan dua kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hierarki Pengendalian Bahaya Tiga Langkah (ISO 12100:2010)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi tiga langkah wajib ISO 12100:2010 (selaras dengan hierarki 5 tingkat pengendalian bahaya K3): dahulukan desain aman inheren dan substitusi, lanjutkan ke pengamanan rekayasa, dan akhiri dengan informasi penggunaan serta APD sebagai pelengkap terakhir.</p>
  <details>
  <summary><h3>A. Langkah 1: Desain aman inheren (eliminasi dan substitusi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah 1: desain aman inheren (eliminasi dan substitusi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan bahaya atau menurunkan tingkat keparahannya langsung melalui perubahan bentuk, gaya, kecepatan, atau material tanpa menambah pelindung.</p>
  <h4>Poin bahasan</h4><p>Prinsip inherently safe design: menghindari sudut/tepi tajam, mengurangi energi gerak/massa bagian bergerak, membatasi gaya jepit mekanis, memakai tegangan ekstra rendah (mis. 12/24 V) bila cukup, serta mengganti bahan beracun dengan bahan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan keefektifan tertinggi: bahaya yang tidak ada tidak pernah membutuhkan pelindung yang bisa rusak atau dilepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap bahaya ber-skor tinggi dari Bab 9. 2. Tanya apakah bentuk mekanisme, arah gerak, atau jenis penggerak bisa diubah sehingga bahaya lenyap. 3. Terapkan dulu langkah ini sebelum menggambar penutup tambahan (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih memasang pelindung logam di atas tepi pelat baja tajam berpenampang 1,5 mm, perancang melipat tepi pelat ke dalam (hemming) dan memberi radius tumpul R ≥ 2 mm sehingga bahaya sayat hilang dari bentuknya sendiri. Latihan: usulkan satu perubahan desain inheren untuk mengurangi bahaya luka bakar pada gagang tutup panci logam.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan pelipatan lembaran logam (sheet-metal bending) dirujuk ke Buku 64 dan Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan kritis terhadap kesalahan menambah pelindung di Bab 12 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Langsung menempelkan stiker 'AWAS TAJAM' padahal ujung pelat dapat dibulatkan dengan biaya nol di cetakan potong.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 2: Pengamanan rekayasa (fixed guard, interlock, dan dua tangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah 2: pengamanan rekayasa (fixed guard, interlock, dan dua tangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang penghalang fisik atau perangkat pelindung teknis ketika bahaya tidak mungkin dihilangkan melalui desain inheren.</p>
  <h4>Poin bahasan</h4><p>Tiga tipe pengaman utama: pelindung tetap (fixed guard — wajib dibuka memakai perkakas), pelindung bergerak ber-interlock (memutus daya otomatis bila dibuka), dan kendali dua tangan (two-hand control) agar kedua tangan berada di luar zona potong.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keamanan guard tetap: tidak boleh bisa dilepas hanya dengan tangan kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih fixed guard untuk area yang jarang diakses (mis. sabuk/roda gigi). 2. Pilih interlocked guard untuk area yang sering dibuka operator (mis. tutup corong blender atau pintu mesin). 3. Pastikan celah memenuhi jarak aman ISO 13857:2019 (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada blender rumah tangga atau mesin cuci bukaan depan, sakelar interlock memutus aliran listrik motor seketika saat tutup dibuka sehingga pisau/tabung tidak bisa berputar selagi tangan masuk. Latihan: tentukan apakah tutup sabuk kompresor sebaiknya memakai fixed guard atau interlocked guard, dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Perancangan rangkaian keamanan ganda Category 3/4 (ISO 13849-1) berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penerapan jarak aman Bab 11 dan mitigasi studi kasus Bab 17–18 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memasang pelindung tetap menggunakan mur kupu-kupu (wing nut) sehingga operator melepasnya dalam 5 detik dan tidak memasangnya kembali.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 3: Informasi penggunaan, rambu, dan alat pelindung diri (APD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah 3: informasi penggunaan, rambu, dan alat pelindung diri (apd).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tindakan administratif dan instruksi pemakaian hanya untuk menangani risiko sisa yang tidak dapat diatasi langkah 1 dan 2.</p>
  <h4>Poin bahasan</h4><p>Cakupan langkah 3: instruksi keselamatan dalam manual, piktogram peringatan pada badan mesin, prosedur penguncian daya (LOTO) saat servis, pelatihan operator, serta rekomendasi APD (kacamata, sarung tangan, pelindung telinga).</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi wajib: langkah 3 melengkapi langkah 1 dan 2 — tidak boleh menggantikannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tidak ada bahaya berat yang hanya ditangani label sementara pelindung fisik masih memungkinkan. 2. Gunakan bahasa singkat, tindakan positif spesifik, dan piktogram baku. 3. Cantumkan spesifikasi APD yang benar (mis. sarung tangan anti-sayat tidak dipakai di dekat poros berputar!) (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin gerinda meja, langkah 2 memasang tudung penahan percikan dan pelindung mata bening; langkah 3 menambahkan rekomendasi memakai kacamata pelindung (safety glasses) serta larangan memakai sarung tangan longgar yang dapat terseret batu gerinda. Latihan: sebutkan satu kasus di mana menyarankan 'pakai sarung tangan' justru meningkatkan risiko cedera mesin.</p>
  <h4>Batas Cakupan</h4><p>Desain rinci piktogram dan tata letak label diperdalam pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup urutan hierarki sebelum membedah bahaya mekanis spesifik di Bab 11 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan seluruh tanggung jawab keselamatan ke buku manual tebal yang jarang dibaca pembeli.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari bahaya baru yang ditimbulkan oleh alat pengaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghindari bahaya baru yang ditimbulkan oleh alat pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah pelindung atau interlock yang ditambahkan justru memicu risiko ergonomis, panas berlebih, atau upaya akal-akalan (bypassing).</p>
  <h4>Poin bahasan</h4><p>Fenomena defeating/bypassing guard: operator melumpuhkan interlock karena menghambat produktivitas atau menghalangi pandangan kerja; bahaya titik jepit baru di engsel pelindung sendiri; panas terperangkap akibat casing terlalu rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kelayakan guard: apakah operator masih bisa bekerja lancar, melihat zona kerja, dan melepas sisa bahan tanpa tergoda mematikan pengaman?</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi alur kerja nyata dengan pelindung terpasang (uji mock-up Buku 66). 2. Beri bahan bening bila visibilitas diperlukan dan lubang ventilasi aman bila motor panas. 3. Gunakan kunci pengaman atau sensor non-kontak yang tidak mudah diganjal selotip (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tutup pengaman mesin potong dibuat dari pelat besi buram yang menghalangi operator melihat garis potong, operator hampir pasti mengganjalnya agar terbuka; menggantinya dengan polikarbonat bening menjaga pandangan sekaligus keselamatan. Latihan: beri 2 alasan mengapa pekerja di bengkel sering melepas pelindung sabuk mesin.</p>
  <h4>Batas Cakupan</h4><p>Kajian perilaku keselamatan kerja mendalam dibahas pada rumpun Keselamatan dan Kesehatan Kerja.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hierarki Bab 10 dengan desain pelindung praktis Bab 11–12 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Merancang pintu pengaman berat tanpa pegangan dan tanpa jendela intip sehingga menghambat pekerjaan rutin.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemetaan bahaya ke tiga langkah pengendalian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks pemetaan bahaya ke tiga langkah pengendalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu tabel ringkas yang memperlihatkan secara jelas bagaimana setiap bahaya ditangani secara berurutan dari langkah 1 hingga 3.</p>
  <h4>Poin bahasan</h4><p>Format tabel keterlacakan: {ID Bahaya, Deskripsi, R_awal, Langkah 1 Inheren, Langkah 2 Rekayasa, Langkah 3 Info/APD, R_sisa}.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah audit: kolom Langkah 1 dan 2 tidak boleh dikosongkan tanpa alasan teknis yang dapat diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pindahkan seluruh bahaya kritis dari Bab 9 ke tabel ini. 2. Isi langkah 1 dulu, lalu 2, lalu 3 secara berurutan. 3. Hitung ulang skor R_sisa setelah ketiga langkah terpadu diterapkan (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahaya jari masuk corong mesin pencacah (R_awal = 12) → Langkah 1: corong dibuat tinggi &amp; sempit agar tidak bisa dijangkau lengan; Langkah 2: pasang interlock tutup; Langkah 3: label piktogram 'jangan masukkan tangan' &amp; wajib pakai tongkat pendorong → R_sisa = 3. Latihan: buat 2 baris matriks serupa untuk setrika listrik atau pemanas air.</p>
  <h4>Batas Cakupan</h4><p>Pelaksanaan penuh matriks pada studi kasus gergaji meja tersedia di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat audit bagi Bab 17 (Mesin Pencacah) dan Bab 18 (Gergaji Meja) (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Langsung menuliskan 'T/A' di kolom Langkah 1 dan Langkah 2 untuk semua bahaya agar cepat selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Titik Jepit, Poros Berputar, dan Permukaan Panas sebagai Bahaya Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tiga bahaya mekanis-termal paling sering muncul pada produk mesin serta memberikan acuan jarak aman antropometris ISO 13857:2019 dan batas pencegahan kontak luka bakar permukaan.</p>
  <details>
  <summary><h3>A. Titik jepit (pinch point) dan titik tarik masuk (in-running nip)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada titik jepit (pinch point) dan titik tarik masuk (in-running nip).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi seluruh lokasi di mana dua permukaan bergerak saling mendekat atau menarik benda fleksibel, jari, dan pakaian masuk.</p>
  <h4>Poin bahasan</h4><p>Jenis titik jepit: in-running nip (dua rol berputar berlawanan arah, sabuk bertemu puli, rantai bertemu sproket), titik gunting (tautan empat batang menutup), dan titik remuk (ram penekan ke landasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Celah aman penghindar jepit jari tipikal: jika tidak mungkin ≥ 100 mm bebas penuh, wajib ditutup pelindung rapat ≤ 4–6 mm sesuai jarak aman ISO 13857.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri seluruh sambungan mekanis sepanjang siklus penuh 0°–360° (selaras evaluasi Buku 48). 2. Tandai setiap pertemuan rol, sabuk-puli, dan gunting tuas. 3. Tutup dengan fixed guard atau beri jarak bebas aman (ISO 13857:2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin giling tebu atau konveyor rol, pertemuan sabuk masuk ke puli adalah in-running nip klasik yang dapat menarik sarung tangan dalam sepersekian detik; menutup sisi masuk dengan pelat penyapu (nip guard) bercelak sangat kecil atau pelindung penuh mencegah jari terseret masuk. Latihan: tandai 3 titik jepit berbeda pada sepeda atau mesin jahit.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika gaya himpit mekanisme engkol dibahas pada rumpun Kinematika dan Dinamika Mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara spesifik prinsip pengamanan rekayasa Bab 10.B (ISO 13857:2019).</p>
  <h4>Kesalahan umum</h4><p>Hanya menutup bagian atas sabuk tanpa menutup bagian bawah dan titik pertemuan puli tempat tangan sering menyentuh tanpa sengaja.</p>
  </details>
  <details>
  <summary><h3>B. Jarak aman menjangkau melewati atau melalui bukaan (ISO 13857:2019)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jarak aman menjangkau melewati atau melalui bukaan (iso 13857:2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip dasar penentuan jarak aman s_r dari pelindung atau bukaan kisi terhadap zona bahaya bagi anggota tubuh atas dan bawah.</p>
  <h4>Poin bahasan</h4><p>Cakupan ISO 13857:2019: berlaku untuk persentil ke-95 populasi dewasa dan tangan/lengan anak di atas 3 tahun; kondisi menjangkau ke atas (tinggi bahaya h ≥ 2.700 mm untuk risiko tinggi atau ≥ 2.500 mm untuk risiko rendah), melewati pagar (tinggi pelindung ≥ 1.000 mm), dan melewati bukaan kisi (tidak boleh diinterpolasi — selalu pilih nilai lebih konservatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: bila bukaan kisi memungkinkan jari atau tangan lewat, jarak s_r wajib diperbesar; bila nilai berada di antara dua baris tabel ISO, gunakan nilai yang lebih aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis akses (menjangkau lewat atas, samping, atau lewat lubang kisi). 2. Ukur ukuran celah terkecil e pada kisi/slot (dan perhatikan batas akses seluruh tubuh pada slot lebar lebih dari 180 mm atau bukaan persegi/lingkaran lebih dari 240 mm). 3. Tetapkan jarak aman s_r sesuai tabel resmi ISO 13857:2019 tanpa interpolasi (ISO 13857:2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam perancangan pagar pelindung mesin setinggi b = 1.400 mm untuk bahaya risiko rendah pada ketinggian a = 1.400 mm, acuan ISO 13857:2019 menetapkan jarak mendatar aman s_h minimal 900 mm antara pagar dan titik bahaya; jika lantai kerja memiliki pijakan/palet tambahan setinggi 300 mm, bidang acuan ikut naik sehingga perlindungan efektif berkurang! Latihan: jelaskan mengapa penambahan anak tangga atau palet kayu di dekat pagar pengaman membatalkan perhitungan jarak aman ISO 13857.</p>
  <h4>Batas Cakupan</h4><p>Selalu rujuk tabel resmi lengkap ISO 13857:2019 sebelum finalisasi gambar kerja sertifikasi industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain kisi inspeksi Bab 8.B dan studi kasus corong pencacah Bab 17 (ISO 13857:2019).</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi rata-rata antar baris tabel ISO 13857 atau mengabaikan keberadaan pijakan/palet di samping pagar mesin.</p>
  </details>
  <details>
  <summary><h3>C. Poros berputar, pasak menonjol, dan bahaya belitan (entanglement)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada poros berputar, pasak menonjol, dan bahaya belitan (entanglement).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan tonjolan pada poros dan kopling berputar agar rambut, tali, lengan baju, atau sarung tangan tidak dapat terlilit.</p>
  <h4>Poin bahasan</h4><p>Bahaya poros halus pun dapat melilit jika basah atau berminyak; bahaya besar dari baut set-screw menonjol, pasak (key) terbuka, dan baut kopling tanpa selubung; kecepatan putar berbahaya di mesin bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan desain: nol tonjolan berputar yang terbuka; gunakan selubung poros (telescopic/fixed shaft sleeve) dan baut tanam (flush headless screw).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap poros, kopling, dan spindel yang berputar selama operasi. 2. Ganti baut kepala heksagonal menonjol dengan baut kepala tanam (countersunk/socket head). 3. Pasang pelindung silinder menyeluruh di sekeliling kopling dan ujung poros bebas (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kopling flensa motor–pompa memiliki 4 kepala baut berputar di putaran 1.500 rpm; menutup seluruh kopling dengan tudung baja berbentuk U bersekrup tetap menghilangkan risiko belitan baju kerja secara tuntas. Latihan: sebutkan dua komponen pada mesin bor duduk yang berpotensi melilit rambut panjang atau tali jaket.</p>
  <h4>Batas Cakupan</h4><p>Desain kopling fleksibel untuk peredaman getaran torsional dirujuk ke rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Memperkuat daftar bahaya mekanis Bab 9.B untuk audit gergaji meja Bab 18 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menganggap poros baja licin berdiameter kecil tanpa pasak sepenuhnya aman disentuh saat sedang berputar 1.000 rpm.</p>
  </details>
  <details>
  <summary><h3>D. Permukaan panas dan perlindungan luka bakar kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada permukaan panas dan perlindungan luka bakar kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah cedera luka bakar akibat sentuhan tidak sengaja pada bodi motor, knalpot, elemen pemanas, atau pipa fluida panas.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu permukaan, jenis material (logam berkonduktivitas tinggi membakar lebih cepat dibanding plastik/kayu pada suhu sama!), serta durasi kontak; insulasi pasif dan perisai panas berjarak udara (air-gap heat shield).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep praktis: suhu permukaan pegangan logam harus tetap nyaman disentuh; komponen panas berjarak udara lebih dingin karena konveksi alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan semua komponen bersuhu di atas 55–60 °C saat beban penuh kontinu (cek uji termal prototipe Buku 66). 2. Jauhkan lokasi pegangan dan sakelar dari zona panas. 3. Pasang perisai pelindung berlubang dengan jarak udara sehingga suhu luar turun ke tingkat aman disentuh (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih melapisi langsung pipa knalpot genset dengan cat tipis, memasang pelat pelindung berjarak udara 15 mm dengan celah ventilasi membuat permukaan luar jauh lebih dingin bila tersenggol kaki pengguna. Latihan: mengapa gagang logam dan gagang plastik pada suhu 65 °C terasa sangat berbeda panasnya saat disentuh tangan selama 1 detik?</p>
  <h4>Batas Cakupan</h4><p>Tabel batas suhu sentuh resmi berdasarkan durasi kontak dan material merujuk pada standar ISO 13732-1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan derating termal Bab 1.C dengan keselamatan pengguna Bab 11 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan tombol matikan (OFF) tepat di samping rumah motor atau heater panas sehingga pengguna terpaksa melintasi zona bakar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa inspeksi cepat bahaya mekanis-termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa inspeksi cepat bahaya mekanis-termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar periksa 6 butir untuk meninjau sketsa atau model CAD awal sebelum melangkah ke pembuatan prototipe.</p>
  <h4>Poin bahasan</h4><p>Enam butir cek: titik in-running nip, titik gunting/jepit, jarak aman bukaan kisi (ISO 13857), poros/pasak/baut kopling berputar, permukaan panas lebih dari 60 °C, serta tepi tajam dan sudut burrs.</p>
  <h4>Definisi &amp; notasi</h4><p>Status biner tiap butir: Aman Desain / Wajib Guard / Perlu Revisi Bentuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tiap butir pada tampak depan, belakang, atas, dan bawah model CAD. 2. Pastikan sisi belakang mesin yang menghadap dinding tetap dilindungi jika bisa dijangkau saat perawatan. 3. Catat semua tindakan revisi sebelum cetak/fabrikasi prototipe (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan CAD mesin pengaduk adonan menemukan 4 baut kopling terbuka (Wajib Guard), 1 celah antara pengaduk dan mangkuk (Perlu Revisi Bentuk), serta 1 bodi motor panas di dekat tombol ON/OFF (Revisi tata letak). Latihan: jalankan daftar cek 6 butir ini pada satu peralatan dapur bermotor listrik.</p>
  <h4>Batas Cakupan</h4><p>Audit kebisingan dan getaran tangan-lengan jangka panjang dirujuk ke rumpun K3 dan Akustik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum mengkritik kebiasaan menambah pelindung untuk bahaya yang dapat dihilangkan oleh bentuk di Bab 12 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa sisi depan mesin pada tampilan presentasi 3D tanpa memeriksa kolong bawah dan sisi belakang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Menambahkan Pelindung untuk Bahaya yang Dapat Dihilangkan oleh Bentuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan disiplin perancangan elegan: bagaimana melihat bahaya sebagai gejala bentuk yang buruk lalu menghilangkan bahaya tersebut lewat geometri sederhana daripada menumpuk pelindung tambahan yang menambah biaya dan risiko dilepas.</p>
  <details>
  <summary><h3>A. Gejala desain reaktif: tambalan pelindung (guard patch-up)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada gejala desain reaktif: tambalan pelindung (guard patch-up).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola pemborosan biaya dan peningkatan kompleksitas ketika perancang selalu menambal masalah geometri dengan pelat penutup ekstra.</p>
  <h4>Poin bahasan</h4><p>Ciri desain reaktif: sekrup tambahan, bobot naik, ruang servis makin sempit, komponen sulit dibersihkan; perbedaan biaya siklus hidup antara menambah guard vs mengubah bentuk dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan evaluasi: setiap kali Anda merancang pelindung baru, tanyakan 1 kali 'bisakah sumber bahayanya sendiri dihapus?'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh pelindung tambahan yang direncanakan pada sketsa konsep. 2. Uji satu per satu apakah modifikasi kontur, posisi, atau orientasi komponen menghilangkan kebutuhan pelindung tersebut. 3. Pertahankan pelindung hanya untuk bahaya yang benar-benar melekat pada fungsi kerja (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan tutup plastik kecil di atas kepala baut segi enam yang menonjol di sisi pegangan pintu menambah 1 part cetak dan 1 langkah rakit; menggantinya dengan baut kepala bulat rata (carriage/button head) menghilangkan bahaya tersangkut tanpa part tambahan. Latihan: beri 1 contoh barang sehari-hari yang memiliki tutup penambal padahal masalahnya bisa diselesaikan dengan mengubah bentuk dasar.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi pengurangan jumlah part untuk biaya perakitan juga terhubung langsung dengan Buku 64 (DFA).</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara kritis Langkah 1 vs Langkah 2 dari Bab 10 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Merasa desain semakin 'profesional' semakin banyak pelat pengaman dan baut yang dipasang di badan produk.</p>
  </details>
  <details>
  <summary><h3>B. Menghilangkan titik jepit dengan geometri tertutup dan radius tumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghilangkan titik jepit dengan geometri tertutup dan radius tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kontur lengan, engsel, dan bingkai agar celah gunting berbahaya tidak pernah terbentuk selama gerakan berlangsung.</p>
  <h4>Poin bahasan</h4><p>Teknik geometri: engsel kontinu atau engsel tersembunyi (concealed hinge); mempertahankan celah selalu aman sepanjang ayunan; pemotongan sudut lancip dan pelipatan tepi pelat (flange/hem).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua strategi celah aman: selalu tertutup rapat tanpa celah masuk jari, atau selalu cukup lebar sehingga jari tidak mungkin terjepit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa posisi ekstrem buka–tutup semua tuas dan pintu produk. 2. Ubah jarak pivot atau profil tepi sehingga tidak membentuk sudut gunting yang mengecil menuju nol. 3. Beri radius tepi tumpul sejak gambar dasar (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada meja lipat besi, mengganti persilangan kaki gunting terbuka yang sering menjepit jari dengan braket penahan lengkung yang menutup celah di sepanjang sudut buka menghilangkan bahaya tanpa menambah penutup kain/plastik tambahan. Latihan: sketsa cara menghilangkan sudut tajam pada dudukan pelat penyangga kipas angin.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan lintasan engsel empat batang terperinci dibahas pada Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip bahaya titik jepit Bab 11.A dengan solusi bentuk kreatif (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Membuat celah 12 mm pada engsel penutup yang justru tepat berukuran jari manusia ketika pintu dirapatkan.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi rangka dan pelindung (enclosure as structure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada integrasi rangka dan pelindung (enclosure as structure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan fungsi penahan beban mekanis dan fungsi pelindung pengguna dalam satu cangkang terpadu agar lebih ringan, murah, dan tidak mudah dilepas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pelindung tempelan terpisah vs bodi struktural terpadu (monocoque/housing); penghematan pengencang (DFA); pencegahan operator menjalankan mesin dalam keadaan 'telanjang' tanpa pelindung.</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat ganda: jika pelindung adalah dudukan utama bantalan/panel, mesin tidak bisa dibiarkan beroperasi tanpa pelindung tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah rangka terbuka + pelindung lembaran terpisah bisa disatukan menjadi bodi pelat tekuk U-channel tertutup. 2. Pastikan akses perawatan tetap mudah lewat panel samping kecil (Bab 7). 3. Verifikasi kekakuan rangka dan ventilasi panas (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin gergaji potong besi portabel atau blender rumah tangga, bodi plastik cetak atau aluminium cor sekaligus memegang motor dan menutup seluruh elemen berputar sehingga tidak ada pelindung tipis terpisah yang mudah copot dan hilang. Latihan: identifikasi satu keuntungan keselamatan dan satu keuntungan DfE dari menggabungkan rangka dengan pelindung.</p>
  <h4>Batas Cakupan</h4><p>Biaya perkakas cetak injeksi atau stamping die ditinjau seiring metode DFM Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyatukan prinsip DFA Buku 64, DfD Bab 6, dan DfS Bab 10 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyatukan semua sisi mesin menjadi kotak tertutup mati tanpa lubang ventilasi maupun panel akses perawatan.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah arah energi, kecepatan, dan gaya menjadi aman secara alami</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengubah arah energi, kecepatan, dan gaya menjadi aman secara alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan risiko cedera dengan menggeser posisi atau membatasi gaya mekanisme penggerak alih-alih menahan akibatnya dengan pelindung tebal.</p>
  <h4>Poin bahasan</h4><p>Contoh praktis: pembatas torsi/slip clutch mekanis yang menghentikan putaran saat macet; penggunaan pegas pengaman tenaga rendah; orientasi keluaran serpihan menjauhi wajah operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi impak yang rendah dan arah lontaran menjauhi manusia memangkas drastis keparahan cedera (S).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek arah lontaran alami bila komponen pecah atau benda kerja terpental. 2. Ubah orientasi putaran atau posisi corong buang ke arah lantai/dinding kosong. 3. Tambahkan mekanisme batas torsi murah bila motor terlalu kuat untuk fungsi kerjanya (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pemotong rumput atau gerinda potong, orientasi putaran roda memandu percikan api dan serpihan ke arah bawah belakang menjauhi tubuh operator sehingga perisai pelindung dapat dibuat lebih ringkas dan efektif. Latihan: jelaskan bagaimana penggunaan kopling selip (slip clutch) melindungi motor sekaligus jari operator pada bor listrik cordless.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika kopling gesek lanjutan dibahas pada rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Langkah 1 Desain Aman Inheren Bab 10.A (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor berdaya 5× lipat lebih besar dari kebutuhan kerja tanpa pembatas torsi lalu mengandalkan pelindung plastik tipis.</p>
  </details>
  <details>
  <summary><h3>E. Latihan sebelum–sesudah: menyederhanakan pelindung pada sketsa produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan sebelum–sesudah: menyederhanakan pelindung pada sketsa produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kemampuan meninjau desain secara kritis dengan membandingkan solusi berbasis 'tambah guard' vs 'ubah bentuk dasar'.</p>
  <h4>Poin bahasan</h4><p>Kriteria penilaian: jumlah part berkurang, bobot turun, waktu rakit lebih cepat, dan risiko residual tetap sama atau lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel evaluasi perbandingan: {Aspek, Desain Awal + Guard Tambahan, Desain Ubah Bentuk, Perubahan Jumlah Part/Risiko}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih 1 mekanisme sederhana dengan 2–3 pelindung tempelan. 2. Usulkan minimal 1 perubahan bentuk dasar yang menggantikan salah satu pelindung. 3. Bandingkan part count, akses servis, dan ketahanan terhadap aksi bypass (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan posisi baut pengikat dan menekuk flensa pelat penahan sabuk menghapus 2 braket sudut dan 4 sekrup tambahan sekaligus membuat tepi luar tumpul tanpa celah tersangkut. Latihan: buat perbandingan sebelum–sesudah serupa untuk kipas pendingin belakang kompresor angin.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kewajiban fixed guard pada elemen energi tinggi seperti pisau pencacah atau puli cepat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum membahas peran terbatas label peringatan di Bab 13 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menghapus pelindung yang memang masih mutlak dibutuhkan hanya demi menurunkan jumlah komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Label Peringatan sebagai Pelengkap Terakhir, Bukan Pengganti Desain Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas efektif label peringatan dan instruksi keselamatan pada produk mekanikal, prinsip perancangan piktogram yang mudah dipahami lintas bahasa, serta pencegahan kejenuhan peringatan (warning fatigue).</p>
  <details>
  <summary><h3>A. Batas efektivitas label dan fenomena warning fatigue</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas efektivitas label dan fenomena warning fatigue.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa label peringatan sering diabaikan pengguna dan tidak dapat menggantikan perbaikan desain inheren atau pelindung fisik.</p>
  <h4>Poin bahasan</h4><p>Alasan manusia mengabaikan label: keakraban berlebihan pada produk rutin, tekanan waktu produksi, teks terlalu panjang/kecil, kontras rendah, serta terlalu banyak stiker peringatan sekaligus (warning fatigue).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan fokus: tampilkan hanya peringatan untuk risiko residual signifikan; semakin sedikit label, semakin besar peluang dibaca.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah bahaya yang hendak diberi label masih dapat diatasi oleh Bab 10.A atau 10.B. 2. Pangkas label berlebihan yang hanya bersifat 'cuci tangan' hukum. 3. Prioritaskan lokasi label tepat di dekat titik keputusan berbahaya (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan 12 stiker peringatan berbeda di bodi satu mesin pengemas membuat operator tidak membaca satu pun di antaranya; menyisakan 3 peringatan kritis tepat di corong masuk, penutup pisau, dan sakelar listrik jauh lebih efektif. Latihan: identifikasi satu produk yang mengalami warning fatigue akibat terlalu banyak teks peringatan.</p>
  <h4>Batas Cakupan</h4><p>Kajian hukum tanggung jawab produk (product liability) lintas yurisdiksi berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperjelas posisi Langkah 3 Bab 10.C dalam keseluruhan buku (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan label 'AWAS JANGAN DISENTUH' sebagai alasan membiarkan roda gigi atau terminal listrik terbuka telanjang.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi label peringatan baku (signal word, piktogram, konsekuensi, aksi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anatomi label peringatan baku (signal word, piktogram, konsekuensi, aksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur informasi peringatan yang ringkas dan dapat langsung dipahami pengguna dalam hitungan detik.</p>
  <h4>Poin bahasan</h4><p>Empat unsur label efektif (acuan praktik umum ISO 3864 / ANSI Z535): (1) kata sinyal tingkat risiko (BAHAYA / PERINGATAN / WASPADA), (2) piktogram bahaya jelas, (3) konsekuensi bila diabaikan, dan (4) tindakan penghindaran spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan warna tingkat bahaya umum: Merah (Bahaya/kematian-cacat pasti), Oranye (Peringatan/potensi cedera berat), Kuning (Waspada/cedera ringan-sedang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih kata sinyal sesuai skor keparahan Bab 9.C. 2. Gunakan simbol grafis yang jelas tanpa bergantung pada kalimat panjang. 3. Tulis tindakan konkret positif/negatif (mis. 'Matikan daya sebelum membersihkan') (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: label yang buruk berbunyi 'Hati-hati mesin berbahaya'; label yang baik memakai header oranye <code>PERINGATAN</code>, piktogram tangan di antara rol, teks <code>Risiko jari terjepit</code> dan <code>Gunakan alat pendorong. Matikan mesin sebelum servis.</code> Latihan: tulis ulang peringatan buruk 'Jangan ceroboh saat memakai!' menjadi 4 unsur lengkap untuk setrika uap.</p>
  <h4>Batas Cakupan</h4><p>Standar spesifikasi warna CMYK/Pantone penuh merujuk langsung ke dokumen resmi ISO 3864-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan informasi pada studi kasus Bab 17 dan Bab 18 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan warna merah 'BAHAYA' untuk peringatan sepele seperti 'permukaan mudah tergores' sehingga menumpulkan kewaspadaan pada bahaya nyata.</p>
  </details>
  <details>
  <summary><h3>C. Desain piktogram lintas bahasa dan kondisi pengguna Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain piktogram lintas bahasa dan kondisi pengguna indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan simbol keselamatan tetap terpahami oleh pengguna dengan beragam tingkat literasi, bahasa daerah, maupun kondisi pencahayaan redup.</p>
  <h4>Poin bahasan</h4><p>Kelebihan piktogram visual (ISO 7010) terhadap teks panjang; kejelasan kontras warna latar; larangan ikon ambigu yang bisa salah tafsir tanpa teks pendamping.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat kejelasan piktogram: minta 5 orang awam menebak arti simbol tanpa penjelasan (target ≥ 85% paham benar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan piktogram standar yang sudah umum dikenali (listrik, api/panas, pisau, kaca mata, baca manual). 2. Cetak teks dalam Bahasa Indonesia lugas bila dipasarkan lokal. 3. Uji ukuran huruf agar terbaca dari jarak kerja normal (minimal 0,5–1 m) (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menampilkan gambar pisau memotong jari di dalam segitiga kuning dengan tanda larangan merah lebih cepat memicu kehati-hatian daripada paragraf tiga kalimat berbahasa Inggris pada mesin pencacah untuk UMKM. Latihan: uji pemahaman 2 orang rekan terhadap 1 piktogram keselamatan yang ada di sekitar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Pengujian psikometri komprehensif simbol internasional berada pada bidang Ergonomi Kognitif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keberagaman pengguna awam dengan kasus khusus Bab 14 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan stiker pabrik asli berbahasa asing kecil-kecil tanpa terjemahan atau piktogram jelas untuk pengguna lokal.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan fisik label terhadap panas, minyak, air, dan gesekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketahanan fisik label terhadap panas, minyak, air, dan gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bahan dan lokasi penempelan agar informasi peringatan tidak terkelupas atau pudar sepanjang umur pakai mesin.</p>
  <h4>Poin bahasan</h4><p>Bahan label: poliester/vinil laminasi tahan UV dan oli, sablon langsung, atau pelat aluminium timbul/etsa untuk lingkungan panas dan berminyak; penempatan pada area rata terlindung dari gesekan tangan dan uap pelarut.</p>
  <h4>Definisi &amp; notasi</h4><p>Target ketahanan: informasi keselamatan tetap terbaca jelas sepanjang umur desain produk (Bab 3.E).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi paparan lingkungan label (panas lebih dari 60 °C, hujan luar ruang, cipratan minyak/sabun). 2. Hindari stiker kertas tipis atau tinta yang luntur terkena air. 3. Pertimbangkan cetakan timbul (emboss) langsung di cetakan plastik casing (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin giling bumbu basah yang dicuci setiap hari, menempelkan stiker kertas peringatan akan hancur dalam satu minggu; mencetak timbul piktogram bahaya di tutup plastik atau memakai pelat tahan karat berpaku keling jauh lebih awet. Latihan: tentukan bahan label paling sesuai untuk kompresor angin bengkel luar ruang.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji abrasi kimia label berdasarkan standar UL 969 berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan daya tahan informasi keselamatan dengan siklus hidup DfR dan lingkungan Bab 4 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan stiker peringatan tepat di atas permukaan melengkung kasar yang berpelumas sehingga lepas dalam hitungan hari.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan strategis label dekat titik bahaya (point-of-action)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penempatan strategis label dekat titik bahaya (point-of-action).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meletakkan label tepat di jalur pandang pengguna saat melakukan tindakan berisiko tinggi agar pesan muncul tepat waktu.</p>
  <h4>Poin bahasan</h4><p>Perbedaan lokasi tersembunyi (di belakang/bawah mesin) vs point-of-action (tepat di samping kait tutup, corong masuk, atau panel sekering); keterkaitan label dengan instruksi manual tertulis.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan jarak pandang: label berada di bidang yang sama dengan tangan pengguna saat hendak membuka tutup atau memasukkan bahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati posisi mata pengguna tepat sebelum potensi bahaya terjadi. 2. Tempatkan peringatan di jalur pandang alami itu tanpa menghalangi mekanisme gerak. 3. Verifikasi dalam uji mock-up Buku 66 bahwa label tidak tertutup pelindung atau debu kerja (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempatkan piktogram 'Matikan daya &amp; tunggu pisau berhenti' tepat di samping pengunci tutup corong memastikan pesan terlihat setiap kali pengguna hendak membuka mesin. Latihan: periksa posisi stiker peringatan pada satu mesin cuci atau blender dan nilai apakah posisinya sudah point-of-action.</p>
  <h4>Batas Cakupan</h4><p>Penulisan bab lengkap buku manual keselamatan produk dirujuk ke dokumentasi teknis industri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum membahas perlindungan khusus anak dan pengguna awam pada Bab 14 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan label peringatan tegangan tinggi di sisi bawah meja mesin yang hanya terlihat bila mesin dibalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Keselamatan Anak dan Pengguna Awam sebagai Kasus Khusus Design for Safety</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti persyaratan perancangan khusus ketika produk dipakai di rumah tangga atau area publik yang dapat dijangkau anak-anak dan pengguna tanpa pelatihan teknis, sehingga batas keamanan tidak boleh mengasumsikan kedisiplinan operator industri.</p>
  <details>
  <summary><h3>A. Antropometri jari anak dan jangkauan bukaan (acuan ISO 13857)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada antropometri jari anak dan jangkauan bukaan (acuan iso 13857).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan dimensi tangan/jari anak dibanding orang dewasa ketika menentukan ukuran celah pelindung dan kisi produk rumah tangga.</p>
  <h4>Poin bahasan</h4><p>Data dasar ISO 13857:2019 mencakup jangkauan anggota tubuh atas anak di atas usia 3 tahun (persentil ke-5 tinggi badan ≈ 900 mm); mengapa kisi yang aman bagi jari dewasa tetap dapat ditembus jari anak kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan cakupan: untuk anak di bawah 3 tahun diperlukan pertimbangan tambahan (seperti bahaya tersedak part kecil dan pengawasan langsung).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi apakah produk dapat diletakkan di area rumah atau ruang publik yang terjangkau anak. 2. Gunakan batas celah kisi paling ketat untuk tangan/jari anak sesuai tabel khusus ISO 13857:2019. 3. Pastikan tidak ada bagian berbahaya yang terlihat mengundang rasa ingin tahu tanpa penghalang kuat (ISO 13857:2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kisi kipas angin rumah tangga dirancang jauh lebih rapat daripada kisi kipas ventilasi pabrik tinggi agar jari anak berusia 4 tahun tidak dapat menembus bilah yang berputar. Latihan: jelaskan mengapa produk rumah tangga tidak cukup memakai acuan jarak aman pekerja pabrik dewasa saja.</p>
  <h4>Batas Cakupan</h4><p>Standar mainan anak spesifik (EN 71 / SNI ISO 8124) berada di luar lingkup buku metodologi produk mesin ini.</p>
  <h4>Keterkaitan</h4><p>Memperdalam penerapan jarak aman ISO 13857 Bab 11.B untuk lingkungan non-industri (ISO 13857:2019).</p>
  <h4>Kesalahan umum</h4><p>Menguji celah pelindung kipas atau pemanas hanya dengan jari telunjuk perancang pria dewasa.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme tahan-anak (child-resistant) dan penguncian dua aksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mekanisme tahan-anak (child-resistant) dan penguncian dua aksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tombol start, pengunci tutup, atau kompartemen bahan berbahaya agar tidak dapat dibuka atau dihidupkan secara tidak sengaja oleh anak.</p>
  <h4>Poin bahasan</h4><p>Konsep aksi ganda simultan/berurutan (mis. tekan sambil putar, geser pengunci lalu tekan pelatuk); penempatan tombol start di luar jangkauan balita; pencegahan restart otomatis setelah listrik padam.</p>
  <h4>Definisi &amp; notasi</h4><p>Target desain: membutuhkan koordinasi dua gerakan berbeda yang mudah bagi orang dewasa tetapi sulit bagi anak kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai fungsi produk yang memicu gerak cepat, panas, atau akses bahan kimia/baterai kancing. 2. Tambahkan pengunci dua aksi pada sakelar atau penutup. 3. Pastikan mesin tidak langsung menyala ulang sendiri ketika listrik kembali hidup setelah pemadaman (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotong rumput listrik atau gergaji tangan modern memakai tombol pelepas pengaman (safety lock-off button) yang wajib ditekan ibu jari sebelum pelatuk utama ditarik. Latihan: rancang satu fitur dua aksi sederhana agar tutup kompartemen baterai kancing pada perangkat rumah tangga tidak mudah dicongkel anak.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji panel sertifikasi kemasan obat tahan-anak (ISO 8317) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan bahaya kimia/baterai pada Bab 15 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Memasang satu tombol tekan besar berwarna merah menyala di posisi rendah yang sangat menggoda untuk dipencet anak kecil.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas anti-guling dan pencegahan celah jerat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada stabilitas anti-guling dan pencegahan celah jerat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan produk berdiri mantap saat ditarik, disandari, atau dioperasikan di permukaan miring ringan tanpa menimpa pengguna.</p>
  <h4>Poin bahasan</h4><p>Posisi pusat massa (center of gravity / CoG) rendah dan jejak tumpuan lebar; sudut kemiringan uji stabilitas sederhana (tan θ = setengah lebar tumpuan / tinggi CoG); penghapusan celah jerat kepala/leher atau lubang kecil penangkap jari.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut guling statis: θ_guling = arctan(b_min / (2 · h_CoG)); target umum produk lantai ≥ 10°–15°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perkirakan lokasi CoG saat produk berisi muatan penuh dan saat kosong. 2. Perlebar kaki penyangga atau letakkan komponen terberat (motor/pemberat) di bagian paling bawah. 3. Cek kabel daya agar tidak menjadi tali sandungan atau tarikan yang menggulingkan mesin (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah kipas angin berdiri memiliki alas b_min = 400 mm dan tinggi CoG h = 750 mm sehingga sudut gulingnya arctan(200/750) ≈ 14,9°. Bila alas diperkecil menjadi 260 mm tanpa pemberat, sudut jatuh turun menjadi 9,8° sehingga mudah roboh tersenggol anak. Latihan: hitung ulang sudut guling bila pemberat dasar menurunkan h_CoG menjadi 550 mm pada alas 400 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dinamika beban angin atau gempa luar ruang dirujuk ke cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri struktur dengan keselamatan pengguna awam Bab 14 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan motor berat atau tangki air di bagian paling atas rangka berkaki sempit demi menghemat luas lantai.</p>
  </details>
  <details>
  <summary><h3>D. Desain intuitif (affordance) untuk pengguna tanpa pelatihan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain intuitif (affordance) untuk pengguna tanpa pelatihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bentuk pegangan, warna kontrol, dan arah putar yang langsung terpahami secara alami agar pengguna awam tidak melakukan kesalahan fatal.</p>
  <h4>Poin bahasan</h4><p>Konsep affordance (bentuk menunjukkan cara pakai: pegangan nyaman di zona aman, bukan di dekat pisau); pemisahan tegas tombol darurat merah dari tombol fungsi hijau; penghentian putar dengan satu gerakan alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan psikologi gerak umum: geser ke atas/depan = naik/maju, putar searah jarum jam = kencang/tutup (kecuali aplikasi khusus berpenanda jelas).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri warna atau tekstur kontras pada area aman untuk dipegang. 2. Gunakan bentuk pelindung sebagai pengarah tangan alami menjauhi zona bahaya. 3. Lakukan uji coba singkat pada 3 pengguna awam tanpa instruksi lisan saat tahap mock-up (Buku 66) (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada blender atau pemanggang roti, pegangan berinsulasi halus yang mudah digenggam secara otomatis mengajak tangan pengguna mengangkat di sisi aman, bukan di sisi atas panas. Latihan: identifikasi satu produk dapur yang posisi pegangannya justru rawan membuat pengguna tersentuh bagian panas.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi interaksi layar sentuh/UI perangkat lunak berada pada cabang Ilmu Komputer/HCI.</p>
  <h4>Keterkaitan</h4><p>Mendukung prinsip poka-yoke servis Bab 7.D untuk penggunaan harian (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Memakai warna dan bentuk tombol yang persis sama antara tombol ON, OFF, dan tombol pelepas pengunci pisau.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kriteria keselamatan produk industri versus konsumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan kriteria keselamatan produk industri versus konsumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum perbedaan asumsi pengguna, tingkat pengamanan, dan toleransi kesalahan antara mesin pabrik dan produk rumah tangga.</p>
  <h4>Poin bahasan</h4><p>Perbandingan: tingkat pelatihan pengguna, pengawasan lingkungan (anak/hewan), kejelasan instruksi, kebutuhan interlock otomatis, dan toleransi perawatan tidak rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pembanding: {Dimensi, Produk Industri Terlatih, Produk Konsumen/Awam, Implikasi Desain}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan sejak awal apakah produk masuk kategori khusus bengkel profesional atau dijual bebas ke rumah tangga. 2. Jika berpotensi masuk ke rumah/UMKM mikro, terapkan standar perlindungan konsumen yang lebih ketat. 3. Dokumentasikan batas kategori pengguna pada tabel ISO 12100 Bab 9.A (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin gerinda atau pencacah mini yang awalnya dirancang untuk pabrik sering dibeli pula oleh usaha rumahan tempat anak-anak berlalu lalang; menerapkan pengaman interlock dan celah kisi rapat mencegah kecelakaan serius di lingkungan campuran. Latihan: bandingkan 3 aspek keamanan antara mesin jahit industri dan mesin jahit portabel rumahan.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi regulasi perizinan edar spesifik negara merujuk ke instansi standar nasional setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum masuk ke bahan berbahaya dan penandaan Bab 15 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan standar pengamanan hanya dengan menuliskan label 'khusus profesional' pada produk yang dijual bebas di toko daring umum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bahan Berbahaya dalam Produk, Substitusi, dan Penandaan sejak Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mengenali, mengganti, dan menandai bahan berbahaya yang mungkin terbawa dalam produk mekanikal—seperti logam berat, pelapis beracun, pelarut, baterai, dan refrigeran—sejak tahap pemilihan material dan BOM.</p>
  <details>
  <summary><h3>A. Pemetaan bahan berbahaya umum dalam produk mekanikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan bahan berbahaya umum dalam produk mekanikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kategori zat terbatas yang paling sering muncul pada cat, pelapis logam, solder, baterai, dan pelumas mesin.</p>
  <h4>Poin bahasan</h4><p>Kelompok risiko utama: logam berat (timbal/Pb pada solder lama &amp; pemberat, kadmium/Cd, merkuri/Hg, kromium heksavalen/Cr⁶⁺ pada pelapis seng lama), senyawa tahan api terbrominasi pada plastik elektronik, pelarut organik (VOC), serta baterai litium.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip screening awal: cek seluruh BOM bukan hanya bahan rangka utama, tetapi juga cat, lem, gasket, dan pelumas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar semua pemasok pelapis, lem, baterai, dan komponen elektronik pada BOM. 2. Minta Lembar Data Keselamatan (SDS) atau pernyataan bahan dari pemasok. 3. Tandai bahan berisiko tinggi agar menjadi prioritas substitusi (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sebuah pemanas air, tangki baja tampak aman namun lapisan cat anti-karat lama atau solder pipa berbasis timbal (Pb) dapat mencemari air maupun membahayakan pekerja daur ulang. Latihan: sebutkan 3 sub-komponen kecil pada mesin pencetak/perkakas listrik yang berpotensi mengandung bahan terbatas.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kimia laboratorium (XRF/GC-MS) untuk kepatuhan hukum RoHS/REACH penuh dirujuk ke lembaga uji terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan pemilihan material Bab 4 dengan pemisahan komponen berbahaya Bab 6.C (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa logam utama (baja/aluminium) dan melupakan lapisan krom, cat semprot, serta pasta solder.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi bahan berbahaya dengan alternatif lebih aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada substitusi bahan berbahaya dengan alternatif lebih aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Langkah 1 hierarki pengendalian bahaya (Bab 10.A) untuk mengganti zat beracun tanpa mengorbankan fungsi teknis utama.</p>
  <h4>Poin bahasan</h4><p>Contoh substitusi praktis: solder bebas timbal (Sn-Ag-Cu) menggantikan Sn-Pb; pelapis seng pasivasi trivalen (Cr³⁺) atau powder coating menggantikan krom heksavalen (Cr⁶⁺); cat berbahan dasar air (water-based) menggantikan pelarut organik berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kelayakan substitusi: penurunan toksisitas terbukti, kinerja korosi/mekanik memenuhi syarat derating, dan tidak menimbulkan bahaya baru (regrettable substitution).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan fungsi teknis zat lama (anti-karat, isolasi, pelumasan). 2. Cari minimal 2 alternatif komersial yang lebih rendah toksisitas. 3. Bandingkan biaya, ketersediaan lokal, dan suhu proses sebelum mengunci pilihan di gambar kerja (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti cat cair berbasis pelarut (tiner) pada rangka mesin menjadi powder coating mengurangi emisi uap berbahaya di ruang produksi sekaligus meningkatkan ketahanan gores permukaan. Latihan: sebutkan satu alasan teknis mengapa solder bebas timbal menuntut suhu solder lebih tinggi dibanding solder Sn-Pb.</p>
  <h4>Batas Cakupan</h4><p>Kajian toksikologi lingkungan mendalam berada di luar lingkup buku metodologi perancangan ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kepatuhan DfE Bab 4 dan Langkah 1 Desain Aman Inheren Bab 10.A (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu zat terlarang dengan zat baru yang belum diketahui keamanannya hanya demi lolos daftar cek singkat.</p>
  </details>
  <details>
  <summary><h3>C. Kewajiban penandaan dan komunikasi bahaya sejak gambar kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kewajiban penandaan dan komunikasi bahaya sejak gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin informasi kandungan bahan berbahaya ikut mengalir dari perancang ke lantai produksi, teknisi servis, hingga fasilitas akhir pakai.</p>
  <h4>Poin bahasan</h4><p>Catatan spesifikasi pada title block gambar CAD dan BOM; simbol larangan buang bersama sampah rumah tangga (mis. konsep penandaan WEEE untuk peralatan listrik/baterai); penandaan kompartemen baterai atau fluida bertekanan/pelumas khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan dokumentasi: setiap zat berisiko yang gagal disubstitusi wajib muncul di BOM dan di badan produk/manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan klausa bebas logam berat/zat terbatas pada dokumen pembelian bahan baku. 2. Tandai lokasi komponen berisi baterai atau kapasitor besar dengan piktogram pembuangan terpisah. 3. Pastikan manual memuat cara melepas dan menyerahkan bagian tersebut ke pengumpul limbah resmi (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada produk bor tanpa kabel, kemasan baterai diberi simbol tempat sampah disilang dan keterangan jenis kimia (<code>Li-ion</code>) agar pengguna tidak membuangnya ke tungku bakar sampah rumah tangga. Latihan: tuliskan catatan spesifikasi singkat di gambar CAD untuk meminta pemasok memakai pelapis seng bebas Cr⁶⁺.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan registrasi hukum ekspor Eropa (RoHS/REACH/WEEE) atau negara lain merujuk ke regulasi resmi berlaku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penandaan resin plastik ISO 11469 pada Bab 4.E dan label peringatan Bab 13 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan informasi jenis baterai atau fluida pelumas khusus hanya di dokumen internal pabrik tanpa menandainya pada produk akhir.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan bahaya pelepasan zat pada fase pakai dan akhir pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pertimbangan bahaya pelepasan zat pada fase pakai dan akhir pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah paparan bahan berbahaya akibat kebocoran, penguapan panas, atau penghancuran mekanis saat produk sudah tua.</p>
  <h4>Poin bahasan</h4><p>Skenario paparan nyata: oli bocor ke lantai atau tanah, uap plastik terbakar akibat korsleting listrik (pemilihan rating tahan api casing seperti konsep UL 94 V-0 untuk zona panas/listrik), dan sel baterai tertusuk saat dibongkar.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan pelindung: wadah penampung (drip tray) + pemilihan polimer tahan rambat api di sekitar terminal listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau skenario terburuk: panas berlebih, retak jatuh, dan pembuangan kasar. 2. Tambahkan baki penahan atau seal ganda untuk fluida beracun/minyak. 3. Pastikan komponen di dekat elemen listrik berdaya tinggi tidak mudah menyala dan meneteskan api (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penutup kotak terminal motor listrik pada mesin pompa atau pemanas dibuat dari polimer tahan rambat api atau logam tertutup sehingga percikan akibat hubung singkat tidak memicu kobaran api di seluruh bodi. Latihan: identifikasi satu risiko kebocoran bahan berbahaya saat sebuah mesin tua dibongkar dengan palu di tempat barang rongsokan.</p>
  <h4>Batas Cakupan</h4><p>Standar uji nyala plastik penuh (UL 94 / IEC 60695) dirujuk ke standar komponen kelistrikan terkait.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang keandalan Bab 1–2, DfD Bab 6.C, dan keselamatan kebakaran (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memilih casing plastik murah yang mudah meleleh dan terbakar untuk membungkus sakelar arus tinggi tanpa pembatas api.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa singkat bahan berbahaya tingkat konsep</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa singkat bahan berbahaya tingkat konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan saringan 5 butir untuk memastikan BOM tahap konsep bersih dari kejutan bahan berbahaya sebelum produksi.</p>
  <h4>Poin bahasan</h4><p>Lima butir cek: (1) bebas timbal/kadmium/Cr⁶⁺ pada pelapis &amp; solder; (2) SDS tersedia untuk lem/pelumas/cat; (3) baterai/PCB dapat dilepas aman (Bab 6.C); (4) penandaan kimia/pembuangan disiapkan; (5) casing sekitar listrik mempertimbangkan ketahanan api.</p>
  <h4>Definisi &amp; notasi</h4><p>Status audit: Lulus / Perlu Substitusi / Wajib Penandaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan 5 butir cek bersama pemilik BOM sebelum mengunci pemasok. 2. Catat alternatif jika ada butir berstatus 'Perlu Substitusi'. 3. Lampirkan ringkasan pada paket tinjauan desain Bab 20 (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada saringan konsep mesin pemanggang listrik, cat bodi lolos (powder coating), solder lolos (Sn-Ag-Cu), namun lem silikon di dekat pemanas berstatus 'Wajib cek SDS suhu tinggi' sebelum diuji di Buku 66. Latihan: terapkan 5 butir cek ini pada satu produk lampu darurat isi ulang.</p>
  <h4>Batas Cakupan</h4><p>Audit lingkungan pabrik pemasok (ISO 14001) berada di luar lingkup buku perancangan produk ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bahaya kimia dan lingkungan sebelum menghubungkan DfX ke FMEA di Bab 16 (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Baru memeriksa larangan bahan berbahaya setelah satu kontainer produk selesai diproduksi dan ditahan saat inspeksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Hubungan DfX dengan FMEA Tingkat Desain (DFMEA) Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan jembatan konseptual antara pendekatan DfX dan analisis mode serta efek kegagalan desain (DFMEA), agar perancang memahami bagaimana seluruh temuan keandalan dan keselamatan dikonsolidasikan ke dalam tabel prioritas tindakan.</p>
  <details>
  <summary><h3>A. Posisi DFMEA sebagai penyatu keandalan, keselamatan, dan kualitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi dfmea sebagai penyatu keandalan, keselamatan, dan kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami apa yang ditambahkan oleh DFMEA dibanding daftar periksa DfX biasa tanpa menduplikasi materi buku FMEA penuh.</p>
  <h4>Poin bahasan</h4><p>Perbedaan DFMEA (fokus desain komponen/sistem sebelum produksi) dengan PFMEA (fokus proses manufaktur); bagaimana daftar mode kegagalan (Bab 3), titik gagal tunggal (Bab 2.E), dan bahaya keselamatan (Bab 9) langsung menjadi input baris DFMEA.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur logika baris DFMEA: Komponen/Fungsi → Mode Gagal → Efek Gagal → Penyebab Mekanis → Kendali Desain Saat Ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan tabel titik gagal tunggal (Bab 2.E) dan daftar bahaya (Bab 9.B) sebagai daftar awal komponen kritis. 2. Bedakan dengan jelas antara mode gagal (mis. 'poros patah') dan efeknya (mis. 'pisau berhenti/terlepas'). 3. Catat kendali desain pencegahan vs deteksi (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pencacah, baris 'baut pengunci pisau longgar' (mode gagal) mengakibatkan 'pisau membentur dinding corong dan melontarkan serpihan logam' (efek keselamatan) akibat 'getaran tanpa mur pengunci' (penyebab). Latihan: tulis 1 rantai Fungsi → Mode Gagal → Efek → Penyebab untuk engsel pintu oven.</p>
  <h4>Batas Cakupan</h4><p>Metodologi penuh AIAG &amp; VDA FMEA (Action Priority 7 langkah) dibahas terpisah pada rumpun Manajemen Mutu dan Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1–3 dan Bab 9 dengan prioritas tindakan perbaikan Subbab 16.B (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan penyebab kegagalan ('kurang kencang') di kolom mode kegagalan sehingga analisis tidak tajam.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian Severity (S), Occurrence (O), dan Detection (D) tingkat konsep</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penilaian severity (s), occurrence (o), dan detection (d) tingkat konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami makna ketiga parameter klasik DFMEA serta jebakan penggunaan angka perkalian RPN secara membabi buta.</p>
  <h4>Poin bahasan</h4><p>Skala tipikal 1–10: Severity (S = keparahan dampak ke pengguna/fungsi), Occurrence (O = perkiraan frekuensi penyebab), Detection (D = peluang uji desain menemukan masalah sebelum dikirim ke pelanggan); rumus klasik RPN = S × O × D.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan peringatan kritis: S tinggi (9–10, terkait keselamatan) WAJIB ditangani meski nilai RPN terlihat kecil akibat O atau D rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri skor S berdasarkan efek terparah yang masuk akal. 2. Nilai O dari pengalaman lapangan atau margin derating (Bab 1). 3. Nilai D dari ketajaman uji simulasi/prototipe (Buku 66). 4. Prioritaskan baris ber-S tertinggi terlebih dahulu, baru bandingkan nilai RPN (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kasus A (cat bodi mudah lecet): S = 2, O = 8, D = 7 → RPN = 112. Kasus B (baut pengunci pisau patah mencederai operator): S = 10, O = 2, D = 5 → RPN = 100. Walau RPN Kasus B lebih rendah, Kasus B wajib diprioritaskan mutlak karena S = 10 menyangkut nyawa! Latihan: jelaskan mengapa mengandalkan RPN tunggal saja dapat membahayakan keselamatan produk.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak menggantikan panduan penilaian standar industri otomotif penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan skor S × P ISO 12100 (Bab 9.C) dengan S–O–D DFMEA (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan skor S atau D secara artifisial hanya agar angka RPN turun di bawah ambang batas 'hijau' laporan.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah keluaran DFMEA menjadi tindakan DfX konkret</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengubah keluaran dfmea menjadi tindakan dfx konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris berisiko tinggi menghasilkan perubahan desain nyata yang dapat diverifikasi, bukan sekadar menambah catatan manual.</p>
  <h4>Poin bahasan</h4><p>Arah tindakan sesuai lensa DfX: menurunkan S (redesign bentuk aman / fail-safe Bab 2 &amp; 12), menurunkan O (naikkan derating Bab 1 / poka-yoke Bab 7.D), menurunkan D (tambah indikator diagnostik Bab 7.E / rencana uji prototipe Buku 66).</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki efektivitas: menurunkan S atau O lewat desain fisik selalu lebih kuat daripada hanya menurunkan D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan temuan DFMEA prioritas tinggi. 2. Tetapkan penanggung jawab dan tenggat sebelum tanggal uji prototipe. 3. Hitung ulang S, O, D setelah revisi desain selesai dibuktikan (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baut pengunci pisau (S = 10, O = 2, D = 5), menambahkan mur pengunci nilon + pin pasak pengaman menurunkan O dari 2 ke 1 dan menambah langkah inspeksi torsi menurunkan D ke 3 (RPN turun ke 30 dengan kepastian fisik jauh lebih tinggi). Latihan: usulkan satu tindakan untuk menurunkan O pada kasus kebocoran seal pompa air.</p>
  <h4>Batas Cakupan</h4><p>Sistem manajemen pelacakan tiket PLM/ERP perusahaan berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterlacakan tindakan pada tinjauan desain Bab 20 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan tabel DFMEA lengkap berisi 40 baris tetapi tidak satu pun perubahan diterapkan ke gambar CAD.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan DFMEA awal dengan rencana uji prototipe (Buku 66)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keterkaitan dfmea awal dengan rencana uji prototipe (buku 66).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadikan daftar risiko tertinggi di DFMEA sebagai pengarah langsung pengujian apa yang wajib dijalankan pada tahap prototipe.</p>
  <h4>Poin bahasan</h4><p>Efisiensi uji berbasis risiko: alih-alih menguji semua bagian secara acak, fokuskan waktu dan biaya uji pada mode gagal ber-S atau RPN tinggi (mis. uji suhu motor, uji beban kejut pisau, uji kekuatan kait interlock).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah transisi: setiap baris risiko kritis di DFMEA harus berpasangan dengan minimal 1 skenario uji validasi di Buku 66.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring 5–10 risiko teratas dari analisis DfX/DFMEA. 2. Tulis kriteria lulus-gagal terukur untuk masing-masing uji (mis. suhu bodi ≤ 60 °C setelah 1 jam beban penuh). 3. Masukkan ke rencana uji siklus Build–Test–Refine Buku 66 (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika DFMEA menyoroti risiko macet panas pada motor pencacah berbeban berat, uji prototipe wajib mencakup uji operasi kontinu 30 menit dengan bahan uji padat sambil memantau arus dan suhu bodi motor. Latihan: tentukan 1 uji fisik spesifik untuk memvalidasi tindakan pengurangan risiko pada pintu oven panas.</p>
  <h4>Batas Cakupan</h4><p>Desain rinci alat uji dan sensor instrumen dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 65 (DfX) dengan Buku 66 (Prototipe: Build–Test–Refine) (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Membuat prototipe 3D indah lalu hanya memamerkannya di meja rapat tanpa menguji satu pun skenario gagal kritis.</p>
  </details>
  <details>
  <summary><h3>E. Kapan analisis DFMEA penuh wajib dijalankan di luar buku ini</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan analisis dfmea penuh wajib dijalankan di luar buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas kompetensi: membedakan produk mekanikal sederhana yang cukup dengan DfX ringkas vs sistem berisiko tinggi yang mewajibkan DFMEA formal tim penuh.</p>
  <h4>Poin bahasan</h4><p>Indikator wajib DFMEA formal: potensi cedera fatal/cacat berat, tekanan atau suhu tinggi, produk massal ribuan unit (biaya recall besar), teknologi baru tanpa rekam jejak, atau syarat sertifikasi otomotif/medis/penerbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan batas: buku ini membekali fondasi penyaringan awal; produk keselamatan kritis wajib melewati audit formal lintas disiplin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai skala produksi dan tingkat konsekuensi gagal produk Anda. 2. Bila memenuhi ≥ 2 indikator wajib, jadwalkan sesi DFMEA penuh dengan insinyur mutu, manufaktur, dan keselamatan. 3. Gunakan hasil Bab 1–15 sebagai bahan bacaan awal tim tersebut (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dudukan penahan ponsel meja cukup diaudit dengan daftar periksa DfX ringkas buku ini, sedangkan sistem rem kendaraan listrik atau alat medis pompa infus mutlak memerlukan DFMEA formal penuh dan sertifikasi independen. Latihan: klasifikasikan 3 produk berbeda ke kategori 'cukup DfX ringkas' atau 'wajib DFMEA formal penuh'.</p>
  <h4>Batas Cakupan</h4><p>Standar sertifikasi medis ISO 14971 dan dirgantara AS9100 berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok metode (Bab 1–16) sebelum masuk ke studi kasus terpadu Bab 17–18 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai matriks DFMEA sederhana buatan satu orang sebagai pengganti sertifikasi resmi pada peralatan berisiko nyawa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Audit DfX Mesin Pencacah Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh sumbu DfX—keandalan, lingkungan, kemudahan bongkar, perawatan, dan keamanan—pada satu produk mesin pencacah sampah organik atau plastik kecil berkapasitas bengkel UMKM.</p>
  <details>
  <summary><h3>A. Profil produk, batas mesin, dan spesifikasi target DfX</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada profil produk, batas mesin, dan spesifikasi target dfx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas penggunaan, kapasitas, lingkungan kerja, serta sasaran terukur untuk setiap sumbu DfX mesin pencacah kecil.</p>
  <h4>Poin bahasan</h4><p>Data acuan kasus: mesin pencacah ranting/botol tipis bermotor listrik 1,1 kW (1.500 rpm, transmisi sabuk-V ke poros pisau 500 rpm), kapasitas ~30–50 kg/jam, rangka baja profil &amp; bodi pelat, dipakai di UMKM outdoor beratap.</p>
  <h4>Definisi &amp; notasi</h4><p>Target awal: DF poros/motor ≤ 0,65–0,70 (rating katalog), MTTR ganti pisau ≤ 30 menit, waktu bongkar utama ≤ 10 menit, dan nol celah tangan menuju pisau saat beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan bahan yang boleh dan dilarang masuk (mis. dilarang logam/batu). 2. Tetapkan profil pengguna (pekerja UMKM non-teknis). 3. Tuliskan batas suhu ruang tropis (hingga 40 °C) dan lingkungan berdebu/lembap (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas kecepatan pisau 500 rpm dipilih agar torsi potong tinggi namun lontaran serpihan tidak seekstrem putaran 3.000 rpm; rasio puli 3:1 menurunkan rpm motor 1.500 menjadi 500 rpm sekaligus memberi efek slip sabuk bila pisau menghantam benda keras. Latihan: tuliskan 2 contoh penyalahgunaan wajar yang harus diantisipasi pada mesin pencacah ini.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketebalan dinding corong dan dimensi poros baja detail dilakukan pada tahap Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kerangka Bab 1, 3.D, dan 9.A pada satu kasus nyata (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Merancang corong dan pisau tanpa mendefinisikan apakah mesin ditujukan untuk daun kering lembut atau ranting kayu keras.</p>
  </details>
  <details>
  <summary><h3>B. Audit keandalan dan fail-safe: beban kejut, sabuk, dan interlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada audit keandalan dan fail-safe: beban kejut, sabuk, dan interlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan derating, proteksi beban lebih, dan prinsip gagal aman pada penggerak dan sistem kelistrikan mesin pencacah.</p>
  <h4>Poin bahasan</h4><p>Komponen kritis: motor 1,1 kW (risiko macet), sabuk-V (sebagai sekering mekanis slip alami), bantalan duduk (pillow block UCP 205), baut pisau (mur pengunci ganda), serta sakelar darurat (E-stop) dan interlock tutup corong.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek fail-safe: bila tutup corong dibuka atau listrik padam lalu menyala kembali, motor wajib tidak langsung berputar ulang sendiri (no-volt release).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan proteksi arus lebih (thermal overload relay / MCB) sesuai rating motor. 2. Manfaatkan sabuk-V untuk menyerap kejut saat macet mendadak. 3. Pastikan pisau dapat dihentikan aman dan tidak membuka tutup sebelum putaran berhenti (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika sebatang ranting basah menjepit pisau, sabuk-V selip dan thermal overload relay memutus arus dalam hitungan detik sehingga kumparan motor tidak terbakar (fail-passive). Pengunci baut pisau memakai mur nilon/spring washer agar tidak lepas akibat getaran. Latihan: hitung DF motor bila daya potong normal 700 W dan rating motor 1.100 W (DF = 0,64).</p>
  <h4>Batas Cakupan</h4><p>Skema pengawatan listrik kontak magnetik penuh dirujuk ke cabang Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1.B, Bab 2.C, dan Bab 16.A secara langsung (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pisau langsung ke poros motor tanpa sabuk atau pembatas torsi sehingga setiap kemacetan langsung membengkokkan poros motor.</p>
  </details>
  <details>
  <summary><h3>C. Audit keselamatan corong masuk dan jarak aman ISO 13857</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada audit keselamatan corong masuk dan jarak aman iso 13857.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi geometri corong masuk (hopper) dan pelindung sabuk untuk memastikan tangan pengguna tidak mungkin menjangkau pisau berputar.</p>
  <h4>Poin bahasan</h4><p>Titik bahaya utama: bukaan corong atas, saluran buang bawah, dan transmisi sabuk-puli samping; strategi geometri corong panjang/bersekat miring agar lengan tidak mencapai pisau; penutup sabuk fixed guard bersekrup.</p>
  <h4>Definisi &amp; notasi</h4><p>Target geometri aman: perpanjang tinggi dan belokkan sudut corong agar jarak jangkau tangan melewati bukaan memenuhi acuan aman ISO 13857:2019; sertakan tongkat pendorong kayu/plastik lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur jarak terpendek dari bibir atas corong ke ujung pisau tertinggi. 2. Jika tangan masih dapat menyentuh pisau, perpanjang leher corong atau tambahkan tirai/sekat pemandu. 3. Tutup seluruh sisi depan, belakang, dan bawah sabuk-puli dengan fixed guard (ISO 13857:2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada desain awal corong pendek setinggi 300 mm dengan mulut lebar 250 × 250 mm, lengan operator dewasa mudah mencapai pisau berjarak 300 mm! Dengan memperpanjang saluran masuk menjadi 850 mm berpenampang miring disertai penyekat fleksibel atas dan fixed guard sabuk tertutup penuh, akses tak sengaja dicegah jauh lebih baik. Latihan: jelaskan mengapa saluran keluar serpihan di bagian bawah juga harus diberi kisi atau belokan pengaman.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi sertifikasi akhir jarak bukaan mengacu pada tabel lengkap standar ISO 13857:2019 dan tipe-C terkait.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10, Bab 11.B, dan Bab 12 secara terpadu pada satu desain (ISO 13857:2019).</p>
  <h4>Kesalahan umum</h4><p>Membuat corong sangat pendek dan lebar agar 'mudah memasukkan sampah' namun membiarkan tangan berjarak satu jengkal dari pisau.</p>
  </details>
  <details>
  <summary><h3>D. Audit lingkungan (DfE) dan kemudahan bongkar (DfD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada audit lingkungan (dfe) dan kemudahan bongkar (dfd).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pemilihan material rangka, pelapisan permukaan, dan pemisahan komponen logam–plastik–elektrik saat akhir pakai.</p>
  <h4>Poin bahasan</h4><p>Dominasi tahap pakai (listrik 1,1 kW) vs material (~45 kg baja rangka &amp; bodi); pemilihan baja karbon struktural (mudah didaur ulang) tanpa cat beracun (powder coating); sambungan baut metrik untuk memisah motor dari rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Eco-Audit ringkas: 1,1 kW × 0,7 faktor beban × 1.000 jam/tahun × 5 tahun × 3,6 MJ/kWh ≈ 13.860 MJ (dominasi tahap pakai lebih dari 90% dibanding energi baja rangka ~45 × 29 ≈ 1.305 MJ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Fokuskan efisiensi lingkungan pada ketajaman pisau dan efisiensi motor (mengurangi listrik per kg cacahan). 2. Gunakan baut M8/M10 seragam untuk melepas motor, bodi corong, dan pisau tanpa las permanen antar-modul. 3. Tandai bagian kabel dan komponen listrik untuk pemisahan e-waste (Ashby, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti las permanen pada dudukan corong menjadi 6 baut M8 memungkinkan seluruh corong dibuka untuk pembersihan, pengasahan pisau, maupun daur ulang terpisah di akhir umur pakai. Latihan: hitung perbandingan energi pakai terhadap energi baja rangka bila mesin hanya dipakai 100 jam/tahun selama 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan emisi karbon aktual jaringan listrik regional mengikuti faktor emisi terbaru instansi energi setempat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung metode Bab 4, 5, dan 6 pada mesin pencacah nyata (Ashby, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran besar mengganti bodi baja dengan komposit mahal yang sulit didaur ulang padahal tahap pakai menyumbang 90%+ energi.</p>
  </details>
  <details>
  <summary><h3>E. Audit kemudahan perawatan dan perbaikan di bengkel UMKM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada audit kemudahan perawatan dan perbaikan di bengkel umkm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah pisau dapat diasah/diganti cepat, bantalan standar mudah didapat, serta pelumasan aman dilakukan pekerja lapangan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bantalan duduk standar UCP 205 (tersedia luas di toko teknik lokal); baut M8/M10/M12 seragam; nipple gemuk menghadap sisi luar; akses penuh ke ruang pisau hanya setelah membuka baut tutup corong dengan satu kunci pas 13 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Target MTTR ganti/asah pisau ≤ 30 menit memakai maksimal 2 ukuran kunci pas umum (13 mm dan 17 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simulasikan urutan langkah mengasah pisau dan mengganti sabuk-V. 2. Pastikan baut penegang sabuk dapat diputar tanpa melepas motor seluruhnya. 3. Pasang pelat instruksi perawatan 4 butir tahan air/minyak di samping corong (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan baut pengunci pisau ukuran seragam M10 dengan kepala heksagonal luar memudahkan pelepasan pisau tumpul memakai kunci ring 17 mm standar; bila lubang baut terhalang rangka, waktu servis langsung membengkak tiga kali lipat. Latihan: tuliskan 4 butir kartu perawatan ringkas untuk ditempel pada mesin pencacah ini.</p>
  <h4>Batas Cakupan</h4><p>Jadwal pengasahan pisau aktual bergantung pada kekerasan dan kadar pasir bahan uji di lapangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh kaidah Bab 7 dan Bab 8 pada kasus industri kecil Indonesia (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai baut kepala bintang ukuran khusus dan bantalan non-standar yang tidak tersedia di pasar lokal.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan keputusan revisi dan matriks audit DfX mesin pencacah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan keputusan revisi dan matriks audit dfx mesin pencacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan temuan audit Subbab 17.A–E ke dalam satu matriks keputusan siap masuk tahap gambar detail dan uji prototipe.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi perbaikan: perpanjangan corong 850 mm, fixed guard sabuk penuh, thermal overload + no-volt release, baut seragam M8/M10, bantalan UCP 205, dan pelat peringatan point-of-action.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel ringkas: {Sumbu DfX, Temuan Awal, Tindakan Revisi, Status/Bukti Uji Lanjut}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tidak ada konflik baru akibat revisi (mis. perpanjangan corong tidak boleh membuat mesin mudah terguling — cek Bab 14.C!). 2. Lampirkan rencana uji suhu dan beban macet untuk Buku 66. 3. Kunci keputusan sebelum tinjauan desain Bab 20 (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperpanjang corong meningkatkan keselamatan tangan namun menaikkan titik berat; karena itu kaki rangka diperlebar agar sudut guling tetap aman ≥ 15° dan baut pondasi dipasang di alas pelat. Latihan: identifikasi 1 potensi konflik baru lain yang harus dicek setelah memasang fixed guard sabuk tertutup penuh.</p>
  <h4>Batas Cakupan</h4><p>Dokumen manufaktur akhir dan estimasi HPP lengkap berada di Buku 64 dan Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus terpadu Bab 17 sebelum latihan fokus bahaya gergaji meja di Bab 18 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap revisi satu sumbu (keselamatan) selesai tanpa mengecek dampaknya pada stabilitas dan kemudahan servis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Latihan Menyusun Daftar Bahaya dan Mitigasi Desain Gergaji Meja Bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu latihan terstruktur menyusun penilaian risiko ISO 12100:2010 lengkap untuk salah satu mesin bengkel berisiko tertinggi—gergaji meja kayu (table saw)—mencakup kontak bilah, hentakan balik (kickback), debu, dan kontrol listrik.</p>
  <details>
  <summary><h3>A. Pemetaan batas mesin dan fase interaksi pada gergaji meja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemetaan batas mesin dan fase interaksi pada gergaji meja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara presisi batas penggunaan, bahan kerja, pengguna, dan fase operasi hingga pembersihan serbuk pada gergaji meja bengkel.</p>
  <h4>Poin bahasan</h4><p>Lingkup latihan: gergaji meja kayu portabel/bengkel berbilah Ø250 mm (10 inci), motor 1,5 kW, putaran ~4.500 rpm; fase: setup pagar (rip fence), memotong memanjang/melintang, mengganti bilah, dan membersihkan serbuk bawah meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penting: pemotongan hanya kayu/panel non-logam; penyalahgunaan wajar mencakup memotong potongan sangat sempit dengan tangan langsung atau melepas pelindung saat memotong alur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar denah atas sederhana meja gergaji beserta posisi berdiri operator. 2. Tandai zona bahaya utama (bilah atas meja, bilah bawah meja, jalur lontaran belakang, sakelar listrik). 3. Daftarkan seluruh fase di luar pemotongan normal (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: zona berbahaya paling mematikan bukan hanya di sisi depan mata pisau, tetapi juga koridor langsung di belakang bilah tempat potongan kayu dapat terlempar keras ke dada operator (kickback). Latihan: sebutkan 2 tindakan pemeliharaan rutin yang membuat operator berisiko tinggi terkena bilah saat mesin tidak tercabut dari stopkontak.</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan spesifik tipe-C gergaji meja (mis. IEC 62841-3-1 / UL 987) dirujuk bila hendak melakukan sertifikasi jual komersial.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metodologi Bab 9.A pada objek mesin nyata berenergi tinggi (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan zona belakang bilah dan hanya mencatat risiko jari menyentuh gigi gergaji.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi 6 bahaya kritis dan estimasi skor risiko awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi 6 bahaya kritis dan estimasi skor risiko awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun enam baris bahaya paling signifikan pada gergaji meja beserta skor keparahan (S), peluang (P), dan risiko awal (R_awal).</p>
  <h4>Poin bahasan</h4><p>Enam bahaya inti: (1) kontak langsung jari dengan bilah berputar, (2) lontaran balik benda kerja (kickback), (3) kontak tangan ke bilah di kolong meja, (4) restart otomatis setelah listrik padam, (5) paparan debu kayu halus &amp; bising tinggi, (6) kabel/part terkelupas akibat getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala latihan 1–4: S = 4 (amputasi/cacat permanen/kematian), P = 1–4, R_awal = S × P.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis kalimat kejadian pemicu spesifik untuk masing-masing bahaya. 2. Tentukan S dan P sebelum ada pelindung/perangkat pengaman. 3. Urutkan dari skor tertinggi ke terendah untuk prioritas mitigasi Subbab 18.C (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontak jari ke bilah memberi S = 4, P = 3 → R_awal = 12 (Kritis); kickback kayu memberi S = 4, P = 3 → R_awal = 12 (Kritis); kontak bilah bawah meja saat membersihkan serbuk memberi S = 4, P = 2 → R_awal = 8 (Tinggi). Latihan: lengkapi skor S, P, dan R_awal untuk bahaya restart otomatis listrik, debu/bising, dan kabel.</p>
  <h4>Batas Cakupan</h4><p>Nilai matriks latihan bersifat kualitatif untuk mengurutkan prioritas revisi desain.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9.B–C pada latihan studi kasus nyata (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan skor debu kayu ringan dengan bahaya amputasi langsung sehingga fokus perancangan terpecah.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi desain bertingkat: riving knife, blade guard, dan push stick</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mitigasi desain bertingkat: riving knife, blade guard, dan push stick.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kombinasi pengendalian fisik tiga langkah ISO 12100:2010 yang khusus menangani bahaya utama gergaji meja.</p>
  <h4>Poin bahasan</h4><p>Tiga pengaman mekanis utama: pisau belah (riving knife — selalu sejajar di belakang bilah agar kayu tidak menjepit sisi belakang bilah sehingga mencegah kickback), tudung pelindung bilah otomatis (floating blade guard), serta gigi anti-kickback (pawl); ditambah tongkat pendorong (push stick) dan lubang sedot debu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah gerak penting: riving knife harus ikut naik-turun dan miring bersama bilah sehingga perlindungan kickback tidak hilang saat pemotongan dangkal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang langkah 1/2 mekanis dulu (riving knife + blade guard bening + penutup bilah bawah meja). 2. Tambahkan sakelar no-volt release &amp; tombol STOP besar mudah ditekan lutut/telapak tangan. 3. Lengkapi langkah 3 berupa push stick bawaan yang punya dudukan kait di bodi meja (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika potongan kayu sempit dijepit antara bilah dan rip fence, energi putar bilah mengangkat dan melontarkan kayu hingga kecepatan tinggi; memasang riving knife setebal sedikit lebih tipis dari lebar kerf bilah menahan kedua sisi potongan tetap terpisah sehingga sumber kickback ditekan tajam. Latihan: sebutkan mengapa tudung pelindung bilah wajib dibuat dari bahan transparan seperti polikarbonat.</p>
  <h4>Batas Cakupan</h4><p>Teknologi rem elektronik aktif pendeteksi sentuhan kulit berada di luar cakupan tugas dasar ini sebagai inovasi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh hierarki Bab 10.A–C dan pencegahan bypass Bab 10.D (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memasang pisau belah yang terlalu tebal (lebih tebal dari kerf bilah) sehingga kayu justru macet atau terlalu jauh di belakang bilah.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi risiko residual dan instruksi pengguna wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi risiko residual dan instruksi pengguna wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kembali skor risiko sisa (R_sisa) setelah mitigasi terpasang serta merumuskan informasi penggunaan minimum yang jujur.</p>
  <h4>Poin bahasan</h4><p>Mengapa risiko residual gergaji meja tidak pernah nol; isi label point-of-action (jauhkan tubuh dari jalur belakang bilah, gunakan push stick, cabut listrik sebelum ganti bilah); rekomendasi APD (kacamata, pelindung telinga, masker debu — dan larangan sarung tangan longgar dekat bilah!).</p>
  <h4>Definisi &amp; notasi</h4><p>Format akhir: {ID Bahaya, R_awal, Ringkasan Mitigasi, R_sisa, Catatan Risiko Sisa/APD}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung ulang skor P setelah pengaman terpasang (ingat: S tetap 4 untuk amputasi!). 2. Pastikan push stick dan prosedur ganti bilah dijelaskan jelas dengan piktogram. 3. Verifikasi tidak ada instruksi yang bertentangan (mis. menyuruh pakai sarung tangan tebal di dekat gigi gergaji) (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah blade guard bening, riving knife, anti-kickback pawl, dan push stick disediakan, peluang kontak jari (P) turun dari 3 ke 1 sehingga R_sisa = 4×1 = 4 (tetap ditandai risiko residual wajib label &amp; APD). Latihan: tulis 3 kalimat label peringatan point-of-action tepat di permukaan depan meja gergaji.</p>
  <h4>Batas Cakupan</h4><p>Penyusunan SOP bengkel kayu dan pelatihan K3 operator berada pada domain manajemen bengkel.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan ISO 12100 Bab 9.D dan Bab 13 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan skor keparahan (S) amputasi dari 4 menjadi 1 pada tabel risiko sisa seolah-olah luka akibat bilah tidak lagi parah.</p>
  </details>
  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri hasil latihan daftar bahaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rubrik pemeriksaan mandiri hasil latihan daftar bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kriteria evaluasi 5 butir agar pembaca atau pengajar dapat menilai mutu tabel risiko gergaji meja yang dihasilkan.</p>
  <h4>Poin bahasan</h4><p>Lima kriteria: (1) mencakup minimal 3 fase termasuk setup dan bersih-bersih; (2) semua 6 bahaya kritis teridentifikasi dengan mekanisme jelas; (3) S tidak diturunkan tanpa menghilangkan sumber energi; (4) urutan mitigasi mendahulukan rekayasa fisik sebelum label/APD; (5) larangan sarung tangan dekat poros/bilah tercantum tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala penilaian per kriteria: 0 (belum ada), 1 (sebagian), 2 (lengkap &amp; spesifik); target lulus ≥ 8/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tukar tabel bahaya Anda dengan satu rekan bila bekerja dalam tim. 2. Beri skor tiap kriteria berdasarkan bukti tertulis pada tabel. 3. Perbaiki segera setiap kriteria yang bernilai 0 atau 1 (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah tabel yang hanya memuat bahaya 'kena gergaji' tanpa kickback, tanpa pembersihan serbuk bawah meja, dan langsung menyarankan 'hati-hati &amp; pakai sarung tangan' akan mendapat skor rendah (≤ 3/10) dan wajib diulang. Latihan: nilai tabel buatan Anda sendiri di Subbab 18.B–D menggunakan rubrik 5 butir ini.</p>
  <h4>Batas Cakupan</h4><p>Rubrik ini adalah alat belajar konseptual, bukan instrumen audit sertifikasi resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan keselamatan Bab 18 sebelum masuk ke manajemen trade-off antar-sumbu DfX di Bab 19 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menilai hasil sendiri secara longgar tanpa memeriksa apakah bahaya non-operasi (membersihkan/ganti bilah) sudah masuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Trade-Off Antar-Sasaran DfX: Keandalan, Lingkungan, Biaya, dan Keamanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengambil keputusan rekayasa secara transparan ketika sumbu-sumbu DfX saling bertentangan—seperti tambahan bobot keamanan vs target ringan DfE, atau modularitas servis vs biaya cetakan—menggunakan matriks keputusan berbobot.</p>
  <details>
  <summary><h3>A. Memetakan konflik klasik antar-sumbu DfX</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memetakan konflik klasik antar-sumbu dfx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali empat benturan desain yang paling sering terjadi dalam proyek produk mekanikal agar tim mengantisipasinya sejak awal.</p>
  <h4>Poin bahasan</h4><p>Konflik umum: (1) Derating kuat / guard baja (DfR &amp; DfS) menaikkan massa dan embodied energy (DfE) serta biaya; (2) Modularitas baut lepas (DfD/Maintainability) menambah part count dibanding las/snap-fit permanen (DFA Buku 64); (3) Insulasi rapat anti-sentuh (DfS) menjebak panas motor (DfR termal); (4) Bahan daur ulang murah (DfE) dapat memiliki variasi kekuatan lebih besar (DfR).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tidak tertulis: tidak ada keputusan desain yang bisa ditukar dengan menurunkan batas keselamatan kritis (DfS wajib di atas batas minimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar semua konflik nyata yang muncul di proyek Anda. 2. Pisahkan syarat wajib (must-have/regulasi keselamatan) dari kriteria optimasi (want/bobot nilai). 3. Cari solusi kreatif 'menang-menang' (mis. rangka merangkap pelindung Bab 12.C) sebelum berkompromi (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing pompa yang ditutup rapat tanpa lubang ventilasi memperbaiki keamanan jari (DfS) namun menaikkan suhu motor 20 °C sehingga umur isolasi turun (DfR); solusi menang-menang adalah menambahkan sirip kisi ventilasi sempit berjarak aman ISO 13857. Latihan: sebutkan satu konflik antara DfD dan DFA yang mungkin muncul pada blender rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Optimasi matematika multi-objektif Pareto lanjutan berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan ketegangan alami antara Bab 1–18 ke dalam metode keputusan objektif Subbab 19.B (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim berdebat tanpa akhir soal biaya vs lingkungan tanpa pernah memisahkan batas keselamatan wajib.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun matriks keputusan berbobot untuk alternatif DfX</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyusun matriks keputusan berbobot untuk alternatif dfx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan 2–3 konsep desain secara kuantitatif menggunakan bobot kriteria yang disepakati bersama sebelum memilih pemenang.</p>
  <h4>Poin bahasan</h4><p>Struktur matriks (Ullman/Pugh berbobot): kriteria wajib lolos/gagal (pass/fail safety gate) terlebih dahulu; kriteria terukur (keandalan, energi siklus hidup, waktu bongkar/servis, biaya produksi, ergonomi); bobot total = 100%; skor 1–5; total tertimbang Σ(w_i × s_i).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor Total_j = Σ (w_i × s_{i,j}) dengan Σ w_i = 1,00.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring dulu semua kandidat lewat gerbang wajib keselamatan dan fungsi dasar (kandidat gagal langsung gugur). 2. Tetapkan bobot w_i bersama tim/pemangku kepentingan. 3. Beri skor tiap kandidat berdasarkan angka terhitung (bukan opini). 4. Hitung total tertimbang dan periksa alasan selisih skornya (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan Konsep A (murah, baut campuran, pelindung tipis) vs Konsep B (rangka terpadu, baut seragam M8, motor efisiensi tinggi): misal bobot Keandalan 0,30, Lingkungan/Pakai 0,25, Servis/DfD 0,20, Biaya 0,25. Jika A mendapat skor (3, 3, 2, 5) → 0,90+0,75+0,40+1,25 = 3,30; dan B mendapat (4, 4, 4, 3) → 1,20+1,00+0,80+0,75 = 3,75; maka Konsep B unggul jelas. Latihan: hitung ulang pemenang bila bobot Biaya dinaikkan menjadi 0,50 dan bobot lainnya dibagi rata (masing-masing ≈ 0,167).</p>
  <h4>Batas Cakupan</h4><p>Metode perbandingan konsep dasar matriks Pugh awal sudah dikenalkan pada rumpun pemilihan konsep sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat keputusan objektif untuk dokumentasi tinjauan desain Bab 20 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka bobot setelah skor dihitung agar konsep favorit pimpinan proyek terlihat menang.</p>
  </details>
  <details>
  <summary><h3>C. Uji sensitivitas sederhana untuk menguji ketangguhan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji sensitivitas sederhana untuk menguji ketangguhan keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah kandidat pemenang tetap unggul ketika asumsi bobot atau harga berubah sedikit dalam rentang wajar.</p>
  <h4>Poin bahasan</h4><p>Perubahan bobot ±10% pada kriteria paling sensitif (mis. biaya material atau energi listrik); perbandingan skor dekat (selisih ≤ 0,15 dianggap seri dan perlu verifikasi prototipe Buku 66).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan tangguh (robust): pemenang tidak langsung berbalik akibat pergeseran kecil asumsi bobot.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi 1–2 kriteria dengan ketidakpastian data terbesar. 2. Geser bobotnya naik dan turun ±10% (sesuaikan bobot lain agar jumlah tetap 100%). 3. Amati apakah peringkat 1 berubah. 4. Bila peringkat berbalik, kumpulkan data uji tambahan sebelum mengunci desain (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Subbab 19.B (A = 3,30 vs B = 3,75), selisih 0,45 cukup lebar; meski bobot biaya dinaikkan dari 0,25 ke 0,35 (sementara lingkungan turun ke 0,15), A menjadi 3,50 dan B tetap 3,65 (B masih unggul!). Latihan: cari pada berapa persen bobot Biaya nilai A dan B tepat seri (skor imbang).</p>
  <h4>Batas Cakupan</h4><p>Simulasi Monte Carlo distribusi bobot acak berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi objektivitas matriks Subbab 19.B sebelum diserahkan ke tinjauan desain (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan jutaan rupiah investasi cetakan hanya berdasarkan selisih skor 0,02 tanpa menguji sensitivitas asumsinya.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga batas non-kompromi keselamatan dan regulasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjaga batas non-kompromi keselamatan dan regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan tegas mana saja parameter yang tidak boleh diperdagangkan (non-negotiable) dengan penghematan biaya atau bobot.</p>
  <h4>Poin bahasan</h4><p>Perbedaan syarat batas mutlak (safety, bahan terlarang, standar listrik/mekanis wajib) vs sasaran preferensi (bobot ringan, estetika, bonus kecepatan servis); bahaya mencampur keduanya dalam satu skor rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah: skor rendah pada keselamatan tidak dapat ditebus oleh skor 5/5 pada harga murah atau desain tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan semua syarat wajib keselamatan dan hukum di bagian atas matriks sebagai gerbang Pass/Fail. 2. Gugurkan atau revisi paksa setiap konsep berstatus Fail sebelum dihitung skornya. 3. Dokumentasikan setiap keputusan penolakan konsep murah berisiko tinggi (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghilangkan sakelar interlock tutup mesin pencacah menghemat biaya Rp25.000/unit namun membuat produk gagal gerbang keselamatan; oleh karena itu opsi tersebut dilarang masuk perbandingan skor biaya. Latihan: pilih 3 syarat wajib non-kompromi untuk desain ketel pemanas air listrik.</p>
  <h4>Batas Cakupan</h4><p>Penafsiran klausul hukum produk spesifik negara merujuk pada konsultan regulasi atau badan standar nasional.</p>
  <h4>Keterkaitan</h4><p>Menegaskan hierarki keselamatan Bab 9–14 di dalam kerangka keputusan bisnis (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan 'keamanan' hanya sebagai bobot kecil 10% di dalam matriks sehingga desain berbahaya tetap menang karena murah.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan naratif keputusan trade-off untuk pemangku kepentingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan naratif keputusan trade-off untuk pemangku kepentingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis justifikasi satu paragraf padat yang menjelaskan apa yang dipilih, apa yang dikorbankan, dan mengapa pilihan itu paling masuk akal.</p>
  <h4>Poin bahasan</h4><p>Tiga komponen narasi keputusan: pilihan final, bukti kuantitatif utama (DF, MTTR, Eco-Audit, R_sisa), dan catatan pengorbanan sadar (mis. sedikit lebih berat/mahal demi keselamatan dan umur pakai).</p>
  <h4>Definisi &amp; notasi</h4><p>Target kejelasan: satu paragraf ≤ 120 kata yang dapat langsung dibaca manajer maupun insinyur baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebutkan angka kunci perbandingan Konsep A vs B. 2. Jelaskan risiko yang diterima dan rencana pemantauannya pada uji prototipe. 3. Lampirkan bersama matriks Subbab 19.B ke paket dokumentasi Bab 20 (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Konsep B dipilih (skor 3,75 vs 3,30) karena meski lebih mahal Rp65.000/unit, rangka terpadu dan motor efisien memangkas energi pakai ~18%, menurunkan MTTR ganti pisau menjadi ≤ 30 menit, serta lulus batas keselamatan corong dan interlock. Kenaikan biaya awal ditutup oleh penghematan klaim garansi dan biaya listrik selama tahun pertama.' Latihan: tulis satu paragraf serupa untuk keputusan mengganti plastik daur ulang ke polimer murni pada dudukan motor.</p>
  <h4>Batas Cakupan</h4><p>Format slide presentasi bisnis eksekutif berada di luar cakupan bab teknis ini.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis Bab 19 dan langsung menyambungkannya ke dokumentasi akhir Bab 20 (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan keputusan desain hanya dengan kalimat 'Konsep B dirasa lebih bagus dan mantap' tanpa bukti angka maupun catatan pengorbanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Dokumentasi Keputusan DfX, Tinjauan Desain (Buku 69), dan Daftar Cek Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh hasil kerja DfX ke dalam paket bukti terstruktur yang siap diperiksa pada Tinjauan Desain (Buku 69) dan langsung menjadi acuan uji prototipe pada Buku 66.</p>
  <details>
  <summary><h3>A. Arsitektur paket bukti DfX untuk tinjauan desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada arsitektur paket bukti dfx untuk tinjauan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar dokumen ringkas yang wajib dibawa perancang saat memaparkan kesiapan DfX di hadapan tim tinjauan desain.</p>
  <h4>Poin bahasan</h4><p>Enam komponen paket bukti: (1) tabel asumsi derating &amp; SPOF (Bab 1–2), (2) blok target keandalan &amp; mission profile (Bab 3), (3) lembar Eco-Audit &amp; peta DfD (Bab 4–6), (4) peta akses servis/pelumasan (Bab 7–8), (5) matriks risiko ISO 12100 &amp; jarak aman ISO 13857 (Bab 9–15), (6) ringkasan DFMEA &amp; matriks trade-off (Bab 16 &amp; 19).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip satu sumber kebenaran: setiap angka di ringkasan harus merujuk ke versi gambar CAD dan tanggal revisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri nomor dokumen, versi revisi, dan tanggal pembuatan pada seluruh tabel. 2. Pastikan tidak ada sel angka yang saling bertentangan antar-lampiran (mis. daya motor di tabel derating berbeda dengan Eco-Audit). 3. Simpan dalam satu folder arsip proyek bersama file CAD (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketidakcocokan sederhana seperti menulis motor 0,75 kW pada lembar DfE tetapi memakai motor 1,1 kW pada tabel derating langsung memicu penundaan persetujuan tinjauan desain. Latihan: periksa apakah 6 komponen paket bukti tersebut sudah terisi untuk studi kasus pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tata cara rapat dan struktur organisasi tinjauan desain dibahas penuh pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan serah terima terstruktur dari Buku 65 ke Buku 69 dan Buku 66 (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Membawa puluhan lembar PDF lepas tanpa penomoran revisi maupun indeks ringkasan utama.</p>
  </details>
  <details>
  <summary><h3>B. Ketertelusuran keputusan dan log perubahan (change log)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ketertelusuran keputusan dan log perubahan (change log).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat alasan setiap perubahan besar terkait keandalan, lingkungan, atau keamanan agar tidak dibatalkan secara tidak sengaja di iterasi berikut.</p>
  <h4>Poin bahasan</h4><p>Isi log perubahan DfX: ID item, tanggal, apa yang diubah, alasan (mis. menghilangkan titik jepit / memperbaiki DF), dampak pada biaya/bobot/risiko, dan nama peninjau.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah: keputusan keselamatan yang pernah diputuskan tidak boleh dicabut tanpa tinjauan risiko ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat 1 tabel log sederhana di awal folder dokumentasi DfX. 2. Tambahkan 1 baris setiap kali ukuran komponen, material, atau pelindung diubah. 3. Pastikan semua pembaruan segera disinkronkan ke gambar CAD dan BOM (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan log <code>DX-04: corong diperpanjang dari 300 mm ke 850 mm (2026-12-23) untuk memenuhi pencegahan jangkauan tangan ISO 13857; bobot naik +3,5 kg; wajib cek ulang sudut guling</code>. Catatan ini mencegah tim biaya memangkas kembali panjang corong demi hemat pelat! Latihan: tulis 2 baris log perubahan untuk kasus gergaji meja Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan sistem kendali versi perangkat lunak PLM penuh berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin iteratif penilaian risiko ISO 12100 Bab 9.E (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menghapus alasan perubahan desain di tengah proyek sehingga tim baru mengulangi kesalahan berbahaya yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Mengemas asumsi terbuka dan risiko residual untuk tahap berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengemas asumsi terbuka dan risiko residual untuk tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan secara jujur hal yang sudah terverifikasi di atas kertas dari hal yang masih menunggu uji fisik pada tahap prototipe (Buku 66).</p>
  <h4>Poin bahasan</h4><p>Daftar item terbuka (open issues): estimasi suhu ruang motor, kekuatan aktual kait snap-fit hasil cetak, kejelasan piktogram di mata pengguna awam, dan stabilitas aktual di lantai tidak rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan status warna: Hijau (Terverifikasi), Kuning (Menunggu Uji Prototipe Buku 66), Merah (Wajib Revisi Sebelum Prototipe).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri status jelas pada setiap klaim penting. 2. Pasangkan setiap status Kuning dengan skenario uji spesifik dan kriteria lulus-gagal. 3. Dilarang meloloskan produk ke produksi massal selama masih ada item status Merah atau Kuning kritis (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panjang corong 850 mm berstatus Hijau (geometri CAD jelas), suhu permukaan casing motor setelah 1 jam beban penuh berstatus Kuning (wajib diukur termometer saat prototipe Buku 66), sedangkan kopling terbuka tanpa tudung berstatus Merah (wajib ditutup sebelum uji jalan pertama!). Latihan: beri status Hijau/Kuning/Merah untuk 3 item dari studi kasus mesin pencacah Bab 17.</p>
  <h4>Batas Cakupan</h4><p>Keputusan rilis produksi akhir (gate release) berada pada prosedur manajemen proyek Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 65 secara langsung dengan siklus Build–Test–Refine Buku 66 (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan seluruh item sebagai 'Aman / Selesai' padahal suhu, getaran, dan keausan belum pernah diuji pada benda nyata.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan informasi keselamatan dan perawatan untuk tim dokumentasi teknis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menyiapkan informasi keselamatan dan perawatan untuk tim dokumentasi teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meneruskan daftar risiko residual, interval servis, kode suku cadang standar, dan piktogram wajib kepada penyusun buku manual dan kemasan.</p>
  <h4>Poin bahasan</h4><p>Isi paket serah terima manual: batas penggunaan &amp; larangan tegas, daftar APD wajib (beserta larangan APD berbahaya seperti sarung tangan dekat poros berputar), urutan LOTO sebelum servis, tabel suku cadang standar (bantalan/sabuk/oli), dan panduan daur ulang/baterai akhir pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Format serah terima: daftar terstruktur tanpa jargon internal CAD agar mudah diterjemahkan ke bahasa pengguna akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh catatan Langkah 3 dari matriks risiko Bab 10.E dan kartu servis Bab 8.E. 2. Pastikan kode suku cadang memakai kode pasar standar (mis. 6205-2RS, V-belt A-42). 3. Minta perancang meninjau ulang draf akhir buku manual sebelum dicetak (ISO 12100:2010).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instruksi ganti pisau mesin pencacah tidak hanya menulis 'lepas pisau', melainkan 'cabut steker daya → tunggu bilah berhenti penuh → buka 6 baut M8 dengan kunci 13 mm → pasang sarung tangan anti-sayat → lepas baut pisau M10 dengan kunci 17 mm'. Latihan: tulis 4 langkah aman singkat untuk membersihkan bagian dalam blender rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Desain grafis tata letak percetakan buku panduan pengguna dirujuk ke tim komunikasi teknis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 8, 13, 14, dan 15 menjadi dokumen hilir yang bernilai nyata (ISO 12100:2010).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim pemasaran menulis buku manual tanpa meninjau daftar risiko residual dari tim teknik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar cek audit akhir DfX (12 butir) sebelum tinjauan desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar cek audit akhir dfx (12 butir) sebelum tinjauan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan satu instrumen kendali mutu akhir mencakup seluruh sumbu keandalan, lingkungan, bongkar/servis, dan keamanan.</p>
  <h4>Poin bahasan</h4><p>Empat blok 12 butir: (1) Keandalan — DF kritis terhitung, SPOF/fail-safe dipetakan, klaim umur berlabel estimasi; (2) Lingkungan &amp; DfD — Eco-Audit 5 tahap, mono-material &amp; tanda ISO 11469, sambungan beda material dapat dilepas; (3) Maintainability — komponen aus di lapisan luar, perkakas umum metrik, titik pelumasan/inspeksi aman; (4) Keamanan — batas &amp; matriks risiko ISO 12100, jarak aman ISO 13857 &amp; bahan berbahaya tertandai, label/manual sebagai pelengkap terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Penilaian biner per butir (Lulus / Perlu Revisi) beserta rujukan nomor lampiran bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Centang Lulus hanya bila bukti tertulis atau perhitungan nyata tersedia. 2. Perbaiki segera setiap butir berstatus Perlu Revisi sebelum rapat Buku 69. 3. Tanda tangani tanggal audit beserta catatan item Kuning untuk uji prototipe Buku 66 (Ullman, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada audit akhir mesin pencacah Bab 17, 10 butir Lulus penuh dan 2 butir Kuning (uji suhu motor aktual dan uji jangkauan pengguna awam pada mock-up) diteruskan sebagai agenda utama uji prototipe. Latihan: jalankan 12 butir audit ini pada satu produk mekanikal sederhana yang sedang Anda rancang atau pelajari.</p>
  <h4>Batas Cakupan</h4><p>Daftar cek 12 butir ini tidak menggantikan sertifikasi resmi lembaga uji nasional maupun internasional.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh isi Bab 1–20 ke dalam satu lembar kerja siap pakai (Ullman, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengisi daftar cek secara terburu-buru di pagi hari menjelang rapat tinjauan tanpa melampirkan satu pun bukti hitung.</p>
  </details>
  <details>
  <summary><h3>F. Peta langkah lanjut menuju Prototipe (Buku 66) dan Tinjauan Desain (Buku 69)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta langkah lanjut menuju prototipe (buku 66) dan tinjauan desain (buku 69).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan pencapaian Buku 65 secara utuh dalam rangkaian seri Metodologi Perancangan Produk agar pembaca siap melangkah ke tahap berikutnya.</p>
  <h4>Poin bahasan</h4><p>Alur berurutan seri: Buku 64 (DFM/DFA — mudah dibuat &amp; dirakit) → Buku 65 (DfX — andal, ramah lingkungan, aman &amp; mudah dirawat) → Buku 66 (Prototipe: mock-up, 3D printing, siklus Build–Test–Refine) → Buku 69 (Tinjauan Desain formal).</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran siap serah terima: paket bukti DfX + daftar item Kuning untuk diuji fisik pada prototipe.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil daftar item Kuning dari Bab 20.C sebagai daftar eksperimen utama Buku 66. 2. Gunakan mock-up murah dulu untuk menguji akses servis, posisi pegangan, dan jarak aman pelindung sebelum mencetak/mengelas prototipe mahal. 3. Kembali perbarui log perubahan DfX setiap selesai satu siklus pengujian prototipe (Ulrich dkk., 2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum mengelas corong baja 850 mm untuk mesin pencacah Bab 17, membuat mock-up karton tebal seharga Rp20.000 dalam 1 jam sudah cukup untuk menguji apakah tangan pekerja bisa menjangkau pisau dan apakah tinggi corong nyaman saat memasukkan ranting. Latihan: sebutkan satu komponen dari proyek Anda yang sebaiknya diuji lewat mock-up murah terlebih dahulu sebelum difabrikasi logam.</p>
  <h4>Batas Cakupan</h4><p>Panduan rinci pemilihan mesin 3D printing dan material filamen dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 65 dan menyambungkannya secara mulus ke Buku 66 dan Buku 69 pada rumpun Metodologi Perancangan Produk (Ulrich dkk., 2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pekerjaan DfX selesai selamanya begitu dokumen ditandatangani tanpa melakukan umpan balik dari hasil uji prototipe.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Ashby, M. F. (2013, ©2012). <em>Materials and the Environment: Eco-Informed Material Choice</em> (2nd ed.). Elsevier/Butterworth-Heinemann. ISBN 978-0-12-385971-6 (eBook 978-0-12-385972-3). (Konsep <em>embodied energy</em>, jejak karbon, material daur ulang, lembar data material, serta metode cepat <em>Eco-Audit</em> lima tahap).</li>
  <li>ISO 12100:2010. <em>Safety of machinery — General principles for design — Risk assessment and risk reduction</em>. International Organization for Standardization. (Penetapan batas mesin, identifikasi bahaya, estimasi/evaluasi risiko, desain aman inheren, pengamanan rekayasa, informasi penggunaan, dan konsep risiko residual).</li>
  <li>ISO 13857:2019. <em>Safety of machinery — Safety distances to prevent hazard zones being reached by upper and lower limbs</em>. International Organization for Standardization. (Jarak aman menjangkau melewati atau melalui bukaan untuk persentil ke-95 populasi dewasa dan anggota tubuh atas anak di atas 3 tahun; tanpa interpolasi tabel).</li>
  <li>ISO 14040:2006. <em>Environmental management — Life cycle assessment — Principles and framework</em>. International Organization for Standardization. (Empat fase kajian siklus hidup: penetapan tujuan &amp; ruang lingkup, LCI, LCIA, dan interpretasi dengan unit fungsional konsisten).</li>
  <li>Ullman, D. G. (2018). <em>The Mechanical Design Process</em> (6th ed.). Independence, OR: David G. Ullman. ISBN 978-0-9993578-0-4. (Praktik terbaik perancangan mekanikal, faktor <em>derating</em>, keandalan awal, kemudahan bongkar/servis, DFMEA tingkat desain, dan matriks keputusan berbobot).</li>
  <li>Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (7th ed.). McGraw-Hill Education. ISBN 978-1-260-56643-7 (alt. 978-1-260-04365-5). (Arsitektur produk modular, DfX dalam siklus pengembangan produk, <em>Design for Environment</em>, dan dokumentasi spesifikasi tahap konsep).</li>
</ul>
