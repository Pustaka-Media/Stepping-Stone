<h1>Blueprint Buku 23: Sistem Komunikasi Serat Optik: Multiplexing dan Protokol</h1>

<ul>
<li><strong>Bidang</strong>: 03. FISIKA</li>
<li><strong>Cabang</strong>: 03. Fisika Atom, Molekul, dan Optik</li>
<li><strong>Rumpun</strong>: Fotonika dan Serat Optik</li>
<li><strong>Nomor urut</strong>: 125 (BP23)</li>
<li><strong>Judul</strong>: <em>Sistem Komunikasi Serat Optik: Multiplexing dan Protokol</em></li>
<li><strong>Bahasa</strong>: Bahasa Indonesia baku (istilah teknis asli dipertahankan bila lazim)</li>
<li><strong>Struktur</strong>: 20 bab, 102 subbab, setiap subbab memuat 8 label Brief berurutan (Tujuan, Poin bahasan, Definisi &amp; notasi, Rumus &amp; prosedur, Contoh &amp; latihan, Batas Cakupan, Keterkaitan, Kesalahan umum).</li>
<li><strong>Target pembaca</strong>: Mahasiswa fisika/teknik telekomunikasi tingkat akhir, pascasarjana, perancang jaringan optik, dan insinyur transmisi.</li>
<li><strong>Prasyarat</strong>: Gelombang elektromagnetik, dasar serat optik (Buku 19–20), komponen fotonik (Buku 21–22), serta pengantar teori sinyal digital.</li>
</ul>

<h2>Catatan Ruang Lingkup</h2>
<p>Blueprint ini merancang buku teks komprehensif sistem komunikasi serat optik dari lapisan fisik hingga lapisan transpor dan protokol jaringan: evolusi generasi transmisi, TDM/SDH/OTN, format modulasi NRZ/RZ/PAM4/DPSK/QAM, CWDM/DWDM/Flex-Grid, penguatan EDFA dan Raman, kompensasi dispersi kromatik dan PMD, efek non-linier WDM, koreksi kesalahan FEC, transmisi koheren dan DSP, kabel bawah laut transoseanik, ROADM CDC-G, protokol Ethernet/OTN/proteksi/SDN, Space-Division Multiplexing (MCF/FMF/HCF), jaringan akses FTTH/PON, pusat data dan IEEE 802.3, FSO/RoF, pengukuran OTDR/OSA/BERT, studi kasus penuh, serta tren multi-band, QKD, dan digital twin.</p>

<h2>Daftar Pustaka Primer</h2>
<ul>
<li><strong>[S-1]</strong> Agrawal, G. P. (2012). <em>Fiber-Optic Communication Systems</em> (4th ed.). John Wiley &amp; Sons. DOI: 10.1002/9780470918524. ISBN: 9780470505113.</li>
<li><strong>[S-2]</strong> Kaminow, I., Li, T., &amp; Willner, A. E. (Eds.). (2013). <em>Optical Fiber Telecommunications VI (Volume A: Components and Subsystems)</em>. Academic Press / Elsevier. ISBN: 9780123969583.</li>
<li><strong>[S-3]</strong> Kaminow, I., Li, T., &amp; Willner, A. E. (Eds.). (2010). <em>Optical Fiber Telecommunications VB: Systems and Networks</em>. Elsevier Science.</li>
<li><strong>[S-4]</strong> Kaminow, I. P., &amp; Li, T. (Eds.). (2002). <em>Optical Fiber Telecommunications IVB: Systems and Impairments</em>. Academic Press / Elsevier Science.</li>
<li><strong>[S-5]</strong> Chrostowski, L., &amp; Hochberg, M. (2015). <em>Silicon Photonics Design: From Devices to Systems</em>. Cambridge University Press. DOI: 10.1017/CBO9781316084168.</li>
</ul>

<h2>Daftar Bab Buku 23</h2>

<details>
<summary><h2>Bab 1: Evolusi dan Arsitektur Sistem Komunikasi Serat Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sejarah generasi sistem komunikasi cahaya, blok fungsional pemancar–kanal–penerima, serta metrik kinerja utama tautan optik jarak pendek hingga lintas benua.</p>
  <details>
  <summary><h3>A. Generasi sistem gelombang cahaya dari 850 nm hingga transmisi koheren WDM</h3></summary>
  <p><strong>Catatan:</strong> Perkembangan kapasitas dan produk laju bit-jarak (B·L) lintas enam generasi teknologi serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pendorong fisis peralihan jendela panjang gelombang 850 nm, 1.310 nm, dan 1.550 nm.</p>
  <h4>Poin bahasan</h4><p>Transmisi multimode 850 nm (45 Mbps, awal 1980-an), single-mode 1.310 nm (1984), penguat EDFA dan WDM di 1.550 nm, hingga DSP koheren [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>B·L (Gbps·km); λ_0 ≈ 1.310 nm; λ_min ≈ 1.550 nm; η_S (bit/s/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas = N_ch × R_b; produk B·L = R_b × L_span. Prosedur: 1. Identifikasi jendela redaman minimum serat. 2. Bandingkan batas dispersi terhadap redaman. 3. Hitung faktor pengali kapasitas WDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Tautan 1.310 nm berkecepatan 560 Mbps dengan jarak repeater 40 km menghasilkan B·L = 22,4 Gbps·km, sedangkan sistem DWDM modern 100 kanal × 100 Gbps sepanjang 1.000 km mencapai 10⁷ Gbps·km. Latihan: hitung B·L tautan 400G pada jarak 80 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam riwayat regulasi telekomunikasi internasional atau aspek ekonomi bisnis operator.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks makro yang menghubungkan fisika serat Buku 19–20 dengan desain sistem Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peralihan dari 1.310 nm ke 1.550 nm semata-mata karena laser lebih murah, padahal pemicunya adalah redaman minimum silika dan hadirnya EDFA.</p>
  </details>
  <details>
  <summary><h3>B. Diagram blok tautan titik-ke-titik: pemancar, kanal, penguat, dan penerima</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan fungsi setiap subsistem dari antarmuka sinyal elektrik hingga pemulihan bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun arsitektur tautan optik titik-ke-titik beserta antarmuka konversi E/O dan O/E.</p>
  <h4>Poin bahasan</h4><p>Subsistem TX (laser + modulator + driver), kanal serat (SMF + konektor + splice), penguat in-line (EDFA/Raman), serta RX (fotodioda + TIA + pemulih data) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_TX (dBm); S_RX (dBm); L_span (km); N_span (jumlah bentang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_total = N_span × L_span. Prosedur: 1. Tentukan jenis serat dan panjang total. 2. Hitung rugi tiap bentang. 3. Tempatkan penguat in-line sebelum daya turun di bawah ambang SNR.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tautan 480 km dengan jarak antar-penguat L_span = 80 km, diperlukan N_span = 6 bentang dan 5 penguat in-line di antara penguat booster TX dan pre-amp RX. Latihan: gambarkan blok tautan bawah laut dengan N_span = 12.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendesain skema fisik internal sirkuit modulator silikon; merujuk ke Buku 21–22.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka acuan seluruh bab berikutnya mulai dari anggaran daya hingga protokol jaringan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi konektor dan cadangan perbaikan kabel (repair margin) saat memetakan diagram blok sistem.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran daya (power budget) dan anggaran waktu naik (rise-time budget)</h3></summary>
  <p><strong>Catatan:</strong> Dua verifikasi utama untuk memastikan tautan memenuhi target BER tanpa distorsi antarsimbol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin daya tautan dan mengevaluasi kecukupan waktu naik sistem terhadap laju bit.</p>
  <h4>Poin bahasan</h4><p>Anggaran daya memastikan P_RX melampaui sensitivitas S_RX; anggaran waktu naik membatasi t_sys ≤ 0,7/B untuk format NRZ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>M_p = P_TX − S_RX − L_tot − P_pen; t_sys = √(t_TX² + t_fib² + t_RX²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: t_fib = |D|·Δλ·L. Prosedur: 1. Jumlahkan seluruh rugi serat, splice, dan konektor. 2. Periksa margin daya M_p ≥ 3 dB. 3. Hitung t_sys dan bandingkan dengan 0,7/B.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P_TX = +3 dBm, S_RX = −22 dBm, α = 0,25 dB/km sepanjang 80 km (20 dB), rugi konektor 1,5 dB, dan penalti 1 dB, diperoleh M_p = 3 − (−22) − 20 − 1,5 − 1 = 2,5 dB. Latihan: hitung ulang jika jarak diperpendek ke 60 km.</p>
  <h4>Batas Cakupan</h4><p>Anggaran waktu naik sederhana hanya berlaku akurat untuk tautan modulasi intensitas langsung (IM-DD) NRZ.</p>
  <h4>Keterkaitan</h4><p>Menerapkan parameter atenuasi dan dispersi dari Buku 20 ke desain rekayasa sistem.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan waktu naik komponen secara aljabar linier alih-alih penjumlahan kuadratur (RMS).</p>
  </details>
  <details>
  <summary><h3>D. Indikator kinerja tautan: Q-factor, BER, dan OSNR</h3></summary>
  <p><strong>Catatan:</strong> Hubungan matematis antara rasio sinyal-terhadap-derau optik dan probabilitas kesalahan bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi nilai Q-factor ke BER teoritis untuk distribusi derau Gaussian.</p>
  <h4>Poin bahasan</h4><p>Pada derau Gaussian seimbang, Q = (I₁ − I₀)/(σ₁ + σ₀) dan BER = ½·erfc(Q/√2); nilai Q = 6 setara dengan BER ≈ 10⁻⁹ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q; BER; OSNR (dB pada pita referensi 0,1 nm ≈ 12,5 GHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: BER ≈ exp(−Q²/2) / (Q√(2π)). Prosedur: 1. Ukur arus/tegangan sinyal dan simpangan baku pada logika 1 dan 0. 2. Hitung Q. 3. Tentukan kebutuhan pre-FEC BER (mis. 10⁻³ atau 10⁻²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q = 7,03, nilai BER turun menjadi sekitar 10⁻¹², sedangkan sistem dengan FEC modern dapat beroperasi pada Q ≈ 3,1 (BER ≈ 10⁻³) sebelum koreksi. Latihan: hitung BER hampiran pada Q = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup distribusi derau non-Gaussian akibat efek non-linier serat yang kuat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengukuran kualitas sinyal untuk bab penguatan optik dan FEC.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lebar pita referensi OSNR 0,1 nm pada 1.550 nm (~12,5 GHz) dengan pita kanal 50 GHz.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi spektral dan kapasitas Shannon pada kanal serat optik</h3></summary>
  <p><strong>Catatan:</strong> Batas teoretis jumlah bit per detik per hertz yang dapat dikirim melalui kanal bising.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas Shannon linier kanal optik pada nilai SNR tertentu.</p>
  <h4>Poin bahasan</h4><p>Rumus kapasitas Shannon C = B·log₂(1 + SNR) membatasi efisiensi spektral η_S; efek non-linier serat menciptakan batas puncak non-linier (NLI) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>C (bps); B (Hz); SNR (linier); η_S = C/B (bit/s/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_S = log₂(1 + SNR). Prosedur: 1. Konversi OSNR dB ke SNR pada lebar pita sinyal. 2. Hitung log₂(1+SNR). 3. Kalikan faktor 2 apabila memakai kedua polarisasi optik (DP).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada SNR linier = 15 (≈ 11,8 dB), batas efisiensi spektral satu polarisasi adalah log₂(16) = 4 bit/s/Hz; dengan dual-polarization menjadi 8 bit/s/Hz. Latihan: hitung kapasitas kanal 50 GHz pada SNR = 31.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penurunan kapasitas akibat interferensi non-linier Kerr pada daya luncur sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori informasi klasik dengan desain format modulasi tingkat tinggi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai OSNR dalam satuan dB langsung ke dalam fungsi log₂ tanpa mengonversinya ke rasio linier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Time-Division Multiplexing (TDM) dan Hierarki Transmisi Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik penggabungan sinyal digital domain waktu (ETDM dan OTDM), standar SDH/SONET, serta evolusi menuju Optical Transport Network (OTN).</p>
  <details>
  <summary><h3>A. Prinsip Time-Division Multiplexing (TDM) elektrik dan sinkronisasi frame</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan N aliran bit kecepatan rendah menjadi satu aliran kecepatan tinggi berdasarkan slot waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju bit agregat, lebar pulsa bit, dan kebutuhan presisi jam (clock).</p>
  <h4>Poin bahasan</h4><p>Interleaving tingkat bit atau byte membutuhkan penguncian fasa jam dan deteksi pola pembatas frame agar demultiplekser di penerima tidak salah memotong data [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_tot = N·R_ch; T_b = 1/R_tot; jitter (UI = Unit Interval).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: T_b = 1/R_tot. Prosedur: 1. Hitung laju bit total termasuk overhead frame. 2. Tentukan periode bit T_b. 3. Evaluasi batas toleransi jitter dalam fraksi UI.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan 4 aliran 2,5 Gbps tanpa overhead menghasilkan 10 Gbps dengan T_b = 100 ps; bila ditambah overhead 7% FEC menjadi 10,7 Gbps (T_b ≈ 93,5 ps). Latihan: hitung T_b untuk laju 112 Gbps.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas protokol perutean lapisan IP di atas frame TDM.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sebelum membandingkan TDM elektrik terhadap OTDM dan WDM.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tambahan bit overhead sinkronisasi dan FEC saat menghitung laju baris fisik.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki SDH/SONET: struktur frame STM-N dan OC-N</h3></summary>
  <p><strong>Catatan:</strong> Standar klasik pengangkutan sinkron dengan waktu frame tetap 125 μs dan kemampuan pemulihan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas total dan payload frame STM-1/OC-3 serta kelipatan STM-64/OC-192.</p>
  <h4>Poin bahasan</h4><p>Frame dasar SONET STS-1 (51,84 Mbps) dan SDH STM-1 (155,52 Mbps) tersusun dalam matriks 9 baris × 270 kolom byte yang diulang setiap 125 μs [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_frame = 125 μs (8.000 frame/s); STM-1 = 155,52 Mbps; STM-16 ≈ 2,488 Gbps.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_STM-1 = 9 × 270 × 8 × 8.000 = 155,52 Mbps. Prosedur: 1. Tentukan tingkat hierarki N. 2. Kalikan N dengan laju dasar STM-1. 3. Pisahkan porsi SOH/POH dari payload bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk STM-64 (OC-192), laju baris adalah 64 × 155,52 Mbps = 9,95328 Gbps (~10 Gbps). Latihan: hitung laju bit bersih frame STM-16.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan historis PDH E1/T1 secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan menuju pengganti modernnya, yaitu standar OTN pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas SDH hanya dari ukuran matriks 270 byte tanpa mengalikan 9 baris dan frekuensi 8.000 frame/s.</p>
  </details>
  <details>
  <summary><h3>C. Optical Transport Network (OTN, ITU-T G.709): wadah OPU, ODU, dan OTU</h3></summary>
  <p><strong>Catatan:</strong> Pembungkus optik digital modern yang transparan terhadap Ethernet, SDH, dan Fibre Channel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi overhead OPU, ODU, dan OTU serta menghitung laju baris OTU4.</p>
  <h4>Poin bahasan</h4><p>OTN (G.709) menyusun struktur 4 baris × 4.080 kolom dengan tambahan kolom FEC Reed-Solomon (255,239) sebesar 7% overhead [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>OTU1 ≈ 2,67 Gbps; OTU2 ≈ 10,71 Gbps; OTU4 ≈ 111,81 Gbps.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_OTUk = (255/239) × R_ODUk. Prosedur: 1. Pilih tingkat wadah klien (mis. 100GbE). 2. Tambahkan overhead OPU/ODU/OTU. 3. Terapkan rasio FEC RS(255,239).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100GbE dengan laju klien ~103,125 Gbps, pembungkusan penuh menjadi OTU4 menghasilkan laju baris sekitar 111,81 Gbps. Latihan: hitung rasio overhead total dari 100 Gbps ke 111,81 Gbps.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci varian FlexO/OTUCn untuk laju di atas 400G; dirujuk ke Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung evolusi TDM ke lapisan transportasi WDM di seluruh jaringan metro dan tulang punggung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap overhead 7% OTN sebagai pemborosan tanpa menyadari penghematan penguat berkat coding gain FEC.</p>
  </details>
  <details>
  <summary><h3>D. Optical Time-Division Multiplexing (OTDM) kecepatan ultra-tinggi</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan pulsa optik pikodetik langsung di domain cahaya di luar batas elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pulsa maksimum dan pengaruh dispersi kromatik pada tautan OTDM.</p>
  <h4>Poin bahasan</h4><p>OTDM menggunakan sumber laser mode-locked dengan pulsa ~1–2 ps dan penundaan optik presisi untuk mencapai laju agregat di atas 160 Gbps–1,28 Tbps per kanal tunggal [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_pulsa (ps); Δν·τ_pulsa ≥ 0,315 (pulsa sech²); duty cycle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δλ ≈ (λ²/c)·Δν. Prosedur: 1. Tentukan periode bit T_b = 1/R_tot. 2. Pastikan τ_pulsa jauh lebih kecil dari T_b (mis. 20–30%). 3. Hitung lebar spektral pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju 160 Gbps (T_b = 6,25 ps), pulsa soliton sech² selebar 1,5 ps di 1.550 nm memiliki lebar spektral Δλ ≈ 1,68 nm sehingga sangat peka terhadap dispersi orde kedua dan ketiga. Latihan: hitung T_b untuk 640 Gbps.</p>
  <h4>Batas Cakupan</h4><p>OTDM jarang dipakai secara komersial dibanding WDM/koheren karena kerumitan demultiplekser non-linier.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan fisis dominasi WDM pada Bab 4 dan koheren pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran pulsa akibat dispersi kromatik orde ketiga (S) pada pulsa sub-pikodetik.</p>
  </details>
  <details>
  <summary><h3>E. Jitter, wander, dan sinkronisasi waktu pada jaringan optik berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Gangguan fasa frekuensi tinggi (jitter) dan rendah (wander) serta peran PLL/CDR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jitter acak (RJ) dan deterministik (DJ) dalam perhitungan anggaran jitter total.</p>
  <h4>Poin bahasan</h4><p>Pada penerima optik, Clock and Data Recovery (CDR) mengunci fasa sinyal; jitter total TJ dihitung untuk target BER tertentu (mis. TJ = DJ + 14·RJ pada BER 10⁻¹²) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>TJ = DJ + 2α·RJ_rms; untuk BER 10⁻¹², Q ≈ 7,03 → 2Q ≈ 14,07.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: TJ(10⁻¹²) = DJ + 14,07·RJ_rms. Prosedur: 1. Ukur komponen DJ puncak-ke-puncak. 2. Ukur RJ RMS. 3. Jumlahkan untuk membandingkan terhadap batas toleransi CDR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika DJ = 0,20 UI dan RJ_rms = 0,015 UI, maka TJ pada BER 10⁻¹² adalah 0,20 + 14,07(0,015) ≈ 0,41 UI. Latihan: tentukan batas RJ_rms maksimum agar TJ tidak melampaui 0,50 UI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi fase tingkat jaringan penuh seperti Precision Time Protocol (PTP/IEEE 1588).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi integritas domain waktu sebelum memasuki format modulasi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai RJ sebagai puncak-ke-puncak tetap tanpa memperhitungkan ekor distribusi Gaussian pada BER rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Format Modulasi Optik Intensitas dan Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan format modulasi sinyal optik dari NRZ/RZ klasik, PAM4 untuk pusat data, hingga modulasi fasa diferensial dan kuadratur (DPSK, QPSK, QAM).</p>
  <details>
  <summary><h3>A. On-Off Keying: perbandingan NRZ dan RZ pada tautan jarak menengah</h3></summary>
  <p><strong>Catatan:</strong> Trade-off lebar pita spektral, ketahanan dispersi, dan toleransi efek non-linier antara NRZ dan RZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan NRZ yang hemat spektrum versus RZ yang lebih tahan terhadap efek non-linier.</p>
  <h4>Poin bahasan</h4><p>NRZ (Non-Return-to-Zero) mengisi penuh periode bit T_b dengan lebar pita utama B, sedangkan RZ memiliki duty cycle 33% atau 50% sehingga lebih kuat terhadap ISI non-linier [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>B_NRZ ≈ R_b; B_RZ(50%) ≈ 2·R_b; ER = P₁/P₀ (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ER[dB] = 10·log₁₀(P₁/P₀). Prosedur: 1. Bandingkan lebar pita spektral terhadap spasi kanal WDM. 2. Evaluasi penalti extinction ratio P_ER. 3. Pilih format berdasarkan dominasi dispersi vs non-linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio padam ER = 10 dB menghasilkan penalti daya sekitar 0,87 dB dibanding ER ideal tak terhingga, sedangkan ER = 6 dB memperburuk penalti menjadi lebih dari 2 dB. Latihan: hitung ER dalam dB bila P₁ = 4 mW dan P₀ = 0,5 mW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkodean saluran DC-balanced seperti 8b/10b secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan menuju modulasi multi-level PAM4 pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira format RZ selalu lebih unggul dari NRZ padahal lebar pita gandanya memperparah dispersi kromatik.</p>
  </details>
  <details>
  <summary><h3>B. Pulse Amplitude Modulation 4-level (PAM4) dan penalti SNR</h3></summary>
  <p><strong>Catatan:</strong> Mengirim 2 bit per simbol untuk menggandakan laju data pada lebar pita komponen yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti sensitivitas PAM4 dibanding NRZ pada daya rata-rata optik yang sama.</p>
  <h4>Poin bahasan</h4><p>PAM4 memiliki empat tingkat amplitudo (0, 1, 2, 3) yang mempersempit bukaan mata vertikal menjadi 1/3 sehingga menuntut SNR lebih tinggi [S-2][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>R_b = 2·R_s; penalti daya optik ≈ 10·log₁₀(3) ≈ 4,77 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔSNR_PAM4 ≈ 20·log₁₀(3) ≈ 9,54 dB (domain elektrik). Prosedur: 1. Bandingkan jumlah tingkat simbol M = 4 terhadap M = 2. 2. Hitung jarak antar-tingkat ΔI = (I_max − I_min)/3. 3. Terapkan koreksi FEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai 100 Gbps, PAM4 cukup memakai kecepatan simbol 50 GBaud (setengah dari NRZ 100 GBaud), tetapi menderita penalti sekitar 4,8 dB optik yang wajib dikompensasi FEC KP4. Latihan: berapa baud yang dibutuhkan PAM4 untuk 200 Gbps?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kesetaraan FFE/DFE di dalam DSP transceiver.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan transceiver pusat data 400G/800G yang diulas pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan penalti domain optik 4,8 dB (10·log₁₀ 3) dengan penalti domain elektrik 9,5 dB (20·log₁₀ 3).</p>
  </details>
  <details>
  <summary><h3>C. Modulasi fasa biner dan kuadratur: DPSK, DQPSK, dan DP-QPSK</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan fasa dan polarisasi cahaya untuk meningkatkan efisiensi spektral serta sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan sensitivitas 3 dB penerima seimbang DPSK dan 4 bit/simbol pada DP-QPSK.</p>
  <h4>Poin bahasan</h4><p>DPSK mengkodekan bit dalam beda fasa 0 dan π antar-simbol berurutan; DP-QPSK mengirim 2 polarisasi × 2 bit/simbol = 4 bit/simbol [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Δφ ∈ {0, π} (DPSK); Δφ ∈ {π/4, 3π/4, 5π/4, 7π/4} (QPSK); M = 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_b = N_pol · R_s · log₂(M). Prosedur: 1. Tentukan jumlah status polarisasi N_pol (1 atau 2). 2. Tentukan orde konstelasi M. 3. Hitung laju simbol R_s yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sinyal 100 Gbps menggunakan DP-QPSK (N_pol = 2, log₂(4) = 2), laju simbol yang dibutuhkan hanya R_s = 100 / 4 = 25 GBaud (di luar overhead FEC). Latihan: hitung R_s untuk 200 Gbps menggunakan DP-16QAM.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain optik hibrid 90° silikon fotonik; merujuk ke Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat utama sistem transmisi koheren jarak jauh pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan noise fasa laser yang sangat merusak konstelasi fasa dibandingkan sistem IM-DD murni.</p>
  </details>
  <details>
  <summary><h3>D. Modulasi QAM orde tinggi (16QAM, 64QAM) dan konstelasi probabilistik</h3></summary>
  <p><strong>Catatan:</strong> Mendorong efisiensi spektral melampaui 6 bit/s/Hz dengan tradeoff jarak jangkau OSNR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan OSNR teoretis antara QPSK, 16QAM, dan 64QAM.</p>
  <h4>Poin bahasan</h4><p>Semakin rapat titik konstelasi QAM, semakin tinggi kebutuhan OSNR per bit; Probabilistic Constellation Shaping (PCS) mendekatkan distribusi amplitudo ke Gaussian optimal [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>DP-16QAM = 8 bit/simbol; DP-64QAM = 12 bit/simbol; H(X) entropi sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: R_b = N_pol · R_s · H(X). Prosedur: 1. Tentukan jangkauan transmisi dan OSNR yang tersedia. 2. Pilih orde QAM atau entropi PCS. 3. Evaluasi jarak Euclidean minimum antar-simbol.</p>
  <h4>Contoh &amp; latihan</h4><p>Beralih dari DP-QPSK ke DP-16QAM menggandakan kapasitas per simbol tetapi membutuhkan kenaikan OSNR sekitar 6–7 dB pada BER yang sama, sehingga memendekkan jangkauan transmisi. Latihan: hitung laju bit kotor pada 64 GBaud DP-16QAM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat keras distribution matcher (CCDM) secara detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Shannon Bab 1 dengan transmisi koheren mutakhir Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan 64QAM pada tautan bawah laut panjang di mana OSNR tidak pernah mencukupi ambang deteksi.</p>
  </details>
  <details>
  <summary><h3>E. Pengkodean Gray dan dampak kesalahan simbol ke kesalahan bit</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan bit ke titik konstelasi agar kesalahan simbol tetangga hanya mengubah satu bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor pengurangan BER dari pemetaan biner alami ke kode Gray pada 16QAM.</p>
  <h4>Poin bahasan</h4><p>Kode Gray memastikan jarak Hamming antara dua simbol tetangga terdekat selalu bernilai 1 bit, sehingga BER ≈ SER / log₂(M) pada SNR tinggi [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>BER ≈ SER / log₂(M); jarak Hamming d_H = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Untuk M = 16 (4 bit/simbol), BER ≈ SER / 4. Prosedur: 1. Buat peta konstelasi 1D (PAM4: 00, 01, 11, 10). 2. Lakukan perkalian Kartesius I dan Q untuk 16QAM. 3. Periksa d_H seluruh pasangan tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kesalahan simbol SER = 4×10⁻³ pada 16QAM dengan pemetaan Gray, maka BER turun menjadi sekitar 1×10⁻³; pada pemetaan biner biasa BER bisa dua kali lebih buruk. Latihan: tuliskan urutan 3-bit kode Gray untuk PAM8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode trellis-coded modulation (TCM) non-biner.</p>
  <h4>Keterkaitan</h4><p>Melengkapi lapisan modulasi fisik sebelum masuk ke multiplexing panjang gelombang Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pemetaan biner berurutan (00, 01, 10, 11) pada PAM4 sehingga transisi tengah mengubah dua bit sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Wavelength-Division Multiplexing (WDM): CWDM dan DWDM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip pengiriman banyak panjang gelombang sekaligus dalam satu serat optik tunggal, standar grid ITU-T G.694.1/G.694.2, serta komponen multiplexer dan demultiplexer.</p>
  <details>
  <summary><h3>A. Standar pita optik O, E, S, C, dan L serta grid ITU-T G.694</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan rentang panjang gelombang komunikasi serat optik dan spasi kanal standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi spasi kanal frekuensi Δf ke spasi panjang gelombang Δλ pada pita C dan O.</p>
  <h4>Poin bahasan</h4><p>ITU-T G.694.2 menetapkan CWDM (spasi 20 nm, 1.271–1.611 nm); ITU-T G.694.1 menetapkan DWDM (spasi 100, 50, 25, dan 12,5 GHz) di pita C (1.530–1.565 nm) dan L [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Δλ ≈ (λ²/c)·Δf; pita C: 1.530–1.565 nm (≈ 4,4 THz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: N_ch = BW_total / Δf. Prosedur: 1. Tentukan lebar pita total (mis. 4,4 THz untuk pita C). 2. Pilih grid ITU-T (50 atau 100 GHz). 3. Hitung jumlah kanal maksimum dan Δλ terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1.550 nm, spasi DWDM 50 GHz setara dengan Δλ ≈ 0,40 nm, sehingga pita C (~35 nm) dapat menampung hingga ~88 kanal (umumnya 80–96 kanal di pita C diperluas). Latihan: hitung Δλ untuk 100 GHz di 1.550 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi Super-C dan Super-L secara komersial mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep kapasitas per serat menuju sistem amplifikasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap spasi Δλ tetap konstan lintas pita O hingga L untuk spasi frekuensi Δf yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Arrayed Waveguide Grating (AWG) dan Thin-Film Filter (TFF)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip interferensi multijalur pada AWG dan refleksi interferensi lapis tipis pada TFF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik rugi sisipan, isolasi crosstalk, dan biaya AWG vs TFF.</p>
  <h4>Poin bahasan</h4><p>AWG memakai beda panjang lintasan konstan ΔL antar-waveguide untuk memfokuskan tiap λ ke port berbeda; TFF cocok untuk jumlah kanal rendah hingga menengah [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>m·λ = n_eff·ΔL; IL_AWG ≈ 3–5 dB; XT_adj ≈ −25 s.d. −35 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔL = m·λ_0 / n_eff. Prosedur: 1. Tentukan jumlah kanal N. 2. Pilih orde difraksi m agar FSR melampaui rentang kanal. 3. Bandingkan kurva passband flat-top vs Gaussian.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila orde difraksi m = 40, λ_0 = 1.550 nm, dan indeks efektif silika n_eff = 1,45, maka selisih panjang lintasan AWG adalah ΔL ≈ 42,8 μm. Latihan: hitung jumlah kanal maksimum jika FSR = 32 nm dan spasi = 0,8 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses deposisi vakum lapisan TFF di tingkat manufaktur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur perangkat pasif jaringan WDM sebelum memasuki ROADM pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran pita lewat (passband narrowing) ketika sinyal melintasi puluhan AWG secara berurutan.</p>
  </details>
  <details>
  <summary><h3>C. Interleaver optik dan filter Mach–Zehnder kaskade</h3></summary>
  <p><strong>Catatan:</strong> Teknik memisahkan kanal ganjil dan genap dari satu pita DWDM padat menjadi dua pita lebih longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang selisih lengan MZI yang menghasilkan spasi periodik 50 GHz atau 100 GHz.</p>
  <h4>Poin bahasan</h4><p>Interleaver mengarahkan kanal genap ke satu keluaran dan ganjil ke keluaran lain sehingga memungkinkan pemakaian MUX 100 GHz murah pada sistem 50 GHz [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>FSR = c / (n_g·ΔL); Δf_kanal = FSR / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔL = c / (n_g · FSR). Prosedur: 1. Tetapkan spasi kanal masuk (mis. 50 GHz → FSR = 100 GHz). 2. Substitusi n_g media (mis. 1,468 pada serat SMF). 3. Hitung ΔL.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memisahkan kanal 50 GHz (FSR = 100 GHz) menggunakan MZI serat (n_g = 1,468), dibutuhkan selisih panjang lintasan ΔL = 3×10⁸ / (1,468 × 10¹¹) ≈ 2,04 mm. Latihan: hitung ΔL untuk kanal 25 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain interleaver berbasis birefringent crystal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori MZI Buku 21–22 dengan peralatan telekomunikasi jaringan.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai FSR dengan spasi kanal Δf sehingga selisih lengan meleset dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Crosstalk antar-kanal dan koheren (intraband) pada sistem DWDM</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan dampak kebocoran dari panjang gelombang berbeda vs panjang gelombang yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi penalti daya yang lebih berat dari intraband crosstalk dibanding interband crosstalk.</p>
  <h4>Poin bahasan</h4><p>Interband crosstalk (λ berbeda) menyumbang daya inkoheren; intraband crosstalk (λ sama dari kebocoran jalur switch) berinterferensi dengan sinyal dan memicu penalti besar [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>XT_inter vs XT_intra (dB); penalti P_XT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_XT,intra ≈ −10·log₁₀(1 − 2√ε) (kasus terburuk fasa terbalik). Prosedur: 1. Pisahkan komponen kebocoran beda-λ dan sama-λ. 2. Terapkan ambang lebih ketat (mis. −35 dB) untuk intraband.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran intraband sebesar −20 dB (ε = 0,01) dapat menimbulkan penalti daya kasus terburuk hingga −10·log₁₀(0,8) ≈ 0,97 dB (atau jauh lebih tinggi jika ada banyak sumber bocor), jauh melampaui dampak interband yang sama. Latihan: hitung penalti untuk ε = 0,0025 (−26 dB).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model statistik crosstalk terdistribusi pada ratusan node ROADM.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar desain isolasi bagi matriks sakelar dan ROADM Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas isolasi filter interband (−20 dB) untuk mengevaluasi kebocoran intraband pada node perutean.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi grid fleksibel (Flex-Grid, ITU-T G.694.1 edisi 2012+)</h3></summary>
  <p><strong>Catatan:</strong> Peralihan dari kanal tetap 50 GHz menuju slot frekuensi granular 12,5 GHz untuk superchannel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar slot frekuensi fleksibel untuk menampung sinyal koheren 64–130 GBaud.</p>
  <h4>Poin bahasan</h4><p>Flex-Grid menetapkan lebar slot n × 12,5 GHz dan frekuensi tengah pada kelipatan 6,25 GHz sehingga dapat menyesuaikan diri dengan laju simbol dan roll-off pulsa [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Grid frekuensi tengah = 193,1 THz + m×6,25 GHz; lebar slot = n×12,5 GHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: n_slot = ceil(BW_sinyal / 12,5 GHz). Prosedur: 1. Hitung lebar pita sinyal dengan faktor roll-off β: BW = R_s(1+β). 2. Bulatkan ke kelipatan 12,5 GHz. 3. Tambahkan guard band bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal 64 GBaud dengan roll-off β = 0,15 membutuhkan BW = 73,6 GHz; pada Flex-Grid sinyal tersebut menempati 6 slot × 12,5 GHz = 75 GHz (lebih hemat dibanding memesan dua kanal tetap 50 GHz = 100 GHz). Latihan: tentukan n_slot untuk 96 GBaud, β = 0,1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma alokasi spektrum dinamis (RSA) pada lapisan kendali.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan dasar spektral untuk superchannel koheren Bab 9 dan elastic optical networks.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sinyal 64 GBaud ke dalam kanal grid tetap 50 GHz sehingga memotong sisi spektrum secara parah.</p>
  </details>
  <details>
  <summary><h3>F. Filter optik tipis dan stabilisasi panjang gelombang laser DWDM</h3></summary>
  <p><strong>Catatan:</strong> Teknik penguncian frekuensi laser (wavelength locker) agar kanal DWDM tidak bergeser menimpa kanal tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip etalon Fabry–Pérot dalam mengunci panjang gelombang laser pada grid ITU-T G.694.1.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu dan penuaan arus bias terhadap drift frekuensi laser DFB; arsitektur wavelength locker menggunakan etalon dan dua fotodioda pembanding [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Δf_lock (GHz); etalon FSR (50 atau 100 GHz); TEC (Thermoelectric Cooler); dn/dT semikonduktor InP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δf_drift ≈ −0,1 nm/K × (c/λ²) ≈ −12,5 GHz/K (laser InP). Prosedur: 1. Pisahkan sebagian kecil daya laser ke etalon. 2. Bandingkan rasio transmisi terhadap fotodioda referensi. 3. Umpan-balik arus TEC untuk mengoreksi drift.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grid DWDM 50 GHz, pergeseran suhu chip laser hanya 1 °C sudah menggeser frekuensi sebesar ~12,5 GHz (25% spasi kanal!). Pengunci etalon menjaga drift di bawah ±1,25 GHz selama masa pakai 15 tahun. Latihan: hitung toleransi suhu maksimum jika batas drift dibatasi ±2,5 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan elektronika pengendali PID termal tingkat skematik papan sirkuit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan grid spektral DWDM dan Flex-Grid Bab 4 sebelum membahas penguatan EDFA pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan laser DFB tanpa pengendali suhu TEC dan wavelength locker pada sistem DWDM berjarak kanal 50 GHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penguatan Optik dalam Sistem Multi-Kanal: EDFA dan Raman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan penguat optik langsung pada domain cahaya untuk sistem WDM, anggaran noise figure (NF), pemerataan penguatan (GFF), serta batas OSNR kaskade penguat.</p>
  <details>
  <summary><h3>A. Penguatan EDFA pita C/L dan derau Amplified Spontaneous Emission (ASE)</h3></summary>
  <p><strong>Catatan:</strong> Fisika penguatan simultan puluhan kanal WDM dan kelahiran derau latar ASE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat spektral daya derau ASE keluaran satu penguat EDFA.</p>
  <h4>Poin bahasan</h4><p>EDFA menguatkan pita C (1.530–1.565 nm) dan L (1.565–1.625 nm) dengan gain 20–30 dB, namun setiap foton terstimulasi diiringi derau ASE dengan daya sebanding NF [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>S_ASE = n_sp·h·ν·(G − 1) ≈ ½·NF·h·ν·(G − 1); NF (linier/dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_ASE = 2·S_ASE·B_o ≈ NF·h·ν·(G − 1)·B_o (dua polarisasi). Prosedur: 1. Konversi NF dari dB ke linier. 2. Tentukan frekuensi optik ν dan pita referensi B_o = 12,5 GHz. 3. Hitung P_ASE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk EDFA dengan G = 20 dB (100×) dan NF = 5 dB (3,16×) pada λ = 1.550 nm (hν ≈ 1,28×10⁻¹⁹ J) dalam B_o = 12,5 GHz, daya ASE dua polarisasi sekitar 5,0×10⁻⁷ W (−33 dBm). Latihan: hitung ulang bila NF naik menjadi 7 dB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektroskopi tingkat energi Stark ion erbium secara detail.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan komponen tunggal penguat Buku 21 menuju sistem rantai panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 2 untuk kedua mode polarisasi serat saat menghitung daya derau ASE total.</p>
  </details>
  <details>
  <summary><h3>B. Rantai penguat kaskade dan rumus akumulasi OSNR</h3></summary>
  <p><strong>Catatan:</strong> Penurunan OSNR secara logaritmik terhadap jumlah bentang penguat N_span dan rugi bentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung OSNR akhir tautan multi-bentang dari daya luncur, rugi bentang, NF, dan N_span.</p>
  <h4>Poin bahasan</h4><p>Untuk N penguat identik yang tepat mengompensasi rugi bentang L_span, berlaku aturan praktis 58 dB yang sangat populer di teknik transmisi [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>OSNR[dB] ≈ 58 + P_in[dBm] − L_span[dB] − NF[dB] − 10·log₁₀(N_span).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR ≈ 58 + P_in − L_span − NF − 10·log₁₀(N_span) (di B_o = 0,1 nm, 1.550 nm). Prosedur: 1. Pastikan G = L_span. 2. Masukkan P_in per kanal. 3. Evaluasi margin OSNR terhadap target modulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tautan 10 bentang × 80 km (L_span = 20 dB), P_in = 0 dBm/kanal, dan NF = 5 dB menghasilkan OSNR ≈ 58 + 0 − 20 − 5 − 10 = 23 dB. Latihan: hitung OSNR bila jumlah bentang digandakan menjadi 20.</p>
  <h4>Batas Cakupan</h4><p>Rumus 58 dB mengasumsikan panjang gelombang sekitar 1.550 nm dan seluruh bentang identik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur utama desain jarak jangkau sistem koheren pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai total daya seluruh kanal WDM sebagai P_in alih-alih daya per kanal tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakrataan gain (gain tilt), GFF, dan transient pada EDFA</h3></summary>
  <p><strong>Catatan:</strong> Dampak penambahan atau penghapusan kanal WDM secara mendadak terhadap penguatan kanal tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran Gain-Flattening Filter (GFF) dan kontrol AGC pada rantai EDFA.</p>
  <h4>Poin bahasan</h4><p>Spektrum gain EDFA tidak datar secara alami; GFF meratakan deviasi di bawah ±0,5 dB per tahap agar penumpukan di puluhan penguat tidak mematikan kanal ujung [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gain ripple (dB); waktu transien EDFA (ms); mode AGC vs APC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Ripple kumulatif ≈ N_amp × ΔG_ripple. Prosedur: 1. Pasang GFF di dalam tahap tengah EDFA. 2. Operasikan penguat dalam mode Automatic Gain Control (AGC). 3. Pantau pergeseran tilt daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ripple kecil 0,5 dB per penguat akan membesar menjadi selisih daya 10 dB di antara kanal terbaik dan terburuk setelah 20 tahap tanpa GFF atau penyeimbang kanal dinamis (DGE). Latihan: hitung dampak jika 40 dari 80 kanal putus saat mode APC.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain umpan balik analog cepat di dalam board kontrol penguat.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan berantai pada jaringan WDM rekonfigurabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan EDFA dalam mode APC (daya keluaran tetap) pada jaringan dinamis sehingga kanal yang tersisa meluap.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan Raman terdistribusi (DRA) dan hibrid Raman–EDFA</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan serat transmisi sendiri sebagai medium penguatan untuk memperbaiki NF efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan margin OSNR ketika EDFA didampingi pompa Raman arah balik.</p>
  <h4>Poin bahasan</h4><p>Pompa Raman sekitar 100 nm di bawah panjang gelombang sinyal (mis. 1.450 nm untuk pita C) memberikan penguatan terdistribusi tepat sebelum daya sinyal menyentuh lantai derau [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ν_p − ν_s ≈ 13,2 THz; G_on-off (dB); NF_eff (dB, dapat negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR_gain ≈ ΔNF_eff. Prosedur: 1. Tentukan daya pompa Raman (aman terhadap kelas laser 1M/3R). 2. Evaluasi pergeseran NF efektif dibanding EDFA murni. 3. Periksa pantulan Rayleigh ganda (DRB).</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan pompa Raman arah balik berdaya sedang dapat meningkatkan OSNR efektif sekitar 3–5 dB pada bentang panjang 100–120 km, memungkinkan peningkatan jarak atau orde modulasi. Latihan: sebutkan satu bahaya keselamatan kerja saat memutus konektor serat dengan pompa Raman aktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik persamaan diferensial kopel pompa-sinyal penuh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan opsi penguatan untuk tautan jarak sangat jauh dan bawah laut Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan daya pompa Raman berlebihan tanpa memeriksa batas double Rayleigh backscattering (DRB) dan keselamatan mata.</p>
  </details>
  <details>
  <summary><h3>E. Perencanaan daya optik total dan keselamatan kelas laser</h3></summary>
  <p><strong>Catatan:</strong> Akumulasi daya ratusan kanal WDM dan protokol penghentian otomatis laser (APR/ALS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya total komposit WDM dan risiko kerusakan ujung konektor (fiber fuse).</p>
  <h4>Poin bahasan</h4><p>Bila satu kanal membawa +3 dBm (2 mW), 80 kanal menghasilkan daya komposit +22 dBm (160 mW)—cukup untuk membakar konektor kotor atau memicu fiber fuse [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_tot[dBm] = P_ch[dBm] + 10·log₁₀(N_ch); ALS (Automatic Laser Shutdown).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_tot = N_ch · P_ch. Prosedur: 1. Hitung daya total pada keluaran booster EDFA. 2. Bandingkan terhadap ambang keamanan konektor (umumnya ~500 mW–1 W). 3. Aktifkan ALS sesuai standar ITU-T G.664.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_ch = 96 kanal masing-masing +4 dBm (2,51 mW), daya total komposit mencapai 241 mW (+23,8 dBm). Latihan: hitung kepadatan daya (W/cm²) di dalam inti SMF-28 dengan luas efektif A_eff = 80 μm².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar audit keselamatan kerja K3 perusahaan secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menjamin pengoperasian aman seluruh sistem penguatan dan kabel jarak jauh.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi keselamatan konektor hanya dari daya satu kanal tunggal dan melupakan penjumlahan daya seluruh kanal WDM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kompensasi Dispersi Kromatik dan PMD pada Sistem Jarak Jauh</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dampak pelebaran pulsa oleh dispersi kromatik (CD) dan dispersi mode polarisasi (PMD) pada tautan multi-kanal serta strategi kompensasi optik dan elektronik.</p>
  <details>
  <summary><h3>A. Batas jarak dispersi kromatik untuk NRZ, PAM4, dan transmisi koheren</h3></summary>
  <p><strong>Catatan:</strong> Hubungan kuadratik antara penurunan batas jarak dispersi dan kenaikan laju simbol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak batas dispersi untuk laju simbol tertentu pada serat SMF-28.</p>
  <h4>Poin bahasan</h4><p>Batas jarak dispersi berbanding terbalik terhadap kuadrat laju bit (1/B²), sehingga laju 40 Gbps tahan 16× lebih pendek dibanding 10 Gbps tanpa kompensasi [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>D_SMF ≈ 17 ps/(nm·km); L_D ≈ 10⁵ / (|D|·B²[Gbps]) (aturan praktis IM-DD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: σ_CD = |D|·L·Δλ. Prosedur: 1. Ambil nilai dispersi serat D pada panjang gelombang kerja. 2. Hitung pelebaran pulsa terhadap periode simbol. 3. Bandingkan terhadap batas toleransi 1 dB penalti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serat SMF-28 (D = 17 ps/(nm·km)), tautan NRZ 10 Gbps (Δλ ≈ 0,08 nm) mencapai penalti 1 dB sekitar 60 km, sedangkan 40 Gbps turun drastis ke sekitar 3,7 km tanpa kompensasi. Latihan: estimasi batas jarak untuk 2,5 Gbps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ulang derivasi persamaan gelombang dispersi di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika serat Buku 20 ke mitigasi tingkat sistem pada Subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak batas dispersi turun secara linier saat laju bit dinaikkan dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Dispersion-Compensating Fiber (DCF) dan Chirped FBG</h3></summary>
  <p><strong>Catatan:</strong> Kompensasi dispersi pasif di domain optik untuk sistem IM-DD warisan sebelum era koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang DCF yang diperlukan untuk menetralkan dispersi bentang SMF-28.</p>
  <h4>Poin bahasan</h4><p>DCF memiliki koefisien dispersi negatif besar (D_DCF ≈ −80 hingga −100 ps/(nm·km)) dan dipasang di antara dua tahap penguat EDFA guna menyembunyikan rugi sisipannya [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>D_SMF·L_SMF + D_DCF·L_DCF = 0; FOM = |D_DCF|/α_DCF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_DCF = −(D_SMF/D_DCF)·L_SMF. Prosedur: 1. Hitung total dispersi kumulatif bentang. 2. Tentukan panjang DCF. 3. Periksa rugi sisipan DCF dan tambahkan penguatan tahap tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menetralkan 80 km SMF-28 (1.360 ps/nm) memakai DCF dengan D = −85 ps/(nm·km), diperlukan L_DCF = 16 km; dengan α_DCF = 0,5 dB/km, rugi tambahannya adalah 8 dB. Latihan: bandingkan rugi DCF terhadap chirped FBG.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur penulisan grating chirped pada serat.</p>
  <h4>Keterkaitan</h4><p>Memberi pembanding historis bagi kompensasi digital (DSP) yang jauh lebih fleksibel.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan modul DCF sebelum pre-amplifier RX yang akan merusak NF sistem secara permanen.</p>
  </details>
  <details>
  <summary><h3>C. Peta dispersi (dispersion map) untuk menekan efek non-linier WDM</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dispersi lokal nol justru merugikan sistem WDM karena memicu pencampuran empat gelombang (FWM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan menjaga dispersi lokal sedang sambil menjaga dispersi total rendah pada sistem non-koheren.</p>
  <h4>Poin bahasan</h4><p>Dispersi nol tepat pada serat DSF menyebabkan kesepadanan fasa antar-kanal WDM yang memicu FWM besar; peta dispersi terkelola (NZ-DSF + kompensasi berkala) memecah kesepadanan fasa tersebut [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Δβ ≈ −(2πc/λ²)·D·Δλ₁·Δλ₂; FWM efficiency.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Dispersi kumulatif = ∫ D(z) dz. Prosedur: 1. Hindari operasi tepat pada λ_ZD serat. 2. Pilih serat dengan dispersi lokal 4–8 ps/(nm·km) atau SMF-28. 3. Terapkan kompensasi tidak penuh (under-compensation) berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Operasi DWDM di atas SMF-28 (D = 17 ps/(nm·km)) justru menekan efisiensi FWM dibanding serat DSF lama (D ≈ 0 ps/(nm·km)) sehingga memungkinkan jarak antar-kanal 50 GHz yang jauh lebih padat. Latihan: jelaskan mengapa sistem koheren modern bahkan tidak lagi membutuhkan DCF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma backpropagation digital (DBP) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke Bab 7 mengenai manajemen efek non-linier.</p>
  <h4>Kesalahan umum</h4><p>Mengira serat berdispersi nol selalu terbaik untuk seluruh sistem WDM jarak jauh.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi dispersi elektronik (EDC) pada penerima koheren DSP</h3></summary>
  <p><strong>Catatan:</strong> Penggantian modul DCF fisik dengan filter FIR digital di domain frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah tap filter FIR yang dibutuhkan untuk mengompensasi ribuan ps/nm dispersi.</p>
  <h4>Poin bahasan</h4><p>Penerima koheren mendigitalisasi medan listrik penuh (amplitudo &amp; fasa) sehingga fungsi transfer dispersi terbalik exp(+j·β₂ω²L/2) dapat diterapkan persis di DSP [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_tap ≈ (2π·|D|·L·λ²·R_s²) / c (estimasi orde pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: H_CD(ω) = exp(+j·½·β₂·L·ω²). Prosedur: 1. Hitung total dispersi kumulatif D·L. 2. Estimasi rentang pelebaran waktu ΔT = |D|·L·Δλ. 3. Bagi terhadap periode simbol T_s untuk menentukan jumlah tap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transmisi 32 GBaud (T_s = 31,25 ps, Δλ ≈ 0,26 nm) sepanjang 1.000 km SMF-28 (D·L = 17.000 ps/nm), pelebaran pulsa ΔT ≈ 4.420 ps membutuhkan lebih dari ~140–180 tap filter digital. Latihan: hitung ΔT bila laju simbol naik ke 64 GBaud.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi FFT overlap-save pada silikon ASIC 5 nm/3 nm.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa teknologi koheren menyederhanakan jalur serat jarak jauh Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan lonjakan jumlah tap filter (dan daya DSP) saat laju simbol berlipat ganda.</p>
  </details>
  <details>
  <summary><h3>E. Polarization Mode Dispersion (PMD) dan keterbatasan stokastiknya</h3></summary>
  <p><strong>Catatan:</strong> Dampak beda kecepatan grup acak antar-mode polarisasi ortogonal pada jarak panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata Differential Group Delay (DGD) dan probabilitas outage PMD.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan CD yang deterministik, PMD bersifat acak mengikuti distribusi Maxwellian dengan nilai DGD rata-rata tumbuh proporsional terhadap √L [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>⟨DGD⟩ = PMD_coeff · √L; batas aman ⟨DGD⟩ ≤ 0,1·T_b (IM-DD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_max = (0,1 / (B · PMD_coeff))². Prosedur: 1. Ambil koefisien PMD kabel (mis. 0,1 ps/√km untuk serat modern vs 0,5–2 ps/√km kabel tua). 2. Hitung ⟨DGD⟩. 3. Pastikan margin outage di bawah 10⁻⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Serat tua dengan koefisien PMD = 0,5 ps/√km membatasi tautan NRZ 40 Gbps (T_b = 25 ps → ⟨DGD⟩ ≤ 2,5 ps) hanya hingga jarak 25 km tanpa kompensasi, sedangkan serat baru (0,05 ps/√km) menjangkau 2.500 km. Latihan: hitung ⟨DGD⟩ untuk L = 900 km pada PMD = 0,1 ps/√km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas PMD orde kedua (PCD) secara matematis mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tinjauan gangguan linier serat sebelum masuk ke gangguan non-linier Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien PMD secara linier dengan panjang serat L alih-alih akar kuadrat √L.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Non-Linier dalam Sistem Multi-Kanal WDM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis mekanisme gangguan non-linier Kerr (SPM, XPM, FWM) dan hamburan (SBS, SRS) serta batas daya luncur optimum pada sistem WDM jarak jauh.</p>
  <details>
  <summary><h3>A. Self-Phase Modulation (SPM) dan pergeseran fasa non-linier</h3></summary>
  <p><strong>Catatan:</strong> Interaksi intensitas sinyal sendiri dengan indeks bias Kerr n₂ serat silika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang efektif L_eff dan pergeseran fasa non-linier kumulatif φ_NL.</p>
  <h4>Poin bahasan</h4><p>Perubahan indeks bias lokal n = n₀ + n₂·I memicu chirp fasa sebanding dengan bentuk daya pulsa, sehingga memperlebar spektrum sinyal [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>γ = (2π·n₂)/(λ·A_eff) ≈ 1,3 W⁻¹km⁻¹ (SMF-28); L_eff = (1 − e^(−αL))/α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: φ_NL = γ·P_0·L_eff. Prosedur: 1. Hitung L_eff bentang serat (≈ 1/α untuk L panjang). 2. Kalikan γ dengan daya luncur P_0. 3. Evaluasi ambang φ_NL ≈ 1 rad.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada SMF-28 (α = 0,2 dB/km ≈ 0,046 km⁻¹, L_eff ≈ 21,7 km untuk bentang 80 km) dan γ = 1,3 W⁻¹km⁻¹, daya luncur P_0 = 10 mW menghasilkan φ_NL ≈ 0,28 rad per bentang. Latihan: berapa daya P_0 yang menghasilkan φ_NL = 1 rad dalam 1 bentang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori soliton optik non-linier murni secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas atas daya luncur pada kurva optimasi OSNR Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang fisik L alih-alih panjang efektif L_eff ketika menghitung φ_NL pada bentang panjang.</p>
  </details>
  <details>
  <summary><h3>B. Cross-Phase Modulation (XPM) antar-kanal WDM</h3></summary>
  <p><strong>Catatan:</strong> Modulasi fasa satu kanal akibat fluktuasi daya kanal-kanal tetangganya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa XPM dua kali lebih kuat dibanding SPM secara koefisien tetapi berkurang oleh walk-off.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem WDM, kanal berbeda merambat dengan kecepatan grup sedikit berbeda; dispersi memisahkan pulsa (walk-off) sehingga membatasi durasi interaksi XPM [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>φ_XPM = 2·γ·P_j·L_eff (sebelum efek walk-off); L_walkoff = T_b/(|D|·Δλ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_w = T_b / (|D|·Δλ). Prosedur: 1. Hitung panjang walk-off antar-kanal. 2. Bandingkan L_w terhadap L_eff. 3. Evaluasi pengaruh spasi kanal rapat terhadap penalti XPM.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kanal berjarak Δλ = 0,8 nm di SMF-28 (D = 17 ps/(nm·km)) pada laju 10 Gbps (T_b = 100 ps) memiliki panjang walk-off sekitar 7,4 km—lebih pendek dari L_eff ≈ 21,7 km, sehingga meredam dampak XPM penuh. Latihan: hitung L_w jika Δλ dipersempit menjadi 0,4 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model statistik interferensi non-linier Gauss (GN model) penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dampak interaksi antar-kanal di samping SPM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kanal berdekatan pada spasi rapat selalu lebih aman terhadap XPM dibanding spasi lebar.</p>
  </details>
  <details>
  <summary><h3>C. Four-Wave Mixing (FWM) dan strategi mitigasi grid kanal</h3></summary>
  <p><strong>Catatan:</strong> Pencampuran tiga gelombang cahaya menghasilkan frekuensi baru ω₄ = ω₁ + ω₂ − ω₃ yang jatuh tepat di kanal lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi posisi frekuensi produk FWM dan cara menekan efisiensinya melalui dispersi lokal.</p>
  <h4>Poin bahasan</h4><p>Pada grid spasi kanal seragam Δf, banyak produk FWM jatuh tepat menimpa kanal aktif; dispersi serat yang cukup besar mematahkan kondisi phase-matching [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_ijk = ω_i + ω_j − ω_k; jumlah produk M = N²(N−1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Untuk N kanal berjarak sama, terdapat N²(N−1)/2 kombinasi produk FWM. Prosedur: 1. Periksa nilai D di seluruh pita kerja. 2. Hindari D mendekati nol. 3. Turunkan daya luncur per kanal atau gunakan spasi tidak seragam bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem hanya 8 kanal, jumlah kombinasi FWM mencapai 8²(7)/2 = 224 produk, dan pada 32 kanal melonjak menjadi 15.872 produk! Latihan: hitung jumlah kombinasi untuk N = 16 kanal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemanfaatan FWM secara sengaja untuk konversi panjang gelombang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan peta dispersi Bab 6 dengan penekanan crosstalk non-linier.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan daya luncur per kanal pada serat berdispersi rendah demi memperbaiki OSNR, padahal justru memicu lonjakan FWM.</p>
  </details>
  <details>
  <summary><h3>D. Stimulated Brillouin Scattering (SBS) dan ambang daya sempit</h3></summary>
  <p><strong>Catatan:</strong> Hamburan balik gelombang cahaya oleh fonon akustik yang membatasi daya laser berlebar pita sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang daya SBS untuk sumber laser kontinu CW.</p>
  <h4>Poin bahasan</h4><p>SBS mengembalikan daya cahaya dengan pergeseran frekuensi ~11 GHz di silika 1.550 nm bila daya luncur melebihi ambang hanya beberapa miliwatt pada laser berlebar pita sempit [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_th,SBS ≈ (21·A_eff)/(g_B·L_eff); g_B ≈ 5×10⁻¹¹ m/W; Δν_B ≈ 35 MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_th ≈ (21·A_eff)/(g_B·L_eff) · (1 + Δν_laser/Δν_B). Prosedur: 1. Evaluasi lebar spektral laser Δν_laser. 2. Hitung ambang dasar SBS. 3. Terapkan phase dithering untuk menaikkan ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk SMF-28 (A_eff = 80 μm², L_eff = 21,7 km) dan laser sangat sempit (Δν_laser ≪ Δν_B), diperoleh P_th,SBS ≈ 1,55 mW (+1,9 dBm)! Modulasi sinyal GHz secara alami memperlebar spektrum dan menaikkan ambang jauh lebih tinggi. Latihan: hitung kenaikan ambang jika Δν_laser = 350 MHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aplikasi sensor suhu/regangan Brillouin (BOTDA); merujuk ke Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas daya maksimum laser pompa CW pada jaringan akses dan analog RF.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa SBS memantulkan daya ke belakang sehingga dapat merusak kestabilan laser pemancar.</p>
  </details>
  <details>
  <summary><h3>E. Stimulated Raman Scattering (SRS) dan perpindahan daya antar-kanal WDM</h3></summary>
  <p><strong>Catatan:</strong> Transfer daya optik dari kanal berpanjang gelombang pendek ke kanal berpanjang gelombang panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemiringan daya (SRS tilt) lintas pita WDM akibat efek Raman antar-kanal.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem pita lebar (C atau C+L), kanal pendek bertindak sebagai pompa Raman bagi kanal panjang (puncak pergeseran ~13,2 THz / ~100 nm), memiringkan profil daya spektral [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>g_R ≈ 6×10⁻¹⁴ m/W (puncak 13,2 THz); SRS tilt (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: ΔP_SRS(dB) meningkat seiring daya komposit total dan lebar pita spektral. Prosedur: 1. Hitung daya total komposit seluruh kanal. 2. Evaluasi kemiringan daya di ujung bentang. 3. Terapkan pre-emphasis (menaikkan daya kanal pendek di pemancar).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pita C+L selebar ~90 nm dengan daya total tinggi (+21 dBm), SRS dapat memindahkan beberapa desibel daya dari ujung pendek pita C menuju ujung panjang pita L dalam satu bentang panjang. Latihan: jelaskan mengapa pre-emphasis lebih efektif daripada menaikkan daya semua kanal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanfaatan SRS sebagai penguat terdistribusi secara ulang; lihat Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menutup blok gangguan fisik serat sebelum masuk ke teknik koreksi kesalahan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis gangguan non-linier hanya per kanal tunggal tanpa menghitung kemiringan daya lintas pita SRS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Forward Error Correction (FEC) dan Pemrosesan Sinyal Lapisan Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana kode koreksi kesalahan modern (Reed-Solomon, BCH, LDPC, dan SD-FEC) mengubah margin OSNR dan memperpanjang jangkauan komunikasi optik secara dramatis.</p>
  <details>
  <summary><h3>A. Prinsip pengkodean kanal, coding gain, dan Net Coding Gain (NCG)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penambahan bit redundansi justru meningkatkan jangkauan atau menurunkan daya yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Coding Gain kotor dan Net Coding Gain (NCG) pada BER keluaran target 10⁻¹²–10⁻¹⁵.</p>
  <h4>Poin bahasan</h4><p>Penambahan bit redundansi menaikkan laju baris (memperlebar noise bandwidth penerima), namun kemampuan koreksi kesalahan menghasilkan penghematan Q/OSNR bersih sebesar NCG [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>R_code = k/n; overhead OH = (n−k)/k; NCG (dB pada BER_out = 10⁻¹⁵).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: NCG = Q_out² − Q_in² − 10·log₁₀(1/R_code) [dB, domain Q]. Prosedur: 1. Tentukan pre-FEC BER ambang kode. 2. Hitung rasio overhead laju bit. 3. Bandingkan NCG antar-standar FEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Kode klasik RS(255,239) memiliki overhead 6,7%, pre-FEC BER ambang ≈ 1,8×10⁻⁴, dan menghasilkan NCG sekitar 5,8–6,2 dB pada BER keluaran 10⁻¹⁵. Latihan: hitung rasio overhead untuk kode RS(544,514) (KP4-FEC).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar decoding Berlekamp-Massey secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kinerja Shannon Bab 1 dengan realisasi praktis jaringan optik.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan coding gain tanpa mengurangi penalti pelebaran pita akibat tambahan overhead bit.</p>
  </details>
  <details>
  <summary><h3>B. Hard-Decision FEC (HD-FEC): Reed-Solomon dan kode BCH terkaskade</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan keputusan biner keras (0 atau 1) dengan overhead rendah untuk tautan berlatensi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kemampuan koreksi simbol Reed-Solomon RS(n,k) dan standar KP4 pada 100G/400G.</p>
  <h4>Poin bahasan</h4><p>RS(n,k) mampu mengoreksi hingga t = (n−k)/2 kesalahan simbol; RS(544,514) (KP4-FEC) menjadi standar IEEE 802.3 untuk modul PAM4 pusat data [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>t = floor((n−k)/2) simbol; KP4-FEC OH ≈ 5,8%; t = 15 simbol 10-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: BER_pre-FEC_max KP4 ≈ 2,4×10⁻⁴. Prosedur: 1. Hitung t = (n−k)/2. 2. Periksa toleransi terhadap burst error akibat DFE. 3. Bandingkan latensi decoding (~100 ns) terhadap kebutuhan pusat data.</p>
  <h4>Contoh &amp; latihan</h4><p>RS(544,514) mengoreksi hingga 15 simbol 10-bit yang rusak dalam setiap codeword 544 simbol, sehingga mengubah BER masuk 2,4×10⁻⁴ menjadi BER keluaran di bawah 10⁻¹⁵. Latihan: hitung t untuk RS(255,239).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode staircase yang menggabungkan HD-FEC iteratif tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan fisik transceiver PAM4 pusat data Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kode koreksi acak murni tanpa interleaving simbol pada saluran yang rentan kesalahan beruntun (burst error).</p>
  </details>
  <details>
  <summary><h3>C. Soft-Decision FEC (SD-FEC) berbasis LDPC untuk sistem koheren</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan nilai Log-Likelihood Ratio (LLR) multi-bit dari ADC untuk meraih NCG di atas 11 dB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan keputusan lunak (soft decision) dibanding pemotongan biner keras.</p>
  <h4>Poin bahasan</h4><p>LDPC (Low-Density Parity-Check) memproses informasi keandalan (soft bit 3–5 bit) secara iteratif mendekati batas kapasitas Shannon (dalam 1–1,5 dB) pada overhead 15–25% [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>LLR = ln[P(b=0|y) / P(b=1|y)]; OH ≈ 15–25%; NCG ≈ 10,5–12 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Q_threshold ≈ 1,8–2,0 (pre-FEC BER ~2×10⁻²). Prosedur: 1. Hitung LLR tiap bit dari jarak titik konstelasi. 2. Jalankan iterasi belief propagation. 3. Pastikan tidak muncul error floor sebelum 10⁻¹⁵.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan dari HD-FEC (NCG ~6 dB) ke SD-FEC 20% OH (NCG ~11,5 dB) menambah margin OSNR 5,5 dB, yang secara kasar dapat melipatgandakan jangkauan transmisi jarak jauh hingga 3–3,5 kali lipat! Latihan: berapa persentase laju baris tambahan untuk overhead 20%?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan graf Tanner matriks paritas LDPC secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen wajib sistem transmisi koheren jarak jauh Bab 9 dan bawah laut Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan overhead daya dan latensi iterasi silikon ASIC saat merancang SD-FEC untuk aplikasi latensi ultra-rendah.</p>
  </details>
  <details>
  <summary><h3>D. Interleaving dan mitigasi burst error dari equalizer</h3></summary>
  <p><strong>Catatan:</strong> Penyebaran bit berurutan melintasi beberapa codeword agar kesalahan beruntun menjadi acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman interleaving minimum terhadap panjang burst error terukur.</p>
  <h4>Poin bahasan</h4><p>Equalizer DFE atau propagasi kesalahan diferensial dapat menghasilkan deretan bit rusak sekaligus; interleaver kedalaman D memecah burst sepanjang L_b menjadi paling banyak ceil(L_b/D) per codeword [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman interleaving D; burst maksimum L_b; latensi = D × T_codeword.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: D ≥ ceil(L_b / t). Prosedur: 1. Ukur panjang maksimum burst error di penerima. 2. Tentukan kapasitas koreksi t satu codeword. 3. Tetapkan kedalaman interleaving D dan verifikasi anggaran latensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika burst error maksimum mencapai 24 simbol dan satu blok RS(544,514) mampu mengoreksi t = 15 simbol, diperlukan sedikitnya interleaving 2-way (D = 2) agar beban tiap blok maksimal 12 simbol. Latihan: hitung latensi tambahan bila satu codeword berdurasi 50 ns.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur memori SRAM penampung interleaver pada ASIC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan lapisan fisik FEC sebelum masuk ke sistem koheren Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan kedalaman interleaving secara berlebihan hingga merusak anggaran latensi aplikasi komputasi HPC.</p>
  </details>
  <details>
  <summary><h3>E. Latensi FEC, konsumsi daya, dan kompromi arsitektur link</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan menyeluruh RS, Staircase, dan SD-LDPC dalam segitiga biaya daya–latensi–margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih skema FEC optimal berdasarkan jangkauan tautan (intra-DC, DCI, metro, dan subsea).</p>
  <h4>Poin bahasan</h4><p>Intra-DC memilih latensi rendah (KP4 ~100 ns atau bahkan FEC ringan); metro/DCI dan subsea mengorbankan latensi (μs) serta watt DSP untuk mengejar NCG maksimum [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>NCG (dB); latensi (ns–μs); overhead (%); daya ASIC (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kriteria seleksi = penuhi target BER_out ≤ 10⁻¹⁵ dengan daya dan latensi minimum. Prosedur: 1. Tetapkan jarak dan OSNR tersedia. 2. Pilih NCG minimum yang diperlukan. 3. Verifikasi kecocokan anggaran daya modul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada modul 400G-ZR jarak 80–120 km, standar OIF mengadopsi CFEC (Concatenated FEC ~14,8% overhead) sebagai titik tengah antara latensi/daya rendah dan kemampuan koreksi tinggi. Latihan: bandingkan dua skenario kapan KP4 cukup dan kapan SD-FEC wajib.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol pengangkutan layer-2 di atas lapisan koreksi fisik.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pengkodean fisik menuju arsitektur koheren lengkap pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SD-FEC berdaya tinggi untuk sambungan optik dalam rak sepanjang 3 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Transmisi Optik Koheren dan Digital Signal Processing (DSP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur pemancar dan penerima koheren dual-polarization, rantai algoritma DSP pemulih sinyal, serta evolusi laju simbol menuju 1,6 Tbps per gelombang.</p>
  <details>
  <summary><h3>A. Arsitektur penerima koheren intradyne dengan keragaman polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan sinyal masuk dengan Local Oscillator (LO) menggunakan PBS dan hibrid 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan empat sinyal listrik keluaran (I_x, Q_x, I_y, Q_y) yang masuk ke ADC berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Penerima koheren intradyne menyamakan frekuensi LO mendekati sinyal tanpa PLL optik yang rumit, lalu menyerahkan pemulihan fasa dan polarisasi ke DSP [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>E_sig = (E_x, E_y); selisih frekuensi Δf_IF = |f_sig − f_LO|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: I_x ∝ Re(E_x·E_LO*), Q_x ∝ Im(E_x·E_LO*). Prosedur: 1. Pisahkan polarisasi X dan Y dengan PBS. 2. Campur tiap polarisasi ke hibrid 90°. 3. Deteksi dengan fotodioda seimbang lalu digitalisasi dengan 4 ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerima koheren untuk 64 GBaud DP-16QAM (400G/kanal) membutuhkan 4 jalur ADC berkecepatan sampling minimal ~90–128 GS/s guna memenuhi syarat Nyquist dan oversampling. Latihan: sebutkan dua keunggulan fotodioda seimbang (balanced PD) dibanding PD tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak optik chip silikon untuk hibrid 90°; merujuk ke Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan potensi efisiensi spektral modulasi QAM dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi laser LO wajib terkunci identik (homodyne murni) dengan laser pemancar jarak ribuan kilometer.</p>
  </details>
  <details>
  <summary><h3>B. Rantai pemrosesan sinyal digital (DSP): deskew, CD, dan demultipleks polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Urutan blok algoritma pemulihan sinyal koheren di dalam ASIC DSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran masing-masing blok mulai dari kompensasi IQ imbalance hingga CMA/RDE.</p>
  <h4>Poin bahasan</h4><p>Rantai DSP RX: ADC → deskew &amp; ortogonalisasi IQ (Gram-Schmidt) → kompensasi CD (domain frekuensi) → penyetaraan adaptif MIMO 2×2 (CMA/RDE) untuk memisahkan polarisasi dan PMD [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks butterfly 2×2 (h_xx, h_xy, h_yx, h_yy); faktor oversampling 1,25–2×.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: y_x = h_xx*x_in + h_xy*y_in. Prosedur: 1. Koreksi kemiringan waktu (skew) antar-jalur I/Q. 2. Hapus dispersi kromatik besar statis. 3. Jalankan equalizer adaptif 2×2 untuk melacak rotasi polarisasi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompensasi CD wajib dilakukan sebelum equalizer MIMO adaptif karena CD bersifat statis dan sangat panjang (ratusan tap), sedangkan rotasi polarisasi berubah dinamis (kecepatan hingga puluhan krad/s). Latihan: mengapa algoritma CMA cocok untuk QPSK namun butuh RDE untuk 16QAM?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi aritmatika fixed-point Verilog/RTL di dalam DSP.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan teori kompensasi CD dan PMD Bab 6 ke dalam pipeline pemrosesan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan equalizer MIMO adaptif di depan blok kompensasi dispersi kromatik statis.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi offset frekuensi (FOE) dan pemulihan fasa carrier (CPR)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan selisih frekuensi LO dan drift fasa Wiener akibat lebar garis laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas lebar garis laser (linewidth × T_s) agar algoritma Viterbi-Viterbi atau BPS tetap stabil.</p>
  <h4>Poin bahasan</h4><p>Setelah polarisasi terpisah, offset frekuensi diestimasi (mis. FFT pangkat 4 untuk QPSK), kemudian noise fasa dihilangkan oleh Blind Phase Search (BPS) atau Viterbi-Viterbi [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Δf_FOE (MHz–GHz); Δν_total = Δν_TX + Δν_LO (kHz); Δν·T_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Untuk M-PSK, pemangkatan s⁴ menghilangkan modulasi data QPSK. Prosedur: 1. Estimasi dan koreksi offset frekuensi. 2. Jalankan CPR terhadap derau fasa laser. 3. Tangani kemungkinan cycle slip dengan pengkodean diferensial atau simbol pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem DP-16QAM 32 GBaud umumnya mensyaratkan lebar garis gabungan Δν_total di bawah ~100–300 kHz agar penalti derau fasa tidak merusak jarak Euclidean konstelasi. Latihan: sebutkan dampak jika terjadi cycle slip 90° pada penerima koheren.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema carrier recovery berbasis machine learning eksperimental.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus pemulihan sinyal penuh sebelum diteruskan ke decoder SD-FEC Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran garis laser (laser linewidth) ketika memilih laser murahan untuk QAM orde tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Superchannel Nyquist-WDM dan OFDM optik</h3></summary>
  <p><strong>Catatan:</strong> Pengemasan banyak sub-carrier koheren rapat tanpa celah spektrum besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan spectral shaping Nyquist (roll-off kecil) dalam memaksimalkan efisiensi spektral.</p>
  <h4>Poin bahasan</h4><p>Nyquist-WDM membentuk spektrum pulsa mendekati kotak (raised cosine β ≤ 0,1) agar spasi kanal hampir sama dengan laju simbol (Δf ≈ 1,05·R_s); CO-OFDM menjaga ortogonalitas antar-subcarrier [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>BW = R_s·(1 + β); spasi kanal ≈ R_s·(1 + β).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: η_S mendekati log₂(M)·N_pol / (1+β). Prosedur: 1. Terapkan pulse shaping RRC di pemancar. 2. Atur spasi antar-subcarrier superchannel. 3. Gunakan deteksi koheren bersama untuk menekan interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga subcarrier 64 GBaud DP-16QAM dengan roll-off β = 0,06 menempati spasi 67,8 GHz per subcarrier sehingga menghasilkan superchannel 1,2 Tbps kotor dalam lebar pita sekitar 205 GHz. Latihan: bandingkan efisiensi spektral dengan β = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan optical frequency comb secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem koheren dengan alokasi Flex-Grid Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter optik terlalu tajam pada β = 0 tanpa memperhitungkan kompleksitas panjang tap FIR.</p>
  </details>
  <details>
  <summary><h3>E. Transmisi laju simbol tinggi (130–200 GBaud) dan transceivers ZR/ZR+</h3></summary>
  <p><strong>Catatan:</strong> Arah perkembangan transceiver koheren pluggable 400G-ZR, 800G-ZR, hingga 1,6 Tbps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off pluggable ZR hemat daya terhadap transponder sasis jarak ultra-panjang.</p>
  <h4>Poin bahasan</h4><p>Standar OIF 400G-ZR menargetkan jangkauan 80–120 km di bawah batas daya modul QSFP-DD (~15–20 W), sedangkan ZR+ menambah SD-FEC kuat dan mode laju fleksibel untuk ratusan kilometer [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_modul (15–25 W); kapasitas 400G/800G; jangkauan DCI vs metro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_per_100G = P_modul / (R_b/100G). Prosedur: 1. Identifikasi kelas jarak (DCI 80 km vs regional 500+ km). 2. Periksa anggaran disipasi panas slot router. 3. Pilih standar ZR, ZR+, atau transponder sasis.</p>
  <h4>Contoh &amp; latihan</h4><p>Beralih dari transponder sasis lama (~80–100 W per 400G) ke pluggable 400G-ZR (~18 W) memangkas konsumsi daya hampir 5× dan meniadakan kebutuhan rak terpisah untuk DCI. Latihan: sebutkan satu alasan mengapa transponder sasis masih unggul di tautan  lebih dari 2.000 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi komersial vendor peralatan router IPoDWDM.</p>
  <h4>Keterkaitan</h4><p>Menutup blok transmisi fisik inti sebelum melangkah ke aplikasi kabel bawah laut Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang modul ZR standar jarak 80 km pada tautan metro 600 km tanpa memeriksa dukungan CFEC/OFEC dan OSNR.</p>
  </details>
  <details>
  <summary><h3>F. Kompensasi non-linieritas digital (Digital Backpropagation / DBP)</h3></summary>
  <p><strong>Catatan:</strong> Pembalikan deterministik efek Kerr (SPM/XPM) serat optik di dalam prosesor DSP penerima koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan SNR dan beban komputasi metode Split-Step Fourier Digital Backpropagation (DBP).</p>
  <h4>Poin bahasan</h4><p>Persamaan Manakov terbalik, langkah kompensasi linier (dispersi) dan non-linier (fasa Kerr) per segmen virtual, serta keterbatasan terhadap derau ASE dan kanal tetangga yang tidak terdeteksi [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_step (jumlah langkah per bentang); φ_corr = −γ·|E|²·Δz_eff; ΔQ_DBP (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: E(z − Δz) = D⁻¹ · exp(−jγ|E|²Δz_eff) · E(z). Prosedur: 1. Tentukan jumlah langkah komputasi per bentang. 2. Terapkan rotasi fasa Kerr berlawanan tanda. 3. Terapkan kompensasi dispersi mundur dan bandingkan kenaikan Q-factor.</p>
  <h4>Contoh &amp; latihan</h4><p>DBP saluran tunggal (single-channel DBP) pada transmisi jarak jauh umumnya menaikkan Q-factor efektif sekitar 0,5–1,2 dB pada rezim terbatas SPM, tetapi membutuhkan daya silikon DSP jauh lebih tinggi dibanding EDC linier. Latihan: mengapa DBP satu kanal gagal membalikkan interferensi XPM dari kanal WDM tetangga?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendekatan kompensasi non-linier berbasis jaringan saraf tiruan mendalam (learned DBP).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori gangguan non-linier Bab 7 dengan pemrosesan sinyal digital koheren Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan DBP mampu membalikkan derau acak ASE padahal DBP hanya dapat membalikkan distorsi deterministik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Komunikasi Serat Optik Bawah Laut dan Transmisi Jarak Ultra-Jauh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tantangan fisika dan rekayasa tautan transoseanik sepanjang ribuan kilometer: penguatan konstan, batas daya repeater, kabel khusus, serta transmisi SDM.</p>
  <details>
  <summary><h3>A. Desain rantai penguat transoseanik dan efek kejenuhan daya</h3></summary>
  <p><strong>Catatan:</strong> Pengoperasian ratusan penguat EDFA berurutan pada panjang 6.000–12.000 km dengan pasokan daya terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung OSNR akhir tautan transoseanik 8.000 km dengan jarak repeater 60 km.</p>
  <h4>Poin bahasan</h4><p>Sistem bawah laut dirancang pada rezim penguatan tetap (10–15 dB) untuk menghemat energi dan mengendalikan akumulasi derau ASE serta efek non-linier [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_span = L_total / L_rep; L_rep ≈ 50–80 km; P_PFE (kV DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR ≈ 58 + P_in − L_span − NF − 10·log₁₀(N_span). Prosedur: 1. Tentukan jarak bentang L_rep. 2. Hitung N_span. 3. Cek apakah OSNR memenuhi ambang QPSK atau 16QAM dengan PCS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tautan sepanjang 6.000 km dengan L_rep = 60 km (N_span = 100, L_span ≈ 11 dB dengan serat ultra-low-loss 0,16 dB/km + splice), P_in = −1 dBm, dan NF = 4,5 dB, diperoleh OSNR ≈ 58 − 1 − 11 − 4,5 − 20 = 21,5 dB. Latihan: hitung OSNR bila L_rep diperpanjang ke 100 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas survei geologis dasar laut atau proses penanaman kabel dengan kapal kabel.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus kaskade OSNR Bab 5 pada skala ekstrem planet.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rugi SMF darat biasa (0,20 dB/km) saat mengestimasi performa kabel bawah laut ultra-low-loss (0,15–0,16 dB/km).</p>
  </details>
  <details>
  <summary><h3>B. Batas daya pasokan listrik (PFE) dan optimasi jumlah pasangan serat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jumlah serat di kabel bawah laut modern melonjak dari 8 ke 16–24 pasang dengan daya tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan kapasitas-per-watt dengan menjalankan banyak pasang serat pada SNR lebih rendah (SDM).</p>
  <h4>Poin bahasan</h4><p>Power Feeding Equipment (PFE) dibatasi tegangan aman (~10–15 kV DC di ujung kabel); membagi daya ke lebih banyak pasang serat (SDM) menaikkan kapasitas total meski kapasitas per serat sedikit turun [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = N_fp · B · log₂(1 + P_tot/(N_fp · N_0)); P_PFE = V·I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Penurunan SNR sebesar faktor k hanya menurunkan kapasitas secara logaritmik sementara jumlah serat naik linier k×. Prosedur: 1. Tetapkan batas arus/daya PFE total. 2. Bandingkan arsitektur 8 pasang daya tinggi vs 24 pasang daya sedang. 3. Hitung kapasitas total kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena fungsi log₂(1+SNR) bersifat cekung, membagi daya listrik yang sama dari 8 pasang serat menjadi 16 pasang serat (masing-masing setengah daya) hampir selalu menghasilkan kapasitas total kabel yang lebih tinggi secara signifikan. Latihan: buktikan secara numerik untuk SNR awal = 15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail isolasi polietilena tegangan tinggi lapisan tembaga kabel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kapasitas Shannon Bab 1 dengan rekayasa Space-Division Multiplexing Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menilai kapasitas kabel bawah laut hanya dari kecepatan per kanal tunggal sambil mengabaikan batas tegangan PFE.</p>
  </details>
  <details>
  <summary><h3>C. Serat berrugi ultra-rendah dan berluas efektif besar (ULL-LAF)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan inti silika murni (PSCF) dan luas efektif A_eff hingga 110–150 μm².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan ambang non-linier akibat pembesaran luas efektif serat dari 80 ke 130 μm².</p>
  <h4>Poin bahasan</h4><p>Koefisien non-linier γ berbanding terbalik terhadap A_eff; inti murni silika menekan hamburan Rayleigh sehingga rugi turun ke ~0,145–0,155 dB/km [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>A_eff ≈ 110–150 μm²; α ≈ 0,15 dB/km; γ ∝ 1/A_eff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δγ(dB) = 10·log₁₀(A_eff,baru / A_eff,lama). Prosedur: 1. Bandingkan rasio luas efektif. 2. Hitung pengurangan rugi per bentang. 3. Evaluasi kenaikan daya luncur optimum sebelum NLI dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan A_eff dari 80 μm² menjadi 130 μm² menurunkan koefisien γ sebesar 10·log₁₀(130/80) ≈ 2,1 dB, memungkinkan daya luncur naik 2,1 dB lebih tinggi dengan penalti non-linier yang sama. Latihan: hitung penghematan rugi total pada 80 km bila α turun dari 0,20 ke 0,15 dB/km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses tarik serat (fiber drawing) di menara pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi non-linier Bab 7 dengan inovasi material media transmisi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerentanan macrobending pada serat berluas efektif sangat besar saat digulung dalam baki repeater.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan jangka panjang, branching unit (BU), dan pengawasan jalur (C-OTDR)</h3></summary>
  <p><strong>Catatan:</strong> Standar keandalan 25 tahun tanpa gagal serta cara menemukan kerusakan kabel ribuan kilometer di dasar laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kegagalan FIT (Failures in Time) dan fungsi C-OTDR koheren.</p>
  <h4>Poin bahasan</h4><p>Sistem bawah laut menargetkan kurang dari 3 kali perbaikan komponen basah selama 25 tahun; Coherent OTDR (C-OTDR) memantau tiap bentang melalui jalur loopback di dalam repeater [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF; FIT (kegagalan per 10⁹ jam operasi); umur desain 25 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Probabilitas bertahan R(t) = exp(−λ·t). Prosedur: 1. Terapkan redundansi pompa laser di tiap repeater. 2. Lakukan pemantauan rutin redaman tiap bentang memakai C-OTDR. 3. Gunakan branching unit (BU) untuk menyambungkan cabang negara tanpa menghentikan jalur utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Seratus repeater berumur 25 tahun (≈ 219.000 jam) memerlukan tingkat kegagalan total di bawah ~100 FIT per repeater agar tetap memenuhi probabilitas kelangsungan hidup tinggi. Latihan: jelaskan mengapa sebagian besar gangguan kabel laut justru disebabkan jangkar kapal dan alat tangkap ikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hukum laut internasional (UNCLOS) untuk perbaikan kabel.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teknik transmisi titik-ke-titik menuju topologi jaringan optik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan OTDR konvensional satu arah dari pantai yang tidak bisa melewati isolator optik di dalam repeater.</p>
  </details>
  <details>
  <summary><h3>E. Equalisasi dinamis dan konfigurasi pita C/L transoseanik</h3></summary>
  <p><strong>Catatan:</strong> Penyeimbangan variasi musiman suhu dasar laut serta penyesuaian laju data adaptif (rate-adaptive).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat penggabungan gain-equalizing unit (GEU) dan modulasi PCS adaptif.</p>
  <h4>Poin bahasan</h4><p>Sinyal di dasar laut menghadapi fluktuasi daya kecil jangka panjang; sistem modern memantau Q-factor tiap kanal dan menyesuaikan entropi PCS agar kapasitas selalu optimal tanpa margin terbuang [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>GEU (Gain Equalizing Unit); margin aging 25 tahun; adaptasi entropi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas efektif = Σ R_b(SNR_i(t)). Prosedur: 1. Pasang GEU tiap ~10 repeater untuk mengoreksi kemiringan spektral. 2. Kalibrasi margin EOL (End of Life). 3. Aktifkan penyesuaian PCS dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mengurangi cadangan margin buta (fixed EOL margin) sebesar 1,5 dB melalui penyesuaian laju adaptif pada masa awal operasi (BOL), operator dapat memanen tambahan kapasitas 15–25% selama bertahun-tahun pertama. Latihan: sebutkan perbedaan antara kapasitas BOL dan EOL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permodelan bisnis penjualan spektrum (spectrum sharing) antar-konsorsium.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan transmisi fisik jarak ultra-jauh sebelum memasuki lapisan switching dan jaringan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang seluruh tautan berdasarkan kapasitas puncak hari pertama tanpa memperhitungkan penuaan pompa laser dan tambahan splice perbaikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Jaringan Optik Rekonfigurabel: ROADM dan Wavelength Selective Switch</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perutean panjang gelombang otomatis pada simpul jaringan metro dan tulang punggung menggunakan arsitektur ROADM, WSS, serta sifat CDC-G (Colorless, Directionless, Contentionless, Gridless).</p>
  <details>
  <summary><h3>A. Arsitektur Wavelength Selective Switch (WSS) berbasis LCoS</h3></summary>
  <p><strong>Catatan:</strong> Prinsip pengarahan fasa berbasis matriks kristal cair pada silikon untuk memilah spektrum fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja WSS 1×N dalam merutekan kanal DWDM atau Flex-Grid tanpa konversi O-E-O.</p>
  <h4>Poin bahasan</h4><p>WSS memisahkan panjang gelombang memakai kisi difraksi lalu membelokkan tiap pita frekuensi secara independen menggunakan hologram fasa pada chip LCoS [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi spektral LCoS (~6,25–12,5 GHz); derajat port N (1×9, 1×20, 1×32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Sudut difraksi θ_d dikendalikan periode kisi fasa Λ pada LCoS: sin(θ_d) = λ/Λ. Prosedur: 1. Demultipleks sinyal di domain spasial. 2. Terapkan pola fasa linier per pita kanal. 3. Recombine ke serat port tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>WSS berbasis LCoS dengan grid 12,5 GHz dapat membentuk kanal 75 GHz di satu port keluaran sekaligus merutekan kanal 37,5 GHz ke port lain secara bersamaan lewat perangkat lunak. Latihan: sebutkan satu keunggulan utama LCoS dibanding cermin MEMS pada WSS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara detail proses fabrikasi panel LCD/LCoS mikrodisplay.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok utama pembangunan node ROADM multi-derajat pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap WSS lama berbasis filter tetap mendukung saluran Flex-Grid superchannel.</p>
  </details>
  <details>
  <summary><h3>B. Topologi ROADM: Route-and-Select versus Broadcast-and-Select</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan rugi sisipan, isolasi crosstalk, dan skalabilitas node jaringan berderajat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi sisipan jalur through dan kebutuhan jumlah WSS untuk node derajat D.</p>
  <h4>Poin bahasan</h4><p>Broadcast-and-Select memakai splitter 1×D di sisi masuk dan WSS D×1 di sisi keluar; Route-and-Select mengganti splitter dengan WSS sehingga menekan rugi dan crosstalk [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat node D; IL_split = 10·log₁₀(D); jumlah WSS = 2D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rugi jalur Broadcast = IL_split(D) + IL_WSS; Rugi Route-and-Select = 2·IL_WSS. Prosedur: 1. Tentukan derajat node D (jumlah arah serat). 2. Bandingkan rugi pada D ≥ 8. 3. Pilih arsitektur sesuai anggaran OSNR.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada node berderajat D = 16, splitter 1×16 menambah rugi intrinsik 12 dB ditambah ~6 dB WSS (= 18 dB), sedangkan arsitektur Route-and-Select hanya sekitar 2 × 6 = 12 dB serta mengisolasi kebocoran lebih baik. Latihan: hitung IL_split untuk D = 8.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain rak dan catu daya sasis node vendor tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep isolasi intraband crosstalk dari Bab 4D ke perangkat switching jaringan.</p>
  <h4>Kesalahan umum</h4><p>Memilih arsitektur Broadcast-and-Select pada hub tulang punggung berderajat D ≥ 12 yang memboroskan daya penguatan.</p>
  </details>
  <details>
  <summary><h3>C. Fitur CDC-G: Colorless, Directionless, Contentionless, dan Gridless</h3></summary>
  <p><strong>Catatan:</strong> Empat syarat otomasi penuh pada port add/drop ROADM untuk jaringan dinamis terprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan masing-masing dari keempat sifat CDC-G dan manfaat operasionalnya.</p>
  <h4>Poin bahasan</h4><p>Colorless membebaskan port dari λ tetap; Directionless memungkinkan rute ke semua arah D; Contentionless mengizinkan dua λ sama keluar ke arah berbeda; Gridless mendukung Flex-Grid [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Multicast Switch (MCS); port add/drop lokal; blokir kontensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Pada MCS N×M, setiap transponder dapat terhubung ke salah satu dari N arah tanpa bentrok panjang gelombang. Prosedur: 1. Verifikasi ketiadaan batasan panjang gelombang port. 2. Evaluasi rugi pemisah MCS. 3. Aktifkan kontrol SDN.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa sifat Contentionless, dua sinyal dari dua kota berbeda yang kebetulan memakai panjang gelombang 1.550,12 nm tidak dapat dijatuhkan (drop) ke blok bank add/drop yang sama secara bersamaan. Latihan: mengapa MCS membutuhkan array penguat EDFA kompak di sisi add/drop?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol manajemen NETCONF/YANG tingkat detail.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan infrastruktur fisik untuk jaringan optik elastis (EON) dan kontrol SDN.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ROADM Colorless–Directionless (CD) biasa dengan arsitektur Contentionless penuh.</p>
  </details>
  <details>
  <summary><h3>D. Penyempitan pita lewat (passband narrowing) akibat kaskade filter ROADM</h3></summary>
  <p><strong>Catatan:</strong> Dampak penyaringan berulang saat sinyal melewati 10–20 simpul ROADM di sepanjang rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pita efektif setelah N filter Gauss identik disusun seri.</p>
  <h4>Poin bahasan</h4><p>Setiap kali sinyal melewati filter WSS, tepi spektrum terpotong tipis sehingga lebar pita efektif menyempit sebanding dengan 1/√N untuk profil Gauss (lebih baik pada super-Gauss) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>BW_eff(N) = BW_1 / √N (profil Gauss); orde super-Gauss m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Untuk profil Gauss, BW_N = BW_1 / √N; untuk super-Gauss orde 4, penyempitan jauh lebih lambat. Prosedur: 1. Tentukan jumlah maksimum hop ROADM. 2. Gunakan kurva filter flat-top (super-Gauss). 3. Beri margin spektrum Flex-Grid.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter Gauss tunggal selebar 50 GHz akan menyempit menjadi 50 / √16 = 12,5 GHz setelah 16 hop! Itulah sebabnya WSS LCoS modern dirancang dengan profil super-Gauss bertepi curam agar tetap aman melewati 15–20 hop. Latihan: hitung BW_eff setelah 9 hop Gauss.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi pra-kompensasi spektral di pemancar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas jumlah hop optik murni sebelum sinyal perlu diregenerasi (O-E-O).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kecocokan lebar pita kanal hanya pada satu node WSS tunggal tanpa mensimulasikan kaskade lintasan.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi Rute dan Panjang Gelombang (RWA / RSA) dasar</h3></summary>
  <p><strong>Catatan:</strong> Persoalan optimasi penetapan jalur fisik dan panjang gelombang bebas bentrok dalam jaringan WDM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kendala kontinuitas panjang gelombang (wavelength continuity) pada jaringan tanpa konverter λ.</p>
  <h4>Poin bahasan</h4><p>Jika node jaringan tidak memiliki konverter panjang gelombang, satu koneksi end-to-end harus menggunakan panjang gelombang (atau blok slot spektrum) yang sama di seluruh tautan [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala kontinuitas λ; kendala kedekatan (contiguity) untuk Flex-Grid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Optimasi meminimalkan probabilitas pemblokiran P_b atau indeks slot tertinggi. Prosedur: 1. Cari k-jalur terpendek di graf jaringan. 2. Temukan irisan spektrum kosong di semua tautan jalur. 3. Pilih metode First-Fit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tautan A–B hanya kosong pada slot 1–4 dan tautan B–C hanya kosong pada slot 3–6, koneksi selebar 3 slot terblokir oleh kendala kontinuitas–kedekatan walaupun masing-masing tautan masih cukup ruang. Latihan: sebutkan mengapa fragmentasi spektrum terjadi di Flex-Grid.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci formulasi Integer Linear Programming (ILP) skala besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lapisan optik fisik menuju protokol proteksi dan pemulihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fragmentasi spektrum saat membandingkan efisiensi utilisasi jaringan tetap vs elastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Protokol Transpor, Proteksi, dan Keandalan Jaringan Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembungkusan protokol Ethernet di atas jaringan optik, mekanisme proteksi jalur cepat ( kurang dari 50 ms), serta konsep kontrol terpusat Software-Defined Networking (SDN).</p>
  <details>
  <summary><h3>A. Pemetaan Ethernet (100GbE/400GbE/800GbE) ke dalam jaringan optik OTN</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan skema Generic Mapping Procedure (GMP) untuk membawa klien laju asinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan pemetaan bit-synchronous versus asynchronous GMP pada standar G.709.</p>
  <h4>Poin bahasan</h4><p>Standar IEEE 802.3 Ethernet (100G, 400G, 800G) menggunakan jam lokal terpisah; GMP memetakan byte klien secara elastis ke dalam wadah OPU/ODU dengan informasi jumlah byte C_m [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>GMP (Generic Mapping Procedure); overhead OPU/ODU; FlexO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rasio pemetaan C_m = floor((R_klien / R_server) × N_blok). Prosedur: 1. Indentifikasi laju nominal dan toleransi ppm klien. 2. Bungkus dengan GMP ke wadah OPU/ODU. 3. Terapkan enkapsulasi OTU/FlexO dengan FEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan toleransi jam Ethernet ±100 ppm, mekanisme GMP menyerap selisih kecepatan tersebut secara transparan tanpa membuang paket maupun menggandakan jam klien di sepanjang jalur. Latihan: sebutkan mengapa FlexO penting untuk antarmuka 400G dan 800G.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam format header IPv6 atau MPLS di atas Ethernet.</p>
  <h4>Keterkaitan</h4><p>Menyambung hierarki OTN Bab 2 dengan lapisan layanan paket modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh sinyal Ethernet dapat ditransportasikan langsung pada OTN tanpa mekanisme adaptasi laju GMP.</p>
  </details>
  <details>
  <summary><h3>B. Skema proteksi jalur optik: 1+1, 1:1, dan target pemulihan 50 ms</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan redundansi jalur penuh (dedicated) dan jalur berbagi (shared) saat serat putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketersediaan layanan (availability) dan waktu alih proteksi pada topologi cincin atau mesh.</p>
  <h4>Poin bahasan</h4><p>Proteksi 1+1 mengirim sinyal aktif ke dua jalur sekaligus (berbeda rute fisik) dan penerima memilih sinyal terbaik (bridge permanen) sehingga waktu alih di bawah 50 ms [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>A = MTBF / (MTBF + MTTR); target carrier-grade 99,999% ('five nines').</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Ketidaktersediaan (downtime) per tahun = (1 − A) × 525.600 menit. Prosedur: 1. Pastikan jalur utama dan cadangan tidak berbagi saluran pipa fisik (SRLG). 2. Ukur waktu deteksi LOS dan switching. 3. Verifikasi A_paralel = 1 − (1 − A_1)(1 − A_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Target ketersediaan 99,999% mengizinkan total waktu padam hanya 5,26 menit per tahun! Apabila satu jalur memiliki ketersediaan 99,9%, dua jalur independen 1+1 meningkat menjadi 1 − (0,001)² = 99,9999%. Latihan: hitung downtime tahunan untuk A = 99,95%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema restorasi mesh terdistribusi RSVP-TE secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga kontinuitas trafik telekomunikasi dan perbankan pada jaringan tulang punggung.</p>
  <h4>Kesalahan umum</h4><p>Memasang jalur utama dan jalur cadangan 1+1 di dalam satu gorong-gorong kabel yang sama (gagal SRLG).</p>
  </details>
  <details>
  <summary><h3>C. GMPLS dan evolusi ke Software-Defined Optical Networking (SDON)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan bidang data (data plane) dan bidang kendali (control plane) menggunakan protokol terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat arsitektur SDN terpusat untuk mengoptimalkan penggunaan spektrum dan daya.</p>
  <h4>Poin bahasan</h4><p>GMPLS menstandarkan pensinyalan terdistribusi (RSVP-TE/OSPF-TE), sementara SDN modern memanfaatkan pengontrol terpusat berbasis API terbuka seperti OpenConfig/TAPI dan gNMI [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Control plane vs Data plane; NETCONF/YANG; OpenConfig; gNMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Latensi penyediaan layanan turun dari hitungan minggu (manual) menjadi detik (terotomasi). Prosedur: 1. Kumpulkan telemetri Q/OSNR secara real-time. 2. Hitung ulang jalur saat terjadi degradasi. 3. Terapkan konfigurasi melalui RESTCONF/gNMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan telemetri streaming gNMI dari setiap transponder koheren, pengontrol SDN dapat mendeteksi penurunan OSNR bertahap sebelum ambang putus tercapai dan memindahkan trafik secara preventif. Latihan: sebutkan perbedaan peran TAPI dan OpenConfig.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas implementasi keamanan siber dan enkripsi TLS pada saluran kendali.</p>
  <h4>Keterkaitan</h4><p>Melengkapi otomasi perangkat keras ROADM CDC-G pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira protokol SDN langsung menggantikan kebutuhan peredaman fisik atau kompensasi dispersi di lapisan optik.</p>
  </details>
  <details>
  <summary><h3>D. Keamanan lapisan fisik optik: penyadapan serat dan enkripsi Layer-1</h3></summary>
  <p><strong>Catatan:</strong> Risiko penyadapan cahaya lewat pembengkokan makro (macrobending tap) dan perlindungan enkripsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa enkripsi MACsec/Layer-1 optik unggul pada efisiensi overhead dan latensi.</p>
  <h4>Poin bahasan</h4><p>Sinyal optik tanpa pelindung dapat disadap dengan membengkokkan serat agar sebagian kecil daya bocor ke detektor; enkripsi AES-256 pada lapisan OTN/Layer-1 melindungi seluruh muatan tanpa menambah overhead paket besar [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>AES-256-GCM; deteksi anomali daya ΔP (dB); latensi enkripsi (ns).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kebocoran 1% daya setara penurunan −0,044 dB pada jalur utama sehingga sulit dideteksi hanya dari pemantau daya biasa. Prosedur: 1. Gunakan enkripsi Layer-1 terintegrasi pada transponder. 2. Rotasi kunci secara berkala. 3. Pantau refleksi OTDR anomali.</p>
  <h4>Contoh &amp; latihan</h4><p>Enkripsi Layer-1 OTN mampu mengenkripsi aliran 100G/400G secara penuh pada kecepatan garis dengan tambahan latensi kurang dari ~50 ns—jauh lebih efisien dibanding enkripsi IPsec di lapisan atas. Latihan: mengapa deteksi jatuh daya 0,1 dB saja tidak cukup menjamin ketiadaan penyadapan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi kunci kuantum (QKD) secara mendalam; lihat Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menambah lapisan pertahanan pada protokol transpor optik perusahaan dan pemerintahan.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan asumsi keliru bahwa serat optik mustahil disadap karena tidak memancarkan gelombang radio.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan kinerja optik (OPM) dan pemeliharaan prediktif</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan Optical Performance Monitoring dan data DSP untuk mencegah gangguan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan parameter kesehatan optik tingkat saluran (daya, OSNR, panjang gelombang, CD, PMD).</p>
  <h4>Poin bahasan</h4><p>OPM mengukur spektrum daya per kanal dan OSNR secara berkala, sedangkan DSP koheren menyediakan data kontinu pre-FEC BER, DGD, dan kemiringan daya tanpa menghentikan trafik [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-FEC BER; OSNR; Δλ_drift (pm); Q-margin (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Q_margin = Q_ukur − Q_ambang_FEC. Prosedur: 1. Catat tren harian pre-FEC BER dan DGD. 2. Atur peringatan dini saat Q_margin mendekati 1,5 dB. 3. Jadwalkan pembersihan konektor sebelum outage.</p>
  <h4>Contoh &amp; latihan</h4><p>Tren kenaikan lambat rugi sisipan sebesar 0,05 dB/bulan pada satu bentang metro sering menandakan masuknya air atau tekanan mekanis di kotak sambungan (closure) jauh sebelum kabel benar-benar putus. Latihan: sebutkan dua parameter DSP yang berubah cepat saat terjadi gangguan mekanis tiang udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data deret waktu untuk operasi jaringan NOC.</p>
  <h4>Keterkaitan</h4><p>Menutup blok jaringan transpor inti sebelum memasuki multiplexing akses Bab 14 dan SDM Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menunggu alarm putus total (LOS) berbunyi alih-alih memanfaatkan penurunan Q-margin untuk perawatan preventif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Space-Division Multiplexing (SDM) dan Serat Optik Generasi Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas upaya menembus batas kapasitas Shannon satu mode serat tunggal melalui multiplexing ruang: Multi-Core Fiber (MCF), Few-Mode Fiber (FMF), serta Hollow-Core Fiber (HCF).</p>
  <details>
  <summary><h3>A. Motivasi kapasitas crunch dan arsitektur Multi-Core Fiber (MCF)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan banyak inti serat independen dalam satu selubung kaca bersama untuk melipatgandakan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara kerapatan inti, diameter cladding, dan crosstalk antar-inti (XT).</p>
  <h4>Poin bahasan</h4><p>MCF uncoupled menjarakkan inti cukup jauh (pitch ~30–45 μm) agar crosstalk rendah, sedangkan MCF coupled mengizinkan pencampuran sinyal lalu memisahkannya memakai MIMO DSP [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_core (4, 7, 12, 19 inti); pitch Λ (μm); XT (dB per km); diameter cladding (125–250 μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas_MCF = N_core × Kapasitas_SMF (pada XT rendah). Prosedur: 1. Pilih jumlah inti dan tata letak (mis. 4-core dalam cladding standar 125 μm). 2. Evaluasi tambahan trench berindeks rendah guna menekan XT. 3. Uji kekuatan mekanis lenturan.</p>
  <h4>Contoh &amp; latihan</h4><p>MCF 4-inti berdiameter cladding standar 125 μm kompatibel dengan peralatan splice dan kabel eksisting sekaligus melipatgandakan kapasitas per helai serat sebesar 4× dengan crosstalk di bawah −30 dB per 100 km. Latihan: mengapa menaikkan diameter cladding di atas 200 μm menurunkan keandalan mekanis serat?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimia doping preform multi-lubang pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan strategi SDM kabel bawah laut Bab 10 menjadi serat tunggal berkerapatan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menambah jumlah inti tanpa menambahkan trench pembatas sehingga crosstalk antar-inti merusak sinyal pada jarak jauh.</p>
  </details>
  <details>
  <summary><h3>B. Few-Mode Fiber (FMF) dan kompleksitas equalizer MIMO</h3></summary>
  <p><strong>Catatan:</strong> Transmisi menggunakan beberapa mode spasial (LP₀₁, LP₁₁ₐ, LP₁₁b, LP₂₁) secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah mode spasial dan ukuran matriks equalizer MIMO yang diperlukan di penerima.</p>
  <h4>Poin bahasan</h4><p>Kopling mode acak sepanjang serat menyebabkan seluruh mode saling bercampur; penerima koheren harus mengoperasikan matriks MIMO berukuran 2M × 2M (faktor 2 untuk polarisasi) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>M mode spasial; ukuran matriks MIMO = (2M) × (2M); DMGD (ps/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kompleksitas perkalian MIMO tumbuh sebanding (2M)² × N_tap. Prosedur: 1. Hitung frekuensi ternormalisasi V untuk memastikan jumlah mode M. 2. Minimalkan Differential Mode Group Delay (DMGD). 3. Evaluasi beban daya DSP.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk FMF 3-mode (LP₀₁ dan dua degenerasi LP₁₁, sehingga M = 3 mode spasial / 6 saluran polarisasi-mode), dibutuhkan equalizer MIMO 6×6 yang membutuhkan 9× lebih banyak filter dibanding sistem DP tunggal 2×2. Latihan: hitung ukuran matriks MIMO untuk 6 mode spasial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengenalan mode menggunakan Phase Plate (MPLC).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding konseptual terhadap arsitektur MCF uncoupled pada Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan konsumsi daya silikon DSP akibat pelebaran nilai DMGD pada jarak panjang.</p>
  </details>
  <details>
  <summary><h3>C. Hollow-Core Fiber (HCF) dan transmisi berlatensi ultra-rendah</h3></summary>
  <p><strong>Catatan:</strong> Memandu cahaya di udara bukan kaca untuk memotong latensi hingga 31% dan menghilangkan efek Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan waktu tempuh sinyal pada HCF dibanding SMF silika standar.</p>
  <h4>Poin bahasan</h4><p>Karena indeks bias udara n ≈ 1,00 lebih rendah dari kaca silika (n_g ≈ 1,468), kecepatan grup cahaya di dalam serat inti berongga mendekati c (~299.792 km/s vs ~204.350 km/s) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>v_g(SMF) ≈ c/1,468 ≈ 204.000 km/s (4,9 μs/km); v_g(HCF) ≈ c (3,34 μs/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Penghematan latensi = (n_g,SMF − n_g,HCF) × L / c. Prosedur: 1. Hitung waktu tempuh pada kedua jenis serat. 2. Bandingkan selisih satu arah vs bolak-balik (RTT). 3. Evaluasi rugi sisipan HCF terkini (~0,1–0,2 dB/km).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak 1.000 km satu arah, waktu tempuh SMF adalah ~4,90 ms sedangkan HCF hanya ~3,34 ms—hemat ~1,56 ms satu arah atau ~3,1 ms bolak-balik (RTT), sangat bernilai bagi pusat data AI dan perdagangan finansial. Latihan: hitung penghematan RTT pada jarak 300 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara mendalam desain mikrostruktur antiresonant tubular HCF.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas fundamental fisika propagasi dengan tren masa depan jaringan interkoneksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira keuntungan utama HCF hanya latensi, padahal ketiadaan non-linieritas Kerr silika juga menaikkan kapasitas daya optik.</p>
  </details>
  <details>
  <summary><h3>D. Fan-in/Fan-out (FIFO) dan penguat Multi-Core EDFA</h3></summary>
  <p><strong>Catatan:</strong> Tantangan praktis penyambungan banyak inti MCF ke serat tunggal standar dan penguatan bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja komponen FIFO dan penguat cladding-pumped MC-EDFA.</p>
  <h4>Poin bahasan</h4><p>Komponen FIFO menjembatani konektor MCF ke array SMF biasa dengan rugi rendah; MC-EDFA memompa seluruh inti erbium menggunakan satu laser pompa multimode di cladding bersama demi menghemat daya listrik [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>IL_FIFO (dB); efisiensi pompa cladding-pumped; splice loss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Penghematan daya MC-EDFA berasal dari pembagian panas/daya kendali pompa dan TEC antar N inti. Prosedur: 1. Ukur rugi sisipan dan crosstalk konektor FIFO. 2. Pastikan orientasi sudut putar inti presisi saat fusion splicing MCF. 3. Monitor pemerataan gain lintas inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Fusion splicing serat MCF membutuhkan penyelarasan sumbu putar sudut (rotational alignment) presisi di bawah 1° agar ketujuh inti tepat bertumpuk tanpa lonjakan rugi atau crosstalk. Latihan: sebutkan mengapa penguat core-pumped terpisah kurang hemat ruang dibanding cladding-pumped.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain laser pompa multimode 976 nm daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi realisasi ekosistem perangkat keras jaringan berbasis SDM.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kabel MCF dapat disambung langsung memakai mesin fusion splicer SMF standar tanpa pembaruan perangkat lunak penyelarasan.</p>
  </details>
  <details>
  <summary><h3>E. Mode-Dependent Loss (MDL) dan batas kapasitas sistem SDM</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ketidakseimbangan rugi antar-mode secara permanen menurunkan kapasitas sistem FMF/MCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dampak DMD/DMGD (dapat dibalik DSP) terhadap MDL (menurunkan SNR tak terbalik).</p>
  <h4>Poin bahasan</h4><p>DMGD dan kopling mode uniter dapat dipulihkan secara sempurna oleh MIMO DSP, namun Mode-Dependent Loss (MDL) menurunkan kapasitas Shannon rata-rata secara ireversibel [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>MDL (dB) = 10·log₁₀(λ_max / λ_min) nilai eigen matriks kanal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Penalti kapasitas tumbuh cepat saat MDL kumulatif melampaui 3–6 dB. Prosedur: 1. Ukur variasi rugi antar-mode pada tiap komponen (switch, splice, penguat). 2. Rancang penguat FMF/MCF dengan pemerataan gain per mode. 3. Pantau nilai eigen matriks MIMO.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila setiap penguat FMF memiliki MDL 0,5 dB, penumpukan tak terkendali lintas puluhan bentang dapat menyebabkan beberapa mode mati tenggelam di dalam derau sementara mode lain masih kuat. Latihan: jelaskan mengapa MDL merusak ortogonalitas matriks uniter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar matriks acak Wishart untuk distribusi statistik MDL penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan SDM menuju sistem jaringan akses pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penalti DMD dengan MDL dan berharap DSP mampu mengembalikan informasi yang sudah hilang terserap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Jaringan Akses Optik Pasif (PON) dan Arsitektur FTTH</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyediaan pita lebar serat langsung ke rumah dan gedung (FTTH) menggunakan topologi point-to-multipoint pasif, standar GPON/XGS-PON/50G-PON, serta mekanisme DBA.</p>
  <details>
  <summary><h3>A. Topologi Point-to-Multipoint (P2MP) dan anggaran rugi ODN</h3></summary>
  <p><strong>Catatan:</strong> Pembagian satu helai serat pengumpan dari OLT ke 32–64 pelanggan (ONT/ONU) memakai splitter pasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi sisipan pembagi optik 1:N dan anggaran daya kelas B+/C+/N1.</p>
  <h4>Poin bahasan</h4><p>Optical Distribution Network (ODN) bersifat pasif penuh (tanpa listrik di jalan); rugi pembagi ideal adalah 10·log₁₀(N) ditambah rugi berlebih ~0,5–1 dB per tingkat [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>IL_1:32 ≈ 16,5–17,5 dB; IL_1:64 ≈ 20–21 dB; Kelas B+ = 28 dB; C+ = 32 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: IL_total = IL_splitter + α·L + IL_konektor + IL_splice. Prosedur: 1. Hitung rugi pembagi 1:N. 2. Tambahkan rugi serat pada λ terburuk (biasanya 1.310/1.270 nm). 3. Bandingkan terhadap kelas anggaran daya OLT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ODN pembagi 1:64 (~20,5 dB) sepanjang 15 km pada 1.270 nm (0,35 dB/km = 5,25 dB) dengan rugi konektor/splice 3 dB, total rugi mencapai 28,75 dB—memerlukan kelas optik C+ (32 dB), bukan B+ (28 dB). Latihan: hitung total rugi bila rasio pembagi diturunkan ke 1:32.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode penggalian parit atau tiang distribusi kabel udara FTTH.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan multiplexing waktu (TDMA) dan panjang gelombang (WDM) dalam skala konsumen massal.</p>
  <h4>Kesalahan umum</h4><p>Menghitung anggaran daya hanya menggunakan rasio pembagi ideal 15 dB untuk 1:32 tanpa rugi berlebih dan konektor.</p>
  </details>
  <details>
  <summary><h3>B. Rencana panjang gelombang standar: GPON, XGS-PON, dan koeksistensi WDM</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana banyak generasi PON hidup berdampingan pada satu serat yang sama tanpa bentrok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pita panjang gelombang upstream/downstream untuk GPON dan XGS-PON.</p>
  <h4>Poin bahasan</h4><p>GPON memakai 1.490 nm (DS) dan 1.310 nm (US); XGS-PON memakai 1.577 nm (DS) dan 1.270 nm (US); keduanya dipisahkan filter WDM coexistence element (CEx) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>GPON: 2,488/1,244 Gbps; XGS-PON: 9,953/9,953 Gbps; 50G-PON.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Pemisahan spektral = min|λ_i − λ_j| antar-layanan. Prosedur: 1. Verifikasi pita panjang gelombang tiap generasi. 2. Pasang filter CEx di kantor sentral (CO). 3. Pasang filter penolak di ONT pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan 1.577 nm (DS) dan 1.270 nm (US) pada XGS-PON sengaja menghindari pita 1.490/1.310 nm milik GPON serta pita 1.550 nm milik overlay video RF lama. Latihan: sebutkan manfaat bisnis koeksistensi WDM bagi operator saat memigrasi pelanggan bertahap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian EPON/10G-EPON dari IEEE secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori filter WDM Bab 4 ke perangkat jaringan akses nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan atenuasi serat yang lebih tinggi di 1.270 nm (pita O pendek) saat memverifikasi anggaran daya XGS-PON.</p>
  </details>
  <details>
  <summary><h3>C. Arah hulu TDMA, ranging, dan Dynamic Bandwidth Allocation (DBA)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tabrakan pulsa upstream dari puluhan ONT yang berada pada jarak berbeda ke OLT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur ranging (pengukuran RTT) dan penjadwalan burst-mode TDM.</p>
  <h4>Poin bahasan</h4><p>Di arah hilir, OLT menyiarkan data (broadcast); di arah hulu, puluhan ONT mengirim dalam slot waktu TDMA terjadwal setelah OLT mengukur waktu tunda tempuh (ranging) masing-masing ONT [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>RTT = 2·L·n_g / c; guard time (ns); T-CONT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Waktu tunda equalisasi D_i = RTT_max − RTT_i. Prosedur: 1. Ukur RTT tiap ONT saat registrasi awal. 2. Tetapkan penundaan equalisasi agar semua pulsa tiba di OLT tepat pada slotnya. 3. Jalankan DBA untuk mengalokasikan bandwidth sesuai kebutuhan antrean.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua ONT berjarak 2 km dan 18 km dari OLT memiliki selisih jarak 16 km (ΔRTT ≈ 16 × 9,8 μs ≈ 157 μs); tanpa kompensasi ranging, paket keduanya pasti bertabrakan di splitter pasif! Latihan: hitung RTT untuk ONT berjarak 20 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur pesan OMCI pengelolaan perangkat pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip TDM Bab 2 dalam mode burst (tidak kontinu) di jaringan akses.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penerima optik mode kontinu biasa di OLT yang tidak mampu mengunci amplitudo berubah-ubah tiap burst ONT.</p>
  </details>
  <details>
  <summary><h3>D. Keamanan dan enkripsi AES pada broadcast arah hilir PON</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pelanggan tetangga mengintip data broadcast yang diterima bersama di semua ONT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa enkripsi downstream wajib di PON dan mekanisme pertukaran kunci unik.</p>
  <h4>Poin bahasan</h4><p>Karena splitter pasif meneruskan sinyal downstream ke seluruh rumah, setiap ONT secara fisik menerima paket milik tetangganya; enkripsi AES-128 per-ONT memastikan hanya pemilik sah yang dapat mendekripsinya [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>AES-128 CTR; kunci enkripsi per-ONU-ID; isolasi port.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur: 1. Registrasi dan autentikasi nomor seri/kunci ONT. 2. Kirim kunci AES unik per arah hulu yang terisolasi. 3. Enkripsi setiap payload GEM/XGEM arah hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal arah hulu secara alami lebih sulit disadap oleh sesama pelanggan karena sifat direksional splitter pasif hanya mengarahkan cahaya ke OLT, namun enkripsi upstream opsional juga ditambahkan pada standar XGS-PON terbaru. Latihan: sebutkan risiko jika fitur enkripsi AES di OLT dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas autentikasi 802.1X pada jaringan LAN rumah di belakang ONT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif keamanan jaringan optik dari Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan serat optik di rumah otomatis menjamin privasi tanpa enkripsi downstream pada topologi P2MP.</p>
  </details>
  <details>
  <summary><h3>E. Evolusi menuju 50G-PON dan WDM-PON untuk fronthaul 5G/6G</h3></summary>
  <p><strong>Catatan:</strong> Tuntutan kapasitas tinggi dan latensi rendah bagi menara seluler modern (xHaul).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off kapasitas dan latensi antara TDM-PON kecepatan tinggi dan WDM-PON.</p>
  <h4>Poin bahasan</h4><p>Standar ITU-T G.9804 (50G-PON) menggunakan modulasi DSP dan LDPC FEC untuk mencapai 50 Gbps bersama; WDM-PON memberi panjang gelombang khusus bagi tiap seluler tanpa persaingan slot waktu TDMA [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>50G-PON; latensi fronthaul  kurang dari  100 μs; WDM-PON dedicated λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Latensi total = t_prop + t_DBA + t_FEC + t_proses. Prosedur: 1. Evaluasi batas latensi eCPRI fronthaul. 2. Pilih antara cooperative DBA pada TDM-PON atau λ khusus pada WDM-PON. 3. Verifikasi kebutuhan laser tunable murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fronthaul 5G berjarak 10 km (waktu rambat ~49 μs), overhead penjadwalan DBA konvensional yang mencapai ratusan mikrodetik harus ditekan melalui cooperative DBA atau diganti dengan WDM-PON berlatensi deterministik. Latihan: hitung sisa anggaran waktu proses jika batas total 100 μs.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara detail pembagian fungsional radio unit (O-RU/O-DU) 3GPP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem komunikasi optik menuju ekosistem seluler masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan TDM-PON ber-DBA standar perumahan langsung ke trafik fronthaul 5G tanpa menyesuaikan batas latensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Optical Packet Switching (OPS), Burst Switching (OBS), dan Pusat Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran switching optik bergranularitas halus di pusat data hiperskala serta tantangan ketiadaan memori RAM optik murni.</p>
  <details>
  <summary><h3>A. Ketiadaan RAM optik dan peran Fiber Delay Line (FDL)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa switching paket optik penuh sulit bersaing dengan switch ASIC elektrik di pusat data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang serat FDL yang diperlukan untuk menahan satu paket optik selama beberapa mikrodetik.</p>
  <h4>Poin bahasan</h4><p>Tidak ada padanan SRAM untuk foton; penundaan paket hanya bisa dilakukan sementara menggunakan gulungan Fiber Delay Line (FDL) sepanjang r = c·Δt / n_g [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>L_FDL = (c / n_g)·Δt; v_g ≈ 2×10⁸ m/s (200 m per μs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: L_FDL = 200 m × Δt[μs]. Prosedur: 1. Tentukan durasi penundaan paket Δt. 2. Kalikan dengan 200 m/μs. 3. Evaluasi ukuran fisik gulungan dan rugi sisipan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menunda paket Ethernet 1.500 byte (12.000 bit) pada laju 10 Gbps (durasi 1,2 μs), dibutuhkan gulungan serat FDL sepanjang 240 meter—menjadikan buffer ratusan paket secara optik sangat tidak praktis! Latihan: hitung L_FDL untuk menunda paket 10 μs.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas eksperimen slow-light berbasis EIT atau resonator mikro sebagai memori.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa industri memilih Optical Circuit Switching (OCS) dan elektronik hibrid.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penundaan paket ratusan mikrodetik bisa ditangani dengan mudah di dalam chip fotonik kecil.</p>
  </details>
  <details>
  <summary><h3>B. Optical Burst Switching (OBS) dan pemisahan bidang kontrol</h3></summary>
  <p><strong>Catatan:</strong> Pengiriman paket kendali (BHP) mendahului kumpulan burst data untuk menyiapkan sakelar lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan protokol Just-Enough-Time (JET) dalam mengurangi waktu tunggu tanpa buffer optik.</p>
  <h4>Poin bahasan</h4><p>Dalam OBS, Burst Header Packet (BHP) dikirim pada panjang gelombang kendali khusus dengan selisih waktu offset agar sakelar di sepanjang rute sudah terpasang saat burst data tiba [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_offset ≥ N_hop × t_proc_switch; probabilitas blokir burst P_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: t_offset = Σ (t_proc,i + t_sw,i). Prosedur: 1. Agregasikan paket IP di tepi jaringan menjadi satu burst. 2. Kirim BHP mendahului sebesar t_offset. 3. Bebaskan jalur setelah durasi burst berakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika terdapat 5 node di jalur dengan waktu proses header 1 μs dan waktu alih sakelar 2 μs per node, BHP harus dikirim minimal 15 μs lebih awal sebelum burst data dilepaskan. Latihan: sebutkan dampak jika dua burst dari sumber berbeda bertabrakan di node tengah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi antrean Erlang-B skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual antara OPS ideal dan OCS praktis.</p>
  <h4>Kesalahan umum</h4><p>Merancang t_offset terlalu kecil sehingga burst data tiba ketika sakelar optik masih dalam kondisi transisi.</p>
  </details>
  <details>
  <summary><h3>C. Topologi pusat data optik modern: Leaf-Spine dan OCS</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan sakelar optik cepat-sedang untuk rekonfigurasi klaster komputasi AI dan big data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung manfaat pengurangan konsumsi daya dan peniadaan konversi O-E-O di tingkat tulang punggung.</p>
  <h4>Poin bahasan</h4><p>Pusat data modern menggunakan arsitektur Leaf-Spine elektrik untuk trafik paket pendek dan menambahkan lapisan OCS di atasnya untuk aliran gajah (elephant flows) berdurasi lama [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi Clos/Leaf-Spine; elephant vs mice flows; daya/port OCS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rasio daya = P_OCS / P_elektrik. Prosedur: 1. Pisahkan trafik pendek (mice) ke switch elektrik. 2. Arahkan aliran sinkronisasi model AI besar (elephant) melalui jalur OCS optik. 3. Ukur penghematan daya total.</p>
  <h4>Contoh &amp; latihan</h4><p>Sakelar optik MEMS 3D berkapasitas 300×300 port biasanya hanya menyerap beberapa watt hingga puluhan watt total, jauh lebih rendah dibanding switch ASIC elektrik berkecepatan sama yang menyerap ribuan watt. Latihan: mengapa aliran TCP berdurasi 100 μs tidak cocok diarahkan ke OCS berwaktu alih 10 ms?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma penjadwalan trafik terdistribusi perangkat lunak klaster AI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem komunikasi serat optik dengan arsitektur pusat data pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggantian total switch elektrik Leaf-Spine dengan OCS MEMS untuk seluruh jenis paket acak.</p>
  </details>
  <details>
  <summary><h3>D. Interkoneksi intra-rak dan transceiver jarak pendek (AOC, SR4, DR4)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan media optik multimode (850 nm VCSEL) versus single-mode (1.310 nm) di dalam ruang server.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jangkauan, biaya laser, dan konsumsi daya antara SR8/AOC dan DR8/FR4.</p>
  <h4>Poin bahasan</h4><p>Pada jarak hingga 50–100 m di dalam rak, VCSEL 850 nm pada serat OM4/OM5 tetap sangat hemat biaya; di atas 100 m hingga 2 km, silikon fotonik 1.310 nm pada SMF-28 mendominasi [S-2][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>OM4/OM5 (850 nm, MMF); SMF-28 (1.310 nm, DR4/FR4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Pilih MMF jika L ≤ 100 m dan biaya paling rendah; pilih SMF jika L  lebih dari  100 m atau memerlukan upgrade laju jangka panjang. Prosedur: 1. Ukur jarak kabel terpanjang. 2. Hitung anggaran daya VCSEL vs laser DFB. 3. Evaluasi kepadatan kabel MPO.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transceiver 800G-SR8 (8×100G VCSEL MMF) dapat mencapai ~100 m pada OM4 dengan biaya lebih murah daripada DR8 SMF, namun tidak bisa diperpanjang ke 500 m untuk menghubungkan antar-gedung pusat data. Latihan: sebutkan alasan keterbatasan jarak MMF pada laju 100G/jalur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol pengkabelan tembaga pasif DAC (Direct Attach Copper).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum jarak komunikasi optik dari 1 meter hingga 10.000 kilometer.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel serat multimode OM3 untuk sambungan 100G/jalur sepanjang 500 m yang memicu dispersi modal berat.</p>
  </details>
  <details>
  <summary><h3>E. Standar IEEE 802.3 Ethernet optik: dari 100G hingga 1,6T</h3></summary>
  <p><strong>Catatan:</strong> Evolusi laju jalur fisik per serat dan jumlah jalur paralel pada standar Ethernet modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah jalur dan panjang gelombang untuk berbagai varian 400G, 800G, dan 1,6T Ethernet.</p>
  <h4>Poin bahasan</h4><p>Varian standar mencakup paralel serat (-DR4, -DR8) dan WDM dalam satu serat (-FR4, -LR4) dengan evolusi laju per jalur dari 25G → 50G → 100G → 200G PAM4 [S-2][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>400G-FR4 (4×100G CWDM); 800G-DR8 (8×100G paralel); 1,6T (8×200G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas = N_lane × R_lane. Prosedur: 1. Tentukan jenis serat (MMF vs SMF) dan jumlah helai tersedia. 2. Pilih format paralel atau WDM. 3. Verifikasi dukungan FEC KP4 dan anggaran daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Peralihan dari 400G-FR4 (4×100G PAM4) menuju 800G-FR4 (4×200G PAM4) memungkinkan operator menggandakan kapasitas tanpa mengganti infrastruktur serat tunggal eksisting di ruang server. Latihan: bandingkan jumlah helai serat yang dibutuhkan 800G-DR8 vs 800G-FR4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail sublayer MAC/PCS IEEE 802.3 selain kaitannya dengan laju jalur fisik.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan jaringan pusat data sebelum memasuki komunikasi optik bebas-ruang dan hibrid Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan konektor MPO-16 (paralel) versus duplex LC (WDM) saat merancang patch panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Komunikasi Optik Nirkabel (FSO) dan Integrasi Hibrid Serat–RF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perpanjangan jaringan serat optik melalui media udara (Free-Space Optics), Radio-over-Fiber (RoF), serta jaringan terintegrasi hibrid serat–nirkabel.</p>
  <details>
  <summary><h3>A. Free-Space Optics (FSO) dan persamaan tautan optik atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Pengiriman berkas laser langsung melalui atmosfer untuk menjembatani celah jaringan serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi geometris berkas dan atenuasi kabut pada tautan FSO jarak beberapa kilometer.</p>
  <h4>Poin bahasan</h4><p>FSO menawarkan kapasitas tinggi bebas lisensi spektrum, tetapi sangat rentan terhadap kabut tebal (atenuasi dapat melampaui 100 dB/km) dan turbulensi udara (scintillation) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_RX = P_TX · (D_RX / (D_TX + θ_div·L))² · exp(−γ_atm·L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rugi geometris L_geo = 20·log₁₀((D_TX + θ_div·L)/D_RX). Prosedur: 1. Hitung diameter berkas di penerima. 2. Tambahkan rugi cuaca/kabut berdasarkan data jarak pandang. 3. Siapkan tautan cadangan RF/serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan θ_div = 1 mrad, D_TX = 5 cm, dan L = 2 km, berkas melebar menjadi 2,05 m; bila lensa penerima berdiameter D_RX = 20 cm, rugi geometris saja sudah mencapai 20·log₁₀(2,05/0,20) ≈ 20,2 dB! Latihan: hitung ulang rugi geometris jika D_RX diperbesar menjadi 40 cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komunikasi laser satelit antar-orbit (ISL) secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan tautan titik-ke-titik di luar panduan gelombang fisik kaca.</p>
  <h4>Kesalahan umum</h4><p>Merancang tautan FSO jarak jauh hanya berdasarkan cuaca cerah tanpa memperhitungkan kabut musiman.</p>
  </details>
  <details>
  <summary><h3>B. Radio-over-Fiber (RoF) untuk distribusi antena 5G/6G</h3></summary>
  <p><strong>Catatan:</strong> Modulasi sinyal RF gelombang milimeter langsung ke atas pembawa cahaya untuk dikirim lewat serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan analog RoF dalam menyederhanakan unit antena jarak jauh (RAU).</p>
  <h4>Poin bahasan</h4><p>A-RoF mengirim sinyal RF analog langsung di atas serat optik berrugi sangat rendah (0,2 dB/km dibanding kabel koaksial ratusan dB/km di mmWave) sehingga pemrosesan berat dipusatkan di CO [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>SFDR (Spurious-Free Dynamic Range, dB·Hz^(2/3)); NF_link; G_link.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: SFDR = (2/3)·(IIP3 − P_noise). Prosedur: 1. Pilih modulator linier (MZM pada quadrature bias). 2. Evaluasi rugi konversi E/O dan O/E. 3. Pastikan SFDR memenuhi standar linearitas sinyal nirkabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengirim sinyal 28 GHz melalui kabel koaksial akan mengalami rugi ekstrem dalam beberapa meter, sedangkan lewat serat optik jarak 10 km hanya melemah ~2 dB optik (~4 dB elektrik). Latihan: mengapa dispersi kromatik memicu power fading periodik pada sinyal DSB RoF?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur antena phased array RF di sisi pemancar seluler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem komunikasi optik Bab 1–4 dengan jaringan akses seluler modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modulasi double-sideband (DSB) RoF pada serat jarak jauh tanpa memeriksa frekuensi RF yang mengalami fading nol.</p>
  </details>
  <details>
  <summary><h3>C. Photonic generation of microwave dan sinyal terahertz</h3></summary>
  <p><strong>Catatan:</strong> Pembangkitan sinyal RF frekuensi sangat tinggi dengan mencampur dua garis laser pada fotodioda cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi beat yang dihasilkan oleh interferensi dua laser berjarak Δλ.</p>
  <h4>Poin bahasan</h4><p>Heterodyning dua laser berjarak frekuensi f₁ − f₂ pada fotodioda UTC-PD menghasilkan arus gelombang kontinu tepat pada frekuensi f_RF = |f₁ − f₂| tanpa batas elektronik osilator lokal [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>f_RF = c·Δλ / λ²; linewidth selisih fasa laser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Δν = (c / λ²)·Δλ. Prosedur: 1. Kunci selisih frekuensi dua laser (optical phase lock / comb). 2. Arahkan ke fotodioda pita lebar. 3. Pantau derau fasa sinyal RF keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua laser di sekitar 1.550 nm yang terpisah hanya Δλ = 0,8 nm akan menghasilkan frekuensi beat f_RF ≈ 100 GHz (pita W gelombang milimeter)! Latihan: hitung Δλ untuk membangkitkan sinyal sub-terahertz 300 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi fisika piranti fotodioda UTC secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika fotonika dengan kebutuhan komunikasi nirkabel 6G.</p>
  <h4>Kesalahan umum</h4><p>Mencampur dua laser DFB bebas tanpa penguncian fasa lalu mengharapkan derau fasa gelombang milimeter stabil.</p>
  </details>
  <details>
  <summary><h3>D. Interkoneksi hibrid optik–nirkabel untuk ketahanan bencana</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi jalur utama serat optik dengan cadangan otomatis RF/FSO saat terjadi gempa atau banjir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengalihan (failover) otomatis antara antarmuka optik dan nirkabel.</p>
  <h4>Poin bahasan</h4><p>Kabel serat bawah tanah rentan putus akibat longsor atau galian; integrasi node ganda (serat + RF gelombang mikro/FSO) memastikan komunikasi darurat tetap berjalan [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu alih failover; anggaran kapasitas cadangan; SLA darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Ketersediaan gabungan A_tot = 1 − (1 − A_serat)(1 − A_RF). Prosedur: 1. Tetapkan ambang deteksi putus serat. 2. Arahkan trafik prioritas tinggi (suara/kendali) ke tautan nirkabel. 3. Pulihkan otomatis ke serat setelah perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Walau tautan cadangan RF mungkin hanya menyediakan 10–20% kapasitas serat utama, mekanisme QoS dapat mengamankan 100% layanan kritikal rumah sakit dan pengendalian jaringan selama pemulihan kabel. Latihan: sebutkan satu faktor cuaca yang memengaruhi cadangan FSO lebih parah dibanding RF 6 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur tanggap darurat organisasi kebencanaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keandalan jaringan optik Bab 12B di luar redundansi serat semata.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan dua jalur cadangan yang keduanya melintasi jembatan fisik yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi cahaya tampak (VLC/Li-Fi) sebagai pelengkap akses dalam ruang</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan lampu LED untuk pengiriman data nirkabel jarak pendek di ruang bebas interferensi RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran VLC dalam ruang dengan komunikasi serat jarak jauh.</p>
  <h4>Poin bahasan</h4><p>VLC memodulasi intensitas LED pada ratusan MHz untuk ruang tertutup seperti rumah sakit atau pesawat, lalu terhubung ke jaringan tulang punggung serat optik (FTTH/LAN) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>BW LED fosfor (~beberapa MHz) vs LED RGB/mikro-LED ( lebih dari 100 MHz); SNR pencahayaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas dibatasi lebar pita modulasi LED dan line-of-sight. Prosedur: 1. Pisahkan komponen pencahayaan dan komunikasi dengan filter biru. 2. Pasang penggerak bias-T. 3. Integrasikan uplink (biasanya IR/Wi-Fi).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena cahaya tampak tidak menembus dinding, VLC memberikan isolasi keamanan fisik per ruangan dan tidak mengganggu peralatan medis sensitif gelombang radio. Latihan: mengapa sinyal cahaya biru difilter pada penerima LED putih fosfor?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar fisik IEEE 802.15.7 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan konvergensi media nirkabel dengan serat optik.</p>
  <h4>Kesalahan umum</h4><p>Mengira VLC dapat bekerja menembus tembok beton layaknya sinyal Wi-Fi 2,4 GHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran, Karakterisasi, dan Pemecahan Masalah Sistem Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas instrumen dan metode standar verifikasi sistem komunikasi serat optik di lapangan maupun laboratorium: OTDR, OSA, BERT, dan analisis diagram mata.</p>
  <details>
  <summary><h3>A. Pengukuran Optical Time-Domain Reflectometry (OTDR) dan peta peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Membaca lokasi splice, konektor, tekukan, dan ujung kabel dari sinyal hamburan balik Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak peristiwa dari waktu tunda dan membedakan event reflektif vs non-reflektif.</p>
  <h4>Poin bahasan</h4><p>OTDR memancarkan pulsa cahaya pendek dan mengukur daya hamburan balik Rayleigh terhadap waktu; fusion splice memunculkan tangga turun non-reflektif, sedangkan konektor memunculkan lonjakan pantulan Fresnel [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>d = (c·t)/(2·n_g); zona mati (dead zone); dynamic range (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Jarak d = (c·t)/(2·n_g) (dengan indeks grup SMF n_g ≈ 1,468). Prosedur: 1. Atur panjang gelombang uji (1.310/1.550/1.625 nm) dan n_g. 2. Pilih lebar pulsa (pendek untuk resolusi, panjang untuk jarak jauh). 3. Ukur dua arah (bidirectional) untuk memverifikasi gain palsu splice.</p>
  <h4>Contoh &amp; latihan</h4><p>Pulsa pantul yang kembali setelah t = 400 μs pada serat dengan n_g = 1,468 menandakan gangguan tepat pada jarak d = (2,998×10⁸ × 4×10⁻⁴)/(2 × 1,468) ≈ 40,85 km. Latihan: mengapa pengukuran OTDR satu arah terkadang menampilkan splice 'untung' (gainer)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis C-OTDR koheren bawah laut secara berulang; lihat Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan diagnosis utama saat memvalidasi instalasi tautan Bab 1 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengukur OTDR tanpa kabel peluncur (launch cable) sehingga konektor awal tertutup zona mati instrumen.</p>
  </details>
  <details>
  <summary><h3>B. Optical Spectrum Analyzer (OSA) dan pengukuran OSNR dalam layanan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur panjang gelombang tengah, daya per kanal, flatness spektral, dan OSNR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung OSNR dengan metode interpolasi derau sela antar-kanal (out-of-band noise).</p>
  <h4>Poin bahasan</h4><p>OSA memindai rapat spektral daya; untuk sistem WDM tanpa filter rapat, OSNR diukur dengan menginterpolasi lantai derau ASE di antara kanal-kanal lalu dinormalisasi ke lebar pita 0,1 nm [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>RBW (Resolution Bandwidth); OSNR_0.1nm = P_sig − P_ASE(0,1 nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR_0.1nm = P_sig − P_ASE,ukur + 10·log₁₀(RBW / 0,1 nm). Prosedur: 1. Pastikan RBW cukup sempit untuk memisahkan puncak kanal dari lantai derau. 2. Baca daya puncak terintegrasi sinyal. 3. Normalisasi daya derau ASE ke pita 0,1 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daya sinyal terintegrasi +2 dBm dan derau ASE yang diukur pada RBW = 0,2 nm adalah −20 dBm, maka derau pada 0,1 nm menjadi −23 dBm sehingga OSNR_0.1nm = +2 − (−23) = 25 dB. Latihan: mengapa metode interpolasi gagal pada sistem Nyquist-WDM atau di belakang ROADM rapat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis OSA berbasis interferometri resolusi ultra-tinggi (sub-GHz).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kesehatan spektral dan rumus OSNR Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai daya puncak spektrum tunggal tanpa memperhatikan pengaturan RBW alat.</p>
  </details>
  <details>
  <summary><h3>C. Diagram mata (eye diagram), TDECQ, dan pengujian Bit Error Rate (BERT)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi visual dan kuantitatif margin tegangan, jitter, serta ketepatan laju kesalahan bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi waktu uji minimum untuk memastikan BER ≤ 10⁻¹² pada tingkat kepercayaan tertentu.</p>
  <h4>Poin bahasan</h4><p>Diagram mata menumpuk seluruh transisi bit dalam satu periode simbol; BERT mengirim pola uji PRBS (PRBS7–PRBS31) untuk menghitung kesalahan bit secara langsung [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>N_bit_min ≈ −ln(1 − CL) / BER; untuk CL = 95%, N_bit ≈ 3 / BER.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: t_uji = N_bit_min / R_b. Prosedur: 1. Pilih pola uji PRBS yang memadai (PRBS31 untuk 100G+). 2. Hitung N_bit untuk 0 kesalahan pada tingkat kepercayaan 95%. 3. Bagi terhadap laju bit R_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguji tautan 10 Gbps tanpa satu pun error hingga BER 10⁻¹² (95% kepercayaan) membutuhkan 3×10¹² bit atau waktu t_uji = 300 detik (5 menit); pada 1 Gbps butuh 50 menit! Latihan: hitung waktu uji yang sama untuk tautan 100 Gbps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail generator polinomial LFSR perangkat keras BERT.</p>
  <h4>Keterkaitan</h4><p>Menvalidasi target kinerja Q-factor dan BER pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tautan bebas error (BER  kurang dari  10⁻¹²) hanya setelah menguji selama beberapa detik pada laju bit rendah.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran dispersi kromatik, PMD, dan kebersihan ujung konektor</h3></summary>
  <p><strong>Catatan:</strong> Uji penerimaan serat (fiber characterization) sebelum mengaktifkan sistem DWDM berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga jenis cacat fisik konektor (debu, goresan, retak) sesuai standar IEC 61300-3-35.</p>
  <h4>Poin bahasan</h4><p>Sebelum menyalakan kanal 100G/400G koheren pada serat lama, dilakukan pengujian CD, PMD, ORL, dan inspeksi mikroskop ujung konektor agar tidak memicu rugi atau pantulan besar [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 61300-3-35 (Pass/Fail zona inti &amp; cladding); ORL (Optical Return Loss).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur: 1. Periksa ujung konektor dengan mikroskop inspeksi sebelum menyambung. 2. Bersihkan menggunakan tisu/pena pembersih bebas serat. 3. Periksa ulang hingga lolos kriteria IEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu butir debu berminyak di area inti SMF berdiameter 9 μm dapat menyumbat sebagian besar berkas cahaya, meningkatkan rugi sisipan beberapa desibel, dan berisiko terbakar saat membawa daya komposit WDM di atas 200 mW! Latihan: mengapa konektor baru langsung dari plastik kemasan tetap wajib diperiksa?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol keselamatan mata ketika melihat serat hidup.</p>
  <h4>Keterkaitan</h4><p>Mencegah sumber masalah lapangan paling umum pada seluruh sistem optik.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan konektor kotor ke konektor bersih yang langsung menularkan kontaminasi ke kedua sisi.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran ketidakpastian pengukuran sistem telekomunikasi optik</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi galat alat ukur agar klaim margin daya dan OSNR dapat dipertanggungjawabkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan ketidakpastian power meter, stabilitas laser, dan pengulangan konektor.</p>
  <h4>Poin bahasan</h4><p>Pengukuran daya dan rugi sistem mengandung galat kalibrasi detektor (±0,1–0,2 dB), variasi temperatur, dan ketidakpastian konektor acuan (±0,15 dB) yang harus dijumlahkan secara kuadratur [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = √(u_det² + u_laser² + u_konektor²); U = 2·u_c (~95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Rugi dilaporkan sebagai IL ± U. Prosedur: 1. Ambil spesifikasi kalibrasi dari sertifikat alat. 2. Lakukan uji pengulangan penyambungan. 3. Gabungkan komponen secara kuadratur dan terapkan faktor cakupan k = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila u_det = 0,10 dB, u_laser = 0,05 dB, dan u_konektor = 0,15 dB, maka u_c = √(0,01 + 0,0025 + 0,0225) ≈ 0,187 dB sehingga ketidakpastian diperluas U ≈ ±0,37 dB. Latihan: komponen mana yang paling efektif diperbaiki untuk menekan U?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur akreditasi laboratorium ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan angka verifikasi sebelum pengambilan keputusan desain Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan penerimaan proyek hanya dari selisih margin 0,1 dB ketika ketidakpastian alat sendiri ±0,4 dB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Perancangan Sistem Komunikasi Serat Optik Penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis perhitungan anggaran daya, OSNR, dispersi, FEC, serta pemilihan protokol melalui tiga skenario jaringan nyata: antar-pusat data, metro tulang punggung, dan akses FTTH.</p>
  <details>
  <summary><h3>A. Studi kasus 1: tautan DWDM 400G-ZR jarak 100 km (DCI)</h3></summary>
  <p><strong>Catatan:</strong> Perancangan sambungan titik-ke-titik berkapasitas 32 kanal × 400G (12,8 Tbps) antar-pusat data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran daya, rugi bentang, OSNR, dan kebutuhan penguat untuk 100 km SMF-28.</p>
  <h4>Poin bahasan</h4><p>Tiga puluh dua kanal DP-16QAM 400G-ZR di pita C (spasi 75 GHz atau 100 GHz) melalui 100 km SMF-28 dengan α = 0,22 dB/km ditambah margin penuaan [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>L_span = 22 dB + 3 dB margin = 25 dB; CFEC (~14,8% OH).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR ≈ 58 + P_in − L_span − NF − 10·log₁₀(1). Prosedur: 1. Hitung total rugi bentang + splice + konektor + margin. 2. Evaluasi OSNR pada P_in = 0 dBm/kanal dengan pre-amp NF = 5,5 dB. 3. Bandingkan terhadap ambang CFEC 400G-ZR (~23–26 dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 1 bentang 100 km (L_span = 25 dB), P_in = 0 dBm, dan NF = 5,5 dB, diperoleh OSNR ≈ 58 + 0 − 25 − 5,5 − 0 = 27,5 dB—cukup memenuhi ambang CFEC, namun bila margin dinaikkan atau daya turun, penguat in-line di tengah (50 km) sangat dianjurkan. Latihan: hitung OSNR bila dibagi menjadi 2 bentang × 50 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun daftar harga komponen (BOM) komersial vendor.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 1, 4, 5, 8, dan 9 dalam satu studi kasus lengkap.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tambahan rugi MUX/DEMUX AWG saat menghitung daya luncur total modul ZR.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: jaringan metro cincin ROADM 5 simpul berjarak 400 km</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan kaskade penguat, penyempitan passband WSS, dan skema proteksi 1+1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan regenerasi sinyal dan memastikan margin OSNR pada rute terpanjang.</p>
  <h4>Poin bahasan</h4><p>Cincin metro menghubungkan 5 kota (jarak rata-rata antar-node 80 km, total 400 km) menggunakan ROADM Route-and-Select dan modul 200G DP-QPSK/DP-16QAM [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_span = 5; L_span = 20 dB (termasuk loss ROADM lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: OSNR_akhir ≈ 58 + P_in − L_span − NF − 10·log₁₀(5). Prosedur: 1. Evaluasi rute kerja dan rute proteksi 1+1 terpanjang (4 hop). 2. Periksa akumulasi rugi ROADM. 3. Pastikan pita lewat tetap lebar setelah 4 hop WSS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan P_in = +1 dBm, L_span efektif = 22 dB, NF = 5,5 dB, dan N_span = 5 (10·log₁₀ 5 ≈ 7 dB), diperoleh OSNR ≈ 58 + 1 − 22 − 5,5 − 7 = 24,5 dB—sangat lapang untuk DP-QPSK (ambang ~12 dB) dan nyaman bagi DP-16QAM dengan SD-FEC. Latihan: cek dampak bila 1 jalur putus dan sinyal harus memutar melalui 4 bentang.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci matriks trafik IP antar-kelima kota.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan desain ROADM Bab 11 dan proteksi Bab 12 dalam konteks nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung anggaran OSNR hanya untuk rute terpendek dan melupakan kondisi rute proteksi terpanjang saat kabel putus.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: perencanaan jaringan akses FTTH XGS-PON 2.048 pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Penentuan jumlah port OLT, rasio pembagi dua tahap, dan anggaran daya kelas optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan port OLT dan memverifikasi rugi jalur terjauh pelanggan 12 km.</p>
  <h4>Poin bahasan</h4><p>Dua tahap splitting (1:4 di ODC + 1:16 di ODP = 1:64 total per port PON) melayani 2.048 pelanggan dengan tepat 32 port XGS-PON OLT [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>2.048 / 64 = 32 port; IL_1:4 ≈ 7,2 dB; IL_1:16 ≈ 13,8 dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: IL_ODN = IL_1:4 + IL_1:16 + α·L + IL_konektor + IL_splice. Prosedur: 1. Jumlahkan rugi splitter bertingkat. 2. Tambahkan rugi 12 km serat pada 1.270 nm (0,35 dB/km). 3. Bandingkan terhadap kelas N1 (29 dB) atau N2 (31 dB).</p>
  <h4>Contoh &amp; latihan</h4><p>Diperoleh IL_ODN = 7,2 + 13,8 + 4,2 + 2,0 (konektor/splice) = 27,2 dB; nilai ini masih lolos kelas N1 (29 dB) dengan margin 1,8 dB, dan sangat aman menggunakan kelas N2 (31 dB). Latihan: hitung jumlah port OLT bila rasio pembagi dibatasi 1:32.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya galian sipil atau tarif langganan bulanan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perhitungan jaringan akses Bab 14 secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Melupakan cadangan rugi perbaikan (repair margin) 1–2 dB ketika menyambung kabel putus di masa mendatang.</p>
  </details>
  <details>
  <summary><h3>D. Analisis titik lemah (bottleneck) dan mitigasi risiko lintas skenario</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi perbandingan risiko utama di setiap segmen: DCI, metro, dan akses FTTH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter paling sensitif yang menentukan kegagalan masing-masing sistem.</p>
  <h4>Poin bahasan</h4><p>DCI dibatasi oleh daya/panas modul dan non-linieritas awal; metro dibatasi oleh kaskade OSNR dan passband ROADM; FTTH dibatasi oleh rugi pembagi pasif dan kebersihan konektor lapangan [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin EOL (dB); bottleneck dominan; strategi mitigasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Prioritaskan mitigasi pada komponen dengan sensitivitas perubahan tertinggi. Prosedur: 1. Lakukan uji sensitivitas ±1 dB pada rugi bentang. 2. Periksa pengaruh penuaan laser 10–15 tahun. 3. Tetapkan tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahan rugi 2 dB akibat satu konektor kotor di OLT FTTH memangkas daya di seluruh 64 pelanggan sekaligus, sedangkan di jaringan metro akan menurunkan margin OSNR seluruh kanal pada bentang tersebut. Latihan: sebutkan mitigasi paling hemat biaya untuk ketiga skenario.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas asuransi atau klausul denda SLA secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman kritis sebelum melangkah ke tren masa depan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor keamanan yang sama rata untuk lingkungan ruang server ber-AC dan tiang udara luar ruang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi akhir sebelum aktivasi (turn-up) sistem</h3></summary>
  <p><strong>Catatan:</strong> Urutan uji standar yang wajib lulus sebelum lalu lintas pelanggan dialirkan ke jaringan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist penerimaan yang mengintegrasikan hasil OTDR, OSA, OPM, dan uji RFC 2544/Y.1564.</p>
  <h4>Poin bahasan</h4><p>Aktivasi formal mensyaratkan dokumentasi rugi ujung-ke-ujung, jejak OTDR dua arah, tabel OSNR awal, verifikasi failover  kurang dari 50 ms, serta uji stres bebas-error selama minimal 24 jam [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji soak 24 jam; SLA failover  kurang dari  50 ms; dokumen As-Built.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Seluruh metrik awal ≤ ambang batas desain dikurangi ketidakpastian ukur U. Prosedur: 1. Uji lapisan fisik (inspeksi, OTDR, power). 2. Uji lapisan optik (OSA, OSNR, PMD/CD). 3. Uji lapisan protokol (failover, latency, soak test).</p>
  <h4>Contoh &amp; latihan</h4><p>Dokumentasi As-Built baseline (nilai daya dan jejak OTDR hari pertama) menjadi acuan emas bertahun-tahun kemudian ketika teknisi harus mencari lokasi kerusakan baru atau penuaan serat. Latihan: sebutkan tiga data wajib di dokumen As-Built.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur serah terima aset administratif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metodologi pengukuran Bab 17 dengan operasi produksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan layanan pelanggan tanpa menjalankan uji proteksi failover 1+1 terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Tren Masa Depan: Komunikasi Kuantum (QKD) dan Jaringan Multi-Pita</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arah perkembangan jaringan serat optik dekade mendatang: perluasan spektrum ke pita S/E/O, integrasi kecerdasan buatan pada manajemen jaringan, dan distribusi kunci kuantum (QKD).</p>
  <details>
  <summary><h3>A. Transmisi Multi-Band (S+C+L dan O+E+S+C+L) untuk melipatgandakan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan seluruh jendela transparansi serat silika yang sudah tertanam (~50 THz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapasitas spektral total pita C saja versus kombinasi pita C+L dan S+C+L.</p>
  <h4>Poin bahasan</h4><p>Menggali serat baru sangat mahal; memperluas pemakaian dari pita C (~4,4 THz) ke pita C+L (~10 THz) dan S+C+L (~20+ THz) meningkatkan kapasitas serat eksisting tanpa menggali tanah [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pita C (4,4 THz); C+L (~10–12 THz); O+E+S+C+L (~50 THz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Kapasitas total = Σ ∫ log₂(1 + SNR(f)) df lintas seluruh pita. Prosedur: 1. Pilih jenis penguat per pita (EDFA untuk C/L, TDFA untuk S, PDFA/SOA untuk O/E). 2. Kompensasi SRS tilt antar-pita. 3. Pastikan serat bebas puncak serapan OH⁻ (ITU-T G.652.D).</p>
  <h4>Contoh &amp; latihan</h4><p>Transisi dari pita C tunggal ke S+C+L meningkatkan lebar pita spektral sekitar 4×, tetapi perpindahan daya akibat SRS dari pita S ke pita L menjadi sangat kuat dan wajib dikelola aktif. Latihan: mengapa serat lama non-G.652.D bermasalah pada pita E (1.360–1.460 nm)?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimia pembuatan penguat serat doped thulium (TDFA).</p>
  <h4>Keterkaitan</h4><p>Melengkapi arah masa depan bersama SDM Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguat EDFA standar mampu menguatkan pita S dan O dengan efisiensi yang sama seperti pita C.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Kunci Kuantum (QKD) pada serat optik telekomunikasi</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan foton tunggal (BB84/CV-QKD) untuk menciptakan kunci kriptografi aman terhadap komputer kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tantangan koeksistensi sinyal QKD sangat lemah bersama trafik klasik DWDM.</p>
  <h4>Poin bahasan</h4><p>Sinyal QKD beroperasi pada tingkat daya sub-foton per pulsa (~−90 dBm) sehingga sangat rentan tenggelam oleh derau hamburan Raman spontan dari kanal klasik berdaya 0 dBm pada serat yang sama [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>SKR (Secret Key Rate, bps); QBER (Quantum Bit Error Rate); jarak ~50–100 km.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: QBER harus dijaga di bawah ambang keamanan (~11% untuk BB84) agar kunci rahasia dapat diekstraksi. Prosedur: 1. Pisahkan QKD ke panjang gelombang jauh (mis. pita O 1.310 nm) dari trafik klasik pita C. 2. Terapkan filter sempit dan gating waktu. 3. Batasi daya kanal klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila QKD dikirim di pita O (1.310 nm) dan trafik klasik DWDM dikirim di pita C (1.550 nm), derau hamburan Raman anti-Stokes jauh lebih rendah daripada menempatkan keduanya berdekatan di pita C. Latihan: sebutkan batas jarak alami QKD tanpa repeater kuantum akibat rugi serat 0,2 dB/km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori matematika pembuktian keamanan informasi BB84 atau Twin-Field QKD.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi keamanan lapisan fisik Bab 12D ke ranah kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kanal QKD satu grid 100 GHz di sebelah kanal klasik DWDM berdaya tinggi tanpa penyaringan ultra-ketat.</p>
  </details>
  <details>
  <summary><h3>C. Kecerdasan buatan dan digital twin untuk jaringan optik otonom</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan jaringan optik secara real-time untuk prediksi kualitas transmisi (QoT) dan optimasi otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan Estimasi QoT berbasis machine learning dibanding rumus analitik konservatif.</p>
  <h4>Poin bahasan</h4><p>Model analitik klasik (GN model + margin besar) sering terlalu konservatif; digital twin optik belajar dari telemetri nyata transponder untuk memangkas margin berlebih dan memprediksi gangguan sebelum terjadi [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Digital Twin; QoT estimation; prediksi anomali; pengurangan margin dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Penghematan margin ΔOSNR memungkinkan kenaikan entropi PCS atau jangkauan. Prosedur: 1. Kumpulkan data telemetri OSNR, Q, suhu, dan daya. 2. Latih model terhadap kondisi normal dan gangguan. 3. Validasi prediksi sebelum mengizinkan kendali tertutup (closed-loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Digital twin jaringan optik mampu memprediksi penurunan Q-factor akibat penambahan kanal baru dengan ketepatan sub-0,3 dB, memungkinkan pemanfaatan kapasitas tersembunyi tanpa mengorbankan keandalan. Latihan: sebutkan satu risiko utama bila model AI diizinkan mengubah rute trafik tanpa batasan aturan aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur neural network spesifik untuk equalizer nonlinear.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evolusi kontrol SDN pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menggantikan sepenuhnya pemahaman model fisika (Maxwell/NLSE) dengan model kotak hitam AI tanpa data latih lintas kondisi ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi energi dan jaringan optik berkelanjutan (Green Optical Networks)</h3></summary>
  <p><strong>Catatan:</strong> Strategi menurunkan jejak karbon infrastruktur telekomunikasi seiring ledakan trafik AI dan video.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konsumsi energi per Gbps/km antara pengalihan lapisan IP elektrik vs bypass optik.</p>
  <h4>Poin bahasan</h4><p>Melewatkan trafik transit langsung melalui ROADM optik (optical bypass) tanpa menaikkan dan menurunkannya di router IP menghemat konsumsi listrik dan pendinginan secara drastis [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>W/Gbps (energi per kapasitas); PUE pusat data; optical bypass.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: P_hemat = P_router_transit − P_ROADM_bypass. Prosedur: 1. Identifikasi aliran transit yang hanya lewat tanpa berhenti di kota tengah. 2. Alihkan ke lintasan optik murni melalui WSS. 3. Gunakan mode tidur dinamis pada komponen yang menganggur.</p>
  <h4>Contoh &amp; latihan</h4><p>Bypass optik pada simpul tulang punggung besar dapat menghemat puluhan watt per 100 Gbps trafik transit dibanding terminasi O-E-O berulang di kartu baris router IP berdaya tinggi. Latihan: mengapa integrasi IPoDWDM memakai modul ZR/ZR+ turut memangkas energi sistem?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas audit siklus hidup penuh penambangan silika dan limbah elektronik.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan tinjauan efisiensi energi interkoneksi Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Melakukan terminasi lapisan IP di setiap kota perantara untuk trafik jarak jauh padahal kapasitas mencukupi untuk bypass optik.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan evolusi kapasitas menuju era multi-petabit per serat</h3></summary>
  <p><strong>Catatan:</strong> Sintesis sinergi antara multi-band, SDM, DSP laju simbol ultra-tinggi, dan HCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan batas fisik mana yang ditargetkan oleh masing-masing inovasi teknologi masa depan.</p>
  <h4>Poin bahasan</h4><p>Kapasitas total satu kabel optik bertumbuh lewat tiga sumbu ortogonal: efisiensi spektral (PCS/QAM), lebar pita spektral (S+C+L), dan dimensi ruang (MCF/FMF) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = N_ruang × BW_pita × η_spektral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Pengali kapasitas = (N_ruang) × (BW_baru/BW_lama) × (η_baru/η_lama). Prosedur: 1. Evaluasi kesiapan teknologi (TRL) tiap sumbu. 2. Prioritaskan jalur peningkatan biaya-terendah (seperti pluggable koheren dan multi-band). 3. Persiapkan transisi SDM untuk kabel baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggabungkan 4 inti MCF × 3 pita (S+C+L ≈ 4× pita C) × peningkatan efisiensi spektral 1,5× secara teoritis mengangkat kapasitas satu helai serat hingga 24× lipat dibanding tautan pita C SMF tunggal! Latihan: sumbu mana yang saat ini paling dekat dengan batas fisika Shannon?</p>
  <h4>Batas Cakupan</h4><p>Tidak memprediksi tanggal komersialisasi pasti untuk teknologi riset TRL rendah.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan teknis menuju glosarium dan rujukan akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan satu teknologi tunggal (mis. menaikkan baud saja) dapat menumbuhkan kapasitas tanpa batas selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Glosarium Standar, Tabel Konversi, dan Daftar Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum istilah kunci sistem komunikasi serat optik, tabel standar pita dan grid ITU-T, daftar rumus referensi cepat, serta daftar pustaka primer lengkap.</p>
  <details>
  <summary><h3>A. Tabel standar pita optik ITU-T dan grid DWDM/Flex-Grid</h3></summary>
  <p><strong>Catatan:</strong> Rujukan cepat rentang panjang gelombang pita O, E, S, C, L, U serta spasi kanal standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan acuan batas pita standar ITU-T G.694.1/G.694.2 secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pita O (1.260–1.360 nm), E (1.360–1.460 nm), S (1.460–1.530 nm), C (1.530–1.565 nm), L (1.565–1.625 nm), dan U (1.625–1.675 nm) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Δf: 100/50/25/12,5 GHz; anchor ITU-T = 193,1 THz (~1.552,52 nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: λ[nm] = 299.792,458 / f[THz]. Prosedur: 1. Tentukan nomor kanal ITU-T dari frekuensi jangkar 193,1 THz. 2. Konversi f ke λ dengan tepat. 3. Pastikan kecocokan jenis serat dan penguat.</p>
  <h4>Contoh &amp; latihan</h4><p>Frekuensi jangkar 193,1 THz tepat berkorespondensi dengan panjang gelombang vakum 1.552,52 nm; satu langkah +100 GHz (193,2 THz) menggeser panjang gelombang ke 1.551,72 nm (selisih ≈ 0,80 nm). Latihan: hitung λ untuk frekuensi 192,1 THz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ekstensi spesifikasi internal proprietary vendor tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan tunggal yang konsisten dengan seluruh pembahasan Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan cahaya aproksimasi kasar 3×10⁸ m/s pada daftar kanal DWDM rapat yang menuntut presisi pikometer.</p>
  </details>
  <details>
  <summary><h3>B. Rekapitulasi rumus inti anggaran daya, OSNR, dispersi, dan SDM</h3></summary>
  <p><strong>Catatan:</strong> Indeks persamaan terpenting sepanjang buku beserta syarat batas penggunaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih persamaan pendekatan yang benar sesuai domain sistem (IM-DD vs koheren).</p>
  <h4>Poin bahasan</h4><p>Anggaran daya M_p, rumus 58 dB OSNR, konversi Q↔BER, panjang efektif L_eff, serta kapasitas Shannon dan penalti PAM4 [S-1][S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>M_p; OSNR_58dB; L_eff; φ_NL; ⟨DGD⟩; C_Shannon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Verifikasi selalu satuan dB/dBm/linier dan lebar pita referensi 0,1 nm vs lebar pita sinyal. Prosedur: 1. Identifikasi rezim sistem (jarak pendek/jauh, linier/non-linier). 2. Periksa asumsi rumus. 3. Substitusi satuan SI secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sumber kesalahan paling fatal adalah mencampur OSNR yang diukur pada B_o = 12,5 GHz (0,1 nm) ke dalam rumus Shannon tanpa menyesuaikan faktor rasio lebar pita sinyal B_sig / 12,5 GHz. Latihan: hitung koreksi dB bila B_sig = 50 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perangkat lunak simulasi gelombang penuh (NLSE split-step).</p>
  <h4>Keterkaitan</h4><p>Mendukung pengerjaan seluruh latihan numerik dan studi kasus Bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan praktis 58 dB pada tautan pita O (1.310 nm) di mana energi foton hν berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Glosarium istilah komunikasi optik dan padanan Bahasa Indonesia baku</h3></summary>
  <p><strong>Catatan:</strong> Keseragaman penulisan istilah teknis utama agar mudah dirujuk praktisi dan mahasiswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penggunaan konsisten padanan baku beserta istilah Inggris resminya.</p>
  <h4>Poin bahasan</h4><p>Kumpulan istilah inti seperti anggaran daya (power budget), penyebaran kromatik (chromatic dispersion), derau pancaran terstimulasi diperkuat (ASE), dan alokasi lebar pita dinamis (DBA) [S-1][S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>WDM; DWDM; OTN; ROADM; WSS; EDFA; FEC; DSP; SDM; PON; QKD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur editorial: 1. Pertahankan singkatan baku internasional. 2. Gunakan padanan baku Indonesia saat pertama kali diperkenalkan. 3. Hindari penerjemahan harfiah yang mengaburkan makna teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Penulisan konsisten: 'pemultipleksan pembagian panjang gelombang rapat (DWDM)' dan 'koreksi kesalahan ke depan (FEC)' menjaga kejelasan buku ajar lintas perguruan tinggi. Latihan: verifikasi lima istilah utama di seluruh draf naskah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kamus standar IEEE atau ITU-T resmi.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi bahasa di seluruh 20 bab Blueprint Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah 'atenuasi' dengan 'dispersi' atau 'kapasitas saluran' dengan 'lebar pita'.</p>
  </details>
  <details>
  <summary><h3>D. Proyek integratif akhir: proposal arsitektur jaringan tulang punggung nasional</h3></summary>
  <p><strong>Catatan:</strong> Tugas sintesis lintas bab untuk merancang jaringan optik multi-kota lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dokumen desain awal mencakup topologi, anggaran OSNR, proteksi, dan pemilihan standar.</p>
  <h4>Poin bahasan</h4><p>Peserta diminta menghubungkan 6 kota besar berjarak 120–350 km menggunakan ROADM CDC-G, transmisi koheren 400G/800G Flex-Grid, proteksi 1+1, dan rencana peningkatan multi-band [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>OSNR ≥ ambang + margin EOL 2 dB; proteksi  kurang dari  50 ms; P_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Evaluasi biaya per bit serta keandalan tahunan lima sembilan (99,999%). Prosedur: 1. Gambar graf topologi cincin/mesh dan tandai SRLG. 2. Hitung OSNR rute kerja dan rute cadangan. 3. Susun tabel kebutuhan penguat, transponder, dan rencana uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Rute terpanjang saat terjadi gangguan harus tetap mampu mempertahankan konektivitas seluruh kota dengan margin Q positif memakai mode laju adaptif (rate-adaptive) bila jarak melebihi ambang 16QAM. Latihan: susun laporan konsep 5 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan negosiasi sewa lahan serat atau perizinan komersial nyata.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh capaian belajar dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Merancang jaringan hanya untuk kondisi normal tanpa memperhitungkan rute terpanjang saat satu tautan utama terputus.</p>
  </details>
  <details>
  <summary><h3>E. Daftar pustaka primer terverifikasi dan panduan literatur lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan ilmiah otoritatif yang melandasi seluruh klaim, persamaan, dan standar buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri sumber asli untuk setiap derivasi sistem, standar ITU-T, dan angka kinerja.</p>
  <h4>Poin bahasan</h4><p>Referensi primer terdiri dari buku teks klasik Agrawal (2012) [S-1], seri otoritatif Optical Fiber Telecommunications VI [S-2], VB [S-3], IVB [S-4], dan referensi fotonik silikon Chrostowski &amp; Hochberg [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>DOI; ISBN; Wiley; Elsevier Academic Press; Cambridge University Press.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: Tidak ada rumus; prosedur verifikasi: 1. Cocokkan kode sitasi [S-x] pada tiap subbab dengan daftar pustaka. 2. Gunakan edisi terbaru untuk standar kecepatan dan modulasi. 3. Hindari sumber sekunder tanpa rujukan primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi: setiap angka generasi transmisi dan batas efisiensi spektral dirujuk ke literatur seri *Optical Fiber Telecommunications* [S-2]–[S-4] dan buku teks Agrawal [S-1]. Latihan: periksa satu standar ITU-T terkait G.694.1 atau G.709 edisi mutakhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan tautan atau judul artikel fiktif yang belum terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 23 dengan standar keterlacakan ilmiah penuh.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan daftar pustaka tidak tersambung dengan sitasi aktif di dalam uraian Brief.</p>
  </details>
</details>
