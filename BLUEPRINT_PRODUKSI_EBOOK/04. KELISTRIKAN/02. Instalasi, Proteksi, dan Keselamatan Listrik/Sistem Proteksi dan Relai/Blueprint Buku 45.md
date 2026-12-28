<h1>Koordinasi Proteksi: Selectivity dan Coordination Study</h1>

<p>Bidang 04 (04. KELISTRIKAN) · Cabang 02. Instalasi, Proteksi, dan Keselamatan Listrik · Rumpun Sistem Proteksi dan Relai · 21 bab, 107 subbab · Standar Produksi Stepping-Stone.</p>

<p><strong>Sumber Acuan Utama:</strong> IEEE Std 242-2001 (Buff Book: Recommended Practice for Protection and Coordination of Industrial and Commercial Power Systems); IEC 60255-151:2009 (Functional requirements for over/under current protection); IEC 60255-1:2022 (Common requirements for measuring relays); IEEE Std C37.2-2022 (Device Function Numbers); IEC 60947-2:2017 (Low-voltage circuit-breakers, selectivity); IEC 60909-0:2016 (Short-circuit currents in three-phase a.c. systems); IEEE Std C57.109-2018 (Liquid-Immersed Transformers Through-Fault-Current Duration); IEEE Std 1584-2018 (Arc-Flash Hazard Calculations); SPLN T5.002-1:2010; PUIL 2020 (SNI 0225:2020); Blackburn & Domin (2014), Protective Relays: Principles and Applications; Tiza Group (2026), Protection Coordination Step by Step (IEEE 242); RelayProtect (2026), Overcurrent Protection: A Practical Guide.</p>

<h2>Daftar Bab Buku 45</h2>

<ol>
<li>Bab 1: Fondasi Koordinasi Proteksi dan Hierarki Selektivitas (5 subbab)</li>
<li>Bab 2: Pemodelan Data Sistem dan Kondisi Batas Hubung Singkat (5 subbab)</li>
<li>Bab 3: Kurva TCC dan Batas Kerusakan Termal Peralatan (5 subbab)</li>
<li>Bab 4: Coordination Time Interval (CTI) dan Margin Selektivitas (5 subbab)</li>
<li>Bab 5: Karakteristik Kurva Relai Arus Lebih (DT, IEC, dan IEEE) (6 subbab)</li>
<li>Bab 6: Metodologi Penyetelan Berjenjang (Grading) Arus Lebih (5 subbab)</li>
<li>Bab 7: Koordinasi Proteksi Gangguan Tanah (50N/51N/51G/NGR/SEF) (5 subbab)</li>
<li>Bab 8: Koordinasi Proteksi Arus Lebih Terarah (67/67N) (5 subbab)</li>
<li>Bab 9: Koordinasi Sekring (Fuse–Fuse dan Fuse–Relay) (5 subbab)</li>
<li>Bab 10: Koordinasi Recloser, Sectionalizer, dan Sekring Jaringan (5 subbab)</li>
<li>Bab 11: Koordinasi Sistem Tegangan Rendah (MCB, MCCB, ACB, ZSI, dan RCD) (5 subbab)</li>
<li>Bab 12: Koordinasi Jaringan Distribusi Tegangan Menengah (20 kV) (5 subbab)</li>
<li>Bab 13: Koordinasi Proteksi Transformator Daya dan Distribusi (5 subbab)</li>
<li>Bab 14: Koordinasi Proteksi Motor, Starter, dan MCC (5 subbab)</li>
<li>Bab 15: Koordinasi Sistem Pembangkitan, Genset Darurat, dan PLTS/DG (5 subbab)</li>
<li>Bab 16: Koordinasi Jaringan Ring, Paralel, dan Logic Selectivity (5 subbab)</li>
<li>Bab 17: Simulasi Perangkat Lunak (ETAP/SKM/DIgSILENT) dan Validasi (5 subbab)</li>
<li>Bab 18: Trade-off Arc-Flash, Keselamatan Kerja, dan Kualitas Daya (5 subbab)</li>
<li>Bab 19: Studi Kasus Terpadu Koordinasi Proteksi Nyata (5 subbab)</li>
<li>Bab 20: Dokumentasi Laporan Studi, Setting Sheet, dan Pengendalian Revisi (5 subbab)</li>
<li>Bab 21: Commissioning, Pengujian Lapangan, dan Audit Berkelanjutan (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Fondasi Koordinasi Proteksi dan Hierarki Selektivitas</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan tujuan dasar selektivitas, zona proteksi tumpang tindih, klasifikasi total/parsial, ruang lingkup studi, serta harmonisasi standar IEEE/IEC/SPLN/PUIL.</p>
  <details>
  <summary><h3>A. Hierarki Tujuan Proteksi: Keandalan, Selektivitas, Kecepatan, dan Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan koordinasi proteksi dalam empat pilar keandalan sistem tenaga listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan timbal balik antara selektivitas, kecepatan pemutusan, sensitivitas, dan keandalan pada studi koordinasi sistem distribusi serta industri.</p>
  <h4>Poin bahasan</h4><p>1. Definisi keamanan (security) versus ketergantungan (dependability) dalam pengoperasian gawai proteksi seri (Sumber: IEEE Std 242-2001).<br/>2. Konflik klasik antara kecepatan pemutusan gangguan dekat sumber dan jaminan koordinasi terhadap gawai hilir (Sumber: IEC 60255-151:2009).<br/>3. Dampak kegagalan selektivitas terhadap indeks keandalan SAIDI/SAIFI dan kerugian produksi pabrik (Sumber: PUIL 2020; SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Selektivitas adalah kemampuan gawai proteksi terdekat gangguan (primary) memutus arus lebih dulu; CTI (Coordination Time Interval) adalah jeda waktu minimum antar-kurva gawai seri; satuan arus A/kA dan waktu s/ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selektivitas: t_backup(I_f) − t_primary(I_f) ≥ CTI_min. Prosedur: (1) identifikasi semua jalur beban dari titik gangguan menuju sumber; (2) petakan pasangan gawai seri primer-cadangan; (3) uji margin waktu pada arus hubung singkat minimum dan maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penyulang 20 kV dengan gangguan 3.128 A, relai penyulang trip t_p = 0,07 s dan relai incoming trafo trip t_b = 0,37 s sehingga selisih 0,30 s ≥ CTI_min 0,25 s (selektif). Latihan: Jika gangguan turun menjadi 1.450 A dengan t_p = 0,24 s dan t_b = 0,46 s, hitung selisih waktu dan tentukan apakah memenuhi CTI_min 0,30 s.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep dasar selektivitas arus-waktu; tidak membahas skema proteksi diferensial 87T atau proteksi jarak 21 yang diulas pada Buku 42 dan 44.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 1.E (standar IEEE 242/IEC 60255) dan seluruh perhitungan kurva TCC pada Bab 4–10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keandalan tinggi dengan sensitivitas maksimum tanpa memperhitungkan risiko salah trip (false trip) saat arus beban puncak atau inrush.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Zona Proteksi dan Tumpang Tindih (Overlapping Zones)</h3></summary>
  <p><strong>Catatan:</strong> Merancang batas zona proteksi yang tidak meninggalkan area buta (blind spot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pembagian zona proteksi pembangkit, transformator, busbar, penyulang, dan motor beserta prinsip tumpang tindih posisi CT.</p>
  <h4>Poin bahasan</h4><p>1. Klasifikasi zona proteksi utama dan zona proteksi cadangan lokal maupun jarak jauh (Sumber: Blackburn & Domin, 2014).<br/>2. Penempatan CT ganda pada sisi kiri dan kanan PMT agar gangguan pada badan PMT masuk dalam kedua zona (Sumber: IEEE Std C37.2-2022).<br/>3. Perbedaan zona terbuka (non-overlapping) yang menimbulkan celah proteksi pada switchgear tegangan menengah (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Zona proteksi (Z_1, Z_2, dst.) adalah segmen fisik sistem yang diamankan satu perangkat/kelompok relai; PMT (Pemutus Tenaga/Circuit Breaker); CT (Current Transformer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip overlap: Z_A ∩ Z_B mencakup titik PMT. Prosedur: (1) gambar diagram satu garis (SLD) lengkap dengan posisi inti CT; (2) lingkari batas tiap zona proteksi; (3) pastikan tidak ada ruas busbar atau kabel tanpa cakupan CT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kubikel outgoing 20 kV memiliki CT 400/5 A di sisi kabel untuk OCR 50/51 penyulang dan CT 1250/5 A di sisi incoming trafo. Gangguan antara kedua CT tersebut tercover oleh zona incoming 51. Latihan: Tentukan zona mana yang gagal trip jika CT penyulang dipasang tepat di sisi busbar sebelum PMT tetapi tidak ada proteksi busbar 87B.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan stabilitas dan sensitivitas proteksi busbar impedansi tinggi (87B) maupun skema CBF (50BF) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk pemetaan titik gangguan pada Bab 3 dan koordinasi incoming–outgoing pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penempatan satu CT di satu sisi PMT sudah cukup membentuk zona tumpang tindih sempurna tanpa proteksi cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Selektivitas: Penuh, Parsial, dan Total</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tingkat keberhasilan koordinasi berdasarkan rentang arus gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan batas arus selektivitas (I_s) antara proteksi penuh (total selectivity) dan parsial (partial selectivity) menurut IEC 60947-2.</p>
  <h4>Poin bahasan</h4><p>1. Definisi selektivitas total ketika I_s ≥ I_cu atau arus hubung singkat maksimum titik instalasi (Sumber: IEC 60947-2:2017).<br/>2. Kondisi praktis di mana selektivitas parsial diterima secara ekonomis di jaringan tegangan rendah (Sumber: IEEE Std 242-2001).<br/>3. Teknik zone selective interlocking (ZSI) dan energy selectivity untuk memperluas nilai I_s (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>I_s adalah batas arus selektivitas (kA); I_cw ketahanan arus hubung singkat waktu singkat (kA/s); I_cu kapasitas pemutusan ultimit (kA); I_k3 arus hubung singkat 3 fasa maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria total: I_s ≥ I_k3,max. Kriteria parsial: I_s < I_k3,max namun ≥ I_k3,min. Prosedur: (1) hitung I_k3,max di busbar hilir; (2) baca tabel koordinasi pabrikan ACB/MCCB; (3) bandingkan I_s dengan I_k3,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ACB utama 1600 A (I_cw = 50 kA, 1 s) berkoordinasi dengan MCCB penyulang 250 A pada busbar dengan I_k3,max = 28 kA. Jika tabel pabrikan menyatakan I_s = 36 kA, tercapai selektivitas total. Latihan: Evaluasi status selektivitas jika MCCB diganti tipe ber-I_s = 18 kA pada busbar yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klasifikasi tingkat selektivitas; detail pengujian koordinasi MCB/MCCB tegangan rendah dirinci khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengambilan keputusan desain panel LVMDP pada Bab 11 dan penyusunan laporan studi pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim selektivitas total hanya berdasarkan tidak berpotongannya kurva waktu-arus pada daerah overload tanpa memeriksa daerah instantaneous magnetik.</p>
  </details>
  <details>
  <summary><h3>D. Ruang Lingkup Studi Koordinasi Proteksi (Coordination Study)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keluaran wajib, masukan data, dan batas tanggung jawab insinyur studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar masukan data minimum dan tahapan kerja resmi studi koordinasi proteksi sistem tenaga industri/komersial.</p>
  <h4>Poin bahasan</h4><p>1. Daftar masukan wajib: diagram satu garis (SLD), data hubung singkat utilitas PLN, impedansi trafo, panjang/penampang kabel, dan kurva pabrikan (Sumber: Tiza Group, 2026).<br/>2. Urutan baku pembangunan studi dimulai dari beban terbesar di level tegangan terendah menuju sumber (Sumber: IEEE Std 242-2001).<br/>3. Dokumen keluaran: tabel setting relai (setting sheet), plot TCC log-log, verifikasi batas termal, dan rekomendasi perbaikan (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>SLD (Single-Line Diagram); TCC (Time-Current Characteristic); MVA_sc daya hubung singkat sistem utilitas; X/R rasio reaktansi terhadap resistansi sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja 6 langkah: (1) pengumpulan data lapangan terverifikasi; (2) validasi model hubung singkat; (3) penentuan titik batas peralatan (inrush, FLA, I²t); (4) penetapan pickup & dial dari hilir ke hulu; (5) audit CTI; (6) penerbitan setting sheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Studi pada pabrik kertas berdaya 10 MVA membutuhkan minimum data MVA_sc PLN (mis. 500 MVA, X/R = 10), impedansi 2 trafo 5 MVA (Z = 6,5%), dan 14 feeder kabel NYFGBY. Latihan: Susun daftar 5 data lapangan yang paling sering hilang saat memulai studi retrofit pabrik lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamis stabilitas transien generator sinkron maupun studi aliran harmonisa.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 1 menuju Bab 2 (pemodelan data dan hubung singkat) dan Bab 17 (otomasi perangkat lunak ETAP/SKM).</p>
  <h4>Kesalahan umum</h4><p>Menyalin setting relai langsung dari contoh buku atau proyek lain tanpa memperoleh data hubung singkat aktual dari utilitas.</p>
  </details>
  <details>
  <summary><h3>E. Standar Acuan Lintas Negara dan Konteks Ketenagalistrikan Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Mengharmonisasikan standar IEEE, IEC, SPLN, dan PUIL dalam satu proyek koordinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan padanan istilah, simbol nomor fungsi, dan toleransi pengujian antara tradisi Amerika Utara (IEEE/ANSI) dan Eropa/Indonesia (IEC/SPLN).</p>
  <h4>Poin bahasan</h4><p>1. Pemetaan nomor fungsi relai menurut IEEE Std C37.2-2022 seperti 50/51, 50N/51N, 67/67N, dan 50BF (Sumber: IEEE Std C37.2-2022).<br/>2. Perbedaan toleransi akurasi pickup ±5% pada IEC 60255-1:2022 versus praktik pencatatan margin IEEE Std 242-2001 (Sumber: IEC 60255-1:2022; RelayProtect, 2026).<br/>3. Kewajiban pemenuhan persyaratan proteksi arus lebih dan batas waktu pemutusan menurut PUIL 2020 dan SPLN T5.002-1:2010 di Indonesia (Sumber: PUIL 2020; SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>TMS (Time Multiplier Setting, standar IEC) setara konseptual dengan TD (Time Dial, standar IEEE) namun rumus kurvanya berbeda; ANSI device number.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel padanan cepat: cek apakah kurva pabrikan mengikuti persamaan IEC 60255-151 atau IEEE C37.112 sebelum memplot dua relai berbeda merek pada satu lembar TCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai penyulang merek Eropa memakai IEC Standard Inverse (TMS = 0,15), sedangkan relai incoming merek AS memakai IEEE Moderately Inverse (TD = 2,0); keduanya harus dikonversi ke waktu operasi riil (s) pada setiap arus uji. Latihan: Identifikasi 3 risiko jika TMS = 0,30 disamakan langsung dengan TD = 0,30.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hukum perizinan SLO atau sertifikasi kompetensi personel yang dibahas pada rumpun PUIL dan Standar Kelistrikan Indonesia.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan notasi baku untuk seluruh kurva waktu-arus pada Bab 5 hingga Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kurva IEEE dan IEC dalam satu setting sheet tanpa menuliskan standar persamaan kurva dan toleransinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pemodelan Data Sistem dan Kondisi Batas Hubung Singkat</h2></summary>
<p><strong>Catatan:</strong> Mengatur tahapan pengumpulan data nameplate, perhitungan arus gangguan IEC 60909-0, konversi tegangan lintas trafo, titik batas beban/inrush, dan skenario N-1.</p>
  <details>
  <summary><h3>A. Pengumpulan dan Validasi Data Sistem untuk Studi Koordinasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keakuratan data nameplate sebelum memodelkan arus hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metode audit lapangan untuk memverifikasi rasio CT, kurva sekring, jenis relai, dan konfigurasi sakelar pengganti.</p>
  <h4>Poin bahasan</h4><p>1. Pemeriksaan fisik nameplate transformator daya (kVA, kV, %Z, X/R, vektor grup, jenis pendinginan ONAN/ONAF) (Sumber: IEEE Std 242-2001).<br/>2. Pencatatan rasio CT, kelas akurasi (5P10/5P20), burden pengenal, serta tap terpasang pada relai eksisting (Sumber: IEC 60255-1:2022).<br/>3. Validasi panjang rute, ukuran penampang, bahan konduktor (Cu/Al), dan isolasi (XLPE/PVC) kabel daya (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>ONAN/ONAF (Oil Natural/Forced Air); I_n arus pengenal primer; Z_% impedansi persen transformator; tap CT terpasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: bandingkan gambar as-built dengan pembacaan fisik panel; catat ketidakcocokan sebagai asumsi terbuka sebelum simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 2.000 kVA 20/0,4 kV memiliki Z = 6% (ONAN). Nameplate menunjukkan X/R = 7,5 dan grup vektor Dyn5; data ini menghasilkan I_FLA sisi 20 kV = 57,7 A dan sisi 0,4 kV = 2.887 A. Latihan: Hitung kesalahan arus gangguan jika %Z diasumsikan 4% alih-alih 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengujian tahanan isolasi atau rasio belitan trafo (TTR) yang menjadi domain pemeliharaan transformator.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan arus hubung singkat di Bab 2.B dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai gambar perencanaan awal (tender drawing) tanpa inspeksi lapangan terhadap perubahan rasio CT atau ukuran kabel saat konstruksi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Arus Hubung Singkat Maksimum dan Minimum (IEC 60909-0)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas arus gangguan tertinggi dan terendah sebagai domain grafik TCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor tegangan c_max dan c_min untuk menentukan arus hubung singkat 3 fasa maksimum dan 1 fasa-tanah minimum pada setiap busbar.</p>
  <h4>Poin bahasan</h4><p>1. Penggunaan faktor c = 1,10 untuk arus hubung singkat maksimum tegangan menengah dan c = 0,95 untuk gangguan minimum (Sumber: IEC 60909-0:2016).<br/>2. Perbedaan perhitungan gangguan 3 fasa simetris (I_k3''), 2 fasa (I_k2), dan 1 fasa-tanah (I_k1) untuk koordinasi fasa dan gangguan tanah (Sumber: IEC 60909-0:2016).<br/>3. Pengaruh resistansi busur (arc resistance) dan impedansi pembumian netral (NGR) pada penurunan I_k1,min (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>I_k3'' arus hubung singkat simetris awal (kA); c faktor tegangan IEC 60909; Z_1, Z_2, Z_0 impedansi urutan positif, negatif, dan nol (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_k3'' = (c·U_n) / (√3·Z_k). I_k1 = (√3·c·U_n) / |Z_1 + Z_2 + Z_0 + 3·Z_f|. Prosedur: (1) hitung Z_grid dan Z_trafo pada tegangan dasar; (2) tambahkan Z_kabel; (3) evaluasi kondisi c_max dan c_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus 20 kV memiliki Z_1 = 1,2 Ω, trafo 2 MVA 20/0,4 kV memiliki Z_t = 6% pada 2 MVA (Z_base = 0,08 Ω → Z_t = 0,0048 Ω di 0,4 kV). Dengan Z_grid di 0,4 kV = 0,00048 Ω dan c = 1,05, I_k3'' = (1,05×400)/(√3×0,00528) = 45,9 kA. Latihan: Hitung I_k3'' bila Z_kabel 50 m menambah reaktansi 0,0035 Ω.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arus tunak/awal simetris untuk koordinasi waktu-arus; tidak membahas studi transient recovery voltage (TRV) pemutus.</p>
  <h4>Keterkaitan</h4><p>Memberikan rentang sumbu arus (kiri ke kanan) untuk kurva TCC di Bab 3 dan pengujian CTI di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi arus gangguan dari motor induksi besar saat menghitung I_k3'' maksimum pada switchgear industri.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Impedansi dan Arus Lintas Level Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan semua kurva gawai proteksi pada satu tegangan referensi TCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor pengali arus antar-belitan transformator agar gawai primer dan sekunder dapat dibandingkan langsung pada grafik yang sama.</p>
  <h4>Poin bahasan</h4><p>1. Rasio transformasi tegangan nominal V_1/V_2 dan efek pergeseran fasa grup vektor Dyn terhadap arus gangguan 1 fasa-tanah (Sumber: IEEE Std 242-2001).<br/>2. Konversi arus sisi sekunder trafo ke arus sisi primer agar dapat diplot berdampingan dengan sekring atau OCR 20 kV (Sumber: Tiza Group, 2026).<br/>3. Perbedaan arus fasa vs arus saluran pada trafo Delta-Wye ketika terjadi gangguan fasa-ke-fasa (I_f,pri = 1,15 × nilai skalar untuk 1 fasa saja) (Sumber: Blackburn & Domin, 2014).</p>
  <h4>Definisi &amp; notasi</h4><p>a_v = V_1/V_2 rasio tegangan; I_ref arus terkonversi pada tegangan acuan V_ref; faktor 1/√3 dan 2/√3 untuk gangguan tak simetris lintas Dyn.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_pri = I_sec × (V_sec / V_pri). Untuk gangguan 1 fasa-tanah di sisi Wye (trafo Dyn), arus maksimum pada salah satu fasa sisi Delta adalah 1/√3 kali arus gangguan sisi Wye dikalikan rasio tegangan saluran. Prosedur: pilih 1 tegangan referensi pada lembar TCC, lalu terapkan pengali pada setiap perangkat level lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.000 kVA 13,2 kV/480 V menerima gangguan 3 fasa 18,5 kA pada bus 480 V. Arus setara di sisi 13,2 kV = 18.500 × (480/13.200) = 673 A. Latihan: Jika gangguan 1 fasa-tanah pada bus 480 V sebesar 15,0 kA, hitung arus saluran maksimum yang dilihat relai fasa sisi 13,2 kV trafo Dyn11.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks transformasi komponen simetris lengkap untuk jaringan transmisi bercabang banyak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak sebelum memplot gawai primer dan sekunder trafo pada Bab 3 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memplot kurva MCCB 400 V langsung pada sumbu arus 20 kV tanpa mengalikan rasio tegangan transformator.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Batas Pengoperasian: Arus Beban Penuh, Inrush, dan Starting Motor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas kiri bawah pada lembar TCC agar gawai tidak salah trip saat kondisi normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan memplot titik beban maksimum, titik magnetisasi trafo (inrush), serta profil starting motor terbesar sebagai batas aman pickup.</p>
  <h4>Poin bahasan</h4><p>1. Titik arus beban penuh (I_FLA) serta batas overload darurat 125%–150% untuk penentuan pickup minimum (Sumber: RelayProtect, 2026).<br/>2. Titik inrush transformator baku sebesar 8×–12× I_FLA pada durasi 0,1 s menurut praktik IEEE Std 242-2001 (Sumber: IEEE Std 242-2001).<br/>3. Kurva arus starting motor (locked-rotor current LRC 5×–7× I_FLA selama 5–15 s) pada tegangan penuh maupun soft starter (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_FLA arus beban penuh (A); LRC (Locked Rotor Current); I_inrush arus kejut magnetisasi transformator (8–12 p.u. pada 0,1 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_FLA = S / (√3·V). Titik inrush: (I = 10 × I_FLA, t = 0,1 s) sebagai batas minimal agar kurva relai primer berada di atas/kanan titik tersebut. Prosedur: tandai I_FLA, 1,25·I_FLA, titik inrush, dan LRC pada lembar TCC sebelum menarik kurva relai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.000 kVA pada 13,2 kV memiliki I_FLA = 43,7 A. Titik inrush 12× I_FLA adalah 524 A pada 0,1 s, sehingga elemen instantaneous R2 disetel pada 900 A (jauh di atas 524 A dan 1,3× gangguan bus 480 V sebesar 673 A). Latihan: Hitung I_FLA dan titik inrush 10× pada trafo 1.600 kVA 20/0,4 kV.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gelombang harmonisa ke-2 arus inrush secara transien untuk fungsi harmonic restraint 87T (dibahas pada Buku 44).</p>
  <h4>Keterkaitan</h4><p>Membentuk batas kiri kurva koordinasi yang digunakan langsung pada Bab 6 (penyetelan berjenjang) dan Bab 13 (proteksi trafo).</p>
  <h4>Kesalahan umum</h4><p>Menyetel pickup elemen instantaneous di bawah titik 10× I_FLA trafo sehingga PMT selalu trip saat energisasi perdana.</p>
  </details>
  <details>
  <summary><h3>E. Skenario Operasi Alternatif: N-1, Paralel, dan Sumber Darurat</h3></summary>
  <p><strong>Catatan:</strong> Menguji koordinasi pada konfigurasi sistem non-normal agar tidak terjadi trip beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perubahan arus gangguan dan arah aliran daya saat tie-breaker bus-coupler ditutup, generator darurat masuk, atau kondisi N-1.</p>
  <h4>Poin bahasan</h4><p>1. Kenaikan arus gangguan hingga hampir dua kali lipat ketika dua transformator dioperasikan paralel melalui bus-coupler tertutup (Sumber: IEEE Std 242-2001).<br/>2. Penurunan tajam arus hubung singkat saat sistem disuplai genset darurat berkapasitas lebih kecil dibanding jaringan PLN (Sumber: IEC 60909-0:2016).<br/>3. Penggunaan setting group ganda (SG1 normal / SG2 darurat) pada relai numerik untuk mempertahankan selektivitas dan sensitivitas (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>N-1 kondisi satu elemen hilang; bus-coupler PMT penghubung dua seksi busbar; SG (Setting Group) profil setelan alternatif pada relai digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) definisikan kasus dasar (PLN normal), paralel (coupler tutup), dan pulau (genset); (2) jalankan arus gangguan untuk tiap kasus; (3) uji apakah kurva tetap memenuhi CTI dan sensitivitas ≥ 2× pickup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel LVMDP 2×1600 kVA, kondisi tunggal memberi I_k3'' = 35 kA, sedangkan paralel menaikkan menjadi 66 kA. Saat disuplai genset 500 kVA, I_k3'' turun ke 4,2 kA sehingga pickup OCR incoming mungkin tidak lagi sensitif. Latihan: Tentukan apakah perlu mengaktifkan setting group kedua ketika genset 500 kVA mengambil alih beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema sinkronisasi otomatis (25) atau load shedding berbasis frekuensi (81U).</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi keamanan studi koordinasi pada Bab 16 (jaringan ring/paralel) dan Bab 19 (studi kasus pabrik).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi koordinasi pada kondisi operasi normal sehingga sistem mengalami blackout saat tie-breaker ditutup darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kurva TCC dan Batas Kerusakan Termal Peralatan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan anatomi grafik log-log TCC, kurva I²t kabel, kurva through-fault trafo IEEE C57.109, ketahanan panel/motor, serta standar anotasi lembar kerja.</p>
  <details>
  <summary><h3>A. Anatomi Grafik Time-Current Characteristic (TCC) Skala Log-Log</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan menafsirkan diagram log-log sebagai bahasa utama koordinasi proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan skala log-log untuk merangkum rentang arus puluhan ampere hingga puluhan kiloampere beserta waktu 10 ms hingga 1.000 s dalam satu lembar.</p>
  <h4>Poin bahasan</h4><p>1. Alasan penggunaan kertas log-log (3–4 dekade arus dan waktu) agar bentuk kurva tetap seragam saat digeser rasio trafo (Sumber: IEEE Std 242-2001).<br/>2. Batasan keterbacaan standar: maksimum 4 hingga 5 kurva gawai per lembar TCC agar tidak saling menumpuk (Sumber: Tiza Group, 2026).<br/>3. Makna pita toleransi (band) pada sekring/MCCB (minimum melting vs total clearing) versus garis tunggal pada relai digital (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>TCC (Time-Current Characteristic); skala log-log (sumbu X arus A/kA, sumbu Y waktu s); MMT (Minimum Melting Time); TCT (Total Clearing Time).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada grafik log-log, perkalian arus dengan konstanta k menggeser kurva secara horizontal sejauh log₁₀(k) tanpa mengubah kemiringan. Prosedur: baca sumbu dari garis dekade utama, lalu cek nilai kurva pada arus I_k3,max dan I_k3,min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kertas TCC standar menampilkan 10 A–10.000 A (3 dekade) pada sumbu X dan 0,01 s–1.000 s (5 dekade) pada sumbu Y. Mengalikan kurva dengan faktor 2,0 menggeser seluruh kurva tepat 0,301 dekade ke kanan. Latihan: Tentukan berapa dekade pergeseran kurva bila arus dikonversi dari 400 V ke 20 kV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada anatomi dan pembacaan grafik; pemodelan matematis kurva IDMT dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar visual bagi seluruh pembahasan kurva sekring (Bab 9), pemutus tegangan rendah (Bab 11), dan perangkat lunak (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 10–12 kurva gawai dalam satu gambar TCC laporan sehingga garis toleransi dan persilangan kurva tidak dapat diaudit.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Garis Batas Termal Kabel (Kurva I²t Adiabatik)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi isolasi kabel daya dari kerusakan termal permanen selama waktu pemutusan gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kurva batas ketahanan termal kabel tembaga/aluminium untuk diverifikasi terhadap kurva gawai proteksi di atasnya.</p>
  <h4>Poin bahasan</h4><p>1. Persamaan adiabatik I²·t = k²·S² untuk durasi gangguan singkat (t ≤ 5 s) menurut standar PUIL 2020 (Sumber: PUIL 2020).<br/>2. Nilai konstanta k tipikal: tembaga XLPE = 143 A·s⁰·⁵/mm², tembaga PVC = 115 A·s⁰·⁵/mm², aluminium XLPE = 94 A·s⁰·⁵/mm² (Sumber: PUIL 2020).<br/>3. Kriteria lulus koordinasi kabel: kurva pemutusan total gawai (termasuk waktu kerja PMT) wajib berada di bawah dan kiri garis I²t kabel (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>I arus hubung singkat (A); t durasi maksimum yang diizinkan (s); S luas penampang konduktor (mm²); k konstanta termal material dan isolasi (A·s⁰·⁵/mm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_max = (k·S / I)². Prosedur: (1) tentukan S dan k dari jenis kabel; (2) hitung t_max pada dua titik arus (I_k3,max dan I_k3,min); (3) tarik garis lurus miring pada log-log dan bandingkan dengan kurva total clearing gawai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel tembaga XLPE 3×95 mm² (k = 143) dialiri arus gangguan I = 10 kA. Maka t_max = (143×95/10.000)² = (1,3585)² = 1,85 s. Jika relai + PMT memutus dalam 0,45 s, kabel terlindungi aman. Latihan: Hitung t_max kabel tembaga PVC 3×50 mm² (k = 115) pada arus gangguan 8 kA.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi adiabatik durasi pendek (umumnya ≤ 5 s); tidak mencakup analisis penuaan termal jangka panjang beban kontinu.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas kanan atas (damage curve) bersama kurva kerusakan trafo pada Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta k untuk XLPE (143) pada kabel berisolasi PVC (115) sehingga melebih-lebihkan ketahanan termal kabel hingga 54%.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Kerusakan Through-Fault Transformator (IEEE Std C57.109)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan relai dan sekring primer memutus gangguan sebelum belitan trafo rusak mekanis atau termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot kurva ketahanan through-fault transformator Kategori I–IV dan menggambarkannya bersama kurva proteksi sisi primer dan sekunder.</p>
  <h4>Poin bahasan</h4><p>1. Klasifikasi transformator Kategori I (≤ 500 kVA 3 fasa), II (501–5.000 kVA), III (5.001–30.000 kVA), dan IV (> 30.000 kVA) (Sumber: IEEE Std C57.109-2018).<br/>2. Perbedaan kurva gangguan sering (frequent faults) versus jarang (infrequent faults) pada kategori II–IV (Sumber: IEEE Std C57.109-2018).<br/>3. Penurunan batas arus sebesar faktor 0,58 (1/√3) untuk trafo Delta-Wye ketika gangguan 1 fasa-tanah di sisi sekunder (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>I_base = I_FLA; N kelipatan arus I/I_FLA; batas t = 1250 / (N²) pada kurva termal maksimum (sering ditulis I²t = 1250 untuk titik 2 s pada Z = 4%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Kategori I (Z = 5%): pada arus penuh 20× I_FLA (1/Z), waktu maksimum adalah 2 s. Untuk Z berbeda, batas dasar I²t = 1250 × (0,05/Z) atau langsung dari grafik IEEE Std C57.109-2018. Prosedur: plot kurva kerusakan untuk gangguan 3 fasa dan geser 0,58× ke kiri untuk gangguan 1 fasa-tanah sekunder pada trafo Dyn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.000 kVA (Kategori II), 20/0,4 kV, Z = 5% (I_FLA primer = 28,9 A). Arus gangguan maksimum sekunder yang direferensikan ke primer = 28,9/0,05 = 577 A (20 p.u.), batas waktu maksimum = 2 s. Titik 0,58× untuk gangguan 1 fasa-tanah berada pada 335 A (11,6 p.u.). Latihan: Tentukan arus titik 0,58× pada trafo 1.600 kVA 20/0,4 kV Z = 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi diferensial internal 87T maupun rele Buchholz yang dibahas pada Buku 43 dan 44.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai kurva batas atas wajib pada Bab 13 (koordinasi proteksi transformator daya dan distribusi).</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser kurva kerusakan trafo Dyn sebesar 0,58× ke kiri sehingga belitan sekunder gagal terlindungi terhadap gangguan tanah eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Short-Time Switchboard dan Motor (LRC & Stall Time)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar koordinasi hulu tidak melampaui ketahanan mekanis busbar atau batas stall motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rating short-time busbar (I_cw) serta kurva kerusakan termal stator/rotor motor induksi pada plot TCC.</p>
  <h4>Poin bahasan</h4><p>1. Rating I_cw panel switchgear (mis. 25 kA 1 s atau 50 kA 1 s) sebagai batas vertikal/horizontal kurva incoming (Sumber: IEC 60947-2:2017).<br/>2. Kurva locked-rotor safe stall time (hot vs cold stall) pada motor tegangan menengah sebagai batas atas waktu trip relai motor 50/51/49 (Sumber: IEEE Std 242-2001).<br/>3. Margin minimum antara kurva starting motor dan kurva trip relai beban lebih agar start dingin/panas berhasil tanpa trip (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_cw ketahanan arus jangka pendek (kA selama 1 s atau 3 s); t_stall waktu aman motor tertahan (s); hot stall umumnya < cold stall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi panel: I_f² × t_total ≤ I_cw² × t_cw. Prosedur: (1) plot titik LRC & t_start motor; (2) plot titik t_stall panas; (3) pastikan kurva OCR/overload berada di antara kurva starting dan titik stall panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar 20 kV memiliki rating I_cw = 25 kA selama 3 s (energi termal 1.875 kA²·s). Jika gangguan busbar sebesar 20 kA diputus oleh incoming dalam 0,8 s, energi masuk = 320 kA²·s (jauh di bawah 1.875 kA²·s). Latihan: Evaluasi apakah busbar 16 kA/1 s aman terhadap gangguan 14 kA yang diputus dalam 1,4 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kalkulasi arc-flash IEEE 1584 secara penuh (dirinci khusus pada Bab 18).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva batas peralatan di Bab 3 sebelum merancang koordinasi motor pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih kurva proteksi motor berdasarkan cold stall time alih-alih hot stall time yang jauh lebih pendek saat restart berulang.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Penempatan Titik Kritis pada Lembar Kerja TCC</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan anotasi grafik TCC agar mudah diverifikasi oleh penguji maupun operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar penanda wajib (markers) pada setiap diagram TCC sebelum dilakukan verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>1. Penanda wajib sisi kiri: I_FLA trafo/beban, batas overload kontinu, titik starting motor, dan titik inrush 0,1 s (Sumber: IEEE Std 242-2001).<br/>2. Penanda wajib sisi kanan: I_k3,max dan I_k1,min pada tiap level busbar yang diwakili (Sumber: IEC 60909-0:2016).<br/>3. Penanda kurva batas: garis I²t kabel, kurva IEEE C57.109 trafo, serta rating I_cw panel (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Legend standar TCC; marker vertikal arus hubung singkat; kotak informasi rasio CT, tegangan dasar, dan tanggal studi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa 6 elemen: (1) tegangan referensi tunggal; (2) skala sumbu jelas; (3) SLD mini terlampir di sudut; (4) tabel setting di bawah grafik; (5) semua kurva berlabel nama perangkat; (6) nilai CTI ditandai panah vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lembar TCC trafo 1.000 kVA 13,2 kV/480 V menampilkan 4 kurva: MCCB sekunder, relai R2 (100/5 A), relai R1 (200/5 A), dan sekring utilitas; lengkap dengan panah CTI 0,35 s pada arus 673 A. Latihan: Sebutkan 3 elemen yang sering terlupa pada TCC keluaran software otomatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak cetak dokumen KDP/buku atau standar estetika grafis umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi templat verifikasi untuk semua plot studi kasus di Bab 12 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencetak grafik TCC tanpa mencantumkan tegangan referensi dan SLD mini sehingga tim lapangan salah membaca nilai arus primer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Coordination Time Interval (CTI) dan Margin Selektivitas</h2></summary>
<p><strong>Catatan:</strong> Membedah komponen CTI, membandingkan antar-generasi relai, uji dua titik arus, dampak saturasi CT, dan karakteristik reset.</p>
  <details>
  <summary><h3>A. Komponen Pembentuk Coordination Time Interval (CTI)</h3></summary>
  <p><strong>Catatan:</strong> Membedah angka 0,2–0,4 detik menjadi komponen fisik waktu kerja perangkat seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai CTI minimum secara ilmiah berdasarkan waktu pemutusan PMT, overshoot relai, dan toleransi kesalahan CT/relai.</p>
  <h4>Poin bahasan</h4><p>1. Waktu pemutusan total pemutus tenaga (breaker interrupting time t_CB): 0,05–0,08 s untuk PMT MV modern (3–5 siklus pada 50 Hz) (Sumber: IEEE Std 242-2001).<br/>2. Waktu overshoot relai elektromekanis (0,05–0,10 s) versus relai numerik mikroprosesor yang jauh lebih rendah (0,02–0,03 s) (Sumber: RelayProtect, 2026).<br/>3. Margin keamanan akibat toleransi akurasi pickup ±5% (IEC 60255-1:2022) dan saturasi/kesalahan CT (0,05–0,10 s) (Sumber: IEC 60255-1:2022; IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>CTI = t_CB + t_overshoot + t_safety_tolerance; dinyatakan dalam detik (s) atau milidetik (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh rumus praktis: CTI_min = t_CB + t_ov + t_err. Prosedur: (1) peroleh waktu buka PMT dari data pabrikan; (2) identifikasi jenis relai hilir (elektromekanis atau digital); (3) tambahkan margin toleransi minimum 0,08–0,12 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasangan dua relai digital (t_ov = 0,02 s) dengan PMT MV 50 Hz 3 siklus (t_CB = 0,06 s) dan margin toleransi 0,12 s menghasilkan CTI_min = 0,06 + 0,02 + 0,12 = 0,20 s. Untuk relai elektromekanis (t_ov = 0,10 s) + PMT 5 siklus (0,10 s) + margin 0,15 s, CTI_min = 0,35 s. Latihan: Hitung CTI_min jika PMT MV memiliki t_CB = 0,08 s, relai digital t_ov = 0,03 s, dan toleransi tambahan 0,14 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema penguncian logika komunikasi cepat (ZSI atau GOOSE blocking) yang dapat memangkas CTI di bawah 0,10 s (dibahas pada Bab 16).</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai kriteria lulus numerik pada Bab 6 (penyetelan berjenjang) dan seluruh studi kasus Bab 12–19.</p>
  <h4>Kesalahan umum</h4><p>Memakai CTI seragam 0,40 s untuk semua relai digital modern sehingga waktu trip sisi sumber menjadi terlalu lama dan menaikkan energi arc-flash.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan CTI: Relai Elektromekanis, Statis, dan Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jeda koordinasi dengan generasi teknologi perangkat proteksi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik overshoot, reset time, dan penghematan waktu CTI lintas tiga generasi relai.</p>
  <h4>Poin bahasan</h4><p>1. Relai elektromekanis cakram induksi dengan inersia mekanis tinggi sehingga menuntut CTI 0,35–0,40 s (Sumber: Blackburn & Domin, 2014).<br/>2. Relai statis analog dengan overshoot kecil namun masih dipengaruhi drift suhu komponen pasif (CTI 0,25–0,30 s) (Sumber: IEEE Std 242-2001).<br/>3. Relai numerik (mikroprosesor) berakurasi tinggi dan tanpa inersia mekanis yang memungkinkan CTI 0,20–0,25 s (Sumber: IEC 60255-1:2022; RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>t_overshoot waktu gerak sisa setelah arus turun di bawah pickup; t_reset waktu kembali ke posisi nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan CTI campuran (relai hilir elektromekanis + hulu numerik) selalu mengikuti waktu overshoot perangkat hilir, karena dialah yang berpotensi terlambat berhenti saat gangguan sudah terputus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Incoming numerik (IEC SI) memback-up penyulang elektromekanis (disk). Karena inersia ada pada relai hilir, gunakan CTI minimal 0,35 s bukan 0,20 s. Latihan: Jika seluruh penyulang diupgrade dari cakram induksi ke relai numerik, hitung pengurangan waktu trip total pada 4 tingkat seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal prosesor dan komunikasi relai numerik (dibahas penuh pada Buku 46).</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis retrofit panel eksisting pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan CTI menjadi 0,20 s hanya karena relai hulu sudah digital padahal relai hilirnya masih elektromekanis.</p>
  </details>
  <details>
  <summary><h3>C. Titik Uji Kritis: Arus Gangguan Maksimum vs Arus Minimum</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi arus paling berbahaya di mana dua kurva inverse paling dekat bersinggungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa margin waktu antar-kurva IDMT cenderung menyempit pada arus gangguan tertinggi sehingga wajib diuji di kedua ujung rentang.</p>
  <h4>Poin bahasan</h4><p>1. Fenomena penyempitan CTI (margin shrinkage) pada kurva inverse saat arus naik menuju I_k3,max (Sumber: Tiza Group, 2026).<br/>2. Pentingnya pengujian di arus gangguan tepat setelah gawai hilir (just beyond R2) karena kedua relai melihat arus besar yang sama (Sumber: IEEE Std 242-2001).<br/>3. Cara mengatasi penyempitan margin di arus tinggi menggunakan elemen instantaneous (50) pada relai hilir (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>I_f,max arus gangguan maksimum tepat di hilir relai R2; Δt(I) = t_backup(I) − t_primary(I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 2-titik: (1) uji Δt pada arus gangguan ujung trafo/beban (I_f,sec); (2) uji Δt pada I_f,max tepat di belakang relai hilir. Bila Δt(I_f,max) < CTI_min, tambahkan elemen 50 atau naikkan TMS/TD hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R2 (pickup 66 A, dial 0,5) dan R1 (pickup 120 A, dial 0,6). Pada gangguan 480 V (673 A di 13,2 kV), Δt = 0,95 − 0,60 = 0,35 s (lulus). Namun pada gangguan 8,75 kA tepat setelah R2, R2 = 0,31 s dan R1 = 0,41 s (Δt = 0,10 s, gagal). Dengan 50 di R2 = 900 A (0,05 s), Δt kembali > 0,30 s. Latihan: Mengapa kurva definite-time tidak mengalami penyempitan margin saat arus naik?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengujian titik arus dua perangkat seri; optimasi algoritma multivariabel di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk koordinasi 50/51 pada Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi CTI pada satu titik arus gangguan nominal di ujung penyulang tanpa menguji gangguan dekat busbar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Rasio CT, Burden, dan Error Pengukuran pada Margin Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengukur bagaimana ketidaksempurnaan CT merusak selektivitas pada arus sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh kesalahan komposit CT dan saturasi inti terhadap waktu operasi aktual serta penyesuaian margin koordinasi.</p>
  <h4>Poin bahasan</h4><p>1. Klasifikasi kelas proteksi CT 5P10 dan 5P20 (batas kesalahan komposit 5% pada 10× atau 20× arus pengenal) (Sumber: IEEE Std 242-2001).<br/>2. Risiko keterlambatan trip relai hilir akibat CT jenuh saat arus asimetris besar (memakan margin CTI) (Sumber: IEC 60255-151:2009).<br/>3. Dampak kesalahan pengukuran rasio primer-sekunder terhadap akurasi waktu trip pada kurva sangat curam (EI) (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>ALF (Accuracy Limit Factor); kesalahan komposit ε_c (%); burden terhubung Z_b (Ω atau VA).</p>
  <h4>Rumus &amp; prosedur</h4><p>ALF_aktual ≈ ALF_rated × (S_rated + S_int) / (S_burden + S_int). Prosedur: pastikan arus gangguan maksimum I_f,max ≤ ALF_aktual × I_pn agar CT tidak jenuh selama koordinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CT 400/5 A kelas 5P10 (burden pengenal 15 VA, beban aktual 15 VA) mulai jenuh di atas 4.000 A. Bila arus gangguan busbar mencapai 10 kA, arus sekunder terdistorsi dan relai hilir dapat melambat sehingga margin CTI 0,25 s hilang. Latihan: Jika burden aktual turun menjadi 7,5 VA (internal loss kecil diabaikan), perkirakan kenaikan ALF_aktual secara kasar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain inti CT atau prosedur pengujian eksitasi lutut (knee-point) secara rinci (terdapat di Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjaga validitas asumsi akurasi waktu pada seluruh koordinasi arus lebih di Bab 6–15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung setting relai hanya menggunakan arus primer ideal tanpa memeriksa apakah CT penyulang sanggup menghantarkan I_k3,max tanpa saturasi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Toleransi Kurva dan Intermitensi Gangguan (Reset Characteristic)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah akumulasi waktu trip palsu (ratcheting) saat terjadi gangguan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan peran karakteristik reset (instantaneous vs electromechanical/dependent reset) dan perilaku integral energi pada gangguan intermiten.</p>
  <h4>Poin bahasan</h4><p>1. Ketentuan reset ratio dan reset time pada relai arus lebih berwaktu dependen menurut IEC 60255-151:2009 (Sumber: IEC 60255-151:2009).<br/>2. Risiko efek ratchet saat relai hilir bertipe reset lambat sedangkan relai hulu reset instan pada gangguan kabel berulang (Sumber: IEEE Std 242-2001).<br/>3. Perhitungan akumulasi integral I_tp saat terjadi gangguan transien berdurasi lebih pendek dari waktu operasi (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Reset ratio (< 100% untuk OCR, tipikal 90%–95%); t_R waktu reset; integral gangguan berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria stabilitas: samakan tipe karakteristik reset (semua instant atau semua disk-emulation) pada pasangan relai seri yang rentan gangguan busur berulang/recloser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang udara dengan auto-recloser (79) mengalami 3 gangguan singkat berjarak 0,5 s. Bila relai incoming menggunakan disk-emulation reset (t_R = 4 s) sementara penyulang reset instan, incoming dapat trip pada reclose ke-2. Latihan: Sebutkan 2 skenario lapangan yang wajib menyamakan mode reset antar-relai seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi waktu mati (dead time) dan urutan siklus auto-recloser 79 secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Mendukung koordinasi recloser–sekring pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampur mode reset instan pada relai penyulang dengan emulated-disk reset pada relai incoming di sistem dengan recloser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Karakteristik Kurva Relai Arus Lebih (DT, IEC, dan IEEE)</h2></summary>
<p><strong>Catatan:</strong> Merinci persamaan resmi dan kriteria pemilihan kurva DT, IEC SI/VI/EI/LTI, serta IEEE C37.112 untuk koordinasi waktu-arus.</p>
  <details>
  <summary><h3>A. Karakteristik Definite Time (DT) dan Independent Time</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kurva waktu konstan sebagai solusi sederhana pada jaringan pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi kerja, rumus waktu operasi, dan batas penggunaan kurva definite time (50/51-DT).</p>
  <h4>Poin bahasan</h4><p>1. Definisi kurva independent time di mana t(G) = t_op konstan untuk setiap arus di atas nilai setelan G_S (Sumber: IEC 60255-151:2009).<br/>2. Keunggulan DT pada sistem dengan arus hubung singkat hampir seragam dari ujung ke ujung penyulang pendek (Sumber: RelayProtect, 2026).<br/>3. Keterbatasan DT: menyebabkan waktu trip terlalu lama di sisi sumber jika digunakan dalam banyak tingkat seri (> 3 tingkat) (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>G_S nilai setelan arus (pickup); t_op waktu tunda tetap (s); rasio reset tipikal 0,95.</p>
  <h4>Rumus &amp; prosedur</h4><p>t(I) = t_op untuk I ≥ G_S. Prosedur: (1) tingkat terbawah t_1 = 0,05–0,10 s; (2) setiap tingkat hulu ditambah CTI tetap Δt = 0,25–0,30 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jaringan radial 4 tingkat memakai DT (CTI = 0,30 s): L4 = 0,10 s, L3 = 0,40 s, L2 = 0,70 s, L1 (incoming) = 1,00 s. Berapapun besar arus gangguan (mis. 15 kA), L1 tetap menunggu 1,00 s. Latihan: Tentukan waktu trip L1 jika terdapat 5 tingkat seri dengan CTI 0,25 s dan L5 = 0,05 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema logic selectivity untuk mengatasi penumpukan waktu DT (dibahas pada Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap kurva inverse pada Bab 5.B–E.</p>
  <h4>Kesalahan umum</h4><p>Memilih DT bertingkat pada sistem 5 level berarus gangguan tinggi sehingga energi busur api (I²t) merusak kabel dan busbar.</p>
  </details>
  <details>
  <summary><h3>B. Kurva IEC Standard Inverse (SI / Normal Inverse)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kurva standar industri paling umum untuk koordinasi jaringan distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu operasi relai IEC Standard Inverse secara eksak dan memahami sensitivitas perubahan TMS.</p>
  <h4>Poin bahasan</h4><p>1. Persamaan resmi IEC 60255-151:2009: t = TMS × [0,14 / (M^0,02 − 1)] dengan M = I/I_p (Sumber: IEC 60255-151:2009).<br/>2. Rentang efektif kurva dependen antara 2× hingga minimum 20× nilai setelan G_S (Sumber: IEC 60255-151:2009).<br/>3. Penggunaan utama SI pada penyulang distribusi yang variasi arus gangguannya antara sumber dan ujung tidak terlalu ekstrem (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>M = I/I_p (multiple of pickup); TMS (Time Multiplier Setting, tanpa satuan, ref 1,0); k = 0,14; α = 0,02.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = TMS × 0,14 / (M^0,02 − 1). Contoh perhitungan: pada M = 5, M^0,02 = 1,03272, sehingga t/TMS = 0,14/0,03272 = 4,280 s. Prosedur: hitung M, cari nilai dasar pada TMS = 1,0, lalu kalikan dengan TMS terpilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai penyulang 20 kV memakai IEC SI dengan I_p = 300 A dan TMS = 0,20. Pada gangguan I_f = 1.500 A (M = 5), waktu operasi t = 0,20 × 4.280 = 0,856 s. Latihan: Hitung waktu operasi relai tersebut jika arus gangguan naik menjadi 3.000 A (M = 10).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas karakteristik matematis IEC SI; koordinasi multi-tingkat diuraikan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan terhadap kurva VI dan EI di Bab 5.C–D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konstanta k = 0,14 (IEC SI) dengan rumus IEEE Moderately Inverse.</p>
  </details>
  <details>
  <summary><h3>C. Kurva IEC Very Inverse (VI) dan Extremely Inverse (EI)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kurva lebih curam untuk penyulang panjang atau koordinasi dengan sekring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan kemiringan waktu-arus kurva VI dan EI terhadap profil arus gangguan jaringan.</p>
  <h4>Poin bahasan</h4><p>1. Persamaan IEC Very Inverse: k = 13,5, α = 1,0 cocok untuk saluran di mana arus gangguan turun tajam akibat impedansi jalur (Sumber: IEC 60255-151:2009).<br/>2. Persamaan IEC Extremely Inverse: k = 80, α = 2,0 mendekati hukum termal I²t sehingga sangat serasi dengan sekring dan kabel (Sumber: IEC 60255-151:2009; RelayProtect, 2026).<br/>3. Risiko kehilangan selektivitas bila kurva EI dicampur sembarangan di bawah kurva SI pada gangguan rendah (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>VI (k = 13,5; α = 1,0); EI (k = 80; α = 2,0); LTI Long Time Inverse (k = 120; α = 1,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_VI = TMS × 13,5 / (M − 1). t_EI = TMS × 80 / (M² − 1). Prosedur: evaluasi apakah rasio I_f,max / I_f,min > 5; bila ya, pertimbangkan VI atau EI untuk mempercepat trip dekat sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada M = 6 dan TMS = 0,30: t_SI = 1,151 s; t_VI = 0,810 s; t_EI = 0,686 s. Terlihat EI memutus paling cepat pada arus menengah-tinggi. Latihan: Hitung perbandingan waktu EI dan VI pada M = 10 untuk TMS = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail koordinasi terhadap sekring kelas gG/K/T (dibahas penuh pada Bab 9–10).</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi strategi pencampuran kurva dan koordinasi sekring pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai EI di hulu relai SI yang menyebabkan kedua kurva saling memotong pada daerah arus gangguan menengah.</p>
  </details>
  <details>
  <summary><h3>D. Keluarga Kurva IEEE C37.112 (MI, VI, dan EI)</h3></summary>
  <p><strong>Catatan:</strong> Menguasai persamaan kurva Amerika Utara yang umum pada proyek migas dan industri multinasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu trip kurva IEEE Moderately Inverse, Very Inverse, dan Extremely Inverse beserta peran konstanta B.</p>
  <h4>Poin bahasan</h4><p>1. Bentuk umum IEEE C37.112: t = TD × [A / (M^p − 1) + B] dengan konstanta offset waktu asimtotik B (Sumber: IEEE Std 242-2001; RelayProtect, 2026).<br/>2. Parameter resmi: MI (A = 0,0515; B = 0,114; p = 0,02), VI (A = 19,61; B = 0,491; p = 2,0), EI (A = 28,2; B = 0,1217; p = 2,0) (Sumber: IEEE Std 242-2001).<br/>3. Perbedaan rentang skala TD (umumnya 0,5–15) dibandingkan TMS IEC (0,05–1,0) (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>TD (Time Dial); A, B, p konstanta kurva IEEE; nilai B memberi batas minimum waktu asimtotik meski M sangat besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = TD × (A / (M^p − 1) + B). Prosedur: hitung suku A/(M^p−1), tambahkan B, baru kalikan dengan TD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai IEEE VI (A = 19,61, B = 0,491, p = 2) dengan TD = 2,0 pada M = 5: t = 2,0 × (19,61/24 + 0,491) = 2,0 × 1,308 = 2,616 s. Latihan: Hitung waktu operasi IEEE EI (A = 28,2, B = 0,1217, p = 2) untuk TD = 1,5 pada M = 8.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kurva waktu operasi; rumus reset IEEE C37.112 tidak dirinci di subbab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ketika membaca setting sheet pabrikan Amerika Utara (SEL/GE) pada studi kasus Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konstanta B pada rumus IEEE sehingga waktu operasi simulasi pada arus besar terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Definisi Kurva Long Time Inverse (LTI) dan Penggunaan Khusus</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan beban dengan durasi starting panjang dan proteksi gangguan tanah resistansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan kurva LTI dipilih menggantikan SI/VI pada motor besar atau penyulang yang terhubung dengan heater.</p>
  <h4>Poin bahasan</h4><p>1. Rumus IEC LTI (k = 120, α = 1,0) yang memberikan penundaan panjang pada beban lebih moderat (Sumber: IEC 60255-151:2009).<br/>2. Aplikasi umum untuk proteksi beban lebih termal cadangan pada motor berinersia tinggi (t_start > 15 s) (Sumber: IEEE Std 242-2001).<br/>3. Perbedaan waktu trip LTI dibandingkan relay termal 49 dalam menjaga batas stator motor (Sumber: Blackburn & Domin, 2014).</p>
  <h4>Definisi &amp; notasi</h4><p>LTI (Long Time Inverse); k = 120, α = 1,0; t_start waktu akselerasi motor (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_LTI = TMS × 120 / (M − 1). Prosedur: pastikan t_LTI(LRC) > t_start + margin 2 s namun < t_stall panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan I_FLA = 100 A, pickup 125 A, LRC = 600 A (M = 4,8), dan t_start = 16 s. Dengan LTI TMS = 0,60: t_LTI = 0,60 × 120 / 3,8 = 18,95 s (> 16 s, aman saat start). Latihan: Tentukan TMS minimum agar t_LTI = 20 s pada M = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi thermal overload image (49) berbasis model termal I²t eksponensial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan kurva motor yang dibahas lebih mendalam pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva SI biasa untuk motor berinersia tinggi sehingga motor selalu trip sebelum mencapai kecepatan penuh.</p>
  </details>
  <details>
  <summary><h3>F. Kriteria Pemilihan Jenis Kurva Berdasarkan Topologi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks keputusan praktis untuk memilih DT, SI, VI, atau EI pada tiap segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi pencampuran dan penyeragaman kurva yang meminimalkan waktu trip total sekaligus mencegah persilangan.</p>
  <h4>Poin bahasan</h4><p>1. Rasio arus gangguan busbar dekat vs ujung sebagai indikator utama pemilihan SI, VI, atau EI (Sumber: RelayProtect, 2026).<br/>2. Kaidah emas: gunakan satu keluarga kurva yang sama untuk seluruh relai seri bila memungkinkan agar kemiringan sejajar (Sumber: IEEE Std 242-2001).<br/>3. Pengecualian pencampuran kurva: relai hulu yang harus berkoordinasi dengan sekring distribusi wajib memakai EI atau VI (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan kurva; rasio variasi arus R_f = I_f,max / I_f,min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: R_f < 2 → DT/SI; 2 ≤ R_f ≤ 5 → SI/VI; R_f > 5 atau ada sekring hilir → VI/EI. Prosedur: pilih kurva dari hilir ke hulu lalu verifikasi apakah tidak ada persilangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang pedesaan 20 kV sepanjang 28 km memiliki I_f,max = 4.200 A di GI dan I_f,min = 600 A di ujung (R_f = 7,0) dengan banyak fuse cut-out di percabangan. Kurva terbaik pada recloser/relai adalah IEC EI atau VI. Latihan: Tentukan kurva yang paling tepat untuk penyulang kabel pabrik sepanjang 80 m (R_f = 1,15).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk proteksi arus lebih non-terarah dan terarah; tidak mencakup skema jarak (21).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan langsung diterapkan dalam perhitungan berjenjang Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih kurva SI hanya karena menjadi nilai default pabrikan relai tanpa mengevaluasi nilai R_f jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metodologi Penyetelan Berjenjang (Grading) Arus Lebih</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan langkah operasional perhitungan pickup, TMS/TD berjenjang, studi kasus 3 tingkat radial, koordinasi elemen 50, dan solusi ruang waktu sempit.</p>
  <details>
  <summary><h3>A. Metode Perhitungan Pickup (I_p) Relai Fasa (51)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang arus awal kerja yang kebal beban puncak namun peka terhadap gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang legal nilai pickup relai fasa berdasarkan arus beban maksimum dan arus gangguan minimum ujung penyulang.</p>
  <h4>Poin bahasan</h4><p>1. Batas bawah pickup: 1,15×–1,25× arus beban maksimum (1,2×–1,5× tipikal) agar kebal beban lebih singkat (Sumber: RelayProtect, 2026).<br/>2. Batas atas pickup: maksimum 0,5×–0,7× arus gangguan 2 fasa minimum di ujung zona (faktor sensitivitas ≥ 1,5–2,0) (Sumber: IEEE Std 242-2001).<br/>3. Faktor pembulatan ke nilai tap sekunder terdekat sesuai resolusi relai digital (umumnya 0,01 A atau 0,05× I_n) (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>I_load,max arus beban puncak; I_k2,min arus hubung singkat 2 fasa minimum; SF (Sensitivity Factor) = I_k2,min / I_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1,2 × I_load,max ≤ I_p ≤ I_k2,min / 1,5. Prosedur: (1) peroleh I_load,max dan I_k2,min; (2) hitung batas bawah dan atas; (3) pilih nilai di dalam rentang dan konversikan ke arus sekunder CT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang 20 kV (CT 300/5 A) berbeban puncak 210 A dan I_k2,min = 1.150 A. Batas bawah = 1,2×210 = 252 A; batas atas = 1.150/1,5 = 767 A. Dipilih I_p = 270 A (4,50 A sekunder; SF = 4,26). Latihan: Tentukan rentang legal I_p untuk penyulang berbeban 160 A dengan CT 200/5 A dan I_k2,min = 420 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan elemen pickup tegangan-terkontrol (51V) pada generator sinkron.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama dalam contoh koordinasi 3 tingkat pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel pickup tepat pada 100% I_FLA trafo/penyulang sehingga relai trip saat beban puncak musiman atau start beban ringan.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan TMS/TD Berjenjang dari Hilir ke Hulu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai TMS setiap relai seri agar seluruh kurva mempertahankan jeda CTI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur iteratif perhitungan TMS dari penyulang terbawah menuju incoming trafo menggunakan rumus invers IEC 60255-151.</p>
  <h4>Poin bahasan</h4><p>1. Urutan mutlak dari gawai hilir menuju sumber sesuai rekomendasi IEEE Std 242-2001 Pasal 15.7 (Sumber: IEEE Std 242-2001).<br/>2. Penetapan TMS terendah pada penyulang ujung (tipikal 0,05–0,10 s pada kondisi gangguan maksimum atau batas minimum relai) (Sumber: Tiza Group, 2026).<br/>3. Perhitungan TMS hulu: t_target = t_hilir(I_f,max) + CTI, lalu selesaikan TMS = t_target × (M^α − 1) / k (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>t_target waktu minimum relai hulu; TMS_hulu faktor pengali waktu; I_f,max arus gangguan maksimum di busbar hilir.</p>
  <h4>Rumus &amp; prosedur</h4><p>TMS_hulu = [t_hilir(I_f,max) + CTI] × (M_hulu^α − 1) / k. Prosedur: (1) hitung t_hilir di I_f,max; (2) tambahkan CTI; (3) hitung M_hulu = I_f,max / I_p,hulu; (4) hitung TMS_hulu dan bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R_hilir (IEC SI, I_p = 200 A, TMS = 0,10) pada I_f,max = 2.000 A (M = 10) bekerja dalam t_1 = 0,297 s. Dengan CTI = 0,30 s, t_target = 0,597 s. Untuk R_hulu (I_p = 400 A, M = 5), faktor dasar = 4,280 s, maka TMS_hulu = 0,140 → dipilih 0,14. Latihan: Ulangi perhitungan TMS_hulu bila CTI yang disyaratkan adalah 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua tingkat berurutan dengan jenis kurva sama (IEC SI); koordinasi tingkat ketiga diperluas di Bab 6.C.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 ke Bab 6.C (studi kasus penuh 3 tingkat).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan TMS ke bawah (mis. 0,139 → 0,13) sehingga margin waktu aktual turun di bawah CTI minimum.</p>
  </details>
  <details>
  <summary><h3>C. Studi Hitung Lengkap: Koordinasi 3 Tingkat Radial (Penyulang–Incoming–Sumber)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pickup, TMS, dan pemeriksaan CTI pada satu sistem radial nyata 20 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan satu contoh numerik penuh tiga tingkat relai seri dari penyulang hingga incoming gardu induk dan memverifikasi tidak ada crossing.</p>
  <h4>Poin bahasan</h4><p>1. Data sistem: GI 150/20 kV (30 MVA), Bus 20 kV (I_f,max = 10 kA), Penyulang A (I_load = 180 A, CT 300/5 A), Incoming 20 kV (I_load = 866 A, CT 1200/5 A), Sisi 150 kV (I_ref = 1.200 A) (Sumber: SPLN T5.002-1:2010).<br/>2. Penetapan kurva seragam IEC Standard Inverse dengan CTI = 0,30 s di seluruh titik uji (Sumber: IEC 60255-151:2009).<br/>3. Verifikasi tabel waktu trip di dua arus uji: 3.000 A (gangguan menengah penyulang) dan 10.000 A (gangguan busbar 20 kV) (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>R_1 penyulang, R_2 incoming 20 kV, R_3 sisi 150 kV terkonversi ke 20 kV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: t_R2(I) − t_R1(I) ≥ 0,30 s dan t_R3(I) − t_R2(I) ≥ 0,30 s pada kedua arus uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R_1 (I_p = 240 A, TMS = 0,12): pada 3 kA t = 0,324 s; pada 10 kA t = 0,217 s. R_2 (I_p = 1.050 A, TMS = 0,21): pada 3 kA t = 1,386 s (Δt = 1,061 s); pada 10 kA t = 0,638 s (Δt = 0,421 s). Latihan: Tentukan TMS minimum R_3 (I_p = 1.350 A ref 20 kV) agar berjarak ≥ 0,30 s dari R_2 pada 10 kA.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas koordinasi fasa 51; elemen instan 50 ditambahkan pada Bab 6.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka numerik yang dapat direplikasi pada ETAP/SKM di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji koordinasi di arus 3.000 A tanpa memeriksa bahwa di arus 10.000 A kedua kurva sudah terlalu dekat.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Elemen Instantaneous (50) Tanpa Overreach</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pemutusan gangguan besar dekat sumber sekaligus menjaga selektivitas zona.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas arus setelan elemen 50 (high-set) agar tidak salah trip akibat gangguan di sisi sekunder trafo atau busbar hilir.</p>
  <h4>Poin bahasan</h4><p>1. Kaidah 1,25×–1,30× arus gangguan maksimum di sisi hilir (mis. sekunder trafo atau ujung saluran) sebagai batas bawah elemen 50 (Sumber: Tiza Group, 2026).<br/>2. Pencegahan transient overreach akibat komponen arus searah (DC offset) pada awal gangguan asimetris (Sumber: IEC 60255-151:2009).<br/>3. Peran tunda pendek (50-TD = 0,04–0,06 s) bila diperlukan untuk menolak overreach atau menyelaraskan dengan sekring (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>I_50 arus setelan instantaneous (A); k_ov faktor pengaman overreach (1,25–1,35); I_k3,hilir arus gangguan maksimum di busbar berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_50 ≥ 1,25 × I_k3,hilir (dan ≥ 12 × I_FLA bila mengamankan trafo). Prosedur: (1) hitung arus gangguan maksimum di busbar hilir; (2) kalikan 1,25–1,30; (3) bandingkan dengan inrush dan arus gangguan lokal I_k3,lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.000 kVA 20/0,4 kV memiliki I_FLA = 28,9 A dan arus gangguan sekunder terkonversi ke primer = 577 A. Setelan 50 primer ≥ 1,3×577 = 750 A (dan > 12×28,9 = 347 A). Pada bus 20 kV dengan I_k3 = 4.500 A, elemen 50 siap memutus gangguan primer secara instan. Latihan: Tentukan apakah elemen 50 aman diaktifkan jika I_k3,lokal = 800 A sementara 1,3×I_k3,hilir = 750 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan overreach khusus elemen jarak zona 1 (dibahas pada Buku 42).</p>
  <h4>Keterkaitan</h4><p>Menutup celah koordinasi di arus tinggi yang ditemukan pada Bab 4.C dan Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel elemen 50 terlalu rendah sehingga ikut trip saat terjadi gangguan hubung singkat di sisi tegangan rendah transformator.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian dan Optimasi Kurva ketika Koordinasi Terjepit</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan situasi praktis di mana batas atas utilitas PLN tidak memberi ruang bagi CTI penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan taktik teknik untuk memulihkan selektivitas ketika waktu trip maksimum yang diizinkan oleh penyedia jaringan terbatas.</p>
  <h4>Poin bahasan</h4><p>1. Penggantian keluarga kurva dari SI ke VI/EI pada relai hilir agar turun lebih curam di arus tinggi (Sumber: RelayProtect, 2026).<br/>2. Penambahan elemen 50 atau pemangkasan waktu tunda pada penyulang bawah untuk menarik seluruh tumpukan kurva ke bawah (Sumber: IEEE Std 242-2001).<br/>3. Alternatif komunikasi blocking (logic selectivity / GOOSE) atau pengajuan perubahan setting resmi ke utilitas PLN (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang koordinasi (headroom); waktu batas utilitas t_util (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eskalasi: (1) uji pengurangan CTI sesuai teknologi digital (0,20 s); (2) optimasi kurva hilir; (3) aktifkan 50 hilir; (4) jika tetap gagal, terapkan interlocking komunikasi atau terima selektivitas parsial terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Utilitas PLN membatasi waktu incoming pabrik pada t_util = 0,70 s di 8 kA. Bila tumpukan 3 tingkat dengan CTI 0,30 s menuntut 0,90 s, beralih ke relai digital (CTI = 0,20 s) dan kurva VI menurunkan kebutuhan menjadi 0,55 s (lulus di bawah 0,70 s). Latihan: Sebutkan 2 risiko jika batas PLN dilanggar tanpa persetujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi kontrak jual-beli tenaga listrik (PJBTL).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan pemecahan masalah saat simulasi ETAP/SKM di Bab 17 gagal memenuhi CTI.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai pickup relai hulu secara sembarangan untuk mengejar ruang waktu sehingga melanggar batas overload peralatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Koordinasi Proteksi Gangguan Tanah (50N/51N/51G/NGR/SEF)</h2></summary>
<p><strong>Catatan:</strong> Membahas pemisahan kurva tanah dari fasa, perbandingan residual 3-CT vs CBCT, sistem solidly grounded, koordinasi NGR 20 kV, serta SEF.</p>
  <details>
  <summary><h3>A. Mengapa Koordinasi Fasa Tidak Peka Terhadap Gangguan Tanah</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran vital koordinasi arus sisa (50N/51N/50G/51G) terpisah dari elemen fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan relai fasa 51 dalam mendeteksi gangguan 1 fasa-tanah impedansi tinggi dan bagaimana relai tanah mengatasinya.</p>
  <h4>Poin bahasan</h4><p>1. Perbandingan besar arus gangguan tanah resistansi tinggi (mis. 50–150 A) versus pickup fasa (300–600 A) (Sumber: IEEE Std 242-2001).<br/>2. Keunggulan pengaturan pickup gangguan tanah pada 10%–30% arus beban nominal karena arus netral normal mendekati nol (Sumber: RelayProtect, 2026).<br/>3. Perbedaan penyadapan arus residual (50N/51N dari penjumlahan 3 CT) vs Core Balance CT (50G/51G) (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>I_0 arus urutan nol; I_N = 3·I_0 arus residual (A); CBCT (Core Balance Current Transformer).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensitivitas tanah: SF_G = I_k1,min / I_p,G ≥ 2,0. Prosedur: (1) pisahkan lembar TCC gangguan tanah dari fasa; (2) tetapkan pickup tanah lebih rendah (10%–25% I_n); (3) periksa bebas false trip akibat ketidakseimbangan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang 20 kV ber-CT 400/5 A (I_p,fasa = 480 A) mengalami gangguan pohon menyentuh kawat dengan arus 140 A. Relai 51 fasa tidak melihatnya, sedangkan 51N dengan pickup 60 A (15% I_n) langsung mendeteksi (SF_G = 2,33). Latihan: Tentukan pickup minimum 51N agar kebal terhadap arus ketidakseimbangan beban sebesar 12 A (faktor aman 2,5×).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi gangguan tanah terbatas (64REF) yang telah dibahas mendalam pada Buku 44.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi fasa (Bab 6) dan menjadi prasyarat koordinasi NGR (Bab 7.D).</p>
  <h4>Kesalahan umum</h4><p>Menyetel pickup 51N sama tingginya dengan 51 fasa sehingga gangguan hubung tanah resistansi tinggi gagal diputus.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Residual Connection (51N) vs Core Balance CT (51G)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi error penjumlahan CT yang memicu salah trip saat arus start motor atau gangguan fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi dan batas sensitivitas koneksi residual 3-CT terhadap sensor CBCT tunggal pada penyulang bertegangan rendah/menengah.</p>
  <h4>Poin bahasan</h4><p>1. Munculnya arus residual semu (false residual current) saat salah satu CT fasa mengalami saturasi berbeda pada start motor besar (Sumber: IEEE Std 242-2001).<br/>2. Keunggulan CBCT karena seluruh 3 konduktor fasa melewati satu jendela inti magnetik sehingga arus seimbang saling meniadakan secara fisik (Sumber: Blackburn & Domin, 2014).<br/>3. Penempatan wajib kabel selubung/screen di luar atau dikembalikan melewati jendela CBCT agar tidak membatalkan pembacaan arus gangguan (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>I_err,res arus residu semu; rasio CBCT umum 50/1 A atau 100/1 A; screen kabel MV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas pickup 51N ≥ 10%–20% I_pn CT; batas pickup 51G dengan CBCT dapat turun hingga 5–10 A primer. Prosedur: selalu beri tunda minimum 0,05–0,10 s pada 50N bila memakai koneksi 3-CT untuk menolak transien saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 6,6 kV dengan CT 200/5 A memiliki arus start 1.200 A; saturasi ringan menyebabkan arus residu semu 18 A. Relai 51N setelan 15 A trip palsu saat start. Solusi: ganti dengan CBCT 50/1 A yang tidak terpengaruh arus fasa. Latihan: Jelaskan apa yang terjadi bila kawat pembumian armor kabel MV melewati jendela CBCT hanya satu arah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi mekanik maupun pengujian rasio CBCT di pabrik.</p>
  <h4>Keterkaitan</h4><p>Berperan penting dalam koordinasi motor dan penyulang kabel di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan kawat ground selubung kabel melewati CBCT sekali jalan sehingga arus gangguan kembali melalui screen dan terbaca nol oleh relai.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Gangguan Tanah pada Sistem Pembumian Langsung (Solidly Grounded)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola arus gangguan tanah besar yang sering melampaui arus hubung singkat 3 fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kurva 50N/51N pada sistem LV/MV solidly grounded agar cepat mengamankan bahaya kejut listrik dan tidak salah trip.</p>
  <h4>Poin bahasan</h4><p>1. Ciri khas sistem solidly grounded: I_k1 dapat mencapai 80%–120% I_k3 sehingga koordinasi waktu harus sangat ketat (Sumber: IEC 60909-0:2016).<br/>2. Persyaratan waktu pemutusan maksimum proteksi sentuh tidak langsung (mis. 0,4 s untuk sirkuit akhir 230/400 V) menurut PUIL 2020 (Sumber: PUIL 2020).<br/>3. Penggunaan kurva Definite Time atau IEC SI bertingkat pada 51N agar koordinasi tidak terpotong di arus besar (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem TN-S/TN-C-S; Z_s impedansi loop gangguan tanah; t_max waktu pemutusan otomatis suplai (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sentuh tak langsung: I_a × Z_s ≤ U_0 (230 V untuk 400 V LN). Prosedur: plot kurva 51G utama dengan batas waktu sesuai PUIL 2020 serta uji CTI terhadap MCCB/RCD hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sirkuit distribusi 400 V dengan U_0 = 230 V memiliki Z_s = 0,46 Ω sehingga arus gangguan tanah = 500 A. Gawai harus trip dalam waktu ≤ 5 s (untuk distribusi utama) atau ≤ 0,4 s (sirkuit akhir). Latihan: Hitung Z_s maksimum agar gawai dengan arus trip 1.150 A bekerja otomatis sesuai batas PUIL 2020.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan elektrode pembumian (dibahas pada rumpun Pembumian dan Proteksi Petir).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan koordinasi tegangan rendah pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tunda 51G panel utama LVMDP di atas 1,0 s tanpa memverifikasi energi busur tanah dan batas sentuh PUIL 2020.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Gangguan Tanah pada Sistem Berimpedansi (NGR/NER)</h3></summary>
  <p><strong>Catatan:</strong> Membatasi arus gangguan tanah menggunakan resistor netral dan mengoordinasikannya secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus gangguan maksimum sistem NGR serta menyusun koordinasi relai 51N penyulang terhadap proteksi cadangan netral trafo (51GN/51G-NGR).</p>
  <h4>Poin bahasan</h4><p>1. Perhitungan arus batas NGR (I_NGR = V_LN / R_NGR), contoh tipikal 300 A atau 500 A selama 10 s pada sistem 20 kV PLN (Sumber: SPLN T5.002-1:2010).<br/>2. Pemilihan kurva Definite Time sebagai pasangan paling stabil karena arus gangguan tanah hampir konstan dari pangkal ke ujung penyulang (Sumber: IEEE Std 242-2001).<br/>3. Urutan koordinasi: 51N penyulang → 51N incoming 20 kV → 51G netral trafo (51GN) yang memutus sebelum rating waktu NGR (10 s) habis (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>R_NGR tahanan pembumian netral (Ω); I_NGR arus batas tanah (A); t_NGR rating termal durasi NGR (umumnya 10 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_NGR = V_LL / (√3 × R_NGR). Prosedur: (1) tetapkan I_p penyulang 10%–15% I_NGR; (2) beri tunda bertingkat 0,30 s hingga 51GN; (3) pastikan t_51GN ≤ 0,5 × t_NGR agar NGR tidak terbakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 20 kV (V_LN = 11.547 V) memakai NGR 40 Ω (I_NGR = 289 A, rating 10 s). Koordinasi DT: penyulang 51N = 40 A (t = 0,20 s); incoming 51N = 50 A (t = 0,50 s); netral trafo 51GN = 60 A (t = 0,80 s). Semua trip jauh sebelum 10 s. Latihan: Hitung arus maksimum NGR 12 Ω pada sistem 20 kV dan cek daya disipasi termal P = I²R.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem pembumian kumparan Petersen (resonant grounding) secara detail.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep koordinasi tanah ke jaringan distribusi menengah Bab 12 dan studi kasus PLN Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva EI pada relai 51N sistem NGR 40 Ω sehingga arus gangguan kecil menghasilkan waktu trip terlalu lambat melewati 10 s.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Gangguan Tanah Sensitif (SEF / 64G / 51GS)</h3></summary>
  <p><strong>Catatan:</strong> Menangani gangguan tanah impedansi sangat tinggi di saluran udara maupun jaringan tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setting SEF (Sensitive Earth Fault) untuk mendeteksi kawat putus jatuh ke tanah kering atau permukaan aspal.</p>
  <h4>Poin bahasan</h4><p>1. Keterbatasan 51N standar ketika arus gangguan hanya 5–20 A akibat resistansi tanah sangat tinggi (Sumber: Blackburn & Domin, 2014).<br/>2. Penyetelan SEF dengan tunda waktu panjang (1,0–3,0 s) agar tidak terganggu oleh ketidakseimbangan kapasitif atau transien switching (Sumber: SPLN T5.002-1:2010).<br/>3. Integrasi alarm vs trip pada sistem industri yang membutuhkan kontinuitas tinggi namun tetap aman secara hukum (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>SEF (Sensitive Earth Fault); I_sef arus setelan sangat rendah (2–10 A primer); t_sef waktu tunda (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: I_sef > 2 × I_capacitive,max jaringan, dengan t_sef jauh di atas waktu trip 51N normal agar koordinasi gangguan besar tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang udara 20 kV melalui area kering memiliki arus gangguan kawat jatuh 8 A. Relai SEF dengan CT CBCT disetel I_sef = 5 A dan t_sef = 2,0 s (alarm atau trip selektif). Latihan: Mengapa relai SEF tidak boleh disetel instan (0,05 s)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deteksi arc-fault tingkat sirkuit akhir bangunan (AFDD).</p>
  <h4>Keterkaitan</h4><p>Melengkapi portofolio proteksi tanah Bab 7 dan menjadi jembatan menuju directional ground fault (67N) di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyetel SEF tanpa memperhitungkan arus pengisian kapasitif alami penyulang kabel panjang sehingga relai sering alarm palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Koordinasi Proteksi Arus Lebih Terarah (67/67N)</h2></summary>
<p><strong>Catatan:</strong> Membahas polarisasi tegangan 90°, koordinasi 67N pada sistem NGR, saluran paralel, voltage memory, serta uji arah commissioning.</p>
  <details>
  <summary><h3>A. Prinsip Arah Arus Lebih (67) dan Polarisasi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah aliran arus gangguan pada jaringan paralel atau ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep Characteristic Angle (RCA/MTA) dan sambungan 90° quadrature pada relai directional overcurrent 67.</p>
  <h4>Poin bahasan</h4><p>1. Kegagalan OCR non-terarah (50/51) memisahkan gangguan pada dua penyulang paralel atau jaringan loop tertutup (Sumber: Blackburn & Domin, 2014).<br/>2. Sambungan 90° quadrature: arus I_A dibandingkan terhadap tegangan polarisasi V_BC dengan sudut MTA tipikal 30°–45° (Sumber: IEEE Std 242-2001).<br/>3. Penentuan zona trip maju (forward) dan zona blok mundur (reverse) di sepanjang batas sudut ±90° dari garis MTA (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>MTA (Maximum Torque Angle) atau RCA (Relay Characteristic Angle); V_pol tegangan polarisasi; zona forward = MTA ± 90°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi/keputusan arah: S_dir = |I_A|·|V_BC|·cos(θ − MTA) > 0 → forward. Prosedur: (1) periksa polaritas CT dan PT; (2) pilih MTA 30° atau 45° sesuai rasio X/R saluran; (3) uji injeksi sudut fasa maju dan mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai 67 dipasang dengan MTA = 45° (sambungan 90°, V_pol = V_BC). Bila saat gangguan sudut arus I_A mendahului V_BC sebesar 25° (dalam rentang −45° hingga +135°), relai memutuskan gangguan forward dan diizinkan trip. Latihan: Tentukan apakah relai 67 (MTA = 45°) memblok atau men-trip bila sudut I_A terhadap V_BC adalah 185°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas elemen arah daya balik generator (32) yang spesifik untuk proteksi prime mover.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi OCR non-terarah (Bab 6) menuju skema jaringan loop dan paralel (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memasang polaritas PT atau CT terbalik tanpa uji arah injeksi sehingga relai memblok gangguan internal dan trip pada gangguan eksternal.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Directional Earth Fault (67N) pada Sistem Ber-NGR dan Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan gangguan tanah pada penyulang paralel tanpa memutus penyulang sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tegangan polarisasi urutan nol (3V_0) dan sudut MTA untuk koordinasi 67N pada sistem NGR serta jaringan kabel panjang.</p>
  <h4>Poin bahasan</h4><p>1. Pengukuran tegangan residual 3V_0 dari belitan terbuka delta PT (open-delta) sebagai acuan polarisasi 67N (Sumber: Blackburn & Domin, 2014).<br/>2. Perbedaan sudut MTA 67N: mendekati 0° pada sistem pembumian resistansi (NGR), sekitar −45° pada solidly grounded, dan +90° (wattmetric) pada sistem terisolasi (Sumber: SPLN T5.002-1:2010).<br/>3. Risiko kehilangan polarisasi pada gangguan tanah dekat sumber bila tegangan 3V_0 terlalu rendah (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>3V_0 = V_A + V_B + V_C tegangan urutan nol; I_N = 3I_0 arus urutan nol; V_pol,min ambang tegangan polarisasi minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan PT terhubung bintang-terbuka delta memiliki tegangan pengenal 110/3 V per fasa sekunder; (2) tetapkan MTA sesuai jenis pembumian; (3) verifikasi 3V_0 > V_pol,min (mis. 5 V sekunder) pada gangguan ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 20 kV dengan NGR 40 Ω (arus gangguan tanah 289 A) memakai relai 67N pada dua saluran paralel dengan MTA = 0° terhadap −3V_0. Gangguan tanah pada saluran A mengirim arus maju di ujung A1/A2 dan arus mundur di B2, sehingga hanya A1 & A2 trip. Latihan: Mengapa sistem terisolasi tidak memakai MTA = 0° untuk 67N?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema kompensasi arus kapasitif penuh pada kumparan Petersen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem NGR Bab 7.D dengan koordinasi jaringan paralel di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai sudut MTA default 45° induktif pada sistem NGR murni yang hampir resistif 0°.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Dua Penyulang Paralel dengan Relai 51 dan 67</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan saluran terganggu secepat mungkin tanpa memutus suplai paralel yang sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kombinasi relai non-terarah (51) di sisi sumber dan relai terarah (67) di sisi beban pada konfigurasi penyulang kembar.</p>
  <h4>Poin bahasan</h4><p>1. Penempatan relai 51 di sisi pengirim (sending end) dan relai 67 menghadap ke busbar di sisi penerima (receiving end) (Sumber: IEEE Std 242-2001).<br/>2. Urutan kerja saat gangguan di penyulang A: 67 di A-penerima trip cepat (mis. 0,10 s), disusul 51 di A-pengirim (0,35 s) tanpa men-trip saluran B (Sumber: Blackburn & Domin, 2014).<br/>3. Penyelarasan CTI antara 67 penerima dan 51 pengirim saat beban berpindah ke satu penyulang tersisa (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Sending end (sisi sumber); receiving end (sisi beban); I_load,N-1 arus beban saat satu saluran keluar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan setelan: I_p,51 ≥ 1,2 × (2 × I_load,normal) untuk menahan beban penuh pada 1 penyulang tersisa; waktu t_67,penerima < t_51,pengirim − CTI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kabel paralel masing-masing membawa 150 A normal (total 300 A). Saat satu kabel trip, kabel sehat membawa 300 A sehingga pickup 51 pengirim harus ≥ 1,2×300 = 360 A. Relai 67 penerima disetel 0,15 s dan 51 pengirim 0,45 s (CTI = 0,30 s). Latihan: Apa yang terjadi jika pickup 51 pengirim disetel 1,2×150 = 180 A?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema line differential 87L berbasis serat optik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi koordinasi ring/loop pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel pickup 51 penyulang paralel hanya berdasarkan setengah beban normal sehingga saluran sehat ikut trip overload setelah saluran terganggu terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Dead-Zone Tegangan (Zero-Voltage) dan Memory Polarization</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepastian arah trip saat gangguan 3 fasa tepat di busbar menjatuhkan tegangan ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana relai 67 menghindari kegagalan arah pada close-in 3-phase fault dengan voltage memory.</p>
  <h4>Poin bahasan</h4><p>1. Hilangnya tegangan polarisasi (V_BC ≈ 0) ketika gangguan 3 fasa terjadi persis di terminal busbar tempat PT terpasang (Sumber: IEEE Std 242-2001).<br/>2. Mekanisme memory polarization pada relai numerik yang menyimpan fasor tegangan pra-gangguan selama beberapa siklus (mis. 50–200 ms) (Sumber: Blackburn & Domin, 2014).<br/>3. Perbedaan opsi fallback saat memory habis: mode block (aman) versus non-directional trip (andal) (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Memory voltage duration (s/siklus); close-in fault (gangguan sangat dekat busbar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa durasi voltage memory di manual relai digital; (2) pastikan waktu tunda 67 untuk gangguan close-in lebih pendek dari durasi memory; (3) tentukan kebijakan fallback secara terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai 67 memiliki durasi memory 200 ms. Jika tunda elemen 67 disetel 0,40 s pada gangguan close-in 3 fasa, tegangan memory habis sebelum waktu trip tercapai. Solusi: gunakan elemen 67-instantaneous/high-set dengan tunda 0,05 s. Latihan: Sebutkan risiko jika fallback disetel non-directional pada saluran paralel.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas polarisasi tegangan pada relai 67; tidak merinci arsitektur memori DSP (lihat Buku 46).</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain keandalan 67 pada Bab 8.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menunda operasi relai 67 selama 0,6 s tanpa menguji apakah voltage memory masih aktif selama durasi tunda tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Arah dengan Uji Beban (Load Check) dan Injeksi Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjamin relai 67/67N bekerja di kuadran yang benar sebelum sistem dioperasikan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur pengujian sudut fasa arus beban normal dan simulasi gangguan maju/mundur pada commissioning relai arah.</p>
  <h4>Poin bahasan</h4><p>1. Pemeriksaan fasor sudut beban (arus I_A, I_B, I_C terhadap V_AN, V_BN, V_CN) pada faktor daya beban terukur (Sumber: IEEE Std 242-2001).<br/>2. Uji injeksi sekunder menggunakan test set 3 fasa pada sudut tepat MTA (harus trip) dan MTA + 180° (harus blok) (Sumber: IEC 60255-1:2022).<br/>3. Dokumentasi berita acara commissioning lengkap dengan diagram fasor dan polaritas kabel CT/PT (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Load check (uji beban bertegangan); batas sudut operasi = MTA ± 88° (dengan hysteresis ±2°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) catat MW dan MVAR aktual; (2) hitung sudut beban teoritis cos⁻¹(PF); (3) bandingkan dengan pembacaan phasor relai (selisih ≤ ±5°); (4) verifikasi status blokir saat sudut diputar 180°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban memiliki PF = 0,85 lagging (sudut arus tertinggal 31,8° dari tegangan fasa). Jika relai membaca +148,2° (terbalik 180°), maka polaritas CT harus segera dikoreksi sebelum energisasi. Latihan: Berapa sudut ideal I_A terhadap V_BC jika beban bersifat resistif murni (PF = 1,0)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi perangkat uji injeksi sekunder maupun standar keselamatan kerja tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan langsung berhubungan dengan protokol uji commissioning di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji arah beban hidup (in-service load check) setelah penggantian kabel CT di panel switchgear.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Koordinasi Sekring (Fuse–Fuse dan Fuse–Relay)</h2></summary>
<p><strong>Catatan:</strong> Membahas MMT/TCT, kaidah 75%, I²t sub-siklus, koordinasi sekring–relai dua arah, dan aturan tabel pabrikan.</p>
  <details>
  <summary><h3>A. Karakteristik Sekring: Minimum Melting Time (MMT) dan Total Clearing Time (TCT)</h3></summary>
  <p><strong>Catatan:</strong> Membaca dua kurva batas sekring sebagai dasar koordinasi seri tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan MMT dan TCT serta aturan 75% IEEE Std 242 untuk mencegah kelelahan termal (fuse damage) pada sekring hulu.</p>
  <h4>Poin bahasan</h4><p>1. Definisi MMT (waktu mulai meleleh elemen perak/tembaga) dan TCT (waktu pemutusan busur sempurna) (Sumber: IEEE Std 242-2001).<br/>2. Kaidah 75% MMT: TCT sekring hilir tidak boleh melebihi 75% dari MMT sekring hulu pada arus gangguan maksimum bersama (Sumber: IEEE Std 242-2001).<br/>3. Faktor suhu lingkungan dan beban berulang (fatigue) yang menggeser MMT sekring ke kiri bawah (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>MMT (Minimum Melting Time, s); TCT (Total Clearing Time, s); rasio 0,75 untuk margin pre-loading & fatigue.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria koordinasi sekring–sekring: TCT_hilir(I_f,max) ≤ 0,75 × MMT_hulu(I_f,max). Prosedur: plot TCT hilir dan 0,75×MMT hulu pada kertas TCC lalu pastikan tidak ada persilangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gangguan 2.500 A, sekring hilir 63 A memiliki TCT = 0,045 s, sedangkan sekring hulu 160 A memiliki MMT = 0,075 s. Batas 75% MMT = 0,056 s. Karena 0,045 s ≤ 0,056 s, koordinasi lulus aman. Latihan: Evaluasi jika sekring hulu diganti 125 A dengan MMT = 0,050 s pada arus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail konstruksi mekanik fuse-link maupun standar pengujian uji hubung singkat pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar koordinasi sekring–relai (Bab 9.C) dan recloser–sekring (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kurva MMT hilir dengan MMT hulu sehingga saat sekring hilir memutus busur, sekring hulu sudah setengah meleleh.</p>
  </details>
  <details>
  <summary><h3>B. Sekring Pembatas Arus (Current-Limiting Fuse) dan Let-Through Energy (I²t)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kurva I²t pada daerah waktu sub-siklus (< 10 ms) untuk melindungi switchgear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemangkasan arus puncak (cut-off current) dan koordinasi energi I²t pada sekring HBC/HRC tegangan rendah maupun menengah.</p>
  <h4>Poin bahasan</h4><p>1. Mekanisme pemotongan arus puncak sebelum mencapai nilai prospektif maksimum pada durasi < 0,01 s (Sumber: IEC 60947-2:2017).<br/>2. Aturan koordinasi sub-siklus: total clearing I²t sekring hilir ≤ pre-arcing (melting) I²t sekring hulu (Sumber: IEEE Std 242-2001).<br/>3. Perbedaan sekring kelas gG (beban umum), aM (motor backup), dan backup fuse MV (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>I_p prospektif (kA); I_cut-off arus puncak terpotong (kA); melting I²t dan total clearing I²t (A²·s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sub-siklus: (I²t)_TCT,hilir < (I²t)_MMT,hulu. Prosedur: baca nilai I²t dari katalog pabrikan pada arus I_k3,max karena kurva TCC biasa berhenti pada t = 0,01 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sekring HRC 100 A gG memiliki total clearing I²t = 28.000 A²·s pada 50 kA. Sekring hulu 250 A gG memiliki melting I²t = 95.000 A²·s. Karena 28.000 < 95.000 (rasio ~0,29), koordinasi terjamin bahkan di bawah 10 ms. Latihan: Tentukan apakah sekring hulu 160 A (melting I²t = 26.000 A²·s) masih selektif terhadap sekring hilir 100 A tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan busur api kuarsa di dalam tabung keramik sekring.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis back-up protection (cascading) pada panel LV di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca kurva TCC di atas 0,01 s untuk menentukan selektivitas sekring pada busbar dengan arus hubung singkat 50 kA.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Sekring Hulu dengan Relai Arus Lebih Hilir</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar relai sekunder tidak menyilang kurva 75% MMT sekring utilitas primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur kurva dan pickup relai sisi sekunder trafo agar selalu di bawah batas MMT sekring cut-out/HBC di sisi primer.</p>
  <h4>Poin bahasan</h4><p>1. Alasan teknis mengapa kurva IEC Extremely Inverse (EI) atau IEEE VI/EI dipilih agar sejajar dengan kemiringan sekring (Sumber: RelayProtect, 2026).<br/>2. Penambahan margin waktu 0,15–0,25 s antara kurva relai hilir dan garis 0,75×MMT sekring hulu (Sumber: IEEE Std 242-2001).<br/>3. Konversi arus sekring sisi primer ke tegangan sekunder (atau sebaliknya) termasuk faktor 0,58× pada gangguan tanah trafo Dyn (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Relai hilir (R_sec) dengan PMT; sekring hulu (F_pri) di sisi MV; batas 0,75×MMT_F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: t_R(I) + t_CB + margin ≤ 0,75 × MMT_F(I) pada seluruh rentang arus dari I_p hingga I_f,max sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.000 kVA 20/0,4 kV diamankan sekring MV 63 A (pada 1.000 A ref 20 kV, MMT = 0,80 s → 0,75×MMT = 0,60 s). Bila relai incoming sekunder bekerja dalam 0,30 s + PMT 0,06 s = 0,36 s, margin tersedia 0,24 s (selektif). Latihan: Sebutkan solusi bila kurva SI relai sekunder memotong garis 0,75×MMT sekring di arus tinggi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pasangan sekring hulu–relai hilir; pasangan terbalik (relai hulu–sekring hilir) diuraikan di Bab 9.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung koordinasi gardu distribusi trafo industri di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penambahan waktu buka PMT sekunder (t_CB) saat membandingkan kurva relai terhadap MMT sekring primer.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Relai Arus Lebih Hulu dengan Sekring Hilir</h3></summary>
  <p><strong>Catatan:</strong> Memastikan relai penyulang tidak salah trip sebelum sekring cabang putus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin CTI antara kurva relai penyulang di GI dan kurva Total Clearing Time (TCT) sekring cut-out cabang.</p>
  <h4>Poin bahasan</h4><p>1. Kaidah koordinasi: t_relai(I) ≥ TCT_sekring(I) + CTI_relai (umumnya 0,20–0,30 s atau 0,15 s untuk relai digital) (Sumber: IEEE Std 242-2001).<br/>2. Penyesuaian pemilihan kurva EI/VI pada relai penyulang agar mengikuti kecuraman TCT sekring cabang (Sumber: IEC 60255-151:2009).<br/>3. Perbedaan koordinasi untuk sekring tipe K (cepat) versus tipe T (lambat) pada jaringan distribusi 20 kV (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>FCO (Fuse Cut-Out); kurva tipe K (speed ratio 6–8) dan tipe T (speed ratio 10–13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: t_relai(I_f) − TCT_FCO(I_f) ≥ 0,20 s pada seluruh rentang arus dari titik temu kurva hingga I_f,max di lokasi FCO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FCO 40T pada percabangan 20 kV memiliki TCT = 0,18 s pada gangguan 1.200 A. Relai penyulang GI (IEC EI) harus bekerja ≥ 0,18 + 0,25 = 0,43 s pada 1.200 A. Bila TMS terpilih memberi 0,48 s, koordinasi lulus. Latihan: Mengapa sekring tipe T umumnya lebih mudah dikoordinasikan secara seri dengan relai dibandingkan tipe K?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema fuse-saving dengan recloser (dibahas khusus pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar analisis koordinasi jaringan distribusi udara 20 kV di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva relai SI yang landai di atas FCO sehingga terjadi persilangan pada arus hubung singkat tinggi dekat percabangan.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Rasio Koordinasi Pabrikan dan Batas Kesalahan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel pabrikan secara benar tanpa salah baca kondisi tegangan maupun temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat berlakunya tabel koordinasi sekring pabrikan dan bahaya ekstrapolasi lintas merek.</p>
  <h4>Poin bahasan</h4><p>1. Pengaruh tegangan kerja aktual terhadap energi busur pemutusan sekring MV/LV (Sumber: IEEE Std 242-2001).<br/>2. Perbedaan karakteristik leleh sekring merek berbeda meski sama-sama berlabel '100 A gG' atau '25 K' (Sumber: IEC 60947-2:2017).<br/>3. Kewajiban mengganti seluruh 3 sekring fasa ketika satu sekring putus pada beban motor atau trafo (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel koordinasi antar-rating (melting ratio table); single-phasing risk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan tabel berasal dari pabrikan yang sama; (2) cek suhu ambien desain (ref 20–40 °C); (3) terapkan derating bila dipasang di panel tertutup bersuhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel MV tertutup beroperasi pada suhu dalam 50 °C dengan faktor derating sekring 0,90; sekring 100 A efektif hanya mampu memikul 90 A beban kontinu. Latihan: Jelaskan bahaya teknis jika sekring 40 K merek A diganti sekring 40 K merek B tanpa memeriksa kurva MMT/TCT ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sekring tegangan tinggi (> 36 kV) atau proteksi internal kapasitor bank.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 sebelum beralih ke koordinasi auto-recloser di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui penggantian hanya 1 sekring yang putus pada transformator 3 fasa tanpa mengecek kerusakan kelelahan pada 2 sekring lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Koordinasi Recloser, Sectionalizer, dan Sekring Jaringan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan siklus O-CO-CO auto-recloser, strategi fuse-saving vs fuse-blowing, hitungan sectionalizer, dan koordinasi terhadap relai GI.</p>
  <details>
  <summary><h3>A. Siklus Operasi Auto-Recloser (79) dan Kurva Fast/Slow</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi pemadaman permanen akibat gangguan temporer saluran udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kombinasi urutan operasi cepat (fast curve) dan lambat (slow/delayed curve) serta dead time pada auto-recloser 20 kV.</p>
  <h4>Poin bahasan</h4><p>1. Fakta operasional bahwa 70%–80% gangguan saluran udara (SUTM) bersifat temporer seperti ranting atau petir (Sumber: SPLN T5.002-1:2010).<br/>2. Konfigurasi klasik 2F–2S (dua trip cepat diikuti dua trip lambat) sebelum lockout (Sumber: IEEE Std 242-2001).<br/>3. Peran dead time (0,3–1,0 s cepat; 5–15 s lambat) untuk memberi waktu deionisasi busur dan pemulihan sistem (Sumber: Blackburn & Domin, 2014).</p>
  <h4>Definisi &amp; notasi</h4><p>O-CO-CO (urutan buka-tutup); t_dead waktu mati antar-reclose; lockout status terkunci terbuka permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total siklus maksimum hingga lockout: T_total = t_F1 + t_d1 + t_F2 + t_d2 + t_S1 + t_d3 + t_S2. Prosedur: sesuaikan jumlah fast/slow shot dengan persentase gangguan temporer dan jenis beban industri di penyulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Recloser disetel 1F–2S dengan t_d1 = 0,5 s dan t_d2 = 10 s. Jika gangguan temporer hilang setelah trip cepat pertama (0,08 s), daya pulih dalam 0,58 s tanpa pemadaman permanen. Latihan: Mengapa recloser tidak boleh disetel aktif pada saluran kabel bawah tanah (SKTM) murni?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema auto-reclose sinkronisasi saluran transmisi EHV/SUTET.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar strategi fuse-saving vs fuse-blowing pada Bab 10.B–C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan auto-recloser pada jaringan yang didominasi kabel bawah tanah sehingga gangguan permanen berulang merusak isolasi lebih parah.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Fuse-Saving (Fast Curve di Bawah MMT Sekring)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sekring cabang dari peleburan sia-sia akibat gangguan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin antara kurva cepat recloser dan kurva 75% MMT sekring percabangan agar recloser memutus gangguan temporer lebih dulu.</p>
  <h4>Poin bahasan</h4><p>1. Prinsip fuse-saving: kurva fast recloser berada di bawah kurva MMT sekring dengan faktor K (mis. 1,2–1,35 untuk memperhitungkan pemanasan awal) (Sumber: IEEE Std 242-2001).<br/>2. Kurva slow recloser berada di atas kurva TCT sekring agar gangguan permanen akhirnya diputus oleh sekring cabang (Sumber: Tiza Group, 2026).<br/>3. Dampak negatif fuse-saving: kedip tegangan (voltage sag) dirasakan oleh seluruh pelanggan utama di penyulang setiap kali ada gangguan cabang (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>K-factor (faktor pengali pemanasan kumulatif sekring selama shot cepat); rentang arus koordinasi fuse-saving I_min–I_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria fuse-saving: t_fast(I) × K ≤ MMT_fuse(I) dan t_slow(I) ≥ TCT_fuse(I) + margin. Prosedur: baca K-factor pabrikan berdasarkan jumlah shot cepat (mis. 1 shot → K = 1,25; 2 shot → K = 1,35).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Recloser 2F–2S (K = 1,35) berkoordinasi dengan FCO 40T (MMT pada 1.500 A = 0,20 s). Waktu trip fast recloser harus ≤ 0,20/1,35 = 0,148 s. Bila t_fast = 0,09 s, fuse-saving berhasil. Latihan: Tentukan apakah fuse-saving tetap tercapai jika jumlah gangguan besar menaikkan arus menjadi 4.000 A di mana MMT sekring = 0,035 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dampak kedip tegangan terhadap peralatan komputer/PLC pelanggan (lihat Bab 18).</p>
  <h4>Keterkaitan</h4><p>Berlawanan langsung dengan filosofi fuse-blowing yang diulas di Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kurva cepat recloser di bawah MMT hanya dengan mengabaikan K-factor pemanasan sekring selama 2 shot berulang.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Fuse-Blowing (Meminimalkan Kedip Tegangan Pelanggan Prioritas)</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan kualitas daya pelanggan utama dengan membiarkan sekring cabang putus langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan strategi fuse-blowing dipilih dan bagaimana mengatur kurva tunggal/slow recloser agar tetap selektif.</p>
  <h4>Poin bahasan</h4><p>1. Alasan utilitas modern dan kawasan industri memilih fuse-blowing untuk menghilangkan momentary interruption akibat trip cepat (Sumber: IEEE Std 242-2001).<br/>2. Penonaktifan kurva cepat (atau pengaturan hanya pada elemen 50 tinggi dekat pangkal) sehingga gangguan cabang langsung ditangani FCO (Sumber: SPLN T5.002-1:2010).<br/>3. Konsekuensi operasional: peningkatan frekuensi kunjungan petugas penggantian FCO di lapangan (Sumber: Blackburn & Domin, 2014).</p>
  <h4>Definisi &amp; notasi</h4><p>Momentary interruption (interupsi sesaat < 5 menit); SAIFI/MAIFI indeks keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi penyulang dengan beban sensitif (rumah sakit, pabrik semikonduktor); (2) pastikan kurva recloser berada di atas TCT sekring cabang terbesar; (3) dokumentasikan konsekuensi indeks MAIFI vs biaya O&M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang 20 kV menyuplai 2 pabrik farmasi dan 6 percabangan desa ber-FCO 25T. Dengan berpindah dari fuse-saving ke fuse-blowing, angka kedip sesaat turun dari 14 kali/tahun menjadi 2 kali/tahun. Latihan: Bandingkan keuntungan dan kerugian fuse-saving vs fuse-blowing untuk penyulang pedesaan 40 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi penempatan fault indicator otomatis (FPI).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.B sebelum masuk ke koordinasi sectionalizer pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Memilih fuse-blowing tetapi lupa menaikkan waktu trip kurva recloser sehingga tetap memutus seluruh penyulang sebelum FCO meleleh.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Sectionalizer (LBS Otomatis) dengan Recloser Hulu</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi segmen gangguan permanen tanpa memutus arus hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hitungan buka-tutup (count setting) sectionalizer agar terbuka saat dead time recloser sebelum recloser mengalami lockout.</p>
  <h4>Poin bahasan</h4><p>1. Prinsip kerja sectionalizer: menghitung jumlah interupsi arus gangguan (1, 2, atau 3 hitungan) dan membuka saat tidak berarus (dead time) (Sumber: IEEE Std 242-2001).<br/>2. Kaidah wajib: jumlah hitungan sectionalizer selalu satu kali lebih sedikit daripada jumlah total trip hingga lockout recloser hulu (Sumber: Blackburn & Domin, 2014).<br/>3. Koordinasi bertingkat dua sectionalizer seri: terjauh disetel hitungan lebih kecil (mis. 2 count) dan lebih dekat sumber hitungan lebih besar (3 count) (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Count setting (C_sec); N_recloser jumlah operasi trip hingga lockout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan seri: C_sec,ujung < C_sec,tengah < N_recloser. Pastikan arus aktivasi hitung sectionalizer I_act ≈ 0,80 × I_p,recloser (umumnya 1,6× I_load).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Recloser hulu disetel 4 shot lockout (2F–2S). Sectionalizer tengah disetel 3 count dan sectionalizer ujung disetel 2 count. Pada gangguan permanen di ujung, sectionalizer ujung membuka pada dead time ke-2 sehingga segmen tengah tetap menyala. Latihan: Apa akibatnya jika sectionalizer tengah dan ujung sama-sama disetel 2 count?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema FLISR (Fault Location, Isolation, and Service Restoration) berbasis SCADA otomatis penuh.</p>
  <h4>Keterkaitan</h4><p>Berakhir pada koordinasi recloser terhadap relai GI di Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Menyetel hitungan sectionalizer sama dengan jumlah shot lockout recloser sehingga keduanya mengunci terbuka bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Recloser terhadap Relai Penyulang Gardu Induk</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar gangguan di hilir recloser tidak membuat seluruh penyulang GI padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan margin waktu dan pencocokan karakteristik reset antara relai 51 di GI dan kurva slow recloser di tengah jalur.</p>
  <h4>Poin bahasan</h4><p>1. Pembandingan kurva slow recloser + waktu buka mekanis recloser terhadap kurva relai penyulang GI (Sumber: IEEE Std 242-2001).<br/>2. Risiko efek ratchet pada relai GI bila t_reset lebih lambat dibanding dead time pendek recloser (Sumber: IEC 60255-151:2009).<br/>3. Koordinasi pickup: I_p,recloser umumnya 0,65×–0,85× I_p,relai GI untuk memastikan selektivitas sensitivitas (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>t_slow waktu operasi kurva lambat recloser; t_GI waktu operasi relai penyulang GI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: t_GI(I_f) − t_slow(I_f) ≥ CTI (0,20–0,30 s) dan pastikan akumulasi integral relai GI selama seluruh siklus O-CO-CO tidak mencapai 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Recloser 2F–2S memiliki t_slow = 0,40 s pada 1.800 A. Relai GI (dengan instant reset) harus ≥ 0,65 s pada 1.800 A agar tidak mendahului recloser. Latihan: Jelaskan mengapa relai GI bertipe disk elektromekanis membutuhkan margin waktu lebih besar saat berkoordinasi dengan recloser.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koordinasi antar-gardu induk pada sistem transmisi 150 kV.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan langsung menjadi jembatan menuju koordinasi tegangan rendah di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghiraukan penjumlahan waktu tunda recloser terhadap waktu reset relai GI sehingga relai GI trip pada percobaan reclose ke-3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Koordinasi Sistem Tegangan Rendah (MCB, MCCB, ACB, ZSI, dan RCD)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kurva L-S-I, energy selectivity, cascading, pengawatan ZSI, dan diskriminasi RCD bertingkat sesuai IEC 60947-2 dan PUIL 2020.</p>
  <details>
  <summary><h3>A. Koordinasi Pemutus Tenaga Tegangan Rendah: MCB, MCCB, dan ACB</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan zona termal (L), short-time (S), dan instantaneous (I) pada LV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kurva koordinasi L-S-I pada ACB utama, MCCB distribusi, dan MCB sirkuit akhir sesuai IEC 60947-2.</p>
  <h4>Poin bahasan</h4><p>1. Fungsi 3 zona trip unit elektronik: Long-time (L, proteksi overload), Short-time (S, selektivitas tunda 0,1–0,4 s), dan Instantaneous (I, proteksi gangguan besar) (Sumber: IEC 60947-2:2017).<br/>2. Keunggulan I_cw ACB (rating 1 s) sehingga fungsi Instantaneous (I) dapat dimatikan atau dinaikkan untuk menjamin selektivitas total (Sumber: IEC 60947-2:2017).<br/>3. Perbedaan kurva MCB tipe B (3–5 I_n), C (5–10 I_n), dan D (10–20 I_n) untuk beban resistif, umum, dan induktif (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>I_r setelan overload long-time; I_sd setelan short-time; t_sd tunda waktu short-time (s); I_i setelan instantaneous.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur LVMDP: (1) pastikan rasio I_r,hulu / I_r,hilir ≥ 1,6; (2) aktifkan t_sd pada ACB (mis. 0,30 s) di atas MCCB (0,10 s); (3) setel I_i ACB ≥ 1,25× I_k3,max panel distribusi hilir bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ACB utama 2000 A (I_cw = 50 kA 1 s) disetel I_r = 1.600 A, I_sd = 4×I_r (6.400 A), t_sd = 0,30 s, I_i = OFF (atau 42 kA). MCCB hilir 400 A (I_r = 400 A, I_sd = 2.000 A, t_sd = 0,10 s). Margin = 0,20 s pada gangguan 30 kA. Latihan: Tentukan tipe kurva MCB (B/C/D) paling tepat untuk melindungi transformator kontrol kecil dengan arus inrush 12× I_n.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan ukuran busbar tembaga maupun ventilasi termal kubikel panel LV.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti klasifikasi selektivitas Bab 1.C menjadi desain panel LVMDP nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan fungsi instantaneous (I) default pabrikan pada ACB utama sehingga ACB langsung trip bersamaan dengan MCCB hilir saat terjadi hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Energy Selectivity dan Diskriminasi Arus pada Pemutus Pembatas Arus</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan efek penolakan kontak cepat MCCB hilir untuk mencegah trip MCCB hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep batas arus selektivitas I_s pada energi let-through I²t yang melampaui pembacaan grafik TCC biasa.</p>
  <h4>Poin bahasan</h4><p>1. Mekanisme elektrodinamis pemutus current-limiting yang membuka kontak dalam 2–5 ms dan menahan kenaikan arus gangguan (Sumber: IEC 60947-2:2017).<br/>2. Alasan kurva TCC standar tidak dapat menampilkan diskriminasi energi di daerah sub-siklus (< 10 ms) (Sumber: IEEE Std 242-2001).<br/>3. Penggunaan wajib tabel selektivitas teruji pabrik (coordination table) untuk menetapkan nilai I_s (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>I_s batas arus selektivitas (kA); energi I²t terbatas; cascading (backup protection).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: cek pasangan tepat (Merek A + Seri X di hulu, Seri Y di hilir) pada tabel resmi pabrikan. Bila I_s ≥ I_k3,max → selektivitas total teruji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCCB hulu 400 A dan MCCB hilir 100 A terlihat bersinggungan di atas 2 kA pada kurva TCC, tetapi hasil uji pabrik menyatakan energy selectivity hingga I_s = 36 kA. Pada busbar I_k3,max = 25 kA, pasangan tetap selektif total. Latihan: Mengapa klaim energy selectivity gugur jika MCCB hilir diganti dengan produk merek lain berkapasitas serupa?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain mekanisme arcing chamber pada pemutus tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan TCC log-log pada Bab 3.A untuk koordinasi tegangan rendah.</p>
  <h4>Kesalahan umum</h4><p>Menolak desain LVMDP hanya karena melihat tumpang tindih grafik TCC sub-siklus tanpa memeriksa tabel energy selectivity teruji.</p>
  </details>
  <details>
  <summary><h3>C. Cascading (Back-Up Protection) dan Kompromi Selektivitas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan biaya panel hilir dengan memanfaatkan kemampuan pemutusan MCCB hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan mendasar antara cascading (mengizinkan trip bersama) dan selektivitas penuh pada instalasi gedung.</p>
  <h4>Poin bahasan</h4><p>1. Definisi back-up protection di mana pemutus hilir memiliki I_cu < I_k3,max tetapi diperbolehkan karena dibantu pemutus hulu (Sumber: IEC 60947-2:2017).<br/>2. Persyaratan mutlak: saat arus melampaui I_cu hilir, kedua pemutus (hulu & hilir) memutus bersama sehingga selektivitas hilang (Sumber: PUIL 2020).<br/>3. Larangan penerapan cascading pada sirkuit keselamatan jiwa seperti pompa kebakaran atau ruang operasi rumah sakit (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>I_cu kapasitas pemutus ultimit (kA); rating enhanced breaking capacity (kA) dari tabel cascading.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: I_cu,hilir < I_k3,max ≤ I_cascading(hulu+hilir). Prosedur: dokumentasikan secara eksplisit dalam laporan studi bahwa beban hilir menerima selektivitas parsial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel sub-distribusi menerima I_k3,max = 32 kA. MCCB cabang berkapasitas 25 kA normalnya tidak aman, namun dikaskade dengan MCCB utama 400 A 50 kA sehingga rating kombinasi naik menjadi 50 kA. Risiko: seluruh sub-panel padam jika gangguan > 25 kA terjadi. Latihan: Sebutkan 2 jenis beban gedung yang tidak boleh memakai skema cascading.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan drop tegangan kabel menuju sub-panel.</p>
  <h4>Keterkaitan</h4><p>Bekerja beriringan dengan pemilihan MCB/MCCB di Bab 11.A–B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan cascading pada panel darurat rumah sakit untuk menghemat biaya sehingga satu gangguan kecil memadamkan seluruh lantai.</p>
  </details>
  <details>
  <summary><h3>D. Zone Selective Interlocking (ZSI) pada Panel LVMDP dan Busway</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh waktu trip super cepat (~0,05 s) tanpa mengorbankan selektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pengawatan sinyal blokir ZSI antara ACB utama, bus-coupler, dan MCCB penyulang tegangan rendah.</p>
  <h4>Poin bahasan</h4><p>1. Cara kerja ZSI: gawai hilir mengirim sinyal restraint/block ke gawai hulu selama 0,1–0,3 s ketika mendeteksi gangguan di luar zona hulu (Sumber: IEEE Std 242-2001).<br/>2. Pengurangan drastis energi busur api (arc-flash) pada gangguan busbar utama karena ACB langsung trip tanpa menunggu t_sd (Sumber: IEEE Std 1584-2018).<br/>3. Mekanisme fail-safe: jika kabel komunikasi ZSI putus, sistem otomatis kembali ke koordinasi tunda waktu normal t_sd (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>ZSI (Zone Selective Interlocking); t_ZSI waktu trip tanpa restraint (~0,05 s); t_sd waktu tunda cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) sambungkan terminal ZSI-Out hilir ke ZSI-In hulu; (2) uji pemutusan cepat pada simulasi gangguan busbar; (3) uji simulasi gangguan hilir untuk memastikan sinyal blokir aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LVMDP 3000 A dengan t_sd = 0,40 s, energi arc-flash busbar mencapai 28 cal/cm². Dengan mengaktifkan ZSI, gangguan busbar langsung diputus dalam 0,06 s sehingga energi turun menjadi ~4,2 cal/cm² (masuk kategori PPE lebih ringan). Latihan: Apa yang terjadi bila polaritas kabel sinyal ZSI terhubung singkat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komunikasi digital GOOSE IEC 61850 untuk MV (diuraikan pada Bab 16 dan Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan efisiensi pengurangan arc-flash pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji fungsi ZSI secara fisik saat commissioning sehingga kabel blokir yang terlepas tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi RCD / ELCB / GFCI Bertingkat pada Instalasi Bangunan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemadaman total gedung akibat arus bocor tanah kecil di satu sirkuit akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio sensitivitas arus sisa (I_Δn) dan pemilihan RCD tipe S (selektif) untuk diskriminasi vertikal.</p>
  <h4>Poin bahasan</h4><p>1. Syarat selektivitas vertikal RCD: arus sisa hulu I_Δn,hulu ≥ 3 × I_Δn,hilir (mis. 300 mA di atas 30 mA atau 100 mA) (Sumber: PUIL 2020).<br/>2. Kewajiban pemakaian RCD tipe S (time-delayed, tunda 0,13–0,50 s) di sisi hulu agar tidak mendahului RCD tipe AC/A instan di hilir (Sumber: PUIL 2020).<br/>3. Pemilihan tipe A atau B pada beban penggerak variabel (VFD) dan pengisi daya kendaraan listrik (EV) untuk mencegah blinding akibat arus DC (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>I_Δn arus operasi sisa pengenal (mA); RCD tipe S (selektif tunda waktu); tipe AC/A/F/B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: I_Δn,hulu ≥ 3 × I_Δn,hilir DAN t_trip,hulu(min) > t_trip,hilir(max) pada arus uji 2× dan 5× I_Δn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sirkuit stopkontak memakai RCBO 30 mA instan (waktu trip maks 40 ms pada 150 mA). Panel sub-distribusi memakai RCCB 100 mA tipe S (waktu tunda min 130 ms pada 200 mA). Karena rasio 3,3× dan jeda ≥ 90 ms terpenuhi, selektivitas tercapai. Latihan: Tentukan pasangan RCD yang tepat untuk panel utama di atas sub-panel 100 mA tipe S.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tahanan elektrode pembumian TT untuk operasi RCD.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 (tegangan rendah) sebelum masuk ke proteksi distribusi MV (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memasang dua RCCB 30 mA instan secara seri pada panel utama dan sub-panel sehingga kebocoran kecil memadamkan seluruh bangunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Koordinasi Jaringan Distribusi Tegangan Menengah (20 kV)</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur radial 20 kV, koordinasi bus-coupler, batas utilitas PLN, efek infeed DG, dan kebijakan elemen 50 SKTM/SUTM.</p>
  <details>
  <summary><h3>A. Arsitektur Koordinasi Penyulang Distribusi 20 kV Radial</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rantai proteksi terpadu dari gardu hubung, penyulang, hingga trafo distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan titik koordinasi wajib pada penyulang radial 20 kV tipikal PLN dari outgoing GI sampai fuse cut-out pelanggan.</p>
  <h4>Poin bahasan</h4><p>1. Urutan 4 tingkat tipikal: FCO trafo pelanggan → Recloser/LBS tengah → Outgoing penyulang GI → Incoming trafo GI 150/20 kV (Sumber: SPLN T5.002-1:2010).<br/>2. Penetapan batas waktu maksimum trip incoming GI agar selaras dengan koordinasi proteksi beban lebih sisi 150 kV (Sumber: SPLN T5.002-1:2010).<br/>3. Perbedaan koordinasi penyulang udara (SUTM) ber-recloser versus kabel tanah (SKTM) tanpa recloser (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>SUTM (Saluran Udara Tegangan Menengah); SKTM (Saluran Kabel Tanah Tegangan Menengah); GH (Gardu Hubung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur setting: mulai dari FCO terbesar di ujung penyulang, naik ke recloser, lalu outgoing GI, dan akhiri pada incoming trafo GI 150/20 kV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang 20 kV memiliki FCO 50T terbesar, recloser di km 8, dan outgoing GI ber-CT 400/5 A. Pada gangguan 2.000 A, FCO TCT = 0,15 s, recloser slow = 0,40 s, outgoing GI = 0,70 s, dan incoming GI = 1,00 s. Latihan: Tentukan dampak bila recloser dipasang di km 15 namun FCO cabang terdekat GI berukuran 63T.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema SCADA/DMS pemulihan otomatis antar-gardu hubung.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dan Bab 10 ke dalam arsitektur distribusi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan setting waktu outgoing semua penyulang 20 kV di satu GI tanpa membedakan panjang jalur dan beban FCO terbesar.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Relay Outgoing, Bus-Coupler, dan Incoming Gardu Induk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemadaman satu busbar penuh akibat gangguan pada satu penyulang tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur selektivitas antara outgoing, pemisah seksi (bus-coupler), dan kedua trafo incoming pada gardu induk dua-seksi.</p>
  <h4>Poin bahasan</h4><p>1. Posisi relai bus-coupler sebagai penyaring pertama ketika dua seksi busbar dioperasikan paralel (Sumber: IEEE Std 242-2001).<br/>2. Aturan waktu berjenjang: outgoing < bus-coupler < incoming (CTI antar-tingkat 0,25–0,30 s) agar gangguan di busbar A tidak memutus busbar B (Sumber: SPLN T5.002-1:2010).<br/>3. Penonaktifan elemen 50 pada bus-coupler bila menimbulkan trip bersamaan dengan outgoing (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Bus-coupler (PMT kopel); seksi busbar A/B; split-bus vs parallel-bus operation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung arus gangguan maksimum saat kopel tertutup; (2) tempatkan kurva kopel tepat di tengah antara outgoing terbesar dan incoming; (3) uji apakah trip kopel mengisolasi gangguan hanya pada 1 seksi busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kopel tertutup (paralel 2×30 MVA), outgoing terbesar trip 0,30 s pada 10 kA. Relai bus-coupler disetel trip 0,55 s pada arus tersebut (CTI 0,25 s) dan incoming disetel 0,85 s (CTI 0,30 s). Jika gangguan terjadi di busbar A, kopel membuka pada 0,55 s sehingga busbar B tetap hidup. Latihan: Apa akibatnya bila waktu kopel sama dengan incoming (0,85 s)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proteksi busbar diferensial 87B atau CBF 50BF.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan koordinasi gardu pabrik besar pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relai bus-coupler lebih lambat dari incoming sehingga kedua trafo trip saat gangguan busbar hanya terjadi di satu seksi.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Proteksi Pelanggan Tegangan Menengah (20 kV) dengan PLN</h3></summary>
  <p><strong>Catatan:</strong> Mematuhi batas setting maksimum yang diberikan PLN pada titik transaksi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin koordinasi antara panel incoming MV pabrik dan relai kubikel penyulang PLN (batas utilitas).</p>
  <h4>Poin bahasan</h4><p>1. Kewajiban pelanggan menjaga waktu trip incoming pabrik ≤ batas utilitas PLN minus CTI (umumnya 0,20–0,30 s) (Sumber: SPLN T5.002-1:2010).<br/>2. Contoh batas koordinasi tipikal: pelanggan tidak boleh men-set kurva di atas kurva PLN meski untuk mengatasi arus starting motor pabrik besar (Sumber: IEEE Std 242-2001).<br/>3. Strategi kepatuhan saat margin sempit: memakai relai digital cepat, elemen 50 terarah, atau soft-starter/VFD untuk memangkas LRC (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>PCC (Point of Common Coupling); batas kurva utilitas PLN; t_PLN,min waktu kerja minimum relai PLN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: t_pelanggan(I_f) ≤ t_PLN(I_f) − CTI_PLN pada seluruh arus gangguan dari titik pickup hingga I_k3,max di PCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kubikel PLN di PCC memberi batas trip t_PLN = 0,60 s pada gangguan 4 kA. Incoming pabrik harus trip ≤ 0,40 s (CTI = 0,20 s digital). Dengan membatasi tumpukan internal pabrik (feeder 0,10 s → trafo 0,25 s → incoming 0,40 s), batas PLN dipenuhi. Latihan: Sebutkan langkah desain jika motor terbesar membutuhkan start 0,50 s pada arus yang melampaui kurva incoming 0,40 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan teknis denda faktor daya atau harmonisa PCC.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung studi kasus pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel proteksi internal pabrik secara independen tanpa memperoleh data kurva setting resmi kubikel PLN di PCC.</p>
  </details>
  <details>
  <summary><h3>D. Efek Infeed dan Outfeed pada Koordinasi Arus Lebih Jaringan Bercabang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran sensitivitas relai akibat masuknya arus dari banyak sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana kontribusi sumber pembangkit tersebar (PLTS/DG) mengubah arus yang dilihat relai hulu dan hilir.</p>
  <h4>Poin bahasan</h4><p>1. Definisi fenomena blinding of protection ketika PLTS/DG menyuntikkan arus di antara relai GI dan titik gangguan sehingga relai GI melihat arus lebih kecil (Sumber: IEEE Std 242-2001).<br/>2. Fenomena sympathetic tripping ketika penyulang sehat yang memiliki DG besar ikut menyumbang arus ke gangguan penyulang tetangga (Sumber: Blackburn & Domin, 2014).<br/>3. Mitigasi utama: pemasangan relai arah 67/67N atau penyesuaian ulang pickup setelah DG beroperasi (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Infeed (arus pasokan tambahan dari cabang tengah); I_relay arus terukur relai; I_fault total arus gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada gangguan di hilir titik koneksi DG: I_fault = I_grid + I_DG, sehingga I_grid < I_fault. Verifikasi wajib: pastikan I_grid,min ≥ 1,5 × I_p,GI saat DG beroperasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang 20 kV dengan PLTS atap industri 4 MW mengalami gangguan ujung total 1.800 A, di mana PLTS menyumbang 450 A dan GI hanya melihat 1.350 A. Jika relai GI disetel 800 A, SF turun dari 2,25 menjadi 1,69. Latihan: Hitung penurunan SF jika kapasitas DG bertambah hingga menyumbang 850 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema anti-islanding berbasis ROCOF (81R) atau pergeseran fasa secara rinci (lihat Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi Bab 15 (koordinasi mikrogrid dan pembangkit terdistribusi).</p>
  <h4>Kesalahan umum</h4><p>Memasang PLTS/DG kapasitas besar di ujung penyulang tanpa mengevaluasi ulang blinding effect pada relai OCR eksisting.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Elemen High-Set (50) pada Jaringan SKTM vs SUTM</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rendahnya gangguan temporer pada kabel tanah untuk mempercepat isolasi gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perbedaan kebijakan aktivasi elemen 50 (instan) pada penyulang kabel bawah tanah dibanding saluran udara.</p>
  <h4>Poin bahasan</h4><p>1. Pada SKTM, gangguan umumnya permanen dan cepat berkembang menjadi ledakan sambungan, sehingga elemen 50 sangat disarankan aktif (Sumber: SPLN T5.002-1:2010).<br/>2. Pada SUTM dengan banyak percabangan FCO, elemen 50 GI dapat memadamkan seluruh penyulang sebelum FCO putus (kecuali dalam mode fuse-saving terkoordinasi) (Sumber: IEEE Std 242-2001).<br/>3. Penentuan setelan 50 pada SKTM: 1,25×–1,30× arus gangguan ujung kabel bila masuk ke gardu distribusi berikutnya (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>SKTM (kabel tanah); SUTM (saluran udara); high-set 50 dengan tunda singkat 0,04–0,06 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa apakah I_k3,pangkal jauh lebih besar dari I_k3,ujung; bila ya, aktifkan 50 di atas 1,3× I_k3,ujung untuk memangkas waktu trip gangguan dekat GI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyulang SKTM 20 kV sepanjang 6 km memiliki I_k3,pangkal = 12 kA dan I_k3,ujung = 5,5 kA. Elemen 50 disetel pada 1,3×5,5 = 7,15 kA (t = 0,05 s) sehingga gangguan pada 2 km pertama diputus instan. Latihan: Mengapa setelan 50 di 7,15 kA tidak dapat melindungi 100% panjang kabel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi diferensial kabel (87L) untuk transmisi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke proteksi transformator daya Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyetel elemen 50 GI lebih rendah dari arus gangguan maksimum gardu distribusi pertama sehingga satu gangguan trafo memutus seluruh penyulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Koordinasi Proteksi Transformator Daya dan Distribusi</h2></summary>
<p><strong>Catatan:</strong> Membahas koridor inrush–IEEE C57.109, koordinasi primer–sekunder, pelapisan 87T/51, efek tap OLTC, dan trafo paralel.</p>
  <details>
  <summary><h3>A. Posisi Kurva Proteksi Primer di Antara Titik Inrush dan Kurva IEEE C57.109</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan relai/sekring primer trafo di koridor sempit yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang koordinasi proteksi arus lebih sisi primer transformator daya agar lolos inrush namun tetap melindungi belitan dari through-fault.</p>
  <h4>Poin bahasan</h4><p>1. Batas kiri kurva primer: berada di sebelah kanan/atas titik inrush (8–12× I_FLA pada 0,1 s) dan beban lebih darurat (1,25–1,50× I_FLA) (Sumber: IEEE Std 242-2001).<br/>2. Batas kanan/atas kurva primer: berada di bawah kurva kerusakan through-fault IEEE Std C57.109-2018 (termasuk faktor 0,58× untuk trafo Dyn) (Sumber: IEEE Std C57.109-2018).<br/>3. Perbedaan penerapan sekring primer pada trafo ≤ 1.000 kVA dibanding kombinasi relai 50/51 + PMT pada trafo > 1.000 kVA (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Koridor koordinasi trafo; titik inrush (10×I_FLA, 0,1 s); titik kerusakan 0,58× pada gangguan tanah sekunder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) plot I_FLA, 1,25·I_FLA, dan titik inrush 10×/12×; (2) plot kurva IEEE C57.109 normal dan 0,58×; (3) pilih kurva OCR/sekring yang lolos tepat di dalam koridor tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 2.000 kVA 20/0,4 kV (Z = 6%, I_FLA,pri = 57,7 A). Titik inrush 10× = 577 A (0,1 s). Gangguan sekunder penuh ref primer = 962 A; batas 0,58× = 558 A. Kurva relai primer (I_p = 75 A, EI) disetel melewati > 0,15 s di 577 A namun < 3,0 s di 558–962 A. Latihan: Mengapa kurva SI lebih sering gagal masuk ke koridor sempit ini dibanding kurva EI/VI?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi gas Buchholz (Buku 43) maupun diferensial 87T (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan batas termal Bab 3.C dengan metodologi koordinasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoordinasikan relai primer agar menutupi 100% gangguan busbar sekunder secara instan sehingga berisiko trip saat energisasi trafo.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Sisi Primer dan Sekunder Transformator Distribusi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gangguan di busbar LVMDP diputus oleh ACB/MCCB sekunder lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun margin waktu selektivitas antara OCR/sekring sisi MV dan pemutus utama sisi LV pada trafo Dyn.</p>
  <h4>Poin bahasan</h4><p>1. Rasio arus antar-belitan wajib diperhitungkan termasuk arus beban penuh dan arus gangguan 1 fasa-tanah sisi LV (Sumber: IEEE Std 242-2001).<br/>2. Contoh toleransi kompromi IEEE Std 242: bila sekring primer harus dipilih terlalu besar demi selektivitas dengan ACB sekunder, utamakan keselamatan trafo (Sumber: Tiza Group, 2026).<br/>3. Penyelarasan elemen short-time (S) pada ACB sekunder agar selalu berada di bawah kurva OCR primer dengan jeda 0,20–0,30 s (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>t_ACB,sec waktu trip total pemutus sekunder; t_OCR,pri waktu kerja relai primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pada arus I_k3,sec (dikonversi ke primer): t_OCR,pri(I_k3,sec) − t_ACB,sec(I_k3,sec) ≥ 0,20 s (digital) atau ≥ 0,30 s (elektromekanis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 1.600 kVA 20/0,4 kV (I_FLA,sec = 2.309 A, I_k3,sec = 36 kA → 720 A di sisi 20 kV). ACB sekunder disetel t_sd = 0,25 s pada 36 kA. Relai OCR primer (20 kV) pada 720 A disetel t = 0,55 s (margin 0,30 s, selektif). Latihan: Jika relai primer terpaksa diturunkan ke 0,40 s karena batas PLN, berapa t_sd maksimum ACB sekunder?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema transfer otomatis ATS antara dua trafo distribusi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan LVMDP Bab 11 langsung ke sistem MV Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tunda ACB sekunder pada 0,50 s tanpa memverifikasi bahwa relai MV primer di hulu akan bekerja di 0,45 s.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Proteksi Cadangan 51V dan 51N terhadap Proteksi Utama 87T</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan relai arus lebih sebagai pelapis andal saat relai diferensial sedang tidak bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setting waktu OCR 51 primer dan 51N sekunder trafo sebagai cadangan eksternal/internal di atas waktu operasi instan 87T.</p>
  <h4>Poin bahasan</h4><p>1. Waktu kerja proteksi utama 87T sangat cepat (~0,02–0,04 s) sehingga mudah berkoordinasi di bawah semua relai cadangan 51 (Sumber: Blackburn & Domin, 2014).<br/>2. Koordinasi 51 primer sebagai cadangan gangguan internal trafo sekaligus cadangan busbar LV (Sumber: IEEE Std 242-2001).<br/>3. Penempatan proteksi gangguan tanah terbatas (64REF) yang tidak boleh bertabrakan waktu dengan 51G netral trafo (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>87T (differential); 51/50 primer (backup); 51GN/51G netral trafo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hierarki waktu pada gangguan internal: t_87T (~0,03 s) < t_51,primer (0,50–0,80 s). Hierarki pada gangguan tanah eksternal: t_51N,penyulang (0,20 s) < t_51N,incoming (0,50 s) < t_51GN (0,80 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo GI 30 MVA 150/20 kV memiliki 87T instan (0,03 s), 51 primer 150 kV (0,90 s pada 10 kA ref 20 kV), dan 51N incoming 20 kV (0,50 s). Seluruh tingkat cadangan tidak mengganggu kecepatan 87T. Latihan: Jelaskan mengapa 51 primer tetap wajib aktif meski trafo sudah dilengkapi 87T ganda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang rumus perhitungan slope bias 87T (dibahas penuh pada Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan sinergis antara Buku 44 dan Buku 45.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan OCR 51 cadangan karena menganggap relai diferensial 87T sudah mencakup seluruh skenario gangguan.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Pengaturan Tap Changer (OLTC) dan Ketidakseimbangan Arus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perubahan tap trafo mengubah arus gangguan secara tak terduga dalam studi koordinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh posisi tap ekstrem (±10%) terhadap impedansi trafo dan arus gangguan maksimum/minimum.</p>
  <h4>Poin bahasan</h4><p>1. Variasi impedansi trafo antara tap maksimum, nominal, dan minimum (perbedaan bisa mencapai 5%–15%) (Sumber: IEC 60909-0:2016).<br/>2. Kewajiban memeriksa arus gangguan maksimum pada tap yang memberikan impedansi terendah dan arus minimum pada impedansi tertinggi (Sumber: IEEE Std 242-2001).<br/>3. Efek perubahan tegangan sisi LV terhadap arus beban penuh motor dan batas pickup overload sekunder (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>OLTC (On-Load Tap Changer); rentang tap tipikal ±8×1,25% (±10%) atau ±5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa faktor koreksi K_T pada IEC 60909-0:2016 saat menghitung I_k3'' di busbar sekunder trafo ber-OLTC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo 30 MVA 150/20 kV memiliki Z = 12,5% di tap nominal dan turun ke 11,4% pada tap maksimum tegangan sekunder. Kenaikan arus gangguan ≈ 9,6% harus diperhitungkan saat memverifikasi I_cu switchgear dan margin CTI. Latihan: Mengapa pemeriksaan tap terendah penting untuk validasi sensitivitas relai jarak dan OCR ujung penyulang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol otomatis tegangan AVR (90) pada OLTC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi akurasi pemodelan IEC 60909-0 Bab 2.B untuk trafo daya besar.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasukkan data %Z nominal dari nameplate tanpa memperhitungkan rentang variasi tap OLTC.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Transformator Paralel (Dual-Feed) dan Arus Balik</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan dua trafo paralel agar gangguan satu trafo tidak memadamkan kedua suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis distribusi arus gangguan antar-dua trafo paralel dan kebutuhan relai arah 67 di sisi sekunder.</p>
  <h4>Poin bahasan</h4><p>1. Saat terjadi gangguan di dalam trafo A (paralel dengan trafo B), arus gangguan mengalir balik dari busbar LV melalui PMT sekunder trafo A (Sumber: IEEE Std 242-2001).<br/>2. Penerapan relai arah 67 (menghadap ke dalam trafo) di sisi sekunder untuk memutus PMT sekunder trafo A lebih cepat dari OCR trafo B (Sumber: Blackburn & Domin, 2014).<br/>3. Kenaikan rating hubung singkat I_k3'' pada busbar LV sebesar hampir 2× dibanding operasi tunggal (Sumber: IEC 60909-0:2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Back-feed current (arus balik ke trafo terganggu); 67-secondary directional interlock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: bila trafo A & B identik dan satu terganggu di sisi MV, relai 67 sekunder A trip dalam 0,10 s sementara OCR sekunder B tetap aman di 0,40 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua trafo 1.600 kVA beroperasi paralel menyuplai LVMDP 400 V. Gangguan pada kabel MV trafo A menerima arus balik 20 kA dari trafo B. Relai arah 67 pada ACB sekunder trafo A memutus dalam 0,10 s, menjaga busbar LVMDP tetap menyala oleh trafo B. Latihan: Jelaskan apa yang terjadi bila kedua ACB sekunder hanya memakai OCR 51 non-terarah identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kapasitas berbagi beban reaktif (droop).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis skenario paralel dan N-1 pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan dua transformator paralel tanpa proteksi diferensial 87T atau relai arah 67 pada PMT sekunder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Koordinasi Proteksi Motor, Starter, dan MCC</h2></summary>
<p><strong>Catatan:</strong> Membahas batas starting vs stall motor, koordinasi starter Tipe 1/2, soft-starter/VFD, 50G/51G CBCT, dan dampak motor terbesar pada incoming.</p>
  <details>
  <summary><h3>A. Peta Koordinasi Motor Induksi: Starting Curve vs Safe Stall Time</h3></summary>
  <p><strong>Catatan:</strong> Menyelamatkan motor dari trip palsu saat start sekaligus mencegah belitan terbakar saat rotor macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi ideal kurva overload (49/51), instantaneous (50), dan batas thermal damage motor induksi tegangan menengah.</p>
  <h4>Poin bahasan</h4><p>1. Kurva akselerasi motor (LRC 5–7× I_FLA selama 4–15 s) pada tegangan 100% dan tegangan turun 80% saat busbar drop (Sumber: IEEE Std 242-2001).<br/>2. Kurva batas termal motor: hot safe stall time selalu lebih pendek daripada cold safe stall time (Sumber: Tiza Group, 2026).<br/>3. Penetapan pickup elemen instantaneous 50 di atas 1,6×–2,0× LRC (untuk menghindari trip akibat puncak asimetris awal starting) (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>LRC (Locked Rotor Current); t_start waktu start; t_stall,hot waktu aman rotor tertahan kondisi panas; SF motor (Service Factor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) plot LRC pada t_start (termasuk kondisi 80% V); (2) plot titik t_stall,hot dan kurva kerusakan stator; (3) tempatkan kurva 49/51 tepat di antara keduanya; (4) setel 50 ≥ 1,8× LRC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 6,6 kV memiliki I_FLA = 100 A, LRC = 600 A, t_start = 8 s (100% V) / 11 s (80% V), dan t_stall,hot = 16 s. Kurva 49/51 harus bekerja > 12 s namun < 15 s pada 600 A. Elemen 50 disetel ≥ 1,8×600 = 1.080 A (t = 0,04 s). Latihan: Hitung risiko jika elemen 50 disetel tepat pada 1,2× LRC (720 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi diferensial motor 87M untuk motor berdaya > 1.500 kW.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kurva batas Bab 3.D ke dalam studi koordinasi motor lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menyetel elemen 50 motor tepat pada 1,1× LRC tanpa memperhitungkan offset DC asimetris 1,6×–1,8× pada siklus pertama starting.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi MCCB/Contactor-Fuse pada Starter Motor (Tipe 1 vs Tipe 2)</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat perlindungan fisik starter motor sesuai IEC 60947-4-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koordinasi Tipe 1 dan Tipe 2 pada kombinasi kontaktor, overload relay, dan sekring/MCCB.</p>
  <h4>Poin bahasan</h4><p>1. Koordinasi Tipe 1: setelah hubung singkat, kontaktor dan relay boleh rusak tetapi tidak membahayakan manusia/panel (Sumber: IEC 60947-2:2017).<br/>2. Koordinasi Tipe 2: setelah hubung singkat, tidak boleh ada kerusakan pada komponen kecuali las ringan kontak yang mudah dipisahkan (Sumber: PUIL 2020).<br/>3. Penyelarasan titik potong (crossover current I_c) antara kurva thermal overload dan sekring backup aM/gG (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinasi Tipe 1 vs Tipe 2; I_c arus titik potong antara overload relay dan gawai hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: kontaktor mampu memutus arus ≤ I_c; untuk arus > I_c, gawai hubung singkat (sekring/MCCB) wajib memutus sebelum batas ketahanan kontaktor terlampaui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Starter motor 30 kW (I_FLA = 55 A) memakai kontaktor berbatas putus 550 A. Jika kurva overload dan MCCB berpotongan di I_c = 420 A (< 550 A), maka kontaktor aman mengambil alih daerah overload dan MCCB mengambil alih hubung singkat. Latihan: Mengapa industri kontinu seperti petrokimia umumnya mewajibkan koordinasi Tipe 2?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan drop tegangan panjang kabel kontrol 24 VDC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi LV Bab 11 untuk aplikasi panel Motor Control Center (MCC).</p>
  <h4>Kesalahan umum</h4><p>Memasang overload relay tanpa memeriksa bahwa titik potong dengan sekring hulu berada di atas kemampuan pemutusan kontaktor.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Motor dengan Soft-Starter dan Variable Frequency Drive (VFD)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan setting proteksi terhadap profil arus starting rendah dan harmonisa VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang proteksi arus lebih dan gangguan tanah pada rangkaian yang dilengkapi penggerak kecepatan variabel (VFD).</p>
  <h4>Poin bahasan</h4><p>1. Penurunan arus starting menjadi 1,5×–3,0× I_FLA pada soft-starter/VFD sehingga kurva proteksi dapat lebih ketat (Sumber: IEEE Std 242-2001).<br/>2. Sifat VFD yang membatasi arus hubung singkat keluarannya (≈ 1,5× I_n) sehingga proteksi hilir memerlukan deteksi internal elektronik (Sumber: RelayProtect, 2026).<br/>3. Pengaruh arus bocor kapasitif frekuensi tinggi PWM terhadap pemilihan RCD tipe B atau tunda 51G (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>VFD (Variable Frequency Drive); PWM (Pulse Width Modulation); DC bus capacitor discharge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) amankan sisi masukan VFD dengan sekring semikonduktor super-cepat atau MCCB sesuai tabel pabrikan; (2) aktifkan proteksi elektronik internal untuk sisi motor; (3) gunakan RCD tipe B bila diwajibkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa 90 kW disuplai VFD berarus pengenal 180 A. Bila hubung singkat terjadi di terminal motor, IGBT VFD langsung mengunci arus pada < 270 A dalam mikrodetik. MCCB masukan 250 A tidak akan trip magnetik, sehingga trip harus dieksekusi oleh elektronik VFD. Latihan: Mengapa RCD tipe AC sering trip palsu pada jalur VFD?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter harmonisa pasif atau aktif pada VFD.</p>
  <h4>Keterkaitan</h4><p>Berperan pada modernisasi MCC industri di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai overload elektromekanis biasa di sisi keluaran VFD berfrekuensi variabel yang menyebabkan kesalahan bacaan termal.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Gangguan Tanah Motor (50G/51G) dengan CBCT</h3></summary>
  <p><strong>Catatan:</strong> Melindungi inti stator motor dari kerusakan terbakar akibat gangguan tanah arus kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setting sensitif 50G/51G motor dengan CBCT untuk mencegah kerusakan laminasi stator tanpa false trip saat start.</p>
  <h4>Poin bahasan</h4><p>1. Batas aman arus gangguan tanah stator motor: umumnya diputus secepat mungkin pada 5–15 A primer untuk meminimalkan perbaikan inti stator (Sumber: IEEE Std 242-2001).<br/>2. Penambahan tunda singkat 0,05–0,10 s pada 50G jika memakai koneksi 3-CT residual (bukan CBCT) untuk menolak saturasi start (Sumber: Blackburn & Domin, 2014).<br/>3. Pengecekan interaksi dengan proteksi gangguan tanah penyulang/MCC di hulu (margin CTI 0,15–0,20 s) (Sumber: Tiza Group, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>CBCT 50/1 A atau 100/1 A; t_50G tunda singkat anti-transien (0,04–0,10 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: I_p,50G ≥ 2 × I_capacitive kabel motor (tipikal 5–10 A primer pada motor MV) dan trip ≤ 0,10 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 6,6 kV 1.200 kW dihubungkan kabel 120 m dengan arus pengisian kapasitif 0,8 A. Dengan CBCT 50/1 A, 50G disetel pada 5 A (t = 0,05 s). Gangguan tanah awal di stator terputus jauh sebelum merusak laminasi. Latihan: Apa syarat mutlak agar arus kapasitif kabel luar tidak melewati CBCT saat gangguan eksternal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan sistem pembumian netral berresistansi tinggi (HRG) motor.</p>
  <h4>Keterkaitan</h4><p>Meneruskan penerapan Bab 7.B langsung ke perangkat motor MV.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tunda 51G motor terlalu lambat (> 0,5 s) sehingga inti besi stator meleleh saat gangguan tanah.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Motor Besar terhadap Koordinasi Incoming MCC/Switchgear</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satu motor terbesar tidak memaksa seluruh panel incoming dinaikkan melampaui batas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ruang koordinasi antara kurva start motor terbesar dan kurva proteksi incoming MCC/busbar MV.</p>
  <h4>Poin bahasan</h4><p>1. Pengambilan 'motor terbesar' sebagai beban acuan paling kanan pada grafik TCC sesuai kaidah IEEE Std 242-2001 (Sumber: IEEE Std 242-2001).<br/>2. Penjumlahan arus beban penuh sisa motor + arus starting motor terbesar sebagai beban puncak sementara pada relai incoming (Sumber: Tiza Group, 2026).<br/>3. Verifikasi bahwa relai incoming tidak trip meski seluruh motor lain berjalan 80% dan motor terbesar melakukan start dingin (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>I_tot,start = I_base,load + I_LRC,max (arus puncak sementara panel MCC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat lolos incoming: pada titik (I_tot,start, t_start), waktu operasi relai incoming harus > t_start + CTI (0,25–0,30 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCC 400 V memuat beban jalan normal 650 A ditambah start motor terbesar 110 kW (I_LRC = 1.150 A, t_start = 6 s). Total arus sementara incoming = 1.800 A selama 6 s. Bila incoming 1.250 A memiliki waktu trip 4,2 s pada 1.800 A, incoming akan trip! Solusi: naikkan pickup/TMS incoming atau pasang soft-starter. Latihan: Hitung arus sementara total bila soft-starter membatasi LRC motor 110 kW menjadi 3× I_FLA (570 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan drop tegangan busbar saat starting motor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan langsung mempersiapkan koordinasi sistem pembangkitan/DG di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengoordinasikan incoming MCC hanya terhadap arus beban nominal kontinu tanpa menguji skenario starting motor terbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Koordinasi Sistem Pembangkitan, Genset Darurat, dan PLTS/DG</h2></summary>
<p><strong>Catatan:</strong> Membahas 51V generator, dual setting group genset standby, integrasi IBR/PLTS, anti-islanding/UFLS, dan proteksi urutan negatif 46.</p>
  <details>
  <summary><h3>A. Koordinasi Proteksi Arus Lebih Generator dengan Voltage Restraint (51V)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi peluruhan arus hubung singkat generator sinkron agar relai cadangan tetap trip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan arus gangguan dari nilai subtransien ke tunak dan peran elemen 51V/51C saat koordinasi generator.</p>
  <h4>Poin bahasan</h4><p>1. Peluruhan arus gangguan generator sinkron dari reaktansi X_d'' (subtransien) menuju X_d' (transien) dan X_d (sinkron) (Sumber: IEEE Std 242-2001).<br/>2. Bahaya arus tunak gangguan (I_ss ≈ 1,0–1,5× I_FLA jika tanpa excitasi penguat) berada di bawah pickup OCR 51 biasa (Sumber: Blackburn & Domin, 2014).<br/>3. Penggunaan 51V (voltage-restrained) atau 51C (voltage-controlled) yang menurunkan pickup hingga 25%–50% saat tegangan busbar jatuh (Sumber: IEEE Std C37.2-2022).</p>
  <h4>Definisi &amp; notasi</h4><p>X_d'', X_d', X_d (p.u.); kurva decrement generator; 51V voltage-restrained overcurrent.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) plot kurva decrement generator pada lembar TCC; (2) plot kurva kerusakan termal generator; (3) tempatkan 51V di bawah kurva decrement dan di atas seluruh feeder hilir dengan CTI 0,25–0,30 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator 5 MVA 6,6 kV (I_FLA = 437 A) memiliki arus gangguan tunak 650 A (dengan penurunan tegangan terminal ke 30%). OCR 51 biasa setelan 550 A gagal trip cepat, sedangkan 51V menurunkan pickup efektif menjadi 165 A saat V = 30% sehingga generator terlindungi. Latihan: Mengapa kurva decrement generator harus selalu digambar terpisah dari kurva hubung singkat grid?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proteksi diferensial stator generator 87G (lihat Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjembatani koordinasi motor/beban (Bab 14) dengan sistem pembangkitan lokal (Bab 15.B–E).</p>
  <h4>Kesalahan umum</h4><p>Menyetel proteksi cadangan generator memakai kurva OCR 51 standar tanpa mempertimbangkan peluruhan arus sinkron.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Sistem Darurat (Genset Standby) dan Dual Setting Group</h3></summary>
  <p><strong>Catatan:</strong> Menjamin genset kecil tetap mampu memutus gangguan saat PLN padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perpindahan setting group otomatis pada relai incoming ketika suplai berpindah dari jaringan PLN ke genset darurat.</p>
  <h4>Poin bahasan</h4><p>1. Rasio arus hubung singkat PLN vs genset darurat yang dapat berbeda 5× hingga 15× lipat (Sumber: IEC 60909-0:2016).<br/>2. Risiko relai incoming (disetel untuk PLN) tidak pernah bekerja saat gangguan terjadi pada mode pulau genset (Sumber: IEEE Std 242-2001).<br/>3. Logika pemicu pergantian setting group (SG1 PLN ↔ SG2 genset) dari kontak bantu ATS/PMT kopel (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>SG1/SG2 (Setting Group aktif); mode pulau (islanded mode); ATS (Automatic Transfer Switch).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buat dua kolom setting terpisah di setting sheet (SG1 normal PLN, SG2 genset); uji kedua skenario arus gangguan pada plot TCC berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel 400 V mendapat I_k3'' = 25 kA dari trafo 1.250 kVA PLN, tetapi hanya 3,2 kA dari genset standby 400 kVA. ACB disetel I_sd = 8.000 A pada SG1 dan otomatis turun ke 1.800 A pada SG2 saat genset aktif. Latihan: Apa bahaya jika logika SG2 gagal kembali ke SG1 saat PLN menyala kembali?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema sinkronisasi dan load-sharing otomatis antar-genset.</p>
  <h4>Keterkaitan</h4><p>Melengkapi skenario operasi alternatif yang diperkenalkan pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu set setting OCR statis untuk mode PLN dan mode genset sehingga gangguan saat blackout tidak terputus.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Inverter PLTS Atap dan BESS terhadap Koordinasi Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan studi koordinasi dengan arus gangguan terbatas dari sumber berbasis inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kontribusi arus gangguan inverter (1,1–1,2× I_n) dan dampaknya terhadap koordinasi penyulang industri.</p>
  <h4>Poin bahasan</h4><p>1. Batas arus hubung singkat inverter surya/baterai hanya 1,1×–1,2× arus nominal akibat limitasi semikonduktor IGBT (Sumber: IEEE Std 242-2001).<br/>2. Perubahan arah aliran daya saat PLTS mengekspor kelebihan produksi ke jaringan sehingga menuntut relai 67/67N (Sumber: SPLN T5.002-1:2010).<br/>3. Keharusan fungsi anti-islanding dan decoupling pada PCC saat jaringan utilitas padam (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>IBR (Inverter-Based Resource); BESS (Battery Energy Storage System); batas arus 1,1–1,2 p.u.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) modelkan IBR sebagai sumber arus terbatas di software (bukan sumber tegangan X_d''); (2) evaluasi penurunan sensitivitas di sisi GI; (3) periksa koordinasi pemutus DC dan AC di PCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memasang PLTS atap 2 MW (I_n = 58 A pada 20 kV). Arus gangguan maksimum dari PLTS hanya ~69 A selama < 2 siklus, sangat kecil dibanding I_k3 PLN 8.000 A, tetapi tetap dapat mengganggu arah relai 67N sensitif bila ekspor daya tinggi. Latihan: Mengapa studi IBR tidak boleh memodelkan inverter sebagai generator sinkron dengan X_d'' = 15%?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian MPPT atau proteksi DC string surya secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti efek infeed yang dibahas pada Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan PLTS sebagai generator sinkron di ETAP sehingga arus hubung singkat terhitung membengkak tidak realistis.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Reverse Power (32) dan Anti-Islanding (81U/81O/27/59)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pembangkit internal dari operasi motoring dan kondisi pulau tak disengaja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setting waktu dan batas trip fungsi 32, 27/59, dan 81U/81O agar terkoordinasi dengan relai jaringan utama.</p>
  <h4>Poin bahasan</h4><p>1. Setelan tipikal 32 (daya balik): 2%–5% daya pengenal generator turbin uap/gas dan tunda 5–15 s untuk menghindari trip saat sinkronisasi (Sumber: IEEE Std C37.2-2022).<br/>2. Koordinasi proteksi under-frequency (81U) bertingkat agar pelepasan beban (load shedding) berjalan sebelum generator trip (Sumber: SPLN T5.002-1:2010).<br/>3. Waktu tunda proteksi tegangan kurang/lebih (27/59) yang harus lolos kedip tegangan temporer jaringan (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>32 (Reverse Power); 27/59 (Under/Over Voltage); 81U/81O (Under/Over Frequency); UFLS (Under-Frequency Load Shedding).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: urutkan ambang frekuensi/tegangan dari beban non-prioritas paling dulu, baru generator utama pada tahap terakhir dengan tunda koordinasi ≥ 0,20–0,50 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem pembangkit industri 50 Hz menetapkan UFLS Tahap 1 = 49,0 Hz (0,3 s, beban kantor), Tahap 2 = 48,5 Hz (0,3 s, beban tambahan), dan trip generator 81U = 47,5 Hz (1,0 s). Latihan: Sebutkan risiko jika generator memiliki setelan 81U = 49,0 Hz (0,2 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail pengaturan governor frekuensi atau AVR eksitasi.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pembangkitan lokal sebelum masuk ke jaringan ring/komunikasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel proteksi 32 dengan tunda < 1 s sehingga generator langsung trip akibat ayunan daya sinkronisasi awal.</p>
  </details>
  <details>
  <summary><h3>E. Penyelarasan Batas Termal Generator dengan Proteksi Arus Urutan Negatif (46)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rotor generator terbakar akibat gangguan tak simetris yang tidak diputus relai fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kurva koordinasi relai 46 (I₂²t = K) terhadap kurva proteksi gangguan 2 fasa penyulang hilir.</p>
  <h4>Poin bahasan</h4><p>1. Ketahanan arus urutan negatif kontinu generator sinkron (I₂ ≤ 8%–10%) dan rating transien I₂²t = K (tipikal 10–40 s) (Sumber: IEEE Std 242-2001).<br/>2. Hubungan antara gangguan fasa-ke-fasa lama di saluran distribusi dan pemanasan arus eddy dua kali frekuensi sistem di rotor (Sumber: Blackburn & Domin, 2014).<br/>3. Penyelarasan alarm (I₂ ≈ 5%–8%) dan kurva trip 46 di bawah batas kerusakan rotor tetapi di atas gangguan hilir (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>I_2 arus urutan negatif (p.u.); konstanta rotor K = I_2² × t (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria: waktu trip relai 46 pada gangguan 2 fasa hilir ≥ waktu trip penyulang + CTI, namun ≤ K / I_2².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator memiliki K = 20 s. Saat gangguan 2 fasa eksternal menghasilkan I_2 = 2,0 p.u., batas tahan rotor = 20 / (2²) = 5,0 s. Jika penyulang memutus dalam 0,8 s dan relai 46 disetel K_relai = 15 (trip 3,75 s), rotor aman dan koordinasi terjaga. Latihan: Hitung batas waktu tahan rotor jika I_2 naik menjadi 3,0 p.u.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proteksi kegagalan eksitasi (40) atau proteksi out-of-step (78).</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi generator Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fungsi 46 saat merancang koordinasi sistem industri dengan pembangkit sendiri dan beban tanur busur tak seimbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Koordinasi Jaringan Ring, Paralel, dan Logic Selectivity</h2></summary>
<p><strong>Catatan:</strong> Membahas gradien waktu loop, skema reverse blocking/GOOSE, breaker failure 50BF, Main-Tie-Main, dan manajemen perubahan topologi.</p>
  <details>
  <summary><h3>A. Prinsip Koordinasi Jaringan Ring (Loop Terbuka vs Loop Tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Menguasai perbedaan drastis kebutuhan relai pada distribusi ring terbuka dan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan waktu tunda bertingkat searah jarum jam dan berlawanan arah jarum jam pada jaringan loop tertutup.</p>
  <h4>Poin bahasan</h4><p>1. Jaringan ring terbuka (normally open point / NOP) berkoordinasi layaknya dua penyulang radial terpisah (Sumber: SPLN T5.002-1:2010).<br/>2. Jaringan loop tertutup membutuhkan relai arah 67 di setiap sisi gardu dengan gradien waktu meningkat ke arah sumber untuk kedua arah aliran (Sumber: Blackburn & Domin, 2014).<br/>3. Penentuan relai non-terarah (51) cukup pada gardu sumber karena arus hanya bisa mengalir keluar menuju loop (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>NOP (Normally Open Point); gradien waktu CW (clockwise) dan CCW (counter-clockwise).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur loop tertutup: (1) gambar aliran gangguan CW dari sumber ke semua gardu dan naikkan waktu per CTI; (2) ulangi untuk arah CCW; (3) pastikan relai sumber memiliki waktu tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop 3 gardu (S–G1–G2–S) dengan CTI = 0,25 s. Arah CW: G2-keluar (0,15 s) → G1-keluar (0,40 s) → S-CW (0,65 s). Arah CCW: G1-masuk (0,15 s) → G2-masuk (0,40 s) → S-CCW (0,65 s). Gangguan di G1–G2 diputus serentak oleh G1-keluar (0,40 s) dan G2-masuk (0,40 s). Latihan: Berapa waktu trip maksimum S-CW bila terdapat 5 gardu dalam satu loop?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema differential line 87L atau teleproteksi POTT/PUTT.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan relai arah 67 dari Bab 8 ke topologi ring nyata.</p>
  <h4>Kesalahan umum</h4><p>Menutup sakelar NOP pada jaringan ring yang hanya dilengkapi relai 51 non-terarah sehingga seluruh gardu ikut padam.</p>
  </details>
  <details>
  <summary><h3>B. Logic Selectivity (Blocking Scheme Berbasis Kabel atau GOOSE)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan penumpukan waktu bertingkat pada switchgear bertipe banyak busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema sinyal blokir antara relai penyulang dan incoming menggunakan pengawatan DC maupun IEC 61850 GOOSE.</p>
  <h4>Poin bahasan</h4><p>1. Prinsip kerja: relai hilir yang melihat gangguan langsung mengirim sinyal BLOCK ke relai hulu dalam waktu < 5–10 ms (Sumber: RelayProtect, 2026).<br/>2. Jika tidak ada sinyal BLOCK (gangguan terjadi di busbar hulu), relai incoming langsung trip cepat dalam 0,05–0,10 s (Sumber: IEEE Std 242-2001).<br/>3. Waktu tunggu pengaman (backup timer) tetap disetel di atas kurva normal agar kegagalan kabel/jaringan tetap selektif (Sumber: IEC 60255-151:2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Reverse blocking / Logic Selectivity; GOOSE (Generic Object Oriented Substation Event); Class TT6 3 ms (IEC 61850-5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan kecepatan deteksi start hilir + transmisi sinyal < waktu keputusan cepat hulu (mis. t_wait = 0,08 s); (2) pertahankan fungsi 51 standar sebagai backup jika sinyal hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Switchgear MV 3 tingkat normalnya membutuhkan t_incoming = 0,85 s di 12 kA. Dengan skema blocking cepat (t_start = 15 ms, GOOSE = 3 ms), gangguan busbar incoming diputus dalam 0,08 s (menghemat 0,77 s energi busur). Latihan: Apa yang terjadi jika kabel sinyal blokir dari penyulang A putus saat gangguan terjadi di penyulang A?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci konfigurasi berkas SCL/SCD atau redundansi jaringan PRP/HSR (dibahas khusus pada Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif teknis utama ketika ruang waktu CTI pada Bab 6.E habis.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan timer backup 51 standar ketika memakai logic selectivity sehingga sistem kehilangan proteksi saat kabel blokir rusak.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Intertripping (Direct Transfer Trip) dan CBF (50BF)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kegagalan mekanis PMT membuka saat perintah trip sudah dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan waktu tunda Breaker Failure (50BF) agar hanya memutus zona cadangan ketika PMT utama benar-benar macet.</p>
  <h4>Poin bahasan</h4><p>1. Waktu kerja CBF 50BF: mulai saat sinyal trip keluar, diperiksa apakah arus masih mengalir (t_reset + t_CB + margin = 0,15–0,25 s) (Sumber: IEEE Std C37.2-2022).<br/>2. Dua tahap 50BF: Tahap 1 re-trip PMT sendiri (opsional 0,05–0,08 s), Tahap 2 trip semua PMT terhubung ke busbar yang sama (0,18–0,25 s) (Sumber: Blackburn & Domin, 2014).<br/>3. Direct Transfer Trip (DTT) antar-sisi trafo ketika rele Buchholz atau 87T beroperasi (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>50BF / CBF (Circuit Breaker Failure); re-trip stage; DTT (Direct Transfer Trip).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_50BF = t_CB,max + t_reset,50 + t_margin. Prosedur: (1) pastikan elemen arus detektor 50BF memiliki reset cepat (< 20 ms); (2) pastikan t_50BF < waktu trip relai cadangan jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PMT 20 kV memiliki t_CB,max = 0,08 s dan elemen arus 50BF reset dalam 0,02 s. Dengan margin keamanan 0,08 s, waktu tunda 50BF disetel 0,18 s (lebih cepat dari waktu trip incoming 0,50 s). Latihan: Mengapa detektor arus 50BF harus memiliki rasio reset mendekati 100% dan waktu reset sangat cepat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail desain pengawatan matriks trip busbar 86 (lockout relay).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem keandalan Buku 42–44 dengan koordinasi switchgear Buku 45.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu tunda 50BF terlalu cepat (mis. 0,08 s) sehingga seluruh busbar trip saat PMT utama sebenarnya sedang membuka normal.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Sistem Bus-Tie Otomatis (ATSE / MTS / Main-Tie-Main)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketersediaan daya tanpa memicu paralel tak disengaja saat gangguan busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan interlock logika agar pemutus tie tidak menutup otomatis pada busbar yang sedang mengalami hubung singkat.</p>
  <h4>Poin bahasan</h4><p>1. Filosofi Main–Tie–Main: kondisi normal kedua Main tertutup dan Tie terbuka (split bus) untuk membatasi arus gangguan (Sumber: IEEE Std 242-2001).<br/>2. Larangan transfer otomatis (block auto-transfer) jika pemutus Main terbuka akibat trip proteksi hubung singkat (lockout 86) dan bukan kehilangan tegangan sumber (Sumber: Blackburn & Domin, 2014).<br/>3. Koordinasi batas waktu transfer (dead-bus transfer vs live transfer) agar terhindar dari arus inrush motor sisa (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Main-Tie-Main (2-out-of-3 interlocking); lockout relay 86; residual voltage transfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa sinyal 86 sebelum mengizinkan Tie menutup; aktifkan Setting Group alternatif (SG2) apabila satu Main memikul beban penuh kedua seksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema 2×2.000 kVA Main-Tie-Main, Main A terbuka karena gangguan 87T (86 aktif). Logika transfer memblokir Tie agar tidak menyuplai busbar yang mungkin masih terganggu; sebaliknya jika tegangan PLN hilang (27 aktif, 86 nol), Tie menutup setelah 2 s. Latihan: Mengapa arus gangguan melonjak saat sistem dioperasikan 3-closed (Main A, Main B, dan Tie tertutup bersamaan)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan waktu sinkronisasi fasa pada live transfer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi skenario N-1 pada Bab 2.E dan Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sistem ATS/Tie menutup otomatis langsung ke busbar yang baru saja trip akibat hubung singkat internal.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Selektivitas pada Jaringan Berubah-Ubah (Dynamic Topology)</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan keandalan koordinasi ketika konfigurasi jaringan sering diubah operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan protokol audit koordinasi setiap kali terdapat pergantian beban, penambahan trafo, atau manuver jaringan permanen.</p>
  <h4>Poin bahasan</h4><p>1. Kewajiban membuka ulang setting sheet setiap kali terjadi perubahan beban atau topologi jaringan (Sumber: RelayProtect, 2026).<br/>2. Bahaya penurunan arus gangguan atau hilangnya margin CTI akibat rekonfigurasi manuver sementara (Sumber: SPLN T5.002-1:2010).<br/>3. Penggunaan tag peringatan dan prosedur Manajemen Perubahan (MOC) dalam sistem mutu pemeliharaan pabrik (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>MOC (Management of Change); adaptive protection; topology audit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur MOC 4 langkah: (1) catat perubahan kapasitas/rute kabel; (2) jalankan ulang hubung singkat & plot TCC; (3) perbarui setting sheet jika CTI < batas minimum; (4) arsipkan revisi terbaru di panel dan SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memindahkan 3 penyulang pompa dari busbar B ke busbar A sehingga beban busbar A naik 35%. Tanpa evaluasi ulang, relai incoming A trip overload pada jam puncak minggu pertama. Latihan: Sebutkan 3 jenis perubahan instalasi yang wajib memicu studi koordinasi ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem perangkat lunak digital twin real-time otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teknis jaringan Bab 16 sebelum masuk ke simulasi software Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil studi koordinasi berlaku permanen seumur hidup pabrik tanpa mekanisme MOC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Simulasi Perangkat Lunak (ETAP/SKM/DIgSILENT) dan Validasi</h2></summary>
<p><strong>Catatan:</strong> Membahas pemodelan SLD, Star/TCC dan SoO, validasi manual silang, analisis sensitivitas skenario, dan ekspor setting sheet sekunder.</p>
  <details>
  <summary><h3>A. Pemodelan SLD dan Basis Data Perangkat pada ETAP/SKM/DIgSILENT</h3></summary>
  <p><strong>Catatan:</strong> Menghindari garbage-in garbage-out saat memindahkan data lapangan ke perangkat lunak simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan pemodelan grid utilitas, trafo, kabel, motor, dan gawai proteksi secara akurat di lingkungan perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>1. Verifikasi satuan input (MVA_sc, X/R, panjang kabel km/m, tegangan dasar kV) agar selaras dengan IEC 60909-0:2016 (Sumber: IEC 60909-0:2016).<br/>2. Pemilihan model pabrikan tepat dari library resmi (merek, seri, trip unit elektronik, dan rasio CT) (Sumber: Tiza Group, 2026).<br/>3. Penamaan konsisten (tag ID unik) antara SLD lapangan, tabel Excel, dan berkas proyek ETAP/SKM (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Library curve; tag ID; fault calculation standard (IEC 60909 vs ANSI C37).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bangun SLD topologi; (2) input semua impedansi & nameplate; (3) jalankan Load Flow untuk verifikasi tegangan normal (±5%) sebelum Short-Circuit dan Star/TCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan mengetik satuan panjang kabel dari 150 m menjadi 150 km membuat arus gangguan di busbar turun dari 18 kA menjadi 0,12 kA dan merusak seluruh grafik TCC. Verifikasi awal Load Flow langsung menangkap kejanggalan drop tegangan 98%. Latihan: Sebutkan 3 pemeriksaan cepat untuk menangkap salah input data sebelum membuat grafik TCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lisensi atau instalasi perangkat lunak berbayar tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan digital langsung dari seluruh teori Bab 2–16.</p>
  <h4>Kesalahan umum</h4><p>Memilih model gawai 'generic' di library software saat data pabrikan sebenarnya tersedia lengkap di panel lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Menjalankan Simulasi Star/TCC dan Sequence of Operation (SoO)</h3></summary>
  <p><strong>Catatan:</strong> Menguji perilaku dinamis pasangan gawai secara visual dan berurutan pada titik gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fitur fault insertion (sequence viewer) untuk membuktikan urutan trip aktual di berbagai lokasi busbar.</p>
  <h4>Poin bahasan</h4><p>1. Menjatuhkan gangguan 3 fasa, 2 fasa, dan 1 fasa-tanah di setiap busbar kritis untuk melihat urutan trip bertahap (Sumber: IEEE Std 242-2001).<br/>2. Pembacaan waktu operasi berurutan (step 1, step 2, step 3) dan verifikasi otomatis CTI antar-gawai (Sumber: Tiza Group, 2026).<br/>3. Pemisahan tampilan Star View khusus fasa dan khusus gangguan tanah agar kurva tetap rapi (maksimum 4–5 kurva per lembar) (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Sequence of Operation (SoO); Star/TCC View; clipping/crossing highlight.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: uji minimal 3 jenis gangguan (3φ max, 3φ min, 1φ-G min) pada setiap segmen panel lalu simpan tabel SoO ke dalam lampiran laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi gangguan 3 fasa 22 kA di bus MCC-1 menampilkan SoO: (1) MCCB Feeder 40 ms → (2) MCCB Incoming MCC 240 ms → (3) ACB LVMDP 480 ms. Margin masing-masing 200 ms dan 240 ms, seluruhnya lulus. Latihan: Mengapa pengujian SoO gangguan 1 fasa-tanah wajib dijalankan terpisah dari gangguan 3 fasa?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi transien elektromagnetik (EMTP/PSCAD).</p>
  <h4>Keterkaitan</h4><p>Mengubah hasil perhitungan manual Bab 6 menjadi bukti visual dan tabel audit otomatis.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil tangkapan layar grafik TCC statis tanpa menjalankan uji Sequence of Operation pada busbar ujung.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Silang Hasil Software dengan Hitungan Manual</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ketergantungan buta pada keluaran perangkat lunak saat terjadi anomali kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemeriksaan sanity check manual pada dua titik arus kritis untuk memverifikasi ketepatan library software.</p>
  <h4>Poin bahasan</h4><p>1. Pemeriksaan ulang rumus IEC 60255-151 atau IEEE C37.112 menggunakan kalkulator pada arus M = 5 dan M = 10 (Sumber: IEC 60255-151:2009).<br/>2. Pengecekan apakah software otomatis menambahkan toleransi band, waktu buka PMT, dan faktor konversi Dyn (Sumber: Tiza Group, 2026).<br/>3. Penyelidikan perbedaan > 5% antara hitungan manual dan output software (sering kali akibat salah pilih versi kurva atau konstanta B IEEE) (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Sanity check; deviasi toleransi (≤ ±5%); versi library curve.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus verifikasi cepat: Δ% = |t_manual − t_software| / t_manual × 100%. Jika Δ% > 5%, audit kembali parameter kurva yang dipilih di library.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Software melaporkan t = 0,48 s pada relai IEC SI (TMS = 0,15, M = 8). Hitungan manual: t = 0,15 × 0,14 / (8^0,02 − 1) = 0,021 / 0,04247 = 0,494 s. Selisih 2,8% (valid, akibat pembulatan internal). Latihan: Jika software menampilkan 0,88 s pada kasus yang sama, parameter apa yang paling mungkin keliru dipilih?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman skrip otomasi API internal software.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi teknis sebelum hasil diekspor ke studi arc-flash Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka output software ke setting sheet lapangan tanpa satu pun verifikasi manual silang.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas dan Skenario Ekstrem Berbasis Software</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketangguhan desain koordinasi terhadap ketidakpastian data utilitas dan perubahan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan variasi parameter MVA_sc PLN (±20%), suhu kabel, dan posisi tap trafo menggunakan fitur skenario/study case.</p>
  <h4>Poin bahasan</h4><p>1. Pengujian batas atas dan bawah MVA_sc utilitas (karena data PLN sering berubah akibat pengembangan GI baru) (Sumber: SPLN T5.002-1:2010).<br/>2. Pembandingan hasil antara mode operasi normal, paralel, dan genset darurat dalam satu matriks perbandingan (Sumber: IEEE Std 242-2001).<br/>3. Identifikasi titik paling rapuh (bottleneck CTI) yang paling dulu gagal ketika MVA_sc naik 25% (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Study case comparison; sensitivity matrix; bottleneck device.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: duplikasi basis kasus ke 3–4 skenario (Base, Max Fault, Min Fault, Island), lalu tandai setiap pasangan gawai dengan CTI terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat MVA_sc PLN naik dari 350 MVA ke 500 MVA akibat gardu induk baru, arus busbar 20 kV naik dari 9,2 kA ke 12,8 kA. Margin CTI antara outgoing dan incoming turun dari 0,26 s menjadi 0,19 s (di bawah batas 0,20 s). Latihan: Sebutkan dua tindakan korektif bila studi sensitivitas mendeteksi margin turun di bawah batas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi probabilistik Monte Carlo.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keandalan rekomendasi laporan akhir pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan satu skenario tunggal ideal tanpa menguji ketidakpastian data hubung singkat utilitas.</p>
  </details>
  <details>
  <summary><h3>E. Ekspor Setting Sheet dan Penyelarasan dengan File Konfigurasi Relai</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil studi simulasi langsung ke tangan teknisi pengujian di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap parameter di laporan studi memiliki padanan tepat dengan menu setting aktual relai (ABB/SEL/Siemens/Schneider).</p>
  <h4>Poin bahasan</h4><p>1. Pemetaan satuan sekunder (A sec, s, TMS/TD, kurva) karena relai fisik di panel umumnya menerima input arus sekunder CT (Sumber: IEC 60255-1:2022).<br/>2. Pencantuman rasio CT, polaritas, fungsi aktif/nonaktif (50/51/50N/51N), dan nomor versi firmware relai (Sumber: RelayProtect, 2026).<br/>3. Validasi silang agar tidak ada parameter yang hilang atau berubah saat diinput ke software pabrikan (DIGSI/PCM600/AcSELerator) (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Setting sheet (lembar setelan); I_sec = I_pri / CT_ratio; firmware version.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buat kolom berdampingan antara Nilai Primer (hasil TCC) dan Nilai Sekunder (input panel), lalu verifikasi oleh insinyur kedua (peer check).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil studi TCC memberi I_p = 360 A primer pada CT 400/5 A (rasio 80:1). Setting sheet wajib mencantumkan nilai input sekunder 360 / 80 = 4,50 A (atau 0,90 × I_n) beserta kurva IEC SI TMS = 0,18. Latihan: Apa dampak fatal bila teknisi salah memasukkan rasio 400/1 A alih-alih 400/5 A ke dalam relai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail struktur file XRIO atau CID IEC 61850 (lihat Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menjadi jembatan menuju studi arc-flash Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan grafik TCC tanpa tabel konversi nilai primer-ke-sekunder yang siap diinput teknisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Trade-off Arc-Flash, Keselamatan Kerja, dan Kualitas Daya</h2></summary>
<p><strong>Catatan:</strong> Membahas hubungan energi busur vs waktu trip, sakelar ERMS/ARMS, arc-flash relay optik, harmonisa triplen, dan label peringatan panel.</p>
  <details>
  <summary><h3>A. Hubungan Langsung Waktu Pemutusan Proteksi dengan Energi Arc-Flash</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa menunda trip demi selektivitas menaikkan bahaya ledakan busur listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketergantungan linear energi insiden (cal/cm²) terhadap waktu pemutusan gangguan sesuai IEEE Std 1584-2018.</p>
  <h4>Poin bahasan</h4><p>1. Energi insiden (Incident Energy, E) berbanding lurus dengan durasi busur (t_arc) hingga batas pemotongan 2 detik (Sumber: IEEE Std 1584-2018).<br/>2. Konflik klasik desain: mengejar CTI panjang (0,40 s) di busbar utama mendorong kategori PPE dari 2 menjadi 4 atau melampaui 40 cal/cm² (Sumber: IEEE Std 242-2001).<br/>3. Pendekatan keseimbangan: pemutusan instan di arus sangat tinggi atau penggunaan skema pengaman lokal (ZSI/maintenance switch) (Sumber: IEEE Std 1584-2018).</p>
  <h4>Definisi &amp; notasi</h4><p>E energi insiden (cal/cm² atau J/cm²); I_arc arus busur (kA); AFB (Arc Flash Boundary, m/mm); PPE (Personal Protective Equipment).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara proporsional pada I_arc konstan: E_baru = E_lama × (t_baru / t_lama). Prosedur: evaluasi E pada setiap busbar kerja utama setelah kurva koordinasi awal selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar 400 V dengan t_trip = 0,80 s menghasilkan E = 16,4 cal/cm² (PPE tinggi). Jika optimasi ZSI/instan menurunkan waktu trip menjadi 0,20 s (seperempatnya), maka E turun menjadi ≈ 4,1 cal/cm² (jauh lebih aman). Latihan: Hitung perkiraan energi baru bila waktu trip dipangkas dari 0,50 s menjadi 0,10 s pada busbar 24 cal/cm².</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang seluruh persamaan regresi penuh IEEE Std 1584-2018 (jarak kerja, konfigurasi elektroda VCB/HCB).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan koordinasi Bab 4–17 dengan keselamatan jiwa operator.</p>
  <h4>Kesalahan umum</h4><p>Mengorbankan keselamatan personel dengan mempertahankan tunda 1,0 s di busbar kerja semata-mata demi selektivitas penuh.</p>
  </details>
  <details>
  <summary><h3>B. Energy-Reducing Maintenance Switch (ERMS) dan ARMS</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi arc-flash sementara saat teknisi sedang bekerja di dekat panel bertegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penggunaan sakelar pemilih mode pemeliharaan yang mengaktifkan instantaneous sementara selama pekerjaan inspeksi.</p>
  <h4>Poin bahasan</h4><p>1. Fungsi ERMS/ARMS: mengaktifkan setting group pemeliharaan berkecepatan tinggi (tanpa tunda) dengan indikator lampu biru di pintu panel (Sumber: IEEE Std 1584-2018).<br/>2. Konsekuensi yang diterima secara sadar: saat ERMS aktif, selektivitas sementara dikorbankan demi keselamatan nyawa teknisi (Sumber: IEEE Std 242-2001).<br/>3. Kewajiban prosedur LOTO/SOP untuk mengembalikan sakelar ke posisi normal setelah pekerjaan selesai (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>ERMS (Energy-Reducing Maintenance Switch); SG_maint (Setting Group pemeliharaan cepat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan indikasi visual jelas (ON = mode bahaya rendah, selektivitas turun); (2) verifikasi waktu trip turun < 0,06 s; (3) dokumentasikan dalam SOP izin kerja listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel LVMDP 2.500 A, mode normal (t = 0,45 s) memiliki E = 19,2 cal/cm². Saat ERMS diaktifkan sebelum inspeksi termografi, relai berpindah ke instantaneous (t = 0,05 s) sehingga E turun menjadi 2,1 cal/cm². Latihan: Mengapa sakelar ERMS harus memiliki pengunci atau log SCADA saat sedang aktif?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup spesifikasi teknis baju tahan api (arc-rated suit).</p>
  <h4>Keterkaitan</h4><p>Menawarkan solusi praktis terhadap konflik Bab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sakelar ERMS terus berada pada posisi aktif setelah pemeliharaan selesai sehingga pabrik sering mengalami blackout akibat gangguan kecil.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Relai Deteksi Busur Optik (Arc-Flash Relay) ke Koordinasi</h3></summary>
  <p><strong>Catatan:</strong> Mencapai waktu trip 5–10 ms untuk gangguan busbar tanpa mengorbankan selektivitas penyulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kombinasi sensor cahaya optik dan sensor arus lebih (dual-criteria) untuk memotong energi busur secara drastis.</p>
  <h4>Poin bahasan</h4><p>1. Logika AND antara deteksi kilatan cahaya (> ambang lux) dan lonjakan arus gangguan (> 1,5× I_n) agar kebal kilatan kamera/lampu senter (Sumber: RelayProtect, 2026).<br/>2. Pemutusan sangat cepat (output solid-state < 2 ms, total + PMT ≈ 40–60 ms) tanpa menunggu timer CTI (Sumber: IEEE Std 1584-2018).<br/>3. Pemisahan zona sensor serat optik per kompartemen (busbar, kabel, PMT) agar trip tetap selektif pada seksi terganggu saja (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Arc-flash relay (50L/50AF); sensor serat optik loop/point; dual-criteria (light + current).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pasang sensor optik di kompartemen busbar & terminasi kabel; (2) hubungkan keluaran ke trip coil PMT incoming/kopel; (3) uji fungsi dengan flash gun dan injeksi arus simultan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Switchgear 20 kV memiliki incoming dengan t = 0,70 s (energi busur 34 cal/cm²). Pemasangan arc-flash relay memotong waktu total menjadi 0,06 s sehingga energi turun di bawah 3 cal/cm² tanpa mengubah koordinasi penyulang di hilir. Latihan: Mengapa kriteria cahaya saja tanpa konfirmasi arus tidak disarankan untuk men-trip PMT utama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail instalasi mekanis braket serat optik di dalam sel switchgear.</p>
  <h4>Keterkaitan</h4><p>Melengkapi portofolio ZSI (Bab 11.D) dan GOOSE (Bab 16.B).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor optik hanya di kompartemen busbar tanpa mengamankan kompartemen terminasi kabel tempat gangguan busur paling sering bermula.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Harmonik dan Kualitas Daya terhadap Waktu Operasi Relai</h3></summary>
  <p><strong>Catatan:</strong> Mencegah trip palsu akibat distorsi gelombang arus pada beban nonlinear industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan pembacaan fundamental-DFT versus true-RMS pada gawai proteksi saat THD arus tinggi.</p>
  <h4>Poin bahasan</h4><p>1. Perbedaan relai mikroprosesor (menyaring ke fundamental 50 Hz via DFT) dibanding pemutus termal/elektromekanis yang merespons true-RMS (Sumber: IEC 60255-151:2009).<br/>2. Pengaruh beban VFD, tanur busur, dan lampu LED masif yang menaikkan arus netral harmonisa ke-3 (triplen) pada konduktor N (Sumber: PUIL 2020).<br/>3. Risiko trip dini pemutus LV atau relai 51N akibat harmonisa ke-3 yang tidak saling meniadakan di penghantar netral (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>THD_I (Total Harmonic Distortion arus); true-RMS vs fundamental DFT; harmonisa triplen (ke-3, 9, 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: bila THD_I > 15%–20%, verifikasi apakah MCCB/relai membaca true-RMS dan perhitungkan kenaikan arus netral I_N ≈ 3 × I_h3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban gedung perkantoran ber-PC/LED menghasilkan arus fundamental seimbang 100 A per fasa tetapi mengandung 30% harmonisa ke-3. Arus netral mencapai 3×30 = 90 A sehingga dapat memicu trip palsu proteksi netral atau 51N. Latihan: Mengapa relai digital berbasis DFT 50 Hz cenderung kurang sensitif terhadap arus harmonisa frekuensi tinggi dibanding fuse?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter harmonisa aktif atau pasif.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung menuju diskusi arsitektur DSP/DFT di Buku 46.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan relai pembaca fundamental murni dengan klaim perlindungan termal kabel yang dipanaskan arus harmonisa total.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Label Peringatan Arc-Flash dan Pembaruan Studi Berkala</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil kalkulasi proteksi menjadi informasi keselamatan visual langsung di pintu panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun isi wajib label peringatan arc-flash dan jadwal review studi 5 tahunan sesuai praktik industri.</p>
  <h4>Poin bahasan</h4><p>1. Data wajib pada label panel: tegangan nominal, AFB (jarak batas aman), energi insiden (cal/cm²) atau kategori PPE, serta batas pendekatan terbatas/terlarang (Sumber: IEEE Std 1584-2018).<br/>2. Kewajiban memperbarui label segera setelah setting relai atau rating pemutus berubah (Sumber: IEEE Std 242-2001).<br/>3. Siklus audit ulang minimum setiap 5 tahun atau ketika terjadi modifikasi besar sistem tenaga (Sumber: IEEE Std 1584-2018).</p>
  <h4>Definisi &amp; notasi</h4><p>AFB (Arc Flash Boundary); Limited & Restricted Approach Boundary; label tanggal penerbitan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan nomor panel di label cocok 100% dengan SLD; (2) cantumkan tanggal studi; (3) serahkan daftar perubahan label bersama setting sheet final.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah waktu trip incoming diturunkan dari 0,80 s ke 0,30 s, label lama 22 cal/cm² wajib dicabut dan diganti label baru 8,2 cal/cm² agar teknisi memiliki data keselamatan akurat. Latihan: Sebutkan 3 item informasi wajib pada label arc-flash pintu switchgear.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan regulasi K3 nasional Kementerian Ketenagakerjaan (PP/Permenaker).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan langsung menyiapkan studi kasus terpadu di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setting relai di lapangan untuk keperluan produksi tanpa memperbarui label bahaya arc-flash di pintu panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu Koordinasi Proteksi Nyata</h2></summary>
<p><strong>Catatan:</strong> Menyajikan 5 studi kasus lengkap: radial 20 kV–400 V, dua-trafo paralel, penyulang recloser/FCO, audit retrofit, dan kawasan hybrid PLTS+genset.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Koordinasi Gardu Induk Pabrik 20 kV ke Panel LVMDP 400 V</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh prinsip radial dari titik PLN hingga beban motor terbesar dalam satu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan koordinasi ujung-ke-ujung 4 tingkat dari MCB/MCCB LV hingga relai incoming 20 kV terhadap batas PLN.</p>
  <h4>Poin bahasan</h4><p>1. Profil sistem: suplai PLN 20 kV (batas t_PLN = 0,80 s di 8 kA), Trafo 2.000 kVA 20/0,4 kV Z = 6%, LVMDP 400 V (I_k3 = 44 kA), MCCB 400 A, dan Motor terbesar 110 kW (Sumber: SPLN T5.002-1:2010).<br/>2. Pemilihan setting: MCCB 400 A (t_sd = 0,10 s), ACB Utama 3.200 A (t_sd = 0,30 s, I_i = OFF), OCR Trafo 20 kV (IEC EI, t = 0,55 s di 880 A ref 20 kV) (Sumber: Tiza Group, 2026).<br/>3. Verifikasi seluruh batas: kurva I²t kabel, IEEE C57.109 trafo, titik inrush 10× (577 A, 0,1 s), serta batas atas PLN 0,80 s (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus terpadu 4 tingkat; margin CTI antar-tingkat 0,20–0,25 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit akhir: periksa berurutan (1) start motor, (2) I²t kabel, (3) inrush trafo, (4) IEEE C57.109, (5) seluruh CTI seri, dan (6) batas PLN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gangguan busbar LVMDP 44 kA (880 A di 20 kV), ACB utama trip dalam 0,30 s dan OCR trafo 20 kV trip dalam 0,55 s (margin 0,25 s; di bawah batas PLN 0,80 s dengan sisa 0,25 s). Latihan: Jika waktu trip OCR trafo terpaksa naik ke 0,70 s demi lolos inrush, apakah masih aman terhadap batas PLN 0,80 s?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu jalur radial utama; jaringan bercabang ganda dianalisis pada Bab 19.B.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis praktis Bab 6, 11, 12, 13, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan titik inrush trafo 20 kV saat mengejar margin 0,25 s di bawah batas PLN.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Koordinasi Sistem Dua-Trafo Paralel dengan Bus-Coupler</h3></summary>
  <p><strong>Catatan:</strong> Menguji kompleksitas proteksi ketika busbar industri beroperasi dengan kontinuitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan trip selektif saat terjadi gangguan di seksi A, di penyulang, dan di kabel primer trafo A.</p>
  <h4>Poin bahasan</h4><p>1. Profil sistem: 2×1.600 kVA 20/0,4 kV, operasi paralel Main A–Tie–Main B (I_k3'' paralel = 62 kA) (Sumber: IEC 60909-0:2016).<br/>2. Penetapan relai arah 67 pada kedua ACB sekunder menghadap ke trafo untuk memutus back-feed gangguan internal trafo dalam 0,10 s (Sumber: IEEE Std 242-2001).<br/>3. Penyelarasan waktu: MCCB outgoing (0,10 s) < ACB Bus-Coupler (0,30 s) < ACB Main A/B (0,50 s) < OCR Primer 20 kV (0,75 s) (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi paralel N-1; I_backfeed dari trafo sehat ke trafo terganggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 3 lokasi gangguan: (a) outgoing → hanya MCCB trip (0,10 s); (b) busbar A → Tie (0,30 s) & Main A (0,50 s) trip, busbar B hidup; (c) trafo A → 67 sekunder A (0,10 s) & OCR primer A trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gangguan internal pada trafo A menerima arus balik ~31 kA dari trafo B melalui Tie dan Main A. Elemen 67 pada Main A langsung membuka dalam 0,10 s, menjaga busbar A dan B tetap tersuplai penuh oleh trafo B. Latihan: Mengapa ACB Tie tetap perlu bekerja pada gangguan busbar A meski Main A sudah trip?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup skema busbar diferensial 87B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep Bab 8.C, 13.E, dan 16.D secara bersama.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan waktu trip Bus-Coupler dengan waktu trip Main A/B sehingga gangguan di satu seksi memadamkan kedua seksi.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Koordinasi Penyulang Pedesaan 20 kV dengan Recloser & FCO</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan strategi fuse-saving, sectionalizer, dan koordinasi NGR pada jaringan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan setting relai GI, recloser tengah, sectionalizer, dan FCO cabang terbesar pada penyulang SUTM 25 km.</p>
  <h4>Poin bahasan</h4><p>1. Profil penyulang: SUTM 20 kV, NGR 40 Ω (289 A), I_k3,pangkal = 4.500 A, I_k3,ujung = 750 A (R_f = 6,0) (Sumber: SPLN T5.002-1:2010).<br/>2. Konfigurasi: FCO cabang terbesar 40T, sectionalizer (2 count), recloser 2F–2S (kurva EI), relai GI (IEC EI + 51N DT 0,50 s) (Sumber: IEEE Std 242-2001).<br/>3. Uji koordinasi tanah terpisah: FCO tidak peka terhadap gangguan tanah 200 A, sehingga recloser 51N disetel 0,25 s dan GI 51N = 0,55 s (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>R_f = 6,0 (rasio arus gangguan pangkal/ujung); 2F–2S lockout 4 shot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kedua elemen (fasa dan tanah) di 3 lokasi: pangkal recloser, belakang FCO 40T, dan ujung penyulang 25 km.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gangguan fasa 1.200 A di belakang FCO 40T, shot cepat recloser (0,08 s) berada di bawah 0,75×MMT FCO (0,24 s) sehingga gangguan temporer hilang tanpa mengganti sekring. Gangguan permanen dibiarkan melelehkan FCO pada shot lambat (0,60 s). Latihan: Jika pelanggan industri prioritas komplain akibat kedip tegangan, perubahan apa yang dilakukan pada mode fast recloser?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan drop tegangan panjang penyulang.</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan Bab 7.D, Bab 9.D, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva SI untuk relai GI dan recloser sehingga berpotongan dengan FCO 40T pada arus gangguan dekat percabangan.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Audit Retrofit Pabrik Lama dan Eliminasi Trip Palsu</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis akar masalah koordinasi buruk yang sering memicu blackout produksi berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit forensik setting eksisting dan menyusun rencana koreksi berbiaya rendah tanpa mengganti seluruh switchgear.</p>
  <h4>Poin bahasan</h4><p>1. Gejala lapangan: gangguan kecil motor pompa 30 kW selalu membuat seluruh panel LVMDP pabrik padam (trip bersama) (Sumber: IEEE Std 242-2001).<br/>2. Temuan audit: ACB utama ber-instantaneous (I) aktif pada 4× I_n (8.000 A), MCCB tidak punya tunda short-time, dan rasio CT di relai MV salah input (Sumber: Tiza Group, 2026).<br/>3. Rencana perbaikan bertahap: matikan fungsi I pada ACB utama, aktifkan t_sd = 0,30 s, perbaiki rasio CT relai, dan verifikasi label arc-flash baru (Sumber: IEC 60947-2:2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Forensik koordinasi; COMTRADE/event recorder; root cause analysis (RCA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur retrofit: (1) unduh event log dan setting aktual dari panel; (2) reproduksi masalah pada model software; (3) uji koreksi setting murah sebelum mengusulkan penggantian hardware.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Event log menunjukkan ACB 2.000 A trip seketika (28 ms) pada arus 9,4 kA saat motor pompa mengalami hubung singkat terminal. Setelah I_i dinaikkan ke 28 kA dan t_sd disetel 0,25 s, gangguan berikutnya hanya memutus MCCB pompa dalam 35 ms. Latihan: Sebutkan 2 data wajib yang harus diunduh dari relai saat menyelidiki kasus false trip.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas investigasi kebakaran listrik tingkat hukum.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung proses audit untuk insinyur pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengusulkan pembelian panel switchgear baru tanpa terlebih dahulu mengaudit setting trip unit eksisting.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Koordinasi Kawasan Industri dengan PLTS Atap dan Genset</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tantangan jaringan modern dengan sumber campuran utilitas, genset, dan surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi 3 mode operasi (PLN+PLTS, PLN saja, Genset+PLTS) untuk memastikan keamanan dan selektivitas di seluruh mode.</p>
  <h4>Poin bahasan</h4><p>1. Profil kawasan: PLN 20 kV, Trafo 3 MVA, PLTS atap 1,5 MWp, dan 2×Genset 1 MVA sebagai cadangan blackout (Sumber: IEEE Std 242-2001).<br/>2. Penetapan relai arah 67/67N di PCC untuk mendeteksi gangguan sisi PLN saat PLTS ekspor dan memblokir islanding (Sumber: PUIL 2020).<br/>3. Penggunaan SG1 (PLN) dan SG2 (Genset) agar sensitivitas OCR tetap ≥ 2,0 pada gangguan minimum mode pulau (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid industrial microgrid; 3 mode operasi; anti-islanding interlock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buat tabel matriks 3 mode operasi yang membuktikan seluruh nilai I_k3, I_k1, SF, dan CTI tetap lulus di setiap mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mode Genset+PLTS, arus gangguan busbar turun dari 22 kA menjadi 5,1 kA. Karena SG2 aktif menurunkan pickup incoming dan tunda 67N, relai tetap memutus gangguan dalam 0,40 s tanpa salah trip. Latihan: Mengapa PLTS 1,5 MWp harus diputus otomatis (atau dikurangi outputnya) saat genset 1 MVA baru mengambil alih beban nol?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen ekonomi baterai BESS (peak shaving).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2.E, Bab 8, dan Bab 15 dalam satu studi masa depan.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan PLTS tetap tersambung penuh tanpa kontrol reverse power saat genset sedang beroperasi pada beban rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Dokumentasi Laporan Studi, Setting Sheet, dan Pengendalian Revisi</h2></summary>
<p><strong>Catatan:</strong> Membahas struktur laporan resmi, format setting sheet As-Found/As-Left, log pengecualian, persetujuan PLN, dan sistem arsip berversi.</p>
  <details>
  <summary><h3>A. Struktur Standar Laporan Studi Koordinasi Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dokumen rekayasa profesional yang lolos tinjauan konsultan, pemilik pabrik, dan PLN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang daftar isi baku laporan studi koordinasi dari ringkasan eksekutif hingga lampiran setting sheet.</p>
  <h4>Poin bahasan</h4><p>1. Bagian wajib laporan: Ringkasan Eksekutif, Deskripsi Sistem & Asumsi, Data Masukan, Hasil Hubung Singkat, Rekomendasi Setting, Kurva TCC, dan Lampiran Perhitungan (Sumber: IEEE Std 242-2001).<br/>2. Pencantuman matriks kepatuhan (pass/fail) setiap pasangan gawai seri beserta catatan selektivitas parsial bila ada (Sumber: Tiza Group, 2026).<br/>3. Lembar pengesahan insinyur bersertifikat beserta nomor revisi dan tanggal berlaku dokumen (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Executive summary; compliance matrix; document control (Rev A/0/1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tulis kesimpulan langsung di halaman depan (jumlah gawai dievaluasi, jumlah lulus, daftar rekomendasi kritis), lalu rinci bukti TCC pada bab lampiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan studi pabrik menampilkan 24 pasangan gawai: 21 lulus selektivitas total, 2 selektivitas parsial (didokumentasikan batas I_s), dan 1 butuh upgrade relai karena melanggar batas PLN. Latihan: Sebutkan 3 informasi paling penting yang dicari manajer pabrik pada Ringkasan Eksekutif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format penawaran harga komersial proyek.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keluaran tertulis profesional dari simulasi Bab 17 dan studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan tumpukan 60 lembar cetak grafik TCC tanpa ringkasan masalah, asumsi, atau tabel rekomendasi tindakan.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan Setting Sheet Resmi untuk Tim Pengujian dan Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah ketik parameter saat memindahkan laporan ke relai fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tabel setting sheet yang jelas, bebas ambigu, dan mencantumkan kolom verifikasi commissioning.</p>
  <h4>Poin bahasan</h4><p>1. Kolom wajib: Tag Relai, Rasio CT/PT, Fungsi ANSI, Nilai Primer, Nilai Sekunder, Kurva/Standar, TMS/TD, Waktu Tunda, dan Status Aktif/Nonaktif (Sumber: IEC 60255-1:2022).<br/>2. Penandaan eksplisit nilai 'As-Found' (sebelum diubah) dan 'As-Left' (setelah diubah) untuk jejak audit pemeliharaan (Sumber: IEEE Std 242-2001).<br/>3. Kolom tanda tangan penguji dan saksi operasional pada setiap lembar relai (Sumber: SPLN T5.002-1:2010).</p>
  <h4>Definisi &amp; notasi</h4><p>As-Found / As-Left record; setting group table (SG1/SG2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa konsistensi 1-ke-1 antara setiap baris setting sheet dan parameter di berkas simulasi ETAP/SKM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris relai penyulang memuat: `R-F01 | CT 400/5 A | 51 | 320 A | 4,00 A | IEC SI | TMS 0,18 | — | Aktif | As-Found: 4,50 A | As-Left: 4,00 A`. Latihan: Mengapa pencatatan nilai As-Found wajib dilakukan sebelum setting baru dimasukkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format database CMMS internal pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekspor setting sheet Bab 17.E menjadi dokumen serah terima lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'TMS = 0,2' tanpa menyebutkan apakah kurvanya IEC SI, IEC VI, atau IEC EI.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan Asumsi, Pengecualian, dan Selektivitas Parsial</h3></summary>
  <p><strong>Catatan:</strong> Melindungi insinyur dan pemilik aset secara teknis melalui transparansi batas desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan kompromi koordinasi yang tidak dapat dihindari secara jujur beserta risiko operasionalnya.</p>
  <h4>Poin bahasan</h4><p>1. Kewajiban mencatat setiap asumsi data (mis. %Z standar bila nameplate tidak terbaca, MVA_sc utilitas estimasi) (Sumber: IEEE Std 242-2001).<br/>2. Format pencatatan pengecualian koordinasi: contoh memilih melindungi trafo daripada selektivitas penuh dengan sekring/ACB sekunder (Sumber: Tiza Group, 2026).<br/>3. Klasifikasi risiko operasional (Rendah/Sedang/Tinggi) dan mitigasi jangka pendek/panjang untuk setiap pengecualian (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Assumption register; exception log; residual risk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: setiap kali CTI < batas minimum atau I_s < I_k3,max, buat entri bernomor di tabel Pengecualian beserta alasan teknisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengecualian EX-01: Pasangan ACB 1.600 A dan MCCB 630 A memiliki selektivitas parsial hingga I_s = 22 kA (di bawah I_k3,max = 31 kA). Alasan: keterbatasan ukuran panel eksisting. Mitigasi: dijadwalkan penggantian MCCB saat overhaul tahun depan. Latihan: Mengapa klaim '100% selektif' padahal ada satu titik parsial berisiko tinggi bagi integritas laporan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum litigasi kontrak EPC.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kredibilitas laporan pada Bab 20.A.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan satu pasangan kurva yang bersinggungan dari lampiran laporan agar terlihat lulus semua.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Koordinasi Lintas Batas dengan Utilitas (PLN)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan persetujuan tertulis kedua belah pihak di titik sambung bersama (PCC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket dokumen teknis pengajuan setting proteksi pelanggan tegangan menengah ke unit PLN setempat.</p>
  <h4>Poin bahasan</h4><p>1. Lampiran wajib pengajuan: SLD pabrik dari PCC ke trafo utama, data hubung singkat di PCC, tabel setting incoming, dan plot TCC berdampingan dengan kurva PLN (Sumber: SPLN T5.002-1:2010).<br/>2. Prosedur konfirmasi ulang setting kubikel PLN eksisting secara berkala karena PLN dapat mengubahnya saat perbaikan jaringan (Sumber: SPLN T5.002-1:2010).<br/>3. Berita acara uji fungsi bersama (witness test) sebelum penyalaan awal/SLO diterbitkan (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>PCC witness test; koordinasi utilitas–pelanggan; dokumen SLO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: kirim paket teknis 2–4 minggu sebelum jadwal energisasi; arsipkan surat persetujuan resmi PLN bersama dokumen SLO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum penyalaan pabrik baru 20 kV, insinyur melampirkan plot TCC yang membuktikan kurva incoming pabrik (t = 0,40 s pada 6 kA) berada 0,25 s di bawah kurva penyulang PLN (0,65 s). PLN menyetujui tanpa revisi. Latihan: Sebutkan 2 akibat operasional jika pabrik mengganti setting incoming lebih lambat tanpa izin PLN.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang prosedur administratif pengurusan izin SLO (rumpun PUIL dan Standar Kelistrikan Indonesia).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12.C dengan proses serah terima akhir Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap surat persetujuan lama dari PLN tetap valid meski gardu induk PLN telah menambah trafo baru.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Arsip Digital, Pengendalian Versi, dan Ketersediaan di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan dokumen terbaru benar-benar digunakan teknisi saat terjadi gangguan tengah malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem penyimpanan terpusat untuk file proyek software, setting sheet PDF, dan backup file relai.</p>
  <h4>Poin bahasan</h4><p>1. Struktur folder baku: /01_SLD, /02_Data_Input, /03_Software_Model, /04_TCC_Report, /05_Setting_Sheets, /06_Relay_Backups (Sumber: IEEE Std 242-2001).<br/>2. Penyimpanan salinan cetak terlaminasi SLD dan ringkasan setting sheet di dalam saku pintu ruang panel MV/LV (Sumber: PUIL 2020).<br/>3. Aturan penamaan file berversi tanggal (YYYY-MM-DD_RevXX) untuk mencegah teknisi mengunggah file setting kedaluwarsa (Sumber: RelayProtect, 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>Document versioning; relay native backup file; panel pocket copy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: setiap kali selesai commissioning, unggah backup file asli dari relai fisik (read-back) ke repositori pusat dan beri status 'AS-LEFT VERIFIED'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah gangguan kabel di shift malam, teknisi menemukan file backup relai Rev 2022 di laptop, padahal setting sudah direvisi ke Rev 2026. Sistem arsip berversi mencegah pemulihan setting usang. Latihan: Sebutkan alasan mengapa file read-back asli dari relai fisik lebih penting daripada file draf di laptop insinyur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebijakan keamanan siber jaringan OT/SCADA secara rinci (lihat Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 20 dan langsung menyiapkan eksekusi lapangan di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan satu-satunya salinan proyek koordinasi tersimpan di laptop pribadi konsultan tanpa diserahkan ke pemilik pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Commissioning, Pengujian Lapangan, dan Audit Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Membahas uji injeksi sekunder, uji primer/CT, end-to-end trip test, analisis COMTRADE pasca-gangguan, jadwal PM, dan checklist pra-energisasi.</p>
  <details>
  <summary><h3>A. Uji Injeksi Sekunder (Secondary Injection Test) untuk Verifikasi Kurva</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan relai fisik benar-benar bekerja sesuai rumus dan setting sheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pengujian titik pickup, dropout, dan waktu operasi minimum 3 titik arus pada relai arus lebih.</p>
  <h4>Poin bahasan</h4><p>1. Pengujian pickup/dropout aktual (batas toleransi tipikal ±5% sesuai IEC 60255-1:2022) (Sumber: IEC 60255-1:2022).<br/>2. Uji waktu operasi pada minimal 3 titik kelipatan arus (mis. M = 2, M = 5, dan M = 10) serta verifikasi elemen 50 instan (Sumber: RelayProtect, 2026).<br/>3. Memastikan kabel injeksi test set tidak tertinggal dalam kondisi short-link atau trip terisolasi setelah uji selesai (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Secondary injection; M = 2, 5, 10; error waktu = |t_ukur − t_teori| / t_teori × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) isolasi kontak trip agar tidak memutus beban produksi; (2) ukur arus pickup dengan ramp perlahan; (3) injeksikan step M = 2, 5, 10 dan catat ms; (4) bandingkan dengan toleransi pabrikan (±5% atau ±20 ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relai IEC SI (I_p = 4,00 A sec, TMS = 0,20) diuji pada M = 5 (20,0 A sec). Nilai teoretis t = 0,856 s. Pembacaan alat uji 0,862 s (error +0,7%, lulus). Latihan: Jika waktu terukur adalah 1,42 s pada kasus yang sama, apa kemungkinan penyebab utamanya?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi pabrik perangkat test set injeksi sekunder.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi hasil setting sheet Bab 20.B secara fisik pada relai.</p>
  <h4>Kesalahan umum</h4><p>Menganggap relai baru langsung akurat dari pabrik tanpa melakukan uji injeksi sekunder minimal 3 titik.</p>
  </details>
  <details>
  <summary><h3>B. Uji Injeksi Primer (Primary Injection) dan Verifikasi Rasio/Polaritas CT</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh rantai CT hingga input relai utuh dan tidak terbalik polaritasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan verifikasi rasio CT, polaritas P1–P2/S1–S2, dan koneksi terminal bintang-netral menuju relai.</p>
  <h4>Poin bahasan</h4><p>1. Uji rasio arus primer-ke-sekunder untuk memastikan tidak ada kesalahan tap rasio CT atau sambungan longgar (Sumber: IEEE Std 242-2001).<br/>2. Uji polaritas flicker/DC-kick pada CT terutama untuk pasangan relai terarah 67/67N dan diferensial (Sumber: Blackburn & Domin, 2014).<br/>3. Uji kontinuitas tahanan loop sirkuit sekunder CT dan verifikasi pembumian tunggal (single-point earthing) (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Primary injection; P1/P2 (primer), S1/S2 (sekunder); single-point earthing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: suntik arus aman (mis. 100–200 A primer) pada fasa A/B/C secara bergantian, baca arus yang muncul di layar relai, dan pastikan fasa yang benar merespons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CT 400/5 A disuntik arus primer 200 A. Layar relai seharusnya membaca 200 A primer (2,50 A sekunder). Jika terbaca 400 A, kemungkinan besar parameter rasio CT di relai salah setel menjadi 800/5 A. Latihan: Mengapa sirkuit sekunder CT tidak boleh pernah dibuka saat arus primer mengalir?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kurva magnetisasi lutut (knee-point) CT secara rinci (lihat Buku 44).</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji sekunder Bab 21.A dengan verifikasi kabel dan CT fisik.</p>
  <h4>Kesalahan umum</h4><p>Membumikan rangkaian sekunder CT di dua titik berbeda (panel dan switchyard) yang menciptakan loop arus tanah pengganggu pembacaan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Trip Fungsional Akhir (End-to-End Trip Test) ke PMT</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan perintah trip dari relai benar-benar sanggup membuka pemutus tenaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pengujian rantai penuh dari kontak output relai, trip coil, hingga mekanisme buka mekanis PMT dan indikasi SCADA.</p>
  <h4>Poin bahasan</h4><p>1. Pengukuran waktu buka total aktual PMT (t_CB) dari kontak trip menutup hingga kontak utama PMT terbuka penuh (Sumber: IEC 60255-151:2009).<br/>2. Verifikasi seluruh rantai pengunci: trip coil 1 & 2, lockout relay 86, indikasi LED/HMI, serta alarm ke SCADA (Sumber: SPLN T5.002-1:2010).<br/>3. Pemeriksaan tegangan baterai DC (mis. 110 VDC) saat trip coil menarik arus agar tidak drop di bawah batas operasi (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Trip-circuit supervision (TCS); waktu buka PMT t_CB (ms); droop tegangan baterai DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan sistem bebas beban/aman; (2) picu trip dari perangkat lunak/relai; (3) ukur t_CB dan catat tegangan baterai minimum; (4) pastikan interlock blokir berfungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji trip menunjukkan relai mengirim sinyal pada t = 0 ms, lockout 86 menutup pada 12 ms, dan PMT terbuka penuh pada 68 ms (t_CB = 68 ms ≤ asumsi studi 80 ms → margin CTI aman). Latihan: Sebutkan risiko jika pengujian akhir hanya dilakukan hingga lampu LED relai menyala tanpa memutus PMT fisik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur uji ketahanan dielektrik Hi-Pot PMT.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pengujian commissioning sebelum energisasi penuh.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji trip fisik ke koil PMT saat pemeliharaan sehingga kabel trip putus atau koil terbakar tidak terdeteksi hingga terjadi gangguan nyata.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Pasca-Gangguan (Post-Fault Analysis) Menggunakan Rekaman COMTRADE</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan setiap insiden trip nyata untuk menguji apakah koordinasi bekerja sesuai desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca rekaman osilografi arus/tegangan dan urutan bit digital (SOE) pasca-gangguan untuk mengevaluasi selektivitas.</p>
  <h4>Poin bahasan</h4><p>1. Pemeriksaan file gelombang COMTRADE dan Sequence of Events (SOE) untuk memastikan waktu trip aktual dibandingkan prediksi kurva TCC (Sumber: RelayProtect, 2026).<br/>2. Pengukuran durasi pemadaman busur, arus puncak asimetris, dan ada tidaknya gejala saturasi CT selama gangguan nyata (Sumber: Blackburn & Domin, 2014).<br/>3. Perbaikan setting atau penambahan filter bila ditemukan margin CTI aktual menyempit atau terjadi simpatik trip (Sumber: IEEE Std 242-2001).</p>
  <h4>Definisi &amp; notasi</h4><p>SOE (Sequence of Events); COMTRADE (rekaman osilografi); clearing time aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) unduh rekaman dari relai ter-trip dan relai hulu terdekat; (2) ukur selisih waktu pickup dan trip; (3) bandingkan dengan target CTI dalam laporan koordinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gangguan kabel 20 kV tercatat 4,1 kA di COMTRADE. Relai penyulang pickup t = 0 ms, trip t = 180 ms, PMT membuka t = 245 ms. Relai incoming pickup t = 0 ms dan reset t = 250 ms tanpa trip. Koordinasi terkonfirmasi lulus di dunia nyata. Latihan: Jika relai incoming sempat trip di 260 ms pada kasus ini, komponen waktu mana yang perlu diperbaiki?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail struktur format ASCII/BIN file COMTRADE IEEE C37.111 (lihat Buku 46).</p>
  <h4>Keterkaitan</h4><p>Memberikan umpan balik nyata bagi siklus perbaikan berkelanjutan koordinasi.</p>
  <h4>Kesalahan umum</h4><p>Mereset relai dan langsung menghidupkan kembali PMT pasca-trip tanpa mengunduh serta meninjau rekaman gangguan terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Audit Pemeliharaan Berkala dan Inspeksi Kepatuhan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar sistem koordinasi tetap tajam sepanjang umur operasi instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun siklus pengujian berkala (tahunan, 3 tahunan, 5 tahunan) untuk relai, PMT, baterai DC, dan studi TCC.</p>
  <h4>Poin bahasan</h4><p>1. Inspeksi visual & cek baterai DC/TCS (tahunan/bulanan) karena kegagalan baterai adalah penyebab utama relai gagal memutus (Sumber: IEEE Std 242-2001).<br/>2. Uji injeksi sekunder dan uji mekanis PMT berkala (tiap 2–3 tahun untuk elektromekanis, 3–5 tahun untuk numerik ber-self-supervision) (Sumber: IEC 60255-1:2022).<br/>3. Audit menyeluruh studi koordinasi dan pembaruan label arc-flash wajib setiap 5 tahun (Sumber: IEEE Std 1584-2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Self-supervision watchdog; jadwal PM (Preventive Maintenance); audit 5 tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: buat kalender PM terintegrasi yang memantau tanggal kalibrasi relai terakhir, status tes baterai DC, dan tanggal kedaluwarsa studi arc-flash.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik membagi PM menjadi tiga lapis: (a) cek mingguan lampu sehat relai & tegangan DC; (b) uji injeksi & trip tiap 3 tahun saat shutdown; (c) audit ulang TCC & arc-flash tiap 5 tahun. Latihan: Mengapa relai elektromekanis memerlukan interval pengujian lebih rapat dibandingkan relai numerik?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen stok suku cadang mekanis PMT.</p>
  <h4>Keterkaitan</h4><p>Menjamin keberlanjutan keandalan dari Bab 1 hingga Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem proteksi yang tidak pernah bekerja selama 10 tahun pasti masih dalam kondisi sehat tanpa uji fungsi berkala.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Final (Pre-Energization Checklist) Koordinasi Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan gerbang verifikasi terakhir sebelum sakelar daya utama dihidupkan kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan checklist 10 butir terukur untuk memastikan tidak ada test-link tertinggal, rasio salah, atau proteksi terblokir.</p>
  <h4>Poin bahasan</h4><p>1. Verifikasi seluruh blok uji (test block/plug) dikembalikan ke posisi normal dan semua tautan uji dilepas (Sumber: IEEE Std 242-2001).<br/>2. Verifikasi aktifnya setting group tepat (SG1 normal), baterai DC penuh, status TCS sehat, dan tidak ada flag alarm aktif di relai (Sumber: IEC 60255-1:2022).<br/>3. Penandatanganan serah terima resmi antara tim penguji, penanggung jawab teknis K3, dan operator gardu (Sumber: PUIL 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-energization sign-off; test plug; status healthy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: jalankan pembacaan item satu per satu secara lisan-tertulis (challenge-response) sebelum menutup PMT utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan pra-energisasi menemukan satu sakelar pemeliharaan ERMS masih ON pada panel LVMDP dan satu kabel trip di blok uji masih terangkat. Keduanya diperbaiki sebelum energisasi sehingga sistem masuk layanan dengan aman. Latihan: Susun 3 item paling kritis dalam daftar periksa pra-energisasi panel MV 20 kV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen izin kerja tegangan tinggi (PTW) sesuai SOP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 21 bab Blueprint Buku 45 dengan disiplin operasi aman.</p>
  <h4>Kesalahan umum</h4><p>Menutup PMT utama secara terburu-buru setelah pengujian selesai tanpa memeriksa kembali posisi test plug dan status alarm relai.</p>
  </details>
</details>
