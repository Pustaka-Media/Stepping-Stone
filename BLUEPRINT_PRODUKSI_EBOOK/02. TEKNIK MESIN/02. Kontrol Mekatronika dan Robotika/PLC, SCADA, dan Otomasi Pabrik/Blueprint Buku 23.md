<h1>Saat Sistem Memberontak: Komisioning, Diagnostik, dan Troubleshooting</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun PLC, SCADA, dan Otomasi Pabrik | Buku 23.</p>

<p><strong>Batas Cakupan:</strong> Siklus komisioning: FAT (factory acceptance test), SAT (site acceptance test), dan SIT (site integration test); keselamatan pengujian (LOTO dan IEC 60204-1:2016+AMD1:2021); checklist pra-start-up; uji loop I/O diskrit dan analog; diagnosis online dan offline PLC; alat bantu (multimeter digital TRMS, clamp meter, kalibrator loop, laptop, osiloskop/logger, simulator); pola kegagalan umum (I/O tidak terbaca, chattering, koil tidak menyala, beban induktif, komunikasi putus, analog drift, ground loop, program corrupt, watchdog/brownout); metodologi troubleshooting terstruktur (gejala → isolasi → ukur → perbaiki → verifikasi); dokumentasi as-built dan strategi backup; pemeliharaan preventif dasar PLC/SCADA; serta studi kasus terpadu dan pelaporan kesiapan produksi. TIDAK membahas perbaikan perangkat keras elektronik PLC di tingkat komponen, tidak membahas manajemen aset dan RCM penuh (milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan), tidak membahas pelatihan teknisi dasar kelistrikan, tidak membahas desain HMI/SCADA/historian penuh (milik Buku 21), tidak membahas desain keselamatan fungsional SIL/PL dan keamanan siber OT IEC 62443 (milik Buku 22), serta tidak membahas IIoT/MQTT/OPC UA/MES-ERP (milik Buku 24).</p>

<h2>Daftar Bab Buku 23</h2>

<details>
<summary><h2>Bab 1: Peran Komisioning dan Diagnostik dalam Siklus Hidup Otomasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi komisioning, diagnostik, dan troubleshooting sistem PLC/SCADA dari serah terima instalasi hingga operasi stabil, sekaligus menetapkan batas tegas terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Kedudukan komisioning antara instalasi fisik dan produksi penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kedudukan komisioning antara instalasi fisik dan produksi penuh pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan posisi komisioning sebagai gerbang verifikasi fungsional antara pemasangan mekanikal-elektrikal dan operasi produksi berkelanjutan.</p>
  <h4>Poin bahasan</h4><p>Tahap instalasi fisik, pra-komisioning, komisioning dingin dan panas, serta serah terima operasi. Hubungan antara kesiapan perangkat keras lapangan dan eksekusi logika kontrol pada PLC. Peran tim lintas disiplin (mekanik, elektrik, instrumentasi, dan pemrogram) saat menutup temuan uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Komisioning dingin (tanpa energi proses); komisioning panas (dengan media dan beban uji); gerbang serah terima (handover gate); daftar periksa kesiapan pra-komisioning (pre-commissioning checklist).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan alur: Selesai Instalasi → Verifikasi Mekanis/Elektrik → FAT/SAT → Uji Beban Kering → Uji Beban Basah → Produksi Penuh. Tetapkan kriteria masuk dan keluar (entry/exit criteria) pada setiap tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini pengisian botol berkapasitas 120 botol/menit tidak boleh masuk uji basah sebelum seluruh interlock level tangki dan sensor posisi lulus uji kering. Latihan: Susun lima kriteria keluar wajib sebelum lini konveyor sortir beralih dari komisioning dingin ke komisioning panas.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan peran tahap komisioning; rincian protokol FAT/SAT dibahas pada Bab 3 dan Bab 6, serta desain antarmuka HMI/SCADA tetap menjadi milik Buku 21.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 2 hingga Bab 19. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komisioning cukup dilakukan dengan menghidupkan panel dan melihat lampu indikator menyala tanpa memverifikasi logika interlock.</p>
  </details>
  <details>
  <summary><h3>B. Siklus scan PLC dan implikasinya terhadap pengamatan gejala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah siklus scan PLC dan implikasinya terhadap pengamatan gejala pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan cara kerja siklus scan PLC dengan fenomena gejala yang tampak sesaat atau tidak sinkron di lapangan.</p>
  <h4>Poin bahasan</h4><p>Urutan pembacaan input (input image table), eksekusi program kontrol, pembaruan output (output image table), dan tugas komunikasi/diagnostik. Pengaruh waktu scan terhadap penangkapan pulsa pendek dari sensor diskrit. Perbedaan antara perubahan status fisik sesaat dan status yang tersimpan dalam memori gambar I/O.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu scan T_scan (ms); lebar pulsa sensor t_pulse (ms); tabel gambar input (I) dan output (Q); syarat deteksi deterministik T_scan ≤ 0,5 × t_pulse (ambang praktis aman ≤ 0,25 × t_pulse).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi pulsa t_pulse = L_benda / v_konveyor. Bandingkan T_scan aktual CPU terhadap batas 0,5 × t_pulse dan 0,25 × t_pulse; bila terlampaui, alihkan ke high-speed counter atau interrupt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor bergerak 1,2 m/s membawa benda sepanjang 45 mm sehingga t_pulse = 0,045 / 1,2 = 37,50 ms. Agar deteksi deterministik, T_scan ≤ 18,75 ms (nyquist) dan batas aman ≤ 9,38 ms. Latihan: Hitung T_scan maksimum aman jika kecepatan konveyor naik menjadi 1,8 m/s untuk benda 36 mm.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada efek waktu scan terhadap diagnostik gejala; perancangan bahasa pemrograman PLC lengkap merujuk IEC 61131-3:2025 pada buku pemrograman PLC.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 1A dengan Bab 8 (diagnosis online) dan Bab 10 (sensor tidak terbaca). Sumber: Bolton (2015), Bab 1; Petruzella (2023), Bab 5; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sensor rusak hanya karena status bit tidak terlihat berkedip pada layar monitor laptop yang laju penyegarannya lebih lambat daripada waktu scan.</p>
  </details>
  <details>
  <summary><h3>C. Peta standar acuan: IEC 62381:2024, IEC 60204-1, dan IEC 61131</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta standar acuan: IEC 62381:2024, IEC 60204-1, dan IEC 61131 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi masing-masing standar internasional yang memayungi uji penerimaan, keselamatan peralatan listrik mesin, dan arsitektur kontrol.</p>
  <h4>Poin bahasan</h4><p>Peran IEC 62381:2024 (edisi 3.0) untuk prosedur FAT, SAT, dan SIT. Peran IEC 60204-1:2016+AMD1:2021 untuk keselamatan listrik, dokumentasi, dan bonding protektif mesin. Peran IEC 61131-2:2017 untuk kondisi lingkungan dan pengujian perangkat PLC serta IEC 61131-3:2025 untuk bahasa pemrograman.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT (Factory Acceptance Test); SAT (Site Acceptance Test); SIT (Site Integration Test); PE (Protective Earth); EMC (Electromagnetic Compatibility).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan klausul standar ke dokumen proyek: kontrak dan spesifikasi fungsional → IEC 62381:2024; gambar panel dan uji isolasi → IEC 60204-1:2016+AMD1:2021; struktur tag dan kode → IEC 61131-3:2025.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat memverifikasi catu daya 24 V DC pada panel mesin kemasan, acuan toleransi tegangan merujuk pada IEC 61131-2, sedangkan tata cara penghentian darurat dan bonding PE merujuk IEC 60204-1. Latihan: Kelompokkan 6 aktivitas komisioning (uji isolasi, FAT, cek PE, backup kode ST, SIT, uji EMC dasar) ke standar utamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen standar resmi berhak cipta; desain SIL/PL mendalam berada di Buku 22 sesuai ISO 13849-1 dan IEC 62061.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung normatif bagi Bab 2 sampai Bab 16. Sumber: IEC 62381:2024; IEC 60204-1:2016+AMD1:2021; IEC 61131-2:2017; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan edisi lama IEC 62381:2012 yang telah digantikan oleh IEC 62381:2024 pada dokumen spesifikasi pengujian proyek baru.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi gangguan kontrol: lapangan, kabel, I/O, program, dan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah taksonomi gangguan kontrol: lapangan, kabel, I/O, program, dan jaringan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan lokasi gangguan secara tegas ke lima domain agar penelusuran tidak meloncat tanpa arah.</p>
  <h4>Poin bahasan</h4><p>Domain lapangan (sensor, aktuator, kondisi proses); domain pengkabelan dan terminal; domain modul I/O dan catu daya; domain logika program dan parameter; domain komunikasi/jaringan antar-perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Model lima domain L-K-I-P-J (Lapangan, Kabel, I/O, Program, Jaringan); isolasi biner atau split-half.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan awal: (1) catat gejala yang teramati; (2) tentukan batas domain terdekat yang diketahui sehat; (3) pilih titik uji tengah untuk membelah ruang pencarian menjadi dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pompa tidak berputar saat perintah HMI aktif, periksa bit output Q pada PLC lebih dulu (membelah P/J dari I/K/L). Jika Q aktif tetapi koil kontaktor mati, masalah berada di domain I, K, atau L. Latihan: Klasifikasikan tiga gejala (nilai tekanan melompat, alarm timeout Modbus, lampu indikator mati tetapi solenoid berbunyi) ke domain L-K-I-P-J.</p>
  <h4>Batas Cakupan</h4><p>Hanya sampai batas penggantian modul atau perbaikan sambungan eksternal; perbaikan komponen elektronik papan sirkuit PLC berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kerangka mental untuk Bab 9 (metodologi lima tahap) serta Bab 10 sampai Bab 13. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung memodifikasi logika tangga PLC saat gejala sebenarnya berasal dari kabel sensor yang longgar di kotak sambung lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap HMI/SCADA, keselamatan fungsional, dan IIoT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas cakupan terhadap HMI/SCADA, keselamatan fungsional, dan IIoT pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas tanggung jawab buku ini terhadap buku tetangga dalam rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Poin bahasan</h4><p>Hubungan dengan Buku 21 (HMI, SCADA, alarm, tren, dan historian), Buku 22 (keselamatan mesin, SIL/PL, keamanan siber OT IEC 62443), dan Buku 24 (IIoT, MQTT, OPC UA, integrasi MES-ERP). Pemisahan antara pemeliharaan preventif dasar panel dan manajemen aset RCM penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>RCM (Reliability-Centered Maintenance); OT (Operational Technology); historian; alarm management.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks tanggung jawab topik sebelum menyusun jadwal uji: apa yang diverifikasi di buku ini (fungsi operasional, konektivitas dasar, integritas backup) versus apa yang diuji spesialis lain (audit siber IEC 62443, validasi SIL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat layar SCADA tidak menampilkan data level tangki, buku ini memverifikasi nilai tag di PLC dan status link komunikasi; perancangan ulang warna grafik tren dan kebijakan rasionalisasi alarm diserahkan ke Buku 21. Latihan: Tandai 4 temuan lapangan (drift 4-20 mA, kebijakan firewall zona, warna alarm HMI, jadwal RCM pabrik) ke buku pemiliknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ulang layar HMI, perhitungan PL/SIL, konfigurasi broker MQTT, atau studi RCM pabrik menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan di awal berkas dan menjaga nol tumpang tindih dengan Buku 21, 22, dan 24. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencampur pengujian fungsional komisioning biasa dengan perubahan parameter fungsi keselamatan (safety PLC) tanpa prosedur validasi keselamatan.</p>
  </details>
  <details>
  <summary><h3>F. Biaya kegagalan laten dan pentingnya dokumentasi awal sejak FAT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah biaya kegagalan laten dan pentingnya dokumentasi awal sejak FAT pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa cacat yang tertangkap di FAT jauh lebih murah diperbaiki dibanding saat SAT atau operasi produksi penuh.</p>
  <h4>Poin bahasan</h4><p>Pergeseran biaya perbaikan di setiap fase proyek (aturan peningkatan biaya relatif). Dampak waktu henti produksi tidak terencana pada lini otomasi. Nilai bukti tertulis (rekaman uji, foto pengkabelan, log versi) bagi audit mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR (Mean Time To Repair, jam); rasio lulus putaran pertama (First-Pass Yield, FPY = N_lulus / N_total × 100%); daftar punch list kategori A, B, dan C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung FPY = (N_lulus / N_total) × 100%. Kelompokkan temuan gagal ke Kategori A (menghambat keselamatan/operasi), Kategori B (fungsional non-kritis), dan Kategori C (kosmetik/dokumentasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 240 butir uji FAT, 216 lulus putaran pertama sehingga FPY = 90,0%, dengan 3 temuan Kategori A, 9 Kategori B, dan 12 Kategori C. Seluruh Kategori A wajib ditutup sebelum pengiriman panel. Latihan: Jika 180 dari 200 uji lulus dengan 2 temuan Kategori A, hitung FPY dan tentukan status pelepasan pengiriman.</p>
  <h4>Batas Cakupan</h4><p>Angka perbandingan biaya relatif bersifat konseptual manajemen proyek rekayasa dan bergantung pada jenis industri serta kontrak.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju perencanaan FAT di Bab 3 dan pelaporan kesiapan produksi di Bab 19. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan panel dikirim ke lokasi hanya untuk mengejar jadwal meski temuan Kategori A belum teratasi, sehingga memicu keterlambatan jauh lebih lama saat SAT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Keselamatan Pengujian, LOTO, dan Persiapan Area Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prosedur keselamatan wajib sebelum membuka panel listrik, memasang alat ukur, atau melakukan pengujian PLC di lapangan sesuai OSHA 29 CFR 1910.147 dan IEC 60204-1:2016+AMD1:2021.</p>
  <details>
  <summary><h3>A. Pengendalian energi berbahaya (LOTO) menurut OSHA 29 CFR 1910.147</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengendalian energi berbahaya (LOTO) menurut OSHA 29 CFR 1910.147 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan enam langkah isolasi energi berbahaya sebelum inspeksi fisik, penarikan ulang kabel, atau penggantian modul PLC.</p>
  <h4>Poin bahasan</h4><p>Persiapan pemadaman, shutdown teratur, isolasi sumber energi (listrik, pneumatik, hidrolik, gravitasi), pemasangan gembok/label pribadi, pelepasan energi tersimpan, dan verifikasi nol energi (zero-energy verification).</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO (Lockout/Tagout); authorized employee; affected employee; energi tersimpan (kapasitor DC bus VFD, tekanan udara sisa, pegas/beban gantung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan OSHA 1910.147(d): (1) identifikasi semua sumber energi; (2) matikan mesin secara teratur; (3) putuskan isolator utama; (4) pasang gembok dan tag pribadi; (5) lepaskan/tahan energi sisa; (6) buktikan mati dengan mencoba start dan mengukur tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum membuka terminal kabel motor 380 V AC yang terhubung ke VFD, matikan pemutus utama, pasang gembok LOTO pribadi, tunggu pengosongan kapasitor DC bus sesuai manual pabrikan, lalu ukur fasa-ke-fasa dan fasa-ke-tanah hingga terbaca 0 V. Latihan: Urutkan prosedur LOTO kelompok (group lockout) saat tiga teknisi memeriksa satu panel utama bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prosedur isolasi aman untuk komisioning dan troubleshooting; program K3 korporat dan sertifikasi ahli K3 berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keselamatan wajib bagi Bab 4, Bab 5, Bab 7, dan Bab 10 hingga Bab 17. Sumber: OSHA 29 CFR 1910.147; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan tombol Stop HMI atau tombol Emergency Stop sebagai pengganti isolasi energi utama sebelum menyentuh terminal bertegangan.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan peralatan listrik mesin menurut IEC 60204-1:2016+AMD1:2021</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keselamatan peralatan listrik mesin menurut IEC 60204-1:2016+AMD1:2021 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami persyaratan dasar proteksi kejut listrik, pengikatan protektif (bonding PE), dan penandaan warna penghantar pada panel PLC.</p>
  <h4>Poin bahasan</h4><p>Proteksi terhadap kontak langsung dan tidak langsung, kesinambungan sirkuit pengikatan protektif (PE), identifikasi penghantar dan terminal (IEC 60445 sebagaimana dirujuk IEC 60204-1), serta proteksi arus lebih rangkaian kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>PE (Protective Earth, hijau-kuning); MCB/MCCB; PELV (Protective Extra-Low Voltage) 24 V DC; penghalang IP2X/IPXXB terhadap sentuh jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara visual dan terukur: (1) penampang penghantar PE sesuai rating; (2) setiap pintu panel logam berengsel memiliki kabel bonding fleksibel ke rel PE; (3) terminal 230 V AC terpisah fisik atau bersekat dari rangkaian 24 V DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel kendali PLC 24 V DC dengan pasokan primer 230 V AC, sisi negatif (0 V) rangkaian kontrol PELV dihubungkan ke PE pada satu titik referensi sesuai spesifikasi sistem untuk mencegah tegangan mengambang. Latihan: Identifikasi empat ketidaksesuaian umum saat membandingkan tata letak panel aktual terhadap IEC 60204-1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain papan hubung bagi tegangan menengah atau tinggi di atas 1.000 V AC / 1.500 V DC.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan checklist pra-start-up pada Bab 4 dan dokumentasi as-built di Bab 15. Sumber: IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menghapus atau memutus sambungan PE ke sasis panel untuk mencoba menghilangkan gangguan noise sinyal analog.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan rating kategori CAT dan pemeriksaan alat ukur tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan rating kategori CAT dan pemeriksaan alat ukur tegangan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih multimeter dan kabel uji dengan kategori tegangan lebih (CAT) yang tepat untuk lokasi pengukuran panel kontrol industri.</p>
  <h4>Poin bahasan</h4><p>Perbedaan CAT II (beban plug-in), CAT III (distribusi tetap dalam gedung, panel mesin, busbar), dan CAT IV (sumber utilitas/incoming utama). Prinsip uji-sebelum-dan-sesudah (live-dead-live) menggunakan sumber tegangan diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating tegangan kerja (mis. 600 V / 1.000 V); kategori CAT II/III/IV; metode live-dead-live; sekring HRC pada kanal arus multimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi mati: (1) uji multimeter pada sumber hidup yang diketahui; (2) ukur seluruh kombinasi konduktor (L1-L2, L2-L3, L3-L1, L-N, L-PE, N-PE) di titik kerja; (3) uji kembali multimeter pada sumber hidup yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran terminal keluaran MCB di dalam panel otomasi mesin 400 V AC tiga fasa mensyaratkan multimeter minimal CAT III 600 V dengan probe terisolasi dan penutup ujung minimal sesuai batas aman. Latihan: Tentukan kategori CAT minimum untuk tiga titik uji: incoming panel utama gedung, terminal input VFD 400 V, dan adaptor meja 24 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pelatihan dasar kelistrikan bertegangan tinggi; fokus pada kesiapan alat ukur teknisi kontrol.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penggunaan multimeter dan clamp meter secara rinci pada Bab 7. Sumber: IEC 60204-1:2016+AMD1:2021; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan 400 V AC menggunakan probe di soket arus (A/mA) sehingga memicu hubung singkat dan percikan busur listrik (arc flash).</p>
  </details>
  <details>
  <summary><h3>D. Batas aman saat pengujian bertegangan dan forcing output sementara</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas aman saat pengujian bertegangan dan forcing output sementara pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola risiko ketika pengujian atau pelacakan sinyal memaksa panel dalam kondisi bertegangan sesuai prinsip izin kerja dan penghalang fisik.</p>
  <h4>Poin bahasan</h4><p>Penerapan pengujian terisolasi sebelum pengujian bertegangan. Ketentuan OSHA 1910.147(f)(1) untuk pelepasan sementara LOTO guna pengujian/pemosisian. Komunikasi radio dua arah antara operator di panel dan pengamat di dekat aktuator bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Test-and-position exception; spotter (pengamat keselamatan); zona bahaya gerak mesin; izin kerja bertegangan (energized work permit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur test-and-position: (1) singkirkan alat dan personel dari zona gerak mesin; (2) lepas gembok sementara hanya oleh petugas berwenang; (3) beri energi dan amati hasil singkat; (4) matikan dan pasang ulang LOTO bila perlu perbaikan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengaktifkan force pada output solenoid katup pneumatik yang menggerakkan silinder penjepit, pengamat memastikan seluruh area bebas tangan/benda dan tekanan udara dibatasi sementara pada mode uji. Latihan: Susun daftar lima hal wajib yang diverifikasi melalui radio sebelum menyalakan panel dalam kondisi pintu terbuka untuk pengukuran 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Larangan keras mengabaikan fungsi keselamatan perangkat keras (hardwired E-Stop) atau melakukan bypass interlock secara permanen.</p>
  <h4>Keterkaitan</h4><p>Menopang praktik diagnosis online dan forcing aman pada Bab 8. Sumber: OSHA 29 CFR 1910.147(f)(1); IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal force aktif pada output motor setelah selesai pengujian lalu meninggalkan mesin dalam mode otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya energi tersimpan pada VFD, aktuator pneumatik, dan beban gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahaya energi tersimpan pada VFD, aktuator pneumatik, dan beban gravitasi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan mengendalikan energi sisa yang tetap berbahaya meskipun pemutus listrik utama sudah diposisikan OFF.</p>
  <h4>Poin bahasan</h4><p>Tegangan sisa kapasitor DC bus pada variable frequency drive (VFD). Tekanan udara sisa pada tabung/silinder pneumatik setelah katup suplai ditutup. Energi potensial gravitasi pada elevator, lengan tekan, atau katup bermuatan pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan DC bus (~√2 × V_line ≈ 565 V DC pada sistem 400 V AC); waktu pengosongan t_discharge; katup buang (dump valve) pneumatik; pin pengunci mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga sumber sisa: (1) ukur tegangan DC bus VFD pasca-waktu tunggu pabrikan (mis. 5–10 menit) hingga di bawah batas aman (&lt; 30–50 V DC); (2) buka dump valve pneumatik dan pastikan manometer menunjuk 0 bar; (3) pasang penyangga mekanis pada beban vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel dengan VFD 400 V AC, tegangan DC bus saat penuh sekitar 566 V DC. Mematikan MCB tanpa menunggu pengosongan kapasitor tetap menimbulkan risiko sengatan fatal. Latihan: Rancang daftar titik buang energi sisa untuk satu sel otomasi yang berisi VFD, silinder pneumatik vertikal, dan konveyor gravitasi.</p>
  <h4>Batas Cakupan</h4><p>Waktu tunggu aktual pengosongan kapasitor wajib mengikuti datasheet VFD pabrikan yang digunakan di lapangan.</p>
  <h4>Keterkaitan</h4><p>Berlaku pada seluruh inspeksi fisik di Bab 4, Bab 10, dan Bab 17. Sumber: OSHA 29 CFR 1910.147(d)(5); IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Membuka penutup terminal VFD segera setelah lampu layar HMI padam tanpa menunggu dan mengukur tegangan DC bus sebenarnya.</p>
  </details>
  <details>
  <summary><h3>F. Alat pelindung diri, tata ruang panel, dan pencatatan izin kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah alat pelindung diri, tata ruang panel, dan pencatatan izin kerja pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan perlengkapan APD dasar, kerapian area uji (housekeeping), dan catatan izin kerja selama komisioning di area pabrik aktif.</p>
  <h4>Poin bahasan</h4><p>APD dasar untuk pekerjaan panel kontrol (kacamata keselamatan, sepatu isolasi/safety, sarung tangan sesuai bahaya). Pembatas barikade di sekitar panel terbuka. Formulir izin kerja (Permit to Work) dan daftar nama personel.</p>
  <h4>Definisi &amp; notasi</h4><p>APD (Alat Pelindung Diri); PTW (Permit to Work); arc flash boundary (dirujuk ke analisis insiden energi kelistrikan situs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memulai pekerjaan di area pabrik: (1) terbitkan PTW sesuai prosedur situs; (2) pasang pembatas area minimal dan papan peringatan; (3) pastikan jalur evakuasi tidak terhalang laptop atau tangga; (4) simpan dokumentasi foto kondisi sebelum dan sesudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel kontrol di sisi jalur forklift wajib diberi penghalang kerucut dan pita peringatan minimal saat pintu terbuka dan kabel laptop memanjang di lantai. Latihan: Buat matriks hubungan antara 4 jenis tugas komisioning (inspeksi visual dingin, pengukuran 24 V DC, pengukuran 400 V AC, uji gerak aktuator) dengan jenis izin kerja dan APD minimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung besaran energi insiden arc flash penuh; perhitungan tersebut merujuk pada studi kelistrikan sistem daya situs.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka tahap uji penerimaan pabrik di Bab 3. Sumber: OSHA 29 CFR 1910.147; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Bekerja seorang diri di panel bertegangan aktif di area bising tanpa pengamat dan tanpa papan peringatan pintu terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Factory Acceptance Test (FAT): Perencanaan dan Eksekusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan dokumen, skenario uji, simulasi I/O, dan manajemen temuan FAT di bengkel integrator panel sebelum peralatan dikirim ke situs sesuai IEC 62381:2024.</p>
  <details>
  <summary><h3>A. Tujuan, prasyarat, dan dokumen acuan FAT sesuai IEC 62381:2024</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tujuan, prasyarat, dan dokumen acuan FAT sesuai IEC 62381:2024 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket dokumen pra-FAT agar pengujian di pabrik berjalan objektif dan dapat ditelusuri ke spesifikasi proyek.</p>
  <h4>Poin bahasan</h4><p>Dokumen input wajib: URS (User Requirement Specification), FDS (Functional Design Specification), daftar I/O (I/O list), diagram pengkabelan, dan peta komunikasi. Perbedaan peran saksi (vendor, klien, pihak ketiga). Syarat kesiapan internal (pre-FAT) sebelum mengundang klien.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT; URS; FDS; Pre-FAT; dokumen uji (test protocol / test script); witness point dan hold point.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kesiapan FAT: Verifikasi kelengkapan gambar → Selesaikan Pre-FAT internal → Distribusikan protokol uji H-7 → Laksanakan FAT bersama saksi → Tanda tangani berita acara FAT bersyarat atau penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa daftar I/O yang dibekukan revisinya, teknisi bisa menguji alamat kanal yang berbeda dari kode program PLC terbaru. Latihan: Buat daftar tujuh dokumen wajib dan tanda tangan persetujuan yang harus tersedia pada map pembukaan FAT satu panel kendali pompa.</p>
  <h4>Batas Cakupan</h4><p>Mencakup FAT sistem PLC/SCADA otomasi pabrik; pengujian mekanis mesin berat (mis. uji hidrostatik bejana) mengikuti standar mekanik terkait.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan payung normatif dari Bab 1C dan mendahului SAT di Bab 6. Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Mengundang klien menghadiri FAT sebelum Pre-FAT internal selesai sehingga waktu saksi habis hanya untuk memperbaiki salah sambung dasar.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi visual, mekanis, dan kelengkapan penandaan panel di pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah inspeksi visual, mekanis, dan kelengkapan penandaan panel di pabrik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi mutu perakitan panel PLC sebelum daya listrik dinyalakan secara penuh.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan dimensi panel, rating IP, kerapian trunking/duct kabel, pelabelan komponen sesuai skema, penomoran ferrule dua ujung, ruang kosong pendinginan (derating/clearance), dan torsi pengencangan baut busbar serta terminal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating IP (Ingress Protection, mis. IP54); ferrule penanda; clearance termal; label tanda bahaya tegangan; daftar komponen (BOM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist visual terstruktur dari atas ke bawah: (1) eksterior dan gasket pintu; (2) pelat pemasangan dan jarak komponen panas; (3) label dan kesesuaian BOM; (4) kekencangan mekanis terminal (pull test lembut &amp; tanda torsi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap modul PLC harus memiliki label alamat slot/rack yang identik dengan gambar pengkabelan serta jarak bebas ventilasi atas-bawah sesuai lembar data pabrikan. Latihan: Susun 10 butir inspeksi visual kritis pada panel PLC berisi VFD dan catu daya 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Uji perlindungan IP dengan semprotan air langsung tidak dilakukan pada FAT rutin kecuali dipersyaratkan kontrak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sebelum uji fungsional bertegangan pada Bab 3C dan diselaraskan kembali di Bab 4. Sumber: IEC 62381:2024; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji tarik ringan pada kabel ferrule sehingga sambungan longgar baru terlepas saat getaran transportasi ke lokasi pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Matriks uji I/O diskrit dan analog menggunakan simulator</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks uji I/O diskrit dan analog menggunakan simulator pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengujian menyeluruh atas setiap titik input dan output PLC menggunakan sakelar uji serta kalibrator sinyal di lingkungan pabrik.</p>
  <h4>Poin bahasan</h4><p>Simulasi input digital (24 V DC NPN/PNP), verifikasi respon indikator LED modul dan tag PLC. Simulasi output digital dengan beban uji/lampu. Simulasi sinyal analog 4–20 mA dan 0–10 V di lima titik (0%, 25%, 50%, 75%, 100%).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji lima titik (0%, 25%, 50%, 75%, 100%); kalibrator loop arus; titik cek gagal-aman (fail-safe state); rasio kesalahan skala (% span).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung deviasi simulasi: e = |nilai_tampil - nilai_target| / rentang × 100%. Bandingkan terhadap ambang terima (mis. ≤ 0,5% span untuk instrumentasi standar). Catat setiap kanal di lembar I/O check.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sensor tekanan 0–100 bar (4–20 mA), suntikkan 13,6 mA (60% span). Nilai yang harus terbaca adalah 60,00 bar. Jika tampil 60,80 bar, deviasi = 0,80% (&gt; 0,5%) sehingga parameter scaling perlu diperiksa. Latihan: Buat tabel nilai arus ideal dan nilai teknik pada uji 5 titik untuk sensor suhu -20 °C sampai 180 °C.</p>
  <h4>Batas Cakupan</h4><p>Simulator hanya memverifikasi panel hingga blok terminal antarmuka; keutuhan kabel lapangan dan sensor asli baru diuji pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan teknik alat bantu pada Bab 7 dan uji loop lapangan di Bab 5. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu atau dua kanal sampel per modul lalu mengasumsikan seluruh kanal lain pada modul yang sama sudah benar.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian sekuens logika, interlock, dan skenario kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian sekuens logika, interlock, dan skenario kegagalan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran eksekusi program kontrol pada kondisi normal, abnormal, pemadaman daya, dan pemulihan.</p>
  <h4>Poin bahasan</h4><p>Skenario operasi normal (auto/manual), urutan start-up dan shutdown, pengujian setiap kondisi interlock, simulasi sinyal sensor putus (open wire), simulasi kehilangan komunikasi HMI/slave, serta uji perilaku pasca-mati listrik (power-fail recovery).</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock proses; mode Auto/Manual/Maintenance; open-wire fault (&lt; 3,6 mA untuk NAMUR NE43); uji pemulihan daya (restart behavior).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan skrip uji dengan format: ID Uji → Prasyarat → Aksi/Injeksi → Hasil Diharapkan (FDS) → Hasil Aktual → Status (Lulus/Gagal) → Bukti Foto/Log.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pompa sedang berjalan di mode Auto dan simulasi input arus diubah ke 2,0 mA (putus kabel), PLC harus segera memunculkan alarm 'Sensor Fault' dan memindahkan sistem ke kondisi aman tanpa menjalankan aktuator secara membabi buta. Latihan: Tulis skrip uji 4 skenario abnormal untuk sistem pengisian tangki dengan dua pompa dan dua sakelar level.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup validasi performa keselamatan fungsional (SIL/PL) formal yang diuji terpisah sesuai standar keselamatan mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji I/O pada Bab 3C dan menjadi acuan uji ulang saat SAT di Bab 6. Sumber: IEC 62381:2024; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji jalur sukses (happy path) sehingga logika penanganan gangguan dan pemulihan pasca-mati listrik tidak pernah teruji.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen punch list kategori A, B, C dan kriteria kelulusan FAT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah manajemen punch list kategori A, B, C dan kriteria kelulusan FAT pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkategorikan seluruh ketidaksesuaian yang muncul selama FAT dan menentukan syarat pelepasan pengiriman peralatan.</p>
  <h4>Poin bahasan</h4><p>Definisi Kategori A (kritis/menghalangi keselamatan atau fungsi utama), Kategori B (cacat fungsional minor dengan workaround sementara), dan Kategori C (kosmetik, label minor, atau pembaruan dokumen). Verifikasi penutupan temuan (re-test sign-off).</p>
  <h4>Definisi &amp; notasi</h4><p>Punch list; Kategori A/B/C; release for shipment; bukti penutupan (closure evidence).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: Kategori A &gt; 0 → tahan pengiriman hingga diperbaiki dan diuji ulang. Kategori A = 0 dan B/C disepakati bertenggat → rilis bersyarat (conditional FAT pass).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 240 butir uji, ditemukan 3 Kategori A (salah satu di antaranya interlock level tinggi gagal memutus pompa), 9 Kategori B, dan 12 Kategori C. Setelah perbaikan dan re-test seluruh 3 temuan Kategori A, panel baru boleh dikirim. Latihan: Klasifikasikan 4 temuan (label kabel pudar, salah polaritas output alarm, waktu tunda pompa 5 s bukan 3 s, E-Stop tidak memutus suplai katup) ke Kategori A/B/C.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan kontrak klien tertentu dapat menetapkan batas Kategori B = 0 sebelum pelepasan pengiriman.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan laporan komisioning akhir pada Bab 19. Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menutup item punch list hanya lewat konfirmasi lisan tanpa pengujian ulang fisik dan tanpa menyimpan tanda bukti foto atau tangkapan layar.</p>
  </details>
  <details>
  <summary><h3>F. Pembekuan versi kode, pengemasan, dan perlindungan panel saat pengiriman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembekuan versi kode, pengemasan, dan perlindungan panel saat pengiriman pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin kesamaan antara perangkat lunak yang lulus FAT dan perangkat keras yang tiba di lokasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Pencatatan checksum/hash berkas proyek PLC dan HMI pasca-FAT. Penyimpanan arsip baseline. Perlindungan fisik selama pengiriman (anti-lembap desiccant, penyangga getar, penutupan celah kabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline FAT; checksum proyek (SHA-256); desiccant; daftar periksa pengemasan (packing list).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pasca-FAT: (1) ekspor arsip lengkap proyek PLC/HMI/VFD; (2) catat versi firmware dan nilai SHA-256; (3) lepas atau kunci baterai/komponen berat yang rawan lepas saat getaran; (4) segel pintu panel dan catat indikator benturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan arsip proyek bernama 'LINE03_FAT_BASE_v1.0.zap' beserta checksum SHA-256 memudahkan pembuktian di lokasi jika muncul perbedaan parameter setelah transportasi. Latihan: Buat checklist 6 item untuk memastikan isi panel tidak berubah dari FAT hingga tiba di gudang situs.</p>
  <h4>Batas Cakupan</h4><p>Strategi backup jangka panjang dan aturan 3-2-1 dibahas lebih mendalam pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjembatani akhir Bab 3 (FAT) menuju inspeksi penerimaan dan pra-start-up di Bab 4. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirim panel yang masih menyisakan file program revisi sementara tanpa mengarsipkan versi yang telah disaksikan dan ditandatangani saat FAT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Checklist Pra-Start-Up dan Pemeriksaan Mekanis-Elektrikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pemeriksaan kondisi fisik, integritas isolasi, bonding protektif, serta kesiapan catu daya panel di lokasi pabrik sebelum listrik dinyalakan pertama kali.</p>
  <details>
  <summary><h3>A. Inspeksi penerimaan fisik pasca-pengiriman dan kondisi lingkungan situs</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah inspeksi penerimaan fisik pasca-pengiriman dan kondisi lingkungan situs pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan panel PLC bebas dari kerusakan transportasi, kelembapan, dan kontaminasi debu konstruksi sebelum dipasang dan diberi daya.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan indikator benturan, penyok sasis, kondensasi internal, debu logam/semen, kesesuaian suhu ruang panel terhadap spesifikasi IEC 61131-2, serta kelengkapan kunci dan akses pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu operasi normal PLC (umumnya 0 °C hingga 55 °C atau 60 °C tergantung pabrikan); kelembapan relatif non-kondensasi (5–95%); ruang kerja depan panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi kering di lokasi: (1) buka panel dan periksa bau/kelembapan; (2) bersihkan serpihan logam bor/debu konstruksi dengan vakum ESD (bukan udara tiup bertekanan); (3) periksa kesesuaian level lantai dan getaran sekitar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengeboran lubang gland kabel di atas rak PLC terbuka dapat menjatuhkan gram besi ke celah ventilasi modul yang berpotensi memicu hubung singkat saat daya dinyalakan. Latihan: Sebutkan 5 langkah mitigasi jika panel ditemukan lembap akibat kondensasi di pagi hari sebelum start-up.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi sipil ruang kontrol atau desain HVAC gedung.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengemasan pasca-FAT di Bab 3F menuju uji isolasi Bab 4B. Sumber: IEC 61131-2:2017; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan semprotan udara kompresor untuk meniup debu di dalam panel, yang justru mendorong partikel konduktif masuk lebih dalam ke slot backplane.</p>
  </details>
  <details>
  <summary><h3>B. Uji kontinuitas pengikatan protektif (PE) dan sistem pentanahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji kontinuitas pengikatan protektif (PE) dan sistem pentanahan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi resistansi rendah jalur proteksi pentanahan dari seluruh bagian logam panel dan sasis mesin ke terminal PE utama.</p>
  <h4>Poin bahasan</h4><p>Prinsip kontinuitas PE menurut IEC 60204-1. Perbedaan fungsi pentanahan protektif (PE) dan pentanahan fungsional/pelindung sinyal (shield/FE). Pengukuran resistansi jalur PE dan pemeriksaan baut anti-kendor.</p>
  <h4>Definisi &amp; notasi</h4><p>PE (Protective Earth); FE (Functional Earth); nilai acuan kontinuitas pengikatan protektif yang sangat rendah (orde &lt; 0,1 Ω hingga &lt; 0,5 Ω bergantung metode/panjang kabel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan daya utama mati (LOTO), lalu ukur kontinuitas dari terminal PE utama menuju: pintu panel, pelat dasar, bodi catu daya logam, sasis motor/konveyor, dan rel DIN terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pintu panel berengsel hanya mengandalkan engsel cat tanpa kabel bonding PE terpisah, sambungan tersebut tidak memenuhi persyaratan kontinuitas andal dan berisiko saat terjadi kegagalan isolasi. Latihan: Susun daftar enam titik pengukuran PE wajib pada instalasi lini konveyor bermotor tiga fasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengukuran resistivitas tanah gedung atau sistem penangkal petir eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keamanan dasar sebelum penyalaan catu daya pada Bab 4E. Sumber: IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kabel drain shield sinyal analog secara sembarangan di banyak titik tanpa memahami beda potensial tanah yang memicu ground loop.</p>
  </details>
  <details>
  <summary><h3>C. Uji resistansi isolasi (megger) kabel lapangan dan proteksi modul PLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji resistansi isolasi (megger) kabel lapangan dan proteksi modul PLC pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengujian resistansi isolasi kabel sebelum menyambungkannya ke terminal elektronik sensitif PLC dan VFD.</p>
  <h4>Poin bahasan</h4><p>Pemilihan tegangan uji megger sesuai rating kabel (umumnya 500 V DC untuk kabel kontrol/sinyal 24 V–230 V yang terlepas dari elektronik). Koreksi kasar efek suhu terhadap nilai resistansi isolasi. Kewajiban melepas PLC, HMI, sensor elektronik, dan VFD sebelum injeksi tegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi R_iso (MΩ); batas minimum umum pra-start-up (≥ 1 MΩ per IEC 60204-1 atau jauh lebih tinggi untuk kabel baru sesuai praktik proyek, mis. ≥ 100 MΩ); koreksi suhu sekitar 50% tiap kenaikan 10 K pada isolasi organik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: (1) lepaskan kedua ujung kabel dari modul PLC, HMI, dan VFD; (2) hubungkan uji konduktor-ke-konduktor dan konduktor-ke-PE; (3) catat nilai R_iso stabil setelah 60 detik; (4) buang muatan kapasitif kabel pasca-uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel kontrol memiliki R_iso = 200 MΩ pada 20 °C. Saat diuji di lingkungan gudang bersuhu 40 °C (naik 20 K), nilai terukur yang diharapkan turun sekitar 200 × 0,5² = 50,0 MΩ. Latihan: Mengapa tegangan uji 500 V DC atau 1.000 V DC tidak boleh langsung diterapkan saat kabel masih menempel pada modul input analog 4–20 mA?</p>
  <h4>Batas Cakupan</h4><p>Batas penerimaan definitif mengikuti kode kabel proyek dan spesifikasi pabrikan; jangan melakukan uji dielektrik tegangan tinggi berulang tanpa alasan.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan fatal sebelum uji loop I/O di Bab 5. Sumber: IEC 60204-1:2016+AMD1:2021; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan megger pada kabel yang masih terpasang ke kartu analog PLC sehingga merusak dioda proteksi dan rangkaian pengkondisi sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan polaritas, urutan fasa, dan kekencangan terminal kontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan polaritas, urutan fasa, dan kekencangan terminal kontrol pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh pengkabelan daya, kontrol AC/DC, serta urutan fasa suplai motor telah tepat sebelum penyalaan perdana.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan urutan fasa L1-L2-L3 (rotasi kanan/kiri), pengikatan netral, polaritas +24 V / 0 V pada blok distribusi DC, pemisahan kanal daya dan sinyal untuk menekan EMI, serta tanda torsi baut terminal.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan fasa (R-S-T / L1-L2-L3); pengukur urutan fasa (phase sequence meter); nilai torsi baut terminal (N·m sesuai pabrikan blok terminal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa satu jalur tiap waktu: (1) verifikasi kesesuaian penampang kabel terhadap rating MCB; (2) periksa jalur kabel sinyal terpisah dari kabel motor VFD; (3) konfirmasi polaritas setiap sekring/MCB beban 24 V DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membalik dua fasa pada motor pompa sentrifugal menyebabkan putaran terbalik dengan debit turun drastis dan potensi kerusakan segel mekanis. Latihan: Buat tabel pemeriksaan pemisahan kabel minimal antara saluran 400 V AC VFD dan kabel 4–20 mA sepanjang 20 meter.</p>
  <h4>Batas Cakupan</h4><p>Nilai jarak pisah EMI definitif mengikuti standar instalasi pabrikan drive dan spesifikasi EMC situs.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penyalaan catu daya bertahap pada Bab 4E. Sumber: IEC 60204-1:2016+AMD1:2021; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel motor VFD tak berpelindung (unshielded) di dalam satu duct plastik bersama kabel sinyal analog 4–20 mA.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan jatuh tegangan dan penyalaan bertahap catu daya 24 V DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perhitungan jatuh tegangan dan penyalaan bertahap catu daya 24 V DC pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung drop tegangan saluran distribusi 24 V DC serta menerapkan prosedur first energization secara bertahap dari hulu ke hilir.</p>
  <h4>Poin bahasan</h4><p>Rumus resistansi loop konduktor tembaga dan jatuh tegangan DC. Toleransi tegangan catu PLC sesuai IEC 61131-2 (umumnya 24 V DC dengan rentang kerja nominal 20,4–28,8 V DC). Urutan menyalakan MCB utama → catu 24 V DC → CPU PLC → modul I/O → aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>V_drop = I × R_loop; R_loop = 2 × ρ × L / A (ρ_Cu ≈ 0,0172 Ω·mm²/m); V_load = V_s - V_drop; ambang batas IEC 61131-2: 20,4 V DC (-15%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_loop untuk kabel tembaga. Pastikan V_drop pada beban puncak ≤ 5% (ideal ≤ 1,2 V untuk 24 V DC) atau minimal V_load tetap aman di atas 20,4 V DC bahkan dengan margin. Nyalakan pemutus daya satu per satu sambil mengamati arus awal dan indikator status.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban 4,5 A pada jarak searah 35 m menggunakan kabel tembaga 1,5 mm² menghasilkan R_loop = 2 × 0,0172 × 35 / 1,5 = 0,8027 Ω dan V_drop = 4,5 × 0,8027 = 3,612 V (15,05%), sehingga V_load = 20,388 V (di bawah batas 20,4 V DC!). Latihan: Hitung ulang V_drop dan V_load jika kabel diperbesar menjadi 4,0 mm² dan tentukan apakah memenuhi target jatuh tegangan ≤ 6%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menggunakan ρ tembaga pada suhu ruang ~20 °C; pada lingkungan panel panas perlu faktor koreksi suhu tembaga.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan analisis brownout CPU pada Bab 13 dan pemilihan power supply. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 2 dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan seluruh MCB beban lapangan sekaligus saat first energization sehingga jika terjadi hubung singkat sulit melacak cabang penyebab.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi awal indikator LED modul PLC, catu daya, dan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi awal indikator LED modul PLC, catu daya, dan jaringan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati kode status lampu indikator dasar pada CPU, power supply, modul I/O, dan switch jaringan tepat setelah penyalaan bertahap.</p>
  <h4>Poin bahasan</h4><p>Arti umum indikator RUN, STOP, ERROR/SF, BF (Bus Fault), dan DC OK pada catu daya. Pemeriksaan status baterai atau superkapasitor cadangan. Pencatatan log boot pertama sebelum masuk ke uji loop lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>SF (System Fault); BF (Bus Fault); DC OK; Link/Act pada port Ethernet; status diagnostik boot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati secara berurutan dalam 60 detik pertama: (1) pastikan tegangan keluaran 24 V DC stabil (mis. 24,0–24,5 V DC) dan bebas kedip; (2) catat seluruh LED merah/kuning yang menyala; (3) pastikan switch Ethernet menunjukkan link stabil pada port aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika LED SF menyala merah segera setelah CPU boot namun tidak ada perubahan kabel dari FAT, periksa kemungkinan modul I/O tidak terpasang rapat di backplane setelah getaran pengiriman. Latihan: Susun tabel diagnosis cepat untuk tiga kombinasi LED: PSU DC OK padam, CPU RUN hijau + BF merah, dan I/O tidak menyala sama sekali.</p>
  <h4>Batas Cakupan</h4><p>Warna dan arti kode kedip LED spesifik harus selalu dikonfirmasi pada manual perangkat keras pabrikan PLC terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 4 dan pembuka langsung bagi uji loop lapangan di Bab 5. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan LED kuning peringatan baterai lemah karena sistem masih tampak berjalan normal saat listrik pabrik belum pernah padam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Uji Loop I/O Diskrit dan Analog di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur verifikasi point-to-point dari sensor/aktuator fisik di lapangan hingga ke tag PLC dan layar HMI/SCADA.</p>
  <details>
  <summary><h3>A. Prinsip uji point-to-point dan koordinasi dua personel lapangan-panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah prinsip uji point-to-point dan koordinasi dua personel lapangan-panel pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan verifikasi sambungan fisik dan pengalamatan logis setiap titik I/O tanpa melewatkan satu kanal pun.</p>
  <h4>Poin bahasan</h4><p>Alur uji loop end-to-end (lapangan → kotak sambung → blok terminal → modul I/O → tag PLC → tampilan HMI). Aturan konfirmasi dua arah menggunakan radio (tag number, alamat kanal, status awal dan akhir). Penandaan warna stabilo pada daftar I/O (kuning: terhubung, hijau: lulus).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop check; tag number (mis. PT-101, LS-204); cross-check alamat fisik vs logis; daftar punch list I/O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) teknisi lapangan mengidentifikasi tag fisik; (2) aktifkan atau stimulasi sensor aktual; (3) teknisi panel mengonfirmasi perubahan LED modul dan bit/nilai pada watch table PLC; (4) kedua pihak mencatat waktu dan inisial pada formulir loop check.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sakelar batas pintu LS-104, teknisi lapangan menekan tuas fisik secara penuh; teknisi panel mengonfirmasi alamat %I1.3 berubah 0→1 dan kembali 1→0 saat dilepas. Latihan: Susun prosedur konfirmasi radio untuk menguji 4 sakelar level tangki agar tidak terjadi kesalahan pengaktifan kanal yang bersebelahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi database historian atau tata letak halaman SCADA (milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kesiapan panel dari Bab 4 dan melengkapi uji simulasi FAT di Bab 3C. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji dengan cara mem-bypass/jumper di dalam blok terminal panel saja sehingga salah pasang kabel atau polaritas sensor di lapangan tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi dan verifikasi input diskrit sinking vs sourcing (PNP/NPN)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konfigurasi dan verifikasi input diskrit sinking vs sourcing (PNP/NPN) pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesesuaian tipe keluaran sensor (PNP/NPN) dengan konfigurasi terminal common modul input digital PLC.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arus masuk (sinking input dengan sensor PNP) dan arus keluar (sourcing input dengan sensor NPN). Pengecekan tegangan sisa (leakage current) pada sensor dua kawat yang berisiko terbaca HIGH palsu. Verifikasi ambang logika 1 dan 0 IEC 61131-2.</p>
  <h4>Definisi &amp; notasi</h4><p>PNP (sourcing output / arus keluar ke input); NPN (sinking output / arus masuk dari input); tegangan kerja logika '1' umum pada 24 V DC (&gt; 11–15 V DC) dan '0' (&lt; 5 V DC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan antara terminal input dan common (0 V DC untuk PNP atau +24 V DC untuk NPN) saat sensor OFF dan ON. Pastikan berada di luar daerah tak tentu (undefined band) agar pembacaan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor induktif NPN dihubungkan ke modul input PLC yang terminal common-nya diikat ke 0 V DC menyebabkan tidak ada arus pemicu saat sensor aktif; LED modul tetap padam meski LED sensor menyala. Latihan: Gambar alur arus tertutup untuk pasangan sensor PNP 3-kawat dengan modul input digital sinking 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain internal rangkaian optocoupler kartu PLC berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemecahan masalah I/O diskrit pada Bab 10. Sumber: Petruzella (2023), Bab 2; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan sensor PNP dan NPN secara campur pada satu grup common modul input yang tidak mendukung pemisahan common.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian output diskrit: relai, transistor, kontaktor, dan solenoid</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian output diskrit: relai, transistor, kontaktor, dan solenoid pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi fungsi pensaklaran, kapasitas arus, serta proteksi kejut balik beban induktif pada seluruh kanal output.</p>
  <h4>Poin bahasan</h4><p>Perbedaan output relai (AC/DC, batas siklus mekanis) vs transistor (DC cepat, polaritas tetap) vs triac (AC). Kebutuhan dioda flyback pada koil DC dan RC snubber/MOV pada koil AC untuk menekan lonjakan tegangan induktif. Pengukuran energi induktif tersimpan.</p>
  <h4>Definisi &amp; notasi</h4><p>E_koil = 0,5 × L × I² (J); dioda flyback (freewheeling diode); arus beban maks per kanal dan per grup common; tegangan transien induktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi koil: E_koil = 0,5 × L × I². Verifikasi arus beban tetap di bawah 80% rating kanal output untuk margin termal. Pastikan perangkat peredam transien terpasang sedekat mungkin dengan terminal koil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koil solenoid 24 V DC memiliki induktansi L = 0,25 H dan arus mantap I = 0,8 A sehingga menyimpan energi E_koil = 0,5 × 0,25 × 0,8² = 0,080 J (80,0 mJ) yang wajib disalurkan melalui dioda flyback saat output mati. Latihan: Hitung energi induktif tersimpan pada kontaktor berinduktansi 0,40 H dengan arus 0,6 A.</p>
  <h4>Batas Cakupan</h4><p>Untuk beban besar atau tegangan tinggi, output PLC selalu melalui relai perantara (interposing relay) atau kontaktor.</p>
  <h4>Keterkaitan</h4><p>Menopang diagnosis kontak relai lengket dan koil gagal di Bab 10. Sumber: Petruzella (2023), Bab 2; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda flyback terbalik polaritasnya pada koil 24 V DC sehingga menciptakan hubung singkat langsung saat output diaktifkan.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan beban maksimum dan verifikasi loop arus 4–20 mA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perhitungan beban maksimum dan verifikasi loop arus 4–20 mA pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin tegangan dan resistansi beban maksimum pada loop arus dua kawat serta melakukan uji injeksi di lokasi.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm pada loop seri 4–20 mA. Pengaruh tegangan suplai V_s, tegangan minimum kerja transmitter V_tx_min, resistansi kabel bolak-balik, dan impedansi masukan modul PLC (umumnya 250 Ω). Batas deteksi kabel putus menurut NAMUR NE43.</p>
  <h4>Definisi &amp; notasi</h4><p>R_max = (V_s - V_tx_min) / I_max; R_tot = R_plc + R_wire; V_margin = V_s - V_tx_min - (I_max × R_tot); NAMUR NE43: &lt; 3,6 mA (under-range/putus), &gt; 21,0 mA (over-range).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_max pada I_max = 0,020 A. Bandingkan R_tot lapangan terhadap R_max. Lakukan uji loop dari kotak sambung sensor memakai kalibrator mA (mode source/simulate) dan catat tegangan di terminal transmitter pada arus 20 mA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Catu V_s = 24,0 V, V_tx_min = 10,5 V, I_max = 0,020 A menghasilkan R_max = 675,0 Ω. Dengan R_plc = 250,0 Ω dan kabel 180 m bolak-balik (R_wire = 8,46 Ω), diperoleh R_tot = 258,46 Ω, V_drop = 5,169 V, dan V_margin = 8,331 V (aman). Latihan: Jika ditambahkan indikator lokal 250 Ω dan isolator 180 Ω ke loop tersebut, hitung R_tot baru dan putuskan apakah loop masih bekerja normal.</p>
  <h4>Batas Cakupan</h4><p>Nilai resistansi per kilometer kabel mengacu pada konduktor tembaga standar; pastikan memeriksa datasheet kabel instrumen yang terpasang.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan diagnosis analog drift dan open wire pada Bab 11. Sumber: Petruzella (2023), Bab 14; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengukur arus 4–20 mA dengan probe multimeter paralel ke terminal transmitter tanpa memutus loop, sehingga arus terbagi atau merusak sinyal.</p>
  </details>
  <details>
  <summary><h3>E. Scaling, resolusi ADC 12-bit/16-bit, dan verifikasi pembacaan teknik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah scaling, resolusi ADC 12-bit/16-bit, dan verifikasi pembacaan teknik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi ketepatan pemetaan nilai hitungan mentah (raw counts) ADC menjadi satuan teknik (bar, °C, L/menit) di PLC.</p>
  <h4>Poin bahasan</h4><p>Hubungan linier antara arus 4–20 mA, nilai digital ADC (raw count), dan besaran proses. Pengaruh resolusi bit (12-bit vs 16-bit) terhadap besar langkah kuantisasi (LSB) dan sensitivitas drift. Pengujian tiga titik utama (4 mA, 12 mA, 20 mA) dan dua titik antara (8 mA, 16 mA).</p>
  <h4>Definisi &amp; notasi</h4><p>P = ((I - 4) / 16) × (P_max - P_min) + P_min; resolusi = rentang / (C_20 - C_4); LSB (Least Significant Bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah nilai I_uji ke besaran teknik ideal, bandingkan dengan raw count PLC dan nilai scaled di HMI. Hitung galat nol (zero error) dan galat rentang (span error) serta kalibrasi offset bila melebihi batas kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transmitter tekanan 0–100 bar pada modul 12-bit rentang 0–20 mA (0–4095) memiliki rentang hitungan 4–20 mA sebesar 819 hingga 4095 (span = 3276 counts), sehingga resolusi = 100 / 3276 = 0,0305 bar/LSB. Drift arus sebesar 0,16 mA setara pergeseran 1,00 bar (1% span). Latihan: Hitung besaran arus yang harus diinjeksi dan raw count ideal untuk mewakili tekanan 35 bar pada sistem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rumus linier tidak berlaku untuk sensor aliran berbasis orifice/diferensial tekanan sebelum ekstraksi akar kuadrat diterapkan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis drift dan noise analog pada Bab 11. Sumber: Petruzella (2023), Bab 14; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai skala 0–4095 langsung untuk rentang 4–20 mA tanpa mengurangkan offset 819 count sehingga bacaan tekanan nol selalu meleset.</p>
  </details>
  <details>
  <summary><h3>F. Penutupan catatan loop check dan penanganan defisiensi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penutupan catatan loop check dan penanganan defisiensi lapangan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan seluruh hasil loop check ke format yang dapat diaudit serta melacak penyelesaian gangguan sebelum SAT.</p>
  <h4>Poin bahasan</h4><p>Penandatanganan lembar loop test per tag, lampiran foto kalibrasi/tag fisik, pemisahan daftar cacat instalasi lapangan vs kesalahan program. Penerapan penandaan fisik (green tag) pada instrumen yang lulus loop check.</p>
  <h4>Definisi &amp; notasi</h4><p>Green tag (lulus uji loop); red/yellow tag (tertahan/butuh koreksi); traceability lembar uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap akhir hari kerja: (1) rekap persentase loop selesai; (2) distribusikan daftar tag gagal ke subkontraktor listrik/instrumentasi; (3) bekukan lembar yang telah lulus agar tidak tertimpa perubahan tak tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 96 tag lapangan (64 diskrit, 32 analog), 88 lulus dan 8 tertahan karena salah label kabel. Kedelapan tag itu diberi penanda merah dan wajib diuji ulang sebelum masuk SAT. Latihan: Rancang lima kolom wajib dalam ringkasan progres harian loop check untuk manajer komisioning.</p>
  <h4>Batas Cakupan</h4><p>Penyimpanan hasil jangka panjang masuk ke arsip as-built pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat masuk wajib bagi uji penerimaan situs (SAT) pada Bab 6. Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda gagal dari lembar uji tanpa mencatat akar masalah sehingga pola kesalahan salah sambung berulang di area pabrik lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Site Acceptance Test (SAT) dan Uji Integrasi Situs (SIT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur pelaksanaan pengujian menyeluruh di lingkungan produksi aktual, mulai dari dry run, wet run, uji integrasi antar-mesin, hingga penandatanganan serah terima sesuai IEC 62381:2024.</p>
  <details>
  <summary><h3>A. Perbedaan ruang lingkup FAT, SAT, dan SIT sesuai IEC 62381:2024</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan ruang lingkup FAT, SAT, dan SIT sesuai IEC 62381:2024 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pengujian mana yang cukup diuji ulang secara terfokus dan mana yang wajib diuji penuh saat berada di situs pabrik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lingkungan simulator (FAT) vs lingkungan proses aktual (SAT) vs integrasi lintas vendor/sistem pabrik (SIT). Fokus SAT pada dampak transportasi, kabel lapangan, suplai utilitas aktual, dan beban proses nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>FAT; SAT; SIT; daftar uji regresi (regression subset); batasan tanggung jawab lintas vendor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks uji: (1) uji fisik baru (utilitas, motor arah putaran, loop lapangan); (2) uji ulang fungsi kritis/interlock; (3) uji koordinasi antar-unit pada SIT (sinyal handshake, urutan darurat terpadu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arah putaran pompa dan respons tekanan pipa hanya bisa dibuktikan secara sah pada SAT/SIT, bukan dari simulasi lampu di bengkel FAT. Latihan: Kategorikan 5 pengujian (simulasi 4-20 mA di rak, arah putaran blower, interlock pipa lintas gedung, uji lampu panel, handshake konveyor vendor A ke mesin kemas vendor B) ke FAT, SAT, atau SIT.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada penerimaan otomasi pabrik; uji integrasi bisnis ERP/MES lanjutan berada di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hasil FAT (Bab 3) dan loop check (Bab 5). Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Mengulang seluruh uji FAT dari nol tanpa prioritas risiko atau sebaliknya melewati uji interlock kritis dengan alasan sudah pernah lulus di pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Pelaksanaan dry run (tanpa media/produk) dan kalibrasi waktu respons</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pelaksanaan dry run (tanpa media/produk) dan kalibrasi waktu respons pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji urutan gerakan mekanis, sinyal interlock, dan parameter pewaktuan pada mesin tanpa memasukkan bahan baku sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Uji mode manual/jog tiap aktuator pada kecepatan rendah. Uji urutan otomatis penuh tanpa beban produk. Verifikasi timer jeda, urutan konveyor, pengosongan jalur, dan waktu respons berhenti saat tombol darurat ditekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dry run; mode Jog/Manual/Auto; waktu tunda (timer on/off-delay); waktu siklus (cycle time).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan bertahap: (1) pastikan tidak ada halangan mekanis; (2) jalankan tiap aktuator sendiri (inching/jog); (3) jalankan siklus otomatis kering selama minimal sejumlah siklus yang disepakati sambil mencatat alarm palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat dry run lini konveyor sortir, uji pelepasan diverter menggunakan benda uji standar (dummy pack) untuk menyetel timer aktivasi agar tepat mendorong paket tanpa macet. Latihan: Rancang daftar lima parameter waktu yang paling rawan meleset antara simulasi FAT dan operasi dry run di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Parameter yang dipengaruhi viskositas, suhu, atau gesekan produk tetap harus disetel ulang pada tahap wet run (Bab 6C).</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi pengujian berbeban produk pada Bab 6C. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan bahan baku mahal atau berbahaya sebelum urutan mekanis dan arah putaran aktuator diverifikasi dalam dry run.</p>
  </details>
  <details>
  <summary><h3>C. Pelaksanaan wet run (uji beban proses nyata) dan penalaan awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pelaksanaan wet run (uji beban proses nyata) dan penalaan awal pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kinerja sistem kontrol saat berhadapan dengan aliran fluida, berat beban mekanis, suhu, serta dinamika produksi sesungguhnya.</p>
  <h4>Poin bahasan</h4><p>Tahap pengisian awal dengan air/media uji aman sebelum produk sesungguhnya. Uji beban bertahap (25%, 50%, 75%, 100% kapasitas). Pemantauan arus motor, getaran, suhu panel, dan stabilitas pembacaan sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Wet run; kapasitas nominal (100% throughput); margin arus motor; kestabilan sinyal proses (noise band).</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan beban secara bertahap dan tahan pada tiap level sampai pembacaan stabil. Catat setiap penyimpangan tekanan, laju alir, atau kenaikan suhu panel sebelum naik ke level berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem pemompaan kimia, wet run dimulai menggunakan air bersih selama 2 jam untuk memverifikasi akurasi sensor aliran, kalibrasi katup kontrol, dan respons interlock level tinggi tanpa risiko tumpahan bahan berbahaya. Latihan: Buat matriks kondisi berhenti darurat (abort criteria) yang memaksa tim menurunkan beban dari 75% ke 0% selama wet run.</p>
  <h4>Batas Cakupan</h4><p>Penalaan teori kontrol PID tingkat lanjut dibahas pada buku sistem kontrol/proses terkait; buku ini hanya memverifikasi kestabilan operasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum uji ketahanan kontinu (endurance run) pada Bab 6D. Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang alarm terlalu lebar saat wet run hanya untuk membungkam peringatan tanpa menyelidiki penyebab ketidakstabilan proses.</p>
  </details>
  <details>
  <summary><h3>D. Uji ketahanan (endurance run), pemadaman daya, dan pemulihan produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji ketahanan (endurance run), pemadaman daya, dan pemulihan produksi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keandalan sistem PLC/SCADA dalam rentang waktu operasi kontinu dan memverifikasi keutuhan data saat gangguan listrik terjadi.</p>
  <h4>Poin bahasan</h4><p>Protokol uji jalan kontinu (mis. 8 jam, 24 jam, atau 72 jam sesuai kontrak) untuk menangkap bug memori atau panas berlebih. Uji pemutusan daya tak terduga (blackout test) untuk memeriksa UPS, penahanan state retentive, dan urutan restart aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Endurance run; kapasitas UPS; data retentive (memori bertahan tanpa daya); uji pemulihan aman (safe restart).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung otonomi UPS: t_backup = (V_bat × C_Ah × DoD × η_inv) / P_beban. Pastikan energi baterai cukup untuk shutdown terkendali PLC/SCADA sebelum tegangan jatuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel PLC berbeban 180 W memakai baterai 24 V 18 Ah (DoD 80%, efisiensi inverter 85%). Energi usable = 24 × 18 × 0,80 × 0,85 = 293,76 Wh sehingga waktu otonomi = 293,76 / 180 = 1,632 jam (97,9 menit). Latihan: Hitung waktu otonomi jika beban panel naik menjadi 240 W dengan baterai yang sama.</p>
  <h4>Batas Cakupan</h4><p>Uji pemadaman daya harus dijadwalkan bersama penanggung jawab utilitas pabrik agar tidak mengganggu mesin produksi aktif lain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemeliharaan preventif UPS pada Bab 17. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji blackout karena khawatir mengganggu jadwal uji sehingga kehilangan seluruh data resep/counter baru diketahui saat listrik pabrik padam.</p>
  </details>
  <details>
  <summary><h3>E. Berita acara serah terima sementara (PAC) dan penutupan item SAT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah berita acara serah terima sementara (PAC) dan penutupan item SAT pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan formal penutupan SAT, pengalihan tanggung jawab operasional ke klien, dan penguncian daftar sisa pekerjaan.</p>
  <h4>Poin bahasan</h4><p>Syarat penerbitan berita acara penerimaan situs (SAT Certificate / Provisional Acceptance). Status daftar punch list sisa pasca-SAT dan tenggat penutupan. Penyerahan kunci panel, kredensial akses terotorisasi, dan salinan backup master.</p>
  <h4>Definisi &amp; notasi</h4><p>PAC (Provisional Acceptance Certificate); masa garansi/pemeliharaan (DLP - Defect Liability Period); serah terima kunci dan akun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan checklist penutupan SAT terpenuhi: (1) seluruh Kategori A = 0; (2) semua uji ketahanan lulus; (3) pelatihan singkat operator dasar selesai; (4) paket backup dan draf as-built diserahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klien menandatangani PAC dengan 0 temuan Kategori A, 2 temuan Kategori B bertenggat 14 hari (mis. revisi label panel), serta penyerahan USB terverifikasi SHA-256 berisi arsip final PLC/HMI. Latihan: Susun daftar enam klausa operasional wajib di dalam berita acara penutupan SAT.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum/penalti keterlambatan kontrak berada di luar cakupan buku teknis ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 15 (as-built), Bab 16 (backup), dan Bab 19 (kesiapan produksi). Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan kontrol operasional ke regu produksi tanpa mengunci perubahan parameter dan tanpa menarik daftar backup kondisi SAT lulus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Alat Bantu Diagnostik: Multimeter, Clamp Meter, Laptop, dan Simulator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali teknisi otomasi dengan pemilihan spesifikasi, teknik pengukuran presisi, serta keterbatasan alat uji lapangan agar data pengukuran dapat dipercaya.</p>
  <details>
  <summary><h3>A. Multimeter digital TRMS: akurasi, impedansi input, dan mode pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah multimeter digital TRMS: akurasi, impedansi input, dan mode pengukuran pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa multimeter True-RMS berimpedansi tinggi diperlukan untuk membaca tegangan non-sinusoidal di panel otomasi ber-VFD.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rata-rata (average-responding) vs True-RMS pada sinyal PWM/terdistorsi harmonik. Impedansi input standar 10 MΩ vs mode LoZ untuk menyingkirkan tegangan bayangan (ghost voltage). Penggunaan fungsi Min/Max/Hold untuk gangguan singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>TRMS (True Root Mean Square); impedansi input Z_in (10 MΩ vs LoZ ≈ beberapa kΩ); ghost voltage; faktor crest (crest factor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila pembacaan AC pada kabel tak berbeban tampak janggal (mis. 60–110 V AC), ulangi menggunakan mode LoZ; tegangan kapasitif bayangan akan runtuh mendekati 0 V, sedangkan tegangan sumber nyata tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel kontrol panjang paralel terhadap kabel motor menghasilkan bacaan ghost voltage 85 V AC pada multimeter 10 MΩ. Saat diukur dengan mode LoZ, nilainya turun ke 1,2 V AC sehingga membuktikan tidak ada kebocoran fasa aktif. Latihan: Jelaskan mengapa multimeter average-responding memberi galat besar saat mengukur keluaran inverter PWM.</p>
  <h4>Batas Cakupan</h4><p>Mode LoZ tidak boleh dipakai pada rangkaian kontrol berarus sangat rendah atau sinyal sensor elektronik sensitif karena menarik beban.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti keselamatan CAT pada Bab 2C untuk seluruh pengukuran di Bab 10 dan 11. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan fungsi Auto-Hold mati saat mengawasi sinyal sesaat sehingga lonjakan tegangan singkat terlewat dari pengamatan.</p>
  </details>
  <details>
  <summary><h3>B. Clamp meter AC/DC dan pengukuran arus bocor pada panel kontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah clamp meter AC/DC dan pengukuran arus bocor pada panel kontrol pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan clamp meter tanpa memutus sirkuit untuk memverifikasi beban motor, arus catu 24 V DC, dan kebocoran arus tanah.</p>
  <h4>Poin bahasan</h4><p>Pemisahan clamp AC saja vs AC/DC (efek Hall) untuk mengukur sinyal kontrol DC dan baterai UPS. Teknik menjepit satu konduktor untuk beban vs menjepit seluruh konduktor bersama (L+N atau L1+L2+L3) untuk membaca arus residu/bocor. Zeroing sebelum ukur DC.</p>
  <h4>Definisi &amp; notasi</h4><p>I_residual = |I_L + I_N| (nol pada kondisi tanpa bocor); sensor efek Hall (DC clamp); resolusi mA arus bocor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus DC: jauhkan rahang dari sumber magnet besar, tekan tombol Zero sebelum menjepit, dan jepit tepat di tengah rahang. Untuk arus bocor: jepit bersamaan kabel fasa dan netral (atau tiga fasa motor) dan amati nilai selisih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika arus motor 380 V terbaca seimbang 4,2 A per fasa tetapi saat ketiga kabel dijepit bersamaan terbaca 120 mA, maka terdapat kebocoran isolasi ke tanah yang harus segera ditelusuri. Latihan: Mengapa pembacaan clamp meter yang menjepit kabel L dan N sekaligus menunjukkan 0,0 A pada beban lampu normal?</p>
  <h4>Batas Cakupan</h4><p>Clamp arus bocor membutuhkan alat khusus beresolusi rendah (0,1 mA) dan pelindung medan magnet eksternal yang baik.</p>
  <h4>Keterkaitan</h4><p>Mendukung diagnosis arus berlebih dan kebocoran isolasi pada Bab 10 dan 17. Sumber: Petruzella (2023), Bab 13; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menjepit kabel daya berpelindung (armored/shielded) dengan menganggap nilai arus fasa akan terbaca akurat, padahal arus balik di shield membatalkan medan magnet.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrator loop 4–20 mA dan simulator sinyal tegangan/RTD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kalibrator loop 4–20 mA dan simulator sinyal tegangan/RTD pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoperasikan kalibrator proses secara aman dalam mode source, simulate, dan measure untuk mengisolasi gangguan sensor versus kartu PLC.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mode Source (kalibrator memberi daya loop aktif) vs mode Simulate (kalibrator meniru transmitter pasif menggunakan daya loop 24 V DC panel) vs mode Measure (membaca mA secara seri). Simulasi RTD/termokopel dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode Source (active mA); Mode Simulate (passive mA); Mode Measure; uji step/ramp otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih mode berdasarkan kondisi loop: (1) loop tanpa daya → Source; (2) loop berdaya dari modul PLC/PSU 24 V → Simulate; (3) membaca keluaran sensor asli → Measure seri (atau via test diode jika tersedia di terminal blok).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memastikan kartu input analog PLC sehat saat transmitter PT-101 diragukan, lepas kabel PT-101 dan hubungkan kalibrator pada mode Simulate (karena kartu memberi 24 V) lalu suntikkan 4, 12, dan 20 mA. Latihan: Tentukan risiko jika kalibrator dalam mode Source disambungkan langsung ke kanal input analog aktif yang juga menyuplai 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Pastikan ketepatan kalibrasi alat tahunan (sertifikat kalibrasi valid) sebelum menerbitkan laporan uji penerimaan.</p>
  <h4>Keterkaitan</h4><p>Menopang uji loop Bab 5D serta isolasi analog drift Bab 11. Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode Measure arus mA langsung paralel melintasi sumber tegangan 24 V DC sehingga memutus sekring internal kalibrator.</p>
  </details>
  <details>
  <summary><h3>D. Laptop pemrograman PLC: kabel, adapter jaringan, dan konfigurasi IP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah laptop pemrograman PLC: kabel, adapter jaringan, dan konfigurasi IP pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan workstation lapangan yang stabil, bebas konflik alamat IP, dan aman dari risiko kehilangan daya saat sesi online.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi adaptor Ethernet statis tanpa mengganggu jaringan korporat, adapter USB-to-RS485/MPI yang terverifikasi driver-nya, pencegahan mode sleep/hibernasi Windows saat online, serta pengisian daya laptop yang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Subnet mask (mis. /24 atau 255.255.255.0); konflik IP; driver serial/USB; waktu henti layar (sleep timeout = Never).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum ke lapangan: (1) verifikasi versi engineering software cocok dengan proyek (no unintended upgrade); (2) catat alamat IP PLC dan siapkan IP statis laptop pada subnet yang sama; (3) nonaktifkan Wi-Fi/update otomatis selama komisioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PLC berada di 192.168.10.20/24 dan HMI di 192.168.10.21/24, laptop disetel statis ke 192.168.10.250/24 dan diuji dengan ping sebelum membuka engineering software. Latihan: Mengapa menghubungkan laptop dengan dua antarmuka aktif (Wi-Fi kantor dan Ethernet panel) dalam subnet yang sama dapat memutus koneksi online?</p>
  <h4>Batas Cakupan</h4><p>Aspek hardening dan keamanan siber OT workstation merujuk pada Buku 22 (IEC 62443).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan koneksi stabil bagi teknik diagnosis online pada Bab 8 dan backup Bab 16. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perangkat lunak engineering versi lebih baru lalu menekan tombol 'Yes' pada peringatan upgrade format proyek yang membuat kode tidak lagi cocok dengan versi tim pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Data logger, osiloskop portabel, dan simulator I/O perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah data logger, osiloskop portabel, dan simulator I/O perangkat lunak pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan alat ukur sesaat tidak lagi memadai dan diperlukan perekaman tren cepat atau simulasi skenario tanpa mengganggu produksi.</p>
  <h4>Poin bahasan</h4><p>Kelebihan perekam tren (logger) pada gangguan berdurasi detik/menit vs osiloskop terisolasi untuk transien mikrodetik/noise VFD. Penggunaan simulator I/O perangkat keras (kotak sakelar) atau simulator perangkat lunak (PLCsim) untuk verifikasi logika.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pencuplikan (sampling rate, Hz); bandwidth osiloskop; isolasi galvanik kanal (floating isolated inputs); simulator perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih alat berdasarkan lebar gangguan: gangguan ≥ 100 ms → trend logger/watch PLC; gangguan 1–100 ms → recorder cepat/trace PLC; lonjakan/noise &lt; 1 ms → osiloskop portabel terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menangkap kedipan tegangan 24 V DC berdurasi 5 ms saat kontaktor besar menempel, multimeter biasa terlalu lambat sehingga diperlukan trace/osiloskop portabel. Latihan: Tentukan alat bantu terbaik untuk tiga kasus: noise frekuensi tinggi pada kabel analog, drift suhu selama 6 jam, dan verifikasi sekuens logika baru sebelum diunduh ke pabrik.</p>
  <h4>Batas Cakupan</h4><p>Osiloskop non-terisolasi yang dihubungkan ke ground AC tidak boleh dipakai mengukur sinyal berpotensi tinggi karena memicu hubung singkat ke tanah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis gangguan intermiten pada Bab 14. Sumber: Bolton (2015), Bab 12; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan osiloskop meja yang terhubung PE untuk mengukur langsung tegangan fasa-ke-fasa tanpa probe diferensial terisolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Diagnosis Online dan Offline PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penggunaan perangkat lunak engineering secara profesional untuk membandingkan proyek, memantau tag real-time, menelusuri referensi silang, serta membaca log diagnostik CPU.</p>
  <details>
  <summary><h3>A. Compare project (offline vs online) dan sinkronisasi versi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah compare project (offline vs online) dan sinkronisasi versi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi perbedaan blok program, parameter hardware, atau nilai data antara berkas master di laptop dan isi memori PLC aktif.</p>
  <h4>Poin bahasan</h4><p>Perbedaan struktur blok (OB/FC/FB/DB atau rung/tag), perbandingan timestamp, identifikasi perubahan darurat (hotfix) yang belum terdokumentasi di arsip, serta risiko salah menimpa program saat download.</p>
  <h4>Definisi &amp; notasi</h4><p>Offline/Online comparison; checksum blok; perbedaan struktural vs perbedaan nilai aktual (actual values vs start values).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan Upload atau Compare sebelum mengedit: (1) sambungkan laptop dalam mode read-only; (2) jalankan compare offline-online; (3) dokumentasikan setiap blok berbeda sebelum memutuskan sinkronisasi atau rollback.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum memperbaiki gangguan pada lini konveyor, hasil compare menunjukkan blok FB_Sortir memiliki timestamp lebih baru di PLC daripada arsip laptop. Jika teknisi langsung menekan download, perbaikan sebelumnya akan hilang. Latihan: Susun langkah aman mengambil keputusan saat 2 dari 40 blok program tidak identik antara laptop dan PLC.</p>
  <h4>Batas Cakupan</h4><p>Beberapa platform PLC lama tidak menyimpan komentar/simbol di dalam CPU sehingga berkas sumber offline tetap mutlak diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat awal sebelum membuat backup di Bab 16. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol Download hanya untuk membuat indikator 'Online Match' berwarna hijau tanpa membaca baris kode yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Watch table, trend/trace CPU, dan pemantauan nilai real-time</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah watch table, trend/trace CPU, dan pemantauan nilai real-time pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan jendela pemantauan terfokus untuk melihat kombinasi tag input, memori internal, dan output dalam satu layar.</p>
  <h4>Poin bahasan</h4><p>Penyusunan watch table berdasarkan domain masalah (hindari memantau ratusan tag acak sekaligus). Penggunaan fitur Trace CPU internal yang merekam tiap siklus scan tanpa terbatasi laju refresh layar laptop.</p>
  <h4>Definisi &amp; notasi</h4><p>Watch table; sampling per cycle (OB1/cyclic task); trigger perekaman (rising/falling edge); pre-trigger buffer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kelompokkan maksimal 10–15 tag yang berhubungan langsung dengan gejala; (2) untuk sinyal cepat (&lt; 100 ms), aktifkan trace internal CPU dengan pre-trigger 20% agar kondisi sesaat sebelum gangguan ikut terekam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika penghitung botol melompat acak, aktifkan trace CPU pada bit sensor (%I0.2) dan nilai counter. Dari grafik per scan akan terlihat apakah terjadi pantulan (bounce) ganda dalam 4 ms. Latihan: Rancang daftar 6 tag wajib di watch table untuk melacak pompa yang berhenti sendiri tanpa alarm HMI.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan beban memori dan waktu scan CPU saat mengaktifkan trace berfrekuensi sangat tinggi pada prosesor kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik intermiten pada Bab 14 dan gejala I/O di Bab 10. Sumber: Petruzella (2023), Bab 13; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tampilan warna hijau pada layar ladder di laptop untuk mendiagnosis sinyal pulsa berdurasi 10 ms yang terlewat oleh laju refresh GUI.</p>
  </details>
  <details>
  <summary><h3>C. Cross-reference, call hierarchy, dan pelacakan penulisan ganda (double coil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah cross-reference, call hierarchy, dan pelacakan penulisan ganda (double coil) pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri seluruh titik pembacaan dan penulisan sebuah tag untuk menemukan konflik logika yang membuat output tidak konsisten.</p>
  <h4>Poin bahasan</h4><p>Penggunaan daftar referensi silang (Read vs Write / R vs W). Fenomena double coil (dua instruksi menulis ke output fisik yang sama dalam satu siklus scan). Pengaruh indirect addressing atau instruksi move blok (BLKMOV) yang tidak selalu tampak pada cross-reference sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-reference (X-ref); Read (R) / Write (W); double coil; last-rung-wins rule; call hierarchy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari tag output yang bermasalah pada cross-reference → filter hanya akses Write (W) → jika terdapat lebih dari satu lokasi penulisan tanpa cabang eksklusif (mutual exclusion), selidiki urutan eksekusi blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koil %Q2.1 ditulis TRUE di rung 12 oleh perintah Auto tetapi ditulis FALSE di rung 45 oleh logika Reset. Akibat aturan last-rung-wins, output fisik tampak mati meski rung 12 menyala hijau. Latihan: Mengapa sebuah tag yang tampak 'diubah tanpa sebab' kadang perlu dicari pada blok HMI, komunikasi Modbus, atau array index?</p>
  <h4>Batas Cakupan</h4><p>Pemrograman terstruktur menggunakan satu lokasi penulisan fisik output (output mapping block) menjadi praktik terbaik di proyek baru.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai saat mengisolasi gejala koil tidak aktif pada Bab 10C. Sumber: Petruzella (2023), Bab 6 dan 13; Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan rung baru di akhir program untuk memaksa output menyala tanpa memeriksa apakah tag tersebut sudah ditulis di blok lain.</p>
  </details>
  <details>
  <summary><h3>D. Forcing aman vs modify value dan risiko operasionalnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah forcing aman vs modify value dan risiko operasionalnya pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara modify (penulisan sementara yang tertimpa logika) dan force (penguncian paksa tabel I/O) beserta prosedur pelepasannya.</p>
  <h4>Poin bahasan</h4><p>Dampak force pada tabel input (memalsukan status sensor) dan tabel output (memaksa aktuator aktif melewati interlock program). Pencatatan log setiap nilai yang di-force. Pengecekan LED penanda Force aktif pada CPU sebelum mengakhiri shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Modify value (satu kali / siklus); Force table (override permanen sampai di-unforce); LED FRCE/FORCE pada CPU; register status force.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur wajib forcing: (1) pastikan izin keselamatan dan pengamat di lapangan (Bab 2D); (2) catat tag, nilai, jam, dan alasan di log; (3) batasi durasi sesingkat mungkin; (4) hapus seluruh force dan verifikasi tabel force kosong serta LED FRCE padam sebelum serah terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi melakukan force ON pada katup pendingin selama uji kebocoran tetapi lupa menghapusnya. Saat sistem kembali ke Auto, PLC tidak lagi mampu menutup katup meskipun suhu sudah dingin. Latihan: Sebutkan 3 perbedaan utama antara Modify Value dan Force Table beserta satu risiko khas masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Dilarang keras melakukan forcing pada sinyal atau output keselamatan (safety I/O) pada mesin beroperasi.</p>
  <h4>Keterkaitan</h4><p>Mengacu kembali pada keselamatan pengujian Bab 2D. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan status Force aktif sebagai solusi permanen untuk mengakal sensor lapangan yang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan diagnostic buffer CPU dan interpretasi kode kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembacaan diagnostic buffer CPU dan interpretasi kode kesalahan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak riwayat kejadian internal CPU untuk melacak penyebab STOP mendadak, kesalahan akses alamat, atau gangguan modul.</p>
  <h4>Poin bahasan</h4><p>Struktur entri diagnostic buffer (timestamp, event ID, deskripsi, lokasi OB/blok, status masuk/keluar). Klasifikasi event fatal (CPU STOP) vs peringatan (warning). Korelasi timestamp buffer PLC dengan jam alarm HMI/SCADA.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostic buffer; Event ID; timestamp sync (NTP); OB kesalahan pemrograman/akses I/O; status RUN → STOP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah saat CPU STOP: (1) jangan langsung melakukan restart berulang atau reset memori; (2) ekspor seluruh diagnostic buffer ke berkas teks/CSV; (3) baca dari urutan kejadian paling awal menjelang momen STOP (bukan hanya baris paling atas); (4) cocokkan Event ID dengan manual pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris paling atas buffer menunjukkan 'I/O access error', namun tiga baris sebelumnya menunjukkan 'Submodule pulled/disconnected on Slot 4'. Penyebab akar ada pada kontak backplane slot 4, bukan pada baris kode yang membaca alamat tersebut. Latihan: Mengapa sinkronisasi jam (NTP) antara PLC dan HMI sangat krusial saat menganalisis diagnostic buffer pasca-kejadian?</p>
  <h4>Batas Cakupan</h4><p>Kapasitas buffer terbatas (umumnya 50–500 event terakhir), sehingga ekspor cepat diperlukan sebelum kejadian lama tertimpa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kegagalan CPU dan watchdog pada Bab 13. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mematikan lalu menyalakan ulang panel (power cycle) untuk menghilangkan lampu merah tanpa mengekspor diagnostic buffer lebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Metodologi Troubleshooting Terstruktur Lima Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesis metode kerja sistematis (gejala → isolasi → ukur → perbaiki → verifikasi) agar teknisi menyelesaikan gangguan cepat, aman, dan permanen tanpa tebak-tebakan.</p>
  <details>
  <summary><h3>A. Tahap 1 - Pengumpulan gejala dan wawancara operator terarah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahap 1 - Pengumpulan gejala dan wawancara operator terarah pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan fakta objektif sebelum membuka panel atau mengubah apa pun di layar PLC.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan terarah 5W1H teknis: apa yang berubah terakhir kali, apakah terjadi tiba-tiba atau bertahap, gejala konsisten atau intermiten, alarm mana yang muncul pertama (first-out alarm), dan apakah ada pekerjaan pemeliharaan sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>First-out alarm; gejala primer vs gejala ikutan (symptom vs root cause); garis waktu kejadian (timeline).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat 5 fakta dasar: (1) tag/unit terdampak; (2) waktu mulai dan durasi; (3) mode operasi saat kejadian; (4) pesan alarm pertama di HMI/buffer; (5) perubahan fisik/perangkat lunak 24–72 jam terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alih-alih menerima laporan samar 'lini macet', wawancara menunjukkan konveyor berhenti tepat 3 detik setelah pompa B masuk sehingga mengarahkan fokus ke jatuh tegangan 24 V DC atau interferensi VFD pompa B. Latihan: Susun lima pertanyaan objektif untuk operator setelah sebuah mesin pengemas dilaporkan 'sering berhenti sendiri di shift malam'.</p>
  <h4>Batas Cakupan</h4><p>Gunakan fakta terukur sebagai verifikasi; catatan lisan operator adalah petunjuk awal, bukan bukti final.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan taksonomi domain dari Bab 1D. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai diagnosis awal yang bersifat tebakan ('pasti PLC-nya error lagi') tanpa memeriksa first-out alarm dan fakta lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2 - Isolasi ruang masalah dengan metode split-half (belah dua)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahap 2 - Isolasi ruang masalah dengan metode split-half (belah dua) pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempersempit lokasi cacat secara logis dengan jumlah pengukuran seminimal mungkin.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembagian dua domain (kiri-kanan atau hulu-hilir) pada rantai sinyal sensor → kabel → terminal → modul I/O → program → jaringan → HMI. Perbandingan dengan probabilitas pencarian acak vs sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode split-half (binary search troubleshooting); peluang deteksi uji acak P = 1 - (1 - p)^n; batas sehat (known-good boundary).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi ujung input (diketahui aktif/sehat) dan ujung output (gagal). Uji tepat di titik tengah (mis. blok terminal panel PLC). Setiap satu pengukuran memotong separuh kemungkinan titik cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika terdapat 20 kemungkinan titik gagal (peluang cacat tunggal p = 0,05), 10 pemeriksaan acak hanya memberi peluang deteksi P = 1 - (0,95)^10 = 40,13%; untuk peluang ≥ 95% dibutuhkan 59 uji acak (P = 95,15%). Metode split-half memangkas langkah drastis menjadi orde log₂(N) ≈ 5 uji. Latihan: Hitung peluang deteksi jika hanya dilakukan 20 uji acak pada p = 0,05, lalu tunjukkan titik uji tengah pertama untuk rantai sinyal 8 elemen.</p>
  <h4>Batas Cakupan</h4><p>Split-half mengasumsikan kegagalan tunggal dominan; jika terdapat kegagalan majemuk, pisahkan satu sub-sistem terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Mempersingkat waktu diagnostik pada Bab 10 sampai Bab 13. Sumber: Bolton (2015), Bab 12; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur dari satu ujung secara berurutan atau mengganti komponen secara acak (parts-swapping) sehingga menimbulkan cacat baru di tempat lain.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3 - Pengukuran terverifikasi dan perbandingan dengan baseline</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahap 3 - Pengukuran terverifikasi dan perbandingan dengan baseline pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji hipotesis hasil isolasi menggunakan alat ukur terkalibrasi dan membandingkannya terhadap nilai referensi saat kondisi sehat.</p>
  <h4>Poin bahasan</h4><p>Konsep nilai baseline (catatan arus, tegangan, resistansi, waktu siklus saat SAT lulus). Pembedaan antara deviasi nyata dan toleransi normal. Pengukuran kondisi statis vs kondisi dinamis di bawah beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline SAT; deviasi terukur; bukti ganda (konfirmasi dari dua sudut, mis. tegangan fisik dan status bit di PLC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap hasil dalam pasangan (Nilai Terukur | Nilai Baseline | Status). Jika hasil uji menolak hipotesis saat ini, segera kembali ke Tahap 2 dan perbarui batas domain sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran tegangan koil solenoid menunjukkan 23,8 V DC (baseline 24,0 V DC), namun solenoid tidak bergerak; hal ini memindahkan dugaan dari elektrikal ke mekanis (katup macet atau koil putus - konfirmasi dengan ukur arus/resistansi). Latihan: Buat tabel perbandingan terukur vs baseline untuk tiga parameter: 24 V DC PSU, arus 4–20 mA saat nol, dan waktu scan CPU.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran wajib mematuhi prosedur keselamatan Bab 2 (LOTO dan kategori CAT multimeter).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kemampuan alat ukur dari Bab 7 pada metode isolasi. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur rangkaian 24 V DC hanya dalam keadaan tanpa beban lalu menyimpulkan catu daya sehat meski tegangan langsung jatuh saat kontaktor aktif.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4 - Perbaikan akar masalah vs tindakan sementara (workaround)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahap 4 - Perbaikan akar masalah vs tindakan sementara (workaround) pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan tindakan korektif yang aman, terekam, dan menyelesaikan akar penyebab alih-alih sekadar menutupi gejala.</p>
  <h4>Poin bahasan</h4><p>Prinsip perbaikan permanen (mis. mengganti kabel retak, mengencangkan terminal, memperbaiki logika bug) dibandingkan tindakan darurat sementara (mis. bypass terkontrol dengan izin tertulis dan tenggat waktu). Verifikasi perubahan tunggal (one change at a time).</p>
  <h4>Definisi &amp; notasi</h4><p>Root cause fix; temporary workaround; prinsip ubah satu variabel per waktu; pencatatan perubahan (change log).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengubah: (1) pastikan tersedia backup kondisi sekarang; (2) terapkan tepat satu perbaikan terencana; (3) catat komponen yang diganti (nomor seri/merek) atau baris kode yang diubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sekring 2 A putus akibat isolasi kabel sensor terjepit pintu panel, mengganti sekring saja bukan perbaikan; isolasi wajib diperbaiki/diganti dan rute kabel dialihkan dari tepi pintu. Latihan: Jelaskan bahaya mengubah tiga parameter sekaligus (timer, alamat I/O, dan gain analog) ketika gangguan sedang dicoba diatasi.</p>
  <h4>Batas Cakupan</h4><p>Tindakan sementara pada elemen keselamatan dilarang kecuali ada penilaian risiko resmi dan perlindungan setara yang disahkan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan dokumentasi revisi as-built di Bab 15. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekring dengan rating arus lebih besar (mis. 6 A menggantikan 2 A) agar tidak mudah putus sehingga menghilangkan proteksi kabel dan modul.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5 - Verifikasi penuh, uji regresi, dan pencatatan penutupan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahap 5 - Verifikasi penuh, uji regresi, dan pencatatan penutupan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa gangguan benar-benar hilang di bawah beban operasi nyata dan tidak memicu efek samping baru di bagian lain sistem.</p>
  <h4>Poin bahasan</h4><p>Pengujian ulang kondisi pemicu awal (reproduction test). Uji regresi pada fungsi terkait dan interlock keselamatan. Pemantauan kestabilan minimal beberapa siklus produksi. Pencatatan laporan kegagalan dan pembaruan backup jika ada perubahan kode.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji regresi; kriteria tutup kasus (closure criteria); laporan kejadian/tiket; pembaruan baseline.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penutupan: (1) gejala awal tidak muncul lagi pada kondisi sama; (2) seluruh force/jumper sementara telah dilepas; (3) pintu panel dikunci kembali; (4) laporan akar masalah dan pembaruan arsip (bila kode berubah) selesai dicatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengganti kabel sensor batas posisi yang retak, jalankan konveyor 20 siklus penuh termasuk simulasi start-stop dan pastikan tidak ada kesalahan hitung atau alarm ganda di HMI. Latihan: Susun templat 5 baris laporan penutupan troubleshooting yang ringkas namun cukup lengkap untuk tim shift berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Pelaporan MTTR/MTBF dan pembelajaran berkelanjutan dibahas lebih lanjut pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian fondasi Bab 1–9 dan membuka katalog pola kegagalan pada Bab 10–13. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung meninggalkan mesin setelah satu kali siklus berhasil tanpa melepas jumper/force pengujian dan tanpa memverifikasi fungsi terkait.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pola Kegagalan Input dan Output Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pola kegagalan paling umum pada sinyal biner di lapangan: sensor tidak terbaca, chattering, koil tidak menyala, beban induktif, dan kontak relai lengket.</p>
  <details>
  <summary><h3>A. Input tidak terbaca di PLC meski sensor lapangan menyala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah input tidak terbaca di PLC meski sensor lapangan menyala pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi penyebab mengapa lampu indikator sensor fisik ON tetapi bit input PLC tetap bernilai 0.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tegangan pada terminal input PLC terhadap common modul. Ketidakcocokan PNP/NPN atau putusnya kabel common. Tegangan jatuh akibat kabel panjang/konektor teroksidasi. Kerusakan kanal optocoupler tunggal (uji tukar kanal sementara).</p>
  <h4>Definisi &amp; notasi</h4><p>Status LED sensor vs LED modul PLC vs bit tabel gambar input; tegangan ambang logika '1' (IEC 61131-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji: (1) ukur V antara terminal input dan common modul saat sensor aktif; (2) jika V ≈ 24 V tetapi LED modul mati → curigai modul/terminal longgar; (3) jika V ≈ 0 V → lacak kabel, konektor M12, atau ketidakcocokan polaritas PNP/NPN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor induktif di ujung konveyor menyala merah, tetapi di blok terminal panel hanya terbaca 6,4 V DC akibat sambungan konektor M12 teroksidasi oleh kabut air cucian; modul input tetap membaca logika 0. Latihan: Susun pohon keputusan 3 langkah untuk membedakan kabel putus, common putus, dan modul input rusak.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan komponen internal kartu PLC tidak dibahas; modul rusak diganti secara utuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan dasar NPN/PNP Bab 5B dan metode split-half Bab 9B. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor lapangan tanpa mengukur tegangan yang benar-benar tiba di terminal panel PLC.</p>
  </details>
  <details>
  <summary><h3>B. Chattering, bouncing kontak, dan pulsa ganda pada penghitung cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah chattering, bouncing kontak, dan pulsa ganda pada penghitung cepat pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi sinyal input mekanis atau optik yang berkedip tak stabil sehingga memicu salah hitung atau trip interlock sesaat.</p>
  <h4>Poin bahasan</h4><p>Mekanisme contact bounce pada sakelar batas mekanis (orde 1–10 ms). Getaran mekanis braket sensor. Permukaan target mengilap pada sensor fotolistrik. Perbandingan filter debounce perangkat keras pada modul input vs timer filter perangkat lunak (TON/TOF).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pantulan kontak (t_bounce, ms); filter input digital (mis. 3 ms, 10 ms, 20 ms); timer anti-chatter TON.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan trace CPU pada bit input selama 500 ms. Jika muncul transisi 0-1-0 berjarak &lt; 10 ms, naikkan filter perangkat keras modul atau tambahkan logika TON (mis. 20 ms) - pastikan tidak melebihi batas deteksi pulsa t_pulse (Bab 1B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sakelar mekanis pintu memantul 4 kali dalam 6 ms sehingga memicu alarm 'Pintu Terbuka' berulang. Menyetel filter input modul dari 0,2 ms menjadi 10 ms menghilangkan gangguan tanpa memengaruhi waktu respons operator. Latihan: Pada konveyor dengan t_pulse = 37,50 ms (Bab 1B), mengapa filter debounce 40 ms tidak boleh digunakan?</p>
  <h4>Batas Cakupan</h4><p>Jika target terlalu cepat untuk filter lambat, perbaiki dudukan mekanis atau ganti ke sensor non-kontak/induktif yang stabil.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan batas T_scan pada Bab 1B dan trace CPU Bab 8B. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambah waktu tunda timer software terlalu besar pada input keselamatan atau sensor penghitung kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Output aktif di layar PLC namun koil kontaktor/solenoid tidak menyala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah output aktif di layar PLC namun koil kontaktor/solenoid tidak menyala pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri rantai keluaran ketika tag %Q bernilai TRUE di program tetapi aktuator di lapangan tetap diam.</p>
  <h4>Poin bahasan</h4><p>Pengecekan LED modul output, sekring/MCB grup output, kabel common keluaran, double coil di program, kontak bantu interlock keras (hardwired), serta pengukuran resistansi koil solenoid/kontaktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur output PLC → sekring grup → terminal → koil → 0 V/N; nilai resistansi koil (Ω) sesuai datasheet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belah dua: (1) pastikan tidak ada double coil (Bab 8C) dan LED modul menyala; (2) ukur tegangan di terminal output PLC terhadap 0 V; (3) jika 24 V hadir di terminal panel tetapi 0 V di koil → kabel putus/interlock terbuka; (4) jika 24 V hadir di koil namun tak menarik → koil putus (ukur Ω dalam kondisi mati).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LED %Q1.4 menyala hijau dan terminal output mengukur 24,0 V DC, tetapi katup solenoid tidak bergeming. Pengukuran di konektor solenoid menunjukkan 23,9 V DC; pemeriksaan resistansi (daya OFF) terbaca OL (putus koil). Latihan: Sebutkan 3 kemungkinan penyebab jika bit %Q1.4 hijau di layar ladder tetapi LED fisik %Q1.4 tetap padam.</p>
  <h4>Batas Cakupan</h4><p>Uji resistansi koil wajib dilakukan dalam kondisi terisolasi (daya OFF dan salah satu ujung kabel dilepas).</p>
  <h4>Keterkaitan</h4><p>Menerapkan cross-reference Bab 8C dan uji output Bab 5C. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat layar laptop tanpa memeriksa LED fisik modul output sehingga gagal mengenali kasus CPU STOP atau force/double coil.</p>
  </details>
  <details>
  <summary><h3>D. Beban induktif, percikan kontak relai, dan gagal proteksi transien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah beban induktif, percikan kontak relai, dan gagal proteksi transien pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan dini kontak output relai dan reset acak CPU akibat lonjakan tegangan induktif saat solenoid dimatikan.</p>
  <h4>Poin bahasan</h4><p>Tegangan balik induktif V = -L × (dI/dt) saat arus diputus. Pemasangan dioda flyback untuk koil DC dan RC snubber atau varistor (MOV) untuk koil AC. Pemilihan waktu tunda pelepasan sedikit bertambah akibat dioda flyback.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ind = -L × (dI/dt); energi koil E_koil = 0,5 × L × I²; dioda flyback (1N4007 atau sejenis sesuai rating arus/tegangan); RC snubber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap solenoid dan kontaktor DC memiliki dioda terpasang paralel terbalik (katoda ke +, anoda ke -). Jika kontak relai cepat hitam/gosong atau PLC reboot saat katup mati, tambahkan peredam transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koil solenoid 24 V DC dengan E_koil = 80,0 mJ (L = 0,25 H, I = 0,8 A) yang tidak memiliki dioda flyback memicu lonjakan tegangan ratusan volt di kontak relai, memperpendek umur pakai dan mengganggu sinyal komunikasi di dekatnya. Latihan: Mengapa dioda flyback biasa tidak boleh dipasang pada koil kontaktor 230 V AC?</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi pensaklaran DC berkecepatan tinggi, pertimbangkan output transistor solid-state atau relai solid-state.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan energi koil pada Bab 5C dan interferensi EMI Bab 14C. Sumber: Petruzella (2023), Bab 2 dan 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu dioda flyback hanya di dalam panel jauh dari koil sehingga kabel panjang tetap memancarkan gangguan EMI.</p>
  </details>
  <details>
  <summary><h3>E. Kontak relai lengket (welded contact) dan arus bocor output AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kontak relai lengket (welded contact) dan arus bocor output AC pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya output yang tetap menyalakan aktuator meskipun PLC telah memerintahkan OFF.</p>
  <h4>Poin bahasan</h4><p>Penyebab kontak relai mengelas (arus inrush tinggi, hubung singkat sesaat, tanpa peredam transien). Fenomena arus bocor (leakage current) pada output triac AC yang sanggup menahan koil relai kecil tetap tertarik.</p>
  <h4>Definisi &amp; notasi</h4><p>Inrush current; welded contact; off-state leakage current (mA); beban bleeder resistor untuk triac.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika aktuator tetap aktif saat LED output padam: (1) lepas kabel sinyal dari terminal output (daya OFF dulu); (2) bila aktuator langsung mati setelah kabel dilepas, ukur kontinuitas kontak relai (bila terhubung 0 Ω saat mati → kontak lengket) atau ukur arus bocor triac.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor kecil tetap berputar pelan saat output triac PLC mati karena arus bocor 1,8 mA cukup untuk menahan beban impedansi tinggi. Pemasangan resistor beban paralel sesuai rekomendasi pabrikan menyelesaikan gejala. Latihan: Sebutkan bahaya keselamatan bila kontak relai penggerak motor konveyor mengalami welded contact.</p>
  <h4>Batas Cakupan</h4><p>Ganti modul output atau relai perantara jika kontak terbukti mengelas; jangan mengakalinya dengan memukul bodi relai.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan beralih ke sinyal analog pada Bab 11. Sumber: Petruzella (2023), Bab 2 dan 13; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontak relai yang kembali terbuka setelah diketuk obeng sudah aman dipakai kembali untuk operasi produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pola Kegagalan Sinyal Analog, Noise, dan Drift</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan analisis pada gangguan besaran kontinu (4–20 mA, 0–10 V, RTD/TC): ground loop, common-mode noise, kabel putus, analog drift, dan salah scaling.</p>
  <details>
  <summary><h3>A. Diagnosa kabel putus (open wire), hubung singkat, dan nilai NAMUR NE43</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah diagnosa kabel putus (open wire), hubung singkat, dan nilai NAMUR NE43 pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan nilai arus ekstrem di luar rentang 4–20 mA untuk membedakan masalah sensor/kabel dari nilai proses nyata.</p>
  <h4>Poin bahasan</h4><p>Interpretasi arus 0,0 mA (putus kabel, PSU mati, sekring terbuka) vs &lt; 3,6 mA (fault internal transmitter under-range) vs &gt; 21,0 mA (fault over-range/hubung singkat sensor) menurut konvensi NAMUR NE43. Perilaku sensor 0–10 V yang tidak mampu membedakan nilai nol dengan kabel putus.</p>
  <h4>Definisi &amp; notasi</h4><p>NAMUR NE43: 3,6 mA batas bawah fault; 4,0–20,0 mA rentang ukur normal; 21,0 mA batas atas fault.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa raw count di PLC saat pembacaan jatuh ke nol atau mentok maksimum. Ukur arus mA seri dengan kalibrator (mode Measure). Jika I = 0,0 mA → periksa kontinuitas kabel dan tegangan suplai 24 V DC di terminal sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Layar HMI menampilkan tekanan tangki '0,0 bar' secara stabil, namun dari PLC terbaca arus 0,2 mA. Itu bukan tangki kosong melainkan indikasi kuat putus kabel atau kegagalan daya transmitter. Latihan: Tentukan status diagnostik untuk empat nilai arus: 2,8 mA, 4,0 mA, 12,0 mA, dan 22,4 mA.</p>
  <h4>Batas Cakupan</h4><p>Pastikan opsi diagnostic wire-break di konfigurasi modul analog PLC diaktifkan agar alarm langsung muncul.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan batas loop 4–20 mA pada Bab 5D. Sumber: Petruzella (2023), Bab 14; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai sinyal 0–10 V untuk interlock kritis tanpa pengawasan fault karena kabel putus dan tekanan nol sama-sama terbaca 0 V.</p>
  </details>
  <details>
  <summary><h3>B. Analog drift: membedakan penyimpangan sensor, modul, dan lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analog drift: membedakan penyimpangan sensor, modul, dan lingkungan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi pergeseran lambat nilai ukur proses (drift) menggunakan metode substitusi titik uji 5-titik.</p>
  <h4>Poin bahasan</h4><p>Drift nol (zero shift) vs drift rentang (span drift). Pengaruh suhu ruang terhadap modul input analog dan elemen pengindera. Kerusakan diafragma sensor atau penyumbatan impulse line pada transmitter tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero shift; span error; drift arus (ΔI, mA); ketidakpastian kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah isolasi: (1) lepaskan kabel sensor di terminal panel dan suntikkan 4/12/20 mA dari kalibrator (mode Simulate); (2) bila nilai PLC tepat → modul sehat, gangguan di kabel/sensor; (3) uji kembali dengan kalibrator di ujung kabel lapangan untuk memisahkan kabel bocor dari sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan tekanan menunjukkan 61,00 bar padahal manometer terkalibrasi di pipa menunjuk 60,00 bar. Injeksi 13,60 mA langsung ke modul PLC menampilkan tepat 60,00 bar, sehingga pergeseran +0,16 mA (+1,00 bar) dipastikan berasal dari transmitter atau jalur lapangan. Latihan: Hitung kesalahan dalam % span jika sensor suhu 0–200 °C membaca 103 °C pada injeksi 12,00 mA.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi ulang instrumen proses wajib mengikuti prosedur standar instrumentasi dan sertifikat alat acuan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan perhitungan scaling Bab 5E dan kalibrator Bab 7C. Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah offset scaling di program PLC untuk menutupi drift sensor padahal sensornya sedang bocor atau menggeser terus tiap hari.</p>
  </details>
  <details>
  <summary><h3>C. Ground loop dan common-mode noise pada kanal analog non-terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah ground loop dan common-mode noise pada kanal analog non-terisolasi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan lonjakan dan osilasi pembacaan analog yang dipicu beda potensial tanah antara dua titik instalasi.</p>
  <h4>Poin bahasan</h4><p>Cara terbentuknya ground loop ketika sensor grounded dan modul input non-isolated sama-sama terhubung ke PE pada potensial berbeda. Aturan grounding pelindung (shield) satu ujung saja (biasanya di sisi panel PLC). Peran isolator sinyal galvanik (signal isolator).</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop; common-mode voltage (V_cm); isolator sinyal 4–20 mA; single-point shield grounding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: ukur tegangan AC antara common sinyal lapangan dan common panel PLC (hati-hati bila sistem terhubung). Jika muncul V_cm signifikan dan pembacaan berosilasi pada frekuensi jala-jala 50 Hz, pasang isolator galvanik atau pastikan shield hanya ditanahkan di satu titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transmitter aliran pada pipa baja berjarak 80 m dari ruang panel menampilkan grafik naik-turun ±1,2 mA setiap kali motor besar di dekat pipa dinyalakan. Pemasangan signal isolator galvanik dan pelepasan ujung kedua shield memutus jalur ground loop. Latihan: Mengapa menghubungkan drain wire shield kabel 4–20 mA di kedua ujung justru berisiko memperburuk noise?</p>
  <h4>Batas Cakupan</h4><p>Aturan grounding shield frekuensi tinggi (Ethernet/VFD 360°) berbeda dari aturan sinyal analog frekuensi rendah.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemisahan PE/FE pada Bab 4B dan interferensi EMI Bab 14C. Sumber: Petruzella (2023), Bab 14; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Memutus kabel pengaman PE gedung untuk menghilangkan ground loop - tindakan ini melanggar keselamatan listrik.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan scaling, satuan, dan filter digital pada pembacaan proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan scaling, satuan, dan filter digital pada pembacaan proses pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kesalahan logika perangkat lunak yang menyebabkan pembacaan analog tampak melompat, terbalik, atau tidak akurat.</p>
  <h4>Poin bahasan</h4><p>Salah pilih tipe data (integer vs float/real), truncating akibat pembagian bulat, rentang RAW count yang tertukar (0–27648 vs 0–4095), serta perbedaan satuan °C/°F atau bar/psi. Pengaruh smoothing/filter rata-rata bergerak (moving average).</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe data INT/DINT/REAL; moving average filter; clamping nilai (saturasi 0–100%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit rumus scaling blok fungsi PLC dengan tiga titik uji (0%, 50%, 100%) dan pastikan variabel antara bertipe floating-point (REAL) sebelum perkalian/pembagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan menulis rumus ((Raw - 819) / 3276) * 100 memakai aritmetika integer membuat seluruh hasil antara 0–99% terpotong menjadi 0 akibat pembagian bulat sebelum dikali 100. Latihan: Tulis ulang urutan operasi perkalian/konversi REAL yang benar agar tidak kehilangan presisi.</p>
  <h4>Batas Cakupan</h4><p>Filter software terlalu besar memperlambat deteksi lonjakan proses nyata yang berbahaya; sesuaikan konstanta waktu filter dengan dinamika sistem.</p>
  <h4>Keterkaitan</h4><p>Langsung merujuk rumus resolusi ADC pada Bab 5E. Sumber: IEC 61131-3:2025; Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan parameter filter tinggi untuk meredam grafik HMI tanpa menyadari alarm tekanan tinggi ikut terlambat memicu.</p>
  </details>
  <details>
  <summary><h3>E. Gangguan spesifik RTD (Pt100) dan termokopel di lingkungan industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah gangguan spesifik RTD (Pt100) dan termokopel di lingkungan industri pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani pola kegagalan khas sensor suhu seperti salah kompensasi kabel, oksidasi terminal, dan sambungan terbalik.</p>
  <h4>Poin bahasan</h4><p>Pengaruh resistansi kabel pada Pt100 2-kawat vs kompensasi 3-kawat/4-kawat. Pengaruh salah jenis kabel ekstensi pada termokopel (efek cold-junction error). Identifikasi putus kawat elemen sensor yang langsung terbaca jauh melampaui batas suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pt100 (100 Ω pada 0 °C; ≈ 0,385 Ω/°C); cold-junction compensation (CJC); kabel kompensasi tipe K/J/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Pt100 (daya/modul dilepas): ukur resistansi di antara kedua ujung elemen (mis. ~109,7 Ω pada 25 °C) dan resistansi kawat kompensasi. Untuk termokopel: periksa kesesuaian warna/bahan kabel ekstensi dan polaritas (+/-) hingga terminal modul CJC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti kabel ekstensi termokopel tipe K sepanjang 15 m dengan kabel tembaga biasa menciptakan sambungan termoelektrik baru di kotak sambung yang menyebabkan galat pembacaan sebesar beda suhu kotak sambung terhadap panel PLC. Latihan: Jelaskan mengapa Pt100 3-kawat lebih tahan galat panjang kabel daripada Pt100 2-kawat.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi tabel resistansi-suhu dan polaritas warna standar sesuai IEC 60751 / IEC 60584.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka diagnosis jaringan komunikasi pada Bab 12. Sumber: Petruzella (2023), Bab 14; Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan terminal sensor RTD dengan blok terminal sekring biasa yang menambah resistansi kontak tak seimbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pola Kegagalan Komunikasi Industri dan Jaringan Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah gangguan koneksi antar-PLC, remote I/O, HMI, dan VFD baik pada jalur serial RS-485 (Modbus RTU) maupun Ethernet industri (Modbus TCP, EtherNet/IP, PROFINET).</p>
  <details>
  <summary><h3>A. Gangguan fisik RS-485 (Modbus RTU): terminasi, polaritas, dan bias</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah gangguan fisik RS-485 (Modbus RTU): terminasi, polaritas, dan bias pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kegagalan link serial akibat salah kabel, pantulan sinyal, atau tidak adanya resistor terminasi.</p>
  <h4>Poin bahasan</h4><p>Topologi daisy-chain wajib (hindari star/cabang panjang). Pemasangan resistor terminasi 120 Ω tepat di dua ujung fisik bus. Polaritas A/B (D+/D-) yang berbeda konvensi antar-merek. Resistor fail-safe bias agar jalur tidak mengambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik kabel RS-485 (120 Ω); polaritas diferensial A/B; panjang kabel maks vs baud rate.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan daya segmen, lepas salah satu ujung atau ukur resistansi antara A dan B: dengan dua resistor 120 Ω terpasang paralel di kedua ujung, bacaan ideal mendekati ≈ 60 Ω. Bila terbaca 120 Ω berarti satu terminasi hilang; bila 40 Ω berarti ada tiga resistor aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini dengan 8 VFD Modbus RTU bekerja baik pada 9600 bps tetapi sering CRC error saat dinaikkan ke 115.200 bps karena teknisi memasang resistor terminasi pada 3 node tengah (R_total ≈ 40 Ω) dan membiarkan cabang stub sepanjang 4 m. Latihan: Apa akibat pembacaan resistansi A-B sebesar 30 Ω pada jaringan RS-485?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan protokol tingkat lanjut; fokus pada komisioning dan perbaikan jalur fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar komunikasi PLC sebelum melihat latensi pada Bab 12B. Sumber: Petruzella (2023), Bab 14; Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menukar-nukar kabel A dan B secara acak saat memakai konverter berbeda merek tanpa memeriksa label D+/D- pada manual.</p>
  </details>
  <details>
  <summary><h3>B. Konflik parameter serial, waktu siklus polling, dan timeout Modbus RTU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konflik parameter serial, waktu siklus polling, dan timeout Modbus RTU pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu siklus komunikasi serial agar tidak melampaui batas timeout master saat jumlah slave bertambah.</p>
  <h4>Poin bahasan</h4><p>Keseragaman parameter (baud rate, data bits, parity, stop bits). Deteksi konflik alamat slave ganda (duplicate node ID). Perhitungan waktu karakter, jeda frame 3,5 karakter, waktu turnaround, dan total waktu polling seluruh slave.</p>
  <h4>Definisi &amp; notasi</h4><p>t_char = (bit_per_char / baud) × 1000 ms; t_3,5 = 3,5 × t_char; t_siklus_total = N_slave × (t_frame + 2×t_3,5 + t_turnaround).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung t_siklus_total untuk semua slave aktif. Pastikan timeout tiap perintah lebih besar dari waktu respons terburuk satu slave, dan siklus pembaruan HMI masih sesuai kebutuhan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 9600 bps (11 bit/karakter), t_char = 1,146 ms dan t_3,5 = 4,01 ms. Untuk frame gabungan request 8 byte + respons 25 byte (33 byte), t_frame = 37,81 ms. Dengan turnaround 20 ms, waktu 1 slave = 65,83 ms, sehingga 12 slave membutuhkan 790,00 ms per putaran. Latihan: Hitung waktu putaran untuk 12 slave yang sama bila baud rate dinaikkan menjadi 19.200 bps (dengan turnaround tetap 20 ms).</p>
  <h4>Batas Cakupan</h4><p>Jika satu slave mati/timeout, mekanisme retry dapat melambatkan polling semua slave lain secara drastis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan latensi komunikasi dengan perilaku alarm HMI (Buku 21). Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengatur timeout terlalu pendek (mis. 50 ms) pada jaringan RS-485 9600 bps sehingga muncul banjir error palsu meski tidak ada kabel rusak.</p>
  </details>
  <details>
  <summary><h3>C. Gangguan lapisan fisik Ethernet industri: kabel, konektor, dan switch</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah gangguan lapisan fisik Ethernet industri: kabel, konektor, dan switch pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi link putus, CRC error, dan port flapping pada jaringan PROFINET, EtherNet/IP, atau Modbus TCP.</p>
  <h4>Poin bahasan</h4><p>Verifikasi konektor RJ45/M12 D-coded industri (4 atau 8 kawat), standar kabel Cat5e/Cat6 berpelindung (STP), LED link/activity switch, deteksi duplex mismatch, serta beban suhu/getaran pada switch unmanaged vs managed.</p>
  <h4>Definisi &amp; notasi</h4><p>Link flapping; CRC/FCS error counter; speed/duplex (100 Mbps Full Duplex); batas panjang segmen tembaga 100 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara berurutan: (1) indikator LED port switch dan modul PLC; (2) baca statistik error port pada managed switch (CRC errors, drops); (3) uji ulang kabel dengan cable certifier/tester; (4) cek jarak kabel dari saluran daya VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Salah satu port remote I/O sering putus 2 detik setiap 10 menit. Statistik managed switch menunjukkan 14.000 CRC error sementara port lain nol; penggantian konektor RJ45 yang kendor langsung menghentikan error. Latihan: Mengapa switch kantor plastik biasa tidak cocok untuk dipasang di dalam panel otomasi bersuhu 48 °C dekat VFD?</p>
  <h4>Batas Cakupan</h4><p>Topologi keamanan siber (firewall, VLAN, zona &amp; conduit IEC 62443) dibahas penuh di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis online Bab 7D dan Bab 8E. Sumber: Petruzella (2023), Bab 14; IEC 61131-2:2017.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kabel Ethernet melingkar rapat di sebelah induktor/filter motor sehingga memicu interferensi paket berkala.</p>
  </details>
  <details>
  <summary><h3>D. Konflik alamat IP, subnet mask, dan penamaan perangkat (device name)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konflik alamat IP, subnet mask, dan penamaan perangkat (device name) pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan penyebab komunikasi Ethernet tidak tersambung meski LED link fisik menyala hijau stabil.</p>
  <h4>Poin bahasan</h4><p>Uji konektivitas lapis IP (ping, arp -a) dari laptop teknisi. Deteksi IP duplikat antar-perangkat atau PLC/HMI cadangan. Perbedaan ketergantungan alamat IP (Modbus TCP/EtherNet/IP) vs station/device name (PROFINET).</p>
  <h4>Definisi &amp; notasi</h4><p>Alamat IPv4; subnet mask; default gateway; device name PROFINET; perintah ping dan arp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika LED link hijau tetapi data tak mengalir: (1) ping IP target dari subnet sama; (2) cek tabel ARP untuk memastikan MAC address cocok dengan pabrikan perangkat; (3) pada PROFINET, pindai accessible devices untuk memastikan device name persis sama dengan konfigurasi hardware.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi mengganti modul remote I/O yang rusak dengan unit baru namun lupa menetapkan device name/IP di modul baru. LED link menyala hijau, tetapi CPU terus menampilkan LED Bus Fault (BF) merah. Latihan: Sebutkan dua gejala khas yang muncul ketika dua perangkat Ethernet di panel memakai alamat IP yang identik.</p>
  <h4>Batas Cakupan</h4><p>Jangan mengubah konfigurasi IP produksi tanpa memperbarui daftar peta IP pada dokumen as-built (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pengaturan laptop teknisi Bab 7D. Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mereset switch jaringan ketika kegagalan sebenarnya berasal dari subnet mask yang salah tulis (mis. 255.255.255.0 vs 255.255.0.0).</p>
  </details>
  <details>
  <summary><h3>E. Broadcast storm, loop kabel switch, dan pemulihan tautan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah broadcast storm, loop kabel switch, dan pemulihan tautan jaringan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kelebihan lalu lintas jaringan yang membuat HMI membeku atau koneksi I/O terputus serentak.</p>
  <h4>Poin bahasan</h4><p>Akibat menancapkan kedua ujung satu kabel patch ke switch unmanaged (Layer-2 loop). Pencegahan menggunakan RSTP/MRP pada managed switch. Teknik isolasi satu-per-satu cabang switch saat terjadi badai siaran (broadcast storm).</p>
  <h4>Definisi &amp; notasi</h4><p>Broadcast storm; spanning tree (RSTP); Media Redundancy Protocol (MRP); pemanfaatan bandwidth (% util).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila semua LED aktivitas port switch berkedip serentak sangat cepat dan ping melompat ratusan ms: (1) putuskan kabel patch interkoneksi yang baru diubah; (2) cabut sementara satu port per waktu sampai lalu lintas normal; (3) aktifkan proteksi loop/RSTP pada switch managed.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pekerjaan perapian kabel malam hari, seluruh layar HMI membeku. Teknisi menemukan satu kabel cadangan tertancap membentuk lingkaran tertutup di dua port switch unmanaged; mencabut satu ujung memulihkan jaringan dalam hitungan detik. Latihan: Jelaskan perbedaan perilaku switch unmanaged dan managed saat terjadi loop kabel fisik.</p>
  <h4>Batas Cakupan</h4><p>Analisis lalu lintas mendalam dengan packet capture (Wireshark) melampaui cakupan pemeliharaan harian dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan beralih ke kegagalan internal CPU/catu daya pada Bab 13. Sumber: Petruzella (2023), Bab 14; IEC 61131-2:2017.</p>
  <h4>Kesalahan umum</h4><p>Mematikan fitur diagnostik/protokol redundansi di switch hanya agar indikator peringatan padam tanpa memperbaiki kabel yang salah pasang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pola Kegagalan CPU, Catu Daya, dan Program Corrupt</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani kegagalan tingkat sistem utama PLC: trip watchdog timer, brownout catu daya, degradasi baterai/superkapasitor, checksum mismatch, dan pemulihan dari kartu memori.</p>
  <details>
  <summary><h3>A. Watchdog timeout dan lonjakan waktu siklus scan CPU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah watchdog timeout dan lonjakan waktu siklus scan CPU pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis mengapa CPU mendadak masuk mode STOP akibat program melampaui batas waktu eksekusi maksimum.</p>
  <h4>Poin bahasan</h4><p>Fungsi watchdog timer sebagai pengaman perangkat lunak terhadap infinite loop. Penyebab lonjakan waktu scan: loop FOR/WHILE tanpa batas keluar, rekursi, lonjakan beban komunikasi HMI, atau gangguan interupsi terlalu rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Watchdog timer (WDT, mis. 150–500 ms); T_scan_min, T_scan_avg, T_scan_max; event STOP cycle time exceeded.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspor diagnostic buffer (Bab 8E) dan catat nilai T_scan_max. Periksa blok kode yang baru diubah atau loop iterasi yang tergantung pada indeks dinamis/array sebelum mempertimbangkan menaikkan batas watchdog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pembaruan resep, indeks loop WHILE tidak memenuhi syarat keluar saat nilai target 0, membuat T_scan menembus batas watchdog 150 ms sehingga CPU langsung STOP. Latihan: Mengapa menaikkan batas watchdog dari 150 ms ke 2.000 ms bukan solusi yang tepat untuk gejala infinite loop?</p>
  <h4>Batas Cakupan</h4><p>Hanya batas watchdog yang sedikit di atas beban puncak sah (margin terukur) yang boleh dikonfigurasi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan konsep siklus scan Bab 1B dan diagnostic buffer Bab 8E. Sumber: Petruzella (2023), Bab 5 dan 13; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4><p>Terus menekan restart CPU tanpa memperbaiki loop penyebab sehingga mesin berhenti lagi pada kondisi input yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Brownout, ripple tegangan berlebih, dan kegagalan catu daya 24 V DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah brownout, ripple tegangan berlebih, dan kegagalan catu daya 24 V DC pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi gangguan catu daya yang tampak seperti 'PLC reset acak' akibat turunnya tegangan sesaat di bawah batas kerja.</p>
  <h4>Poin bahasan</h4><p>Penyebab brownout: kapasitas arus PSU pas-pasan, lonjakan inrush beban solenoid/motor kecil, sambungan kendor, atau penuaan kapasitor filter PSU (ripple AC meningkat). Batas kerja IEC 61131-2 (20,4–28,8 V DC).</p>
  <h4>Definisi &amp; notasi</h4><p>Brownout; ripple tegangan AC (mV_pp pada jalur DC); margin daya PSU (disarankan beban ≤ 70–80% rating).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan 24 V DC dengan multimeter mode Min/Max dan mode AC mV (untuk indikasi ripple kasar) langsung di terminal CPU saat beban terbesar masuk. Pastikan V_min tidak turun di bawah 20,4 V DC dan pertimbangkan memisahkan PSU kontrol dari PSU aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap kali 3 solenoid rem aktif bersamaan, arus beban melonjak sehingga tegangan pada rel 24 V DC bersama turun sementara ke 18,9 V DC dan me-reboot CPU PLC. Memisahkan catu daya khusus PLC/sensor dari catu daya solenoid menghilangkan reset acak. Latihan: Hitung beban maksimum disarankan (80%) untuk PSU 24 V DC 10 A.</p>
  <h4>Batas Cakupan</h4><p>Gunakan osiloskop terisolasi (Bab 7E) bila ingin memverifikasi nilai ripple frekuensi switching secara presisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan drop tegangan kabel pada Bab 4E. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membebani satu catu daya 24 V DC hingga 98% rating nominal untuk melayani CPU, HMI, sensor, dan puluhan solenoid sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Degradasi baterai cadangan, superkapasitor, dan kehilangan data retentive</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah degradasi baterai cadangan, superkapasitor, dan kehilangan data retentive pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hilangnya program RAM atau nilai parameter/resep penting saat listrik pabrik padam.</p>
  <h4>Poin bahasan</h4><p>Perbedaan penyimpanan berbasis baterai lithium (mempertahankan RAM/jam RTC) vs superkapasitor (bertahan hari/minggu) vs memori non-volatil (Flash/EEPROM/SD card). Dampak tegangan baterai lemah terhadap waktu RTC dan counter produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>RTC (Real-Time Clock); data retentive; baterai cadangan (mis. Li-SOCl2 3,6 V); masa simpan daya superkapasitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat peringatan baterai lemah muncul di LED/diagnostic buffer: (1) pastikan backup lengkap sudah ditarik (Bab 16); (2) ikuti manual pabrikan apakah baterai harus diganti saat daya ON (hot-swap) atau dengan kapasitor penahan agar memori tidak terhapus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mati listrik akhir pekan, lini kehilangan seluruh parameter kalibrasi dan jam log kembali ke tahun 1970 karena baterai lithium CPU sudah melewati umur pakai 3 tahun. Latihan: Mengapa mengganti baterai saat daya PLC dimatikan total dapat berisiko pada CPU tipe lama?</p>
  <h4>Batas Cakupan</h4><p>Buang baterai lithium bekas sesuai aturan limbah B3/elektronik setempat.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pemeliharaan preventif pada Bab 17. Sumber: Petruzella (2023), Bab 2 dan 13; Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan 'Low Battery' hingga terjadi pemadaman listrik besar pertama.</p>
  </details>
  <details>
  <summary><h3>D. Program corrupt, checksum mismatch, dan ketidakcocokan firmware</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah program corrupt, checksum mismatch, dan ketidakcocokan firmware pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi serta menangani kerusakan struktur memori program PLC atau ketidaksesuaian versi firmware pasca-gangguan listrik atau update.</p>
  <h4>Poin bahasan</h4><p>Penyebab umum program corrupt: mati listrik saat proses download/write Flash berlangsung, kerusakan media SD card, interferensi EMC ekstrem, atau bug firmware. Pengecekan checksum proyek dan tabel kompatibilitas firmware.</p>
  <h4>Definisi &amp; notasi</h4><p>Checksum mismatch; memori Flash/SD card error; firmware revision (major.minor); recovery download.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika CPU menolak masuk RUN dengan pesan 'Program Corrupt/Checksum Error': (1) simpan log diagnostic buffer; (2) periksa kondisi fisik kartu memori/slot; (3) bandingkan checksum dengan arsip master (Bab 16); (4) lakukan factory reset/format terkontrol hanya bila backup sah sudah tersedia dan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemadaman listrik tiba-tiba saat teknisi melakukan download meninggalkan struktur blok setengah tertulis sehingga CPU bertahan di mode STOP. Pemulihan dilakukan dengan memuat ulang arsip baseline terverifikasi dari kartu memori baru. Latihan: Sebutkan 3 tindakan pencegahan wajib sebelum menekan tombol Download atau Firmware Update di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Jangan melakukan pembaruan firmware pada mesin produksi stabil kecuali untuk menutup bug kritis yang terdokumentasi oleh pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur pemulihan penuh pada Bab 16. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pembaruan firmware tanpa memeriksa apakah versi engineering software dan modul remote I/O masih kompatibel.</p>
  </details>
  <details>
  <summary><h3>E. Gangguan backplane, slot modul longgar, dan prosedur hot-swap aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah gangguan backplane, slot modul longgar, dan prosedur hot-swap aman pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani error komunikasi internal rak PLC tanpa merusak modul elektronik akibat pelepasan paksa saat bertegangan.</p>
  <h4>Poin bahasan</h4><p>Gejala konektor backplane kotor atau tidak mengunci (I/O bus fault, modul hilang-muncul saat panel bergetar). Perbedaan modul yang mendukung hot-swap vs wajib power-off total sebelum dicabut.</p>
  <h4>Definisi &amp; notasi</h4><p>Backplane bus; latch pengunci modul; hot-swap; proteksi ESD (gelang anti-statis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecuali manual pabrikan secara eksplisit menyatakan hot-swap didukung: (1) lakukan LOTO dan matikan daya panel; (2) gunakan gelang ESD; (3) lepas dan pasang kembali modul dengan rata; (4) periksa pengait mekanis hingga berbunyi klik sebelum menyalakan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin bergetar hebat memicu error acak 'Slot 5 missing'. Pemeriksaan menunjukkan pengait bawah modul belum mengunci sempurna sehingga konektor backplane merenggang tipis. Latihan: Sebutkan 3 langkah pemeriksaan sebelum memutuskan apakah sebuah modul I/O rusak permanen atau hanya bermasalah kontak backplane.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah menyentuh pin konektor tembaga backplane secara langsung dengan tangan kosong.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka teknik pelacakan gangguan intermiten di Bab 14. Sumber: Petruzella (2023), Bab 13; IEC 61131-2:2017.</p>
  <h4>Kesalahan umum</h4><p>Mencabut modul I/O standar saat panel bertegangan 24 V DC hidup hanya untuk 'mereset' kanal yang macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Diagnostik Intermiten dan Perekaman Data Berbasis Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi khusus menangkap gangguan yang datang dan pergi secara tak menentu menggunakan perekaman tren, trigger cerdas, dan korelasi variabel lingkungan.</p>
  <details>
  <summary><h3>A. Karakteristik gangguan intermiten dan jebakan 'tidak terjadi saat dilihat'</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah karakteristik gangguan intermiten dan jebakan 'tidak terjadi saat dilihat' pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana observasi terukur agar gangguan sporadis tidak berujung pada penggantian komponen tanpa dasar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gangguan keras (hard fault / permanen) vs intermiten (dipicu kondisi beban, suhu, getaran, atau urutan waktu langka). Mengapa pemantauan visual manusia tidak efektif untuk kejadian 1× per shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Intermittent fault; reproducibility; kondisi pemicu (trigger condition); laju kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat lembar pelacakan sementara: catat setiap kejadian (jam, produk/resep aktif, suhu ruang, mesin tetangga yang baru start, dan alarm pertama). Cari pola kesamaan setelah minimal 3–5 kejadian terekam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor posisi silinder gagal hanya pada shift siang setelah mesin bekerja 4 jam. Log kejadian menyingkap korelasi kuat dengan suhu ruang panel &gt; 46 °C yang membuat tegangan switching sensor bergeser. Latihan: Rancang 4 kolom tambahan pada buku log operator untuk memburu alarm intermiten yang muncul rata-rata 2 kali sehari.</p>
  <h4>Batas Cakupan</h4><p>Jangan menjanjikan penutupan akar masalah pada gangguan intermiten sebelum kondisi pemicunya terbukti dapat dijelaskan atau direproduksi.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan teknik wawancara Bab 9A. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'tidak ada masalah ditemukan (no fault found)' lalu menutup tiket begitu gejala kebetulan tidak muncul saat inspeksi 15 menit.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi perekaman tren (trace/logger) dengan pre-trigger dan post-trigger</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konfigurasi perekaman tren (trace/logger) dengan pre-trigger dan post-trigger pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam data sebelum, saat, dan sesudah momen kegagalan agar urutan sebab-akibat tidak hilang.</p>
  <h4>Poin bahasan</h4><p>Pengaturan buffer melingkar (circular buffer). Pemilihan rasio pre-trigger (mis. 50% sebelum alarm) dan post-trigger (50% sesudah alarm). Penentuan laju sampling yang cukup menangkap lebar pulsa tanpa membanjiri memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Circular buffer; pre-trigger; post-trigger; kondisi stop-trigger (mis. saat bit Alarm = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang pemicu otomatis: (1) masukkan 8–12 sinyal kandidat ke logger/trace CPU; (2) aktifkan perekaman berulang dengan stop-trigger pada alarm pertama; (3) simpan data mentah (CSV) segera setelah kejadian untuk dianalisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan trace CPU berkapasitas 2.000 sampel dan sampling 10 ms (jendela total 20 s), pengaturan pre-trigger 50% menampilkan tepat 10 detik peristiwa menjelang trip motor dan 10 detik respons penghentian setelahnya. Latihan: Hitung durasi jendela total jika 4.000 sampel dicuplik setiap 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Pastikan format timestamp sinkron (NTP) dengan SCADA agar korelasi lintas sistem akurat.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fitur trace dari Bab 8B. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan trigger hanya untuk mulai merekam tepat setelah alarm terjadi sehingga penyebab pemicunya justru hilang dari grafik.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali interferensi elektromagnetik (EMI) dari VFD dan beban switching</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali interferensi elektromagnetik (EMI) dari VFD dan beban switching pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi serta meredam kopling gangguan frekuensi tinggi yang membuat sinyal analog atau komunikasi terganggu hanya saat motor tertentu aktif.</p>
  <h4>Poin bahasan</h4><p>Mekanisme kopling EMI (induktif, kapasitif, radiasi, dan konduktif). Perbedaan gejala saat kabel motor VFD tak berpelindung bersebelahan dengan kabel kontrol. Pemeriksaan pengikatan shield 360° pada gland EMC kabel motor VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>EMI (Electromagnetic Interference); kopling kapasitif/induktif; kabel VFD shielded simetris; filter EMC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji korelasi cepat: amati sinyal bermasalah saat VFD dalam mode STOP (carrier mati) dibanding saat RUN pada beban rendah dan tinggi. Bila gangguan muncul instan begitu VFD RUN meski arus motor kecil, curigai interferensi switching PWM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai timbangan load cell melompat ±20 g setiap kali VFD konveyor di dekatnya mulai berputar. Penggantian kabel motor standar dengan kabel shielded yang diikat EMC gland 360° menghilangkan lonjakan. Latihan: Sebutkan 3 tindakan fisik untuk memisahkan jalur kabel daya VFD dan kabel sinyal sensitif tanpa mengganti perangkat.</p>
  <h4>Batas Cakupan</h4><p>Rancangan proteksi EMC tingkat sistem merujuk pada standar IEC 61326 / IEC 61800-3 serta panduan instalasi pabrikan VFD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan ground loop Bab 11C dan noise Ethernet Bab 12C. Sumber: IEC 60204-1:2016+AMD1:2021; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pigtail panjang untuk menyambung shield kabel motor VFD ke terminal PE sehingga melemahkan peredaman frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi gangguan terhadap siklus termal, getaran, dan perubahan beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah korelasi gangguan terhadap siklus termal, getaran, dan perubahan beban pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan apakah kegagalan elektronik atau mekanis dipicu oleh ekspansi termal, panas berlebih panel, atau getaran mesin.</p>
  <h4>Poin bahasan</h4><p>Efek kenaikan suhu terhadap resistansi kontak, kapasitor PSU, dan derating modul. Efek getaran berulang terhadap konektor terminal pegas/sekrup yang tidak dikencangkan torsi. Uji pengetukan ringan aman (vibration tap test) pada komponen non-tegangan atau terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu panel dalam (°C); delta-T pendinginan; kamera termografi inframerah; ekspansi termal ΔL = α × L × ΔT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren suhu dalam panel terhadap waktu munculnya error. Gunakan kamera termal (tanpa menyentuh terminal hidup) untuk mendeteksi hot spot pada MCB, terminal, atau kontaktor yang mulai teroksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangka/rel panel aluminium sepanjang 1.200 mm yang mengalami kenaikan suhu ΔT = 25 K (α = 23,1 × 10⁻⁶ /K) memuai sebesar ΔL = 1200 × 23,1×10⁻⁶ × 25 = 0,693 mm. Jika terminal kaku mengalami siklus panas-dingin berulang, sambungan dapat melonggar. Latihan: Bagaimana cara membedakan terminal panas akibat arus beban memang tinggi dari terminal panas akibat baut longgar?</p>
  <h4>Batas Cakupan</h4><p>Saat menggunakan kamera termal, perhatikan nilai emisivitas permukaan (logam mengilap memantulkan panas sehingga butuh pita matte/acuan).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perhitungan pendinginan panel di Bab 17A. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu permukaan komponen dengan termometer kontak fisik langsung pada terminal bertegangan aktif.</p>
  </details>
  <details>
  <summary><h3>E. Analisis akar masalah (5-Why dan diagram tulang ikan) pasca-data terkumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis akar masalah (5-Why dan diagram tulang ikan) pasca-data terkumpul pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan berbasis bukti untuk mencegah gangguan intermiten yang sama terulang kembali di lini lain.</p>
  <h4>Poin bahasan</h4><p>Penerapan 5-Why berbasis data ukur (bukan opini). Pemetaan faktor Ishikawa (Mesin, Material/Kabel, Metode, Manusia, Pengukuran, Lingkungan). Verifikasi setiap cabang kausal terhadap log rekaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis 5-Why; diagram Ishikawa (fishbone); tindakan pencegahan sistemik (CAPA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan: (1) tulis pernyataan masalah spesifik (objek + gejala + waktu); (2) tanya 'mengapa' hanya berdasarkan fakta terukur; (3) berhenti pada akar yang dapat dikendalikan (bukan sekadar menyalahkan 'human error'); (4) tetapkan tindakan pencegahan dan pemiliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alarm komunikasi putus intermiten → kabel RJ45 longgar → klip pengunci patah → pintu panel sering menekuk kabel → tidak ada cable strain relief → tindakan permanen berupa penataan ulang jalur kabel dengan strain relief dan inspeksi rutin di semua panel kembar. Latihan: Terapkan 5-Why pada kasus PSU 24 V DC trip saat suhu ruang mencapai 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Jangan menerapkan sistem manajemen mutu penuh; fokus pada pencegahan berulang di lingkungan PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan laporan kegagalan Bab 19D dan pemeliharaan preventif Bab 17. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada jawaban pertama ('karena kabel putus') tanpa mencari penyebab mengapa kabel tersebut bisa putus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Dokumentasi As-Built, Skema Kabel, dan Daftar Tag</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan disiplin dokumentasi as-built agar kondisi fisik panel dan kode PLC di lapangan selalu identik dengan gambar yang dipegang tim pemeliharaan.</p>
  <details>
  <summary><h3>A. Pengertian redline dan transformasi gambar desain menjadi as-built</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengertian redline dan transformasi gambar desain menjadi as-built pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh modifikasi kabel, penambahan relai, dan pemindahan alamat kanal selama komisioning tercermin pada gambar resmi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gambar Issued for Construction (IFC) vs redline lapangan vs gambar As-Built final. Standar warna koreksi redline (mis. merah: tambah/ubah, hijau/coret: hapus, biru: catatan). Prosedur pembaruan CAD.</p>
  <h4>Definisi &amp; notasi</h4><p>IFC; redline drawing; As-Built; blok revisi (revision cloud &amp; revision table).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan fisik di panel wajib langsung ditandai di salinan cetak redline sebelum pulang pada hari yang sama. Di akhir SAT, seluruh markup dikonsolidasikan menjadi file CAD/PDF As-Built berstatus 'Final Rev 0' atau 'Rev A'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama SAT, sensor LS-205 dipindah dari kanal %I1.4 yang rusak ke kanal cadangan %I1.7. Tanpa markup redline dan pembaruan As-Built, teknisi shift berikutnya akan memeriksa terminal %I1.4 yang kosong saat terjadi gangguan. Latihan: Sebutkan 4 informasi wajib di dalam kotak revisi gambar listrik panel.</p>
  <h4>Batas Cakupan</h4><p>Tanda tangan penanggung jawab teknis diperlukan sebelum menerbitkan versi As-Built resmi.</p>
  <h4>Keterkaitan</h4><p>Memenuhi persyaratan dokumentasi teknis pada IEC 60204-1:2016+AMD1:2021. Sumber: IEC 60204-1:2016+AMD1:2021; IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan coretan pensil di kertas gambar yang disimpan terlipat di dasar panel tanpa pernah dipindahkan ke arsip digital CAD.</p>
  </details>
  <details>
  <summary><h3>B. Struktur daftar I/O (I/O list), peta memori, dan kamus tag</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah struktur daftar I/O (I/O list), peta memori, dan kamus tag pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi nama tag, alamat fisik, tipe sinyal, dan batas alarm antara lembar data, program PLC, dan layar HMI.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib I/O list: Tag ID, deskripsi fungsi, lokasi fisik, tipe sinyal (DI/DO/AI/AO), rentang teknik, alamat PLC (%I/%Q), nomor terminal/wire, dan kondisi fail-safe. Sinkronisasi otomatis ekspor-impor tag.</p>
  <h4>Definisi &amp; notasi</h4><p>I/O list; tag dictionary; fail-safe state (NO/NC); nomor terminal/ferrule.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit silang acak (mis. 10% kanal atau seluruh kanal kritis) antara daftar I/O cetak, label fisik kabel di blok terminal, dan tabel simbol di dalam proyek PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dokumen menuliskan sensor tekanan PT-102 sebagai 0–16 bar tetapi program PLC mengskalakan ke 0–10 bar, operator akan menerima informasi menyesatkan sebesar 37,5%. Latihan: Susun 1 baris lengkap I/O list untuk sensor suhu ruang panel TT-01 bertipe Pt100.</p>
  <h4>Batas Cakupan</h4><p>Konvensi penamaan database historian skala pabrik dirujuk ke Buku 21.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah interpretasi gejala pada Bab 5 dan Bab 8. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai nama tag generik seperti 'Sensor_1' atau 'Output_A' tanpa mengaitkannya dengan kode fisik pada skema listrik.</p>
  </details>
  <details>
  <summary><h3>C. Penomoran ferrule kabel, label komponen, dan keterlacakan fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penomoran ferrule kabel, label komponen, dan keterlacakan fisik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap kawat dan komponen di dalam panel maupun kotak sambung mudah dilacak saat pemecahan masalah cepat.</p>
  <h4>Poin bahasan</h4><p>Standar identifikasi dua ujung kabel (source-destination atau wire-number sesuai halaman/kolom gambar). Pelabelan komponen eksternal di pintu panel dan internal di pelat dasar sesuai IEC 60204-1. Ketahanan label terhadap panas/oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Ferrule penanda; sistem page-column numbering (mis. 04.12); label tahan minyak/panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keutuhan label di titik rawan (kotak sambung basah, sekitar motor panas, duct penuh). Pastikan nomor ferrule terbaca tanpa memutar atau melepas kabel dari terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat berlabel '07.03-1' langsung memberi petunjuk bagi teknisi bahwa kawat tersebut berasal dari gambar skema halaman 07 kolom 03 sehingga menghemat menit krusial saat downtime produksi. Latihan: Bandingkan kelebihan sistem penomoran berdasarkan halaman/kolom versus penomoran berurutan sederhana (1, 2, 3...) saat ada penambahan kabel di kemudian hari.</p>
  <h4>Batas Cakupan</h4><p>Aturan warna konduktor AC/DC/PE tetap wajib mengikuti kode yang berlaku (IEC 60204-1).</p>
  <h4>Keterkaitan</h4><p>Mendukung kecepatan isolasi di Bab 9B. Sumber: IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Mencetak label kertas biasa dengan selotip yang mudah terlepas akibat panas 45 °C di dalam panel dalam beberapa bulan.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi parameter VFD, sensor pintar, dan konfigurasi switch jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dokumentasi parameter VFD, sensor pintar, dan konfigurasi switch jaringan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi berkas As-Built di luar kode PLC agar penggantian perangkat rusak dapat diselesaikan tanpa menebak ulang parameter.</p>
  <h4>Poin bahasan</h4><p>Arsip parameter VFD (arus motor, frekuensi maks, akselerasi/deselerasi, kurva V/f, mode kontrol, konfigurasi I/O). Parameter transmitter analog/digital (rentang, damping, fail-safe). Konfigurasi port VLAN/RSTP pada switch managed.</p>
  <h4>Definisi &amp; notasi</h4><p>File backup parameter VFD; export konfigurasi switch (.cfg); daftar pengaturan DIP switch modul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah seluruh penyetelan wet run selesai, ekspor berkas parameter elektronik setiap VFD dan switch jaringan ke satu folder As-Built terindeks berdasarkan nomor tag unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat VFD konveyor utama rusak di malam hari, ketersediaan file parameter As-Built memungkinkan unit pengganti langsung dikonfigurasi dan berproduksi dalam 20 menit alih-alih 4 jam penyetelan ulang. Latihan: Sebutkan 5 parameter kritis VFD yang wajib dicatat jika perangkat tidak mendukung ekspor file digital.</p>
  <h4>Batas Cakupan</h4><p>Dokumen kredensial kata sandi disimpan terpisah secara aman sesuai kebijakan keamanan OT (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat lengkap sebelum arsip master backup pada Bab 16. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencadangkan program PLC namun lupa menyimpan daftar parameter VFD dan HMI.</p>
  </details>
  <details>
  <summary><h3>E. Penyimpanan dokumen fisik di panel dan repositori digital terkontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyimpanan dokumen fisik di panel dan repositori digital terkontrol pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin dokumentasi As-Built mudah ditemukan saat kondisi darurat namun terlindungi dari kehilangan dan duplikasi versi.</p>
  <h4>Poin bahasan</h4><p>Kantong dokumen panel berisi skema ringkas As-Built terbaru dan lembar daftar revisi. Penyimpanan salinan digital di server terkelola dengan struktur folder baku dan penomoran versi. Kode QR referensi (opsional).</p>
  <h4>Definisi &amp; notasi</h4><p>Single source of truth; penamaan versi (YYYYMMDD_Rev); kantong dokumen tahan debu/minyak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan satu folder pusat sebagai sumber kebenaran tunggal. Setiap kali revisi baru diterbitkan, arsipkan edisi lama ke folder 'Superseded/Obsolete' agar tidak ada teknisi yang tidak sengaja membuka gambar usang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Struktur folder `LINE02_ASBUILT/01_Skema_Listrik`, `02_IO_List`, `03_Backup_PLC_HMI`, `04_Parameter_VFD`, `05_Manual_Vendor` memudahkan pencarian saat downtime pukul 02.00 dini hari. Latihan: Mengapa menaruh nama file 'Skema_Final_Revisi_Baru_FIX2.pdf' berbahaya bagi operasional pabrik?</p>
  <h4>Batas Cakupan</h4><p>Kebijakan retensi arsip jangka panjang mengikuti aturan mutu perusahaan (mis. ISO 9001).</p>
  <h4>Keterkaitan</h4><p>Menjembatani dokumentasi fisik (Bab 15) menuju strategi backup digital (Bab 16). Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan satu-satunya salinan gambar As-Built di komputer pribadi milik satu teknisi proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Strategi Backup, Manajemen Versi, dan Pemulihan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang disiplin pencadangan perangkat lunak PLC, HMI, SCADA, dan VFD dengan verifikasi integritas checksum serta latihan pemulihan nyata (restore drill).</p>
  <details>
  <summary><h3>A. Aturan pencadangan 3-2-1 dan daftar aset wajib dicadangkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan pencadangan 3-2-1 dan daftar aset wajib dicadangkan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun arsitektur backup tahan bencana agar tidak terjadi titik kegagalan tunggal pada arsip otomasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Prinsip 3 salinan data, 2 media berbeda (mis. server lokal &amp; harddisk/NAS terpisah), 1 salinan di luar lokasi fisik (off-site/cloud aman sesuai kebijakan OT). Cakupan aset: proyek PLC, HMI/SCADA, parameter VFD, switch, resep, dan lisensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan backup 3-2-1; master backup; off-site copy; backup resep &amp; retentive data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat inventaris aset backup per lini produksi. Pastikan tiap item memiliki lokasi primer, sekunder, dan off-site, plus jadwal pembaruan otomatis atau manual pasca-perubahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ruang kontrol mengalami kebakaran kecil atau ransomware pada PC teknik, salinan offline/terisolasi (off-site) memungkinkan pemulihan total tanpa harus memprogram ulang pabrik dari nol. Latihan: Evaluasi apakah menyimpan dua salinan proyek PLC di laptop yang sama dan satu di USB yang menancap di PC HMI sudah memenuhi aturan 3-2-1.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan jaringan cloud/off-site untuk sistem OT wajib disetujui tim keamanan siber sesuai Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembekuan versi pasca-FAT di Bab 3F dan arsip As-Built Bab 15E. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mem-backup file sumber PLC ketika terjadi masalah besar tanpa pernah mencadangkan data resep dan setelan operator terbaru.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi integritas backup dengan checksum SHA-256 dan uji buka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi integritas backup dengan checksum SHA-256 dan uji buka pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan arsip backup benar-benar utuh, bebas korupsi, dan dapat dibuka oleh software engineering sebelum dibutuhkan saat darurat.</p>
  <h4>Poin bahasan</h4><p>Cara kerja hash/checksum SHA-256 untuk mendeteksi satu bit kerusakan atau modifikasi file. Kewajiban melakukan uji buka arsip (test open) pada workstation pemeliharaan untuk memastikan tidak ada library yang hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Checksum SHA-256; manifest integritas (.txt/.csv); kelengkapan library/HSP/GSDML.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah membuat backup: (1) simpan arsip tunggal terkompresi (.zap/.zip); (2) hitung SHA-256 dan catat di log manifest; (3) buka arsip di laptop berbeda untuk memastikan tidak muncul peringatan 'missing device description/GSDML'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arsip backup tersimpan selama 2 tahun, namun saat PLC mati baru ketahuan file korup atau versi GSDML modul remote I/O hilang. Verifikasi SHA-256 dan uji buka mencegah kegagalan senyap ini. Latihan: Mengapa satu salinan 'Upload dari PLC' sering tidak cukup tanpa file proyek offline asli?</p>
  <h4>Batas Cakupan</h4><p>File hasil backup tidak boleh dibuka dan disimpan ulang sembarangan di tempat aslinya agar hash manifest tidak berubah.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan baseline untuk compare Bab 8A. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ikon file yang tampil di folder berarti backup pasti sehat tanpa pernah memverifikasi ukuran, hash, atau uji buka.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen versi (versioning), catatan perubahan, dan persetujuan revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah manajemen versi (versioning), catatan perubahan, dan persetujuan revisi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak setiap perubahan logika PLC/HMI pasca-komisioning dengan aturan penamaan versi yang tegas.</p>
  <h4>Poin bahasan</h4><p>Skema versi semantik sederhana (Mayor.Minor.Patch, mis. v2.1.3). Log perubahan (who, when, why, what blocks changed, rollback file). Pengendalian perubahan darurat (emergency change control) pada shift malam.</p>
  <h4>Definisi &amp; notasi</h4><p>Change log; version numbering; rollback version; MOC (Management of Change).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan program: (1) simpan dulu salinan kondisi berjalan sebagai titik rollback; (2) beri nomor versi baru; (3) catat alasan, blok berubah, dan nama pengubah di log revisi; (4) simpan kembali setelah diuji di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `L02_PLC_v1.2.0_20261223_PerbaikanTimerSortir.zap` langsung membedakan revisi pasca-SAT dari baseline `v1.0.0`. Latihan: Rancang 6 kolom wajib pada buku/log perubahan program PLC untuk satu area pabrik.</p>
  <h4>Batas Cakupan</h4><p>Prosedur persetujuan perubahan pada sistem berisiko tinggi (safety PLC) memerlukan otorisasi terpisah sesuai manajemen risiko keselamatan.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip root cause fix Bab 9D. Sumber: Petruzella (2023), Bab 13; IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menimpa langsung file master lama setiap kali melakukan perbaikan kecil sehingga tidak ada jalan kembali saat modifikasi baru memicu bug.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur uji pemulihan nyata (restore drill) dari nol ke perangkat cadangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah prosedur uji pemulihan nyata (restore drill) dari nol ke perangkat cadangan pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih tim pemeliharaan dan mengukur waktu pemulihan sesungguhnya (RTO) menggunakan PLC atau simulator cadangan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan backup yang 'ada' vs backup yang 'teruji dapat dipulihkan'. Langkah restore: pemasangan perangkat baru → penyesuaian firmware/IP → download program &amp; parameter → verifikasi checksum &amp; nilai awal.</p>
  <h4>Definisi &amp; notasi</h4><p>RTO (Recovery Time Objective); RPO (Recovery Point Objective); cold spare PLC; restore drill.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan latihan terjadwal (mis. setahun sekali) di unit latih/cadangan: ukur waktu mulai dari membuka kemasan modul baru hingga CPU masuk mode RUN dengan program lengkap dan parameter pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat restore drill terungkap bahwa laptop teknisi baru membutuhkan instalasi paket GSDML lama dan file lisensi belum tersedia, hambatan tersebut berhasil diselesaikan pada waktu luang-bukan saat lini produksi berhenti. Latihan: Tentukan daftar 5 perlengkapan wajib di 'Tas Darurat Pemulihan PLC' untuk lini kritis.</p>
  <h4>Batas Cakupan</h4><p>Restore drill dilakukan di unit uji/cadangan atau saat shutdown terjadwal, bukan di atas lini yang sedang berproduksi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan MTTR pada Bab 19D. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji pemulihan backup hingga hari di mana CPU produksi benar-benar mati total.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan media penyimpanan cadangan, kartu memori, dan lisensi software</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengelolaan media penyimpanan cadangan, kartu memori, dan lisensi software pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keawetan media SD card industri, USB flash, serta dokumentasi kepemilikan lisensi perangkat lunak otomasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan SD card komersial vs industrial-grade (ketahanan suhu dan siklus tulis flash). Pencatatan serial number dan lokasi penyimpanan lisensi engineering software. Risiko kedaluwarsa sertifikat/lisensi runtime SCADA.</p>
  <h4>Definisi &amp; notasi</h4><p>Industrial-grade SD card; write cycle endurance; activation/license key backup; spare hardware list.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu kartu memori industri terisi program terverifikasi di dalam lemari terkunci ruang kontrol (terlabel tanggal dan versi). Audit masa berlaku lisensi SCADA/engineering software setiap tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan SD card konsumen murah pada panel 50 °C untuk pencatatan data frekuensi tinggi cepat menghabiskan siklus tulis sehingga menyebabkan kegagalan boot. Latihan: Sebutkan 3 alasan mengapa backup lisensi software sama pentingnya dengan backup file program PLC.</p>
  <h4>Batas Cakupan</h4><p>Patuhi ketentuan lisensi resmi dari masing-masing pabrikan perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan beralih ke pemeliharaan preventif fisik panel di Bab 17. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan USB berisi seluruh backup lini di saku teknisi atau di lingkungan lembap/bermagnet dekat motor besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemeliharaan Preventif Panel PLC dan SCADA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun praktik pemeliharaan preventif dasar untuk panel PLC/SCADA-pendinginan, baterai/UPS, kebersihan, dan audit log-tanpa melampaui batas ke manajemen aset RCM penuh.</p>
  <details>
  <summary><h3>A. Manajemen termal panel, filter udara, dan laju pendinginan wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah manajemen termal panel, filter udara, dan laju pendinginan wajib pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan aliran udara pendingin dan menjaga suhu dalam panel tetap di bawah batas derating perangkat PLC/VFD.</p>
  <h4>Poin bahasan</h4><p>Dampak suhu tinggi terhadap umur kapasitor elektrolitik dan modul PLC. Perhitungan laju aliran udara volumetrik dari rugi daya komponen. Jadwal pembersihan/penggantian filter kipas serta verifikasi arah aliran udara (bawah masuk, atas keluar).</p>
  <h4>Definisi &amp; notasi</h4><p>V_dot = Q_loss / (ρ × c_p × ΔT) (m³/s); kalikan 3.600 untuk m³/jam; ρ_udara ≈ 1,2 kg/m³; c_p ≈ 1.005 J/(kg·K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan rugi daya (W) dari PSU, PLC, VFD, dan transformator di dalam panel. Tentukan ΔT maksimum yang diizinkan (mis. ambien 35 °C → dalam panel maks 45 °C, ΔT = 10 K). Hitung V_dot lalu periksa apakah kipas dan filter bersih mampu memenuhinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel berrugi daya total Q_loss = 220 W dengan ΔT = 10 K memerlukan laju aliran udara V_dot = 220 / (1,2 × 1.005 × 10) = 0,01824 m³/s = 65,67 m³/jam. Filter kotor yang memangkas aliran separuhnya akan mendorong suhu dalam panel melampaui 55 °C. Latihan: Hitung kebutuhan aliran udara (m³/jam) jika rugi daya naik menjadi 330 W dengan ΔT tetap 10 K.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tidak memperhitungkan radiasi panas matahari langsung atau konduksi dinding panel luar ruang (outdoor); gunakan faktor koreksi tambahan bila outdoor.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan batas suhu operasi IEC 61131-2 pada Bab 4A dan gangguan termal Bab 14D. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengganjal pintu panel terbuka terus-menerus agar suhu turun, yang justru menghilangkan rating IP dan memasukkan debu/serangga konduktif.</p>
  </details>
  <details>
  <summary><h3>B. Pemeliharaan preventif baterai CPU, UPS panel, dan catu daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeliharaan preventif baterai CPU, UPS panel, dan catu daya pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keandalan sumber daya cadangan agar pemadaman singkat tidak merusak data atau menghentikan proses secara kasar.</p>
  <h4>Poin bahasan</h4><p>Jadwal uji beban (discharge test) dan pemantauan umur pakai baterai SLA/lithium UPS (umumnya 2–4 tahun tergantung suhu). Pencatatan tegangan mengambang (float voltage) dan pemeriksaan fisik penggembungan/korosi terminal baterai.</p>
  <h4>Definisi &amp; notasi</h4><p>Float voltage; baterai SLA/VRLA; uji discharge terjadwal; kapasitas otonomi UPS (lihat Bab 6D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiap 3–6 bulan: (1) inspeksi visual bodi baterai (bebas retak/kembung); (2) bersihkan oksidasi terminal; (3) uji alih beban singkat saat shutdown terencana untuk membuktikan UPS benar-benar menopang PLC/SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah UPS berkapasitas otonomi awal 97,9 menit (Bab 6D) mengalami penurunan baterai akibat suhu ruang 38 °C sehingga saat uji discharge hanya mampu bertahan 12 menit. Penggantian baterai terjadwal mencegah kegagalan saat blackout nyata. Latihan: Mengapa suhu operasi 10 °C lebih tinggi dari spesifikasi nominal mempercepat penurunan umur pakai baterai timbal-asam?</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan dan pembuangan limbah baterai mengikuti ketentuan K3/lingkungan situs.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti uji blackout Bab 6D dan kehilangan data retentive Bab 13C. Sumber: Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat lampu hijau 'UPS Online' tanpa pernah melakukan uji discharge sesungguhnya di bawah beban.</p>
  </details>
  <details>
  <summary><h3>C. Pembersihan debu panel, pemeriksaan torsi berkala, dan inspeksi termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembersihan debu panel, pemeriksaan torsi berkala, dan inspeksi termal pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rutinitas inspeksi tahunan panel kontrol untuk mencegah hot spot dan hubung singkat akibat debu industri.</p>
  <h4>Poin bahasan</h4><p>Penggunaan vakum ESD (bukan udara tiup kompresor) dan kain kering bebas serat. Pemeriksaan ulang torsi terminal beban arus besar (dengan LOTO aktif). Pemindaian kamera termal saat beban puncak sebelum dan sesudah shutdown.</p>
  <h4>Definisi &amp; notasi</h4><p>ESD vacuum; thermographic hot spot; kekencangan terminal (tanda spidol torsi/torque stripe).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemindaian termal saat panel berbeban puncak (sebelum shutdown) untuk memetakan terminal hangat → lakukan LOTO → bersihkan debu dan kencangkan kembali terminal bertanda panas → catat hasil di log pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemindaian termal menemukan salah satu terminal MCB catu 24 V DC bersuhu 68 °C dibanding terminal sebelahnya 36 °C. Setelah LOTO, ditemukan baut kendor dan ujung kabel mulai berubah warna; pengencangan ulang dan pemotongan ujung teroksidasi mengembalikan suhu normal. Latihan: Sebutkan 3 area dalam panel PLC yang paling sering mengalami penumpukan debu dan panas.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyemprotkan cairan pembersih kontak sembarangan ke modul elektronik berdaya atau sensor optik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebersihan pra-start-up Bab 4A dengan korelasi termal Bab 14D. Sumber: IEC 60204-1:2016+AMD1:2021; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan ulang baut terminal hanya 'sekadarnya' tanpa alat torsi atau mengabaikan tanda perubahan warna isolasi kabel.</p>
  </details>
  <details>
  <summary><h3>D. Audit berkala log diagnostik PLC, alarm SCADA, dan ruang disk PC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit berkala log diagnostik PLC, alarm SCADA, dan ruang disk PC pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi tren gangguan dini dari sisi perangkat lunak sebelum berkembang menjadi waktu henti tak terencana.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan bulanan diagnostic buffer PLC (error berulang/low battery). Pengecekan alarm 'bad actors' (alarm paling sering berbunyi) pada HMI/SCADA. Pemantauan ruang disk harddisk server SCADA/historian dan kesehatan SMART drive.</p>
  <h4>Definisi &amp; notasi</h4><p>Alarm bad actor; ruang disk bebas minimum (mis. ≥ 20%); status SMART HDD/SSD; error counter switch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap awal bulan: (1) ekspor dan tinjau diagnostic buffer PLC utama; (2) periksa 5 alarm teratas di HMI yang sering muncul; (3) verifikasi kapasitas bebas disk PC SCADA dan pastikan backup harian/mingguan berhasil berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit log menunjukkan ruang disk PC SCADA sisa 4% akibat akumulasi log tren tak terkelola; pembersihan dan pengaturan rotasi arsip mencegah sistem SCADA membeku di tengah produksi. Latihan: Susun checklist audit perangkat lunak bulanan berisi 5 poin untuk satu stasiun operator.</p>
  <h4>Batas Cakupan</h4><p>Rasionalisasi alarm menyeluruh dan manajemen historian lanjutan berada di cakupan Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan audit buffer Bab 8E dengan pencegahan kegagalan memori Bab 16. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan PC SCADA berjalan berbulan-bulan tanpa pernah memeriksa sisa ruang disk atau keberhasilan jadwal backup otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal pemeliharaan preventif dasar dan batas terhadap RCM penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jadwal pemeliharaan preventif dasar dan batas terhadap RCM penuh pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalender PM ringkas (harian, bulanan, semester, tahunan) khusus panel PLC/SCADA serta mengenali batasnya.</p>
  <h4>Poin bahasan</h4><p>Pembagian tugas sederhana: harian (cek visual lampu/suhu), bulanan (filter udara, log alarm/disk), semester (uji baterai/UPS, backup cek), tahunan (termografi, pembersihan total LOTO, uji torsi, restore drill). Pemisahan jelas dari RCM pabrik penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>PM (Preventive Maintenance); matriks frekuensi (H/B/S/T); batas terhadap RCM (Reliability-Centered Maintenance).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap tugas PM ke: frekuensi, kondisi mesin (jalan/LOTO), alat ukur yang dibutuhkan, kriteria lulus/gagal, dan penanggung jawab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembersihan filter kipas bulanan dikerjakan saat mesin beroperasi (dari luar panel bila desain memungkinkan), sedangkan pengencangan terminal dan pembersihan bagian dalam wajib masuk jendela shutdown tahunan dengan LOTO penuh. Latihan: Kelompokkan 6 tugas (cek LED SF, termografi, uji discharge UPS, vakum dalam panel, restore drill, audit bad actor alarm) ke frekuensi bulanan, semester, atau tahunan.</p>
  <h4>Batas Cakupan</h4><p>Analisis mode kegagalan tingkat pabrik menyeluruh (FMECA/RCM penuh) menjadi milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menyiapkan studi kasus integrasi pada Bab 18. Sumber: Petruzella (2023), Bab 13; IEC 60204-1:2016+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Membuat daftar PM terlalu panjang tanpa membedakan mana yang bisa dilakukan saat produksi jalan dan mana yang wajib shutdown.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Komisioning dan Troubleshooting Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh metode dari Bab 1 hingga Bab 17 dalam lima kasus nyata industri agar pembaca dapat melatih alur diagnosis dari gejala awal hingga penutupan berbasis bukti.</p>
  <details>
  <summary><h3>A. Kasus 1 - Lini konveyor sortir: paket sering salah jalur pada kecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus 1 - Lini konveyor sortir: paket sering salah jalur pada kecepatan tinggi pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan analisis waktu scan, bouncing sensor, dan verifikasi loop I/O pada masalah akurasi sortir.</p>
  <h4>Poin bahasan</h4><p>Gejala awal: saat kecepatan naik dari 0,8 m/s ke 1,2 m/s, 1 dari 15 paket tidak terdorong diverter. Penelusuran: ukur lebar pulsa t_pulse = 37,50 ms (benda 45 mm), cek T_scan_max CPU = 26 ms (melanggar batas Nyquist 18,75 ms!), ditambah pantulan optik pada kotak mengilap.</p>
  <h4>Definisi &amp; notasi</h4><p>t_pulse; T_scan_max; sensor fotolistrik terpolarisasi; optimasi blok kode/interrupt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penyelesaian: (1) rekam trace CPU pada bit sensor dan output diverter; (2) bandingkan T_scan terhadap 0,5 × t_pulse; (3) optimalkan blok non-kritis atau gunakan input interrupt/HSC; (4) ganti sudut/jenis sensor dan verifikasi 200 paket uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memindahkan deteksi paket ke interupsi perangkat keras (HSC) dan merapikan filter menjadi 3 ms, tingkat salah sortir turun dari 6,7% menjadi 0% selama uji ketahanan 2 jam. Latihan: Jika kecepatan dinaikkan lagi ke 1,5 m/s dengan paket 45 mm, hitung lebar pulsa baru dan tentukan apakah T_scan = 12 ms masih memenuhi batas aman 0,25 × t_pulse.</p>
  <h4>Batas Cakupan</h4><p>Kasus berfokus pada sisi kontrol dan sensor; modifikasi mekanis pneumatik diverter mengikuti panduan pabrikan aktuator.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1B, Bab 8B, Bab 9, dan Bab 10B. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung memperbesar tekanan angin silinder diverter sebelum memeriksa apakah PLC memang benar-benar mendeteksi setiap paket yang lewat.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2 - Sistem dosis kimia: analog drift dan pembacaan melompat periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus 2 - Sistem dosis kimia: analog drift dan pembacaan melompat periodik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi gabungan antara drift sensor dan ground loop pada pengendalian laju alir 4–20 mA.</p>
  <h4>Poin bahasan</h4><p>Gejala awal: pembacaan aliran meleset +1,00 bar ekuivalen (+0,16 mA) sepanjang hari dan bergetar ±0,4 mA saat pompa transfer aktif. Isolasi: injeksi kalibrator (mode Simulate) membuktikan kartu PLC akurat; uji kabel menemukan shield ditanahkan di dua ujung dekat kabel motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi 5-titik; ground loop; isolator sinyal galvanik; single-point shield.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1) cek arus mA seri; (2) uji substitusi dengan kalibrator di panel lalu di kotak sambung; (3) lepas ujung shield lapangan; (4) pasang isolator sinyal galvanik dan kalibrasi ulang transmitter; (5) rekam tren kestabilan selama 1 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pelepasan titik ground ganda dan pemasangan isolator galvanik, fluktuasi turun dari ±0,4 mA ke &lt; ±0,02 mA sehingga kontrol dosis kembali stabil. Latihan: Buat urutan tabel pembuktian 3 langkah yang memisahkan cacat modul analog, kabel lapangan, dan sensor itu sendiri.</p>
  <h4>Batas Cakupan</h4><p>Wajib menerapkan prosedur K3 bahan kimia situs saat membuka jalur instrumen pada pipa dosis aktif.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5D, Bab 7C, Bab 11B, dan Bab 11C. Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan keluhan dengan memperbesar filter rata-rata bergerak HMI hingga pembacaan tampak halus padahal akurasi dosis tetap meleset.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3 - Lini pengemasan: komunikasi Modbus RTU dan Ethernet terputus berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus 3 - Lini pengemasan: komunikasi Modbus RTU dan Ethernet terputus berkala pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan analisis terminasi RS-485, waktu polling, dan error counter switch Ethernet dalam satu lini hibrida.</p>
  <h4>Poin bahasan</h4><p>Gejala awal: alarm 'Comm Timeout VFD' muncul bergantian tiap beberapa menit, bersamaan dengan lambatnya respons layar HMI. Penelusuran: resistansi A-B RS-485 terbaca 40 Ω (3 resistor terminasi aktif), plus 1 port switch menampilkan lonjakan CRC error.</p>
  <h4>Definisi &amp; notasi</h4><p>R_term paralel; waktu siklus polling 12 slave (790,00 ms pada 9600 bps); CRC error counter; timeout setting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1) ukur resistansi A-B dalam kondisi mati → lepas resistor tengah hingga terbaca ≈ 60 Ω; (2) verifikasi timeout master &gt; waktu respons terburuk; (3) ganti konektor RJ45 pada port ber-CRC tinggi; (4) pantau 24 jam tanpa error.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah perbaikan terminasi RS-485 (40 Ω → 60 Ω) dan penggantian konektor RJ45 yang kendor, CRC error turun ke nol dan alarm timeout hilang sepenuhnya. Latihan: Jelaskan mengapa memperbaiki RS-485 saja tidak akan menghilangkan lag HMI bila konektor Ethernet switch ke HMI tetap penuh CRC error.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi enkripsi/firewall OT (milik Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 12A, Bab 12B, dan Bab 12C. Sumber: Petruzella (2023), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kinerja CPU PLC kurang cepat dan langsung mengusulkan pembelian CPU baru tanpa memeriksa kualitas lapisan fisik jaringan.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4 - Mesin tekan otomatis: CPU reset acak dan kehilangan data counter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus 4 - Mesin tekan otomatis: CPU reset acak dan kehilangan data counter pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kombinasi brownout 24 V DC dan baterai cadangan lemah sebagai pemicu reset tak terduga.</p>
  <h4>Poin bahasan</h4><p>Gejala awal: mesin tiba-tiba kembali ke posisi standby dan hitungan produksi nol pada jam sibuk pabrik. Isolasi: diagnostic buffer menunjukkan restart power-off berulang dan peringatan baterai; pengukuran beban menemukan V_load = 20,388 V (jatuh 3,612 V pada kabel 1,5 mm² sepanjang 35 m).</p>
  <h4>Definisi &amp; notasi</h4><p>Drop tegangan DC; batas bawah IEC 61131-2 (20,4 V DC); baterai cadangan; pemisahan catu daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1) ekspor diagnostic buffer; (2) ukur tegangan 24 V DC di terminal CPU menggunakan Min/Max saat aktuator puncak aktif; (3) perbesar penampang kabel suplai ke 4,0 mm² dan pisahkan catu kontrol dari solenoid; (4) ganti baterai cadangan dan uji blackout.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peningkatan kabel ke 4,0 mm² menurunkan V_drop ke 1,355 V (5,64%) sehingga V_load naik menjadi 22,645 V DC (jauh di atas 20,4 V DC) dan tidak terjadi reset lagi selama uji beban 72 jam. Latihan: Hitung V_drop dan V_load jika dipilih kabel 2,5 mm² dan nilai apakah marginnya cukup aman.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kabel menggunakan tembaga pada suhu ruang 20 °C; tambahkan margin untuk suhu panel panas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4E, Bab 8E, Bab 13B, dan Bab 13C. Sumber: IEC 61131-2:2017; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengganti unit CPU baru terlebih dahulu padahal akar masalahnya adalah kabel suplai 24 V DC terlalu kecil dan baterai cadangan habis.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5 - Audit pascamodifikasi: menyelamatkan pabrik dari ketidaksesuaian as-built</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus 5 - Audit pascamodifikasi: menyelamatkan pabrik dari ketidaksesuaian as-built pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan compare project, verifikasi backup 3-2-1, dan pembaruan skema As-Built saat mengambil alih lini lama.</p>
  <h4>Poin bahasan</h4><p>Gejala awal: pabrik membeli lini bekas tanpa catatan revisi terbaru; terdapat perbedaan 6 blok kode antara file di lemari arsip dan isi PLC aktif, serta beberapa kabel di panel tanpa nomor ferrule.</p>
  <h4>Definisi &amp; notasi</h4><p>Compare offline/online; upload arsip; hash SHA-256; penandaan ferrule ulang; daftar I/O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1) buat upload backup mentah segera dan catat SHA-256 (jangan download dulu!); (2) lakukan compare terperinci untuk mendokumentasikan fungsi 6 blok berbeda; (3) verifikasi 100% interlock kritis secara fisik; (4) perbarui skema As-Built dan simpan salinan 3-2-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit selama shutdown 2 hari menghasilkan satu paket baseline 'v1.0_AUDIT_BASELINE' lengkap dengan peta I/O terverifikasi, menyelamatkan pabrik dari kehilangan logika modifikasi bertahun-tahun. Latihan: Mengapa langkah pertama saat mengambil alih PLC asing adalah Upload/Read-Only alih-alih langsung merapikan kabel atau download template?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi perubahan terhadap fungsi keselamatan tetap mengacu pada penilaian risiko keselamatan mesin (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8A, Bab 15, dan Bab 16. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menimpa program PLC yang tidak terdokumentasi dengan berkas lama yang ditemukan di email karena mengira isinya sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kesiapan Produksi, Pelaporan Kegagalan, dan Transisi ke Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merumuskan kriteria akhir kesiapan produksi, pelaporan keandalan dasar (MTBF/MTTR), transfer pengetahuan ke tim operasi/pemeliharaan, dan disiplin perbaikan berkelanjutan.</p>
  <details>
  <summary><h3>A. Laporan komisioning akhir dan paket dokumen serah terima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah laporan komisioning akhir dan paket dokumen serah terima pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu paket laporan resmi yang membuktikan sistem PLC/SCADA siap dioperasikan secara aman dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Isi wajib laporan komisioning: ringkasan eksekutif, daftar peserta/saksi, hasil uji FAT/SAT/SIT beserta FPY, status penutupan seluruh punch list Kategori A/B/C, hasil loop check, data baseline, dan manifest SHA-256 backup final.</p>
  <h4>Definisi &amp; notasi</h4><p>Final Commissioning Report; FPY; berita acara FAC/PAC; indeks arsip As-Built.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kelengkapan paket sebelum penandatanganan akhir: setiap klaim lulus harus ditunjang bukti terukur (lembar bertanda tangan, grafik tren, foto, atau log diagnostic buffer bersih).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket serah terima Lini 02 menggabungkan 1 laporan ringkas 12 halaman dan 5 lampiran digital ber-hash SHA-256 (skema As-Built, I/O list, hasil loop check, backup PLC/HMI, parameter VFD). Latihan: Susun daftar periksa 8 bagian wajib untuk indeks paket serah terima komisioning.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup laporan keuangan proyek atau audit hukum pengadaan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh bukti kerja dari Bab 3, Bab 5, Bab 6, Bab 15, dan Bab 16. Sumber: IEC 62381:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan tumpukan file acak tanpa indeks dan tanpa keterangan mana yang merupakan versi final terverifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Indikator keandalan dasar operasi: MTBF, MTTR, dan ketersediaan intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah indikator keandalan dasar operasi: MTBF, MTTR, dan ketersediaan intrinsik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung metrik kinerja dasar dari log kegagalan pasca-komisioning untuk memantau keberhasilan pemeliharaan dan troubleshooting.</p>
  <h4>Poin bahasan</h4><p>Definisi operasional waktu operasi total (T_op), waktu henti korektif (T_down), jumlah kegagalan (n_fail), Mean Time Between Failures (MTBF), Mean Time To Repair (MTTR), dan ketersediaan intrinsik (A).</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = (T_op - T_down) / n_fail; MTTR = T_down / n_fail; A = MTBF / (MTBF + MTTR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data historis satu periode (mis. 6 bulan operasi). Pisahkan waktu henti akibat gangguan kontrol/otomasi dari kekurangan bahan baku. Hitung MTBF, MTTR, dan A untuk mengevaluasi efektivitas SOP troubleshooting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 4.320 jam periode operasi (6 bulan × 30 hari × 24 jam) terjadi 4 kegagalan kontrol dengan total downtime 12,0 jam. Maka MTBF = (4.320 - 12,0) / 4 = 1.077,00 jam, MTTR = 12,0 / 4 = 3,00 jam, dan A = 1.077 / (1.077 + 3) = 0,99722 (99,722%). Latihan: Hitung kembali ketersediaan intrinsik jika pemakaian backup teruji menurunkan total downtime dari 12,0 jam menjadi 4,0 jam.</p>
  <h4>Batas Cakupan</h4><p>Metrik ini hanya mengukur ketersediaan intrinsik dari kegagalan teknis otomasi, bukan OEE pabrik penuh (lihat ranah Manajemen Perawatan/OEE).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dampak restore drill Bab 16D dan SOP Bab 9 ke kinerja pabrik terukur. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan waktu tunggu pengiriman suku cadang dan waktu henti terencana ke dalam MTTR tanpa menandainya secara terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Transfer pengetahuan dan pelatihan operator serta teknisi shift</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah transfer pengetahuan dan pelatihan operator serta teknisi shift pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tim pengguna akhir mampu mengoperasikan sistem, mengenali alarm awal, dan menjalankan pemeriksaan dasar secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Materi pelatihan praktis untuk operator (start/stop aman, respon alarm pertama, larangan bypass) vs teknisi pemeliharaan (navigasi watch table, baca LED diagnostik, lokasi backup/As-Built, prosedur LOTO panel).</p>
  <h4>Definisi &amp; notasi</h4><p>Handover training; lembar kehadiran &amp; evaluasi praktik; SOP ringkas satu halaman (one-point lesson).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan sesi praktik langsung di panel/HMI (bukan hanya presentasi slide). Uji kemampuan teknisi menemukan file As-Built, memeriksa baterai/UPS, dan mengekspor diagnostic buffer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lembar one-point lesson bergambar yang ditempel di bagian dalam pintu lemari ruang kontrol merangkum 5 langkah baca LED dan nomor lokasi folder backup sehingga mempercepat respons shift malam. Latihan: Rancang 4 skenario uji praktik 15 menit bagi teknisi baru sebelum menerima tanggung jawab shift penuh.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi kelistrikan formal atau lisensi K3 berada di luar lingkup transfer pengetahuan mesin ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kesenjangan antara tim proyek dan tim pabrik pada Bab 6E. Sumber: IEC 62381:2024; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pelatihan terburu-buru di hari terakhir serah terima saat seluruh mesin masih dalam perbaikan punch list.</p>
  </details>
  <details>
  <summary><h3>D. Membangun katalog pembelajaran kegagalan dan SOP troubleshooting lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun katalog pembelajaran kegagalan dan SOP troubleshooting lokal pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah setiap kejadian gangguan besar yang telah diatasi menjadi referensi cepat agar masalah serupa tak memakan waktu dua kali.</p>
  <h4>Poin bahasan</h4><p>Format kartu kasus ringkas (gejala → first-out alarm → lokasi domain → pengukuran kunci → perbaikan → pencegahan). Penyimpanan terindeks berdasarkan nomor tag/unit. Tinjauan singkat bulanan tim pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Troubleshooting knowledge base; lessons learned card; tag-indexed log.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap gangguan dengan MTTR &gt; 1 jam atau yang berulang ≥ 2 kali wajib menghasilkan satu kartu kasus satu halaman yang ditinjau bersama seluruh regu shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kasus brownout 24 V DC pada Mesin Tekan (Bab 18D) dicatat sebagai kartu kasus 'TK-04-PSU' sehingga saat lini kembar menunjukkan kedipan CPU serupa 8 bulan kemudian, teknisi langsung mengukur tegangan Min/Max dalam 5 menit. Latihan: Buat kerangka 6 baris kartu kasus lokal untuk satu gangguan yang pernah Anda temui atau pelajari pada Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Pastikan katalog dijaga ringkas dan faktual agar benar-benar dibaca oleh teknisi saat kondisi darurat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis 5-Why Bab 14E ke proses operasional sehari-hari. Sumber: Petruzella (2023), Bab 13; Bolton (2015), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan catatan perbaikan hanya di buku saku pribadi atau grup pesan sementara yang hilang saat staf berpindah tugas.</p>
  </details>
  <details>
  <summary><h3>E. Transisi terstruktur ke buku tetangga dan evolusi otomasi pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah transisi terstruktur ke buku tetangga dan evolusi otomasi pabrik pada sistem kontrol PLC/SCADA industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sebuah perbaikan atau kebutuhan sistem melampaui cakupan komisioning dan harus diteruskan ke bidang terkait.</p>
  <h4>Poin bahasan</h4><p>Rujukan terarah ke Buku 21 (pengembangan ulang layar HMI, alarm rationalization, historian), Buku 22 (modifikasi keselamatan mesin, audit keamanan siber OT IEC 62443), Buku 24 (konektivitas IIoT/MQTT/MES), serta rumpun RCM.</p>
  <h4>Definisi &amp; notasi</h4><p>Eskalasi teknis lintas rumpun; batas kompetensi; peningkatan berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan panduan eskalasi: gangguan fisik/logika/loop/komunikasi dasar → diselesaikan dengan metode buku ini; perubahan fungsi keselamatan/jaringan OT → eskalasi ke spesialis Buku 22; integrasi data ke cloud/ERP → eskalasi ke tim Buku 24.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah lini stabil 3 bulan pasca-SAT, permintaan manajemen untuk memantau tren OEE lintas pabrik secara real-time tidak dikerjakan dengan menumpuk skrip sementara di PLC, melainkan diteruskan ke proyek arsitektur Buku 21/24. Latihan: Kelompokkan 4 kebutuhan pasca-SAT (perbaikan sensor drift, audit zona firewall, desain ulang KPI SCADA, integrasi MQTT ke ERP) ke buku tujuannya.</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan cakupan Blueprint Buku 23 tanpa menyerobot materi buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup yang selaras dengan Batas Cakupan di awal berkas dan Bab 1E. Sumber: IEC 62381:2024; IEC 61131-3:2025; Petruzella (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengembangkan fitur pelaporan bisnis/jaringan luar langsung di dalam PLC produksi kritis tanpa kajian arsitektur dan keamanan siber.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw Hill Education. ISBN 978-1-265-15049-5 (ISBN-10: 1-265-15049-4).</li>
  <li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier. ISBN 978-0-12-802929-9 (eBook ISBN: 978-0-08-100353-4).</li>
  <li>IEC. (2024). <em>IEC 62381:2024 - Automation systems in the process industry - Factory acceptance test (FAT), site acceptance test (SAT), and site integration test (SIT)</em> (ed. ke-3.0, 30 Juli 2024). ISBN 978-2-8322-9418-5.</li>
  <li>IEC. (2016/2021). <em>IEC 60204-1:2016+AMD1:2021 - Safety of machinery - Electrical equipment of machines - Part 1: General requirements</em> (ed. ke-6.1, 15 September 2021).</li>
  <li>IEC. (2025). <em>IEC 61131-3:2025 - Programmable controllers - Part 3: Programming languages</em> (ed. ke-4.0, 22 Mei 2025), serta IEC 61131-2:2017 (persyaratan peralatan dan pengujian).</li>
  <li>Occupational Safety and Health Administration (OSHA). <em>29 CFR 1910.147 - The control of hazardous energy (lockout/tagout)</em>.</li>
</ol>
