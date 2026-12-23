<h1>Jendela Pabrik: HMI, SCADA, Alarm, Tren, dan Historian</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Human machine interface (HMI): prinsip desain layar (high/low fidelity), alarm list, tren/grafik waktu, navigasi; SCADA: arsitektur master–RTU–PLC, akuisisi data, database tag, alarm management (ANSI/ISA-18.2-2016 tingkat pengantar), historian dan pelaporan produksi; perbedaan HMI lapisan mesin versus SCADA level supervisori; pengantar DCS dan kapabilitasnya; recipe dan batch (ANSI/ISA-88.00.01-2010) sekilas. TIDAK membahas desain HMI tingkat mesin dan ergonomi panel (milik Buku 54 (Kontrol Mekatronika dan Robotika)) serta ergonomi industri menyeluruh (milik rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan), tidak membahas analisis data produksi lanjutan/BI (di luar cakupan seri ini), dan tidak membahas PLC dan pemrogramannya (milik Buku 14–18 (Kontrol Mekatronika dan Robotika)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>ANSI/ISA-101.01-2015. <em>Human Machine Interfaces for Process Automation Systems</em> (disetujui 9 Juli 2015, ISBN 978-1-941546-46-8). International Society of Automation (ISA). <a href="https://blog.ansi.org/ansi/ansi-isa-101-01-2015-hmi-for-process-automation/">https://blog.ansi.org/ansi/ansi-isa-101-01-2015-hmi-for-process-automation/</a></li>
  <li>ANSI/ISA-18.2-2016. <em>Management of Alarm Systems for the Process Industries</em> (disetujui 7 Maret 2016, ISBN 978-1-941546-86-4). International Society of Automation (ISA). <a href="https://blog.ansi.org/ansi/ansi-isa-18-2-alarm-systems-process-industries/">https://blog.ansi.org/ansi/ansi-isa-18-2-alarm-systems-process-industries/</a></li>
  <li>Boyer, S. A. (2010). <em>SCADA: Supervisory Control and Data Acquisition</em> (4th ed., ISBN 978-1-936007-09-7). International Society of Automation (ISA). <a href="https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/scada-supervisory-control-and-data-acquisition-4th-edition-p-9781936007097">https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/scada-supervisory-control-and-data-acquisition-4th-edition-p-9781936007097</a></li>
  <li>Hollifield, B., Oliver, D., Nimmo, I., &amp; Habibi, E. (2008). <em>The High Performance HMI Handbook</em> (1st ed., ISBN 978-0-9778969-1-2). Plant Automation Services (PAS). <a href="https://www.abebooks.com/9780977896912/High-Performance-HMI-Handbook-Bill-0977896919/plp">https://www.abebooks.com/9780977896912/High-Performance-HMI-Handbook-Bill-0977896919/plp</a></li>
  <li>ANSI/ISA-88.00.01-2010. <em>Batch Control Part 1: Models and Terminology</em> (ISBN 978-1-936007-75-2). International Society of Automation (ISA). <a href="https://webstore.ansi.org/preview-pages/ISA/preview_ANSI+ISA+88.00.01-2010.pdf">https://webstore.ansi.org/preview-pages/ISA/preview_ANSI+ISA+88.00.01-2010.pdf</a></li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan HMI, SCADA, dan Historian dalam Piramida Otomasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan posisi antarmuka operator, pengawasan terpusat, dan penyimpanan data historis pada hierarki sistem otomasi industri serta batas terhadap PLC dan lapisan bisnis.</p>

  <details>
  <summary><h3>A. Pemisahan Fungsi Lapisan Kontrol, Supervisori, dan Sejarah Data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tugas kendali real-time di PLC/RTU dari pengawasan proses di SCADA serta pencatatan deret waktu di historian.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga lapis fungsional: eksekusi logika (ms), pengawasan operator (detik), dan arsip historis (menit–tahun); implikasi keandalan saat jaringan supervisori terputus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan Level 1 (PLC/RTU): siklus scan t_scan = 5–50 ms; Level 2 (HMI/SCADA): pembaruan layar t_upd = 0,5–2 s; Historian: resolusi simpan Δt = 1 s–1 min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio waktu pembaruan SCADA terhadap scan PLC: R = t_upd / t_scan. Verifikasi aturan fail-safe: bila SCADA berhenti, aktuator tetap aman oleh interlock Level 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLC memiliki t_scan = 10 ms dan SCADA t_upd = 1.000 ms, sehingga R = 100 siklus PLC per pembaruan layar. Latihan: tentukan nilai R jika t_scan = 25 ms dan t_upd = 500 ms, lalu jelaskan mengapa E-Stop tidak boleh bergantung pada layar SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan batas arsitektur antar-lapis; tidak membahas pemrograman ladder/ST PLC (milik Buku 14–18) maupun analitik BI enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka seluruh bab Buku 21 dan menjadi acuan arsitektur bagi Bab 2 (HMI vs SCADA) serta Bab 7 (arsitektur master–RTU–PLC). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan interlock pengaman motor atau katup tekanan langsung pada skrip layar SCADA alih-alih di logika PLC atau relai keselamatan.</p>

  </details>

  <details>
  <summary><h3>B. Aliran Data Proses dari Sensor Lapangan ke Layar Operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri jalur satu nilai pengukuran mulai dari transduser, I/O PLC, driver komunikasi, tag database, hingga elemen tampilan HMI/SCADA.</p>

  <h4>Poin bahasan</h4>
  <p>Rantai konversi: sinyal analog 4–20 mA → register mentah ADC → scaling engineering unit → polling/publish SCADA → objek grafik layar dan arsip historian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>k = (EU_max − EU_min) / (RAW_max − RAW_min); EU = EU_min + k · (RAW − RAW_min); total latensi T_tot = T_io + T_scan + T_net + T_ui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan rentang sensor ke rentang ADC; 2) catat latensi tiap simpul; 3) jumlahkan T_tot; 4) bandingkan dengan batas respons operator (≤ 2 s untuk alarm kritis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor tekanan 0–10 bar (4–20 mA, RAW 0–27648) membaca RAW = 13824 → EU = 5,0 bar; dengan T_io = 15 ms, T_scan = 20 ms, T_net = 180 ms, T_ui = 350 ms diperoleh T_tot = 565 ms. Latihan: hitung EU saat RAW = 20736 dan cek apakah T_tot melampaui 2 s bila T_net naik menjadi 1.600 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rancangan perangkat keras pemrosesan sinyal ADC atau kalibrasi transduser secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A; menjadi landasan bagi Bab 8 (akuisisi data dan polling) serta Bab 9 (database tag). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka yang tampil di HMI adalah nilai seketika tanpa memperhitungkan jeda polling jaringan dan filter perataan layar.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi Proses Kontinu, Diskrit, dan Batch pada Pengawasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi perbedaan kebutuhan tampilan, alarm, dan pelaporan untuk proses kontinu, manufaktur diskrit, dan produksi batch.</p>

  <h4>Poin bahasan</h4>
  <p>Proses kontinu (pipa, reaktor aliran tetap), diskrit (unit mesin, konveyor), dan batch (tangki campuran bertahap); metrik utama tiap jenis proses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu: laju alir Q (m³/h), suhu T (°C); Diskrit: waktu siklus t_cyc (s/unit), hitungan N (unit); Batch: durasi fase t_ph (min), identitas batch ID.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tiga parameter pengawasan untuk memilih tampilan utama: tren panjang (kontinu), status/counter cepat (diskrit), atau pelacak fase &amp; resep (batch).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lini pengisian botol (diskrit) membutuhkan t_cyc = 0,8 s/botol dan totalizer shift 36.000 botol, sedangkan boiler (kontinu) memantau T_uap = 185 °C pada tren 4 jam. Latihan: kelompokkan pasteurisasi tangki 500 L dan lini perakitan baut ke jenis proses yang sesuai beserta 2 KPI utamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan resep batch rinci ditunda ke Bab 21; subbab ini hanya membedakan karakteristik pengawasan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A; mengarahkan pilihan tampilan pada Bab 3–6 dan Bab 21. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tata letak tabel counter diskrit untuk memantau proses kontinu yang membutuhkan konteks tren deviasi.</p>

  </details>

  <details>
  <summary><h3>D. Siklus Hidup HMI Berdasarkan Kerangka ANSI/ISA-101.01-2015</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tahapan siklus hidup perancangan, implementasi, operasi, dan pemeliharaan HMI yang terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>Dokumen standar filsafat HMI (HMI Philosophy), panduan gaya (Style Guide), toolkit desain, implementasi, pengujian FAT/SAT, serta audit dan perubahan (MOC).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahapan utama: Standar (S) → Desain (D) → Implementasi (I) → Operasi (O) → Perawatan/MOC (M), berjalan di atas fondasi penilaian pengguna berkelanjutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun HMI Philosophy sebelum menggambar layar; 2) turunkan Style Guide warna/simbol; 3) bangun pustaka faceplate; 4) lakukan uji penerimaan; 5) terapkan audit berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik menetapkan 1 dokumen Philosophy + 1 Style Guide sebelum merancang 45 layar area utilitas sehingga waktu tinjauan desain turun 30% dibanding menggambar ad-hoc. Latihan: urutkan 5 aktivitas (membuat faceplate pompa, audit layar pasca-insiden, menulis palet warna, FAT operator, pembaruan MOC) ke tahap siklus hidup ISA-101.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada gambaran siklus hidup proses otomasi; detail ergonomi fisik konsol dan pencahayaan ruang kendali dibahas terpisah di Buku 54 dan rumpun K3.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A; menjadi kerangka mutu bagi Bab 3 (prinsip desain layar) dan Bab 22 (komisioning &amp; audit). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar tampilan HMI per proyek tanpa Style Guide sehingga simbol dan warna berubah-ubah antar area.</p>

  </details>

  <details>
  <summary><h3>E. Peran Operator, Teknisi, dan Supervisor dalam Sistem Pengawasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan perbedaan hak akses, kebutuhan informasi, dan beban keputusan antara operator, teknisi pemeliharaan, dan supervisor.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip hak akses berbasis peran (RBAC): hak lihat, ubah setpoint, kendali manual, bypass/override, serta ubah konfigurasi alarm dan pengguna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks akses M(r, a) ∈ {0, 1} untuk peran r ∈ {Operator, Teknisi, Supervisor, Engineer} dan aksi a ∈ {Lihat, Ack Alarm, Ubah SP, Manual, Shelve, Ubah Batas}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan daftar tugas per peran; 2) terapkan hak minimum (least privilege); 3) catat setiap aksi ubah SP/manual pada jejak audit (audit trail) berstempel waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator dapat menekan Ack Alarm dan mengubah SP dalam batas 40–80 °C, tetapi hanya Engineer yang berhak mengubah batas alarm HH dari 85 °C ke 90 °C lewat prosedur MOC. Latihan: lengkapi matriks M(r, a) untuk 4 peran pada pompa umpan bertekanan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur autentikasi kriptografis jaringan korporat atau kepatuhan TI tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1D; terhubung langsung ke Bab 11 (keamanan akses dasar SCADA) dan Bab 15 (penanganan alarm operator). Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu akun bersama (shared login) dengan hak penuh administrator untuk seluruh operator di ruang kendali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan HMI Lapisan Mesin dan SCADA Level Supervisori</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengontraskan antarmuka panel lokal dengan sistem pengawasan terpusat multi-stasiun agar pemilihan arsitektur tepat guna.</p>

  <details>
  <summary><h3>A. Karakteristik Teknis HMI Panel Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan fungsi, arsitektur perangkat keras, dan keunggulan operasional HMI panel lokal yang terpasang di dekat mesin.</p>

  <h4>Poin bahasan</h4>
  <p>Terminal panel sentuh tertanam (embedded), komunikasi langsung 1:1 atau 1:N kecil dengan PLC mesin, boot cepat, tanpa ketergantungan server pusat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas tipikal: 100–2.000 tag lokal, penyimpanan tren lokal 1–7 hari (memori flash), layar 7–15 inci, rating proteksi depan panel IP65.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kecocokan HMI panel lokal melalui 4 kriteria: jumlah tag, kebutuhan jarak pandang dekat, toleransi putus jaringan pabrik, dan kebutuhan riwayat jangka panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin kemas tunggal dengan 380 tag dan 2 operator lapangan cukup memakai panel 10 inci IP65 yang terhubung langsung ke PLC lokal via Ethernet industri. Latihan: nilai apakah unit pendingin lokal terpisah dengan 220 tag memerlukan server SCADA penuh atau cukup HMI panel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ergonomi fisik tinggi panel atau desain tombol keras darurat (milik Buku 54 dan rumpun K3).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A; dibandingkan langsung dengan SCADA pada Bab 2B. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk ribuan tag seluruh pabrik ke dalam satu panel HMI kecil sehingga navigasi lambat dan memori log cepat penuh.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik Teknis SCADA Level Supervisori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapabilitas server SCADA dalam mengagregasi banyak PLC/RTU lintas area, manajemen alarm terpusat, dan integrasi historian.</p>

  <h4>Poin bahasan</h4>
  <p>Arsitektur klien-server, dukungan multi-driver protokol, redundansi server, manajemen pengguna terpusat, alarm terdistribusi, dan koneksi ke basis data historis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala tipikal: 5.000–250.000+ tag, banyak stasiun klien (3–50+), retensi arsip tahunan (melalui historian), ketersediaan target ≥ 99,9% dengan server ganda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu henti tahunan maksimum dari target ketersediaan A: D_max = (1 − A) · 8.760 jam/tahun. Gunakan sebagai dasar pemilihan server tunggal vs redundan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan target A = 0,999 (99,9%), D_max = 0,001 · 8.760 = 8,76 jam/tahun. Latihan: hitung D_max untuk target A = 0,9999 dan jelaskan komponen mana yang perlu digandakan agar target tercapai.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan kapabilitas; detail topologi jaringan master–RTU–PLC dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2A; berlanjut ke Bab 2C (matriks pemilihan) dan Bab 7 (arsitektur SCADA). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap perangkat lunak grafis berlayar besar sebagai SCADA padahal tidak memiliki buffering, alarm terstruktur, maupun manajemen pengguna.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Keputusan Pemilihan HMI, SCADA, atau Hibrida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan keputusan objektif untuk memilih HMI tunggal, SCADA penuh, atau kombinasi keduanya pada lini produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter keputusan: jumlah perangkat kontrol, sebaran geografis, kebutuhan retensi data, jumlah operator bersamaan, dan anggaran pemeliharaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor tertimbang S = Σ w_i · s_i dengan Σ w_i = 1, s_i ∈ [1..5] (1 = cukup HMI, 5 = wajib SCADA); ambang hibrida 2,5 ≤ S ≤ 3,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri bobot tiap kriteria (total 1,00); 2) nilai tiap kriteria berdasarkan fakta pabrik; 3) hitung S; 4) tetapkan arsitektur dan strategi sinkronisasi tag bila hibrida.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik dengan 6 PLC (skor 4, bobot 0,25), 3 area berjauhan (4; 0,25), retensi 3 tahun (5; 0,20), dan 4 operator (4; 0,30) menghasilkan S = 4,20 → wajib SCADA. Latihan: hitung S jika hanya ada 1 PLC, 1 ruangan, retensi 3 hari, dan 1 operator (skor 1, 1, 1, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evaluasi finansial ROI proyek secara terperinci maupun analisis pengadaan vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2A–2B; dipakai sebagai acuan arsitektur saat memasuki Bab 19 (pengantar DCS). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih SCADA mahal untuk satu mesin terisolasi tanpa alasan kebutuhan data historis atau integrasi lintas stasiun.</p>

  </details>

  <details>
  <summary><h3>D. Risiko Konflik Perintah Antara HMI Lokal dan Ruang Kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya perintah ganda dari operator lokal dan operator SCADA serta menetapkan mekanisme kepemilikan kendali (Local/Remote).</p>

  <h4>Poin bahasan</h4>
  <p>Selektor mode Local/Remote/Auto, penguncian perintah (command ownership), prioritas pemutus lokal saat perawatan, dan umpan balik status aktif pada kedua layar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status aktif tunggal: L_aktif ⊕ R_aktif = 1 pada mode manual; perubahan SP dari sumber tidak aktif ditolak dan menghasilkan pesan peringatan audit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan logika kepemilikan eksklusif di PLC; 2) tampilkan indikator pemilik kendali jelas di kedua layar; 3) log setiap perpindahan mode beserta waktu dan akun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi menggeser selektor pompa ke Local untuk uji putaran; SCADA tetap menampilkan status pompa tetapi mengunci tombol Start/Stop dengan label 'Dikunci Mode Lokal'. Latihan: rancang tabel kebenaran izin Start/Stop saat mode Local, Remote, dan Auto aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan antarmuka dan koordinasi status; detail rangkaian kabel selektor fisik merujuk Buku 14–18.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1E dan 2C; berkaitan dengan Bab 15 (respons alarm) dan Bab 22 (pengujian FAT/SAT). Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan HMI lokal dan layar SCADA sama-sama mengirim perintah Start/Stop tanpa penguncian mode aktif.</p>

  </details>

  <details>
  <summary><h3>E. Sinkronisasi Basis Data Tag dan Alarm pada Sistem Hibrida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang penamaan tag tunggal dan perilaku pengakuan alarm (acknowledgment) agar HMI lokal serta SCADA selalu konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep single source of truth di PLC, propagasi status alarm (Active/Acked/Cleared), dan pencegahan ketidaksesuaian satuan atau label antar layar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju sinkronisasi Δt_sync ≤ 2 · t_poll; aturan konsistensi status S_hmi(tag) = S_scada(tag) dalam jendela Δt_sync.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci master daftar tag pada satu tabel rekayasa; 2) gunakan pengakuan alarm terikat PLC (PLC-based ack) bila dua layar harus sinkron; 3) uji kesamaan nilai pada 10 tag acak saat komisioning.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alarm level tinggi tangki diakui di HMI lokal; bit ACK di PLC menyala sehingga indikator berkedip di SCADA berhenti dalam 1,2 s (t_poll = 0,8 s, Δt_sync ≤ 1,6 s). Latihan: diagnosis penyebab selisih nilai suhu 2,5 °C antara panel lokal dan layar ruang kendali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas replikasi basis data enterprise lintas pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2D; menjadi jembatan ke Bab 9 (database tag SCADA). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat skala engineering unit berbeda antara panel lokal (bar) dan SCADA (psi) tanpa penanda satuan yang tegas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Prinsip Desain Layar HMI High-Performance</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah prinsip visual HMI berkinerja tinggi dibandingkan layar grafis dekoratif agar operator mengenali penyimpangan dalam hitungan detik.</p>

  <details>
  <summary><h3>A. Perbandingan Layar Low-Fidelity (High-Performance) dan High-Fidelity (P&amp;ID Berwarna)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan filosofi layar informasi tenang berbasis grayscale terhadap layar bergambar animasi 3D yang padat warna.</p>

  <h4>Poin bahasan</h4>
  <p>High-Performance HMI (berfokus pada kesadaran situasi/situational awareness, latar abu-abu netral, warna khusus kondisi abnormal) vs layar bergambar realistik/3D.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontras latar netral (mis. abu-abu terang/sedang); penggunaan warna alarm mencolok dibatasi hanya untuk kondisi abnormal (&lt; 5% luas layar saat operasi normal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit satu layar eksisting: 1) tandai elemen dekoratif yang tidak memberi informasi operasional; 2) ubah status normal menjadi warna redup/abu-abu; 3) ganti angka mentah tanpa konteks dengan indikator rentang normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Layar reaktor lama memakai latar hitam, pipa hijau terang, dan motor berkedip 3D; setelah diubah ke latar abu-abu netral (#D9D9D9) dan warna alarm terstandar, operator menemukan anomali suhu 40% lebih cepat pada uji simulasi. Latihan: sebutkan 3 elemen visual dekoratif yang harus dihapus dari tampilan pompa sentrifugal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ergonomi pencahayaan fisik ruangan atau sudut pandang layar operator (milik Buku 54 dan rumpun K3).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1D; menjadi dasar bagi Bab 3B–3E dan Bab 4 (navigasi layar). Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tampilan 3D realistis dengan animasi cairan bergerak lebih modern dan mudah dibaca operator saat kondisi darurat.</p>

  </details>

  <details>
  <summary><h3>B. Kesadaran Situasi dan Beban Kognitif Operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tiga tingkat kesadaran situasi (persepsi, pemahaman, proyeksi) dalam penyusunan informasi di layar HMI.</p>

  <h4>Poin bahasan</h4>
  <p>Model Endsley tiga tingkat dalam ruang kendali: Level 1 (melihat status), Level 2 (memahami arti penyimpangan), Level 3 (memprediksi arah proses ke depan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio informasi relevan terhadap total piksel elemen (signal-to-noise ratio visual); batas kepadatan informasi agar operator mampu memindai layar dalam 3–5 detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sajikan nilai saat ini beserta setpoint dan rentang operasi normal (Level 1–2); 2) tambahkan indikator tren mini 1–2 jam untuk arah gerak proses (Level 3); 3) buang metadata teknis yang tidak diperlukan operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menampilkan 'Tekanan: 6,8 bar' saja hanya memenuhi Level 1; menambahkan pita hijau 'Normal 5,5–7,5 bar' dan tren mini yang menanjak cepat memenuhi Level 2 dan 3. Latihan: ubah tampilan angka 'Level Tangki: 82%' agar mendukung ketiga tingkat kesadaran situasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi kognitif klinis atau pengujian laboratorium mata (eye-tracking).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3A; berlanjut ke Bab 3C (indikator analog) dan Bab 5 (tren/grafik waktu). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Memenuhi layar dengan angka digital murni tanpa batas normal maupun petunjuk apakah nilai sedang naik atau turun.</p>

  </details>

  <details>
  <summary><h3>C. Penggunaan Indikator Analog, Pita Normal, dan Simbol Keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang elemen grafik indikator analog (moving analog indicator) yang memudahkan pembacaan penyimpangan secara sekilas.</p>

  <h4>Poin bahasan</h4>
  <p>Indikator batang linier dengan garis setpoint (SP), pita rentang normal, zona peringatan/alarm (L/H/LL/HH), serta indikator arah laju perubahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala posisi normalisasi: p = (PV − Y_min) / (Y_max − Y_min) × 100%; batas tampil Y_min dan Y_max ditetapkan dengan margin 10–15% di luar batas alarm terluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan skala Y_min–Y_max; 2) gambar pita normal di area tengah skala bila memungkinkan; 3) beri penanda bentuk + warna berbeda bagi alarm LL/L/H/HH (aksesibilitas buta warna).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk suhu tangki dengan alarm L = 55 °C, H = 85 °C, normal 65–75 °C, tetapkan skala Y_min = 40 °C dan Y_max = 100 °C sehingga posisi normal berada di p = 41,7%–58,3%. Latihan: hitung rentang p normal jika skala 0–12 bar, alarm L = 4 bar, H = 10 bar, normal 6–8 bar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkodean grafis SVG atau skrip animasi proprietary vendor tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3B; melengkapi perancangan faceplate pada Bab 4D. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perubahan warna semata untuk membedakan status alarm tanpa pembeda bentuk atau label teks (mengabaikan operator buta warna).</p>

  </details>

  <details>
  <summary><h3>D. Disiplin Palet Warna, Tipografi, dan Pencegahan Kelelahan Visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan warna konsisten, ukuran huruf terbaca pada jarak operasi, dan larangan animasi berkedip berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>Palet netral untuk operasi stabil; warna alarm (merah = Kritis/P1, kuning/oranye = Tinggi/P2, sian/biru muda = Sedang/P3); kontras luminansi teks terhadap latar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran huruf minimal layar konsol (jarak ± 0,7 m): 10–12 pt untuk teks sekunder, 14–16 pt untuk nilai PV utama; kontras teks-latar ≥ 4,5:1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci kode warna RGB/hex dalam Style Guide; 2) batasi warna merah hanya untuk alarm prioritas tertinggi atau kondisi berhenti bahaya; 3) gunakan kedipan hanya pada alarm baru belum diakui (unacknowledged).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai warna merah untuk status 'Katup Tertutup' saat operasi normal memicu kepekaan palsu; ganti dengan abu-abu gelap/putih agar merah murni menandai alarm kritis. Latihan: tinjau daftar 5 warna (merah, hijau neon, biru tua, abu-abu, kuning) dan tetapkan fungsi bakunya di Style Guide.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi monitor HDR atau desain pencahayaan ruang kendali (milik rumpun K3).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3A; selaras dengan ketentuan visual alarm di ANSI/ISA-18.2-2016 (Bab 14–15). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan teks hijau terang di atas latar hitam atau warna merah sekaligus untuk status 'Motor Berjalan' dan 'Alarm Kritis'.</p>

  </details>

  <details>
  <summary><h3>E. Konsistensi Gaya, Simbol Peralatan, dan Penyusunan Tata Letak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengembangkan tata letak layar yang teratur mengikuti arah aliran proses (kiri ke kanan) dan konvensi simbol standar.</p>

  <h4>Poin bahasan</h4>
  <p>Orientasi aliran utama kiri-ke-kanan, pengelompokan fungsi berdasarkan zona layar (header alarm, kanvas proses, navigasi bawah/samping), dan pustaka simbol tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi alokasi area layar tipikal: header status/alarm 8–12%, area konten utama 75–82%, bilah navigasi/footer 6–10%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan grid pembagian layar tetap; 2) seragamkan orientasi pompa, katup, dan tangki dengan P&amp;ID referensi; 3) kunci pustaka template simbol sehingga perubahan satu sumber memperbarui seluruh layar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada monitor 1920 × 1080 px, area header setinggi 108 px (10%), konten proses 886 px (82%), dan footer navigasi 86 px (8%). Latihan: hitung pembagian piksel tinggi layar untuk monitor 1600 × 900 px menggunakan proporsi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan P&amp;ID teknik proses atau standar ISO gambar mekanikal.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3D; menjadi fondasi penyusunan hierarki layar di Bab 4. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar pipa saling bersilangan tajam tanpa alur jelas sehingga menyulitkan pelacakan hulu-hilir saat gangguan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Hierarki Navigasi, Tata Letak Layar, dan Faceplate</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan struktur navigasi empat tingkat ANSI/ISA-101 sehingga operator dapat berpindah dari gambaran menyeluruh ke detail peralatan dalam sedikit klik.</p>

  <details>
  <summary><h3>A. Model Hierarki Layar Empat Tingkat (Level 1 hingga Level 4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur tampilan dari ikhtisar seluruh unit (Level 1) hingga layar diagnostik dan penalaan rinci (Level 4).</p>

  <h4>Poin bahasan</h4>
  <p>Level 1: Ikhtisar proses (Overview); Level 2: Pengendalian unit/area (Process Control); Level 3: Detail peralatan/sistem (Unit Detail); Level 4: Diagnostik/dukungan (Support/Diagnostic).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah klik perpindahan dari Level 1 ke layar kontrol utama ≤ 2 klik; kedalaman pohon navigasi ≤ 4 tingkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan area pabrik ke satu layar Level 1; 2) buat 1 layar Level 2 untuk tiap konsol tanggung jawab operator; 3) pecah sub-unit rumit ke Level 3; 4) sisihkan diagnostik I/O &amp; interlock ke Level 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik pengolahan air memiliki 1 layar Level 1 (seluruh instalasi), 4 layar Level 2 (Koagulasi, Filtrasi, Disinfeksi, Distribusi), 12 layar Level 3, dan 24 pop-up Level 4. Latihan: klasifikasikan 4 layar (ringkasan tren KPI seluruh pabrik, panel detail katup kontrol, matriks interlock motor, peta proses unit boiler) ke Level 1–4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur menu aplikasi seluler atau web dashboard bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3E; menjadi acuan peletakan alarm list (Bab 6) dan navigasi cepat (Bab 4B). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan seluruh unit pabrik ke dalam satu layar P&amp;ID padat tanpa pemisahan tingkat ikhtisar dan detail.</p>

  </details>

  <details>
  <summary><h3>B. Desain Menu Navigasi, Breadcrumb, dan Indikasi Lokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun mekanisme navigasi konsisten agar operator selalu mengetahui posisi layar aktif dan dapat kembali ke halaman induk secara instan.</p>

  <h4>Poin bahasan</h4>
  <p>Menu tetap (persistent navigation bar), tombol kembali (Back), penunjuk lokasi (breadcrumb), tombol pintas alarm aktif, serta indikator warna alarm pada tab area.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target akses layar kritis (Ringkasan Alarm, Ikhtisar Level 1, Shutdown Status) = 1 klik dari halaman mana pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tempatkan bilah navigasi di posisi identik pada semua layar; 2) tampilkan indikator jumlah alarm aktif per area di tombol menu; 3) sorot tombol halaman yang sedang dibuka secara visual jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator di layar 'Pompa P-203' (Level 3) melihat tombol tab 'Utilitas' berkedip kuning (2 alarm P2); dengan 1 klik ke tab tersebut, operator langsung masuk ke area gangguan. Latihan: rancang daftar tombol menu persisten maksimum 8 item untuk pabrik 3 area utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain tombol perangkat keras pada bezel monitor panel.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4A; terhubung ke manajemen jendela pop-up pada Bab 4C. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan navigasi di balik menu bertingkat 4 klik sehingga memperlambat respons operator saat terjadi alarm beruntun.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan Jendela Pop-Up, Modal, dan Layar Multi-Monitor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan pemunculan jendela bantu (pop-up) dan pemanfaatan beberapa monitor agar informasi penting tidak tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Pop-up non-modal (dapat digeser, tidak memblokir tombol darurat/header alarm), batas jumlah pop-up terbuka bersamaan, dan pemetaan monitor kiri-tengah-kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas tipikal pop-up aktif simultan ≤ 3 jendela; area header alarm (8–12% atas) tidak pernah boleh tertutup pop-up.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan zona muncul tetap bagi pop-up agar tidak menutupi titik ukur terkait; 2) sediakan tombol tutup besar yang mudah disentuh; 3) atur susunan 2–4 monitor berdasarkan tingkat (mis. Level 1 di atas/tengah, Level 2 di samping).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat operator mengklik katup kontrol TV-101, faceplate muncul di tepi kanan layar tanpa menutupi tren suhu T-101 di sisi kiri. Latihan: susun pembagian fungsi untuk stasiun kerja 3 monitor (Kiri, Tengah, Kanan) menggunakan model Level 1–4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi kartu grafis fisik atau kabel display workstation.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4B; menjadi landasan perancangan faceplate di Bab 4D. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pop-up modal layar penuh yang mengunci akses operator ke tombol Acknowledge Alarm atau layar area lain.</p>

  </details>

  <details>
  <summary><h3>D. Standarisasi Faceplate Kontroler PID, Motor, dan Katup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang faceplate seragam bagi objek proses utama agar operator mampu mengenali dan mengoperasikan perangkat tanpa menghafal tata letak berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Elemen faceplate PID (PV, SP, OUT%, mode Auto/Man/Cas, batas output), faceplate motor (Start/Stop, Run/Fault/Ready, Local/Remote, jam jalan), dan katup (Open/Close, feedback posisi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfirmasi 2 langkah untuk perintah berisiko tinggi (mis. Start pompa utama, ubah mode ke Manual): klik aksi → klik Execute/Confirm; batas timeout dialog konfirmasi 10–15 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan satu template faceplate untuk seluruh objek sejenis (berbasis tag parameter/UDT); 2) bedakan tombol perintah yang tersedia vs terkunci; 3) cantumkan alasan penguncian interlock secara ringkas di faceplate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 18 pompa sentrifugal memakai faceplate 'FP_Pump_DOL' dengan parameter tag '@PumpID'; jika izin interlock 'Level_Low' aktif, tombol Start abu-abu dan baris alasan berbunyi 'Blocked: Tangki Kosong'. Latihan: sebutkan 6 elemen wajib pada faceplate katup kontrol analog (control valve).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma internal penalaan parameter PID (milik rumpun Teori Sistem Kendali).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3C dan 4C; terhubung ke konsep struktur data tag di Bab 9. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat tata letak faceplate yang berubah-ubah antar halaman sehingga operator keliru menekan tombol Manual ketika bermaksud mengubah SP.</p>

  </details>

  <details>
  <summary><h3>E. Akses Informasi Kontekstual, Interlock, dan Dokumen SOP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan objek proses langsung ke ringkasan kondisi interlock, status bypass, dan tautan prosedur operasi standar (SOP).</p>

  <h4>Poin bahasan</h4>
  <p>Tab diagnostik pada faceplate untuk status permisif (permissive) dan interlock (trip), penanda perangkat yang sedang dibypass/dipaksa (forced), serta catatan shift operator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penanda bypass visual standar (mis. kotak huruf 'B' atau ikon gembok terbuka warna kontras) aktif selama status bypass = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan kondisi permisif (sebelum Start) dari trip (saat berjalan); 2) tandai penyebab trip pertama (first-out); 3) tampilkan indikator bypass jelas di Level 2 agar tidak terlupakan saat pergantian shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika kompresor berhenti mendadak karena tekanan minyak rendah dan suhu tinggi terjadi 200 ms kemudian, tab Interlock menandai 'Tekanan Minyak Rendah' sebagai First-Out Trip. Latihan: bedakan tampilan status 'Permisif Belum Terpenuhi' dengan 'Trip Aktif' untuk sebuah motor konveyor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan dokumen prosedur K3 pabrik secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4D; terhubung ke diagnosis alarm dan pelaporan shift di Bab 15–17. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan alasan mengapa tombol Start terkunci sehingga operator harus menelepon teknisi PLC hanya untuk mengecek satu sakelar batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Tren, Grafik Waktu, dan Visualisasi Perilaku Dinamis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan grafik tren waktu nyata dan historis agar laju perubahan, osilasi, serta keterkaitan antar-variabel terbaca akurat.</p>

  <details>
  <summary><h3>A. Tren Waktu Nyata versus Tren Historis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fungsi operasional tren waktu nyata (memori cepat jangka pendek) dan tren historis (arsip jangka panjang historian).</p>

  <h4>Poin bahasan</h4>
  <p>Tren real-time (jendela 5 menit–4 jam, laju segar cepat) untuk kontrol harian; tren historis (jam–bulan) untuk analisis tren aus, kualitas, dan investigasi insiden.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi memori real-time: N_sampel = T_window / Δt_sample. Contoh: T_window = 3.600 s, Δt = 1 s → 3.600 titik per pena.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan tren real-time untuk menyetel SP atau memeriksa kestabilan loop; 2) alihkan ke tren historis saat meninjau pergeseran antar-shift; 3) tampilkan tombol ganti rentang waktu cepat (15 m, 1 j, 8 j, 24 j).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu layar menampilkan 4 pena tren real-time dengan jendela 1 jam dan Δt = 1 s → total 14.400 titik aktif di RAM klien. Latihan: hitung total titik aktif bila ada 6 pena selama 2 jam dengan Δt = 0,5 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode penyimpanan kompresi data di server historian (dibahas rinci di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3B; menjadi pengantar bagi Bab 5B–5E dan Bab 16 (historian). Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka rentang historis 3 bulan dengan resolusi 1 detik pada klien HMI sehingga membebani jaringan dan membekukan layar.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan Skala Sumbu Y, Rentang Otomatis, dan Pencegahan Distorsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas sumbu vertikal yang jujur sehingga fluktuasi normal tidak tampak seperti gangguan besar dan sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Skala tetap berbasis rentang operasi/instrumentasi vs auto-scaling yang dapat membesar-besarkan noise kecil menjadi gelombang dramatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang tampil rekomendasi: ΔY = Y_max − Y_min mencakup rentang normal + margin ≥ 15% hingga batas alarm L/H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan skala tetap sebagai tampilan bawaan untuk variabel proses utama; 2) batasi penggunaan auto-scale hanya saat zoom diagnostik; 3) tampilkan label satuan dan garis batas alarm horizontal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu ruang server berfluktuasi 22,1–22,4 °C; dengan auto-scale grafik tampak bergelombang liar sepanjang layar, padahal pada skala tetap 15–35 °C garis terlihat datar stabil. Latihan: tentukan skala Y tetap yang tepat untuk tekanan uap normal 6,0–7,0 bar dengan alarm L = 5,0 bar dan H = 8,0 bar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis statistik kontrol proses (SPC) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A; berlanjut ke tren multi-pena di Bab 5C. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan label batas skala Y saat mengaktifkan auto-scale sehingga operator salah menafsirkan noise sebagai lonjakan bahaya.</p>

  </details>

  <details>
  <summary><h3>C. Tren Multi-Pena, Korelasi Variabel, dan Batas Keterbacaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan variabel yang saling terkait (PV, SP, OUT) dalam satu grafik tanpa menimbulkan kekacauan visual.</p>

  <h4>Poin bahasan</h4>
  <p>Batas jumlah pena ideal per grafik (3–6 pena), pembeda warna dan gaya garis (utuh, putus-putus, titik), serta sumbu Y sekunder untuk satuan berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi klasik loop kendali: 3 pena (PV = garis utuh tebal, SP = garis putus-putus bertingkat, OUT% = garis tipis warna netral).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasangkan variabel sebab-akibat dalam satu jendela; 2) pisahkan pena bersatuan berbeda ke sumbu independen atau panel bertumpuk (stacked trends); 3) sediakan kotak centang sembunyikan/tampilkan pena.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mendiagnosis osilasi katup uap, tampilkan PV (suhu 0–150 °C), SP (0–150 °C), dan OUT% (bukaan katup 0–100%) dalam panel bertumpuk agar fasa keterlambatan terlihat jelas. Latihan: pilih 4 variabel terkait yang layak digabung saat memantau pompa umpan boiler.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis korelasi multivariat lanjutan atau perangkat lunak BI.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5B; mendukung analisis gangguan di Bab 17. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 12 pena warna mirip pada satu sumbu vertikal tunggal sehingga tidak ada satu pun garis yang dapat dibedakan.</p>

  </details>

  <details>
  <summary><h3>D. Indikator Tren Tertanam (Sparkline) pada Layar Ikhtisar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan grafik tren mini tanpa sumbu padat langsung di samping nilai PV untuk memperlihatkan arah pergerakan proses.</p>

  <h4>Poin bahasan</h4>
  <p>Sparkline 15–120 menit pada layar Level 1/Level 2, penanda garis SP tipis, serta aturan kesederhanaan (tanpa grid tebal atau legenda besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi tipikal: lebar 80–160 px, tinggi 24–40 px; menampilkan riwayat T_spark = 30–60 menit terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih hanya variabel kritis untuk diberi sparkline; 2) sembunyikan label angka perantara; 3) arahkan klik pada sparkline agar langsung membuka tren penuh (Level 3/4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di samping angka 'Tekanan Header: 6,2 bar', sparkline 1 jam menunjukkan garis menurun stabil dari 6,9 bar sehingga operator segera mengecek kompresor sebelum alarm L = 5,5 bar berbunyi. Latihan: sebutkan 3 keuntungan sparkline dibanding hanya menambah panah naik/turun statis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan widget grafik web modern di luar fungsi HMI standar.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3B dan 5A; dipakai ulang pada ringkasan shift di Bab 17. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan garis grid rapat dan legenda teks ke dalam sparkline mungil sehingga garis data utama tertutupi.</p>

  </details>

  <details>
  <summary><h3>E. Anotasi Kejadian, Penanda Alarm, dan Ekspor Data Tren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menandai momen perubahan mode, alarm, dan komentar operator langsung pada sumbu waktu tren untuk memudahkan investigasi.</p>

  <h4>Poin bahasan</h4>
  <p>Penanda (marker) alarm dan kejadian operasi di atas grafik, kursor pengukur selisih waktu/nilai (Δt, Δy), serta ekspor CSV/gambar berstempel waktu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih laju perubahan: slope = (y_2 − y_1) / (t_2 − t_1). Estimasi waktu menuju batas alarm: t_ETA = (Y_alarm − y_2) / slope.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Letakkan dua kursor pada titik awal dan akhir perubahan; 2) hitung slope dan t_ETA; 3) tempelkan anotasi teks ringkas (mis. 'Pompa B start') dan ekspor CSV bila dibutuhkan rapat evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu tangki naik dari 62 °C (t = 10:00) ke 68 °C (t = 10:15) sehingga slope = 0,4 °C/menit; menuju batas alarm H = 80 °C, t_ETA = (80 − 68) / 0,4 = 30 menit. Latihan: hitung slope dan t_ETA menuju batas L = 20% bila level turun dari 50% ke 44% dalam 12 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyimpanan jangka panjang berkas CSV di server korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5C; menjadi jembatan ke analisis insiden dan historian di Bab 16–17. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung t_ETA memakai asumsi garis lurus padahal grafik nyata menunjukkan laju kenaikan yang makin curam (percepatan eksponensial).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Tampilan Alarm List, Ringkasan Kejadian, dan Banner</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengatur penyajian daftar alarm aktif, banner tetap, dan catatan kejadian (event log) agar alarm penting selalu terlihat dan tidak tenggelam.</p>

  <details>
  <summary><h3>A. Perbedaan Alarm List, Alarm History, dan Event Log</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga daftar kronologis di SCADA: alarm aktif saat ini, riwayat siklus alarm, dan log kejadian non-alarm.</p>

  <h4>Poin bahasan</h4>
  <p>Alarm Summary (hanya alarm aktif/belum diakui), Alarm History (seluruh alarm lampau termasuk waktu Ack &amp; Clear), dan Event Journal (tindakan operator, perubahan mode, login).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat transisi siklus alarm dasar: Return-to-Normal (RTN), Active-Unacked (A-U), Active-Acked (A-A), Cleared-Unacked (C-U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga Alarm Summary tetap ringkas untuk tindakan segera; 2) arahkan investigasi ke Alarm History; 3) padukan Event Journal saat melacak siapa yang mengubah SP sebelum gangguan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator mematikan pompa P-102 (tercatat di Event Journal), lalu 15 s kemudian muncul alarm 'Flow Low' (Active-Unacked di Alarm Summary). Latihan: klasifikasikan 4 catatan (login supervisor, alarm suhu HH aktif, perubahan mode Auto ke Man, alarm level yang sudah kembali normal dan diakui) ke daftar yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata kelola siklus hidup dan rasionalisasi alarm ANSI/ISA-18.2 dibahas khusus di Bab 14–15.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4A; menjadi fondasi bagi Bab 6B–6E dan Bab 14. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur ratusan pesan status normal ('Motor ON') ke dalam Alarm Summary sehingga alarm darurat tertimbun.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Kolom dan Pengurutan Daftar Alarm Aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kolom wajib pada Alarm Summary dan aturan pengurutan baku agar prioritas tertinggi selalu tampak di bagian atas.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom inti: stempel waktu (termasuk milidetik bila tersedia), Prioritas (P1–P3), Area/Unit, Tag, Deskripsi Pesan (apa yang salah + batas), Nilai/Batas, dan Status.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pengurutan baku 2 tingkat: (1) Prioritas tertinggi (P1 &gt; P2 &gt; P3), lalu (2) Waktu kejadian (terbaru di atas atau tertua di atas sesuai Philosophy).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Potong teks berulang yang tidak memberi makna; 2) letakkan kolom Prioritas dan Waktu di sisi kiri; 3) izinkan filter cepat berdasarkan Area dan Prioritas tanpa menghapus indikator jumlah total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesan buruk: 'TIC-101 ALM'. Pesan baik: 'TIC-101 Suhu Reaktor Tinggi (88,5 °C &gt; 85,0 °C) — P1'. Latihan: perbaiki dua pesan alarm kabur ('LSL-204 HI', 'M-101 ERR') menjadi pesan yang memuat identitas alat, kondisi, dan konteks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema penyimpanan database SQL di balik tabel alarm.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6A; selaras dengan indikator visual prioritas di Bab 3D. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan alarm urutan terbaru semata tanpa memperhatikan prioritas sehingga alarm P3 baru mendorong alarm P1 keluar layar.</p>

  </details>

  <details>
  <summary><h3>C. Desain Alarm Banner Persisten di Bagian Atas Layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang bilah alarm tetap (banner) yang menampilkan 1–3 alarm paling kritis secara kontinu pada setiap halaman layar.</p>

  <h4>Poin bahasan</h4>
  <p>Banner selalu tampil (tidak tertutup pop-up), jumlah alarm aktif per prioritas (counter P1/P2/P3/Unacked), tombol bisukan suara (Silence), dan pintasan ke Alarm Summary.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi tinggi banner tipikal: 60–100 px (pada layar 1080 px) untuk 2–3 baris alarm paling prioritas ditambah badge hitungan total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tampilkan badge angka bahkan saat alarm sudah di-ack tetapi masih aktif; 2) bedakan tombol Silence (mematikan bunyi horn lokal) dari Acknowledge (mengakui telah membaca); 3) kunci posisi banner di semua level layar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat layar sedang menampilkan Level 3 unit filtrasi, alarm P1 'Tekanan Boiler HH' tetap muncul di baris pertama banner beserta suara intermiten hingga operator menekan Silence dan Ack. Latihan: sebutkan alasan mengapa tombol Silence tidak boleh otomatis mengubah status menjadi Acked.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan perangkat keras sirine fisik di ruang kendali.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4C dan 6B; mendukung standar respons operator di Bab 15. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyediakan tombol 'Ack All' di banner yang menggoda operator mengakui 15 alarm sekaligus tanpa membacanya.</p>

  </details>

  <details>
  <summary><h3>D. Penyaringan, Pengelompokan Area, dan Tampilan Alarm Terselubung (Shelved)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur filter alarm agar setiap operator hanya memantau area tanggung jawabnya dan mengetahui alarm yang sedang ditunda sementara (shelved).</p>

  <h4>Poin bahasan</h4>
  <p>Filter per konsol/area, halaman khusus Alarm Shelved/Suppressed dengan penghitung mundur waktu kedaluwarsa, serta indikator jumlah alarm terselubung pada banner.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi shelving sementara tipikal: 30 menit hingga 24 jam maksimum sesuai otorisasi; saat timer habis, alarm otomatis kembali aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batasi operator agar tidak dapat mematikan (disable) alarm permanen; 2) tampilkan kolom 'Sisa Waktu Shelve' dan 'Alasan'; 3) laporkan seluruh alarm shelved dalam serah terima shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor level cadangan mengalami gangguan kabel saat produksi; teknisi menyetujui shelving 2 jam dengan alasan tertulis sambil memperbaiki kabel, dan badge 'Shelved: 1' tetap menyala kuning muda di banner. Latihan: bedakan penggunaan 'Shelving' oleh operator vs 'Out-of-Service' oleh pemeliharaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Rasionalisasi jenis penekanan otomatis (state-based suppression) dibahas lebih lanjut pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6C; terhubung ke tata kelola alarm di Bab 14–15. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator menyaring/menyembunyikan alarm P1 di area kerjanya sendiri tanpa indikator peringatan bahwa filter sedang aktif.</p>

  </details>

  <details>
  <summary><h3>E. Ketepatan Stempel Waktu dan Urutan Kejadian (Sequence of Events)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin sinkronisasi jam di PLC, RTU, dan server SCADA agar urutan pemicu alarm saat gangguan beruntun dapat direkonstruksi tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Sinkronisasi waktu NTP/PTP, stempel waktu sumber (source timestamping di PLC/RTU) vs stempel waktu penerima (server receipt time), serta resolusi waktu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih maksimum jam antar node sistem Δt_clk ≤ 100 ms (untuk SCADA umum); untuk analisis trip cepat proteksi diperlukan SOE ≤ 1–10 ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan server NTP lokal di jaringan kontrol; 2) prioritaskan stempel waktu dari PLC/RTU bila didukung protokol; 3) pantau alarm kesehatan sinkronisasi jam secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua sensor berjarak 40 ms memicu trip; jika jam server dan RTU meleset 2 s, urutan sebab-akibat di Alarm History terbalik. Dengan NTP lokal (Δt_clk ≤ 10 ms), urutan sebenarnya terjamin. Latihan: jelaskan mengapa server SCADA berjendela polling 1 s tidak cukup untuk membedakan dua trip berjarak 150 ms tanpa source timestamping.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas instalasi perangkat keras penerima GPS/PTP industri secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6A; menjadi jembatan ke arsitektur akuisisi data Bab 7–8. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap komputer klien dan server memakai jam lokal yang diatur manual sehingga stempel waktu event tidak cocok antar layar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Arsitektur SCADA: Master, RTU, PLC, dan Topologi Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen utama sistem SCADA, peran MTU/server, RTU/PLC, serta pola topologi dan redundansi untuk menjaga ketersediaan.</p>

  <details>
  <summary><h3>A. Komponen Inti: MTU/Server SCADA, RTU, PLC, dan Klien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tugas masing-masing simpul perangkat keras dan lunak pada arsitektur SCADA modern.</p>

  <h4>Poin bahasan</h4>
  <p>Master Terminal Unit (MTU) / SCADA Server, Remote Terminal Unit (RTU) untuk area jauh/luar ruang, PLC untuk kendali proses cepat, dan workstation klien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas RTU tipikal: 16–256 titik I/O, daya baterai cadangan 4–24 jam, rentang suhu operasi industri luas (−20 °C s.d. +70 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan PLC pada pabrik padat dengan I/O cepat; 2) gunakan RTU pada lokasi terpencil (mis. stasiun pompa air, pipa jarak jauh) dengan komunikasi intermiten; 3) pisahkan server aplikasi dari workstation operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem distribusi air kota memasang 12 RTU bertenaga surya pada reservoir terpencil yang melapor ke 2 MTU redundan di ruang kendali pusat. Latihan: tentukan pemilihan RTU atau PLC untuk (a) lini pengemasan robotik berkecepatan tinggi dan (b) katup penutup pipa gas 15 km dari pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas detail pemrograman internal RTU maupun komunikasi antar-PLC peer-to-peer (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A dan 2B; menjadi landasan bagi Bab 7B–7E dan Bab 8. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan server SCADA dengan PLC berkapasitas besar lalu menempatkan klien operator langsung pada komputer server utama.</p>

  </details>

  <details>
  <summary><h3>B. Topologi Bintang, Cincin, dan Hierarkis pada Jaringan Kontrol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keandalan, biaya kabel, dan titik kegagalan tunggal pada topologi bintang, cincin redundan, serta hierarkis.</p>

  <h4>Poin bahasan</h4>
  <p>Topologi star (switch pusat tunggal), ring redundan (pemulihan jalur putus &lt; 20–50 ms dengan protokol cincin industri), dan hierarkis/tree antar-gedung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tautan kabel: Star = N; Ring = N + 1 (jalur kembali); Full mesh = N(N − 1)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah tautan dan dampak satu kabel putus; 2) pilih ring atau dual-star bagi area kritis; 3) pisahkan trafik kamera CCTV/kantor dari switch jaringan SCADA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghubungkan 8 panel PLC, topologi star memerlukan 8 tautan (1 switch putus melumpuhkan semua), ring memerlukan 9 segmen dengan ketahanan putus 1 segmen, dan mesh penuh memerlukan 28 tautan. Latihan: hitung jumlah tautan star, ring, dan mesh untuk 12 panel PLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi routing VLAN/firewall mendalam atau spesifikasi radio seluler.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7A; berlanjut ke arsitektur redundansi server di Bab 7C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan seluruh PLC dan komputer operator dalam satu rantai daisy-chain seri tanpa jalur balik redundan.</p>

  </details>

  <details>
  <summary><h3>C. Redundansi Server SCADA (Hot-Standby dan Failover)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pasangan server Primary-Standby beserta mekanisme deteksi kegagalan (heartbeat) agar pengawasan tidak terputus.</p>

  <h4>Poin bahasan</h4>
  <p>Mode cold-standby, warm-standby, dan hot-standby (sinkronisasi tag/alarm real-time), mekanisme heartbeat, dan pencegahan kondisi split-brain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu alih failover tipikal: hot-standby t_fo = 1–5 s; warm-standby 30–120 s; interval heartbeat t_hb = 0,5–1 s dengan timeout 3 × t_hb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan dua jaringan terpisah (redundant LAN) untuk heartbeat; 2) pisahkan jalur daya listrik (UPS A dan UPS B) kedua server; 3) uji cabut daya Primary saat komisioning untuk mengukur t_fo aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan server hot-standby memiliki t_hb = 1 s; jika 3 denyut berturut-turut hilang (3 s), Standby mengambil alih sebagai Primary aktif dan klien beralih otomatis dalam 2 s (total jeda 5 s). Latihan: rancang daftar periksa 4 langkah saat menguji failover pada sistem ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi klasterisasi database enterprise tingkat TI.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7B; mendukung ketersediaan historian di Bab 16. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh server Primary dan Standby pada satu rak dan satu UPS yang sama sehingga gagal bersamaan saat listrik rak padam.</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur Klien Tipis, Web SCADA, dan Multi-Situs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan dan batas penggunaan klien tebal (thick client), klien tipis/RDP, dan antarmuka web HTML5 untuk pemantauan jarak jauh.</p>

  <h4>Poin bahasan</h4>
  <p>Thick client (instalasi penuh di PC lokal), thin client (sesi terminal di server), HTML5 web client (akses baca-saja/terbatas di jaringan aman).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan bandwidth tipikal per klien: web ringkas 0,1–0,5 Mbps; thin client RDP 1–3 Mbps; thick client berat 2–10 Mbps (tergantung laju polling).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batasi kontrol jarak jauh (remote write) dengan aturan otorisasi ketat; 2) hitung total beban bandwidth = N_klien × BW_per_klien; 3) arahkan akses manajemen hanya ke web read-only.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 10 supervisor memakai web client baca-saja (0,3 Mbps/klien) → beban jaringan hanya 3 Mbps tanpa perlu instalasi perangkat lunak di tiap laptop. Latihan: hitung total kebutuhan bandwidth untuk 6 thick client (4 Mbps) + 8 web client (0,25 Mbps).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengembangan kode aplikasi web HTML5/JavaScript.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7C; terhubung ke segmentasi keamanan dasar di Bab 11. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka akses kontrol tulis (Start/Stop pompa) dari jaringan Wi-Fi tamu atau internet publik tanpa perlindungan VPN dan segmentasi.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan Zona Jaringan Kontrol (OT) dan Jaringan Bisnis (IT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep zona terpisah dan DMZ (Demilitarized Zone) agar pertukaran data ke kantor tidak mengancam ketersediaan SCADA.</p>

  <h4>Poin bahasan</h4>
  <p>Model lapisan Purdue (Level 0–3 OT, Level 3.5 IDMZ, Level 4–5 IT/ERP), aliran data satu arah/brokered di IDMZ, serta larangan koneksi langsung dari IT ke PLC.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan dasar: jumlah koneksi langsung Level 4/5 → Level 0/1/2 = 0; seluruh ekspor laporan dan replikasi historian melewati perantara IDMZ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan seluruh aset ke Level 0–5; 2) letakkan server historian mirror/broker di IDMZ (Level 3.5); 3) blokir akses lalu lintas tak dikenal antar zona.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kantor pusat ingin membaca data produksi tiap menit; historian pabrik (Level 3) mendorong salinan data ke historian mirror di IDMZ (Level 3.5), lalu dashboard IT (Level 4) membaca dari IDMZ. Latihan: jelaskan mengapa laptop kantor yang terinfeksi virus tidak boleh dicolokkan langsung ke switch PLC Level 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar arsitektur jaringan aman; detail audit keamanan siber OT tingkat lanjut di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7D; berlanjut ke Bab 11 (keamanan operasional SCADA) dan Bab 16 (integrasi historian). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjembatani kabel jaringan kantor (DHCP/internet) langsung ke switch yang sama dengan PLC dan server SCADA.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Akuisisi Data, Polling, Report-by-Exception, dan Buffering</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara server SCADA menarik atau menerima data dari RTU/PLC secara efisien, menghitung beban komunikasi, dan mencegah hilangnya data.</p>

  <details>
  <summary><h3>A. Mekanisme Poll-Response versus Report-by-Exception (RBE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi komunikasi permintaan berkala (polling) dengan pelaporan berbasis perubahan nilai (RBE/deadband).</p>

  <h4>Poin bahasan</h4>
  <p>Polling teratur (server bertanya berkala ke tiap RTU), RBE (perangkat hanya mengirim saat nilai berubah melampaui deadband), dan pesan hidup (keep-alive/integrity poll).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban polling per menit: M_poll = N_rtu × (60 / T_poll); penghematan RBE sangat besar ketika proses stabil (sering &gt; 70% pengurangan pesan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih polling cepat untuk variabel kendali kritis; 2) aktifkan RBE + deadband pada koneksi radio/seluler berbiaya per-kuota; 3) jadwalkan integrity poll berkala (mis. tiap 5–15 menit) agar data tidak membeku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 20 RTU di-poll setiap T_poll = 2 s → M_poll = 20 × 30 = 600 transaksi/menit. Jika memakai RBE pada proses stabil, rata-rata trafik turun menjadi ~120 transaksi/menit (hemat 80%). Latihan: hitung M_poll untuk 45 RTU dengan T_poll = 5 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi frame biner protokol Modbus/DNP3/OPC UA secara mendalam (ranah Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7A; berkaitan langsung dengan pengaturan scan rate tag di Bab 9. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan integrity poll pada mode RBE sehingga nilai sensor yang macet di angka konstan tak pernah terdeteksi rusak.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Waktu Siklus Scan Jaringan dan Bandwidth Minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir waktu total satu putaran akuisisi data (scan cycle) agar tidak terjadi antrean (backlog) pada tautan komunikasi lambat.</p>

  <h4>Poin bahasan</h4>
  <p>Waktu transaksi tunggal (request + jeda propagasi + proses RTU + response), faktor utilisasi aman (≤ 60–70% kapasitas tautan), dan pengelompokan register (block read).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_tx = (B_req + B_res) × 8 / R_baud + T_turn + T_prop; T_siklus = Σ T_tx; syarat stabil: T_siklus ≤ 0,7 · T_target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan tag berdekatan agar terbaca dalam satu block read; 2) hitung T_tx tiap RTU; 3) jumlahkan T_siklus; 4) jika &gt; 0,7·T_target, naikkan baud rate atau bagi grup polling menjadi cepat/lambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 10 RTU via serial 9.600 bps, B_req+B_res = 120 byte (960 bit → 100 ms), T_turn+T_prop = 80 ms → T_tx = 180 ms/RTU, sehingga T_siklus = 1,8 s. Untuk target T_target = 3 s, batas aman = 2,1 s (lolos). Latihan: hitung T_siklus untuk 15 RTU dengan T_tx = 220 ms dan periksa apakah lolos target T_target = 4 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan bersifat deterministik orde-pertama untuk estimasi perencanaan jaringan SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8A; menjadi dasar alokasi grup scan pada Bab 9B. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan T_target = 1 s untuk 30 RTU pada jalur radio lambat sehingga antrean polling menumpuk dan layar melambat drastis.</p>

  </details>

  <details>
  <summary><h3>C. Pengaturan Deadband, Filter Noise, dan Prioritas Scan Group</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan lebar deadband yang menyaring derau sinyal (noise) tanpa menghilangkan perubahan proses yang nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Deadband absolut vs persentase rentang (span), pemisahan scan group Cepat (0,5–1 s), Sedang (2–5 s), dan Lambat (10–60 s).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DB_abs = (DB_% / 100) × (EU_max − EU_min). Contoh: rentang 0–100 °C, DB_% = 0,5% → DB_abs = 0,5 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur besar derau (noise puncak-ke-puncak) saat proses tenang; 2) tetapkan DB_abs sedikit di atas amplitudo derau; 3) tempatkan tag kritis/kecepatan pada grup cepat dan tag suhu ruangan/level lambat pada grup lambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor aliran 0–200 m³/h memiliki noise ±0,4 m³/h (0,2% span). Tetapkan deadband 0,5% = 1,0 m³/h sehingga RBE tidak terpicu oleh derau kecil namun segera melapor saat aliran bergeser &gt; 1 m³/h. Latihan: hitung DB_abs untuk tangki tekanan 0–16 bar jika deadband disetel 0,25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan filter digital FIR/IIR di sisi mikrokontroler/PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8B; digunakan ulang pada kompresi historian (exception test) di Bab 16B. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel deadband terlalu besar (mis. 5% span) sehingga perubahan kecil namun penting bagi kendali mutu hilang dari layar.</p>

  </details>

  <details>
  <summary><h3>D. Store-and-Forward Buffering Saat Komunikasi Terputus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas memori buffer lokal di RTU/gateway agar deret data penting tetap utuh selama gangguan tautan jaringan.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme store-and-forward (simpan lokal berstempel waktu, kirim ulang berurutan saat pulih), ukuran memori per catatan, dan kebijakan FIFO overwrite.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N_rec = (T_outage / Δt_log) × N_tag; Memori M = N_rec × B_rec (byte); beri cadangan margin keamanan 20–30%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan durasi gangguan terlama yang ingin dilindungi (T_outage); 2) hitung N_rec dan ukuran byte total (M); 3) verifikasi kapasitas flash RTU dan uji simulasi cabut kabel jaringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RTU mencatat 20 tag setiap Δt_log = 10 s dengan B_rec = 16 byte/catatan selama gangguan T_outage = 24 jam (86.400 s). N_rec = 8.640 × 20 = 172.800 catatan → M = 2,76 MB (+25% margin = 3,46 MB). Latihan: hitung M (tanpa dan dengan margin 20%) untuk 10 tag, Δt_log = 30 s, T_outage = 48 jam, B_rec = 20 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail struktur berkas biner flash internal perangkat vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8A; terkait langsung dengan integritas arsip historian di Bab 16. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan nilai terakhir tanpa stempel waktu sehingga saat jaringan pulih, seluruh data lama tercatat seolah terjadi bersamaan.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan Nilai Kualitas Data (Good, Bad, Uncertain, Stale)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan dan memproses status kualitas setiap tag agar operator tidak salah mengambil keputusan dari angka beku (stale).</p>

  <h4>Poin bahasan</h4>
  <p>Flag kualitas standar industri (mis. OPC Quality: Good, Uncertain, Bad/Comm Loss), nilai terakhir yang diketahui (last known value), dan penanda visual putus komunikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan staleness: bila (t_now − t_last_good) &gt; 3 × T_poll → tandai kualitas tag = Bad/Stale.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang indikator visual jelas (mis. bingkai/garis miring atau ikon tanda tanya) saat kualitas ≠ Good; 2) hentikan perhitungan totalizer/laporan memakai angka Bad; 3) bangkitkan alarm sistem (diagnostic alarm) bila tautan RTU putus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel sensor suhu terputus sehingga nilai layar membeku di 70,0 °C; status kualitas berubah Bad dan layar menampilkan garis miring serta label 'COMM/BAD' sehingga operator tidak tertipu angka lama. Latihan: tentukan ambang batas waktu staleness bila grup polling memiliki T_poll = 2,5 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode perbaikan perangkat keras kabel atau penggantian sensor.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8D; menjadi dasar validasi data sebelum masuk ke database tag dan historian (Bab 9 &amp; 16). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan angka nol ('0,0') atau angka beku tanpa tanda peringatan ketika komunikasi ke PLC/RTU terputus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Database Tag, Konvensi Penamaan, dan Struktur Objek</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan basis data tag SCADA yang konsisten, berskala besar, dan mudah dipelihara lintas tim rekayasa.</p>

  <details>
  <summary><h3>A. Anatomi Tag SCADA: Alamat, Tipe Data, Satuan, dan Metadata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan atribut wajib setiap tag dalam basis data SCADA agar tidak terjadi ambiguitas arti maupun skala.</p>

  <h4>Poin bahasan</h4>
  <p>Nama tag unik, deskripsi ringkas, alamat sumber (PLC/register/node ID), tipe data (BOOL/INT/DINT/REAL/STRING), rentang EU, satuan, scan group, dan flag logging/alarm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi memori tag: BOOL (1 bit), INT (16 bit), DINT/REAL (32 bit); ukuran tabel metadata total meningkat proporsional terhadap jumlah tag N_tag.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan skema kolom standar spreadsheet daftar tag sebelum konfigurasi SCADA; 2) wajibkan satuan SI/pabrik pada setiap tag analog; 3) pisahkan tag fisik (I/O) dari tag internal/kalkulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tag 'P2_TT101_PV' memiliki tipe REAL, rentang 0,0–150,0 °C, scan group 1 s, historian ON (deadband 0,2 °C), alarm H = 110 °C dan HH = 125 °C. Latihan: lengkapi 7 atribut wajib untuk tag tekanan saluran keluar pompa P-205.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengalamatan bit/register internal ladder PLC (milik Buku 14–18).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8E; dipakai ulang pada template objek (Bab 9C) dan konfigurasi historian (Bab 16). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom deskripsi dan satuan kosong sehingga tim pemeliharaan harus membuka program PLC untuk memahami arti tag.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi Penamaan Tag Hierarkis Berbasis Lokasi dan Fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun standar penamaan tag deterministik agar mudah dicari, difilter, dan terhindar dari duplikasi saat pabrik berkembang.</p>

  <h4>Poin bahasan</h4>
  <p>Pola hierarkis: &lt;Area&gt;_&lt;Unit&gt;_&lt;KodeAlat&gt;_&lt;Sinyal&gt; (selaras penandaan instrumen ISA); larangan spasi, karakter khusus, dan singkatan lokal tak baku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang nama tag ideal: 12–32 karakter alfanumerik + garis bawah (`_`); huruf kapital konsisten untuk keterbacaan tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan kode area (mis. WTP, BLR, PKG); 2) gunakan kode instrumen baku (TT, PT, FT, LT, XV, P); 3) tetapkan sufiks standar (`_PV`, `_SP`, `_OUT`, `_CMD`, `_STS`, `_ALM`).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'BLR_U1_PT201_PV' langsung menjelaskan: Area Boiler, Unit 1, Transmitter Tekanan 201, Process Value. Latihan: buat nama tag standar untuk sinyal status berjalan dan perintah start pompa umpan 103 di Area Pengolahan Air (WTP) Unit 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penomoran kabel fisik lapangan atau dokumen loop diagram lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9A; mempermudah pencarian alarm dan filter historis di Bab 6 &amp; 16. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menamai tag secara acak seperti 'TempBaru2' atau 'PompaAtasFix' sehingga mustahil disaring per area saat insiden.</p>

  </details>

  <details>
  <summary><h3>C. Tag Terstruktur, Template Objek, dan Pengurangan Kerja Manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan struktur tipe data bentukan (UDT/Object Template) untuk menggandakan puluhan peralatan seragam dengan cepat dan konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan 1:1 antara struktur data PLC dengan template objek SCADA (atribut, alarm, grafik, dan faceplate diturunkan otomatis dari satu definisi induk).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan usaha rekayasa: tanpa template N × K konfigurasi manual; dengan template 1 × K desain induk + N instansiasi (rasio efisiensi ≈ N kali pada perubahan desain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan atribut seragam (mis. pompa DOL: CMD, STS, FLT, Mode, RunHrs); 2) buat 1 template induk; 3) instansiasi ke seluruh unit; 4) revisi hanya di induk bila terjadi perbaikan label/alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik memiliki 24 pompa identik dengan 12 atribut per pompa (288 titik konfigurasi). Dengan 1 template 'Obj_Pump_DOL', penambahan indikator 'Jam Servis' hanya diedit sekali untuk memperbarui seluruh 24 faceplate. Latihan: sebutkan 5 atribut minimal pada template 'Obj_Control_Valve'.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sintaks pembuatan UDT di sisi PLC dirujuk ke Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9B dan 4D; berlanjut ke optimasi manajemen daftar tag di Bab 9D. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel (copy-paste) halaman grafik lalu mengganti nama tag satu per satu yang sangat rentan menyisakan salah tautan.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan Jumlah Lisensi Tag dan Tag Terhitung (Virtual/Derived)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan pemakaian tag berlisensi serta membedakan tag I/O eksternal dari tag kalkulasi internal.</p>

  <h4>Poin bahasan</h4>
  <p>Skema lisensi SCADA berbasis jumlah tag (500, 1.500, 5.000, unlimited), penggabungan bit status dalam 1 word (bit-packing bila diizinkan), serta pemanfaatan tag internal untuk kalkulasi tampilan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa kapasitas tag (headroom): H_tag = (L_tag − N_aktif) / L_tag × 100%; jaga headroom minimal 15–20% untuk ekspansi pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit seluruh tag aktif dan hapus tag yatim (orphan tags) yang tak dipakai layar/historian; 2) pisahkan tag internal yang tak membebani lisensi; 3) rencanakan peningkatan lisensi sebelum headroom &lt; 15%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lisensi SCADA 2.500 tag sedang memakai 2.180 tag aktif → headroom = (2500−2180)/2500 = 12,8% (di bawah 15%). Setelah menghapus 140 tag uji coba lama, tag aktif = 2.040 → headroom naik menjadi 18,4%. Latihan: hitung headroom untuk lisensi 5.000 tag dengan 4.350 tag terpakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan harga paket komersial vendor SCADA tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9A; mendukung perencanaan skalabilitas di Bab 22. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan ratusan tag internal PLC yang tidak pernah ditampilkan atau diarsipkan sehingga cepat menghabiskan batas lisensi.</p>

  </details>

  <details>
  <summary><h3>E. Audit Integritas Tag, Referensi Silang, dan Kontrol Versi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar daftar tag SCADA selalu selaras dengan program PLC dan dokumentasi pabrik sepanjang masa pakai sistem.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar referensi silang (cross-reference tag ↔ layar ↔ alarm ↔ historian), deteksi tag tak terpakai, serta prosedur impor/ekspor CSV terkontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan verifikasi: 100% tag alarm dan tag kritis wajib terhubung ke alamat PLC valid dan memiliki flag kualitas yang dimonitor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspor daftar tag ke CSV sebelum dan sesudah perubahan besar; 2) jalankan perbandingan selisih (diff) untuk memeriksa perubahan alamat/skala; 3) simpan riwayat revisi daftar tag dengan nomor versi dan tanggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mengganti sensor aliran 0–100 m³/h menjadi 0–150 m³/h, pemeriksaan diff menemukan 1 tag tren historis belum diperbarui batas atasnya sehingga langsung dikoreksi sebelum produksi. Latihan: sebutkan 3 risiko bila pengeditan tag dilakukan langsung di server produksi tanpa pencadangan daftar tag sebelumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kontrol versi perangkat lunak Git untuk tim pengembang TI.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9D; berlanjut ke Bab 22 (komisioning &amp; pemeliharaan). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah rentang scaling di PLC tanpa memperbarui rentang tampilan dan batas alarm terkait di database tag SCADA.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Skrip Dasar, Perhitungan, dan Otomasi Tampilan SCADA</h2></summary>

<p><strong>Catatan:</strong> Bab ini membatasi pemakaian skrip di lapisan supervisori hanya untuk logika presentasi dan pelaporan ringan, bukan menggantikan kendali real-time PLC.</p>

  <details>
  <summary><h3>A. Batas Aman Penggunaan Skrip di SCADA versus Logika PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan fungsi yang aman dijalankan oleh skrip SCADA dari fungsi kendali keselamatan atau interlock yang wajib berada di PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Skrip SCADA layak untuk navigasi, format teks, konversi satuan tampilan, dan ekspor laporan; dilarang untuk interlock keselamatan, PID, dan sekuens mesin cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi risiko: bila skrip berhenti 10 detik, apakah proses menjadi tidak aman atau produk rusak? Jika Ya → wajib pindah ke PLC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan uji 10-detik gagal-skrip pada setiap rencana skrip; 2) batasi waktu eksekusi skrip agar tidak membekukan thread UI; 3) dokumentasikan seluruh skrip aktif beserta pemicunya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah teks '0/1/2' menjadi 'Stop/Run/Fault' aman di skrip SCADA; menyalakan katup pendingin darurat ketika suhu &gt; 95 °C wajib berada di PLC. Latihan: nilai apakah masing-masing tugas (menghitung efisiensi rata-rata per shift, mematikan pompa saat tangki kosong, membuka jendela tren saat tombol diklik) aman di skrip SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemrograman lengkap Python/VBScript/C# secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A; mencegah tumpang tindih dengan ranah pemrograman PLC (Buku 14–18). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis logika interlocking pompa berurutan di skrip latar belakang SCADA yang berhenti otomatis ketika aplikasi layar di-restart.</p>

  </details>

  <details>
  <summary><h3>B. Pemicu Skrip: Berbasis Kejadian, Berbasis Waktu, dan Berbasis Layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis pemicu (trigger) skrip yang paling hemat sumber daya server/klien untuk mencegah beban CPU tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Pemicu event-driven (tombol klik, perubahan nilai tag), time-driven/cyclic (setiap detik/menit/shift), dan display-driven (saat halaman dibuka atau ditutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi beban eksekusi: U_cpu ≈ Σ (t_exec,i / T_cyc,i) × 100%; jaga total beban skrip periodik &lt; 10–15% CPU server.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Utamakan event-driven daripada polling siklik rapat; 2) hentikan skrip tampilan begitu halaman ditutup; 3) hindari pemanggilan query SQL berat di dalam skrip berperioda 1 detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip cetak laporan shift hanya dijalankan via trigger waktu pukul 07:00, 15:00, dan 23:00 (3 kali/hari) bukan dievaluasi setiap 1 detik (86.400 kali/hari). Latihan: pilih pemicu paling efisien untuk (a) reset counter tampilan saat ganti shift, (b) validasi password sebelum dialog terbuka, dan (c) animasi ikon pompa saat sedang di layar Detail.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas manajemen pemicu konseptual lintas platform SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10A; berlanjut ke perhitungan KPI dasar di Bab 10C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan skrip query basis data historis setiap 500 ms pada seluruh klien yang membekukan tampilan operator.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan KPI Produksi Dasar dan Agregasi Waktu Nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung indikator kinerja produksi langsung di lapisan supervisori seperti laju produksi, totalizer shift, dan rasio energi spesifik.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan berbasis tag (running rate, delta shift, efisiensi sederhana), penjagaan pembagian nol (divide-by-zero), serta reset terjadwal yang aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi energi spesifik: SEC = E_kWh / M_produk (kWh/ton); syarat hitung: M_produk &gt; 0,01 ton agar menghindari error pembagian nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa validitas kualitas kedua tag masukan (`Good`); 2) terapkan batas penyebut &gt; 0 sebelum membagi; 3) bekukan nilai hasil terakhir sebelum pergantian shift dan simpan ke historian/laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 1 shift, meter listrik mencatat E_kWh = 1.440 kWh dan timbangan menghasilkan M_produk = 12 ton → SEC = 120 kWh/ton. Latihan: hitung SEC dan tulis syarat pengaman skrip bila timbangan sedang bernilai 0 pada awal shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analitik Business Intelligence (BI) atau pemodelan prediksi machine learning (di luar cakupan buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10B; digunakan pada pelaporan produksi otomatis di Bab 17. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan perhitungan SEC memakai tag bernilai 0 saat mesin sedang idle sehingga menghasilkan nilai 'Infinity' atau 'NaN' di layar.</p>

  </details>

  <details>
  <summary><h3>D. Konversi Satuan Dinamis dan Format Angka Layar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tampilan angka dengan jumlah desimal wajar sesuai ketelitian sensor serta opsi pergantian satuan secara terkendali.</p>

  <h4>Poin bahasan</h4>
  <p>Pembulatan bermakna (menghindari ketelitian palsu 4 desimal pada sensor ±1%), pemisahan titik/koma konsisten, dan konversi satuan (mis. bar ↔ psi, °C ↔ °F).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi suhu: T_F = 1,8 · T_C + 32; tekanan: P_psi = P_bar × 14,5038; resolusi tampil disamakan dengan ketelitian instrumen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa akurasi sensor dari lembar data (mis. ±0,5 °C → cukup 1 angka desimal); 2) selalu tampilkan simbol satuan di samping angka; 3) hindari mencampur satuan pada satu halaman tanpa penanda jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor suhu ±0,2 °C menampilkan 74,3 °C (bukan 74,32891 °C). Saat operator mengekspor untuk spesifikasi klien AS, nilai dikonversi ke 165,7 °F. Latihan: konversikan 6,5 bar ke psi (2 desimal) dan tentukan jumlah desimal wajar untuk sensor aliran ±2 m³/h.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi metrologi atau ketidakpastian pengukuran instrumen lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10A; menjaga konsistensi baca layar pada Bab 3–4. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan 5 digit di belakang koma untuk suhu tangki yang sebenarnya hanya akurat ±1 °C (ketelitian palsu).</p>

  </details>

  <details>
  <summary><h3>E. Penanganan Error, Logging Skrip, dan Pencegahan Hang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur skrip defensif yang menangkap error runtime, mencatat pesan diagnostik, dan menjaga antarmuka tetap responsif.</p>

  <h4>Poin bahasan</h4>
  <p>Blok try-catch/error handler, batas timeout akses berkas atau database, pencatatan pesan error berstempel waktu ke log sistem, dan larangan loop tak berujung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas timeout panggilan eksternal (SQL/file) tipikal: 2–5 s; larangan loop while tanpa penghitung iterasi maksimum (guard counter).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bungkus operasi baca/tulis eksternal dengan penangkap error; 2) tetapkan batas iterasi maksimum pada tiap loop; 3) tampilkan pesan jelas kepada pengguna bila ekspor gagal tanpa menutup aplikasi SCADA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat folder jaringan untuk simpan laporan CSV sedang penuh, penangkap error menangkap kegagalan, menulis catatan ke log 'Ekspor Shift-2 Gagal: Disk Penuh', dan memunculkan indikator kuning kecil tanpa menghentikan layanan alarm. Latihan: sebutkan 2 akibat fatal bila sebuah skrip `while` menunggu file eksternal tanpa batas timeout.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas debugging perangkat lunak enterprise berskala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10B; mendukung keandalan sistem selama operasi jangka panjang di Bab 22. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis skrip akses jaringan sinkron tanpa error handler sehingga satu server laporan mati membuat seluruh klien HMI membeku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Keamanan Operasional Dasar pada HMI dan SCADA</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan perlindungan operasional mendasar untuk menjaga akses HMI/SCADA tetap terkendali, terlacak, dan aman dari salah operasi maupun gangguan tidak sah.</p>

  <details>
  <summary><h3>A. Otentikasi, Pengelolaan Akun, dan Timeout Sesi Otomatis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan login per individu, kebijakan kata sandi realistis di ruang kendali, dan pelepasan hak istimewa otomatis (auto-logout).</p>

  <h4>Poin bahasan</h4>
  <p>Akun pribadi unik (bukan akun bersama), sesi default read-only saat tidak ada pengguna masuk, dan auto-logout kembali ke mode lihat saja setelah periode idle.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi auto-logout tipikal: hak Engineer 5–10 menit idle; hak Operator tingkat ubah SP 15–30 menit idle; mode Lihat Saja (View-Only) tetap aktif terus agar alarm terlihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nonaktifkan login administrator bawaan pabrik (default password); 2) pisahkan akun pemantauan dari akun konfigurasi; 3) pastikan layar tetap menampilkan proses dan alarm saat kembali ke mode View-Only.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi selesai mengubah batas alarm lalu lupa logout; setelah 10 menit tanpa klik/gerak tetikus, SCADA otomatis menurunkan sesi ke View-Only sehingga pengunjung tidak sengaja mengubah setpoint. Latihan: jelaskan mengapa layar ruang kendali tidak boleh mengunci ke tampilan layar hitam (screensaver password) saat auto-logout.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas keamanan operasional antarmuka; tidak mencakup arsitektur PKI atau SIEM enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1E dan 7E; berlanjut ke kontrol aksi sensitif pada Bab 11B. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kata sandi administrator di selembar kertas yang ditempel di tepi monitor HMI lokal.</p>

  </details>

  <details>
  <summary><h3>B. Jejak Audit (Audit Trail) untuk Perubahan Setpoint dan Alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat setiap aksi perubahan kritis operator secara otomatis guna memenuhi kebutuhan penelusuran insiden dan kepatuhan mutu.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom wajib audit trail: stempel waktu sinkron, ID pengguna, stasiun/klien asal, nama tag/parameter, nilai lama, nilai baru, dan alasan perubahan (bila diwajibkan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Integritas log: bersifat tambah-saja (append-only); pengguna operator dan teknisi tidak memiliki izin menghapus atau menyunting entri lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan pencatatan wajib untuk ubah SP, mode Manual, bypass, shelve, dan ubah batas alarm; 2) simpan salinan cadangan log di server terpisah; 3) tinjau perubahan luar biasa dalam rapat harian shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batch gagal akibat suhu terlalu tinggi; audit trail mengungkap akun 'OP_Budi' di konsol K2 mengubah SP dari 72 °C ke 82 °C pukul 02:14:09 tanpa keterangan alasan. Latihan: sebutkan 5 kolom minimum yang wajib ada pada catatan perubahan batas alarm HH.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas persyaratan regulasi farmasi 21 CFR Part 11 secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 11A; selaras dengan pelaporan riwayat pada Bab 17. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan log audit hanya untuk login/logout tanpa mencatat nilai lama dan nilai baru saat parameter penting diubah.</p>

  </details>

  <details>
  <summary><h3>C. Penguncian Mode Kiosk dan Perlindungan Port Fisik HMI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah operator atau pihak luar keluar dari aplikasi SCADA ke sistem operasi Windows/Linux atau menyambungkan media USB tak dikenal.</p>

  <h4>Poin bahasan</h4>
  <p>Mode kiosk (blokir tombol pintas Alt+Tab, Ctrl+Alt+Del untuk akun operator), penguncian port USB fisik (USB lock/disable), dan lemari panel terkunci.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapis pengamanan fisik dasar: kunci pintu panel kabinet + penutup/penonaktifan port USB bebas pakai pada workstation klien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji kombinasi tombol keluar OS pada akun operator; 2) nonaktifkan auto-run dan port USB penyimpanan tak terotorisasi; 3) batasi pemakaian flashdisk transfer hanya melalui stasiun pemindaian khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel HMI di area produksi dilengkapi mode kiosk sehingga teknisi biasa hanya melihat aplikasi operasi dan tidak dapat membuka peramban internet dari layar mesin. Latihan: susun 3 langkah pencegahan masuknya malware melalui media portabel ke komputer SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hardening kernel sistem operasi secara teknis mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7E; melengkapi perlindungan aplikasi di Bab 11A–11B. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan akun operator lokal memiliki akses penuh ke desktop Windows untuk memutar media atau mengunduh berkas dari USB pribadi.</p>

  </details>

  <details>
  <summary><h3>D. Pencadangan (Backup) Proyek SCADA, Basis Data, dan Pemulihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal pencadangan berkas proyek HMI/SCADA, database tag, serta konfigurasi jaringan lengkap dengan uji pemulihan (restore drill).</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip cadangan 3-2-1 yang disesuaikan untuk OT (minimal 1 salinan offline/terisolasi), dokumentasi versi software/service pack, dan pengujian restore pada mesin uji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target pemulihan: RPO (kehilangan data maksimum yang diterima, mis. 24 jam) dan RTO (waktu pemulihan maksimum, mis. 2–4 jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Backup otomatis setiap minggu + backup manual sebelum/sesudah MOC besar; 2) simpan di luar komputer server utama; 3) lakukan uji restore berkala minimal 1–2 kali setahun untuk memastikan berkas cadangan tidak rusak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Disk server SCADA rusak mendadak; karena tersedia cadangan proyek terbaru beserta image sistem teruji (RTO = 3 jam), lini produksi kembali terpantau penuh dalam 2,5 jam. Latihan: bedakan arti RPO = 1 jam dengan RTO = 4 jam bagi data historian dan proyek layar SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi cloud multi-region untuk pusat data bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9E; menjadi bagian wajib dari serah terima dan pemeliharaan di Bab 22. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan satu-satunya berkas proyek cadangan di hard disk D: pada komputer server yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pengelolaan Perubahan (MOC) dan Pembaruan Perangkat Lunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan pembaruan patch, perubahan layar, serta modifikasi alarm agar tidak menimbulkan gangguan produksi tak terduga.</p>

  <h4>Poin bahasan</h4>
  <p>Tahapan Management of Change (MOC): usulan, kajian risiko &amp; dampak keselamatan, pengujian di lingkungan simulasi/staging, persetujuan, penerapan terjadwal, dan pembaruan dokumen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan dasar: perubahan layar/alarm besar = 0 pengujian langsung di proses hidup tanpa simulasi/backup terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat nomor versi setiap rilis layar; 2) jadwalkan pembaruan pada jendela henti terencana (planned shutdown); 3) siapkan rencana rollback cepat jika muncul error pasca-pembaruan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum memperbarui service pack server SCADA, tim IT/OT memasang pembaruan tersebut terlebih dahulu di server cadangan uji dan memverifikasi 10 driver komunikasi serta seluruh alarm P1. Latihan: sebutkan 4 dokumen yang wajib diperbarui setelah menambah satu unit tangki baru ke SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kerangka hukum kontrak SLA pemeliharaan vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 11D; menutup kelompok arsitektur dasar sebelum masuk ke bab alarm management (Bab 12–15). Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan Windows Update otomatis setiap malam pada server SCADA produksi sehingga server me-restart sendiri di tengah operasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengantar Alarm Management dan Siklus Hidup ANSI/ISA-18.2-2016</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip dasar manajemen alarm industri agar setiap alarm bermakna, dapat ditindaklanjuti operator, dan mengikuti tahapan siklus hidup ISA-18.2.</p>

  <details>
  <summary><h3>A. Definisi Alarm Sejati versus Peringatan Informasi (Event/Alert)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan alarm yang mewajibkan tindakan operator segera dari sekadar pesan status atau catatan informasi biasa.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria alarm sejati menurut ANSI/ISA-18.2-2016: relevan, tidak berulang, tepat waktu, diprioritaskan, dapat dipahami, diagnostik, bersifat nasihat tindakan, dan terukur konsekuensinya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan uji biner: Alarm = 1 hanya bila memerlukan respons operator untuk mencegah konsekuensi proses/peralatan; bila hanya dicatat → Event (Alert/Status).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tinjau pesan yang muncul di layar; 2) tanyakan 'apa tindakan operator jika pesan ini menyala?'; 3) bila jawabannya 'tidak ada', turunkan statusnya menjadi Event Log non-alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pompa P-101 Running' adalah status/event biasa; 'Pompa P-101 Tripped saat Mode Auto' adalah alarm sejati karena operator harus memeriksa penyebab atau menyalakan pompa cadangan. Latihan: klasifikasikan 4 pesan ('Pintu panel terbuka saat servis', 'Batch 104 selesai normal', 'Tekanan boiler tinggi HH', 'Login user supervisor') menjadi Alarm atau Event.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tingkat pengantar ANSI/ISA-18.2-2016; tidak mencakup audit keselamatan proses HAZOP/LOPA menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6A; menjadi fondasi bagi Bab 13–15. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengonfigurasi setiap perubahan status normal menjadi alarm berbunyi sehingga operator kehilangan kepekaan (alarm fatigue).</p>

  </details>

  <details>
  <summary><h3>B. Sepuluh Tahap Siklus Hidup Manajemen Alarm ISA-18.2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan kerja pengelolaan alarm dari penyusunan filsafat awal hingga pemantauan kinerja dan manajemen perubahan.</p>

  <h4>Poin bahasan</h4>
  <p>Siklus hidup: Philosophy → Identification → Rationalization → Detailed Design → Implementation → Operation → Maintenance → Monitoring &amp; Assessment → Management of Change → Audit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan 4 kelompok kerja praktis: Perancangan Sistem (A–E), Operasi &amp; Rawat (F–G), Evaluasi Kinerja (H), dan Perbaikan Berkelanjutan (I–J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun dokumen Alarm Philosophy sebelum mengubah satu pun titik alarm; 2) jalankan rasionalisasi untuk tiap alarm; 3) pantau KPI bulanan sebagai dasar MOC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik baru menyelesaikan tahap Philosophy dan Rationalization untuk 320 alarm sebelum pemrograman SCADA dimulai, mencegah pembuatan alarm duplikat sejak awal. Latihan: urutkan tahapan (Monitoring, Rationalization, Philosophy, Implementation, Audit) sesuai urutan logis ISA-18.2.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan tahapan untuk konteks buku SCADA; prosedur rinci per sub-klausul merujuk standar asli.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12A; mengarahkan pembahasan Bab 13 (rasionalisasi) dan Bab 15 (KPI). Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan pemrograman setpoint alarm di PLC/SCADA tanpa menyusun Alarm Philosophy terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Komponen Utama Dokumen Alarm Philosophy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan isi pokok dokumen filosofi alarm pabrik sebagai acuan seragam lintas departemen operasi, pemeliharaan, dan rekayasa.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi alarm, matriks prioritas (konsekuensi × waktu respons), target KPI kinerja, aturan penekanan/shelving, prosedur serah terima shift, dan tanggung jawab persetujuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target kinerja dasar pabrik stabil (acuan ISA-18.2): ~150 alarm/hari (sangat mungkin diterima), ~300 alarm/hari (maksimum terkelola) per konsol operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan jumlah prioritas baku (umumnya 3–4 tingkat); 2) sepakati konsekuensi tiap tingkat; 3) tanda tangani dokumen bersama oleh Manajer Produksi, K3, dan Rekayasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam dokumen Philosophy pabrik kimia, ditetapkan hanya 3 prioritas operasi (P1 Kritis ≤ 5% total alarm, P2 Tinggi ~15%, P3 Sedang ~80%) dengan batas ≤ 6 alarm/jam rata-rata. Latihan: sebutkan 4 bagian wajib yang harus ada pada Alarm Philosophy pabrik Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun draf dokumen lengkap spesifik satu perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12B; menjadi masukan matriks prioritas di Bab 13B. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun Alarm Philosophy di atas kertas tanpa melibatkan operator senior yang sehari-hari memantau layar.</p>

  </details>

  <details>
  <summary><h3>D. Dampak Alarm Fatigue dan Insiden Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana banjir alarm dan alarm palsu menurunkan kewaspadaan operator serta memicu kegagalan respons saat situasi kritis.</p>

  <h4>Poin bahasan</h4>
  <p>Alarm nuisance (chattering, fleeting, stale), beban kerja kognitif berlebih saat gangguan besar (plant upset), serta kebiasaan menekan Acknowledge tanpa membaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju beban batas manusia (ISA-18.2): ~1 alarm/10 menit (dapat diterima) dan ~2 alarm/10 menit (maksimum terkelola rata-rata).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rata-rata alarm per 10 menit dari data Alarm History 1 minggu; 2) tandai alarm penyumbang frekuensi tertinggi (top-10 bad actors); 3) prioritaskan perbaikan pada 10 alarm tersebut terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman 1 minggu menunjukkan 2.520 alarm (360 alarm/hari = 15 alarm/jam = 2,5 alarm/10 menit), melampaui batas maksimum terkelola (2/10 menit) akibat 3 sensor chattering. Latihan: hitung rata-rata alarm per hari, per jam, dan per 10 menit bila tercatat 1.008 alarm dalam 7 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas studi kasus kecelakaan historis spesifik secara hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12C; memotivasi analisis alarm pengganggu pada Bab 14–15. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan operator karena 'kurang teliti' padahal sistem membanjiri layar dengan ratusan alarm tidak relevan per shift.</p>

  </details>

  <details>
  <summary><h3>E. Batas Antara Alarm Proses SCADA dan Sistem Keselamatan (SIS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan pemisahan independensi antara alarm operasi di SCADA dan fungsi proteksi otomatis (Safety Instrumented System / ESD).</p>

  <h4>Poin bahasan</h4>
  <p>Alarm SCADA sebagai lapis mitigasi yang bergantung pada respons manusia (human-in-the-loop) vs SIS yang bertindak otomatis tanpa menunggu operator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan desain dasar: sistem keselamatan SIL/ESD tetap bekerja penuh walaupun layar SCADA, server, atau jaringan Ethernet kontrol mati total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan sensor dan logika ESD dari jalur alarm SCADA bila tingkat risiko menuntut independensi; 2) tampilkan status trip ESD di SCADA hanya sebagai informasi baca-saja; 3) hindari menyalin ulang seluruh pesan ESD sebagai alarm yang bisa di-shelve.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika tekanan boiler melewati batas bahaya 12 bar, relai/PLC keselamatan SIS otomatis menutup katup bahan bakar terlepas dari status SCADA; SCADA hanya menampilkan notifikasi 'ESD Trip Aktif' untuk investigasi. Latihan: jelaskan mengapa operator tidak boleh diberi tombol 'Bypass ESD' pada layar HMI biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan SIL/PFDavg sistem instrumentasi keselamatan IEC 61511.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A dan 12A; menutup pengantar ISA-18.2 sebelum rasionalisasi (Bab 13). Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan jalur sensor tunggal untuk pembacaan SCADA sekaligus proteksi darurat yang seharusnya independen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Identifikasi, Rasionalisasi, dan Penetapan Prioritas Alarm</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur sistematis menilai setiap kandidat alarm agar hanya alarm valid dengan prioritas terukur yang masuk ke sistem.</p>

  <details>
  <summary><h3>A. Daftar Master Alarm Database (MADB) dan Atribut Wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur basis data induk alarm (Master Alarm Database) sebagai satu-satunya rujukan resmi parameter alarm pabrik.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom inti MADB: Tag, Kondisi (HI/LO/TRIP), Setpoint, Deadband, On/Off Delay, Prioritas, Konsekuensi jika diabaikan, Penyebab mungkin, Tindakan korektif operator, dan Batas waktu respons.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan dokumentasi: 100% alarm aktif di SCADA harus memiliki entri padanan yang terverifikasi di MADB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan seluruh daftar alarm eksisting dari PLC dan SCADA; 2) isi kolom penyebab, konsekuensi, dan tindakan operator bersama tim lintas fungsi; 3) kunci MADB sebagai dasar konfigurasi dan audit MOC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Entri MADB 'PT-201 HI' (8,0 bar): Konsekuensi = katup pelepas terbuka; Waktu respons = 5 menit; Tindakan = periksa bukaan PCV-201 dan kurangi umpan uap. Latihan: lengkapi 6 atribut MADB untuk alarm 'Level Tangki Kimia Rendah (LT-105 LO)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi perangkat lunak MADB komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12B; digunakan pada penentuan prioritas di Bab 13B. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan setpoint alarm hanya mengikuti nilai bawaan vendor tanpa mencatat alasan teknis atau konsekuensinya di MADB.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Prioritas Alarm: Konsekuensi dan Waktu Respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tingkat prioritas alarm secara objektif berdasarkan tingkat keparahan dampak dan urgensi waktu respons operator.</p>

  <h4>Poin bahasan</h4>
  <p>Dua sumbu matriks: Tingkat Keparahan (Keselamatan, Lingkungan, Aset/Produksi) dan Waktu Tersedia untuk Bertindak (Maximum Time to Respond / MTTR).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh matriks 3×3: Konsekuensi Berat + MTTR &lt; 10 min → P1 (Kritis); Konsekuensi Sedang atau MTTR 10–30 min → P2 (Tinggi); Konsekuensi Ringan/MTTR &gt; 30 min → P3 (Sedang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan dampak terburuk jika alarm diabaikan; 2) perkirakan waktu realistis dari alarm menyala hingga konsekuensi terjadi; 3) petakan ke sel matriks; 4) periksa distribusi total agar P1 tetap sedikit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu bantalan pompa naik dengan waktu menuju kerusakan 45 menit (dampak aset sedang) → P3 (Sedang); tekanan reaktor melampaui batas dengan waktu menuju buka PSV 4 menit (dampak keselamatan berat) → P1 (Kritis). Latihan: tentukan prioritas alarm bila waktu menuju luapan tangki air bersih (dampak lingkungan ringan) adalah 20 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penilaian risiko kuantitatif QRA.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13A; selaras dengan target distribusi prioritas di Bab 13C. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi label 'P1 Kritis' kepada hampir semua alarm karena semua pihak merasa peralatannya paling penting.</p>

  </details>

  <details>
  <summary><h3>C. Target Distribusi Prioritas (P1, P2, P3) yang Sehat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keseimbangan komposisi prioritas seluruh sistem alarm agar operator mudah membedakan alarm darurat sesungguhnya.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip piramida prioritas: alarm prioritas tertinggi paling jarang, prioritas terendah paling banyak; perbandingan dengan patokan industri ISA-18.2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target proporsi distribusi konfigurasi (ISA-18.2): P1/Kritis ~5% (atau ≤ 5%), P2/Tinggi ~15%, P3/Sedang ~80%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung persentase jumlah alarm per tingkat prioritas dari MADB: %P_i = (N_i / N_total) × 100%; 2) jika P1 &gt; 10%, lakukan rasionalisasi ulang untuk menurunkan alarm yang tidak benar-benar kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik memiliki 400 alarm dengan rincian P1 = 18 (4,5%), P2 = 62 (15,5%), P3 = 320 (80,0%) — memenuhi pola piramida sehat. Latihan: evaluasi sistem dengan 250 alarm yang memiliki P1 = 80, P2 = 90, P3 = 80, dan jelaskan dampaknya bagi operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan satu angka mati; proporsi bisa disesuaikan pada unit sangat berisiko bila terdokumentasi di Alarm Philosophy.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13B; berlanjut ke pemilihan setpoint alarm di Bab 13D. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan komposisi prioritas terbalik (P1 lebih banyak dari P3) sehingga pembeda urgensi runtuh saat gangguan terjadi.</p>

  </details>

  <details>
  <summary><h3>D. Penentuan Setpoint Alarm Berdasarkan Batas Operasi dan Waktu Respons</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi setpoint alarm (L, H, LL, HH) di antara rentang operasi normal dan batas desain/trip keselamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan antara rentang normal, batas alarm H/L, laju perubahan maksimum proses (r_max), waktu respons operator (t_resp), serta batas trip/desain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk alarm naik (H): SP_H ≤ Y_trip − r_max · t_resp; pastikan juga SP_H di luar pita normal (SP_H &gt; Y_norm,max + margin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas trip/kerusakan Y_trip; 2) ukur laju perubahan maksimum r_max saat gangguan; 3) tetapkan t_resp realistis; 4) hitung SP_H dan periksa jarak dari noise operasi normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tangki 100% penuh memicu luapan (Y_trip = 95%), laju isi maksimum r_max = 1,5%/menit, dan operator butuh t_resp = 10 menit untuk menutup katup → SP_H ≤ 95 − (1,5 × 10) = 80%. Latihan: hitung batas atas SP_H bila Y_trip = 90 °C, r_max = 2 °C/menit, dan t_resp = 6 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kalkulasi proses dinamis atau simulasi termal reaktor kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13C; diimplementasikan bersama deadband &amp; delay di Bab 14. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh setpoint alarm H tepat menempel pada batas atas operasi normal sehingga alarm sering menyala saat fluktuasi kecil.</p>

  </details>

  <details>
  <summary><h3>E. Eliminasi Alarm Duplikat, Tidak Bermanfaat, dan Alarm Mode Diam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membersihkan daftar alarm dari alarm ganda yang memicu pesan kembar untuk satu gangguan yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Gejala alarm duplikat (satu pompa trip memicu 4 alarm sekaligus: FLT, Stop, Flow Low, Current Zero), alarm selalu aktif saat unit berhenti (standing alarm), dan penghapusan aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target pengurangan umum pada proyek rasionalisasi sistem lama: penurunan 20–50% alarm tidak relevan/duplikat tanpa mengorbankan keselamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan alarm yang selalu muncul bersamaan (selisih &lt; 5 s) dari riwayat; 2) pertahankan alarm akar penyebab (root cause) atau prioritas tertinggi; 3) alihkan alarm akibat tidak terpakai ke status Event atau penekanan otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pompa P-101 trip, SCADA menampilkan alarm 'P-101 Fault' (akar), lalu 'Aliran Rendah' dan 'Tekanan Rendah' ikut menyala. Tim merasionalisasi agar saat status P-101 = OFF, kedua alarm hilir ditekan otomatis oleh kondisi status pompa. Latihan: identifikasi mana akar penyebab dan mana alarm turunan dari kejadian listrik panel motor padam.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan logika penekanan status dibahas lebih teknis di Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13D; berlanjut ke penyetelan parameter sinyal di Bab 14. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan 50 alarm 'Standing Alarm' menyala permanen selama berminggu-minggu pada unit yang sedang idle/perbaikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perancangan Parameter Alarm: Deadband, Delay, dan Penekanan Status</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik penyetelan parameter alarm untuk melenyapkan alarm bergetar (chattering) dan alarm sesaat (fleeting) tanpa memperlambat deteksi bahaya nyata.</p>

  <details>
  <summary><h3>A. Penyetelan Hysteresis / Deadband pada Alarm Analog</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan celah balik (deadband) yang mencegah alarm berbunyi hidup-mati berulang kali ketika sinyal PV berfluktuasi tepat di sekitar setpoint.</p>

  <h4>Poin bahasan</h4>
  <p>Hysteresis alarm naik (aktif saat PV ≥ SP_H, pulih saat PV ≤ SP_H − DB); hysteresis alarm turun (aktif saat PV ≤ SP_L, pulih saat PV ≥ SP_L + DB).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis deadband alarm (persentase span, acuan praktik industri): level/aliran 2–5%, suhu 0,5–2%, tekanan 1–3%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati amplitudo noise puncak-ke-puncak saat sinyal di dekat setpoint; 2) setel DB lebih besar dari noise tersebut; 3) verifikasi bahwa nilai DB tidak terlalu lebar hingga alarm gagal kembali normal (sticky).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alarm suhu tinggi SP_H = 80 °C (span 0–100 °C) disetel deadband 2% (DB = 2 °C). Alarm aktif saat PV ≥ 80 °C dan baru kembali normal saat PV ≤ 78 °C. Latihan: tentukan ambang aktif dan ambang pulih untuk alarm tekanan rendah SP_L = 4,0 bar (span 0–10 bar) dengan deadband 3%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian komparator perangkat keras Schmitt trigger.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8C dan 13D; dipasangkan dengan timer delay di Bab 14B. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel deadband = 0 sehingga setiap derau kecil ±0,1 °C di sekitar setpoint memicu puluhan alarm per menit.</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan On-Delay dan Off-Delay untuk Meredam Alarm Sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tunda waktu hidup (on-delay) dan pulih (off-delay) agar lonjakan transien singkat tidak menimbulkan alarm palsu.</p>

  <h4>Poin bahasan</h4>
  <p>On-delay (t_on): sinyal wajib melampaui setpoint terus-menerus selama t_on sebelum alarm aktif. Off-delay (t_off): sinyal wajib kembali normal selama t_off sebelum alarm dinyatakan pulih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panduan waktu t_on tipikal (disesuaikan MTTR): aliran/tekanan 5–15 s; level tangki 10–30 s; suhu lambat 15–60 s; proteksi mekanis cepat 0–2 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan t_on jauh lebih kecil dari waktu respons operator (t_on ≤ 0,1 · MTTR); 2) pakai t_on untuk meredam lonjakan start motor (inrush/water hammer); 3) pakai t_off untuk mencegah alarm berkedip pulih-aktif berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pompa dinyalakan, aliran melonjak sebentar melewati batas lalu stabil dalam 3 detik. Dengan t_on = 8 s (MTTR = 5 menit → batas 30 s), alarm palsu start teredam tanpa mengorbankan keselamatan. Latihan: hitung batas aman maksimum t_on bila MTTR suatu alarm adalah 2 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan filter sinyal analog di sisi instrumen lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14A; berlanjut ke penekanan alarm berbasis status di Bab 14C. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang on-delay 120 detik pada alarm tekanan berlebih kritis yang seharusnya ditangani dalam waktu 1 menit.</p>

  </details>

  <details>
  <summary><h3>C. Penekanan Alarm Berbasis Status Operasi (State-Based Suppression)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang logika penekanan alarm otomatis saat peralatan sedang berhenti, dalam masa pemanasan (startup), atau perawatan.</p>

  <h4>Poin bahasan</h4>
  <p>Kategori penekanan terdesain (designed suppression): state-based (Start/Stop/Run/Standby/CIP), mode-based, dan pemeliharaan (Out-of-Service).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aman: setiap kondisi penekanan wajib terdokumentasi di MADB dan terlihat statusnya pada layar Ringkasan Penekanan (Suppressed Alarm Summary).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi mode peralatan (Off, Starting, Running, Stopping); 2) tekan alarm 'Flow Low' hanya saat mode ≠ Running; 3) aktifkan kembali alarm secara otomatis segera setelah periode stabilisasi startup selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika unit boiler mati untuk pembersihan, alarm 'Tekanan Uap Rendah' dan 'Aliran Air Umpan Rendah' otomatis ditekan oleh status `BLR_STATE == OFF`, sehingga layar tetap bersih bagi alarm unit lain yang sedang aktif. Latihan: tentukan mode mana saja di mana alarm 'Suplai Udara Rendah' pada mesin kemas boleh ditekan otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi kode interlocking PLC dirujuk ke Buku 14–18.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13E dan 14B; berbeda dari shelving manual operator di Bab 6D. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan alarm tanpa menampilkan indikator bahwa penekanan sedang aktif sehingga operator mengira unit sedang sehat penuh.</p>

  </details>

  <details>
  <summary><h3>D. Pencegahan Alarm Chattering, Fleeting, dan Stale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis tiga jenis alarm pengganggu paling umum dari log historis serta memilih tindakan perbaikan teknis yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Chattering (aktif-pulih ≥ 3 kali dalam 1 menit), Fleeting (aktif sesaat lalu pulih sebelum sempat ditindaklanjuti), dan Stale (tetap aktif &gt; 24 jam tanpa berubah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang diagnostik ISA-18.2: Chattering ≥ 3 kejadian/menit pada satu tag; Stale = durasi aktif ≥ 24 jam berturut-turut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak Alarm History 7–30 hari; 2) saring tag dengan frekuensi tertinggi (chattering), durasi terpendek (fleeting), dan durasi terlama (stale); 3) terapkan perbaikan berurutan: cek sensor fisik → atur deadband/delay → rasionalisasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tag 'FT-102_LO' menyala-padam 42 kali dalam 10 menit (chattering); pemeriksaan menunjukkan katup kontrol berosilasi dan deadband = 0,2%. Setelah perbaikan aktuator dan menaikkan deadband ke 3%, kejadian turun menjadi 0. Latihan: pasangkan masalah (a) sensor rusak selalu 100%, (b) gelembung udara lewat pipa 2 detik, (c) sinyal bergetar di setpoint dengan solusinya (cek/OOS, on-delay, deadband).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan perangkat keras katup atau penalaan PID mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14A–14C; menjadi metrik utama KPI Bab 15. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menambah timer delay sangat besar untuk menutupi katup kontrol atau sensor lapangan yang sebenarnya sedang rusak.</p>

  </details>

  <details>
  <summary><h3>E. Desain Audio Alarm, Pembedaan Nada, dan Aksesibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tanda bunyi alarm yang mudah dibedakan antar tingkat prioritas tanpa menimbulkan kebisingan melelahkan di ruang kendali.</p>

  <h4>Poin bahasan</h4>
  <p>Pola nada unik per prioritas (mis. P1 = nada cepat berulang tegas, P2 = nada sedang intermiten, P3 = bunyi tunggal pendek), volume terukur, dan kombinasi audio + visual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan desain dasar: jumlah pola bunyi berbeda yang mudah dikenali manusia secara andal ≤ 3–4 pola.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan bunyi singkat jelas untuk P3 agar tidak menyela konsentrasi; 2) batasi nada nyaring berkelanjutan hanya untuk P1; 3) pastikan tombol Silence selalu terjangkau dan hanya membisukan suara tanpa mengakui alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat terjadi gangguan pipa, bunyi tunggal 'ting' menandai peringatan P3, sementara nada dua-ketuk tegas berulang segera menarik perhatian operator ke alarm P1 'Tekanan Boiler HH'. Latihan: jelaskan risiko jika alarm P1, P2, dan P3 memakai berkas suara sirine yang sama persis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar akustik ruangan dB bangunan fisik (milik rumpun K3).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6C dan 14D; melengkapi kesiapan respons operator di Bab 15. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur volume bunyi horn alarm maksimal sepanjang waktu sehingga operator terpaksa mencabut kabel speaker monitor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Respons Operator, Pengendalian Banjir Alarm, dan KPI Kinerja Alarm</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan tata cara operator merespons kondisi abnormal, mengatasi banjir alarm (alarm flood), dan mengukur kesehatan sistem alarm secara kuantitatif.</p>

  <details>
  <summary><h3>A. Prosedur Respons Operator Empat Langkah Saat Alarm Aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan alur kerja operator dari deteksi bunyi alarm hingga verifikasi pemulihan proses.</p>

  <h4>Poin bahasan</h4>
  <p>Empat langkah: (1) Deteksi &amp; Bisukan suara (Silence), (2) Kenali konteks &amp; Akui (Acknowledge), (3) Tindakan korektif sesuai SOP/MADB, (4) Verifikasi proses kembali normal dan catat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target pemrosesan rata-rata operator: fokus pada prioritas P1 terlebih dahulu, lalu P2, lalu P3 secara berurutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa Alarm Banner dan tren variabel terkait; 2) silangkan dengan status alat di layar Level 2/3; 3) jalankan tindakan korektif terukur; 4) pantau tren hingga melewati titik pulih deadband.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alarm P2 'Level Tangki Umpan Rendah (25%)' menyala. Operator menekan Silence, membuka tren level, melihat pompa masuk B-02 masih mati, menekan Ack, lalu menyalakan pompa B-02 dari faceplate dan memverifikasi tren naik melewati 28%. Latihan: jelaskan kesalahan yang terjadi bila operator langsung menekan Ack lalu menutup layar tanpa memeriksa tren.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan SOP darurat keselamatan pabrik atau prosedur pemadaman kebakaran.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14E; terhubung ke manajemen banjir alarm di Bab 15B. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penekanan tombol Acknowledge berarti masalah proses sudah selesai diatasi.</p>

  </details>

  <details>
  <summary><h3>B. Definisi dan Strategi Menghadapi Banjir Alarm (Alarm Flood)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi alarm flood secara kuantitatif dan menerapkan teknik pengendalian beban saat gangguan besar melanda.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi alarm flood ISA-18.2: &gt; 10 alarm dalam 10 menit per konsol operator; baru dianggap berakhir ketika turun ke &lt; 5 alarm dalam 10 menit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator banjir: N_10m &gt; 10 alarm/10 min; Persentase waktu dalam banjir (% time in flood) target ideal &lt; 1% dari total jam operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Saat alarm flood terjadi, saring tampilan sementara hanya untuk prioritas P1 &amp; P2; 2) cari alarm pertama (first-out / root cause) pada layar riwayat; 3) jalankan prosedur pengamanan unit sesuai SOP plant upset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan listrik singkat menyebabkan 28 alarm masuk dalam 10 menit (alarm flood aktif). Operator memfilter ke P1/P2 sehingga langsung melihat 2 alarm utama 'Kompresor Udara Trip' dan fokus memulihkannya. Latihan: hitung apakah 360 menit dalam kondisi banjir selama satu bulan (43.200 menit) memenuhi target &lt; 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain sistem kontrol lanjutan untuk meredam gangguan proses fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 15A; berlanjut ke perhitungan KPI kinerja alarm di Bab 15C. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha menanggapi alarm satu per satu dari baris terbawah saat 30 alarm meluap bersamaan tanpa menyaring prioritas.</p>

  </details>

  <details>
  <summary><h3>C. Metrik dan KPI Kinerja Alarm Berbasis ANSI/ISA-18.2-2016</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung KPI utama sistem alarm untuk memantau keberhasilan program rasionalisasi secara berkala.</p>

  <h4>Poin bahasan</h4>
  <p>KPI inti: rata-rata alarm per hari/jam/10 menit, % waktu dalam flood, jumlah Top-10 bad actors (% kontribusi terhadap total alarm), % alarm stale (&gt; 24 jam), dan % distribusi prioritas aktual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Benchmark ISA-18.2: ≤ 150 alarm/hari (sangat baik), ≤ 300 alarm/hari (batas terkelola); Top-10 bad actors &lt; 5% total alarm; Standing/stale alarm &lt; 5 per konsol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil data log alarm 30 hari; 2) hitung seluruh 5 KPI inti; 3) bandingkan dengan benchmark ISA-18.2; 4) sajikan pada laporan kinerja bulanan untuk memicu tiket perbaikan MOC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 30 hari tercatat 4.200 alarm (140 alarm/hari → Sangat Baik), waktu flood 180 menit/43.200 menit = 0,42% (&lt; 1% → Lulus), namun 10 alarm teratas menyumbang 950 alarm (22,6% &gt; 5% → Perlu Rasionalisasi). Latihan: hitung rata-rata alarm/hari dan % kontribusi Top-10 bila total 30 hari = 9.000 alarm dan Top-10 = 1.800 alarm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas integrasi dashboard KPI ke sistem ERP/BI enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 15B; digunakan ulang pada audit berkelanjutan di Bab 22. Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menilai kinerja alarm dari rata-rata harian sambil mengabaikan lonjakan banjir alarm di jam-jam tertentu.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Top-10 Bad Actors dan Tindakan Perbaikan Berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sepuluh tag penyumbang alarm terbanyak menggunakan diagram Pareto dan menyusun rencana koreksi terukur.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip Pareto (sering 20% tag menyumbang &gt; 60–80% total alarm), klasifikasi akar masalah (instrumen rusak, setelan deadband/delay kurang, kendali berosilasi, prosedur).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi kumulatif: C_10 = (Σ N_top10 / N_total) × 100%; target pasca-perbaikan C_10 turun signifikan menuju &lt; 5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan tag dari frekuensi tertinggi ke terendah; 2) ambil 10 teratas; 3) investigasi satu per satu di lapangan &amp; program; 4) terapkan revisi lewat MOC dan verifikasi penurunan pada bulan berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tag 'LIC-301_HI' menyumbang 420 dari 2.100 alarm bulanan (20%). Investigasi mengungkap katup kuras tersumbat parsial; setelah dibersihkan dan deadband disetel 2%, bulan berikutnya turun ke 4 alarm. Latihan: sebutkan 3 langkah verifikasi sebelum mengubah setpoint atau delay sebuah tag bad actor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemeliharaan prediktif getaran atau ultrasonik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 15C; berlanjut ke serah terima shift di Bab 15E. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan permanen alarm bad actor agar grafik KPI terlihat bagus tanpa memperbaiki kerusakan proses sebenarnya.</p>

  </details>

  <details>
  <summary><h3>E. Serah Terima Shift Terkait Alarm Aktif, Shelved, dan Bypass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa serah terima shift sehingga tidak ada kondisi abnormal atau penguncian yang terlupakan lintas pergantian tim.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan wajib serah terima: alarm aktif bertahan (standing), alarm sedang di-shelve beserta sisa waktunya, status Out-of-Service/bypass, dan catatan gangguan shift.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target: 100% status bypass dan shelved dibacakan dan ditandatangani (digital atau logbook) oleh operator shift lama dan shift baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buka halaman Alarm Summary, Shelved, dan Suppressed menjelang akhir shift; 2) catat alasan dan nomor tiket pemeliharaan tiap item; 3) tinjau ulang secara singkat dalam rapat serah terima 10 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Shift pagi menyerahkan catatan: '1 alarm shelved (PT-104 cadangan, tiket #412, kedaluwarsa 19:00) dan 1 bypass pompa cadangan sedang uji'. Shift sore langsung memantau jadwal kedaluwarsa pukul 19:00. Latihan: buat 4 item cek serah terima wajib untuk sistem alarm area utilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format laporan produksi keuangan shift.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6D dan 15D; menjadi jembatan ke Bab 16–17 (historian &amp; pelaporan). Sumber: ANSI/ISA-18.2-2016.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan serah terima lisan singkat ('aman semua') tanpa membuka daftar alarm shelved dan standing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Historian: Akuisisi Deret Waktu, Kompresi, dan Retensi Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara historian industri menyimpan jutaan sampel data proses secara efisien, menjaga ketepatan waktu, dan menetapkan kebijakan retensi jangka panjang.</p>

  <details>
  <summary><h3>A. Perbedaan Process Historian dan Basis Data Relasional (SQL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur basis data deret waktu khusus industri (historian) dengan basis data tabel relasional konvensional.</p>

  <h4>Poin bahasan</h4>
  <p>Optimasi tulis/baca deret waktu berkecepatan tinggi, kompresi bawaan, stempel waktu sub-detik, flag kualitas, serta perbedaan beban penyimpanan terhadap SQL biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh laju tulis: 10.000 tag × 1 sampel/s = 864.000.000 baris/hari; historian menanganinya dengan efisiensi ruang 5–20× lebih baik dari tabel SQL mentah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan historian untuk menyimpan data sensor deret waktu (analog/diskrit kontinu); 2) gunakan SQL relasional untuk metadata resep, data batch terstruktur, atau laporan akhir shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyimpan 5.000 tag suhu/tekanan tiap 1 detik dalam 1 tahun menghasilkan ~157 miliar sampel; historian dengan kompresi memampatkannya menjadi beberapa puluhan gigabita, jauh lebih ringkas dan cepat di-query dibanding SQL standar. Latihan: pilih media penyimpanan yang tepat (Historian atau SQL) untuk (a) rekaman tekanan pompa tiap detik dan (b) daftar nama operator beserta izin RBAC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas instalasi atau administrasi internal produk SQL/historian komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5A dan 8E; menjadi fondasi bagi Bab 16B–16E. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh data sensor analog kecepatan tinggi langsung ke tabel Microsoft Access atau SQL tanpa indeks maupun kompresi.</p>

  </details>

  <details>
  <summary><h3>B. Kompresi Exception Deviation dan Swinging Door Trending</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja dua tahap penyaringan historian (exception test di kolektor dan kompresi swinging door di arsip) agar ruang disk hemat tanpa menghilangkan puncak penting.</p>

  <h4>Poin bahasan</h4>
  <p>Exception deviation (mirip deadband RBE di sisi kolektor), swinging door compression (menyimpan hanya titik perubahan kemiringan garis di dalam koridor toleransi ±ε), dan batas max time.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kompresi tipikal: exception dev ≈ 0,1–0,5% span; compression dev (ε) ≈ 0,2–1,0% span; CompMax = 1–8 jam (memaksa simpan 1 titik periodik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan exception dev sedikit di atas noise sensor; 2) tetapkan compression dev sesuai kebutuhan akurasi grafik/laporan; 3) hindari mengaktifkan kompresi pada totalizer/penghitung produk atau sinyal penting uji kepatuhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal tekanan stabil pada 6,00 ± 0,02 bar selama 1 jam; dengan ε = 0,05 bar (0,5% dari 10 bar), dari 3.600 sampel masuk hanya 2–3 titik yang benar-benar ditulis ke disk arsip (penghematan &gt; 99%). Latihan: jelaskan mengapa kompresi swinging door sebaiknya dimatikan pada tag totalizer meteran energi bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bukti matematis penuh algoritma koridor sudut geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8C dan 16A; mendukung perhitungan kapasitas disk di Bab 16C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kompresi terlalu agresif (ε = 5%) pada variabel mutu kritis sehingga lonjakan singkat penting hilang selamanya dari arsip.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan Kapasitas Penyimpanan dan Rasio Kompresi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir kebutuhan kapasitas ruang disk server historian berdasarkan jumlah tag, laju simpan, ukuran sampel, dan rasio kompresi.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus kapasitas tahunan mentah vs terkompresi, ruang overhead indeks/CAD, serta margin pertumbuhan jumlah tag 3–5 tahun ke depan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_raw = N_tag × (31.536.000 / Δt_s) × B_sample; M_comp = M_raw / CR (CR = rasio kompresi, mis. 5–15); M_plan = 1,5 × M_comp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan tag berdasarkan laju sampel (mis. 1 s, 5 s, 60 s); 2) hitung M_raw tiap kelompok; 3) bagi dengan CR konservatif (mis. 5); 4) kalikan 1,5 untuk cadangan pertumbuhan dan indeks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 1.000 tag pada Δt_s = 1 s, B_sample = 8 byte → M_raw = 252,3 GB/tahun. Dengan CR konservatif = 8 → M_comp = 31,5 GB/tahun, dan cadangan 5 tahun (+50% margin) = 236,5 GB. Latihan: hitung M_raw dan M_comp untuk 500 tag dengan Δt_s = 2 s, B_sample = 12 byte, dan CR = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka CR aktual bergantung pada dinamika proses pabrik (proses stabil memberi CR lebih tinggi).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16B; berlanjut ke kebijakan retensi dan pengarsipan di Bab 16D. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kebutuhan disk hanya dari rata-rata 1 hari tenang tanpa memasukkan faktor keamanan untuk saat proses sering bergejolak.</p>

  </details>

  <details>
  <summary><h3>D. Kebijakan Retensi, Pengarsipan (Tiering), dan Backup Historian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan masa simpan aktif (hot/online) versus arsip dingin (cold/offline) agar biaya penyimpanan terkendali dan kepatuhan regulasi terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <p>Retensi online cepat (mis. 1–2 tahun di SSD/HDD server utama), arsip offline/NAS (3–10 tahun), serta sinkronisasi pencadangan mingguan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengambilan data agregasi: untuk data &gt; 1 tahun, gunakan ringkasan rata-rata/min/maks per menit atau jam guna mempercepat pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa persyaratan hukum/mutu industri atas lama penyimpanan data; 2) pisahkan partisi arsip historian dari partisi sistem operasi; 3) jadwalkan pemantauan sisa ruang disk dengan alarm di 80% dan 90% penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik menetapkan retensi online 2 tahun (resolusi penuh) di RAID server utama dan memindahkan arsip tahun ke-3 sampai ke-7 ke server penyimpanan terpisah. Alarm peringatan disk menyala pada pemakaian 80%. Latihan: susun strategi retensi 3 tingkat (Online, Nearline, Cold Backup) untuk data produksi 5 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi kepatuhan spesifik farmasi/pangan lintas negara secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16C; melengkapi kebijakan backup Bab 11D. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan partisi disk historian terisi hingga 100% sehingga pencatatan data produksi berhenti diam-diam tanpa alarm.</p>

  </details>

  <details>
  <summary><h3>E. Integritas Data Historian, Stempel Waktu, dan Mode Interpolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan pembacaan data mentah, interpolasi linier, dan step-plot (tangga) saat mengambil nilai dari historian.</p>

  <h4>Poin bahasan</h4>
  <p>Interpolasi linier (cocok untuk variabel analog kontinu: suhu, tekanan) vs stepped/last-value (cocok untuk status diskrit motor 0/1 atau setpoint), serta dampak nilai kualitas Bad pada agregasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata berbobot waktu (time-weighted average): x_tw = [Σ x_i · Δt_i] / Σ Δt_i (wajib dipakai pada data terkompresi/interval tidak rata, bukan rata-rata aritmatika biasa!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu pilih rata-rata berbobot waktu untuk variabel analog terkompresi; 2) matikan interpolasi pada tag diskrit/status; 3) kecualikan interval berstatus kualitas Bad atau beri tanda %GoodData di laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu berada di 100 °C selama 55 menit dan 20 °C selama 5 menit. Rata-rata aritmatika salah = (100+20)/2 = 60 °C; rata-rata berbobot waktu benar = (100×55 + 20×5)/60 = 93,3 °C. Latihan: hitung x_tw jika tekanan 4 bar bertahan 40 menit dan 7 bar bertahan 20 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode interpolasi statistik spline tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16B; menjadi dasar penyusunan laporan produksi akurat di Bab 17. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata produksi harian menggunakan fungsi AVERAGE biasa pada data historian terkompresi yang selang waktunya tidak seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pelaporan Produksi, Log Shift, dan Ekspor Data ke Lapisan Atas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan laporan otomatis produksi, ringkasan kinerja shift, dan jalur pertukaran data aman dari historian ke lapisan manajemen.</p>

  <details>
  <summary><h3>A. Desain Laporan Produksi Harian dan Per-Shift</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang struktur laporan produksi standar yang ringkas, mudah diverifikasi, dan terhubung langsung ke data historian.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas shift/tanggal, total output produksi, waktu operasi vs waktu henti (downtime), konsumsi energi/bahan, KPI alarm, serta anomali kualitas/bypass.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi neraca waktu shift: T_shift = T_run + T_idle + T_down (contoh: 480 menit = 8 jam penuh tanpa celah tak terjelaskan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan penerima laporan (supervisor, pemeliharaan, mutu); 2) batasi halaman utama menjadi 1 halaman ringkas; 3) tampilkan penanda %DataGood pada setiap totalizer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan Shift Pagi (07:00–15:00 = 480 min) mencatat T_run = 420 min, T_idle = 25 min, T_down = 35 min (jumlah tepat 480 min) dengan produksi 18,4 ton dan %DataGood = 100%. Latihan: periksa keabsahan laporan 8 jam jika tercatat T_run = 400 min, T_idle = 40 min, dan T_down = 25 min.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan dashboard analitik Business Intelligence (BI) korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10C dan 16E; menjadi acuan laporan otomatis di Bab 17B. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghasilkan laporan Excel 15 halaman penuh angka mentah per menit sehingga tidak ada supervisor yang membacanya.</p>

  </details>

  <details>
  <summary><h3>B. Otomasi Penjadwalan dan Distribusi Laporan (PDF/CSV)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pemicu waktu pembuatan laporan otomatis pasca-pergantian shift beserta mekanisme verifikasi keberhasilan pengiriman.</p>

  <h4>Poin bahasan</h4>
  <p>Penjadwalan otomatis (harian, mingguan, bulanan), penamaan berkas standar (`Laporan_&lt;Area&gt;_&lt;YYYYMMDD&gt;_&lt;Shift&gt;.pdf`), dan folder arsip terkontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jeda aman pasca-shift: jadwalkan pembuatan laporan 5–15 menit setelah akhir shift (mis. pukul 07:10) agar seluruh data buffer store-and-forward selesai masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan format baca-saja (PDF) untuk arsip resmi dan CSV untuk olahan lanjut; 2) atur log status pengiriman otomatis; 3) sediakan tombol 'Regenerate' bagi supervisor bila ada koreksi data terlambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Shift malam berakhir pukul 07:00; mesin laporan berjalan pukul 07:10 sehingga data dari RTU yang sempat mengalami jeda 2 menit tetap tercatat utuh. Latihan: sebutkan 3 risiko jika laporan bulanan dibuat otomatis pada pukul 23:59:00 di malam terakhir bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi server email korporat atau layanan cloud penyimpanan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 17A; terhubung ke audit integritas data di Bab 17D. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pembuatan laporan tepat detik 00:00 saat data akhir shift dari perangkat jarak jauh belum selesai terkirim.</p>

  </details>

  <details>
  <summary><h3>C. Pencatatan Downtime, Alasan Henti, dan Totalizer Akurat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penghitungan waktu henti otomatis dari mesin dengan pengisian kode alasan henti manual oleh operator.</p>

  <h4>Poin bahasan</h4>
  <p>Pemicu otomatis `Run == 0` saat jadwal produksi aktif, daftar kode alasan standar (mekanik, listrik, kurang bahan, changeover, istirahat), serta perlindungan reset totalizer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip delta totalizer (rollover-safe): bila nilai baru &lt; nilai lama (akibat reset/rollover R_max) → Δ = (R_max − nilai_lama) + nilai_baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tangkap awal/akhir henti secara otomatis dari PLC; 2) wajibkan operator memilih kode alasan dari menu baku sebelum lanjut; 3) simpan totalizer dalam format DINT/LREAL agar terhindar dari rollover terlalu cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Totalizer energi rollover di 100.000 kWh; pembacaan awal shift = 99.650 kWh, akhir shift = 420 kWh → Δ = (100.000 − 99.650) + 420 = 770 kWh (bukan −99.230 kWh). Latihan: hitung pemakaian air bersih jika awal = 9.880 m³, akhir = 190 m³, dan batas rollover = 10.000 m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis OEE lengkap lintas departemen manufaktur.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10C dan 17A; berkaitan dengan integritas data di Bab 17D. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator mengetik alasan downtime sebagai teks bebas sehingga tidak dapat direkapitulasi per kategori.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Kualitas Data Laporan dan Penanganan Data Hilang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menandai dan menangani celah data (gap) akibat putus komunikasi atau pemeliharaan agar laporan produksi tetap jujur.</p>

  <h4>Poin bahasan</h4>
  <p>Indikator %DataGood (rasio durasi data valid terhadap total durasi laporan), larangan menyembunyikan celah sebagai angka nol, serta prosedur anotasi koreksi resmi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>%DataGood = (T_valid / T_total) × 100%; ambang terima otomatis tipikal ≥ 98%, di bawah itu wajib ditandai 'Perlu Tinjauan'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tampilkan %DataGood di samping setiap KPI utama laporan; 2) tandai data hilang sebagai `N/A` atau `COMM_LOSS` (bukan 0); 3) catat setiap koreksi manual sebagai entri terpisah di audit trail.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama shift 480 menit terjadi putus jaringan RTU selama 15 menit tanpa buffering → T_valid = 465 menit → %DataGood = 96,9% (&lt; 98%, memicu tanda kuning 'Perlu Tinjauan' pada laporan). Latihan: hitung %DataGood untuk laporan harian (1.440 menit) bila terdapat 3 celah gangguan masing-masing 8 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode imputasi data statistik lanjutan atau machine learning.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8E dan 16E; melengkapi perlindungan keamanan di Bab 17E. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai suhu atau laju alir yang hilang akibat sensor rusak dengan angka nol sehingga rata-rata shift anjlok palsu.</p>

  </details>

  <details>
  <summary><h3>E. Jalur Ekspor Data Aman dari Historian ke Lapisan MES/ERP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pola integrasi data satu arah atau terperantara melalui IDMZ agar sistem manajemen mendapat laporan tanpa membuka akses ke kontrol.</p>

  <h4>Poin bahasan</h4>
  <p>Arsitektur replikasi mirror historian di IDMZ (Level 3.5), API/ODBC baca-saja terjadwal, pemisahan kredensial baca vs tulis, dan batas cakupan terhadap BI.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aliran aman: MES/ERP membaca dari replika IDMZ; jumlah sesi query langsung ke server SCADA produksi = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan akun baca-saja khusus pada replika IDMZ; 2) batasi ukuran dan rentang waktu setiap query eksternal; 3) pantau beban CPU dan jaringan server historian utama saat sinkronisasi berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim keuangan memerlukan laporan pemakaian gas harian pukul 08:00; skrip terjadwal mengambil ringkasan teragregasi dari server IDMZ, bukan menjalankan query berat di SCADA ruang kendali. Latihan: sebutkan 2 bahaya utama bila aplikasi laporan kantor diizinkan melakukan query SQL langsung ke server SCADA aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi perangkat lunak ERP/MES atau perancangan dashboard BI lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7E dan 16D; menutup blok historian dan pelaporan sebelum pengantar DCS (Bab 18). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan query laporan tahunan tanpa batas langsung dari laptop kantor ke basis data server SCADA produksi saat jam operasi sibuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengantar Distributed Control System (DCS) dan Kapabilitasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan arsitektur dan keunggulan Distributed Control System (DCS) sebagai sistem kendali terpadu untuk proses kontinu kompleks berskala besar.</p>

  <details>
  <summary><h3>A. Konsep Dasar dan Sejarah Singkat DCS pada Industri Proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan kemunculan DCS untuk mengendalikan ratusan hingga ribuan loop proses kontinu secara terkoordinasi.</p>

  <h4>Poin bahasan</h4>
  <p>Peralihan dari panel instrumen pneumatik/elektronik tunggal menuju kontroler digital terdistribusi yang dikelola dari ruang kendali terpadu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala khas DCS: ratusan hingga ribuan loop PID kontinu, ketersediaan target tinggi (≥ 99,99%), dan siklus hidup sistem 15–25 tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi ciri utama pabrik yang memakai DCS (kilang minyak, petrokimia, pembangkit listrik, pabrik kertas); 2) pahami konsep satu basis data terpadu untuk kontroler dan layar operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah unit penyulingan mengendalikan 1.200 loop analog (suhu, tekanan, aliran, level) secara serempak menggunakan 16 pasang kontroler DCS redundan yang terhubung ke satu jaringan sistem terpadu. Latihan: sebutkan 3 jenis industri proses yang lazim mengandalkan DCS dibanding PLC tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tingkat pengantar; tidak membahas konfigurasi vendor DCS spesifik (mis. DeltaV, PCS 7, Experion, CENTUM).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1A dan 2B; menjadi landasan perbandingan PLC+SCADA vs DCS di Bab 19. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap DCS hanyalah gabungan beberapa layar HMI berukuran lebih besar daripada panel SCADA.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur Kontroler Terdistribusi, Modul I/O, dan Redundansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pembagian beban komputasi antar kontroler DCS beserta mekanisme redundansi penuh dari catu daya hingga jaringan kontrol.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan kontroler aktif-siaga, I/O terdistribusi (remote I/O/field marshalling), jaringan kontrol ganda (redundant control highway), dan kemampuan ganti modul saat menyala (hot-swap).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep ketersediaan seri-paralel: dua unit independen dengan ketersediaan A_1 = A_2 = 0,999 memberi A_par = 1 − (1 − 0,999)² = 0,999999 (enam sembilan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan kartu I/O kritis agar satu modul rusak tidak menghentikan seluruh unit; 2) pastikan jalur daya A dan B berasal dari dua UPS terpisah; 3) verifikasi kemampuan unduh perubahan online (bumpless online download).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu kontroler memiliki ketersediaan 0,995 (downtime ~43,8 jam/tahun). Dengan konfigurasi pasangan redundan paralel independen, A_par = 1 − (0,005)² = 0,999975 (~13 menit/tahun). Latihan: hitung ketersediaan paralel dua jaringan kontrol bila masing-masing memiliki A = 0,998.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan kegagalan kedua unit saling bebas (tidak memperhitungkan common-cause failure).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 18A; berkaitan dengan perbandingan keandalan di Bab 19. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan 2 kontroler pada 1 rak yang sama dengan redundansi penuh padahal masih berbagi 1 catu daya tunggal.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi Basis Data Tunggal (Single Database) di DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keunggulan arsitektur satu basis data rekayasa yang otomatis menghubungkan blok logika kontrol, tag alarm, dan faceplate HMI.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan satu parameter (rentang sensor, nama tag, batas alarm) di stasiun rekayasa otomatis tersebar ke kontroler, layar operator, dan historian tanpa sinkronisasi manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan titik suntingan: PLC+SCADA tradisional = 3 tempat (program PLC, tag SCADA, konfigurasi alarm); DCS terpadu = 1 tempat (Single Engineering Database).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pahami alur propagasi perubahan dari stasiun rekayasa ke node runtime; 2) tetap jalankan verifikasi alarm dan faceplate sesudah unduh online; 3) manfaatkan pustaka blok kontrol bawaan DCS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat transmitter aliran dikalibrasi ulang dari 0–100 ke 0–150 m³/h, teknisi DCS cukup mengubah 1 atribut di basis data induk; skala kontroler PID, batas grafik HMI, dan tag historian langsung seragam. Latihan: jelaskan 2 risiko salah konfigurasi yang berhasil dicegah oleh konsep single database.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas platform PAC modern yang mulai mengadopsi fitur serupa secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9E dan 18B; menjadi pembeda kunci pada Bab 19B. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem DCS masih mengharuskan teknisi memetakan ribuan alamat Modbus manual satu per satu antara kontroler dan layar.</p>

  </details>

  <details>
  <summary><h3>D. Kapabilitas Bawaan DCS: Kontrol Analog Lanjut, Diagnostic, dan Asset Management</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi fitur-fitur terintegrasi DCS seperti kontrol kaskade/feedforward, diagnostik instrumen HART/fieldbus, dan penyesuaian online tanpa berhenti.</p>

  <h4>Poin bahasan</h4>
  <p>Pustaka blok kontrol proses siap pakai (PID, cascade, ratio, split-range), pelacakan kesehatan instrumen lapangan (asset management), dan manajemen alarm sesuai ISA-18.2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fitur khas operasional: bumpless transfer saat pindah Auto↔Manual atau mengunduh modifikasi blok kontrol tanpa memicu lonjakan bukaan katup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan kebutuhan kontrol analog rumit pada unit pabrik; 2) manfaatkan diagnostik perangkat lapangan untuk pemeliharaan berbasis kondisi; 3) verifikasi kapabilitas bawaan alarm shelving dan historis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di pabrik petrokimia, blok kontrol DCS langsung menampilkan peringatan 'Katup TV-102 Macet/High Friction' dari diagnostik perangkat lapangan sehingga teknisi menjadwalkan perawatan sebelum terjadi trip. Latihan: sebutkan 3 fitur bawaan DCS yang umumnya membutuhkan integrasi tambahan pada sistem PLC+SCADA dasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori matematis kontrol kaskade atau MPC (milik rumpun Teori Sistem Kendali).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 18C; mengantar ke analisis trade-off di Bab 19. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli DCS penuh hanya untuk mengendalikan satu konveyor diskrit sederhana tanpa satu pun loop analog kompleks.</p>

  </details>

  <details>
  <summary><h3>E. Ruang Kendali Terpadu, Stasiun Rekayasa, dan Konsol Operator DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan pembagian fungsi antara Operator Station (OS), Engineering Station (ES), dan Maintenance/Asset Station pada lingkungan DCS.</p>

  <h4>Poin bahasan</h4>
  <p>Isolasi tugas agar pengeditan logika dilakukan di ES (terkunci RBAC), sementara OS murni menjalankan pemantauan dan pengoperasian proses tanpa gangguan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala tipikal konsol operator proses kontinu: 1 operator memantau 2–6 monitor layar lebar untuk 150–400 loop proses sesuai tingkat otomasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan fisik/akses ES dari OS; 2) pastikan gangguan pada satu OS tidak memengaruhi kontroler maupun OS lainnya; 3) susun tata letak layar konsol mengikuti hierarki ISA-101.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat teknisi sedang menyusun modul kontrol unit baru di Engineering Station, seluruh 4 konsol Operator Station di ruang kendali tetap menampilkan proses aktif tanpa jeda tampilan. Latihan: bedakan tugas utama Operator Station vs Engineering Station vs Historian Server.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan akustik dan pencahayaan fisik ruang kendali (milik rumpun K3).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 18D; menutup pengantar DCS sebelum perbandingan mendalam di Bab 19. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan fungsi Engineering Station dan Operator Station pada satu PC yang sama tanpa pemisahan hak akses.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan Arsitektur PLC+SCADA versus DCS</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan kekuatan, keterbatasan, dan biaya siklus hidup sistem PLC+SCADA terhadap DCS untuk membantu pemilihan arsitektur pabrik yang tepat.</p>

  <details>
  <summary><h3>A. Perbandingan Fokus Proses: Diskrit Cepat vs Kontinu Kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengontraskan keunggulan PLC+SCADA pada pengendalian diskrit berkecepatan tinggi terhadap keunggulan DCS pada proses kontinu skala besar.</p>

  <h4>Poin bahasan</h4>
  <p>Kecepatan siklus scan PLC (1–20 ms) untuk mesin/konveyor vs stabilitas dan koordinasi loop analog DCS (50–500 ms) untuk kilang/pembangkit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio I/O khas: pabrik diskrit didominasi DI/DO (&gt; 70%); pabrik proses kontinu umumnya memiliki porsi AI/AO besar (30–60%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio jumlah I/O digital vs analog; 2) tentukan waktu respons tercepat yang dibutuhkan mesin; 3) pilih platform yang selaras dengan karakter dominan pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lini perakitan otomotif dengan 80% I/O digital dan siklus 5 ms cocok memakai PLC+SCADA; unit pengolahan gas dengan 55% I/O analog dan 600 loop PID cocok memakai DCS. Latihan: hitung % I/O analog dan beri rekomendasi awal untuk pabrik dengan 1.200 DI/DO dan 800 AI/AO.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas produk hybrid PLC/DCS tertentu sebagai satu-satunya pilihan mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2C dan 18D; berlanjut ke perbandingan pemeliharaan &amp; rekayasa di Bab 19B. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan DCS lambat untuk mengendalikan mesin pemotong cepat bersiklus &lt; 10 ms.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Upaya Rekayasa, Integrasi, dan Single Database</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perbedaan waktu rekayasa awal dan pemeliharaan jangka panjang antara sistem terintegrasi satu vendor (DCS) dan sistem multi-vendor (PLC+SCADA).</p>

  <h4>Poin bahasan</h4>
  <p>PLC+SCADA unggul fleksibel memilih perangkat termurah namun menuntut integrasi manual; DCS mempercepat konfigurasi massal loop analog namun terikat ekosistem vendor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi waktu perubahan: ubah 1 atribut pada 50 loop analog — PLC+SCADA butuh penyelarasan di 2–3 proyek; DCS cukup 1 perubahan di database induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan ketersediaan teknisi internal untuk tiap platform; 2) hitung waktu rekayasa awal dan biaya pembaruan tahunan; 3) periksa kemudahan integrasi dengan peralatan pihak ketiga (package units).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik semen memiliki 15 mesin kemasan pihak ketiga ber-PLC; menyatukannya melalui SCADA terbuka lebih mudah dibanding memaksa semua pemasok memakai DCS yang sama. Latihan: sebutkan masing-masing 2 keuntungan dari integrasi multi-vendor PLC+SCADA dan ekosistem tunggal DCS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan evaluasi harga tender vendor spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 18C dan 19A; berlanjut ke aspek ketersediaan dan biaya di Bab 19C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan hanya harga perangkat keras di awal proyek tanpa memasukkan biaya rekayasa integrasi dan pemeliharaan 10 tahun.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Biaya Siklus Hidup (CAPEX vs OPEX) Selama 15 Tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan investasi awal (CAPEX) dan biaya operasional/pemeliharaan/upgrade (OPEX) antara PLC+SCADA dan DCS.</p>

  <h4>Poin bahasan</h4>
  <p>Total Cost of Ownership (TCO): pembelian lisensi &amp; perangkat keras, biaya integrasi, kontrak dukungan tahunan, suku cadang, pelatihan teknisi, dan downtime tak terencana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TCO = CAPEX + Σ_{t=1}^{N} OPEX_t (tanpa diskonto untuk perkiraan kasar awal, atau dengan NPV jika analisis keuangan lengkap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel perbandingan 10–15 tahun; 2) masukkan perkiraan biaya downtime produksi per jam; 3) evaluasi sensitivitas terhadap kemungkinan ekspansi lini baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi PLC+SCADA membutuhkan CAPEX Rp2,2 miliar dan OPEX Rp0,25 miliar/tahun (TCO 10 tahun = Rp4,7 miliar). Opsi DCS membutuhkan CAPEX Rp3,4 miliar dan OPEX Rp0,18 miliar/tahun (TCO 10 tahun = Rp5,2 miliar), namun berpotensi lebih hemat bila downtime berkurang. Latihan: hitung titik impas (tahun keberapa) bila selisih CAPEX Rp1,2 miliar dan penghematan OPEX tahunan Rp0,15 miliar.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi bersifat konseptual teknis, bukan analisis finansial akuntansi atau pajak.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 19B; berlanjut ke skalabilitas dan migrasi di Bab 19D. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya perpanjangan lisensi tahunan dan pelatihan staf baru saat menghitung TCO.</p>

  </details>

  <details>
  <summary><h3>D. Redundansi, Online Modification, dan Toleransi Kesalahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kemudahan modifikasi program saat pabrik hidup tanpa henti produksi serta tingkat redundansi bawaan.</p>

  <h4>Poin bahasan</h4>
  <p>Online download/bumpless change pada DCS (umumnya bawaan penuh) dibanding kehati-hatian pengunduhan pada PLC yang bergantung tipe/seri; failover jaringan dan I/O.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dampak penghentian tahunan: pabrik kontinu 24/7 (8.760 jam/tahun) mengalami kerugian sangat besar bila tiap ubah konfigurasi mewajibkan stop unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah unit boleh berhenti terencana setiap 3–6 bulan; 2) uji kemampuan online change pada platform pilihan saat FAT; 3) catat komponen yang masih menjadi single point of failure (SPOF).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kilang beroperasi terus 3 tahun antar-turnaround besar; DCS memungkinkan penambahan 1 alarm dan penyetelan blok kontrol tanpa mematikan reaktor. Latihan: sebutkan 3 potensi SPOF yang tetap ada meskipun kontroler sudah ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan spesifikasi teknis satu model PLC dengan satu model DCS terbaru.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7C dan 18B; mengarah ke arsitektur hibrida pada Bab 19E. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunduh perubahan besar ke kontroler produksi hidup tanpa memastikan fitur bumpless download dan pencadangan parameter terkini.</p>

  </details>

  <details>
  <summary><h3>E. Arsitektur Hibrida (PLC untuk Package Unit, DCS untuk Proses Utama)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pola kerja sama umum di industri modern di mana DCS mengendalikan proses inti dan PLC mengendalikan unit mesin paket.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan tanggung jawab (skid boiler, kompresor, pengolahan air memakai PLC lokal; informasi status dan alarm teragregasi ke DCS pusat lewat gateway/protokol standar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas integrasi aman: sinyal trip keselamatan kritis antar-unit memakai kontak keras (hardwired) terpisah, sedangkan ratusan tag pemantauan lewat jalur komunikasi digital.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan daftar tag antarmuka (interface list) antara skid PLC dan DCS; 2) pastikan keseragaman konvensi alarm di ruang kendali pusat; 3) uji hilangnya komunikasi skid terhadap status DCS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pembangkit memakai DCS untuk turbin/boiler utama, tetapi unit pengolahan air (WTP) dipasok sebagai paket PLC; status dan alarm WTP ditampilkan di layar DCS agar operator cukup memantau dari satu konsol. Latihan: tentukan sinyal mana pada paket kompresor udara yang harus hardwired vs komunikasi digital ke DCS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas detail konfigurasi protokol komunikasi antar-kontroler (ranah Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 19D; melengkapi matriks keputusan akhir di Bab 19F. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan layar kecil lokal terpisah untuk tiap mesin paket tanpa mengintegrasikan alarm kritisnya ke konsol ruang kendali utama.</p>

  </details>

  <details>
  <summary><h3>F. Kerangka Pemilihan Arsitektur Berbasis Kriteria Teknis Pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesis seluruh aspek perbandingan ke dalam daftar periksa keputusan yang transparan sebelum spesifikasi pengadaan ditulis.</p>

  <h4>Poin bahasan</h4>
  <p>Checklist evaluasi 6 kriteria: karakteristik proses (kontinu/diskrit), kecepatan scan, kebutuhan online change, ketersediaan sumber daya manusia, fleksibilitas vendor, dan TCO.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan 1–5 berbobot dengan aturan ambang jelas serta dokumentasi alasan pengecualian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi skor tiap kriteria berbasis data teknis pabrik; 2) bandingkan hasil antara PLC+SCADA, DCS, dan Hibrida; 3) tinjau ulang bersama tim operasi dan pemeliharaan sebelum menetapkan spesifikasi tender.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik pengolahan makanan skala menengah dengan 1 area pemasakan kontinu dan 4 lini pengemasan cepat memilih arsitektur Hibrida agar lini kemas tetap responsif sementara proses termal terkelola rapi. Latihan: buat ringkasan rekomendasi arsitektur 1 paragraf untuk sebuah pabrik pengolahan air minum kapasitas sedang dengan 8 pompa dan 2 tangki klorinasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan studi kelayakan rekayasa dasar (FEED) proyek konstruksi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 19A–19E; menutup blok DCS dan membuka pengantar batch ISA-88 (Bab 20). Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih arsitektur kontrol semata karena kebiasaan proyek lama tanpa memeriksa karakter proses pabrik baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pengantar Model Fisik dan Prosedural Batch ANSI/ISA-88.00.01-2010</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan secara ringkas terminologi standar ISA-88 untuk produksi batch agar pembaca memahami struktur tangki, peralatan, dan urutan langkah kerja.</p>

  <details>
  <summary><h3>A. Mengapa Produksi Batch Memerlukan Standar ISA-88?</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tantangan pabrik multi-produk dalam mengubah resep tanpa menulis ulang seluruh kode program PLC/SCADA.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip utama ANSI/ISA-88.00.01-2010: memisahkan pengetahuan resep proses (recipe) dari kontrol peralatan fisik (equipment control) agar pabrik fleksibel dan mudah diaudit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fleksibilitas kombinasi: R resep × E unit peralatan dikelola secara modular tanpa membuat R × E program kontrol terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali ciri proses batch (jumlah terbatas, berurutan, berulang, berganti formula); 2) pisahkan tugas insinyur proses (menyusun resep) dari insinyur kontrol (menyediakan modul peralatan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik minuman memproduksi 12 varian rasa pada 4 tangki pencampur. Dengan kerangka ISA-88, staf proses membuat 12 resep modular tanpa memprogram ulang logika katup dan pompa di 4 tangki. Latihan: hitung pengurangan jumlah modul kontrol bila tidak perlu menulis 12 × 4 = 48 program terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat pengantar sesuai Batas Cakupan Buku 21; tidak menggantikan standar penuh ISA-88 Part 2–5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1C; menjadi landasan bagi model fisik (Bab 20B) dan prosedural (Bab 20C). Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Menanamkan angka suhu, waktu adukan, dan urutan katup keras di dalam kode PLC sehingga setiap produk baru butuh pemrograman ulang.</p>

  </details>

  <details>
  <summary><h3>B. Model Fisik Tujuh Tingkat ANSI/ISA-88</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan fasilitas pabrik batch dari tingkat perusahaan (Enterprise) hingga modul kontrol tunggal (Control Module).</p>

  <h4>Poin bahasan</h4>
  <p>Hirarki fisik 7 tingkat: Enterprise → Site → Area → Process Cell → Unit → Equipment Module (EM) → Control Module (CM).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga tingkat terbawah yang paling dekat ke SCADA/PLC: Unit (mis. Tangki Reaktor R-101), EM (mis. modul pemanas jaket), dan CM (mis. katup uap TV-101).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar pohon aset fisik pabrik; 2) tentukan batas setiap Unit (umumnya memproses 1 batch dalam satu waktu); 3) kelompokkan sensor/aktuator terkait menjadi EM dan CM yang dapat dipakai ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada unit Mixer-101 (Unit), terdapat subsistem 'Penimbang Bahan Cair' (Equipment Module) yang membawahi katup pengisi XV-101 dan timbangan WT-101 (Control Modules). Latihan: petakan (a) pabrik susu di Bandung, (b) ruang pasteurisasi, (c) tangki pasteurisasi T-02, dan (d) pompa sirkulasi P-02 ke tingkat model fisik ISA-88.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan integrasi bisnis tingkat ERP (ranah ISA-95).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20A; digunakan bersamaan dengan model prosedural di Bab 20C. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas dua Unit berbeda sehingga satu katup bersama dibuka oleh dua resep secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>C. Model Prosedural Empat Tingkat: Procedure hingga Phase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pembagian langkah pembuatan satu batch menjadi komponen prosedur yang rapi dan modular.</p>

  <h4>Poin bahasan</h4>
  <p>Empat tingkat prosedural: Procedure (seluruh urutan batch) → Unit Procedure (tugas pada satu unit) → Operation (tahap besar, mis. Isi, Panaskan, Kuras) → Phase (aksi atomik, mis. Tambah Air 200 L).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan langsung: Procedure → Process Cell; Unit Procedure → Unit; Phase → Equipment Module.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urai satu resep produk dari awal sampai selesai menjadi Operation; 2) pecah setiap Operation menjadi daftar Phase yang dapat dieksekusi modul peralatan; 3) beri parameter terukur pada tiap Phase (volume, suhu, durasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operation 'Pemasakan' pada Unit Reaktor terdiri atas 3 Phase: (1) Panaskan hingga 85 °C, (2) Tahan 85 °C selama 20 menit, (3) Dinginkan ke 40 °C. Latihan: uraikan proses pembuatan sirup sederhana ke dalam 2 Operation dan minimal 4 Phase terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemrograman SFC secara penuh di PLC (milik Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20B; terhubung ke model status eksekusi pada Bab 20D. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis seluruh alur batch sebagai satu blok raksasa tanpa memecahnya ke Phase sehingga tidak dapat diuji atau dipakai ulang.</p>

  </details>

  <details>
  <summary><h3>D. Mesin Status (State Model) pada Eksekusi Batch dan Phase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami status dasar sebuah Phase/Unit selama berjalan (Idle, Running, Held, Aborted, Complete) beserta perintah transisinya.</p>

  <h4>Poin bahasan</h4>
  <p>Perintah operator standar ISA-88: Start, Hold, Restart, Stop, Abort, Reset; perbedaan berhenti terkendali (Stop) vs berhenti darurat cepat (Abort) vs jeda sementara (Hold).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur status normal: Idle → (Start) → Running → Complete → (Reset) → Idle. Jalur jeda: Running → (Hold) → Held → (Restart) → Running.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tampilkan status aktif tiap Unit secara tegas pada layar HMI batch; 2) bedakan tombol Hold (jeda aman) dari Abort (hentikan segera untuk kondisi bahaya); 3) kunci tombol perintah yang tidak sah pada status saat ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pasokan bahan habis di tengah Phase pengisian, sistem berpindah otomatis ke `Held` (katup pengisi ditutup, timer ditahan). Setelah bahan terisi kembali, operator menekan `Restart` dan pengisian dilanjutkan dari sisa volume. Latihan: jelaskan perbedaan operasional antara tombol `Hold` dan `Abort` pada tangki pemanas.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail diagram keadaan lengkap 17 state merujuk dokumen standar ISA-88 / ISA-TR88.00.02.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20C; menjadi dasar desain faceplate batch di Bab 21. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu tombol 'Stop' tunggal yang langsung mengosongkan seluruh memori posisi langkah batch sehingga produksi tak bisa dilanjutkan.</p>

  </details>

  <details>
  <summary><h3>E. Hierarki Empat Tipe Resep dalam ISA-88</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan resep umum (General), lokasi (Site), induk (Master), dan kontrol (Control) dari tingkat korporat hingga eksekusi batch aktual.</p>

  <h4>Poin bahasan</h4>
  <p>General Recipe (bebas peralatan, basis formula R&amp;D), Site Recipe (menyesuaikan kondisi lokal), Master Recipe (terikat pada tipe Unit pabrik dengan rentang parameter), dan Control Recipe (salinan unik untuk 1 batch aktif dengan Batch ID).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi satu-ke-banyak: 1 Master Recipe → menghasilkan N Control Recipe (masing-masing membawa Batch ID unik, mis. `B20261223-001`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelola perubahan formula di Master Recipe melalui prosedur MOC/persetujuan mutu; 2) bekukan parameter Control Recipe saat batch berjalan agar arsip sesuai kenyataan; 3) beri nomor urut Batch ID otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Master Recipe 'Saus_Tomat_v3' dijalankan 5 kali sehari dan menghasilkan 5 Control Recipe unik (`ST-231226-01` s.d. `05`). Jika besok ada perubahan dosis garam di `v4`, riwayat `v3` tetap utuh tak berubah. Latihan: pasangkan kalimat (a) 'formula dasar dari tim R&amp;D', (b) 'salinan berjalan dengan Batch ID #88' ke tipe resep ISA-88 yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Master dan Control Recipe di lapisan supervisori SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20A dan 20D; berlanjut langsung ke pengelolaan resep di SCADA (Bab 21). Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit langsung satu-satunya Master Recipe ketika hanya ingin menyesuaikan kecil satu batch khusus yang sedang berjalan.</p>

  </details>

  <details>
  <summary><h3>F. Penanganan Kondisi Abnormal dan Batas Cakupan Alarm Batch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan konsep perubahan fase batch dengan penekanan alarm dan pencatatan pengecualian (exception) yang relevan.</p>

  <h4>Poin bahasan</h4>
  <p>Alarm spesifik fase (mis. batas suhu berbeda saat fase Pemanasan vs fase Pendinginan), batas waktu berlebih (watchdog phase timeout), dan dokumentasi penyimpangan batch.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi parameter fase: PV harus berada dalam rentang Normal Operating Range (NOR) dan tidak melampaui Proven Acceptable Range (PAR) tanpa menghasilkan catatan alarm/exception.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aktifkan batas alarm sesuai fase aktif (state-based); 2) pasang watchdog timer pada tiap Phase agar macetnya sensor segera terdeteksi; 3) rekam setiap alarm yang muncul selama batch ke laporan Batch Record.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Phase 'Tahan Panas', suhu dijaga 85 ± 2 °C sehingga alarm aktif di 88 °C; namun saat Phase 'Cuci CIP', suhu diizinkan naik ke 95 °C tanpa memicu alarm palsu. Latihan: mengapa alarm 'Flow Low' harus diabaikan saat Phase 'Pengadukan Tertutup' namun wajib aktif saat Phase 'Pengisian Tangki'?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kepatuhan elektronik regulasi farmasi secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14C dan 20E; menutup konsep ISA-88 sebelum implementasi praktis di Bab 21. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu set batas alarm statis sepanjang seluruh durasi batch sehingga tiap pergantian fase memicu deretan alarm palsu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Manajemen Resep (Recipe) dan Pelacakan Batch di SCADA</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep resep dan pelacakan batch tingkat praktis pada layar HMI/SCADA beserta pencatatan Electronic Batch Record (EBR) dasar.</p>

  <details>
  <summary><h3>A. Struktur Data Resep Sederhana dan Validasi Batas Parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tabel parameter resep yang aman di SCADA beserta validasi batas minimum/maksimum sebelum diunduh ke PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas resep (Kode, Nama, Versi, Status Disetujui), daftar parameter (suhu, volume, waktu, kecepatan pengaduk), satuan wajib, dan validasi rentang (Range Check).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat unduh valid: ∀ parameter p_i, berlaku p_min,i ≤ p_i ≤ p_max,i; bila ada satu nilai di luar batas → tolak unduh (Reject Download).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan resep dalam tabel database terstruktur berversi; 2) terapkan validasi ganda (di form layar SCADA dan di PLC); 3) tolak pengiriman resep bila ada kolom kosong atau bertipe salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Resep 'Cat_Putih_v2' memiliki batas volume air 100–500 L. Operator keliru mengetik 5.000 L; sistem menolak unduh dengan pesan 'Volume Air di luar batas aman (100–500 L)'. Latihan: sebutkan 3 keuntungan validasi ganda di SCADA sekaligus di PLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain basis data farmasi kompleks atau penandatanganan digital biometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20E; berlanjut ke mekanisme pengiriman resep di Bab 21B. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator mengetik nilai parameter bebas tanpa batas minimum-maksimum lalu langsung mengirimkannya ke tangki.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur Unduh Resep (Handshake) SCADA ke PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin seluruh parameter resep terkirim utuh tanpa terpotong di tengah jalan melalui mekanisme jabat tangan (handshake).</p>

  <h4>Poin bahasan</h4>
  <p>Tahapan handshake: cek Unit `Idle`, tulis seluruh parameter ke buffer sementara di PLC, kirim sinyal `Recipe_Ready`, verifikasi checksum/readback di SCADA, lalu aktifkan `Recipe_Accept`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfirmasi integritas: baca balik (readback) seluruh parameter dari PLC dan pastikan Σ |p_scada − p_plc| = 0 (toleransi nol untuk integer/string, ≤ 10⁻³ untuk float).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cegah unduh resep saat Unit berstatus `Running`; 2) gunakan area buffer terpisah dari register kerja aktif; 3) catat ID pengguna, waktu, nama resep, dan versi ke audit trail saat unduh sukses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jaringan sempat putus ketika baru 4 dari 8 parameter terkirim. Karena `Recipe_Ready` belum menyala, PLC menolak memakai buffer setengah jadi dan menjaga parameter lama tetap aman. Latihan: urutkan 4 langkah handshake aman saat mengirim resep ke tangki pencampur.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi detail register PLC dirujuk ke Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 21A; melengkapi perancangan layar operasi batch di Bab 21C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis parameter resep langsung ke register aktif saat mesin sedang berjalan tanpa pengecekan status Idle dan readback.</p>

  </details>

  <details>
  <summary><h3>C. Desain Layar Operasi Batch, Pelacak Fase, dan Kemajuan Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang antarmuka HMI/SCADA yang menampilkan posisi langkah aktif, parameter target vs aktual, serta estimasi sisa waktu batch.</p>

  <h4>Poin bahasan</h4>
  <p>Header Batch (Batch ID, Nama Resep, Versi, Operator), indikator tahapan visual (progress bar/SFC ringkas), tabel Target vs Aktual, dan tombol kontrol status (Start/Hold/Restart/Abort).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kemajuan fase: %Progress = (t_elapsed / t_target) × 100%; dibatasi pada 0–100% dan menampilkan sisa waktu (t_rem = t_target − t_elapsed).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sorot fase yang sedang berjalan secara kontras; 2) tampilkan alasan tunggu bila status `Held` atau menunggu permisif; 3) tautkan tombol 'Lihat Tren Batch' ke grafik terfilter oleh waktu mulai Batch ID.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Layar Reaktor R-101 menunjukkan Batch `B-2312-04`, Fase 2/4 'Tahan Suhu', target 85 °C (aktual 84,8 °C), t_elapsed = 12 min dari 20 min (60%, sisa 8 min). Latihan: sebutkan 5 informasi paling penting yang harus tampak pada layar operasi batch tanpa perlu menggulir halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengembangan antarmuka grafis web kustom di luar alat SCADA standar.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 20D dan 21B; berlanjut ke perekaman batch di Bab 21D. Sumber: Hollifield et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan nomor langkah angka mentah ('STEP = 14') tanpa deskripsi teks apa yang sedang dikerjakan mesin.</p>

  </details>

  <details>
  <summary><h3>D. Pencatatan Electronic Batch Record (EBR) Tingkat Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan riwayat otomatis untuk setiap batch yang menggabungkan parameter target, nilai aktual, stempel waktu fase, dan alarm.</p>

  <h4>Poin bahasan</h4>
  <p>Isi laporan batch: identitas produk/Batch ID/resep, waktu mulai &amp; selesai tiap Phase, ringkasan tren (min/rata-rata/maks) variabel kritis, daftar alarm/exception, dan tanda persetujuan reviewer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi total batch: T_batch = t_end − t_start; waktu jeda kumulatif T_hold dicatat terpisah agar efisiensi jadwal dapat dievaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pemicu pembuatan laporan otomatis saat status batch masuk `Complete` atau `Aborted`; 2) simpan dalam format PDF terkunci (read-only) bertanda nama Batch ID; 3) kaitkan langsung ke data historian dalam rentang [t_start, t_end].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batch `B-2312-04` mulai 08:15, selesai 10:05 (T_batch = 110 min, T_hold = 10 min), suhu maksimum 86,1 °C, 0 alarm P1, dan otomatis tersimpan sebagai `EBR_B-2312-04.pdf`. Latihan: sebutkan 4 alasan mengapa pencatatan manual di kertas tidak memadai dibanding EBR otomatis untuk pelacakan mutu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi sistem komputer GAMP 5 atau regulasi farmasi 21 CFR Part 11 secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 17B dan 21C; mendukung pelacakan kualitas di Bab 21E. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data dua batch berbeda ke dalam satu laporan shift harian tanpa penanda batas awal/akhir Batch ID.</p>

  </details>

  <details>
  <summary><h3>E. Pelacakan Silang (Genealogy) Bahan Baku dan Perbandingan Antar-Batch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat identitas lot bahan baku yang masuk ke setiap batch serta membandingkan kurva tren 'Golden Batch' terhadap batch berjalan.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi Batch ID ↔ Nomor Lot bahan baku ↔ Nomor Tangki; teknik hamparan grafik (batch trend overlay) yang menyelaraskan sumbu waktu t = 0 pada saat Start tiap batch.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih deviasi kurva: ΔT(t) = T_aktual(t) − T_golden(t) untuk mengidentifikasi keterlambatan pemanasan atau masalah kualitas sejak dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Wajibkan input nomor lot bahan (ketik/scan barcode) saat fase penimbangan; 2) simpan satu kurva batch terbaik terdahulu sebagai referensi Golden Batch; 3) bandingkan waktu total dan energi antar batch serupa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keluhan pelanggan terkait Batch `B-2312-04` segera dilacak dalam 2 menit dan ditemukan memakai Lot Gula `#G-88` serta fase pemanasan 18% lebih lambat dari kurva Golden Batch. Latihan: sebutkan 2 manfaat operasional membandingkan grafik suhu batch aktif terhadap kurva Golden Batch.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak statistik multivariat khusus untuk batch analytics lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 21D; terhubung ke integrasi produksi di Bab 21F. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua batch secara kalender mutlak (jam dinding) alih-alih menyelaraskan titik t = 0 dari awal masing-masing batch.</p>

  </details>

  <details>
  <summary><h3>F. Hak Akses Pengelolaan Resep dan Pencegahan Salah Pilih Produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kontrol akses untuk membuat, menyetujui, mengubah, dan menghapus resep agar mutu produk selalu terjaga.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan peran: Teknolog/Proses (membuat draf), Manajer Mutu/QA (menyetujui/approve), Operator (hanya memilih resep berstatus `Approved` untuk dijalankan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan status resep: Draft → Pending Approval → Approved → Obsolete; hanya status `Approved` yang tampil di menu pilih operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci penyuntingan resep dari akun operator; 2) simpan salinan versi lama (Obsolete) untuk keperluan telusur balik audit; 3) wajibkan konfirmasi 2 langkah sebelum menjalankan resep pada tangki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Staf R&amp;D membuat resep uji `Varian_Baru_v1` (status Draft); resep tersebut tidak muncul pada layar ruang kendali operator sampai QA mengubah statusnya menjadi `Approved`. Latihan: sebutkan 3 risiko bila operator diizinkan menghapus atau mengubah versi Master Recipe secara bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup bab manajemen resep sebelum masuk ke komisioning dan pengujian akhir (Bab 22).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1E, 11B, dan 21E; terhubung ke prosedur FAT/SAT di Bab 22. Sumber: ANSI/ISA-88.00.01-2010.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua pengguna bisa menjalankan resep berstatus Draft yang belum selesai diverifikasi tim mutu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Komisioning, Pengujian FAT/SAT, dan Audit Berkelanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum prosedur pengujian menyeluruh sebelum serah terima pabrik (FAT/SAT), pemantauan kesehatan sistem, dan audit perbaikan berkelanjutan.</p>

  <details>
  <summary><h3>A. Persiapan dan Protokol Pengujian Factory Acceptance Test (FAT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar uji penerimaan di bengkel integrator (FAT) guna menangkap kesalahan layar, tag, alarm, dan skrip sebelum perangkat dikirim ke pabrik.</p>

  <h4>Poin bahasan</h4>
  <p>Lingkup FAT: verifikasi Style Guide &amp; navigasi ISA-101, simulasi sinyal I/O 0%/50%/100%, uji logika kepemilikan Local/Remote, uji keamanan akun RBAC, serta uji simulasi failover server.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria lulus FAT: 0 temuan kritis/keselamatan terbuka (Punch List Kategori A = 0); seluruh temuan minor dicatat beserta target tanggal perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan dokumen skrip uji berkolom (Langkah, Hasil Harapan, Hasil Aktual, Lulus/Gagal, Paraf); 2) lakukan uji beban dengan simulasi semua tag aktif; 3) undang perwakilan operator senior saat FAT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat FAT dilakukan uji simulasi 0%, 50%, dan 100% pada 120 tag analog, ditemukan 3 tag terbalik batas skala L/H dan 2 tombol faceplate tidak terkunci saat mode Lokal; semuanya diperbaiki di bengkel sebelum pengiriman. Latihan: sebutkan 4 pengujian wajib yang harus dilakukan saat FAT sistem SCADA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian mekanikal atau uji hidrostatik pipa lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1D, 4A, 7C, dan 9E; berlanjut ke pengujian lapangan SAT di Bab 22B. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan FAT karena alasan dikejar jadwal sehingga semua perbaikan harus dilakukan mahal dan terburu-buru di lokasi pabrik.</p>

  </details>

  <details>
  <summary><h3>B. Pelaksanaan Site Acceptance Test (SAT) dan Loop Check Lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keterhubungan nyata dari instrumen lapangan hingga tampilan layar ruang kendali serta perekaman historian.</p>

  <h4>Poin bahasan</h4>
  <p>End-to-end loop check (injeksi sinyal 4/12/20 mA di lapangan → cek angka di PLC → cek nilai, satuan, tren, alarm, dan historian di SCADA), serta uji cabut kabel/daya nyata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi kecocokan ujung-ke-ujung tipikal: |EU_scada − EU_ref| ≤ 0,5% span (tergantung akurasi instrumen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan uji injeksi 3 titik (0%, 50%, 100%) per loop analog; 2) verifikasi aktivasi dan pemulihan alarm fisik langsung di ruang kendali; 3) uji pemulihan jaringan store-and-forward dengan mencabut kabel switch RTU selama 10 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal referensi 12,00 mA (50%) diinjeksikan ke transmitter tekanan 0–10 bar; layar HMI menunjukkan 5,02 bar (selisih 0,2% span ≤ 0,5% → Lulus) dan nilai tercatat utuh di historian. Latihan: hitung selisih persen span dan putuskan lulus/gagal bila referensi = 16,00 mA (75%) pada rentang 0–200 °C menghasilkan tampilan 152,0 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur kalibrasi bersertifikat metrologi instrumen.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 22A; berlanjut ke pelatihan operator dan serah terima di Bab 22C. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji sinyal 0% dan 100% sehingga kesalahan non-linear atau salah tipe konfigurasi kurva di tengah rentang lolos.</p>

  </details>

  <details>
  <summary><h3>C. Pelatihan Operator, Uji Kemampuan, dan Paket Dokumentasi Serah Terima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan operator dan teknisi pemeliharaan agar mandiri menjalankan sistem serta menyusun berkas serah terima resmi.</p>

  <h4>Poin bahasan</h4>
  <p>Kurikulum pelatihan berbasis skenario nyata (operasi normal, tanggap alarm P1, alarm flood, shelving, serah terima shift, failover), dan paket dokumentasi as-built.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan dokumen serah terima: HMI Philosophy &amp; Style Guide, Daftar Tag/MADB final, Arsitektur Jaringan As-Built, Backup Proyek + Password Vault terotorisasi, dan Laporan FAT/SAT bertanda tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Latih operator memakai mode simulasi sebelum hari mulai produksi; 2) uji kemampuan tiap operator menangani minimal 2 skenario gangguan; 3) simpan dokumentasi digital di repositori terpusat yang mudah diakses tim pemeliharaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama 3 hari simulasi, 12 operator dilatih merespons banjir alarm pompa dan melakukan serah terima shift dengan daftar alarm shelved; seluruh 12 operator lulus uji praktik sebelum sistem go-live. Latihan: sebutkan 5 dokumen utama yang wajib ada dalam paket as-built SCADA saat serah terima.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kompetensi tenaga kerja eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 22B; mendukung operasi stabil jangka panjang di Bab 22D. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan pabrik baru hanya dengan demonstrasi layar singkat 1 jam tanpa dokumen as-built maupun daftar MADB terkini.</p>

  </details>

  <details>
  <summary><h3>D. Pemantauan Kesehatan Server, Jaringan, dan Layanan SCADA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan indikator diagnostik infrastruktur TI/OT yang wajib dipantau untuk mencegah kegagalan senyap server atau historian.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik kesehatan sistem: utilisasi CPU/RAM, sisa ruang disk OS &amp; partisi historian, status koneksi tiap RTU/PLC, status sinkronisasi NTP, latensi polling, dan status server Standby.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang peringatan infrastruktur tipikal: CPU rata-rata &gt; 80%, RAM &gt; 85%, Disk &gt; 80% (Warning) / &gt; 90% (Critical), selisih jam NTP &gt; 100 ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat 1 halaman khusus Level 4 'Kesehatan Sistem SCADA'; 2) arahkan alarm infrastruktur ini ke tim pemeliharaan/otomasi (bukan membebani operator proses); 3) tinjau tren kapasitas disk tiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Layar diagnostik menampilkan peringatan disk partisi historian mencapai 82% terisi tiga bulan sebelum penuh sehingga tim sempat memindahkan arsip lama tanpa kehilangan satu sampel pun. Latihan: jelaskan mengapa alarm kegagalan sinkronisasi jam NTP dan disk penuh penting ditangani sebelum terjadi insiden pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas alat pemantauan jaringan enterprise SNMP/SIEM tingkat korporat secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7C, 11D, dan 16D; terhubung ke audit berkala di Bab 22E. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memantau kesehatan server Standby sehingga saat Primary akhirnya rusak, tim baru sadar Standby sudah mati berbulan-bulan sebelumnya.</p>

  </details>

  <details>
  <summary><h3>E. Audit Berkala HMI/SCADA dan Penyempurnaan Berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadwalkan tinjauan mutu tahunan atas layar HMI, KPI alarm, daftar tag, keamanan akses, dan uji pemulihan cadangan.</p>

  <h4>Poin bahasan</h4>
  <p>Agenda audit berkala: uji KPI alarm ISA-18.2, tinjauan layar yang mulai padat/usang, penghapusan akun pengguna tak aktif, audit perubahan MOC, dan uji restore cadangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi ideal: tinjauan KPI alarm setiap bulan; audit menyeluruh HMI, RBAC, dan uji restore cadangan setiap 6–12 bulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tim tinjauan kecil (Operasi + Rekayasa + Pemeliharaan); 2) bandingkan hasil audit terhadap baseline tahun lalu; 3) tetapkan 3–5 prioritas perbaikan konkret dengan penanggung jawab dan tenggat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit tahunan menemukan 4 akun teknisi yang sudah resign masih aktif, 2 layar ditambah elemen dekoratif baru di luar Style Guide, dan laju alarm naik ke 210/hari akibat 2 bad actors. Seluruh temuan ditutup dalam 30 hari. Latihan: susun daftar periksa 5 poin untuk audit tahunan sistem HMI/SCADA di pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit keuangan atau sertifikasi ISO 9001/14001 menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12B, 15C, dan 22D; menutup siklus hidup HMI/SCADA Buku 21. Sumber: ANSI/ISA-101.01-2015.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem HMI/SCADA selesai selamanya setelah go-live sehingga mutu tampilan dan kinerja alarm merosot perlahan.</p>

  </details>

  <details>
  <summary><h3>F. Peta Keterkaitan Lintas Buku dan Persiapan Pengembangan Sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum batas cakupan Buku 21 dan mengarahkan pembaca ke buku pendamping sesuai kebutuhan rekayasa selanjutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Keterkaitan ke belakang: pemrograman PLC (Buku 14–18), jaringan dan komunikasi antar-PLC (Buku 20); keterkaitan ke depan/sebelah: desain HMI tingkat mesin &amp; ergonomi panel (Buku 54), ergonomi industri (rumpun K3), serta analitik BI (di luar seri).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan studi lanjutan berdasarkan peran: Teknisi PLC → Buku 14–18; Spesialis Jaringan → Buku 20; Perancang Panel Mesin → Buku 54.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kesenjangan kompetensi atau masalah pabrik saat ini; 2) rujuk buku pendamping yang sesuai batas cakupan; 3) terapkan seluruh standar yang dipelajari pada satu proyek percontohan skala kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim rekayasa ingin memperdalam protokol komunikasi fieldbus antar-PLC dan RTU jarak jauh (merujuk Buku 20), sedangkan tim perakitan mesin berfokus pada ergonomi panel sentuh lokal (merujuk Buku 54). Latihan: tentukan buku rujukan tepat untuk (a) memperbaiki logika timer PLC yang salah, (b) mengatur jarak pandang fisik panel tombol operator, dan (c) membangun komunikasi antar-PLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi teknis di dalam buku-buku rujukan tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: seluruh bab Buku 21; menjadi jembatan akhir menuju rumpun terkait di cabang Kontrol Mekatronika dan Robotika. Sumber: Boyer (2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan seluruh disiplin (pemrograman PLC, komunikasi fieldbus, ergonomi fisik, dan BI) ke dalam satu proyek desain layar SCADA tanpa pembagian peran.</p>

  </details>

</details>
