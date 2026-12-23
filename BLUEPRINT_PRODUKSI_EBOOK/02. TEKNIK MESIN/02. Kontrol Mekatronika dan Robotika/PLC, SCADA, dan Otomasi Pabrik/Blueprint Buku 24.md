<h1>Pabrik yang Berbisik: IIoT, MQTT, dan Industri 4.0 dari Lapangan ke ERP</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok PLC, SCADA, dan Otomasi Pabrik | Blueprint Buku 24 | Cakupan 20 bab, 102 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Konsep industri 4.0 dan digitalisasi pabrik: konektivitas shop floor → cloud; protokol IIoT: MQTT (ISO/IEC 20922:2016) dan OPC UA (IEC 62541); edge device dan gateway; digital twin pengantar; integrasi MES–ERP tingkat pengantar; monitoring kondisi mesin — penerapan OEE di sisi mesin ada di Buku 55 (Kontrol Mekatronika dan Robotika); infrastruktur data untuk analitik; roadmap adopsi bertahap; studi kasus lini produksi terhubung. Implementasi klien MQTT di perangkat, TLS, dan OTA ada di Buku 67 (Kontrol Mekatronika dan Robotika). TIDAK membahas machine learning dan analitik prediktif mendalam (milik cabang Kecerdasan Artifisial dan Pembelajaran Mesin di bidang 08 ILMU KOMPUTER), tidak membahas implementasi klien MQTT di perangkat, TLS, dan OTA (milik Buku 67), tidak membahas cloud computing detail (di luar cakupan seri ini), dan tidak membahas ERP implementasi lengkap (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>ISO/IEC 20922:2016. <em>Information technology — Message Queuing Telemetry Transport (MQTT) v3.1.1</em>. Geneva: ISO/IEC.</li>
<li>IEC 62541-14:2020. <em>OPC unified architecture — Part 14: PubSub</em>. Geneva: IEC.</li>
<li>ANSI/ISA-95.00.01-2018. <em>Enterprise-Control System Integration — Part 1: Models and Terminology</em>. Research Triangle Park: ISA.</li>
<li>Boyes, H., Hallaq, B., Cunningham, J., &amp; Watson, T. (2018). The industrial internet of things (IIoT): An analysis framework. <em>Computers in Industry</em>, 101, 1–12.</li>
<li>Hankel, M., &amp; Rexroth, B. (2015). <em>The Reference Architectural Model Industrie 4.0 (RAMI 4.0)</em>. Frankfurt: ZVEI.</li>
<li>Kagermann, H., Wahlster, W., &amp; Helbig, J. (2013). <em>Recommendations for Implementing the Strategic Initiative INDUSTRIE 4.0</em>. Berlin: acatech.</li>
<li>Kritzinger, W., Karner, M., Traar, G., Henjes, J., &amp; Sihn, W. (2018). Digital Twin in manufacturing: A categorical literature review and classification. <em>IFAC-PapersOnLine</em>, 51(11), 1016–1022.</li>
<li>Shi, W., Cao, J., Zhang, Q., Li, Y., &amp; Xu, L. (2016). Edge computing: Vision and challenges. <em>IEEE Internet of Things Journal</em>, 3(5), 637–646.</li>
<li>Wollschlaeger, M., Sauter, T., &amp; Jasperneite, J. (2017). The future of industrial communication: Automation networks in the era of the Internet of Things and Industry 4.0. <em>IEEE Industrial Electronics Magazine</em>, 11(1), 17–27.</li>
<li>ISO 20816-1:2016. <em>Mechanical vibration — Measurement and evaluation of machine vibration — Part 1: General guidelines</em>. Geneva: ISO.</li>
<li>ISO/IEC 25012:2008. <em>Software engineering — Software product Quality Requirements and Evaluation (SQuaRE) — Data quality model</em>. Geneva: ISO/IEC.</li>
<li>IEC 62443-1-1:2009. <em>Industrial communication networks — Network and system security — Part 1-1: Terminology, concepts and models</em>. Geneva: IEC.</li>
</ul>

<h2>Daftar Bab Buku 24</h2>

<details>
<summary><h2>Bab 1: Arsitektur Industri 4.0 dan Piramida Otomasi Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pergeseran dari hierarki ISA-95 kaku menuju konektivitas jaringan datar yang menghubungkan lantai produksi hingga ERP.</p>
  <details>
  <summary><h3>A. Evolusi Industri 1.0 hingga Industri 4.0</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan lompatan teknologi dari mekanisasi uap, listrik massal, otomasi PLC, hingga sistem siber-fisik terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lompatan teknologi dari mekanisasi uap, listrik massal, otomasi PLC, hingga sistem siber-fisik terhubung.</p>
  <h4>Poin bahasan</h4><p>Industri 4.0 memadukan mesin fisik dengan jaringan data, komputasi awan, dan umpan balik waktu-nyata. Fokus utamanya bukan sekadar mempercepat mesin, melainkan visibilitas dan fleksibilitas seluruh rantai pasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep Industrie 4.0 bertumpu pada interoperabilitas, transparansi informasi, bantuan teknis, dan keputusan terdesentralisasi (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan: 1.0 Mekanisasi → 2.0 Elektrifikasi → 3.0 Otomasi PLC → 4.0 Konektivitas IIoT &amp; Cyber-Physical.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik botol yang awalnya mencatat jumlah reject di kertas setiap akhir shift beralih ke penghitung sensor otomatis yang langsung mengirim ringkasan ke dashboard manajer tiap menit. Latihan: sebutkan dua manfaat langsung visibilitas data waktu-nyata bagi supervisor produksi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur konsep konektivitas pabrik; sejarah ekonomi industri luas tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap membeli satu robot baru sudah berarti pabrik otomatis menjadi Industri 4.0.</p>
  </details>
  <details>
  <summary><h3>B. Piramida Otomasi ISA-95 vs Unified Namespace</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan alur data vertikal bertingkat pada ISA-95 dengan arsitektur berbasis broker pada IIoT modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan alur data vertikal bertingkat pada ISA-95 dengan arsitektur berbasis broker pada IIoT modern.</p>
  <h4>Poin bahasan</h4><p>Pada piramida ISA-95 tradisional, data bergerak naik selangkah demi selangkah dari sensor, PLC, SCADA, MES, hingga ERP. Pendekatan Unified Namespace (UNS) memakai broker pusat agar setiap sistem cukup berlangganan topik yang dibutuhkannya.</p>
  <h4>Definisi &amp; notasi</h4><p>ISA-95 membagi sistem manufaktur menjadi Level 0 (fisik) hingga Level 4 (perencanaan bisnis ERP; ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah koneksi titik-ke-titik N sistem = N·(N − 1)/2; arsitektur broker pusat hanya butuh N koneksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghubungkan 10 aplikasi pabrik secara langsung membutuhkan 45 integrasi khusus, sedangkan melalui satu broker terpusat cukup 10 sambungan. Latihan: hitung jumlah koneksi titik-ke-titik untuk 16 sistem tanpa broker.</p>
  <h4>Batas Cakupan</h4><p>Membahas perbandingan topologi data pabrik; konfigurasi detail ERP di luar cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan MQTT pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membangun jembatan skrip titik-ke-titik baru setiap kali ada dashboard analitik tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi Teknologi Operasional (OT) dan Teknologi Informasi (IT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali perbedaan prioritas keandalan waktu-nyata OT dibanding fleksibilitas dan kerahasiaan data IT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan prioritas keandalan waktu-nyata OT dibanding fleksibilitas dan kerahasiaan data IT.</p>
  <h4>Poin bahasan</h4><p>Jaringan OT (PLC, drive, SCADA) mengutamakan ketersediaan tinggi dan determinisme milidetik agar mesin tidak berhenti. Jaringan IT (ERP, database, cloud) memprioritaskan kerahasiaan, kapasitas olah besar, dan pembaruan perangkat lunak rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>Model CIA/AIC menegaskan bahwa prioritas IT adalah Confidentiality, sedangkan OT adalah Availability (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas: IT (C → I → A) vs OT (A → I → C).</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang pembaruan otomatis sistem operasi pada PC kendali lantai pabrik di jam produksi dapat menghentikan lini selama 30 menit — pelanggaran prinsip ketersediaan OT. Latihan: mengapa tim IT dan OT wajib menyepakati jadwal perawatan bersama?</p>
  <h4>Batas Cakupan</h4><p>Konsep tata kelola konvergensi; implementasi firewall detail dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan keamanan siber jaringan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan PLC langsung ke jaringan Wi-Fi kantor tanpa segmentasi.</p>
  </details>
  <details>
  <summary><h3>D. Model Referensi RAMI 4.0 Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca tiga sumbu utama arsitektur referensi RAMI 4.0: lapisan arsitektur, siklus hidup aset, dan hierarki pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tiga sumbu utama arsitektur referensi RAMI 4.0: lapisan arsitektur, siklus hidup aset, dan hierarki pabrik.</p>
  <h4>Poin bahasan</h4><p>Reference Architectural Model Industrie 4.0 (RAMI 4.0) menyediakan peta bersama agar vendor mesin, pengembang perangkat lunak, dan pemilik pabrik memakai istilah yang selaras. Sumbu lapisan menghubungkan aset fisik hingga logika bisnis.</p>
  <h4>Definisi &amp; notasi</h4><p>RAMI 4.0 memadukan lapisan Aset, Integrasi, Komunikasi, Informasi, Fungsional, dan Bisnis dalam satu kubus tiga dimensi (Hankel &amp; Rexroth, 2015).</p>
  <h4>Rumus &amp; prosedur</h4><p>Enam lapisan vertikal: Asset → Integration → Communication → Information → Functional → Business.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor suhu motor berada di lapisan Aset, gateway Modbus-ke-MQTT di Integrasi, protokol MQTT di Komunikasi, skema JSON di Informasi, dan kalkulasi jadwal perawatan di Bisnis. Latihan: tempatkan aplikasi ERP pada sumbu lapisan RAMI 4.0.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan peta konseptual; tidak membahas spesifikasi formal IEC PAS 63088 penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur standar protokol Bab 4 hingga Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran di lapisan dashboard bisnis tanpa membereskan lapisan aset dan integrasi.</p>
  </details>
  <details>
  <summary><h3>E. Nilai Bisnis Konektivitas Shop Floor ke ERP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi masalah pabrik nyata yang diselesaikan konektivitas data dari mesin ke tingkat perencanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi masalah pabrik nyata yang diselesaikan konektivitas data dari mesin ke tingkat perencanaan.</p>
  <h4>Poin bahasan</h4><p>Konektivitas lintas lapisan memangkas waktu tunda informasi antara kejadian di mesin dan tindakan manajemen. Jadwal kerja, stok bahan baku, status kualitas, dan catatan perawatan terhubung otomatis tanpa salin ulang manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi vertikal mengurangi jeda pelaporan (information latency) dari harian menjadi hitungan detik atau menit (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metrik manfaat utama: penurunan downtime tak terencana, akurasi inventori WIP, dan kecepatan reaksi cacat mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika mesin cetak mengabarkan habisnya bahan baku secara otomatis ke MES, gudang menyiapkan rol baru sebelum mesin sempat berhenti menunggu. Latihan: sebutkan satu proses pencatatan kertas di pabrik yang paling rawan salah ketik.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi manfaat tingkat manajerial.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan penyusunan roadmap adopsi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan jutaan data mesin per detik tanpa tahu keputusan operasional apa yang ingin diperbaiki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fondasi Konektivitas Shop Floor dan Pengambilan Data Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengambil data operasional dari mesin modern maupun mesin tua (brownfield) secara aman.</p>
  <details>
  <summary><h3>A. Klasifikasi Aset: Greenfield vs Brownfield</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan strategi konektivitas mesin baru yang sudah ber-port Ethernet dari mesin tua tanpa interface digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan strategi konektivitas mesin baru yang sudah ber-port Ethernet dari mesin tua tanpa interface digital.</p>
  <h4>Poin bahasan</h4><p>Mesin baru (greenfield) umumnya sudah menyediakan OPC UA atau Ethernet/IP bawaan pabrik. Mesin lama (brownfield) yang masih bekerja baik memerlukan sensor tambahan (retrofit) atau pembacaan sinyal PLC lawas tanpa mengganggu program asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi retrofit menambahkan sensor non-intrusif di luar sirkuit kendali utama guna menjaga keselamatan dan garansi mesin (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalur brownfield umum: Sensor arus clamp-on (CT) / sensor fotoelektrik → Edge I/O → MQTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengetahui status nyala-mati mesin bubut keluaran 1998, cukup pasang trafo arus belah (split-core CT) di kabel daya motor utama menuju modul I/O nirkabel. Latihan: sebutkan dua keuntungan memakai sensor eksternal non-intrusif pada mesin tua.</p>
  <h4>Batas Cakupan</h4><p>Strategi akuisisi data lapangan; perakitan panel listrik motor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data bagi gateway pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengubah paksa kode ladder PLC mesin produksi aktif hanya demi membaca satu sinyal status.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Tag dan Variabel Kritis Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun daftar tag minimum yang benar-benar diperlukan untuk pemantauan status, kualitas, dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar tag minimum yang benar-benar diperlukan untuk pemantauan status, kualitas, dan perawatan.</p>
  <h4>Poin bahasan</h4><p>Merekam semua register PLC justru membebani jaringan dan biaya penyimpanan. Fokuslah pada tiga kelompok inti: status operasional (Running, Idle, Fault), penghitung hasil (Good, Reject), dan parameter kesehatan (arus, suhu, getaran, tekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip minimasi data menetapkan laju sampling berbeda untuk tiap jenis variabel sesuai dinamika fisiknya (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh laju sampling: status mesin (event-driven/perubahan), jumlah produksi (1 s), temperatur bantalan (10–60 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan perubahan suhu oli tangki tiap 10 ms hanya memboroskan ruang disk; sampling tiap 10 s dengan filter perubahan (deadband 0,5 C) memangkas ukuran data 99%. Latihan: tentukan laju sampling wajar untuk penghitung produk berkecepatan 2 unit per detik.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan variabel data operasional.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perhitungan OEE lintas buku di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai laju polling 100 ms seragam untuk ratusan variabel lambat.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka Jaringan Industri Umum (Modbus, Profinet, EtherNet/IP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran protokol fieldbus lokal dan mengapa data perlu diterjemahkan di lapisan edge sebelum ke cloud.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran protokol fieldbus lokal dan mengapa data perlu diterjemahkan di lapisan edge sebelum ke cloud.</p>
  <h4>Poin bahasan</h4><p>Di lantai pabrik, PLC umumnya berkomunikasi memakai Modbus TCP/RTU, PROFINET, atau EtherNet/IP. Protokol ini cepat untuk kendali lokal tetapi tidak dirancang membawa enkripsi web, skema data kaya, atau melintasi internet.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol OT klasik memakai model polling periodik tanpa autentikasi modern maupun struktur penamaan semantik (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisan translasi: [Modbus/PROFINET] → Edge Gateway → [MQTT/OPC UA].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gateway membaca register Modbus 40001 dan menerbitkannya ke broker sebagai JSON berlabel <code>lini1/press2/tekanan_bar</code>. Latihan: sebutkan dua kelemahan mengirim trafik Modbus TCP mentah langsung melintasi internet publik.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan antarmuka menuju edge; pemrograman PLC spesifik ada di buku lain rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Dasar kebutuhan gateway di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuka port 502 Modbus TCP langsung ke jaringan publik agar bisa dibaca dari luar pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Bandwidth dan Volume Data Harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperkirakan kebutuhan kuota jaringan serta kapasitas penyimpanan berdasarkan jumlah tag dan frekuensi kirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kebutuhan kuota jaringan serta kapasitas penyimpanan berdasarkan jumlah tag dan frekuensi kirim.</p>
  <h4>Poin bahasan</h4><p>Sebelum menyewa layanan cloud atau jaringan seluler, hitung estimasi byte per pesan dikalikan jumlah perangkat dan frekuensi pengiriman. Perhitungan sederhana ini mencegah kejutan tagihan data bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Total volume data harian V_hari = N_pesan · Ukuran_payload · (86.400 / T_kirim) dalam satuan byte (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1 MB = 1.000.000 byte; 1 GB = 1.000 MB (basis desimal SI untuk jaringan/telekomunikasi).</p>
  <h4>Contoh &amp; latihan</h4><p>50 mesin yang masing-masing mengirim payload JSON 250 byte tiap 5 detik menghasilkan 50 x 250 x 17.280 = 216 MB/hari atau sekitar 6,5 GB/bulan (belum termasuk header TCP/IP). Latihan: hitung volume data bulanan bila interval kirim diubah ke 30 detik.</p>
  <h4>Batas Cakupan</h4><p>Estimasi perencanaan kapasitas dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan pemilihan MQTT vs JSON terkompresi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan overhead paket TCP/TLS saat menghitung kuota kartu SIM seluler untuk gateway terpencil.</p>
  </details>
  <details>
  <summary><h3>E. Report by Exception (RBE) dan Deadband</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi lalu lintas data hingga lebih dari 80% dengan hanya mengirim pesan ketika nilai berubah melampaui ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi lalu lintas data hingga lebih dari 80% dengan hanya mengirim pesan ketika nilai berubah melampaui ambang.</p>
  <h4>Poin bahasan</h4><p>Pada mode polling biasa, nilai temperatur yang diam di 45 C tetap dikirim berulang kali setiap detik. Dengan Report by Exception (RBE) dan deadband 0,5 C, pesan baru dikirim bila temperatur naik ke 45,5 C atau turun ke 44,5 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadband menyaring derau pembacaan kecil sensor agar tidak memicu pengiriman pesan sia-sia (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim hanya bila |X_baru - X_terakhir| ≥ deadband, atau saat heartbeat berkala (misal tiap 5 menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal status motor yang berubah hanya 10 kali per hari membutuhkan kurang dari 3 KB data per hari memakai RBE, dibandingkan ratusan KB pada mode polling 1 detik. Latihan: mengapa sinyal heartbeat berkala tetap diperlukan walau RBE aktif?</p>
  <h4>Batas Cakupan</h4><p>Teknik efisiensi pengiriman data IIoT.</p>
  <h4>Keterkaitan</h4><p>Mendasari efisiensi bandwidth MQTT Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyetel deadband terlalu lebar sehingga lonjakan gangguan singkat luput terekam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Edge Device, Gateway Industri, dan Komputasi Tepi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fungsi perangkat tepi (edge) sebagai penerjemah protokol, penyangga data lokal, dan penyaring sebelum cloud.</p>
  <details>
  <summary><h3>A. Fungsi Inti Industrial Edge Gateway</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi empat peran utama gateway: translasi protokol, pemrosesan awal, penyangga sementara, dan keamanan akses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat peran utama gateway: translasi protokol, pemrosesan awal, penyangga sementara, dan keamanan akses.</p>
  <h4>Poin bahasan</h4><p>Gateway industri berdiri di antara mesin dan jaringan IT/cloud. Ia membaca data dari PLC melalui port serial/Ethernet lokal, menstandarkan formatnya, mengenkripsi koneksi keluar, serta menyembunyikan perangkat OT dari akses luar langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Komputasi tepi (edge computing) memindahkan sebagian pemrosesan data dekat ke sumber fisiknya guna menekan latensi dan bandwidth (Shi et al., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur edge: Akuisisi Lokal → Validasi/Agregasi → Buffer Lokal → Kirim Terenkripsi (Outbound Only).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gateway di panel listrik mengumpulkan 80 tag dari tiga PLC berbeda, menghitung rata-rata per menit, lalu mengirim satu pesan ringkas per menit ke server pusat. Latihan: sebutkan manfaat utama kebijakan koneksi outbound-only bagi keamanan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur perangkat keras dan fungsi dasar; implementasi kode klien TLS/OTA ada di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Jembatan dari Bab 2 ke protokol Bab 4–7.</p>
  <h4>Kesalahan umum</h4><p>Memasang mini-PC konsumer berpendingin kipas murah di dalam panel bersuhu 55 C dan berdebu.</p>
  </details>
  <details>
  <summary><h3>B. Store-and-Forward untuk Ketahanan Putus Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tidak ada data produksi hilang ketika koneksi internet menuju server atau cloud terputus sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada data produksi hilang ketika koneksi internet menuju server atau cloud terputus sementara.</p>
  <h4>Poin bahasan</h4><p>Jaringan pabrik atau tautan internet sering mengalami gangguan singkat. Fitur store-and-forward menyimpan pesan sementara beserta penanda waktu (timestamp) asli di memori lokal gateway, lalu mengirimkannya berurutan begitu koneksi pulih.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffer lokal wajib menyimpan timestamp akuisisi asli (source timestamp) agar urutan grafik riwayat tidak berantakan saat dikirim ulang (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas buffer waktu = Ukuran_memori_tersedia / Laju_data_terkompresi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gateway dengan memori bebas 500 MB dan laju simpan 5 MB/jam sanggup menampung data produksi utuh selama 100 jam (lebih dari 4 hari) saat internet putus. Latihan: berapa hari daya tampung jika laju data naik menjadi 10 MB/jam?</p>
  <h4>Batas Cakupan</h4><p>Konsep ketahanan data operasional.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan historis data Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirim data ulang tanpa timestamp asli sehingga seluruh produksi 2 jam tercatat di satu detik yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Komputasi Tepi vs Komputasi Cloud</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memutuskan analisis mana yang wajib diproses lokal di mesin dan mana yang layak dikirim ke server pusat atau cloud.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan analisis mana yang wajib diproses lokal di mesin dan mana yang layak dikirim ke server pusat atau cloud.</p>
  <h4>Poin bahasan</h4><p>Keputusan cepat seperti alarm henti getaran atau penyaringan sinyal berfrekuensi tinggi (kHz) ideal diproses di edge. Sebaliknya, agregasi lintas pabrik, penyimpanan bertahun-tahun, dan pelaporan manajemen dikelola di cloud atau server data center.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian beban edge–cloud menyeimbangkan latensi respons, biaya transmisi, dan kebutuhan daya komputasi (Shi et al., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Latensi kurang dari 100 ms &amp; volume mentah besar → Edge; Agregasi historis &amp; lintas lokasi → Cloud/On-premise Server.</p>
  <h4>Contoh &amp; latihan</h4><p>Data getaran bantalan berkecepatan 10 kHz diringkas di edge menjadi nilai RMS dan puncak spektrum per 10 detik sebelum dikirim ke cloud. Latihan: beri satu contoh keputusan yang berbahaya jika harus menunggu respons internet cloud.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan arsitektur sistem; pemodelan machine learning mendalam milik Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan perancangan infrastruktur data Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh gelombang mentah frekuensi tinggi 10 kHz langsung ke penyimpanan cloud.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Waktu (NTP/PTP) dan Akurasi Timestamp</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan jam seluruh gateway, PLC, dan server selaras agar korelasi sebab-akibat antar mesin akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jam seluruh gateway, PLC, dan server selaras agar korelasi sebab-akibat antar mesin akurat.</p>
  <h4>Poin bahasan</h4><p>Jika jam pada mesin pengisi maju 4 menit dibanding jam pada mesin pelabel, analisis urutan gangguan lintas lini akan salah membaca mana yang berhenti lebih dulu. Protokol NTP (Network Time Protocol) menyinkronkan waktu secara otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>NTP standar mencapai akurasi milidetik di jaringan lokal LAN; selalu simpan timestamp dalam format standar UTC ISO 8601 (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baku: <code>YYYY-MM-DDTHH:MM:SS.sssZ</code> (contoh: <code>2026-12-23T10:15:30.250Z</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Server NTP lokal di ruang server pabrik menyelaraskan 30 gateway setiap jam sehingga lonjakan alarm lintas lima stasiun tersusun rapi dalam urutan kronologis nyata. Latihan: mengapa penyimpanan UTC lebih aman dibanding waktu lokal?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola sinkronisasi waktu dasar.</p>
  <h4>Keterkaitan</h4><p>Wajib bagi pemetaan kejadian di MES Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan zona waktu campuran tanpa indikator offset pada data log produksi.</p>
  </details>
  <details>
  <summary><h3>E. Ketahanan Lingkungan Perangkat Edge Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih spesifikasi perangkat keras panel meliputi rentang suhu, daya 24 VDC, tanpa kipas, dan pemasangan DIN-rail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih spesifikasi perangkat keras panel meliputi rentang suhu, daya 24 VDC, tanpa kipas, dan pemasangan DIN-rail.</p>
  <h4>Poin bahasan</h4><p>Perangkat IT kantor biasanya dirancang untuk suhu ruang 20–25 C. Gateway industri membutuhkan desain fanless, rentang suhu kerja −20 hingga +60 C, suplai 24 VDC yang sama dengan PLC, dan rumah logam tahan interferensi EMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi lingkungan industri menjamin MTBF tinggi di dekat motor daya besar dan getaran panel (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek spesifikasi minimum: 24 VDC input, fanless heatsink, DIN-rail mount, suhu -20..+60 C, watchdog timer hardware.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti Raspberry Pi beradaptor colokan listrik dengan edge gateway DIN-rail 24 VDC menghilangkan gangguan restart acak akibat panas panel musim kemarau. Latihan: sebutkan fungsi hardware watchdog timer pada gateway terpencil.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan perangkat keras operasional.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan jangka panjang proyek Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan gateway Wi-Fi di dalam kotak panel besi tertutup rapat yang memblokir sinyal radio.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Protokol IIoT: MQTT (ISO/IEC 20922:2016) Konsep Inti</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur publish-subscribe MQTT, peran broker, serta alasan dominasinya pada konektivitas pabrik.</p>
  <details>
  <summary><h3>A. Pola Publish–Subscribe vs Request–Response</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan cara kerja komunikasi asinkron berbasis perantara (broker) dari komunikasi polling HTTP/Modbus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cara kerja komunikasi asinkron berbasis perantara (broker) dari komunikasi polling HTTP/Modbus.</p>
  <h4>Poin bahasan</h4><p>Pada pola request–response, klien harus terus bertanya ke server setiap detik meski tidak ada data baru. Pada pola publish–subscribe MQTT, perangkat pengirim (publisher) cukup mendorong data ke broker, dan siapa pun yang berminat (subscriber) langsung menerimanya.</p>
  <h4>Definisi &amp; notasi</h4><p>MQTT distandarkan sebagai ISO/IEC 20922:2016 (versi 3.1.1) sebagai protokol pengiriman pesan ringan berbasis TCP/IP (ISO/IEC 20922:2016; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga komponen inti: Publisher (pengirim) → Broker (perantara) → Subscriber (penerima).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sensor tekanan mengirim satu pesan ke broker; secara otomatis aplikasi SCADA, database historis, dan dashboard mobile menerima salinan pesan tanpa menambah beban sensor. Latihan: sebutkan dua keuntungan decoupling pengirim dan penerima.</p>
  <h4>Batas Cakupan</h4><p>Tingkat konsep dan arsitektur; implementasi kode klien di mikrokontroler, TLS, dan OTA ada di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama topik Bab 5 dan perbandingan OPC UA Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira publisher dan subscriber saling mengetahui alamat IP satu sama lain.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Header dan Ketahanan Jaringan Tak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa header kecil MQTT (minimal 2 byte) sangat hemat dibandingkan beban header HTTP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa header kecil MQTT (minimal 2 byte) sangat hemat dibandingkan beban header HTTP.</p>
  <h4>Poin bahasan</h4><p>Satu permintaan HTTP REST membawa ratusan byte teks header di setiap pengiriman. Sebaliknya, paket dasar MQTT dimulai hanya dari 2 byte header tetap, menjadikannya sangat ideal untuk jaringan seluler atau pabrik berbandwidth terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO/IEC 20922:2016 merancang paket kontrol ringkas untuk lingkungan mesin-ke-mesin (M2M) dengan latensi tak menentu (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio efisiensi: payload 20 byte pada MQTT ≈ 25–30 byte total, sedangkan pada HTTP dapat mencapai 300+ byte.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100.000 pesan per hari, penghematan 270 byte overhead per pesan menghemat 27 MB/hari atau 810 MB/bulan per lini. Latihan: sebutkan jenis jaringan pabrik tempat efisiensi header MQTT paling terasa.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi teknis efisiensi protokol.</p>
  <h4>Keterkaitan</h4><p>Terkait perhitungan bandwidth Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai koneksi baru buka-tutup (connect/disconnect) untuk setiap satu pesan MQTT alih-alih sesi persisten.</p>
  </details>
  <details>
  <summary><h3>C. Tingkat Kualitas Layanan: QoS 0, QoS 1, dan QoS 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih jaminan pengiriman pesan yang tepat antara kecepatan jaringan dan kepastian tidak ada pesan hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jaminan pengiriman pesan yang tepat antara kecepatan jaringan dan kepastian tidak ada pesan hilang.</p>
  <h4>Poin bahasan</h4><p>MQTT menyediakan tiga tingkat Quality of Service (QoS). QoS 0 (at most once) tercepat tanpa jaminan ulang, QoS 1 (at least once) menjamin pesan sampai walau mungkin ganda, dan QoS 2 (exactly once) menjamin sampai tepat satu kali dengan beban latensi tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO/IEC 20922:2016 mendefinisikan mekanisme jabat tangan paket PUBACK (QoS 1) dan empat langkah PUBREC/PUBREL/PUBCOMP (QoS 2) (ISO/IEC 20922, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilihan praktis: telemetri cepat tak kritis = QoS 0; alarm/hitungan produk = QoS 1; transaksi kontrol/ERP = QoS 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesan temperatur yang terlewat 1 kali pada pengiriman tiap 2 detik cukup memakai QoS 0, sedangkan pesan &#x27;Order Produksi Selesai&#x27; wajib minimal QoS 1 dengan ID unik. Latihan: mengapa QoS 1 dapat menyebabkan pesan terhitung ganda pada aplikasi penerima?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan QoS tingkat perancangan sistem.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke fitur Retained Message &amp; LWT di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan QoS 2 untuk seluruh tag sensor cepat yang membuat beban broker melonjak tak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Retained Message dan Last Will and Testament (LWT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan subscriber baru langsung mendapat status terakhir dan mendeteksi perangkat mati secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan subscriber baru langsung mendapat status terakhir dan mendeteksi perangkat mati secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Retained Message memerintahkan broker menyimpan satu pesan terakhir pada sebuah topik untuk langsung diberikan ke subscriber baru begitu terhubung. Last Will and Testament (LWT) adalah pesan otomatis yang disiarkan broker jika koneksi perangkat putus tak terduga.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua fitur inti ISO/IEC 20922:2016 menjaga transparansi status koneksi (online/offline) tanpa polling tambahan (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasi LWT umum: topik <code>.../status</code>, payload <code>offline</code> (retained), sedangkan saat connect kirim <code>online</code> (retained).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika listrik panel PLC mati mendadak, setelah jeda keep-alive broker otomatis menyiarkan <code>offline</code> ke layar supervisor sehingga gangguan terdeteksi instan. Latihan: jelaskan guna menandai pesan status koneksi sebagai retained.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan status ketersediaan perangkat.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemantauan kesehatan infrastruktur Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus retained message lama dari topik perintah kontrol sehingga perintah lama jalan kembali saat restart.</p>
  </details>
  <details>
  <summary><h3>E. Peran Keep-Alive dan Broker Redundancy</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga deteksi koneksi terputus serta ketersediaan tinggi broker sebagai pusat lalu lintas pesan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga deteksi koneksi terputus serta ketersediaan tinggi broker sebagai pusat lalu lintas pesan pabrik.</p>
  <h4>Poin bahasan</h4><p>Nilai keep-alive menentukan selang maksimum antar paket dari klien agar broker tahu perangkat masih hidup (umumnya 30–60 s). Karena seluruh sistem bergantung pada broker, lingkungan produksi kritis menyiapkan klaster broker cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme Ping Request/Response (PINGREQ/PINGRESP) memastikan sesi TCP terbuka tetap valid meski tidak ada data produksi (ISO/IEC 20922:2016; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas deteksi mati broker ≈ 1,5 × waktu keep-alive.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan keep-alive 30 s, broker menyatakan gateway terputus dalam waktu paling lama 45 s sejak jaringan terputus tanpa sinyal penutupan bersih. Latihan: sebutkan dampak menyetel keep-alive terlalu pendek di angka 2 s pada jaringan seluler.</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan arsitektur broker tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan keamanan dan skalabilitas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan satu broker tunggal di laptop teknisi sebagai tulang punggung produksi 24 jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Desain Hierarki Topik MQTT dan Struktur Payload Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan penamaan topik yang rapi dan konsisten serta rancangan payload JSON/Sparkplug yang mudah diolah lintas tim.</p>
  <details>
  <summary><h3>A. Struktur Topik Hierarkis Berbasis ISA-95</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun pohon topik standar <code>perusahaan/lokasi/area/lini/sel/parameter</code> agar mudah ditelusuri dan difilter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon topik standar <code>perusahaan/lokasi/area/lini/sel/parameter</code> agar mudah ditelusuri dan difilter.</p>
  <h4>Poin bahasan</h4><p>Nama topik MQTT dipisahkan garis miring maju (/) menyerupai jalur folder komputer. Mengikuti hierarki ISA-95 membuat seluruh aplikasi baru langsung memahami asal fisik setiap data tanpa membuka tabel pemetaan tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penamaan topik yang seragam menjadi fondasi Unified Namespace (UNS) di seluruh fasilitas pabrik (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola baku: <code>enterprise/site/area/line/cell/metric</code> (huruf kecil, tanpa spasi, tanpa karakter khusus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <code>nusantara/bekasi/kemasan/lini02/filler01/suhu_c</code>. Wildcard <code>nusantara/bekasi/kemasan/+/+/status</code> langsung memantau seluruh mesin kemasan. Latihan: tuliskan pola topik untuk arus motor pada pompa 3 di utilitas pabrik Surabaya.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola penamaan tingkat arsitektur.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada integrasi MES/ERP Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai nama acak tidak berpola seperti <code>data_mesin_budi_final</code> yang tidak bisa di-filter wildcard.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan Wildcard Satu Tingkat (+) dan Multi-Tingkat (#)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan filter langganan broker untuk mengumpulkan kelompok data secara fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan filter langganan broker untuk mengumpulkan kelompok data secara fleksibel.</p>
  <h4>Poin bahasan</h4><p>Tanda tambah (+) menggantikan tepat satu tingkat hierarki topik, sedangkan tanda pagar (#) menangkap seluruh tingkat di bawahnya dan hanya boleh berada di posisi paling akhir. Penggunaan tepat menyederhanakan langganan aplikasi SCADA dan analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO/IEC 20922:2016 menetapkan aturan ketat sintaksis wildcard pada pesan SUBSCRIBE, bukan PUBLISH (ISO/IEC 20922, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p><code>a/+/c</code> cocok dengan <code>a/b/c</code> tetapi tidak dengan <code>a/b/x/c</code>; <code>a/#</code> cocok dengan seluruh anak cabang <code>a</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi OEE berlangganan <code>pabrik/lini01/+/output_pcs</code> untuk menerima hitungan produksi semua stasiun di Lini 01 tanpa perlu mendaftar ulang saat stasiun baru ditambahkan. Latihan: apakah topik <code>#/suhu</code> valid menurut spesifikasi MQTT?</p>
  <h4>Batas Cakupan</h4><p>Sintaksis penyaringan langganan standar.</p>
  <h4>Keterkaitan</h4><p>Mendukung arsitektur UNS Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Berlangganan langsung ke <code>#</code> di aplikasi laporan ringan sehingga kebanjiran seluruh pesan debugging pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Format Payload: JSON vs Biner Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan keterbacaan manusia pada JSON terhadap efisiensi ukuran data pada format biner seperti Protobuf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keterbacaan manusia pada JSON terhadap efisiensi ukuran data pada format biner seperti Protobuf.</p>
  <h4>Poin bahasan</h4><p>JSON paling ramah bagi pengembang dan mudah di-debug karena memuat nama kunci dan nilai secara eksplisit. Untuk skala sangat besar atau tautan satelit/seluler mahal, format biner (seperti Sparkplug B berbasis Protobuf) memangkas ukuran paket hingga 60%–80%.</p>
  <h4>Definisi &amp; notasi</h4><p>JSON (RFC 8259) menyediakan pertukaran data mandiri berbasis teks, sedangkan Protobuf menyandikan tipe data dalam skema biner ringkas (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh JSON minimal: <code>{&quot;ts&quot;:&quot;2026-12-23T10:00:00Z&quot;,&quot;v&quot;:6.2,&quot;u&quot;:&quot;bar&quot;,&quot;q&quot;:&quot;good&quot;}</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Payload JSON 85 byte berisi nilai, satuan, kualitas, dan waktu sangat mudah dibaca tim perawatan; bila dikirim jutaan kali per hari melalui kuota seluler, Protobuf menekannya menjadi sekitar 20 byte. Latihan: sebutkan manfaat menyertakan field kualitas (<code>good</code>/<code>bad</code>) dalam payload sensor.</p>
  <h4>Batas Cakupan</h4><p>Perancangan skema data operasional.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke konsep Sparkplug B di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengirim angka mentah seperti <code>62</code> tanpa keterangan satuan apakah 6,2 bar atau 62 psi.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Spesifikasi Sparkplug B untuk IIoT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal standar industri di atas MQTT yang menyeragamkan penemuan otomatis perangkat (Birth/Death) dan skema metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal standar industri di atas MQTT yang menyeragamkan penemuan otomatis perangkat (Birth/Death) dan skema metrik.</p>
  <h4>Poin bahasan</h4><p>MQTT murni tidak mengatur isi payload atau cara menyatakan status online perangkat. Sparkplug B menambahkan aturan baku: struktur topik <code>spBv1.0/...</code>, pesan <code>NBIRTH</code>/<code>DBIRTH</code> untuk katalog tag otomatis, serta <code>NDEATH</code>/<code>DDEATH</code> untuk deteksi putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Eclipse Sparkplug B menstandarkan interoperability MQTT di lingkungan industri OT agar sistem SCADA mengenali perangkat baru tanpa impor manual tag (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipe pesan kunci: NBIRTH (node lahir), DBIRTH (device lahir), NDATA/DDATA (perubahan data), DDEATH (device mati).</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu gateway baru dihubungkan ke broker dengan Sparkplug B, sistem SCADA pusat otomatis menemukan 45 tag temperatur dan tekanan beserta tipe datanya. Latihan: mengapa standar Sparkplug B sangat membantu saat mengelola ratusan gateway lintas merek?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan arsitektur konseptual Sparkplug B; pengkodean klien tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi MQTT standar dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua broker MQTT secara otomatis memahami skema Sparkplug tanpa pustaka/klien kompatibel.</p>
  </details>
  <details>
  <summary><h3>E. Tata Kelola Skema, Versi, dan Kualitas Data</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kestabilan aplikasi hilir ketika format payload suatu mesin diperbarui di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kestabilan aplikasi hilir ketika format payload suatu mesin diperbarui di masa depan.</p>
  <h4>Poin bahasan</h4><p>Mengubah nama field <code>suhu</code> menjadi <code>temp_c</code> secara tiba-tiba akan merusak seluruh dashboard dan skrip database yang sudah berjalan. Terapkan penomoran versi skema (misal <code>v1</code>, <code>v2</code>) dan tambahkan field baru tanpa menghapus field lama secara mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Manajemen evolusi skema (backward compatibility) mencegah gangguan berantai di ekosistem analitik pabrik (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perubahan aman: tambah field opsional baru diperbolehkan; ganti nama/hapus field lama wajib terbit di topik versi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim data menambahkan informasi kelembapan <code>rh</code> sebagai kunci opsional pada payload <code>v1</code> sehingga aplikasi dashboard lama tetap berjalan normal tanpa error parsing. Latihan: sebutkan dampak tidak mendokumentasikan satuan data pada kamus tag pabrik.</p>
  <h4>Batas Cakupan</h4><p>Prinsip tata kelola data lintas tim.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan penyimpanan historis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tipe data angka menjadi string teks di tengah produksi tanpa pemberitahuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: OPC UA (IEC 62541): Model Informasi dan Interoperabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur OPC Unified Architecture sebagai standar komunikasi lintas vendor yang membawa makna semantik data.</p>
  <details>
  <summary><h3>A. Dari OPC Classic (DCOM) ke OPC UA Lintas Platform</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan keunggulan OPC UA yang bebas ketergantungan Windows dan mudah melewati firewall secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan OPC UA yang bebas ketergantungan Windows dan mudah melewati firewall secara aman.</p>
  <h4>Poin bahasan</h4><p>OPC Classic era lama bergantung pada teknologi Microsoft DCOM yang sulit dikonfigurasi di jaringan modern dan rentan celah keamanan. OPC UA (IEC 62541) bersifat lintas platform (Windows, Linux, embedded PLC) dan memakai satu port TCP terenkripsi.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 62541 menstandarkan komunikasi pabrik yang aman, mandiri platform, dan berbasis model informasi objek (IEC 62541-14:2020; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Port default standar OPC UA TCP: 4840 (dapat dikonfigurasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PLC Linux modern dapat langsung bertindak sebagai OPC UA Server tanpa PC perantara Windows dan dibaca langsung oleh sistem MES di server cloud privat. Latihan: sebutkan dua masalah utama OPC Classic berbasis DCOM.</p>
  <h4>Batas Cakupan</h4><p>Konsep arsitektur tingkat sistem; konfigurasi sertifikat detail di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan MQTT pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih integrasi OPC Classic lama pada proyek mesin pabrik baru yang lintas sistem operasi.</p>
  </details>
  <details>
  <summary><h3>B. Information Model dan Address Space</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bagaimana OPC UA memaketkan nilai data bersama konteks, satuan, tipe, dan relasi objeknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana OPC UA memaketkan nilai data bersama konteks, satuan, tipe, dan relasi objeknya.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari register Modbus yang hanya berupa angka tanpa nama di alamat 40001, OPC UA menyusun data sebagai objek berjenjang di dalam Address Space. Sebuah objek <code>Motor1</code> memuat properti <code>Arus</code>, <code>Suhu</code>, <code>Rating_kW</code>, dan metode <code>Reset</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Model informasi berorientasi objek memungkinkan klien membaca makna data secara langsung lewat browsing struktur server (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Elemen Address Space: Node (Object, Variable, Method) + Reference (relasi antar Node).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat klien terhubung ke server OPC UA mesin injeksi, ia langsung melihat hierarki <code>Mesin01 → BarelPemanas → Zona1 → SuhuAktual (215,4 C)</code>. Latihan: sebutkan keuntungan browsing otomatis terhadap kecepatan integrasi mesin baru.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan semantik OPC UA.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Digital Twin pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menamai node OPC UA dengan angka register mentah seperti <code>Reg_40012</code> sehingga manfaat semantiknya hilang.</p>
  </details>
  <details>
  <summary><h3>C. Model Client–Server vs OPC UA PubSub (IEC 62541-14:2020)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan komunikasi satu-ke-satu Client–Server dengan pola siaran satu-ke-banyak PubSub di atas MQTT atau UDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komunikasi satu-ke-satu Client–Server dengan pola siaran satu-ke-banyak PubSub di atas MQTT atau UDP.</p>
  <h4>Poin bahasan</h4><p>OPC UA tradisional memakai pola Client–Server untuk permintaan langsung dan metode kontrol. Tambahan standar IEC 62541-14:2020 menghadirkan model PubSub sehingga informasi berstruktur OPC UA dapat dikirim ke banyak penerima via broker MQTT atau UDP multicast.</p>
  <h4>Definisi &amp; notasi</h4><p>EN IEC 62541-14:2020 memadukan kekuatan model informasi OPC UA dengan skalabilitas publish-subscribe (IEC 62541-14:2020; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Client–Server: baca/tulis/metode langsung. PubSub: siaran data efisien ke banyak pelanggan atau cloud.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengontrol mesin memakai OPC UA Client–Server untuk menerima resep produk dari MES, sekaligus menyiarkan metrik status lewat OPC UA PubSub ke broker MQTT analitik. Latihan: sebutkan mengapa UDP multicast PubSub cocok untuk sinkronisasi cepat di dalam LAN pabrik.</p>
  <h4>Batas Cakupan</h4><p>Pemahaman konsep dua model komunikasi OPC UA.</p>
  <h4>Keterkaitan</h4><p>Menjembatani perbandingan protokol di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap OPC UA hanya bisa dipakai dengan pola polling Client–Server satu-ke-satu.</p>
  </details>
  <details>
  <summary><h3>D. Companion Specifications untuk Standarisasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal templat model data baku per jenis industri seperti mesin injeksi plastik (Euromap 77) atau robot (OPC UA Robotics).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal templat model data baku per jenis industri seperti mesin injeksi plastik (Euromap 77) atau robot (OPC UA Robotics).</p>
  <h4>Poin bahasan</h4><p>Companion Specifications adalah kesepakatan asosiasi industri agar semua merek mesin sejenis menyajikan nama tag dan struktur objek yang sama persis. Hal ini memangkas biaya integrasi lintas merek mesin di pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar pendamping OPC UA menyatukan terminologi mesin antar vendor seperti Euromap 77 dan PackML (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaat utama: ganti merek mesin cetak injeksi tanpa menulis ulang kode antarmuka MES.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang membeli mesin injeksi dari tiga merek berbeda dapat memakai satu adaptor MES yang sama karena semuanya mematuhi struktur node Euromap 77. Latihan: sebutkan satu manfaat bisnis bila mesin pabrik mengikuti Companion Specification.</p>
  <h4>Batas Cakupan</h4><p>Wawasan standar lintas industri.</p>
  <h4>Keterkaitan</h4><p>Mempercepat penyusunan Digital Twin Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membuat skema tag kustom unik pada tiap mesin identik yang dibeli dari vendor berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan Bawaan OPC UA (Sertifikat dan Enkripsi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui lapisan keamanan bawaan OPC UA berupa enkripsi kanal, tanda tangan pesan, dan autentikasi sertifikat X.509.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui lapisan keamanan bawaan OPC UA berupa enkripsi kanal, tanda tangan pesan, dan autentikasi sertifikat X.509.</p>
  <h4>Poin bahasan</h4><p>Tidak seperti Modbus yang mengirim teks terbuka tanpa sandi, OPC UA mewajibkan kebijakan keamanan seperti Basic256Sha256 dan pertukaran sertifikat aplikasi tepercaya antara server dan klien.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan keamanan OPC UA melindungi kerahasiaan data (enkripsi) serta keaslian pengirim (tanda tangan digital; Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode keamanan: <code>None</code> (hanya uji lab terisolasi), <code>Sign</code>, <code>SignAndEncrypt</code> (wajib produksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkungan produksi, mode <code>None</code> dimatikan agar hanya klien yang sertifikatnya disetujui administrator OT yang diizinkan membaca atau menulis parameter mesin. Latihan: mengapa mode <code>None</code> tidak boleh dibiarkan aktif setelah uji coba selesai?</p>
  <h4>Batas Cakupan</h4><p>Konsep keamanan protokol tingkat arsitektur; manajemen PKI penuh ada di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan keamanan siber Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih mode <code>None</code> secara permanen hanya karena malas menyetujui pertukaran sertifikat X.509.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perbandingan Strategis: MQTT vs OPC UA vs Modbus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu tim rekayasa memilih protokol yang tepat pada tiap segmen jaringan pabrik berdasarkan kebutuhan teknis.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Fitur Inti Protokol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan Modbus TCP, MQTT, dan OPC UA pada aspek model data, arah koneksi, efisiensi, dan keamanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Modbus TCP, MQTT, dan OPC UA pada aspek model data, arah koneksi, efisiensi, dan keamanan.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu protokol tunggal yang unggul di seluruh situasi. Modbus unggul dalam kesederhanaan lokal di lantai panel, MQTT unggul dalam transmisi ringan ke cloud/multi-penerima, dan OPC UA unggul dalam kekayaan semantik serta interoperabilitas mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan protokol tepat mengoptimalkan beban CPU perangkat, bandwidth jaringan, dan biaya integrasi jangka panjang (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta umum: Sensor/Drive lokal → Modbus/PROFINET; Mesin ke Edge/MES → OPC UA; Edge ke Cloud/UNS → MQTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu lini pengemasan modern, PLC membaca inverter lewat Modbus RTU, mengekspos model mesin via OPC UA ke SCADA lokal, dan gateway meneruskannya via MQTT ke dashboard cloud pusat. Latihan: protokol mana yang paling tepat untuk koneksi seluler jarak jauh dengan kuota terbatas?</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan tingkat arsitektur.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 2, 4, 5, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu protokol tunggal untuk seluruh lapisan jaringan tanpa menimbang keterbatasannya.</p>
  </details>
  <details>
  <summary><h3>B. Skenario Penggunaan Kombinasi (Hybrid OPC UA + MQTT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang pola hibrida yang menggabungkan model semantik OPC UA di lantai pabrik dengan distribusi MQTT ke cloud.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pola hibrida yang menggabungkan model semantik OPC UA di lantai pabrik dengan distribusi MQTT ke cloud.</p>
  <h4>Poin bahasan</h4><p>Pola paling matang di pabrik modern memanfaatkan OPC UA di dalam jaringan LAN pabrik (di mana bandwidth melimpah) untuk mendapatkan model data utuh, lalu sebuah gateway mengonversi perubahan data ke MQTT agar ringan melintasi firewall menuju cloud.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur hibrida memisahkan integrasi kaya-makna lokal (OT) dari distribusi berskala luas (IT/Cloud; Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hibrida: [PLC/Mesin OPC UA] → [Edge Gateway] → [MQTT TLS Outbound] → [Cloud Broker].</p>
  <h4>Contoh &amp; latihan</h4><p>Tim pabrik tidak perlu membuka port masuk 4840 di firewall perusahaan karena gateway lokal hanya membuka koneksi keluar terenkripsi port 8883 ke broker cloud. Latihan: sebutkan dua keuntungan keamanan arsitektur hibrida ini.</p>
  <h4>Batas Cakupan</h4><p>Pola desain rujukan untuk pabrik skala menengah-besar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengirim trafik polling OPC UA Client–Server langsung melalui internet publik berlatensi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Protokol Berdasarkan Latensi dan Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas waktu respons kontrol lokal vs pelaporan telemetri asinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas waktu respons kontrol lokal vs pelaporan telemetri asinkron.</p>
  <h4>Poin bahasan</h4><p>Tugas kendali gerak cepat atau penguncian darurat (di bawah 20 ms) tidak boleh diserahkan kepada MQTT melalui cloud. Gunakan jaringan deterministik lokal (seperti PROFINET/EtherCAT) untuk kendali, dan pakai protokol IIoT khusus pemantauan serta koordinasi tingkat atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan domain kontrol waktu-nyata dari domain pemantauan mencegah gangguan internet menghentikan produksi (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas praktis: kurang dari 20 ms = Fieldbus deterministik; 100 ms–1 s = SCADA/OPC UA LAN; ≥ 1 s = MQTT/Cloud.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat koneksi internet pabrik putus 1 jam, seluruh mesin tetap memproduksi botol tanpa tersendat karena kendali berada di PLC lokal, bukan di cloud. Latihan: mengapa sinyal Emergency Stop selalu wajib hardwired atau lewat safety bus lokal?</p>
  <h4>Batas Cakupan</h4><p>Prinsip arsitektur ketersediaan tinggi OT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas cakupan dengan rumpun PLC dan keselamatan mesin.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan logika kontrol penghentian motor penting di server cloud.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya Lisensi, Perawatan, dan Ketersediaan SDM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mempertimbangkan kesiapan tim internal dan ekosistem sumber terbuka sebelum memilih tumpukan protokol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan kesiapan tim internal dan ekosistem sumber terbuka sebelum memilih tumpukan protokol.</p>
  <h4>Poin bahasan</h4><p>Solusi terbuka seperti MQTT dan OPC UA memiliki banyak pustaka gratis serta komunitas luas. Namun pemilihan akhir tetap wajib memeriksa apakah vendor PLC mendukungnya secara native atau menuntut pembelian lisensi berbayar tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya kepemilikan protokol mencakup biaya lisensi perangkat lunak, pelatihan teknisi, dan beban pemeliharaan jangka panjang (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek awal: dukungan native di PLC/SCADA yang sudah ada → biaya adaptor → kurva belajar tim OT.</p>
  <h4>Contoh &amp; latihan</h4><p>Membeli modul komunikasi OPC UA berlisensi mahal untuk PLC lama sering kali lebih boros dibanding memasang satu gateway eksternal multi-protokol seharga seperlimanya. Latihan: sebutkan dua keterampilan baru yang perlu dipelajari teknisi OT saat beralih ke MQTT/OPC UA.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan praktis implementasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyusunan roadmap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih protokol eksotis yang hanya dikuasai satu orang konsultan luar.</p>
  </details>
  <details>
  <summary><h3>E. Migrasi Bertahap dari Protokol Lama ke IIoT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan peralihan tanpa mematikan produksi dengan menambahkan jalur baca paralel (shadow read).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan peralihan tanpa mematikan produksi dengan menambahkan jalur baca paralel (shadow read).</p>
  <h4>Poin bahasan</h4><p>Pabrik yang beroperasi 24/7 tidak bisa mengganti seluruh jaringan semalam. Pasang gateway pembaca paralel di samping sistem SCADA lama untuk memvalidasi akurasi data di dashboard baru sebelum memensiunkan sistem laporan kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan paralel mengurangi risiko gangguan produksi selama periode transisi sistem (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan migrasi: 1. Pilot 1 mesin paralel; 2. Validasi akurasi angka vs catatan manual; 3. Perluas bertahap per lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bulan pertama pilot, output mesin tercatat ganda di buku kertas dan dashboard IIoT; setelah kecocokan mencapai 99,5%, pencatatan kertas dihentikan untuk mesin tersebut. Latihan: sebutkan alasan mengapa perbandingan data paralel selama 2 minggu sangat penting.</p>
  <h4>Batas Cakupan</h4><p>Strategi pelaksanaan bertahap di lapangan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perencanaan roadmap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mematikan sistem pencatatan lama pada hari pertama uji coba dashboard IIoT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Infrastruktur Jaringan Pabrik untuk Konektivitas IIoT</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan media fisik (Ethernet, Wi-Fi, LoRaWAN, seluler) serta segmentasi VLAN untuk menopang trafik IIoT.</p>
  <details>
  <summary><h3>A. Memilih Media Transmisi: Kabel Ethernet vs Nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan keandalan kabel tembaga/serat optik terhadap kemudahan instalasi Wi-Fi, LoRaWAN, dan 4G/5G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keandalan kabel tembaga/serat optik terhadap kemudahan instalasi Wi-Fi, LoRaWAN, dan 4G/5G.</p>
  <h4>Poin bahasan</h4><p>Untuk mesin stasioner di lantai pabrik, kabel Ethernet industri atau serat optik selalu menjadi pilihan paling andal dan bebas interferensi. Nirkabel (LoRaWAN/Wi-Fi/seluler) dipakai pada aset bergerak, area luas luar ruang, atau retrofit sensor cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan pabrik penuh rangka logam dan motor daya besar memicu pantulan serta redaman sinyal radio (multipath fading; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kabel untuk jalur utama/PLC tetap; pilih LoRaWAN untuk sensor baterai lambat jarak jauh; pilih 4G/5G untuk aset luar/terpencil.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengirim data dari 30 sensor kelembapan gudang memakai baterai LoRaWAN menghemat ratusan meter biaya tarik kabel dan tahan hingga 3–5 tahun per baterai. Latihan: mengapa Wi-Fi kantor kurang ideal untuk perangkat yang membutuhkan keandalan tinggi di dekat mesin las?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan media fisik tingkat perencanaan.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan pengiriman MQTT Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai koneksi Wi-Fi sinyal lemah untuk menghubungkan gateway utama seluruh lini.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Jaringan Bintang dan Ring Redundan (MRP/RSTP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjamin konektivitas pabrik tetap hidup saat satu kabel Ethernet terputus atau satu switch mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin konektivitas pabrik tetap hidup saat satu kabel Ethernet terputus atau satu switch mati.</p>
  <h4>Poin bahasan</h4><p>Pada topologi deret tunggal (daisy-chain), satu kabel putus di tengah memutus seluruh mesin sesudahnya. Topologi ring terkelola dengan protokol redundansi seperti RSTP atau MRP memulihkan jalur cadangan dalam milidetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Managed industrial switch mendukung redundansi ring dan manajemen VLAN guna menjaga ketersediaan jaringan OT (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu pemulihan tipikal: RSTP ~1–2 s; MRP kurang dari 200 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika forklift tidak sengaja memutuskan satu kabel fiber di koridor, topologi ring otomatis memutar trafik melalui sisi sebaliknya sehingga pemantauan produksi tetap berjalan tanpa jeda terasa. Latihan: sebutkan perbedaan managed switch dan unmanaged switch untuk lingkungan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Konsep ketersediaan fisik LAN pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas konektivitas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merangkai 6 unmanaged switch murah secara seri panjang tanpa dokumentasi topologi.</p>
  </details>
  <details>
  <summary><h3>C. Segmentasi VLAN dan Zona DMZ (Model Purdue)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memisahkan trafik jaringan mesin (OT), jaringan kantor (IT), dan area perantara (DMZ) untuk menekan risiko siber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan trafik jaringan mesin (OT), jaringan kantor (IT), dan area perantara (DMZ) untuk menekan risiko siber.</p>
  <h4>Poin bahasan</h4><p>Jangan pernah meletakkan PLC dan laptop karyawan dalam satu subnet datar. Model Purdue memisahkan lapisan kontrol bawah dan lapisan bisnis atas melalui zona perantara (Industrial DMZ) yang menampung broker MQTT atau server mirror data.</p>
  <h4>Definisi &amp; notasi</h4><p>Industrial DMZ memastikan tidak ada koneksi langsung dari internet maupun kantor ke jaringan PLC (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah izin firewall ketat: OT → DMZ (Outbound) dan IT → DMZ (Pull/Subscribe).</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila laptop staf keuangan terkena ransomware di jaringan IT, segmentasi DMZ dan firewall menahan serangan tersebut agar tidak bisa melompat menjangkau PLC di lantai pabrik. Latihan: komponen apa yang paling tepat ditempatkan di dalam zona IDMZ?</p>
  <h4>Batas Cakupan</h4><p>Arsitektur segmentasi jaringan dasar.</p>
  <h4>Keterkaitan</h4><p>Fondasi langsung keamanan siber Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu router Wi-Fi bersama untuk kamera CCTV, PLC mesin, dan ponsel pengunjung.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Kesehatan Jaringan dan Kualitas Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur paket hilang (packet loss), latensi, dan utilisasi bandwidth sebelum masalah mengganggu aliran data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur paket hilang (packet loss), latensi, dan utilisasi bandwidth sebelum masalah mengganggu aliran data.</p>
  <h4>Poin bahasan</h4><p>Jaringan IIoT yang sehat memiliki packet loss mendekati 0% dan latensi LAN stabil di bawah 5–10 ms. Alat pemantau SNMP pada managed switch memberi peringatan dini bila ada port yang mengalami error kabel atau badai siaran (broadcast storm).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan proaktif lapisan fisik mencegah gejala data hilang yang sering salah disalahkan pada aplikasi cloud (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator sehat LAN pabrik: Packet loss kurang dari 0,1%, Latency LAN kurang dari 10 ms, CPU switch kurang dari 60%.</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik utilisasi port switch yang mendadak naik ke 95% mengarahkan teknisi menemukan satu kabel looping yang menyebabkan pengiriman MQTT tersendat. Latihan: sebutkan dampak membiarkan konektor RJ45 berkarat di ruang lembap.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan jaringan operasional dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fitur store-and-forward Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menunggu komplain manajemen &#x27;dashboard kosong&#x27; baru memeriksa status lampu switch panel.</p>
  </details>
  <details>
  <summary><h3>E. Pengalamatan IP Statis dan Dokumentasi Jaringan OT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan skema pengalamatan IP terstruktur dan tabel aset agar pelacakan perangkat di panel cepat dan bebas bentrok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan skema pengalamatan IP terstruktur dan tabel aset agar pelacakan perangkat di panel cepat dan bebas bentrok.</p>
  <h4>Poin bahasan</h4><p>Di lingkungan OT, alamat IP statis lebih aman daripada DHCP karena memastikan gateway dan SCADA selalu menemukan PLC pada alamat yang sama setelah listrik padam. Buat tabel catatan IP, MAC address, nomor port switch, dan lokasi panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Konflik alamat IP ganda (duplicate IP) dapat langsung menjatuhkan komunikasi dua mesin secara bersamaan (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh blok rapi: <code>.1–.10</code> jaringan/switch; <code>.11–.50</code> PLC; <code>.51–.100</code> HMI/SCADA; <code>.101–.150</code> Gateway/Edge.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sebuah gateway rusak, teknisi cukup mengatur alamat IP yang sama dari tabel catatan ke unit cadangan agar komunikasi langsung kembali normal. Latihan: sebutkan bahaya mencolokkan laptop bersetel IP statis sembarangan ke jaringan OT aktif.</p>
  <h4>Batas Cakupan</h4><p>Disiplin administrasi jaringan lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Menunjang troubleshooting cepat Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh PLC dan gateway memakai IP otomatis tanpa pencatatan reservasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Digital Twin Tingkat Pengantar untuk Manufaktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep kembaran digital (digital twin), perbedaannya dari simulasi biasa, serta tingkat kematangannya.</p>
  <details>
  <summary><h3>A. Definisi Digital Twin vs Model 3D dan Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan model statis CAD, simulasi tanpa koneksi langsung, dan digital twin yang terhubung data waktu-nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan model statis CAD, simulasi tanpa koneksi langsung, dan digital twin yang terhubung data waktu-nyata.</p>
  <h4>Poin bahasan</h4><p>Model CAD hanya menggambar bentuk fisik 3D (digital model). Jika terhubung satu arah dengan aliran data langsung dari mesin fisik, itu disebut digital shadow. Baru ketika ada umpan balik dua arah (analisis/optimasi kembali ke sistem nyata), ia disebut digital twin penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kritzinger et al. (2018) membagi tingkat integrasi data menjadi Digital Model (manual), Digital Shadow (satu arah otomatis), dan Digital Twin (dua arah otomatis; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model (statis) → Shadow (fisik → digital) → Twin (fisik ↔ digital).</p>
  <h4>Contoh &amp; latihan</h4><p>Dashboard 3D yang hanya menayangkan warna hijau/merah dan suhu bantalan dari MQTT adalah digital shadow yang sangat berguna bagi pabrik pemula. Latihan: beri satu contoh fitur yang mengubah digital shadow menjadi digital twin.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep kembaran digital; pemodelan fisika elemen hingga kompleks tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aliran data terstruktur dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap animasi 3D presentasi penjualan tanpa koneksi data mesin sebagai digital twin.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Kategori Digital Twin: Produk, Proses, dan Aset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali penerapan kembaran digital pada desain benda, simulasi alur lini produksi, dan pemeliharaan satu mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penerapan kembaran digital pada desain benda, simulasi alur lini produksi, dan pemeliharaan satu mesin.</p>
  <h4>Poin bahasan</h4><p>Product twin memodelkan perilaku produk sepanjang umurnya; production/process twin mensimulasikan antrean, waktu siklus, dan bottleneck seluruh lini; asset twin memantau kesehatan satu unit spesifik seperti kompresor atau robot.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan fokus twin menentukan data sensor dan metrik yang wajib diprioritaskan di tahap awal (Kritzinger et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari cakupan terkecil ber-ROI tinggi: Asset Twin atau bottleneck lini tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan process twin lini pengepakan, insinyur menguji dampak menambah satu buffer konveyor secara virtual sebelum membeli baja fisik. Latihan: tentukan kategori twin yang paling relevan untuk memantau degradasi bantalan motor utama.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi konseptual aplikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data OEE pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membangun digital twin satu gedung pabrik utuh sejak hari pertama tanpa data dasar bersih.</p>
  </details>
  <details>
  <summary><h3>C. Fondasi Data yang Dibutuhkan untuk Digital Twin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun kebutuhan data historis, model struktur aset (AAS), dan aliran peristiwa yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kebutuhan data historis, model struktur aset (AAS), dan aliran peristiwa yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Sebuah kembaran digital akan tidak akurat tanpa data lapangan yang bersih, ber-timestamp presisi, dan terstruktur semantik. Konsep Asset Administration Shell (AAS) menyediakan wadah digital standar untuk menyimpan seluruh data satu aset.</p>
  <h4>Definisi &amp; notasi</h4><p>AAS merupakan implementasi praktis RAMI 4.0 yang menyatukan dokumen, datasheet, model 3D, dan antarmuka MQTT/OPC UA satu mesin (Hankel &amp; Rexroth, 2015).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen data twin: 1. Identitas &amp; datasheet aset; 2. Data telemetri langsung; 3. Riwayat perawatan/alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengganti pompa lama dengan model baru, AAS memastikan grafik performa teoritis dan batas alarm di kembaran digital ikut diperbarui selaras. Latihan: mengapa data sensor tanpa label satuan dapat merusak akurasi model digital twin?</p>
  <h4>Batas Cakupan</h4><p>Persyaratan arsitektur data dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti struktur informasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembersihan outlier/sensor rusak sebelum melatih model representasi mesin.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Digital Twin untuk Skenario What-If</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan eksperimen virtual guna menguji perubahan urutan kerja atau beban produksi tanpa menghentikan pabrik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan eksperimen virtual guna menguji perubahan urutan kerja atau beban produksi tanpa menghentikan pabrik nyata.</p>
  <h4>Poin bahasan</h4><p>Manfaat paling bernilai dari process twin adalah kemampuan menjawab pertanyaan &#x27;bagaimana jika&#x27;: apa yang terjadi jika kecepatan konveyor naik 15%, atau bagaimana jadwal bergeser bila satu mesin bor harus servis 2 jam?</p>
  <h4>Definisi &amp; notasi</h4><p>Eksperimen what-if di dunia virtual meminimalkan risiko biaya dan waktu henti saat mengoptimalkan kapasitas (Kritzinger et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: Sinkronkan kondisi saat ini → Ubah parameter uji di model → Bandingkan KPI (throughput, energi, antrean) → Terapkan jika unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji what-if menunjukkan bahwa mempercepat mesin pengisi saja tidak menaikkan output karena mesin pelabel masih menjadi bottleneck antrean. Latihan: sebutkan dua keuntungan menguji jadwal shift baru di simulator lini sebelum diterapkan di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan jadwal produksi MES Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah kecepatan mesin fisik berisiko tinggi berdasarkan asumsi tebakan semata.</p>
  </details>
  <details>
  <summary><h3>E. Realitas Biaya dan Tahapan Memulai Secara Pragmatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan ekspektasi realistis bahwa nilai bisnis besar bisa diraih dari visualisasi data sederhana sebelum twin kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ekspektasi realistis bahwa nilai bisnis besar bisa diraih dari visualisasi data sederhana sebelum twin kompleks.</p>
  <h4>Poin bahasan</h4><p>Banyak pabrik gagal karena langsung mengejar visualisasi 3D mahal padahal belum punya data downtime yang akurat. Mulai dari dashboard status bersih, histori alarm, dan pemantauan OEE terotomatisasi sebagai pondasi digital shadow pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kematangan bertahap menghindari investasi teknologi tinggi yang tidak terpakai oleh tim operasi (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tangga kematangan: 1. Konektivitas &amp; histori → 2. Dashboard OEE → 3. Digital Shadow → 4. Optimasi Twin dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Memulai dari 2D diagram status lini yang terhubung MQTT menelan biaya sepersepuluh model 3D VR namun langsung memangkas 12% waktu henti mesin. Latihan: sebutkan alasan tim perawatan lapangan harus dilibatkan sejak desain antarmuka twin.</p>
  <h4>Batas Cakupan</h4><p>Panduan manajemen implementasi realistis.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan roadmap bertahap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membeli perangkat lunak digital twin berbiaya tinggi tanpa anggaran perbaikan sensor lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dasar Sistem MES (Manufacturing Execution System)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran MES sebagai penghubung langsung antara jadwal perencanaan bisnis di ERP dan pelaksanaan nyata di lantai pabrik.</p>
  <details>
  <summary><h3>A. Fungsi Inti MES Menurut Standar ISA-95</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami empat bidang operasi utama MES: produksi, kualitas, pemeliharaan, dan inventori/pergerakan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami empat bidang operasi utama MES: produksi, kualitas, pemeliharaan, dan inventori/pergerakan material.</p>
  <h4>Poin bahasan</h4><p>MES menjembatani celah antara ERP yang berpikir dalam satuan hari/minggu dan PLC yang berpikir dalam milidetik. MES menerima perintah kerja (work order) dari ERP, menurunkannya ke lini, dan melaporkan hasil jadi aktual kembali ke atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ANSI/ISA-95 mendefinisikan manajemen operasi manufaktur (MOM/MES) di Level 3 (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>4 pilar MOM/MES: Production, Quality, Maintenance, dan Inventory Operations.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika order 5.000 botol dikirim ERP ke MES, operator cukup menekan &#x27;Mulai Order&#x27; di layar HMI untuk melacak progres otomatis dari penghitung sensor PLC hingga angka 5.000 tercapai. Latihan: sebutkan risiko jika laporan produksi dari mesin ke ERP masih diketik ulang tiap akhir minggu.</p>
  <h4>Batas Cakupan</h4><p>Konsep fungsional MES tingkat pengantar; implementasi vendor perangkat lunak khusus tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan integrasi MES–ERP pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modul ERP akuntansi untuk mencoba mencatat setiap hitungan produk per detik dari mesin.</p>
  </details>
  <details>
  <summary><h3>B. Pelacakan Order Kerja (Work Order) dan Silsilah Produk (Genealogy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan nomor batch bahan baku, parameter proses mesin, dan nomor seri produk jadi untuk ketertelusuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan nomor batch bahan baku, parameter proses mesin, dan nomor seri produk jadi untuk ketertelusuran.</p>
  <h4>Poin bahasan</h4><p>Dalam industri makanan, farmasi, dan otomotif, jika satu produk ditemukan cacat di pasar, pabrik wajib mampu melacak seluruh produk lain yang memakai lot bahan baku dan kondisi mesin yang sama dalam hitungan menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Product genealogy mencatat hubungan bahan masuk (input lot) ke produk jadi (output lot) beserta cap waktu prosesnya (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai ketertelusuran: Supplier Lot → Stasiun/Mesin/Operator/Timestamp → Batch Jadi → Pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pindaian barcode lot resin di awal shift memungkinkan penarikan terbatas 120 botol terdampak alih-alih menarik seluruh produksi satu minggu. Latihan: sebutkan dua data mesin penting yang ikut disimpan pada catatan silsilah batch.</p>
  <h4>Batas Cakupan</h4><p>Konsep ketertelusuran proses manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemantauan kualitas Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menunda pencatatan kode batch bahan baku sampai produk selesai dikemas.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Status Mesin dan Alasan Henti (Downtime Reason)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan sinyal otomatis berhenti dari PLC dengan pilihan kode alasan henti oleh operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan sinyal otomatis berhenti dari PLC dengan pilihan kode alasan henti oleh operator.</p>
  <h4>Poin bahasan</h4><p>Sensor PLC tahu persis kapan dan berapa lama mesin berhenti, namun sering kali tidak tahu apakah berhentinya akibat &#x27;tunggu bahan baku&#x27;, &#x27;ganti cetakan&#x27;, atau &#x27;operator istirahat&#x27;. Antarmuka MES memungkinkan operator memilih kode alasan dalam satu ketukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi deteksi otomatis (timestamp presisi) dan klasifikasi manusia (akar penyebab) menghasilkan diagram Pareto downtime yang akurat (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan waktu: catat semua henti lebih dari ambang mikro (misal 60 s) dan wajibkan klasifikasi alasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari catatan otomatis satu bulan, ternyata 42% total henti lini berasal dari &#x27;tunggu forklift membawa palet kosong&#x27; — bukan kerusakan mesin mekanis. Latihan: mengapa mengisi alasan henti secara otomatis tanpa validasi operator sering salah kategori?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola data ketersediaan lini.</p>
  <h4>Keterkaitan</h4><p>Input langsung untuk perhitungan OEE Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kategori &#x27;Lain-lain / Tidak diketahui&#x27; mendominasi lebih dari 20% total downtime.</p>
  </details>
  <details>
  <summary><h3>D. Instruksi Kerja Digital dan Resep Mesin Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengirim parameter setelan (suhu, kecepatan, tekanan) langsung dari MES ke PLC guna mencegah kesalahan ketik manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirim parameter setelan (suhu, kecepatan, tekanan) langsung dari MES ke PLC guna mencegah kesalahan ketik manual.</p>
  <h4>Poin bahasan</h4><p>Saat berganti produk (changeover), operator tidak lagi perlu menyetel ulang 12 parameter dari kertas resep manual. MES mengunduh resep standar yang tervalidasi langsung ke register PLC setelah barcode produk dipindai.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi resep terpusat menjamin konsistensi mutu antar shift serta mempercepat waktu setup mesin (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: Pindai Order → MES cocokkan resep → Unduh parameter ke PLC → Konfirmasi nilai aktual sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengunduhan resep digital memangkas waktu ganti produk dari 25 menit menjadi 12 menit sekaligus meniadakan cacat akibat salah ketik suhu pemanas 10 C. Latihan: mengapa konfirmasi balik (read-back) parameter dari PLC ke MES penting?</p>
  <h4>Batas Cakupan</h4><p>Otomasi distribusi parameter tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem MES dengan kontroler lokal.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tiap operator menyimpan resep versi modifikasi pribadi tanpa kontrol revisi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Tanggung Jawab Antara SCADA dan MES</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memisahkan pemantauan/kendali peralatan waktu-nyata (SCADA) dari pengelolaan order dan kinerja bisnis (MES).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan pemantauan/kendali peralatan waktu-nyata (SCADA) dari pengelolaan order dan kinerja bisnis (MES).</p>
  <h4>Poin bahasan</h4><p>SCADA berfokus pada bagaimana mesin beroperasi (diagram pipa, nilai tekanan, tren arus, alarm teknis). MES berfokus pada apa yang diproduksi mesin (nomor order, jumlah jadi, kualitas batch, operator, dan efisiensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan peran yang jelas mencegah duplikasi basis data dan menjaga kemudahan perawatan sistem (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>SCADA = Mesin &amp; Kontrol Teknis (Level 2); MES = Order, Mutu, &amp; Kinerja Produksi (Level 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi perawatan membuka layar SCADA untuk mengecek suhu oli pompa, sedangkan manajer produksi membuka dashboard MES untuk melihat pencapaian target shift. Latihan: tempatkan fitur &#x27;grafik tren tekanan hidrolik 1 detik&#x27; pada lapisan SCADA atau MES?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi arsitektur perangkat lunak pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi piramida ISA-95 Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memaksa tim IT membangun layar kendali katup motor di dalam aplikasi laporan MES berbasis web lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Integrasi MES–ERP Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pertukaran data terstruktur antara lantai produksi dan sistem perencanaan bisnis perusahaan.</p>
  <details>
  <summary><h3>A. Alur Informasi Dua Arah Antara ERP dan MES</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan data yang turun dari ERP (jadwal, BOM, target) dan data yang naik dari MES (output, reject, jam kerja).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan data yang turun dari ERP (jadwal, BOM, target) dan data yang naik dari MES (output, reject, jam kerja).</p>
  <h4>Poin bahasan</h4><p>ERP mengelola pesanan pelanggan, pembelian bahan, dan akuntansi biaya. MES mengeksekusi jadwal tersebut di lini nyata lalu mengirimkan laporan konfirmasi produksi aktual kembali ke ERP untuk pembaruan stok otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Model pertukaran data B2MML (Business To Manufacturing Markup Language) mengimplementasikan skema ANSI/ISA-95 di antara ERP dan MES (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turun (ERP → MES): Work Order, BOM, Routing. Naik (MES → ERP): Qty Good/Reject, Pemakaian Bahan, Status Selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat shift selesai memproduksi 1.980 unit jadi dan 20 reject, MES mengirim ringkasan konfirmasi sekali lewat API sehingga stok bahan baku dan barang jadi di ERP terpotong akurat. Latihan: sebutkan dampak keterlambatan konfirmasi stok ke tim penjualan.</p>
  <h4>Batas Cakupan</h4><p>Konsep integrasi tingkat pengantar; implementasi teknis modul ERP di luar cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fungsi MES Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan PLC secara langsung ke API database ERP tanpa perantara buffer MES.</p>
  </details>
  <details>
  <summary><h3>B. Pola Pertukaran Data: REST API, Webhook, dan Message Queue</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih metode komunikasi yang aman dan tahan gangguan saat ERP sedang menjalani jadwal pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode komunikasi yang aman dan tahan gangguan saat ERP sedang menjalani jadwal pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>ERP sering mengalami reboot atau perawatan akhir pekan. Memakai message queue atau webhook berantrean memastikan laporan konfirmasi produksi dari pabrik tetap tertahan rapi dan diproses otomatis begitu ERP kembali online.</p>
  <h4>Definisi &amp; notasi</h4><p>Antrean asinkron memutus ketergantungan ketersediaan langsung antara sistem bisnis dan lantai pabrik (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinkron (REST API langsung): cocok untuk cek master data cepat; Asinkron (Message Queue): wajib untuk pelaporan produksi kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika server ERP di-backup selama 2 jam pada Minggu malam, lini shift malam tetap mencatat 800 unit di antrean lokal yang otomatis terkirim pukul 02.00 tanpa error. Latihan: jelaskan guna kunci idempotency pada pengiriman ulang pesan konfirmasi order.</p>
  <h4>Batas Cakupan</h4><p>Pola integrasi perangkat lunak pabrik tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep ketahanan serupa store-and-forward Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mematikan produksi lini hanya karena server ERP akuntansi sedang restart.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan Data Duplikat dan Idempotency</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah pencatatan produksi ganda ketika jaringan berkedip saat MES mengirim konfirmasi ke ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pencatatan produksi ganda ketika jaringan berkedip saat MES mengirim konfirmasi ke ERP.</p>
  <h4>Poin bahasan</h4><p>Jika jaringan putus tepat setelah ERP menyimpan data namun sebelum balasan &#x27;OK&#x27; sampai ke MES, MES akan mengirim ulang pesan tersebut. Menyertakan ID transaksi unik (<code>transaction_id</code>) membuat ERP mengenali dan menolak salinan ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi idempoten menjamin pengiriman ulang pesan yang sama menghasilkan status sistem akhir yang tetap tunggal (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur pesan aman: <code>{transaction_id, order_id, timestamp, qty_good, qty_reject}</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pesan konfirmasi dengan <code>transaction_id = WO104-20261223-01</code> yang tiba dua kali akibat timeout jaringan hanya menambah stok barang jadi satu kali. Latihan: hitung dampak selisih stok fiktif bila satu batch 500 unit tercatat ganda.</p>
  <h4>Batas Cakupan</h4><p>Prinsip keandalan transaksi integrasi.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pertimbangan QoS 1 MQTT pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengirim penambahan angka stok mentah (+500) tanpa menyertakan pengenal unik transaksi.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Master Data: SKU, Work Center, dan Kode Alasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga keselarasan nama produk, nomor mesin, dan kode reject di PLC, MES, dan ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keselarasan nama produk, nomor mesin, dan kode reject di PLC, MES, dan ERP.</p>
  <h4>Poin bahasan</h4><p>Jika ERP menyebut mesin cetak sebagai <code>MC-INJ-01</code> sementara di topik MQTT tertulis <code>injeksi1</code>, skrip integrasi akan penuh tabel konversi manual yang rapuh. Gunakan satu daftar induk (single source of truth) untuk kode aset dan SKU.</p>
  <h4>Definisi &amp; notasi</h4><p>Tata kelola master data mencegah kegagalan rekonsiliasi otomatis lintas departemen (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel pemetaan pusat: Kode Aset ERP ↔ ID Work Center MES ↔ Prefix Topik MQTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan satu produk baru SKU-992 di ERP langsung dipublikasikan ke daftar master MES sehingga operator di semua lini segera melihatnya di layar tanpa ketik ulang. Latihan: sebutkan dua risiko bila tiap lini memakai penamaan kode reject berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola data operasional lintas sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar penamaan topik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lima divisi memakai kode ID mesin berbeda dalam satu pabrik yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi Akhir Shift dan Penanganan Selisih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan alur verifikasi ringkas ketika jumlah fisik di palet sedikit berbeda dari hitungan sensor otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan alur verifikasi ringkas ketika jumlah fisik di palet sedikit berbeda dari hitungan sensor otomatis.</p>
  <h4>Poin bahasan</h4><p>Sensor optik penghitung botol kadang meleset akibat getaran atau pengambilan sampel uji kualitas lab. Prosedur akhir shift membandingkan angka sistem terhadap verifikasi fisik sampel dan mencatat koreksi resmi beralasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak audit (audit trail) mencatat nilai sensor asli, nilai koreksi, alasan, dan identitas penyesuai data (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus rekonsiliasi: Selisih = Qty_Fisik - Qty_Sensor; selisih lebih dari 1% wajib dicek posisi sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika akhir shift mencatat 4.950 botol di sistem tetapi 4.980 botol di palet, teknisi mengecek sensitivitas sensor fotoelektrik sekaligus mencatat koreksi +30 dengan alasan &#x27;uji kalibrasi lab&#x27;. Latihan: mengapa menimpa langsung data mentah di database tanpa jejak audit berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Praktik pengendalian akurasi data produksi.</p>
  <h4>Keterkaitan</h4><p>Menunjang validitas laporan bisnis dan OEE Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus selisih hitungan secara manual tanpa menyelidiki apakah sensor di mesin memang bergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Monitoring Kondisi Mesin dan Jembatan ke OEE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengumpulan parameter kesehatan mesin waktu-nyata dan keterkaitannya dengan metrik efisiensi lini.</p>
  <details>
  <summary><h3>A. Parameter Kondisi Mesin untuk Pemantauan Dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih metrik fisik utama yang paling cepat mengungkap gejala keausan mekanis dan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metrik fisik utama yang paling cepat mengungkap gejala keausan mekanis dan listrik.</p>
  <h4>Poin bahasan</h4><p>Pemantauan kondisi (condition monitoring) memanfaatkan tren parameter seperti arus motor (Ampere), temperatur bantalan (C), getaran efektif (mm/s RMS), dan tekanan fluida (bar) guna menangkap perubahan jauh sebelum kerusakan mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar getaran ISO 20816 memberikan batas ambang keparahan getaran mesin berputar industri berdasarkan daya dan fondasinya (ISO 20816-1:2016; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trio sensor paling bernilai tinggi: Suhu, Getaran RMS, dan Arus Motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai getaran kipas yang biasanya stabil 1,8 mm/s RMS mulai merangkak naik ke 4,5 mm/s selama tiga minggu, memberi waktu tim perawatan mengganti bantalan saat libur akhir pekan. Latihan: sebutkan satu keunggulan memantau arus motor dibanding hanya menunggu pemutus beban trip.</p>
  <h4>Batas Cakupan</h4><p>Pemantauan kondisi tingkat data operasional; algoritma ML prediktif mendalam milik Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke infrastruktur historis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor mahal di semua titik mesin tanpa menentukan nilai baseline normal terlebih dulu.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Peringatan Berjenjang (Threshold Warning vs Critical)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan ambang peringatan dini dan ambang kritis agar teknisi tidak kebanjiran alarm palsu (alarm fatigue).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang peringatan dini dan ambang kritis agar teknisi tidak kebanjiran alarm palsu (alarm fatigue).</p>
  <h4>Poin bahasan</h4><p>Setiap parameter kesehatan sebaiknya memiliki dua batas: Warning (perlu dijadwalkan pemeriksaan) dan Critical (perlu tindakan cepat atau penghentian terkendali). Terapkan tunda waktu singkat agar lonjakan sesaat tidak memicu alarm berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Manajemen alarm efektif mengurangi kelelahan operator akibat notifikasi palsu yang terlalu sering (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh ambang: Motor 70 C = Warning; 85 C = Critical; tunda aktif (debounce) = 15 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Lonjakan arus start motor selama 2 s saat mesin hidup tidak memicu alarm berlebih karena tunda aktivasi disetel 10 s. Latihan: sebutkan akibat jika 80% alarm di layar pabrik berstatus tidak penting setiap hari.</p>
  <h4>Batas Cakupan</h4><p>Desain notifikasi operasional dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan deadband Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang alarm terlalu mepet di atas nilai normal sehingga ponsel teknisi berbunyi puluhan kali per jam.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Data Pendukung OEE (Ketersediaan, Performa, Kualitas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun empat sinyal dasar dari PLC yang cukup untuk memantau OEE tanpa membebani pemrogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun empat sinyal dasar dari PLC yang cukup untuk memantau OEE tanpa membebani pemrogram.</p>
  <h4>Poin bahasan</h4><p>Perhitungan OEE (Overall Equipment Effectiveness) membutuhkan data waktu jalan/henti (Availability), kecepatan siklus aktual dibanding standar (Performance), dan jumlah produk baik dibanding total (Quality). Penerapan rinci OEE di sisi mesin dikupas di Buku 55.</p>
  <h4>Definisi &amp; notasi</h4><p>OEE = Availability × Performance × Quality; pengumpulan otomatis menghilangkan bias pencatatan manual (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>4 tag inti PLC: Status_Jalan (bool), Target_Cycle_Time (s), Total_Count (int), Reject_Count (int).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini dengan Availability 90%, Performance 85%, dan Quality 98% mencatat OEE = 0,90 × 0,85 × 0,98 = 75,0%. Latihan: hitung OEE baru jika Availability naik menjadi 94% dengan dua faktor lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Hanya antarmuka penyedia data IIoT; penerapan OEE di sisi mesin ada di Buku 55 (Kontrol Mekatronika dan Robotika).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data downtime MES Bab 10 dengan metrik kinerja pabrik.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai OEE yang dihitung ulang manual dari lembar Excel seminggu kemudian untuk mengambil keputusan harian.</p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Efektif: Dashboard Operasional vs Strategis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan tata letak layar lantai pabrik (Andon) dari dashboard analisis mingguan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tata letak layar lantai pabrik (Andon) dari dashboard analisis mingguan manajemen.</p>
  <h4>Poin bahasan</h4><p>Layar Andon di atas lini wajib terbaca dari jarak 10 m dengan sedikit angka besar dan warna status jelas (hijau jalan, kuning tunggu, merah gangguan). Dashboard manajemen memuat tren historis, Pareto downtime, dan perbandingan antar shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain visual berjenjang menyesuaikan kepadatan informasi terhadap kecepatan keputusan pemirsanya (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan layar Andon: maks 4–6 metrik utama, huruf besar kontras tinggi, status warna tegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaruh tabel 30 kolom di TV atas lini tidak membantu operator bekerja cepat; menggantinya dengan tampilan Target vs Aktual dan kode warna status langsung mempercepat respons tim. Latihan: sebutkan dua metrik yang paling penting di layar dashboard manajer pabrik.</p>
  <h4>Batas Cakupan</h4><p>Prinsip visualisasi informasi dasar.</p>
  <h4>Keterkaitan</h4><p>Mendukung alur kerja Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan grafik 3D hiasan yang menyulitkan pembacaan angka aktual dan target.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan Anomali Kondisi ke Tiket Perawatan (CMMS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengirim peringatan otomatis dari platform pemantauan ke sistem perawatan guna memangkas waktu respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirim peringatan otomatis dari platform pemantauan ke sistem perawatan guna memangkas waktu respons.</p>
  <h4>Poin bahasan</h4><p>Alarm kondisi kritis yang hanya muncul di layar ruangan kantor sering terlewat pada shift malam. Integrasi sederhana ke sistem CMMS otomatis membuka tiket kerja berisi ID mesin, nilai sensor, dan waktu kejadian.</p>
  <h4>Definisi &amp; notasi</h4><p>Otomasi pembuatan tiket menutup celah antara deteksi gangguan digital dan eksekusi perbaikan fisik (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: Pelanggaran Ambang (debounced) → API/Webhook → Tiket CMMS Draft → Notifikasi Teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika temperatur oli hidrolik melewati 68 C selama 5 menit berturut-turut, tiket otomatis muncul di aplikasi teknisi shift disertai tautan grafik tren 2 jam terakhir. Latihan: mengapa mekanisme deduplikasi tiket wajib ada agar tidak tercipta 50 tiket untuk satu gangguan sama?</p>
  <h4>Batas Cakupan</h4><p>Integrasi pemantauan kondisi ke alur kerja perawatan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan ke studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memicu pembuatan tiket darurat otomatis dari satu nilai sensor loncat akibat kabel goyang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Infrastruktur Data Deret Waktu (Time-Series) dan Data Lake</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penyimpanan data sensor bervolume tinggi memakai basis data time-series agar kueri grafik tetap cepat.</p>
  <details>
  <summary><h3>A. Mengapa Database Relasional Biasa Kewalahan oleh Data IIoT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami karakteristik penulisan kontinu (write-heavy) data sensor yang membutuhkan mesin penyimpanan khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami karakteristik penulisan kontinu (write-heavy) data sensor yang membutuhkan mesin penyimpanan khusus.</p>
  <h4>Poin bahasan</h4><p>Database relasional (RDBMS) seperti MySQL atau PostgreSQL standar sangat hebat untuk transaksi order ERP, tetapi melambat tajam saat menerima jutaan baris titik sensor ber-timestamp tiap menit dan membuat kueri rentang waktu panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Time-Series Database (TSDB) mengoptimalkan kompresi deret waktu, partisi otomatis berdasarkan waktu, dan agregasi rentang (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Data bisnis (order/SKU/aset) → RDBMS; Data sensor kontinu (suhu/arus/tekanan) → TSDB.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan 1.000 tag dengan interval 1 detik menghasilkan 86,4 juta baris per hari; TSDB mengompresinya menjadi kurang dari sepersepuluh ukuran tabel RDBMS biasa. Latihan: hitung total baris data dalam 30 hari untuk 200 tag berinterval 2 detik.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan arsitektur penyimpanan tingkat sistem; tuning SQL mendalam milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menunjang retensi histori pada Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh data telemetri mentah per detik ke dalam tabel utama aplikasi ERP.</p>
  </details>
  <details>
  <summary><h3>B. Kebijakan Retensi dan Downsampling Data</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur penyimpanan resolusi tinggi jangka pendek dan ringkasan rata-rata jangka panjang untuk menghemat disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur penyimpanan resolusi tinggi jangka pendek dan ringkasan rata-rata jangka panjang untuk menghemat disk.</p>
  <h4>Poin bahasan</h4><p>Tidak ada tim yang membutuhkan data temperatur per 1 detik dari tiga tahun lalu. Terapkan downsampling: simpan data mentah resolusi tinggi selama 30–90 hari, ringkasan per 1 menit selama 1 tahun, dan ringkasan per 1 jam selama 5 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi tiering dan downsampling menjaga biaya penyimpanan tetap terkendali tanpa menghilangkan tren historis (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh kebijakan: Raw (1 s) → 30 hari; Ringkas (1 min: min/max/avg) → 1 tahun; Ringkas (1 jam) → 5 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan nilai <code>min</code>, <code>max</code>, dan <code>avg</code> saat melakukan downsampling memastikan lonjakan gangguan singkat tetap terlihat meski data diringkas. Latihan: mengapa menyimpan rata-rata (<code>avg</code>) saja bisa menyembunyikan lonjakan suhu berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola siklus hidup data historis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kesiapan analitik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan penyimpanan tanpa batas (infinite retention) pada data resolusi sub-detik hingga disk penuh dan sistem mati.</p>
  </details>
  <details>
  <summary><h3>C. Data Kontekstual vs Data Telemetri Mentah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggabungkan nilai angka sensor dengan konteks metadata seperti ID resep, shift, operator, dan status order.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan nilai angka sensor dengan konteks metadata seperti ID resep, shift, operator, dan status order.</p>
  <h4>Poin bahasan</h4><p>Grafik konsumsi listrik 45 kW baru bermakna bila diketahui mesin sedang memproduksi SKU botol besar atau kecil. Menggabungkan deret waktu mentah dengan konteks metadata mengubah angka menjadi informasi yang siap dianalisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontekstualisasi data memperkaya rekaman numerik agar dapat dibandingkan secara adil lintas batch dan shift (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci gabungan wajib: <code>asset_id</code> + <code>timestamp</code> + <code>order_id/sku</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis energi mengungkap pemakaian listrik per botol pada Shift Malam 12% lebih boros akibat mesin sering dibiarkan menyala idle di antara pergantian batch. Latihan: sebutkan dua konteks penting yang wajib disandingkan dengan grafik cacat produk.</p>
  <h4>Batas Cakupan</h4><p>Perancangan model data analitik operasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan dasar infrastruktur analitik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan data suhu di satu server dan jadwal order di kertas sehingga tak pernah bisa disandingkan.</p>
  </details>
  <details>
  <summary><h3>D. Cadangan Data (Backup) dan Pemulihan Bencana (DR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan aturan pencadangan berkala agar riwayat produksi dan konfigurasi broker tidak lenyap saat disk rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pencadangan berkala agar riwayat produksi dan konfigurasi broker tidak lenyap saat disk rusak.</p>
  <h4>Poin bahasan</h4><p>Terapkan aturan dasar pencadangan 3-2-1: minimal 3 salinan data, di 2 media berbeda, dengan 1 salinan berada di lokasi terpisah (off-site atau cloud). Jangan lupa mencadangkan file konfigurasi gateway, skema topik, dan sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pemulihan berkala (restore test) membuktikan bahwa file backup benar-benar dapat dipakai kembali saat darurat (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal minimal: backup konfigurasi mingguan; snapshot database harian otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika hard disk server SCADA/TSDB pabrik mengalami kerusakan mendadak, tim IT dapat memulihkan layanan beserta riwayat produksi H-1 dalam waktu kurang dari 2 jam. Latihan: sebutkan risiko tidak pernah mencoba proses restore dari file backup.</p>
  <h4>Batas Cakupan</h4><p>Manajemen risiko data operasional dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan siber Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan salinan backup satu-satunya di dalam folder yang sama pada hard disk server utama.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Penyimpanan On-Premise vs Cloud vs Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kendali penuh lokal, skalabilitas cloud, dan kombinasi terbaik untuk industri manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kendali penuh lokal, skalabilitas cloud, dan kombinasi terbaik untuk industri manufaktur.</p>
  <h4>Poin bahasan</h4><p>Server lokal (on-premise) unggul dalam latensi rendah dan kepatuhan kedaulatan data pabrik. Cloud unggul dalam kemudahan analitik lintas cabang dan tanpa biaya perawatan fisik server. Pola hibrida menyimpan data cepat lokal sekaligus mengirim ringkasan ke cloud.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan lokasi penyimpanan menimbang regulasi data, ketersediaan tim IT, dan keandalan internet pabrik (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola hibrida umum: Histori cepat 90 hari di lokal (OT/DMZ) + Agregasi multi-pabrik di Cloud.</p>
  <h4>Contoh &amp; latihan</h4><p>Grup pabrik dengan 5 lokasi di pulau berbeda menyatukan KPI ringkas harian ke cloud pusat sementara data resolusi 1 detik tetap aman di server masing-masing pabrik. Latihan: sebutkan satu alasan kuat pabrik memilih menyimpan data mentah tetap on-premise.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi strategi penempatan data.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan arsitektur data sebelum topik analitik dan keamanan.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan seluruh penyimpanan pabrik ke cloud publik tanpa mengecek kualitas internet lokasi pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Infrastruktur Data untuk Analitik Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas persiapan kualitas data, deteksi outlier, dan pipeline bersih sebagai fondasi bagi analitik dan pembelajaran mesin.</p>
  <details>
  <summary><h3>A. Enam Dimensi Kualitas Data Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi kelengkapan, akurasi, konsistensi, ketepatan waktu, validitas, dan keunikan aliran data pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelengkapan, akurasi, konsistensi, ketepatan waktu, validitas, dan keunikan aliran data pabrik.</p>
  <h4>Poin bahasan</h4><p>Model analitik secanggih apa pun akan gagal bila menerima data sampah (garbage in, garbage out). Sensor putus yang mengirim angka <code>-999</code> atau lonjakan nilai mustahil wajib ditandai dan dibersihkan di lapisan ingesti.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kualitas data (seperti kerangka ISO/IEC 25012) menjaga integritas keputusan otomatis berbasis data (ISO/IEC 25012, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi dasar di edge: periksa batas fisik (misal suhu 0–300 C), nilai null, dan duplikat timestamp.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian satu sensor RTD putus sempat mengirim nilai 999 C ke sistem; aturan filter batas fisik otomatis menandainya <code>quality: bad</code> sehingga grafik rata-rata harian tidak melonjak palsu. Latihan: sebutkan dua gejala data tidak lengkap akibat gangguan jaringan.</p>
  <h4>Batas Cakupan</h4><p>Persiapan infrastruktur data; perancangan algoritma ML dan statistik dalam milik Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan penyimpanan TSDB Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung melatih model prediksi kerusakan tanpa memeriksa nilai sensor rusak atau angka nol palsu.</p>
  </details>
  <details>
  <summary><h3>B. Membangun Pipeline Ingesti ETL/ELT Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami alur penarikan, pembersihan, transformasi satuan, dan pemuatan data ke repositori analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur penarikan, pembersihan, transformasi satuan, dan pemuatan data ke repositori analitik.</p>
  <h4>Poin bahasan</h4><p>Data mentah dari puluhan gateway melewati tahap validasi satuan, penyelarasan timestamp UTC, penggabungan konteks order, lalu dimuat ke gudang data analitik. Pipeline otomatis memastikan grafik selalu mutakhir setiap pagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pipeline data modular memisahkan pemrosesan pembersihan dari lapisan kueri pelaporan agar mudah diaudit (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: Extract (MQTT/OPC UA) → Transform (validasi/satuan/konteks) → Load (TSDB/Data Warehouse).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipeline terstandar otomatis mengonversi tekanan mesin Amerika (psi) dan mesin Jerman (bar) ke satuan SI tunggal sebelum masuk dashboard perbandingan energi global. Latihan: sebutkan bahaya mencampur satuan psi dan bar dalam satu kolom tabel.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan arsitektur pipeline operasional.</p>
  <h4>Keterkaitan</h4><p>Bekerja sama dengan skema topik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Meminta insinyur produksi membersihkan file CSV secara manual tiap Senin pagi.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan Nilai Hilang (Missing Data) dan Outlier Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan penandaan status kualitas untuk membedakan &#x27;mesin mati&#x27; dari &#x27;koneksi sensor terputus&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penandaan status kualitas untuk membedakan &#x27;mesin mati&#x27; dari &#x27;koneksi sensor terputus&#x27;.</p>
  <h4>Poin bahasan</h4><p>Angka nol pada output produksi bisa berarti dua hal sangat berbeda: mesin memang sedang berhenti, atau gateway kehilangan koneksi ke PLC. Selalu beri flag kualitas (<code>good</code>/<code>stale</code>/<code>bad</code>) agar laporan tidak menyesatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran data hilang (null) dengan nilai nol numerik mendistorsi perhitungan rata-rata dan OEE secara drastis (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: data putus ditandai <code>null</code> + flag <code>stale</code>, bukan diisi angka <code>0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hari ketika gateway mati 1 jam, dashboard menampilkan garis putus bertanda &#x27;Data Offline&#x27; alih-alih melaporkan efisiensi produksi palsu 0%. Latihan: kapan interpolasi linier masih dapat ditoleransi pada data temperatur?</p>
  <h4>Batas Cakupan</h4><p>Tata kelola kualitas sinyal untuk analitik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan laporan manajemen Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti semua pembacaan sensor yang gagal terkirim dengan angka nol.</p>
  </details>
  <details>
  <summary><h3>D. Pelabelan Kejadian (Event Labeling) untuk Kebutuhan Masa Depan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membiasakan pencatatan kejadian kerusakan nyata agar suatu saat siap dipakai membangun analitik prediktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pencatatan kejadian kerusakan nyata agar suatu saat siap dipakai membangun analitik prediktif.</p>
  <h4>Poin bahasan</h4><p>Meskipun pabrik belum menggunakan machine learning hari ini, membiasakan tim perawatan mencatat waktu akurat kerusakan dan komponen yang diganti (berpasangan dengan data sensor) menciptakan aset dataset berharga untuk masa depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan data kerusakan berlabel merupakan hambatan terbesar proyek analitik prediktif industri (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar label minimal: Waktu mulai anomali, Waktu perbaikan, Kode komponen, Mode kerusakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua tahun pencatatan bersih menghasilkan 15 riwayat kegagalan bantalan pompa yang kelak langsung siap diolah tim data sains dari Bidang Ilmu Komputer. Latihan: mengapa data sensor normal saja tanpa label kerusakan menyulitkan analitik prediktif?</p>
  <h4>Batas Cakupan</h4><p>Persiapan data lintas disiplin; pemodelan analitik prediktif ada di Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data CMMS Bab 12 dengan kesiapan AI masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menunggu proyek analitik dimulai baru sadar bahwa catatan kerusakan historis tidak pernah tersimpan.</p>
  </details>
  <details>
  <summary><h3>E. Keterbukaan Akses Data (Self-Service BI) dan API Internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan akses baca-saja yang aman bagi insinyur proses agar dapat mengeksplorasi data tanpa mengganggu server utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan akses baca-saja yang aman bagi insinyur proses agar dapat mengeksplorasi data tanpa mengganggu server utama.</p>
  <h4>Poin bahasan</h4><p>Agar tim kualitas dan rekayasa proses produktif, sediakan salinan data analitik (read replica) atau API internal baca-saja. Dengan cara ini, kueri laporan berat tidak akan pernah memperlambat pengambilan data langsung dari lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan beban kueri analitik dari sistem operasional menjaga keandalan OLTP/OT tetap prima (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip akses: baca-saja (read-only), pembatasan hak per peran (RBAC), dan kuota laju kueri.</p>
  <h4>Contoh &amp; latihan</h4><p>Insinyur proses dapat mengunduh tren temperatur cetakan 6 bulan terakhir lewat dashboard BI internal tanpa meminta bantuan tim IT atau menyentuh server SCADA. Latihan: sebutkan satu risiko jika pengguna analitik diberi akses tulis ke database SCADA langsung.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola akses data tingkat organisasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan keamanan siber Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuka akses penuh ke database produksi langsung bagi skrip eksperimen analitik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keamanan Siber IIoT dan Perlindungan Jaringan OT</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip dasar pengamanan perangkat edge, broker MQTT, dan jaringan pabrik berdasarkan panduan IEC 62443.</p>
  <details>
  <summary><h3>A. Prinsip Pertahanan Berlapis (Defense-in-Depth)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menumpuk beberapa lapisan pengaman agar kegagalan satu kontrol tidak langsung membuka akses penuh ke mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menumpuk beberapa lapisan pengaman agar kegagalan satu kontrol tidak langsung membuka akses penuh ke mesin.</p>
  <h4>Poin bahasan</h4><p>Keamanan siber pabrik tidak cukup mengandalkan satu firewall di gerbang internet. Terapkan lapisan berurutan: keamanan fisik panel, segmentasi VLAN/DMZ, autentikasi perangkat, enkripsi kanal, pembaruan firmware, dan pemantauan trafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Seri standar IEC 62443 memberikan kerangka kerja keamanan siber khusus sistem otomasi dan kontrol industri (IACS) (IEC 62443-1-1:2009; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>6 lapis: Fisik → Jaringan (VLAN/DMZ) → Host/Edge → Protokol (TLS) → Aplikasi (RBAC) → Pemantauan/Backup.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengunci pintu panel PLC sekaligus mematikan port USB tak terpakai mencegah penyebaran malware lewat flash disk teknisi kontraktor. Latihan: sebutkan satu alasan mengapa antivirus kantor biasa tidak selalu bisa dipasang langsung di PLC.</p>
  <h4>Batas Cakupan</h4><p>Prinsip keamanan tingkat arsitektur; detail TLS dan OTA klien MQTT dibahas di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti segmentasi DMZ Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan &#x27;jaringan pabrik terisolasi&#x27; (air-gap) sebagai alasan mengabaikan seluruh kata sandi perangkat.</p>
  </details>
  <details>
  <summary><h3>B. Autentikasi, Otorisasi (ACL), dan Prinsip Hak Minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membatasi perangkat edge agar hanya boleh menulis dan membaca topik MQTT yang relevan dengan tugasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi perangkat edge agar hanya boleh menulis dan membaca topik MQTT yang relevan dengan tugasnya.</p>
  <h4>Poin bahasan</h4><p>Jangan pernah membiarkan semua gateway pabrik memakai satu pasangan username/password yang sama tanpa batas topik. Atur Access Control List (ACL) di broker sehingga gateway Lini 1 hanya bisa mengirim ke <code>.../lini01/#</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip least privilege meminimalkan dampak penyusupan bila satu kredensial perangkat lapangan bocor (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ACL: tiap perangkat = identitas unik; izin tulis hanya ke topiknya sendiri; izin baca hanya yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seorang teknisi tidak sengaja salah ketik konfigurasi gateway uji coba, aturan ACL broker menolak penulisan data palsu ke topik lini produksi aktif. Latihan: sebutkan risiko memakai kata sandi bawaan pabrik (<code>admin/admin</code>) pada gateway baru.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola akses broker tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan OPC UA Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan akses anonim (allow anonymous = true) pada broker MQTT di jaringan produksi.</p>
  </details>
  <details>
  <summary><h3>C. Enkripsi Trafik (TLS) dan Perlindungan Kredensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup celah penyadapan dan pemalsuan paket data saat melintasi jaringan bersama atau internet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup celah penyadapan dan pemalsuan paket data saat melintasi jaringan bersama atau internet.</p>
  <h4>Poin bahasan</h4><p>MQTT tanpa enkripsi (port 1883) mengirim kata sandi dan nilai sensor sebagai teks terbuka. Untuk trafik yang melintasi DMZ atau internet menuju cloud, enkripsi TLS (port 8883) mutlak diaktifkan; rincian implementasi klien TLS ada di Buku 67.</p>
  <h4>Definisi &amp; notasi</h4><p>Transport Layer Security (TLS) menjaga kerahasiaan dan keutuhan pesan dari serangan penyadapan (man-in-the-middle; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Port standar: 1883 (plain LAN terisolasi uji); 8883 (MQTT over TLS untuk produksi/cloud).</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh pengiriman data ke server cloud perusahaan wajib melewati port 8883 terenkripsi dengan validasi sertifikat server. Latihan: mengapa menonaktifkan verifikasi sertifikat pada koneksi TLS berisiko tinggi?</p>
  <h4>Batas Cakupan</h4><p>Kebijakan enkripsi tingkat arsitektur; kode implementasi klien ada di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan batas cakupan buku ini terhadap Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan kunci privat sertifikat di dalam file teks publik atau repositori kode terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Akses Jarak Jauh (Remote Access) yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamankan koneksi vendor mesin yang perlu melakukan diagnostik dari luar pabrik tanpa membuka port terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan koneksi vendor mesin yang perlu melakukan diagnostik dari luar pabrik tanpa membuka port terbuka.</p>
  <h4>Poin bahasan</h4><p>Hindari membuka port forwarding permanen di router agar vendor bisa mengakses PLC kapan saja. Gunakan VPN dengan autentikasi dua faktor (MFA), akses berbasis izin waktu terbatas, dan pencatatan sesi (jump host).</p>
  <h4>Definisi &amp; notasi</h4><p>Akses jarak jauh terkendali mencegah titik masuk terbuka yang paling sering dieksploitasi serangan siber industri (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur aman: Permintaan Tiket → Persetujuan OT → Aktifkan VPN MFA terbatas waktu → Catat sesi → Tutup akses.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika mesin cetak Jerman mengalami error perangkat lunak, insinyur vendor hanya diberi akses VPN 2 jam ke satu IP mesin tertentu melalui persetujuan manajer pabrik. Latihan: sebutkan dua bahaya membiarkan modem 4G pribadi vendor tertancap langsung di panel PLC.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keamanan operasional remote maintenance.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola konvergensi IT/OT Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan akun VPN vendor tetap aktif selamanya setelah masa garansi mesin selesai.</p>
  </details>
  <details>
  <summary><h3>E. Pembaruan Keamanan dan Rencana Respons Insiden Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyiapkan langkah cepat isolasi jaringan bila terjadi dugaan infeksi malware atau anomali trafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan langkah cepat isolasi jaringan bila terjadi dugaan infeksi malware atau anomali trafik.</p>
  <h4>Poin bahasan</h4><p>Buat panduan tertulis sederhana tentang siapa yang dihubungi dan kabel mana yang dicabut jika layar SCADA menampilkan perilaku aneh. Selalu uji pembaruan firmware perangkat edge di unit cadangan sebelum diterapkan ke lini produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan respons insiden memangkas dampak waktu henti apabila gangguan siber benar-benar terjadi (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan awal insiden: 1. Putuskan tautan IT/DMZ (jaga produksi lokal bila aman); 2. Hubungi tim IT/OT; 3. Dokumentasikan; 4. Pulihkan dari backup bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan adanya buku panduan cetak di ruang server, operator shift malam tahu kabel uplink DMZ mana yang harus dilepas untuk mengisolasi lini tanpa mematikan proses pendinginan kritis. Latihan: mengapa pembaruan firmware gateway tidak boleh langsung dipicu serentak di jam puncak produksi?</p>
  <h4>Batas Cakupan</h4><p>Kesiapan insiden dasar; implementasi mekanisme OTA klien ada di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan backup 3-2-1 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mematikan listrik seluruh pabrik secara panik sebelum memeriksa apakah masalah berasal dari jaringan luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Arsitektur Cloud dan Keterbukaan Ekosistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep tingkat tinggi pemanfaatan cloud untuk agregasi lintas pabrik dan integrasi aplikasi bisnis.</p>
  <details>
  <summary><h3>A. Peran Cloud dalam Ekosistem IIoT Multi-Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi layanan cloud inti yang mendukung koneksi perangkat skala besar dan perbandingan lintas lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi layanan cloud inti yang mendukung koneksi perangkat skala besar dan perbandingan lintas lokasi.</p>
  <h4>Poin bahasan</h4><p>Platform cloud menyediakan titik pengumpulan terpusat bagi banyak pabrik yang tersebar geografis. Kemampuan skalabilitas elastis memudahkan penyimpanan data bertahun-tahun dan penyatuan laporan manajemen puncak tanpa membeli server besar di tiap cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanfaatan cloud di industri berfokus pada pengumpulan data terdistribusi, analitik lintas situs, dan manajemen aset terpusat (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Layanan umum: IoT Broker/Ingesti → Stream Processing → Time-Series Storage → BI/Dashboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan manufaktur minuman membandingkan efisiensi energi per botol di 4 pabrik berbeda dalam satu layar eksekutif berbasis ringkasan MQTT yang dikirim tiap 15 menit. Latihan: sebutkan satu keunggulan dan satu tantangan arsitektur cloud dibanding server lokal.</p>
  <h4>Batas Cakupan</h4><p>Pengantar peran cloud; detail teknis arsitektur cloud computing berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pilihan on-prem vs cloud Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membangun ketergantungan total kontrol mesin pada ketersediaan internet cloud.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Biaya Berkelanjutan Cloud (OpEx vs CapEx)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari kejutan tagihan bulanan cloud akibat jumlah pesan berlebih, penyimpanan mentah, atau trafik keluar (egress).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kejutan tagihan bulanan cloud akibat jumlah pesan berlebih, penyimpanan mentah, atau trafik keluar (egress).</p>
  <h4>Poin bahasan</h4><p>Berbeda dari pembelian server lokal satu kali (CapEx), biaya cloud berjalan berbasis pemakaian (OpEx). Tagihan bisa membengkak cepat bila ratusan sensor mengirim payload besar tiap detik tanpa filter Report by Exception.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi biaya cloud dimulai dari penyaringan data di edge dan penerapan kebijakan retensi/downsampling (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemicu biaya utama: Jumlah pesan masuk + Ukuran penyimpanan aktif + Bandwidth keluar (egress) + Daya komputasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengaktifkan RBE dan agregasi per menit di edge memangkas jumlah pesan cloud dari 100 juta/bulan menjadi 3 juta/bulan sehingga menghemat biaya langganan lebih dari 80%. Latihan: sebutkan satu tindakan di Bab 13 yang menekan biaya penyimpanan jangka panjang.</p>
  <h4>Batas Cakupan</h4><p>Kesadaran biaya arsitektur dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan volume data Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyetel seluruh proyek uji coba cloud dengan laju kirim maksimum tanpa memasang alarm batas anggaran.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Ketergantungan Tunggal (Vendor Lock-In)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kebebasan memindahkan data dan aplikasi dengan selalu memakai standar protokol serta format terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kebebasan memindahkan data dan aplikasi dengan selalu memakai standar protokol serta format terbuka.</p>
  <h4>Poin bahasan</h4><p>Memakai protokol tertutup milik satu vendor membuat pabrik sulit berganti platform di masa depan. Dengan mengandalkan MQTT, OPC UA, JSON/Sparkplug, dan ekspor CSV/Parquet terbuka, pabrik tetap memegang kendali penuh atas datanya sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan standar terbuka melindungi nilai investasi jangka panjang ketika teknologi platform berevolusi (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip anti lock-in: Protokol terbuka (MQTT/OPC UA) + Skema terdokumentasi + Akses ekspor data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pabrik memutuskan pindah dari dashboard SaaS ke server analitik privat, seluruh gateway tetap berjalan tanpa perlu mengubah kabel karena hanya alamat tujuan broker MQTT yang diganti. Latihan: sebutkan dua risiko bila seluruh data mesin terkunci di format biner eksklusif vendor.</p>
  <h4>Batas Cakupan</h4><p>Strategi arsitektur berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peran standar terbuka Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani kontrak platform tanpa kejelasan hak kepemilikan dan format ekspor data mentah.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Cloud ke Aplikasi Bisnis dan Notifikasi Mobile</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengalirkan ringkasan alarm penting atau capaian target ke ponsel manajer, email laporan, atau sistem tiket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalirkan ringkasan alarm penting atau capaian target ke ponsel manajer, email laporan, atau sistem tiket.</p>
  <h4>Poin bahasan</h4><p>Setelah data teragregasi di cloud, integrasi keluar melalui webhook atau API memungkinkan pengiriman laporan otomatis akhir shift atau peringatan kritis ke tim terkait tanpa membuka akses langsung ke jaringan pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan distribusi laporan via cloud menjaga trafik pengguna eksternal tidak membebani jaringan LAN OT (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh alur: Ringkasan KPI harian → API Laporan → Email/Chat Tim Manajemen setiap pukul 07.00.</p>
  <h4>Contoh &amp; latihan</h4><p>Direktur operasional menerima ringkasan singkat pencapaian produksi dan tiga downtime terbesar dari seluruh pabrik setiap pagi tanpa harus masuk VPN pabrik. Latihan: mengapa notifikasi alarm seluler sebaiknya dibatasi hanya untuk kejadian kritis?</p>
  <h4>Batas Cakupan</h4><p>Gambaran tingkat tinggi pemanfaatan data.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data MES/OEE Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pengguna di luar pabrik terhubung langsung ke panel HMI lokal untuk sekadar melihat grafik.</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan Privasi dan Kedaulatan Data Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pentingnya menjaga rahasia resep proses, parameter mesin, dan lokasi penyimpanan server.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pentingnya menjaga rahasia resep proses, parameter mesin, dan lokasi penyimpanan server.</p>
  <h4>Poin bahasan</h4><p>Data resep produksi, tingkat cacat, dan kecepatan lini merupakan rahasia dagang perusahaan. Pastikan kebijakan penyimpanan cloud, enkripsi saat diam (at-rest), dan kontrak kerahasiaan penyedia platform sudah disetujui tim hukum.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlindungan rahasia dagang industri mensyaratkan kontrol enkripsi saat transit maupun saat tersimpan (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist hukum/IT: Lokasi region server, enkripsi at-rest, klausul kepemilikan data, dan hak hapus data.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak perusahaan manufaktur membatasi agar data resep inti tetap disimpan di server on-premise sementara hanya metrik produksi agregat yang dikirim ke cloud. Latihan: sebutkan dua jenis data pabrik yang paling sensitif jika jatuh ke tangan pesaing.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola data bisnis dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan keamanan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah seluruh parameter resep produk unggulan ke layanan cloud gratis tanpa evaluasi keamanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Operasional, Pemantauan, dan Troubleshooting Konektivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara melacak dan menyelesaikan gangguan umum pada aliran data dari PLC hingga dashboard.</p>
  <details>
  <summary><h3>A. Pelacakan End-to-End: Dari Sensor hingga Dashboard</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan metode bagi-dua (half-split) untuk menemukan di lapisan mana aliran data produksi berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode bagi-dua (half-split) untuk menemukan di lapisan mana aliran data produksi berhenti.</p>
  <h4>Poin bahasan</h4><p>Ketika angka di dashboard berhenti bergerak (freeze), periksa secara berurutan dari titik tengah: apakah broker MQTT masih menerima pesan terbaru dari gateway? Jika ya, masalah ada di dashboard/database; jika tidak, cek gateway dan koneksi PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Alat bantu inspeksi broker (MQTT client explorer) memungkinkan verifikasi pesan hidup dalam hitungan detik (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bagi-dua: [Sensor/PLC] → [Gateway] → [Broker MQTT] → [Ingesti/TSDB] → [Dashboard].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan membuka topik <code>pabrik/lini01/+/status</code> di klien pemeriksa, teknisi langsung melihat <code>offline</code> hanya pada Gateway 2 sehingga masalah cepat terisolasi ke sumber listrik panel Lini 2. Latihan: apa kesimpulan jika pesan tiba normal di broker tetapi grafik dashboard tetap membeku?</p>
  <h4>Batas Cakupan</h4><p>Diagnostik sistematis aliran data IIoT.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan pendekatan half-split pada sistem otomasi.</p>
  <h4>Kesalahan umum</h4><p>Langsung me-restart server database besar saat masalah sebenarnya hanya kabel LAN PLC terlepas.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Masalah Umum Koneksi MQTT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatasi gejala putus-sambung (flapping), gagal autentikasi, dan topik salah ketik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi gejala putus-sambung (flapping), gagal autentikasi, dan topik salah ketik.</p>
  <h4>Poin bahasan</h4><p>Salah satu masalah paling klasik adalah duplicate Client ID: dua gateway tidak sengaja memakai ID yang sama sehingga broker terus menendang koneksi salah satunya bergantian tiap beberapa detik. Masalah lain meliputi kesalahan huruf besar/kecil topik.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut ISO/IEC 20922:2016, setiap klien yang terhubung ke satu broker wajib memiliki Client ID yang unik (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib MQTT: 1. Client ID unik; 2. Sensitivitas huruf topik (case-sensitive); 3. Status ACL; 4. Sertifikat/jam UTC valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Gateway 3 dan Gateway 4 yang dikloning langsung dari satu file konfigurasi saling memutuskan koneksi setiap 2 detik hingga Client ID keduanya dibedakan. Latihan: apakah topik <code>Lini1/Suhu</code> sama dengan <code>lini1/suhu</code> di MQTT?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting praktis protokol MQTT.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konfigurasi Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menduplikasi konfigurasi gateway tanpa mengganti Client ID dan kredensial uniknya.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Masalah Umum Koneksi OPC UA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelesaikan kegagalan jabat tangan sertifikat, ketidakcocokan jam sistem, dan firewall port 4840.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kegagalan jabat tangan sertifikat, ketidakcocokan jam sistem, dan firewall port 4840.</p>
  <h4>Poin bahasan</h4><p>Sertifikat X.509 yang baru saja dibuat klien sering berstatus &#x27;untrusted&#x27; di server sehingga koneksi ditolak sampai administrator menyetujuinya. Selain itu, perbedaan jam lebih dari beberapa menit antara server dan klien menggagalkan validasi masa berlaku sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebijakan keamanan OPC UA menolak koneksi dari sertifikat kedaluwarsa, belum dipercaya, atau berjam sistem tidak sinkron (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib OPC UA: 1. Port 4840 terbuka; 2. Sertifikat di folder Trusted; 3. Jam UTC sinkron (NTP); 4. Mode keamanan serasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah listrik mati lama, baterai CMOS gateway habis sehingga jam kembali ke tahun 2020 dan koneksi OPC UA gagal total sampai NTP kembali disinkronkan. Latihan: sebutkan penyebab pesan error &#x27;BadCertificateUntrusted&#x27; pada klien OPC UA.</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting praktis OPC UA dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan bahasan NTP Bab 3 dan keamanan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan mode keamanan ke <code>None</code> selamanya karena malas memindahkan sertifikat ke folder tepercaya.</p>
  </details>
  <details>
  <summary><h3>D. Memantau Ketidakcocokan Data (Data Discrepancy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyelidiki mengapa angka di layar HMI mesin berbeda dari angka yang tampil di dashboard IIoT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelidiki mengapa angka di layar HMI mesin berbeda dari angka yang tampil di dashboard IIoT.</p>
  <h4>Poin bahasan</h4><p>Perbedaan angka biasanya bersumber dari kesalahan penskalaan (misal nilai 620 di register PLC belum dibagi 10 menjadi 62,0 C), perbedaan urutan byte (endianness pada Modbus), atau jeda agregasi/zona waktu dashboard.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan urutan byte (Big-Endian vs Little-Endian) pada register 32-bit float menghasilkan angka acak ekstrem yang mudah dikenali (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji validasi: baca satu angka referensi nyata (misal suhu 45,2 C) bersamaan di HMI dan payload mentah gateway.</p>
  <h4>Contoh &amp; latihan</h4><p>Register tekanan yang terbaca <code>3,4E+28</code> di gateway langsung diperbaiki dengan menukar opsi urutan byte word-swap pada pengaturan driver Modbus. Latihan: sebutkan penyebab selisih waktu tepat 7 jam antara grafik server dan waktu pabrik di Indonesia (WIB).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi integritas data lintas lapisan.</p>
  <h4>Keterkaitan</h4><p>Menunjang kualitas data Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai angka dashboard tanpa pernah membandingkannya dengan pembacaan layar HMI fisik mesin.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan Rutin Infrastruktur Konektivitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan jadwal perawatan berkala seperti pengecekan masa berlaku sertifikat, ruang disk, dan pembersihan log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal perawatan berkala seperti pengecekan masa berlaku sertifikat, ruang disk, dan pembersihan log.</p>
  <h4>Poin bahasan</h4><p>Sertifikat TLS maupun OPC UA memiliki masa berlaku (biasanya 1–2 tahun). Pasang pengingat kalender 30 hari sebelum kedaluwarsa agar koneksi pabrik tidak berhenti mendadak di tengah malam. Pantau juga pemakaian ruang disk TSDB dan memori gateway.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan proaktif sertifikat dan kapasitas mencegah pemadaman sistem yang seharusnya bisa diprediksi (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bulanan: Ruang disk server (di bawah 80%), status baterai/UPS switch, tanggal kedaluwarsa sertifikat, dan log error broker.</p>
  <h4>Contoh &amp; latihan</h4><p>Peringatan kalender H-30 memungkinkan tim IT memperbarui sertifikat broker di jam henti akhir pekan tanpa gangguan produksi. Latihan: sebutkan satu dampak bila ruang disk server broker atau TSDB mencapai 100% penuh.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan operasional berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan roadmap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembaruan sertifikat tahunan hingga seluruh koneksi lini putus serentak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Roadmap Adopsi Bertahap Industri 4.0 di Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan peta jalan praktis dari pilot satu mesin hingga perluasan seluruh lini guna menghindari kegagalan proyek (pilot purgatory).</p>
  <details>
  <summary><h3>A. Memulai dari Masalah Bisnis, Bukan dari Teknologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan target KPI terukur sebelum memilih protokol, sensor, atau vendor platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target KPI terukur sebelum memilih protokol, sensor, atau vendor platform.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling umum dalam digitalisasi pabrik adalah membeli platform canggih terlebih dahulu lalu bingung mencari kegunaannya. Mulailah dari satu masalah nyeri yang mahal — misalnya downtime mesin bottleneck atau boros energi kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan berbasis nilai (value-driven roadmap) memastikan setiap investasi IIoT memberi pengembalian terukur (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format target: &#x27;Menurunkan downtime tak terencana Mesin Press 1 sebesar 20% dalam 6 bulan&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik tekstil menunda proyek digital twin dan fokus memasang pemantauan arus serta downtime sederhana di 5 mesin tenun paling sering macet — investasi balik modal dalam 4 bulan. Latihan: rumuskan satu target terukur untuk proyek pilot IIoT di lini terdekat.</p>
  <h4>Batas Cakupan</h4><p>Strategi perencanaan implementasi tingkat manajemen teknis.</p>
  <h4>Keterkaitan</h4><p>Mengikat tujuan seluruh Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalin daftar teknologi raksasa otomotif tanpa menyesuaikan skala dan anggaran pabrik sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Desain Proyek Pilot (Proof of Value) dalam 60–90 Hari</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membatasi cakupan uji coba pada 1–2 mesin kritis agar hasil tervalidasi cepat dengan risiko rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi cakupan uji coba pada 1–2 mesin kritis agar hasil tervalidasi cepat dengan risiko rendah.</p>
  <h4>Poin bahasan</h4><p>Pilih mesin yang mudah diakses namun memiliki dampak produksi besar. Gunakan standar arsitektur masa depan (MQTT/OPC UA, hierarki topik ISA-95, DMZ) sejak pilot agar hasil uji coba bisa langsung diperluas tanpa dibongkar ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot yang dirancang dengan arsitektur skalabel mencegah jebakan &#x27;pilot purgatory&#x27; (gagal diperluas ke lini lain; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cakupan pilot ideal: 1–2 mesin, 10–20 tag kritis, 1 gateway standar, 1 dashboard ringkas, durasi 8–12 minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pilot 10 minggu di Lini Pengisian 1 terbukti memangkas waktu tunggu bahan 15%, templat konfigurasi gateway dan topik yang sama langsung digandakan ke Lini 2 dan 3 dalam 2 minggu. Latihan: sebutkan alasan mengapa pilot harus melibatkan operator harian sejak minggu pertama.</p>
  <h4>Batas Cakupan</h4><p>Panduan eksekusi pilot praktis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip migrasi paralel Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai protokol atau skrip cepat &#x27;asal jalan&#x27; khusus pilot yang akhirnya tidak sanggup di-scale ke 50 mesin.</p>
  </details>
  <details>
  <summary><h3>C. Penilaian Kesiapan Organisasi dan SDM (OT/IT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan kolaborasi tim mekanik/listrik (OT), tim IT, dan produksi beserta kebutuhan pelatihan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kolaborasi tim mekanik/listrik (OT), tim IT, dan produksi beserta kebutuhan pelatihan ringkas.</p>
  <h4>Poin bahasan</h4><p>Teknologi terbaik tetap mangkrak bila operator enggan menggunakannya atau teknisi tidak mengerti cara merawat gateway. Bentuk tim lintas fungsi kecil dan jadwalkan pelatihan praktis langsung di panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan budaya dan kejelasan kepemilikan (ownership) antara IT dan OT menentukan keberlanjutan adopsi (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian peran: OT = sensor/PLC/panel; IT = jaringan/DMZ/server/keamanan; Produksi = validasi KPI &amp; alasan henti.</p>
  <h4>Contoh &amp; latihan</h4><p>Menunjuk satu teknisi senior lantai pabrik sebagai &#x27;champion&#x27; digitalisasi membantu rekan shift lainnya cepat beradaptasi dengan tablet catatan alasan henti. Latihan: sebutkan satu hambatan non-teknis yang paling sering muncul saat memperkenalkan pemantauan mesin otomatis.</p>
  <h4>Batas Cakupan</h4><p>Aspek manajemen perubahan dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konvergensi OT/IT Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan seluruh proyek IIoT kepada vendor luar tanpa melatih tim internal sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Standarisasi Templat untuk Perluasan (Scaling Up)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun buku panduan baku berupa kamus tag, standar panel gateway, dan daftar periksa keamanan untuk lini berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun buku panduan baku berupa kamus tag, standar panel gateway, dan daftar periksa keamanan untuk lini berikutnya.</p>
  <h4>Poin bahasan</h4><p>Setelah pilot sukses, bekukan standar: jenis gateway yang dipakai, pola topik MQTT, skema payload JSON/Sparkplug, format label kabel, dan konfigurasi keamanan. Standarisasi memangkas biaya dan waktu implementasi mesin ke-2 hingga ke-50 secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Replikasi berbasis templat mengubah proyek kustom mahal menjadi pekerjaan instalasi terulang yang cepat (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi buku panduan pabrik: Spesifikasi HW gateway, Kamus tag ISA-95, Konfigurasi ACL/TLS, Checklist commissioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyiapkan satu boks panel pra-rakit berisi gateway, switch, dan PSU 24 VDC memangkas waktu pasang per lini dari 5 hari menjadi hanya 4 jam. Latihan: sebutkan dua kerugian jika setiap lini memakai merek gateway berbeda tanpa standar.</p>
  <h4>Batas Cakupan</h4><p>Standarisasi untuk penskalaan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tiap kontraktor baru menentukan sendiri struktur topik dan database mereka.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi ROI dan Peta Jalan 3 Tahap (6–24 Bulan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun pentahapan realistis dari visibilitas dasar, integrasi MES–ERP, hingga optimasi analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pentahapan realistis dari visibilitas dasar, integrasi MES–ERP, hingga optimasi analitik.</p>
  <h4>Poin bahasan</h4><p>Rancang peta jalan dalam tiga gelombang: Tahap 1 (Visibilitas &amp; Konektivitas dasar), Tahap 2 (Integrasi order MES–ERP &amp; otomatisasi laporan), dan Tahap 3 (Pemantauan prediktif lanjut &amp; digital shadow/twin). Evaluasi ROI nyata tiap akhir tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pentahapan terukur menjaga arus kas proyek tetap positif dan mendukung keputusan ekspansi berbasis bukti (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gelombang 1 (Bln 1–6): Konektivitas &amp; Dashboard. Gelombang 2 (Bln 6–12): MES/ERP. Gelombang 3 (Bln 12–24): Optimasi lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghematan downtime dan listrik dari Gelombang 1 digunakan untuk mendanai integrasi MES–ERP pada Gelombang 2 tanpa menambah pinjaman besar. Latihan: metrik apa saja yang wajib dibandingkan sebelum dan sesudah Gelombang 1 untuk menghitung ROI?</p>
  <h4>Batas Cakupan</h4><p>Kerangka kerja perencanaan jangka menengah.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan ketiga gelombang transformasi sekaligus dalam satu kuartal.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Kesiapan Go-Live</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan aspek teknis, keamanan, dan kesiapan operator tuntas sebelum sistem dinyatakan beroperasi resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan aspek teknis, keamanan, dan kesiapan operator tuntas sebelum sistem dinyatakan beroperasi resmi.</p>
  <h4>Poin bahasan</h4><p>Sebelum masuk operasional penuh, verifikasi akurasi angka sensor vs HMI (di atas 99%), status backup otomatis, aktivasi enkripsi &amp; ACL, serta pelatihan singkat operator setiap shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Go-live yang disiplin memastikan kepercayaan pengguna terhadap akurasi dashboard tetap tinggi sejak hari pertama (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek final: 1. Akurasi data; 2. Store-and-forward teruji; 3. ACL/TLS aktif; 4. SOP troubleshooting cetak tersedia; 5. Tim terlatih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada hari pertama angka dashboard meleset 20% akibat salah faktor skala, operator akan kehilangan kepercayaan dan kembali ke catatan kertas. Latihan: sebutkan satu uji penting yang membuktikan fitur store-and-forward bekerja benar sebelum go-live.</p>
  <h4>Batas Cakupan</h4><p>Penutup proses pelaksanaan proyek.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus roadmap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan peluncuran sistem sebelum memverifikasi ketepatan angka produksi bersama tim lini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Lini Produksi Terhubung dari Lapangan ke ERP</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep mulai dari retrofit mesin, gateway, MQTT/OPC UA, TSDB, hingga konfirmasi order ERP.</p>
  <details>
  <summary><h3>A. Profil Lini Produksi dan Sasaran Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merumuskan kasus nyata lini pengisian dan pengepakan campuran mesin baru (greenfield) dan mesin lama (brownfield).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kasus nyata lini pengisian dan pengepakan campuran mesin baru (greenfield) dan mesin lama (brownfield).</p>
  <h4>Poin bahasan</h4><p>Sebuah lini memiliki 3 stasiun: Mesin Pengisi otomatis baru (PLC ber-OPC UA), Mesin Pelabel lama keluaran 2008 (tanpa Ethernet), dan Mesin Karton baru (Modbus TCP). Target: visibilitas output waktu-nyata, deteksi henti, dan konfirmasi otomatis order ke ERP.</p>
  <h4>Definisi &amp; notasi</h4><p>Studi kasus mengilustrasikan arsitektur hibrida yang paling sering ditemui di pabrik menengah Indonesia (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target terukur: hilangkan rekap kertas shift, akurasi hitungan ≥ 99,5%, respons henti kurang dari 3 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga mesin dihubungkan lewat satu panel edge gateway di dekat Lini 01 tanpa menghentikan produksi lebih dari 4 jam saat libur akhir pekan. Latihan: sebutkan jenis sensor retrofit yang cocok membaca output pada mesin pelabel lama.</p>
  <h4>Batas Cakupan</h4><p>Skenario integrasi terpadu tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengganti seluruh mesin pelabel lama yang masih berfungsi baik hanya demi mendapatkan port Ethernet.</p>
  </details>
  <details>
  <summary><h3>B. Desain Pengambilan Data, Gateway, dan Hierarki Topik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan sumber sinyal tiap mesin ke gateway tunggal beserta skema topik MQTT standar ISA-95.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sumber sinyal tiap mesin ke gateway tunggal beserta skema topik MQTT standar ISA-95.</p>
  <h4>Poin bahasan</h4><p>Gateway membaca Mesin Pengisi lewat OPC UA, Mesin Karton lewat Modbus TCP, dan Mesin Pelabel lewat modul I/O 24 VDC (sensor fotoelektrik + CT arus). Seluruhnya disatukan dalam satu pola topik MQTT konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Unifikasi skema topik di lapisan edge menyembunyikan keragaman protokol tua di belakang antarmuka seragam (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh topik: <code>nusantara/karawang/kemas/lini01/filler01/output_pcs</code> dan <code>.../labeler01/status</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan deadband dan Report by Exception membuat seluruh data ketiga mesin hanya membutuhkan sekitar 18 MB/hari (≈540 MB/bulan). Latihan: tuliskan topik status koneksi LWT untuk gateway Lini 01.</p>
  <h4>Batas Cakupan</h4><p>Contoh implementasi desain topik dan protokol.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 2, Bab 3, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai tiga format nama variabel berbeda karena tiga mesin tersebut berbeda usia dan merek.</p>
  </details>
  <details>
  <summary><h3>C. Alur Jaringan Aman Melalui Zona DMZ dan Broker</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun rute koneksi keluar terenkripsi dari jaringan OT menuju broker pusat di zona DMZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rute koneksi keluar terenkripsi dari jaringan OT menuju broker pusat di zona DMZ.</p>
  <h4>Poin bahasan</h4><p>Panel gateway berada di VLAN OT (10.10.1.x). Firewall hanya mengizinkan koneksi keluar port 8883 (MQTT TLS) menuju broker pusat di DMZ (10.20.0.10). Aplikasi MES dan database TSDB berada di VLAN IT dan berlangganan dari DMZ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan VLAN + DMZ memenuhi prinsip perlindungan berlapis IEC 62443 (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah koneksi: VLAN OT → Firewall → Broker DMZ ← Firewall ← Server MES/TSDB.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat dilakukan uji keamanan, laptop dari jaringan kantor tidak dapat melakukan ping atau mengakses port PLC di VLAN OT sama sekali. Latihan: sebutkan manfaat mengaktifkan ACL baca/tulis unik untuk gateway Lini 01.</p>
  <h4>Batas Cakupan</h4><p>Penerapan keamanan arsitektur dasar.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 8 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel langsung dari switch kantor menuju port PLC mesin pengisi.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpanan TSDB, Dashboard Lini, dan Integrasi ERP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan data MQTT ke penyimpanan historis, layar Andon, dan konfirmasi batch ke sistem ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan data MQTT ke penyimpanan historis, layar Andon, dan konfirmasi batch ke sistem ERP.</p>
  <h4>Poin bahasan</h4><p>Klien ingesti membaca seluruh topik <code>lini01/#</code>, memvalidasi batas nilai, menyimpannya ke TSDB (retensi raw 60 hari), dan menampilkan status langsung di TV Andon. Saat order selesai, MES mengirim ringkasan konfirmasi ber-ID unik ke ERP.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi asinkron menjaga pencatatan order tetap tahan gangguan saat ERP sedang perawatan rutin (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan akhir batch: <code>{tx_id, order_id, qty_good, qty_reject, downtime_min}</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim gudang langsung mengetahui kapan 10.000 karton selesai diproduksi dan siap dimuat ke truk tanpa menunggu laporan kertas keesokan paginya. Latihan: mengapa konfirmasi dikirim per batch/akhir shift alih-alih per satu karton ke ERP?</p>
  <h4>Batas Cakupan</h4><p>Integrasi akhir menuju lapisan bisnis.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 10, Bab 11, Bab 12, dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan satu transaksi akuntansi baru ke ERP setiap kali 1 botol melewati sensor fotoelektrik.</p>
  </details>
  <details>
  <summary><h3>E. Hasil Uji Coba Paralel dan Pelajaran Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi selisih angka sensor vs fisik dan perbaikan kecil sebelum sistem diperluas ke Lini 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi selisih angka sensor vs fisik dan perbaikan kecil sebelum sistem diperluas ke Lini 02.</p>
  <h4>Poin bahasan</h4><p>Selama 2 minggu uji paralel, akurasi hitungan awal sempat 97,8% karena pantulan cahaya pada botol bening memicu hitungan ganda. Penambahan filter debounce 150 ms dan penyesuaian sudut sensor mengangkat akurasi menjadi 99,7%.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi paralel di lapangan menangkap cacat sensor fisik yang tak terlihat saat simulasi perangkat lunak (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil akhir pilot: Akurasi 99,7%, Waktu rekap laporan 0 menit (otomatis), Downtime tunggu bahan turun 18%.</p>
  <h4>Contoh &amp; latihan</h4><p>Keberhasilan terdokumentasi ini menjadi dasar persetujuan anggaran perluasan standar yang sama ke Lini 02 hingga Lini 05. Latihan: sebutkan dua pelajaran penting yang wajib didokumentasikan sebelum memperluas ke lini lain.</p>
  <h4>Batas Cakupan</h4><p>Penutup studi kasus terpadu.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan seluruh pembahasan Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji paralel dan langsung merayakan keberhasilan di hari pertama instalasi.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Teknis ke Implementasi Perangkat Klien (Buku 67)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas cakupan arsitektur buku ini dibanding implementasi tingkat kode pada perangkat embedded.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas cakupan arsitektur buku ini dibanding implementasi tingkat kode pada perangkat embedded.</p>
  <h4>Poin bahasan</h4><p>Buku 24 memfokuskan arsitektur, pemilihan protokol, desain topik, keamanan tingkat sistem, dan integrasi hingga ERP. Implementasi baris kode klien MQTT pada mikrokontroler, konfigurasi sertifikat TLS per perangkat, dan pembaruan OTA dikupas khusus di Buku 67.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian cakupan menjaga fokus pembaca antara rekayasa sistem pabrik dan pemrograman perangkat embedded (Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta rujukan: Buku 24 (Arsitektur IIoT–ERP) → Buku 67 (Klien MQTT, TLS, OTA perangkat) &amp; Buku 55 (OEE mesin).</p>
  <h4>Contoh &amp; latihan</h4><p>Arsitek otomasi merancang pola topik dan DMZ menggunakan panduan Buku 24, sementara insinyur firmware menerapkan kode klien TLS di ESP32/Linux edge memakai Buku 67. Latihan: sebutkan satu hal yang tetap wajib disepakati bersama antara tim arsitektur dan tim firmware.</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas cakupan seri buku.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan di bagian awal buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rancangan topologi pabrik dengan debugging memori mikrokontroler dalam satu proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Ringkasan Kompetensi dan Arah Perkembangan Otomasi Terhubung</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka berpikir arsitektur IIoT dan memetakan perkembangan teknologi masa depan yang relevan bagi pabrik.</p>
  <details>
  <summary><h3>A. Sepuluh Prinsip Desain Konektivitas Pabrik yang Tangguh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun checklist inti yang memandu setiap keputusan konektivitas shop floor menuju ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist inti yang memandu setiap keputusan konektivitas shop floor menuju ERP.</p>
  <h4>Poin bahasan</h4><p>Konektivitas yang tahan lama bertumpu pada standar terbuka (MQTT/OPC UA), struktur topik ISA-95, pemisahan OT/IT lewat DMZ, fitur store-and-forward, validasi kualitas data, dan pentahapan berbasis nilai bisnis.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur modular dan standar terbuka memperpanjang umur pakai sistem serta menekan biaya perawatan jangka panjang (Wollschlaeger et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip emas: Start small, standardize early, secure by design, keep OT reliable.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap kali tim menerima proposal vendor baru, gunakan sepuluh prinsip ini sebagai filter cepat untuk mengevaluasi risiko lock-in dan keamanan. Latihan: pilih dua prinsip yang paling mendesak diperbaiki di fasilitas kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Sintesis seluruh isi Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengejar tren teknologi terbaru sambil mengabaikan keamanan dasar dan kebersihan data sensor.</p>
  </details>
  <details>
  <summary><h3>B. Peran Masa Depan: Time-Sensitive Networking (TSN) dan 5G Privat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal sekilas perkembangan jaringan deterministik generasi baru untuk pabrik fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal sekilas perkembangan jaringan deterministik generasi baru untuk pabrik fleksibel.</p>
  <h4>Poin bahasan</h4><p>TSN memperluas standar Ethernet biasa agar mampu membawa trafik kontrol waktu-nyata milidetik berdampingan dengan data IIoT dalam satu kabel. Jaringan 5G privat pabrik menawarkan latensi rendah dan mobilitas penuh bagi robot AGV/AMR.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi TSN dan OPC UA PubSub menjanjikan komunikasi lintas vendor yang seragam dari sensor hingga cloud (IEC 62541-14:2020; Boyes et al., 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah masa depan: 1 kabel fisik terkonvergensi (TSN) + nirkabel deterministik (5G privat) untuk aset bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik otomotif modern mulai menguji sel perakitan modular tanpa kabel tarik panjang dengan mengandalkan 5G privat bagi robot bergerak dan sensor kualitas. Latihan: sebutkan satu alasan jaringan Wi-Fi biasa sulit menggantikan 5G privat untuk kendaraan AGV.</p>
  <h4>Batas Cakupan</h4><p>Wawasan singkat arah perkembangan industri; desain RF 5G tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memperluas bahasan media fisik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pabrik kecil wajib langsung memasang 5G privat padahal Ethernet kabel sudah mencukupi.</p>
  </details>
  <details>
  <summary><h3>C. Kesiapan Menuju AI di Lantai Pabrik (Edge AI)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan kualitas infrastruktur data Buku 24 dengan kesiapan memanfaatkan model analitik cerdas dari Bidang Ilmu Komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kualitas infrastruktur data Buku 24 dengan kesiapan memanfaatkan model analitik cerdas dari Bidang Ilmu Komputer.</p>
  <h4>Poin bahasan</h4><p>Semakin banyak gateway modern mendukung akselerator komputasi untuk menjalankan model deteksi anomali ringan langsung di tepi pabrik. Namun keberhasilannya tetap sangat bergantung pada data bersih, berlabel, dan terstruktur yang dibahas di buku ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Infrastruktur data andal merupakan prasyarat mutlak sebelum kecerdasan buatan memberikan manfaat produksi nyata (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prasyarat: Data Akurat → Histori Berkonteks → Label Kegagalan → Model AI (Bidang 08).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik yang sudah rapi mengumpulkan data getaran dan catatan kerusakan selama setahun siap bekerja sama dengan tim data sains untuk mendeteksi cacat bantalan lebih dini. Latihan: mengapa algoritma AI tidak bisa menyelamatkan pabrik yang data sensornya sering putus dan salah satuan?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas rujukan ke Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membeli modul &#x27;AI&#x27; instan tanpa memiliki basis data historis dan sensor yang terawat.</p>
  </details>
  <details>
  <summary><h3>D. Pemetaan Lintas Buku dalam Seri Kontrol Mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan pembaca tahu di mana mendalami topik terkait seperti OEE mesin, pemrograman PLC, dan klien MQTT/TLS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tahu di mana mendalami topik terkait seperti OEE mesin, pemrograman PLC, dan klien MQTT/TLS.</p>
  <h4>Poin bahasan</h4><p>Seri ini dirancang modular: pemrograman logika PLC ada di buku rumpun PLC sebelumnya; penerapan OEE di sisi mesin ada di Buku 55; implementasi kode klien MQTT, TLS, dan OTA berada di Buku 67; serta robotika dimulai pada Buku 25.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan lintas buku memudahkan penyusunan jalur belajar rekayasa otomasi pabrik yang utuh tanpa pengulangan materi (ANSI/ISA-95, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Navigasi: Buku 24 (Arsitektur IIoT) → Buku 55 (OEE Mesin) | Buku 67 (Implementasi MQTT/TLS/OTA) | Buku 25 (Robotika).</p>
  <h4>Contoh &amp; latihan</h4><p>Insinyur yang telah menuntaskan arsitektur pabrik di Buku 24 dapat langsung melangkah ke Buku 55 untuk menajamkan metrik efisiensi di lini mesin. Latihan: tentukan buku rujukan selanjutnya yang paling sesuai dengan proyek Anda saat ini.</p>
  <h4>Batas Cakupan</h4><p>Panduan navigasi seri.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian batas cakupan seri.</p>
  <h4>Kesalahan umum</h4><p>Mencari detail skrip TLS di Buku 24 padahal materi tersebut berada di Buku 67.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Mandiri Perancangan Arsitektur IIoT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan latihan akhir menggambar rancangan konektivitas satu lini pabrik dari lantai hingga ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan latihan akhir menggambar rancangan konektivitas satu lini pabrik dari lantai hingga ERP.</p>
  <h4>Poin bahasan</h4><p>Kompetensi buku ini terukur saat pembaca mampu memetakan 3 mesin berbeda, memilih protokol lokal/cloud yang tepat, menyusun pohon topik ISA-95, menggambar rute VLAN/DMZ, menetapkan retensi TSDB, dan merumuskan pilot 90 hari beserta target ROI.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis rancangan menyeluruh melatih keseimbangan antara kecanggihan teknis, keamanan siber, dan kelayakan biaya bisnis (Kagermann et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas akhir: rancang 1 halaman arsitektur lini produksi lengkap (sensor → gateway → protokol → DMZ → TSDB → MES/ERP).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyajikan rancangan satu halaman tersebut di hadapan manajer pabrik dan tim IT membantu memperoleh kesepakatan cepat sebelum membeli perangkat pilot. Latihan: susun daftar 5 tag paling kritis beserta satuan dan deadband untuk satu mesin di fasilitas Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi mandiri Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan kelompok PLC, SCADA, dan Otomasi Pabrik sebelum masuk Robotika (Buku 25).</p>
  <h4>Kesalahan umum</h4><p>Menyusun dokumen arsitektur tebal penuh istilah pemasaran tanpa diagram alur data dan keamanan konkret.</p>
  </details>
</details>
