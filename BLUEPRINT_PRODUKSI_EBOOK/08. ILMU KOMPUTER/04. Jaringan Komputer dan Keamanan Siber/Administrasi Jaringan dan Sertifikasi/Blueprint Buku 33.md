<h1>Blueprint Buku 33 — Network Monitoring: SNMP dan Zabbix</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Network monitoring (SNMP: v2c/v3; Zabbix, Nagios, PRTG; aplikasi: NOC, uptime, bandwidth); aplikasi di ISP dan enterprise Indonesia. TIDAK membahas network troubleshooting (dibahas di Buku 35).</p>

<details open><summary><h2>Bab 1: Fondasi Pemantauan Jaringan dan Arsitektur NOC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran pemantauan jaringan proaktif, metrik dasar ketersediaan layanan, serta posisi SNMP, Zabbix, Nagios, dan PRTG di NOC ISP maupun enterprise.</p>

<details open><summary><h3>A. Tujuan Pemantauan Jaringan Proaktif vs Reaktif</h3></summary>
<p><em>Pergeseran dari pelaporan pengguna menuju deteksi anomali otomatis (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan model pemantauan reaktif dan proaktif serta menghitung dampaknya terhadap Mean Time to Detect (MTTD). Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemantauan reaktif menunggu tiket gangguan dari pelanggan sebelum bertindak</li>
<li>Pemantauan proaktif mengukur ketersediaan dan utilisasi secara berkala sebelum ambang kritis terlampaui</li>
<li>Nilai bisnis pengurangan MTTD bagi ISP dan operasional enterprise</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mean Time to Detect (MTTD) menyatakan rata-rata selisih waktu antara saat gangguan mulai terjadi hingga sistem peringatan memberi tahu operator NOC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase penurunan MTTD melalui D_pct = ((MTTD_awal - MTTD_baru) / MTTD_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah NOC sebelumnya baru mengetahui link down setelah pelanggan menelepon rata-rata 28 menit kemudian. Setelah menerapkan polling proaktif 60 detik dengan peringatan otomatis, MTTD turun menjadi 1,5 menit. Penurunan MTTD adalah ((28 - 1,5) / 28) x 100% = 94,64%. Latihan: Hitung persentase penurunan MTTD apabila deteksi otomatis memangkas waktu dari 40 menit menjadi 2 menit.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas konsep dasar dan strategi pemantauan; tidak mengulas langkah troubleshooting mendalam (dibahas pada Buku 35).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi penetapan SLA dan ambang alert pada Bab 2 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemasangan alat pemantauan otomatis sama dengan penyelesaian masalah tanpa adanya prosedur respons operator.</p>
</details>

<details open><summary><h3>B. Indikator Kinerja Utama: Availability, Uptime, dan Downtime</h3></summary>
<p><em>Konversi target SLA tahunan menjadi anggaran waktu henti (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung anggaran downtime bulanan dan tahunan dari berbagai tingkat ketersediaan layanan (99% hingga 99,99%). Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus ketersediaan berbasis MTBF dan MTTR</li>
<li>Tabel konversi SLA 99%, 99,5%, 99,9%, dan 99,99% per tahun</li>
<li>Pencatatan scheduled maintenance yang dikecualikan dari pelanggaran SLA</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Availability (A) dinyatakan A = (T_total - T_down) / T_total x 100% atau A = MTBF / (MTBF + MTTR).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Konversi hari ke menit (1 tahun 365 hari = 525.600 menit; 1 bulan 30 hari = 43.200 menit). 2. Kalikan dengan (1 - A/100) untuk memperoleh anggaran downtime maksimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk layanan enterprise dengan target SLA 99,9% per tahun, anggaran downtime maksimum adalah 525.600 x (1 - 0,999) = 525,6 menit (8 jam 45,6 menit per tahun). Pada SLA 99,95%, batasnya turun menjadi 262,8 menit/tahun. Latihan: Hitung anggaran downtime bulanan (30 hari) untuk SLA 99,5% dan 99,95%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas klausul kompensasi hukum penalti SLA pada kontrak ISP.</p>
<h4>Keterkaitan</h4>
<p>Digunakan dalam perancangan laporan SLA Zabbix pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mencampurkan waktu pemeliharaan terjadwal ke dalam downtime insiden sehingga laporan SLA tampak lebih buruk dari kenyataan.</p>
</details>

<details open><summary><h3>C. Pemantauan Active Check (Polling) vs Passive Check (Trap/Push)</h3></summary>
<p><em>Trade-off kesegaran data, beban CPU, dan ketahanan jaringan (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme pengambilan metrik secara aktif (pull) dengan penerimaan sinyal kejadian secara pasif (push). Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Active check/polling: server NMS meminta metrik secara periodik ke perangkat</li>
<li>Passive check/trap: perangkat mengirim pemberitahuan segera saat terjadi perubahan status</li>
<li>Strategi hibrida untuk menggabungkan tren berkala dan deteksi kejadian cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju permintaan polling sistem NMS adalah R_poll = N_item / T_interval item per detik (NVPS / values per second).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan total item metrik N_item yang dipantau. 2. Bagi dengan interval polling rata-rata T_interval (detik). 3. Gunakan trap/passive check untuk kejadian kritis mendadak agar polling tidak terlalu rapat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Zabbix memantau 24.000 item dengan interval rata-rata 60 detik, beban polling adalah 24.000 / 60 = 400 nilai per detik (NVPS). Apabila 12.000 item lain dipantau tiap 30 detik, tambahan beban adalah 12.000 / 30 = 400 NVPS sehingga total menjadi 800 NVPS. Latihan: Hitung total NVPS untuk 15.000 item berinterval 60 detik ditambah 9.000 item berinterval 15 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup protokol streaming telemetry gNMI tingkat router core penyedia layanan.</p>
<h4>Keterkaitan</h4>
<p>Dasar perbandingan SNMP GET versus SNMP Trap pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memasang interval polling 1 detik pada ribuan interface switch tanpa menghitung beban CPU perangkat dan server NMS.</p>
</details>

<details open><summary><h3>D. Arsitektur Monitoring Terpusat vs Terdistribusi (Proxy)</h3></summary>
<p><em>Penanganan multi-cabang dan segmen jaringan terisolasi (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapan arsitektur server tunggal cukup dan kapan proxy terdistribusi wajib ditempatkan di cabang. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Server tunggal untuk kampus atau satu datacenter dengan latensi rendah</li>
<li>Arsitektur proxy untuk mengumpulkan data lokal cabang lalu mengirim ringkasan terenkripsi</li>
<li>Penyangga data (local buffer) saat tautan WAN cabang terputus sementara</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kebutuhan penyimpanan buffer proxy selama gangguan WAN berdurasi D detik adalah B_proxy = NVPS_cabang x S_sampel x D byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung NVPS masing-masing lokasi cabang. 2. Estimasi ukuran rata-rata satu nilai metrik (sekitar 80–128 byte). 3. Pastikan ruang disk SQLite/MySQL proxy sanggup menampung buffer gangguan terpanjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kantor cabang menghasilkan 250 NVPS dengan ukuran rata-rata 100 byte per sampel. Jika link WAN putus selama 4 jam (14.400 detik), proxy harus menyangga 250 x 100 x 14.400 = 360.000.000 byte (360 MB) agar tidak ada data grafik yang hilang. Latihan: Hitung ukuran buffer minimum (dalam MB) untuk cabang berbeban 180 NVPS selama gangguan WAN 6 jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi replikasi basis data PostgreSQL/TimescaleDB multi-region.</p>
<h4>Keterkaitan</h4>
<p>Diperdalam pada implementasi Zabbix Proxy di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan polling SNMP langsung melintasi VPN cabang yang lambat sehingga antrean timeout memicu false positive massal.</p>
</details>

<details open><summary><h3>E. Peta Ekosistem Tool: SNMP, Zabbix, Nagios, dan PRTG</h3></summary>
<p><em>Kriteria pemilihan platform sesuai skala perangkat dan tim NOC (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kapabilitas Zabbix, Nagios Core/XI, dan PRTG berdasarkan arsitektur, lisensi, dan kemudahan ekspansi. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Zabbix: open-source penuh, basis data historis kuat, auto-discovery LLD, tanpa batas sensor berlisensi</li>
<li>Nagios: ringan, plugin cek ekstensif, kuat pada status host/service biner</li>
<li>PRTG: berbasis Windows, antarmuka cepat dipakai, lisensi berjenjang berdasarkan jumlah sensor</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Total kebutuhan sensor S_total pada PRTG atau item pada Zabbix didekati oleh S_total = N_device x S_per_device.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Inventarisasi jumlah router, switch, server, dan tautan aktif. 2. Kalikan rata-rata sensor yang dibutuhkan per perangkat (CPU, RAM, suhu, N interface). 3. Bandingkan biaya lisensi berjenjang terhadap biaya pemeliharaan server open-source.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah perusahaan memantau 60 perangkat jaringan dengan rata-rata 25 sensor per perangkat (total 60 x 25 = 1.500 sensor). Jika lisensi komersial bertingkat 1.000 sensor tidak cukup, perusahaan harus naik ke paket 2.500 sensor dengan sisa cadangan 1.000 sensor (utilisasi 60%). Latihan: Hitung kebutuhan total sensor untuk 140 perangkat dengan rata-rata 18 sensor per perangkat.</p>
<h4>Batas Cakupan</h4>
<p>Harga lisensi perangkat lunak dapat berubah sewaktu-waktu sesuai kebijakan vendor.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembahasan khusus Zabbix (Bab 8–12), Nagios (Bab 16), dan PRTG (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Memilih platform pemantauan hanya berdasarkan tampilan dasbor tanpa mengecek ketersediaan template dan kapasitas skalabilitas jangka panjang.</p>
</details>

</details>

<details open><summary><h2>Bab 2: Metrik Jaringan Kritis dan Metodologi Monitoring</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan metrik bernilai tinggi (Golden Signals, USE Method) agar operator NOC tidak tenggelam dalam data tak terpakai.</p>

<details open><summary><h3>A. Four Golden Signals untuk Layanan Jaringan</h3></summary>
<p><em>Latency, Traffic, Errors, dan Saturation pada pemantauan NOC (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan empat sinyal utama ke dalam metrik perangkat jaringan nyata (RTT, bps, CRC, utilisasi CPU/link). Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Latency: waktu tempuh ICMP RTT dan jitter tautan WAN</li>
<li>Traffic: laju bit masuk/keluar (bps) dan paket per detik (pps)</li>
<li>Errors: drop paket, CRC error, overrun; Saturation: antrean buffer dan utilisasi CPU</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kesalahan paket P_err = (P_rusak + P_buang) / P_total x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pantau keempat sinyal untuk setiap tautan inti ISP atau uplink cabang. 2. Pasang peringatan awal pada saturation (mis. utilisasi 75%) sebelum packet drop mulai terjadi. 3. Pisahkan latency ICMP pemantauan dari trafik data produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu tautan uplink 10 Gbps mencatat 850.000 paket/detik dengan rata-rata 425 paket drop/detik akibat buffer penuh. Rasio errornya adalah (425 / 850.000) x 100% = 0,05%. Meski kecil, jika terjadi pada trafik TCP, angka ini dapat memangkas throughput efektif secara nyata. Latihan: Hitung persentase error jika terdapat 180 paket CRC dari 120.000 paket/detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metrik performa lapisan kode aplikasi (APM tracing).</p>
<h4>Keterkaitan</h4>
<p>Digunakan saat menyusun trigger dan ambang batas Zabbix pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau grafik bandwidth (traffic) dan mengabaikan error serta saturation hingga keluhan lambat bermunculan.</p>
</details>

<details open><summary><h3>B. Metode USE (Utilization, Saturation, Errors) pada Perangkat</h3></summary>
<p><em>Penerapan USE untuk router, switch, firewall, dan server NMS (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kapasitas CPU, memori, dan antarmuka perangkat menggunakan tiga dimensi metode USE. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Utilization: persentase waktu atau kapasitas sumber daya yang sedang sibuk</li>
<li>Saturation: panjang antrean kerja yang menunggu diproses</li>
<li>Errors: jumlah kegagalan perangkat keras, buffer overflow, atau interface reset</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Utilisasi link dupleks penuh arah masuk diukur U_in = (Rate_in / Speed_link) x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftar seluruh sumber daya fisik (CPU, RAM, disk I/O, port Ethernet). 2. Petakan minimal satu metrik U, S, dan E untuk masing-masing sumber daya. 3. Prioritaskan perbaikan pada komponen dengan saturation tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Interface router 1 Gbps melewatkan 820 Mbps masuk dan 340 Mbps keluar pada jam sibuk. Utilisasi arah masuk adalah (820 / 1.000) x 100% = 82% (melewati ambang peringatan 80%), sedangkan arah keluar adalah 34%. Latihan: Hitung utilisasi masuk dan keluar pada tautan 10 Gbps bila trafik puncak mencapai 7,6 Gbps masuk dan 4,2 Gbps keluar.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mencakup pemantauan metrik sumber daya; tidak mengulas pergantian perangkat keras fisik.</p>
<h4>Keterkaitan</h4>
<p>Mendukung analisis tren kapasitas tautan pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap utilisasi RAM 90% pada server Linux Zabbix selalu berbahaya padahal sebagian besar dipakai sebagai cache halaman disk.</p>
</details>

<details open><summary><h3>C. Pemantauan Bandwidth: Counter 32-bit vs 64-bit (HC)</h3></summary>
<p><em>Mencegah wrap-around grafik palsu pada tautan 1 Gbps dan 10 Gbps (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa tautan cepat wajib memakai counter SNMP 64-bit (ifHCInOctets) agar grafik tidak terpotong. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Counter 32-bit maksimum bernilai 2^32 - 1 = 4.294.967.295 byte (~4,29 GB)</li>
<li>Pada tautan 10 Gbps, counter 32-bit mengalami wrap-around hanya dalam ~3,4 detik</li>
<li>Counter 64-bit (IF-MIB HC) sanggup menampung 2^64 - 1 byte tanpa wrap selama bertahun-tahun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu wrap-around counter 32-bit pada tautan berkecepatan R bit/detik penuh adalah t_wrap = (2^32 x 8) / R detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Selalu gunakan OID 64-bit (ifHCInOctets / ifHCOutOctets) untuk tautan &gt;= 100 Mbps. 2. Pastikan perangkat menggunakan SNMPv2c atau SNMPv3 karena SNMPv1 tidak mendukung tipe data Counter64. 3. Hitung ulang kecepatan saat interval polling lebih besar dari t_wrap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tautan 1 Gbps (10^9 bps) yang terisi penuh, waktu wrap-around counter 32-bit adalah (4.294.967.296 x 8) / 10^9 = 34,36 detik. Jika interval polling NMS adalah 60 detik, counter akan berputar penuh sebelum pembacaan berikutnya sehingga grafik memunculkan jurang/angka salah. Latihan: Hitung waktu wrap-around counter 32-bit pada tautan 100 Mbps penuh dan pada 10 Gbps penuh.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemilihan tipe counter MIB SNMP untuk grafik bandwidth.</p>
<h4>Keterkaitan</h4>
<p>Langsung diaplikasikan pada OID IF-MIB pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Tetap menggunakan OID 32-bit ifInOctets pada port fiber 10G sehingga grafik bandwidth mendadak turun ke angka aneh.</p>
</details>

<details open><summary><h3>D. Perhitungan Laju Bandwidth dari Delta Counter Oktet</h3></summary>
<p><em>Konversi dua pembacaan byte berurutan menjadi satuan Mbps (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kecepatan transmisi rata-rata dalam bit/detik dari selisih dua sampel SNMP counter oktet. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Oktet (byte) dikalikan 8 untuk mendapatkan jumlah bit</li>
<li>Penggunaan selisih waktu aktual (t2 - t1) untuk menghindari bias keterlambatan polling</li>
<li>Penanganan nilai counter turun akibat reboot perangkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju bandwidth rata-rata R = ((C_2 - C_1) x 8) / (t_2 - t_1) bit/detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil nilai counter C_1 pada waktu t_1 dan C_2 pada waktu t_2. 2. Pastikan C_2 &gt;= C_1 (jika tidak, abaikan sampel karena kemungkinan reboot atau wrap). 3. Kalikan selisih dengan 8 dan bagi dengan selisih detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada t_1 = 0 detik, ifHCInOctets = 1.500.000.000 byte. Pada t_2 = 60 detik, nilai terbaca 1.950.000.000 byte. Delta = 450.000.000 byte. Kecepatan rata-rata adalah (450.000.000 x 8) / 60 = 60.000.000 bps = 60 Mbps. Latihan: Hitung laju Mbps bila counter bertambah dari 8.000.000.000 byte ke 8.375.000.000 byte dalam interval 30 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode kompresi data deret waktu (Gorilla/Delta-of-Delta).</p>
<h4>Keterkaitan</h4>
<p>Dasar fungsi preprocessing Change per second di Zabbix pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan delta byte dengan 8 sehingga melaporkan angka dalam Megabyte/detik alih-alih Megabit/detik.</p>
</details>

<details open><summary><h3>E. Metode Persentil ke-95 (95th Percentile) pada Billing ISP</h3></summary>
<p><em>Menyingkirkan lonjakan sesaat saat mengukur kapasitas langganan (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tagihan dan kapasitas puncak wajar menggunakan aturan persentil ke-95 pada sampel interval 5 menit. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengambilan sampel trafik setiap 5 menit (8.640 sampel dalam 30 hari)</li>
<li>Membuang 5% sampel tertinggi sebagai toleransi burst sesaat</li>
<li>Nilai sampel tertinggi berikutnya digunakan sebagai dasar tagihan/kapasitas ISP</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam 30 hari berinterval 5 menit terdapat N = (30 x 24 x 60) / 5 = 8.640 sampel; jumlah sampel teratas yang dibuang adalah 0,05 x 8.640 = 432 sampel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan seluruh nilai sampel trafik dari terbesar ke terkecil. 2. Buang 5% sampel paling atas (432 sampel untuk 30 hari penuh). 3. Nilai pada urutan ke-433 menjadi angka 95th percentile.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah perusahaan mengambil 200 sampel trafik (urut menurun) dengan 12 nilai teratas berupa lonjakan 95–120 Mbps dan nilai ke-11 sebesar 82 Mbps. Dengan membuang 5% sampel teratas (0,05 x 200 = 10 sampel), angka persentil ke-95 jatuh pada sampel ke-11, yaitu 82 Mbps — lebih hemat 38 Mbps dibanding puncak absolut 120 Mbps. Latihan: Berapa jumlah sampel yang dibuang dalam satu minggu (7 hari) dengan interval pencatatan 5 menit?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail klausul tarif transit IP internasional.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan metrik pemantauan jaringan dengan kebutuhan bisnis ISP di Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Menilai kebutuhan upgrade tautan ISP semata-mata dari satu lonjakan 1 menit dalam sebulan tanpa melihat persentil ke-95.</p>
</details>

</details>

<details open><summary><h2>Bab 3: Arsitektur Protokol SNMP: Manager, Agent, dan PDU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip kerja Simple Network Management Protocol (SNMP), transport UDP 161/162, serta perbedaan struktur SNMPv1, v2c, dan v3.</p>

<details open><summary><h3>A. Komponen Utama SNMP: Manager, Agent, dan MIB</h3></summary>
<p><em>Model komunikasi client-server terbalik untuk perangkat jaringan (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan peran Network Management Station (NMS/Manager), SNMP Agent pada perangkat, dan basis data MIB. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Manager (NMS) berjalan di server pemantauan (Zabbix, Nagios, PRTG)</li>
<li>Agent tertanam pada router, switch, firewall, server, dan UPS</li>
<li>MIB mendefinisikan daftar variabel metrik yang dapat dibaca atau diubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SNMP menggunakan protokol UDP port 161 untuk permintaan/respons polling dan UDP port 162 untuk pengiriman trap/inform asinkron.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Aktifkan agent SNMP di perangkat terkelola. 2. Izinkan akses UDP 161 hanya dari alamat IP server NMS. 3. Buka UDP 162 ke arah server NMS apabila memakai SNMP trap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah datacenter memantau 400 perangkat jaringan melalui satu NMS. Jika tiap perangkat mengirim rata-rata 20 permintaan GET/detik ke port UDP 161 dengan ukuran paket respons 140 byte, trafik masuk NMS adalah 400 x 20 x 140 = 1.120.000 byte/detik atau 8,96 Mbps. Latihan: Hitung trafik masuk NMS dalam Mbps jika 250 perangkat dipolling masing-masing 10 GET/detik dengan ukuran respons 160 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup protokol alternatif NETCONF/YANG.</p>
<h4>Keterkaitan</h4>
<p>Dasar konfigurasi SNMP pada router/switch di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Membuka port TCP 161 di firewall padahal SNMP berjalan di atas UDP 161 dan UDP 162.</p>
</details>

<details open><summary><h3>B. Operasi PDU SNMP: Get, GetNext, GetBulk, Set, dan Trap</h3></summary>
<p><em>Pemilihan operasi paling efisien untuk membaca tabel interface (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan efisiensi pertukaran paket antara GetNext (snmpwalk) dan GetBulk (snmpbulkwalk) pada SNMPv2c/v3. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>GetRequest mengambil satu atau beberapa OID spesifik</li>
<li>GetNext menelusuri pohon MIB satu per satu secara berurutan</li>
<li>GetBulk mengambil banyak baris tabel sekaligus dalam satu paket balasan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah round-trip untuk membaca tabel berisi B baris dengan parameter max-repetitions M pada GetBulk adalah R = ceil(B / M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan GetRequest untuk metrik skalar tunggal (mis. sysUpTime). 2. Gunakan GetBulk untuk tabel besar (mis. 48 port switch). 3. Hindari SetRequest kecuali untuk otomasi terkontrol dengan hak akses ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membaca 120 baris tabel interface (nama, status, byte masuk/keluar) pada switch modular: GetNext membutuhkan 120 round-trip permintaan-respons, sedangkan GetBulk dengan max-repetitions = 20 hanya membutuhkan ceil(120 / 20) = 6 round-trip — memangkas 95% jumlah paket permintaan. Latihan: Hitung jumlah round-trip GetBulk bila tabel berisi 250 entri dengan max-repetitions = 25.</p>
<h4>Batas Cakupan</h4>
<p>Parameter max-repetitions terlalu besar dapat memicu fragmentasi UDP bila melampaui MTU.</p>
<h4>Keterkaitan</h4>
<p>Dipakai langsung dalam penyetelan item SNMP di Zabbix Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memakai GetBulk dengan max-repetitions sangat besar (mis. 500) sehingga paket respons melampaui MTU dan dibuang jaringan.</p>
</details>

<details open><summary><h3>C. Evolusi SNMPv1 ke SNMPv2c: Counter64 dan GetBulk</h3></summary>
<p><em>Peningkatan tipe data dan efisiensi pengambilan tabel massal (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fitur baru SNMPv2c dibandingkan SNMPv1 serta keterbatasan keamanannya yang masih memakai community string plaintext. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penambahan tipe data Counter64 untuk tautan berkecepatan tinggi</li>
<li>Pengenalan operasi GetBulkRequest dan InformRequest (trap dengan ACK)</li>
<li>Community string masih dikirim tanpa enkripsi di jaringan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio perbedaan ukuran header keamanan sangat kecil, namun risiko intersepsi plaintext tetap 100% pada jalur yang tidak terenkripsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jangan pernah menggunakan SNMPv1 untuk tautan &gt;= 100 Mbps. 2. Gunakan SNMPv2c hanya pada VLAN manajemen terisolasi dengan ACL ketat. 3. Hindari string default public dan private.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jaringan manajemen terisolasi, sebuah skrip memantau 50 switch masing-masing 24 port (1.200 port). Migrasi dari GetNext SNMPv1 ke GetBulk SNMPv2c (batch 24) menurunkan jumlah paket permintaan per siklus polling dari 1.200 menjadi 50 paket (turun 95,83%). Latihan: Hitung penghematan jumlah paket permintaan per siklus jika 30 switch masing-masing memiliki 48 port dan memakai batch 16.</p>
<h4>Batas Cakupan</h4>
<p>Keamanan enkripsi dibahas tuntas pada SNMPv3 di subbab 3.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan pemahaman menuju migrasi SNMPv3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan community string default public aktif di perangkat yang memiliki alamat IP publik.</p>
</details>

<details open><summary><h3>D. Keamanan SNMPv3: USM, AuthNoPriv, dan AuthPriv</h3></summary>
<p><em>Autentikasi HMAC dan enkripsi AES pada pemantauan modern (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih level keamanan SNMPv3 (noAuthNoPriv, authNoPriv, authPriv) serta protokol hash dan enkripsi yang aman. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>User-based Security Model (USM) menggantikan community string</li>
<li>Level keamanan: noAuthNoPriv, authNoPriv (SHA/HMAC), authPriv (SHA + AES)</li>
<li>Hindari algoritma lawas MD5 dan DES karena rentan secara kriptografis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Overhead kriptografi pada CPU perangkat ringan dapat menambah latensi pemrosesan SNMP sekitar 10–30% dibanding plaintext v2c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan mode authPriv dengan SHA-256 (atau minimal SHA) dan AES-128/256. 2. Buat akun SNMPv3 read-only khusus untuk server NMS. 3. Batasi pandangan MIB (view) hanya pada cabang yang diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah NMS memproses 500 permintaan SNMPv2c/detik dengan CPU polling 20%, migrasi ke SNMPv3 authPriv (overhead +25%) menaikkan pemakaian CPU polling menjadi 20 x 1,25 = 25% — masih sangat aman dengan sisa kapasitas 75%. Latihan: Hitung pemakaian CPU polling baru jika beban awal 32% dan overhead enkripsi SNMPv3 sebesar 20%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model keamanan alternatif berbasis sertifikat TLS (TSM) RFC 5591.</p>
<h4>Keterkaitan</h4>
<p>Standar praktik keamanan wajib untuk ISP dan enterprise Indonesia pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengonfigurasi SNMPv3 dengan level noAuthNoPriv sehingga tidak memberi perlindungan autentikasi maupun enkripsi dibanding v2c.</p>
</details>

<details open><summary><h3>E. SNMP Trap versus SNMP Inform dan Keandalan Pengiriman</h3></summary>
<p><em>Perbedaan UDP fire-and-forget dibandingkan notifikasi ber-ACK (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih antara SNMP Trap (tanpa konfirmasi) dan Inform (dengan konfirmasi ulang) untuk alert kritis. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>SNMP Trap dikirim satu arah tanpa jaminan sampai ke NMS</li>
<li>SNMP Inform menunggu balasan Response dari NMS dan melakukan retry bila hilang</li>
<li>Trade-off: keandalan pengiriman tinggi pada Inform vs beban tambahan di NMS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peluang sebuah pesan Trap hilang setelah K kali pengiriman ulang independen dengan laju rugi paket p adalah p^(K+1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan Trap untuk event informatif berfrekuensi tinggi. 2. Gunakan Inform untuk kejadian kritis (link core down, PSU gagal) pada tautan WAN rawan drop. 3. Pastikan waktu timeout dan retry Inform wajar agar tidak memicu badai retry.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tautan WAN manajemen dengan packet loss 5% (p = 0,05), satu SNMP Trap biasa memiliki peluang gagal sampai sebesar 5%. Dengan SNMP Inform yang melakukan 2 kali retry (total 3 pengiriman), peluang gagal turun menjadi 0,05^3 = 0,000125 atau hanya 0,0125%. Latihan: Hitung peluang kegagalan pengiriman Inform dengan 3 kali retry pada tautan yang memiliki packet loss 4%.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berfokus pada mekanisme keandalan tingkat PDU SNMP.</p>
<h4>Keterkaitan</h4>
<p>Diimplementasikan bersama snmptrapd dan Zabbix trapper pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengonfigurasi SNMP Inform tetapi lupa menyesuaikan timeout sehingga badai pengiriman ulang membanjiri link yang sedang padat.</p>
</details>

</details>

<details open><summary><h2>Bab 4: Struktur MIB, OID, dan Pembacaan Metrik Perangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur hierarki pohon OID, berkas MIB standar maupun vendor-specific, serta perintah CLI snmpget/snmpwalk untuk verifikasi.</p>

<details open><summary><h3>A. Hierarki Pohon OID (Object Identifier) ISO hingga Enterprise</h3></summary>
<p><em>Navigasi cabang numerik standar 1.3.6.1.2.1 dan vendor 1.3.6.1.4.1 (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca arti segmen numerik OID standar RFC (mgmt/mib-2) dan OID privat milik vendor (Cisco, MikroTik, Fortinet). Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Akar pohon: iso(1).org(3).dod(6).internet(1)</li>
<li>Cabang standar: mgmt(2).mib-2(1) yaitu .1.3.6.1.2.1</li>
<li>Cabang vendor: private(4).enterprises(1) yaitu .1.3.6.1.4.1.&lt;vendor-id&gt;</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks penuh sebuah instance skalar selalu diakhiri akhiran .0 (mis. sysUpTime.0), sedangkan instance tabel diakhiri nomor indeks baris (mis. ifInOctets.2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pisahkan awalan cabang (.1.3.6.1.2.1 vs .1.3.6.1.4.1). 2. Identifikasi nama objek MIB dan apakah bersifat skalar atau tabel. 3. Pastikan akhiran indeks .0 atau ifIndex sesuai saat melakukan snmpget.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk memeriksa waktu nyala perangkat, sysUpTime adalah objek skalar .1.3.6.1.2.1.1.3.0 yang bernilai 17.280.000 hundredths of a second (centidetik). Konversi ke hari adalah 17.280.000 / 100 / 86.400 = 2,00 hari penuh. Latihan: Konversikan nilai sysUpTime sebesar 43.200.000 centidetik ke dalam satuan jam dan hari.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan definisi ASN.1 MIB kustom dari nol.</p>
<h4>Keterkaitan</h4>
<p>Dasar konfigurasi penemuan otomatis OID di Zabbix pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan snmpget pada objek skalar tanpa menambahkan akhiran .0 sehingga agent mengembalikan error No Such Instance.</p>
</details>

<details open><summary><h3>B. MIB-II Standar: System, Interfaces (IF-MIB), dan IP-MIB</h3></summary>
<p><em>Koleksi OID lintas vendor yang selalu tersedia di hampir semua perangkat (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan grup OID standar MIB-II (sysName, ifDescr, ifOperStatus, ifAdminStatus) untuk pemantauan multi-vendor. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Grup System (.1.3.6.1.2.1.1): sysDescr, sysUpTime, sysName, sysLocation</li>
<li>Grup Interfaces (.1.3.6.1.2.1.2.2): ifDescr, ifAdminStatus, ifOperStatus, ifSpeed</li>
<li>Pembandingan ifAdminStatus vs ifOperStatus untuk membedakan port dimatikan vs putus kabel</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Status numerik standar interface adalah 1 (up), 2 (down), dan 3 (testing) pada ifAdminStatus maupun ifOperStatus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tarik ifAdminStatus dan ifOperStatus secara berpasangan. 2. Picu peringatan hanya jika ifAdminStatus = 1 (up) tetapi ifOperStatus = 2 (down). 3. Gunakan ifAlias (deskripsi port) untuk memberi label lokasi pelanggan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah switch memiliki 48 port: 30 port aktif (admin=1, oper=1), 15 port cadangan sengaja dimatikan (admin=2, oper=2), dan 3 port seharusnya hidup tetapi kabelnya putus (admin=1, oper=2). Aturan monitoring cerdas hanya membunyikan 3 peringatan, memangkas alarm palsu dari 18 menjadi 3 (hemat 83,33%). Latihan: Hitung jumlah alarm yang benar dan penghematan false alert bila switch memiliki 24 port dengan 12 aktif, 10 cadangan admin-down, dan 2 link putus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan custom MIB Cisco CDP/LLDP.</p>
<h4>Keterkaitan</h4>
<p>Diimplementasikan langsung pada template Network Generic Device Zabbix pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan trigger peringatan hanya berdasarkan ifOperStatus = down sehingga seluruh port cadangan yang dimatikan ikut membunyikan sirene.</p>
</details>

<details open><summary><h3>C. MIB Vendor-Specific: Cisco, MikroTik, dan Sensor Suhu/Daya</h3></summary>
<p><em>Membaca metrik CPU, RAM, suhu, serta daya optik SFP (DDM) (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kebutuhan berkas MIB pabrikan untuk memantau metrik perangkat keras di luar cakupan standar MIB-II. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nomor enterprise IANA umum: Cisco (9), MikroTik (14988), Fortinet (12356), Juniper (2636)</li>
<li>Metrik non-standar: utilisasi CPU multi-core, suhu sasis, kecepatan kipas, daya terima optik Rx dBm</li>
<li>Translasi nilai integer berskala (mis. suhu 425 berarti 42,5 C)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika sensor mengembalikan bilangan bulat raw dengan faktor skala k (mis. k = 0,1), nilai fisik sebenarnya adalah V = raw x k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Unduh berkas MIB sesuai versi firmware vendor. 2. Lakukan snmpwalk pada cabang enterprise yang relevan. 3. Terapkan multiplier preprocessing di NMS agar satuan tampil akurat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sensor daya optik SFP pada router ISP mengembalikan integer mentah -2450 dengan faktor skala 0,01 dBm. Nilai daya terima sebenarnya adalah -2.450 x 0,01 = -24,50 dBm. Jika ambang kritis penerima SFP adalah -27,00 dBm, margin daya tersisa adalah 2,50 dB. Latihan: Hitung nilai fisik dan margin aman terhadap ambang -28,00 dBm bila raw sensor bernilai -2315 (skala 0,01 dBm).</p>
<h4>Batas Cakupan</h4>
<p>OID spesifik tiap seri perangkat harus diverifikasi ulang dengan snmpwalk sebelum produksi.</p>
<h4>Keterkaitan</h4>
<p>Dipakai untuk pembuatan template kustom di Zabbix pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan faktor pengali/skala vendor sehingga alarm suhu berbunyi pada angka 450 derajat Celsius alih-alih 45,0 derajat.</p>
</details>

<details open><summary><h3>D. Penggunaan CLI Net-SNMP: snmpget, snmpwalk, dan snmptranslate</h3></summary>
<p><em>Verifikasi cepat keterjangkauan dan struktur indeks sebelum masuk ke NMS (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai utilitas baris perintah Linux untuk menguji kredensial SNMP dan mencari OID numerik/simbolik. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>snmpget untuk membaca satu OID spesifik</li>
<li>snmpwalk dan snmpbulkwalk untuk memindai satu cabang MIB</li>
<li>snmptranslate untuk mengubah nama simbolik menjadi OID numerik penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu pemindaian cabang berisi M baris pada jaringan ber-RTT t_rtt dengan snmpwalk kira-kira T = M x t_rtt detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan snmpwalk dengan opsi timeout dan retry terukur saat menguji perangkat baru. 2. Gunakan parameter -On untuk melihat angka OID murni tanpa perlu memuat file MIB. 3. Simpan keluaran walk sebagai referensi dokumentasi template.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada cabang VLAN jarak jauh dengan RTT 40 ms (0,04 detik), melakukan snmpwalk pada tabel 150 entri memakan waktu sekitar 150 x 0,04 = 6,0 detik. Dengan snmpbulkwalk (max-repetitions 30, 5 round-trip), waktu turun menjadi 5 x 0,04 = 0,20 detik (30 kali lebih cepat). Latihan: Bandingkan estimasi waktu snmpwalk vs snmpbulkwalk (batch 25) untuk tabel 200 entri dengan RTT 25 ms.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berfokus pada alat verifikasi SNMP standar Linux.</p>
<h4>Keterkaitan</h4>
<p>Langkah wajib sebelum menambahkan host baru ke Zabbix atau Nagios.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap snmpwalk yang lambat berarti perangkat rusak padahal hanya akibat RTT WAN tinggi tanpa memakai snmpbulkwalk.</p>
</details>

<details open><summary><h3>E. Penanganan Dynamic Index (ifIndex Persistence)</h3></summary>
<p><em>Mencegah grafik interface tertukar setelah perangkat reboot (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan masalah perubahan ifIndex pada router/switch saat reload dan cara menguncinya lewat ifIndex persistence atau discovery berbasis ifName. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan urutan ifIndex ketika kartu interface atau tunnel PPPoE/VPN naik-turun</li>
<li>Pengaktifan fitur ifIndex persistence pada router Cisco/MikroTik</li>
<li>Pendekatan NMS: gunakan ifName/ifDescr sebagai kunci unik penemuan otomatis (LLD)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kesalahan pemetaan grafik setelah reboot adalah (jumlah interface bergeser / total interface terpantau) x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Aktifkan ifindex persist pada perangkat yang mendukung. 2. Gunakan discovery berbasis nama interface (ifName) atau indeks dinamis pada Zabbix. 3. Jangan mematok angka ifIndex statis untuk interface virtual/PPPoE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah router agregasi dengan 400 interface logis, 28 interface virtual berubah nomor indeks setelah reboot karena tanpa persistence. Persentase grafik historis yang salah sasaran adalah (28 / 400) x 100% = 7%. Latihan: Hitung jumlah grafik yang berisiko tertukar pada router berisi 640 interface bila 12,5% di antaranya bersifat dinamis tanpa persistence.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perubahan nama perangkat keras PCI pada Linux udev.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada fitur Low-Level Discovery (LLD) Zabbix pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memantau ratusan antarmuka dinamis menggunakan nomor indeks statis sehingga data grafik antar-pelanggan saling bertukar pasca-reboot.</p>
</details>

<details open><summary><h3>F. Optimasi Beban CPU Perangkat Saat Pemindaian MIB Besar</h3></summary>
<p><em>Pengaturan SNMP view dan pembatasan akses OID berat seperti tabel BGP/ARP (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah lonjakan CPU pada router produksi akibat pemindaian tabel routing BGP atau tabel ARP berukuran raksasa. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel besar seperti ipNetToMediaTable (ARP) dan bgpPeer/route table membebani CPU agent SNMP</li>
<li>Penerapan SNMP view untuk mengecualikan cabang tabel raksasa dari polling berkala</li>
<li>Penyesuaian interval polling lebih jarang untuk inventaris statis (sysDescr, serial number)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan beban query total dengan menaikkan interval polling inventaris dari 1 menit menjadi 1 jam adalah ((60 - 1) / 60) x 100% = 98,33%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pisahkan item cepat (status interface, CPU: 1 menit) dari item lambat (inventaris/versi: 1–24 jam). 2. Kecualikan cabang routing table raksasa dari SNMP view NMS umum. 3. Pantau penggunaan CPU proses SNMPD di perangkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah NMS memolling 10 item inventaris statis (serial, firmware, lokasi) setiap 60 detik pada 100 switch, terjadi 10 x 100 x 60 = 60.000 query/jam. Jika interval dinaikkan menjadi 1 kali per jam, jumlah query turun menjadi 1.000 query/jam — hemat 59.000 query/jam (98,33%). Latihan: Hitung jumlah query yang dihemat per hari untuk 50 router dengan 8 item statis yang intervalnya diubah dari 2 menit menjadi 6 jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur internal daemon snmpd kernel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prinsip perancangan item efisien pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan NMS melakukan polling inventaris dan tabel ARP raksasa setiap 30 detik pada router dengan CPU terbatas.</p>
</details>

</details>

<details open><summary><h2>Bab 5: Konfigurasi Aman SNMPv2c dan SNMPv3 pada Perangkat Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas praktik pengamanan SNMP agent pada perangkat router, switch, dan server Linux yang umum dipakai ISP dan perusahaan Indonesia.</p>

<details open><summary><h3>A. Pengerasan SNMPv2c: ACL, Read-Only, dan String Kuat</h3></summary>
<p><em>Pembatasan akses hanya dari IP server NMS pada jaringan terisolasi (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kontrol akses berlapis agar SNMPv2c hanya dapat dibaca oleh NMS resmi. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selalu gunakan mode read-only (RO) untuk pemantauan NMS</li>
<li>Pasang ACL pembatas IP sumber NMS pada konfigurasi SNMP</li>
<li>Ganti string default dengan string acak panjang &gt;= 16 karakter</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ruang kombinasi brute-force string acak sepanjang L karakter dari alfabet 62 karakter (a-z, A-Z, 0-9) adalah 62^L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hapus seluruh community default public/private. 2. Terapkan ACL yang hanya mengizinkan IP server NMS/Proxy. 3. Simpan konfigurasi community di manajemen rahasia (vault), bukan teks polos repositori.</p>
<h4>Contoh &amp; latihan</h4>
<p>Perbandingan kekuatan brute-force antara string 6 karakter versus 10 karakter (basis 62) adalah 62^4 = 14.776.336 kali lebih sulit ditebak. Pada praktek nyata, kombinasi panjang &gt;= 16 karakter ditambah ACL IP membuat tebakan jarak jauh praktis mustahil. Latihan: Berapa kali lipat ruang kombinasi bertambah bila panjang string ditingkatkan dari 8 menjadi 11 karakter pada alfabet 62 karakter?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas enkripsi jalur SSH tunnel untuk SNMPv2c.</p>
<h4>Keterkaitan</h4>
<p>Menyambung ke penerapan SNMPv3 di subbab 5.B.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh community string read-write (RW) pada router tepi tanpa ACL pembatas IP sumber.</p>
</details>

<details open><summary><h3>B. Konfigurasi SNMPv3 authPriv pada Router dan Switch</h3></summary>
<p><em>Pengaturan grup, view, autentikasi SHA, dan enkripsi AES (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur konfigurasi SNMPv3 yang konsisten antara sisi perangkat dan profil host di NMS. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen wajib SNMPv3: engineID, username, security level, auth protocol/password, priv protocol/password</li>
<li>Kewajiban menjaga keunikan engineID pada setiap perangkat (terutama citra VM kloning)</li>
<li>Penggunaan SHA-256 dan AES-128 sebagai standar minimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang kunci autentikasi SHA-256 adalah 256 bit (32 byte), sedangkan AES-128 memakai kunci 128 bit (16 byte).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan SNMP view yang hanya mengizinkan subtree pemantauan. 2. Buat grup read-only dengan level authPriv. 3. Daftarkan user dengan kata sandi unik berbeda antara auth dan priv.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pengelolaan 120 perangkat dengan 100% migrasi ke SNMPv3 authPriv, jumlah kredensial unik yang dikelola terpisah (auth key + priv key) adalah 120 x 2 = 240 kunci bila memakai kunci per perangkat, atau 2 kunci terpusat yang dirotasi berkala per peran. Latihan: Hitung jumlah pasangan kunci jika 80 perangkat dibagi ke dalam 4 klaster keamanan dengan masing-masing klaster memiliki 1 pasang kunci auth/priv berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Sintaks perintah CLI dapat bervariasi antar-versi IOS, RouterOS, atau Junos.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada konfigurasi host SNMP Zabbix di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengkloning mesin virtual router atau server tanpa mereset SNMP engineID sehingga NMS menolak respons akibat duplikasi engineID.</p>
</details>

<details open><summary><h3>C. Konfigurasi SNMP Agent di Server Linux dan Windows</h3></summary>
<p><em>Pemantauan sumber daya host OS beserta daemon snmpd (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan agen SNMP pada server Linux (Net-SNMP) dan mengintegrasikan metrik disk, CPU load, serta memori. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berkas konfigurasi /etc/snmp/snmpd.conf pada sistem Linux</li>
<li>Pembatasan agentAddress hanya pada interface manajemen internal (bukan 0.0.0.0 publik)</li>
<li>Alternatif agen modern: Zabbix Agent / Agent 2 untuk metrik OS yang lebih kaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika satu server memiliki 4 CPU core dan load average 1 menit bernilai 6,0, maka beban rata-rata per core adalah 6,0 / 4 = 1,50 (overload 50%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pasang paket snmpd dan nonaktifkan akses dari luar VLAN manajemen. 2. Definisikan batas akses view pada cabang host resources MIB. 3. Uji pembacaan metrik memori dan disk dari server NMS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server basis data memiliki 8 core CPU dengan load average 1 menit tercatat 5,2. Rasio utilisasi antrean per core adalah 5,2 / 8 = 0,65 (65% — masih nyaman di bawah ambang 1,0 per core). Jika beban naik ke 10,0, antrean mencapai 1,25 per core (kelebihan beban 25%). Latihan: Hitung rasio beban per core pada server 16 core yang menunjukkan load average 12,8.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas instalasi Windows Server SNMP Feature langkah demi langkah.</p>
<h4>Keterkaitan</h4>
<p>Alternatif dari Zabbix Agent yang dibahas di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan parameter agentAddress di snmpd.conf mengikat seluruh antarmuka publik tanpa firewall lokal.</p>
</details>

<details open><summary><h3>D. Perancangan VLAN Manajemen Khusus (Out-of-Band / In-Band)</h3></summary>
<p><em>Isolasi trafik SNMP, Syslog, dan SSH dari lalu lintas pengguna (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan trafik pemantauan pada segmen manajemen khusus agar tetap responsif saat trafik pengguna penuh. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan Out-of-Band (OOB) fisik terpisah vs In-Band terisolasi VLAN</li>
<li>Penerapan QoS prioritas agar paket polling dan trap tetap lewat saat tautan padat</li>
<li>Kebijakan firewall satu arah dari VLAN manajemen menuju perangkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas bandwidth minimum yang disisihkan untuk VLAN manajemen bagi N perangkat adalah B_mgmt = N x R_per_device.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Alokasikan satu VLAN khusus manajemen dengan subnet privat terpisah. 2. Blokir akses dari VLAN pengguna/tamu menuju IP manajemen perangkat. 3. Pastikan jalur balik dari perangkat ke server NMS terbuka hanya pada port yang diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 500 perangkat jaringan yang dipantau pada rata-rata 4 kbps per perangkat (SNMP + Syslog + NTP), total kebutuhan bandwidth manajemen adalah 500 x 4 = 2.000 kbps = 2 Mbps. Dengan menyisihkan minimal 10 Mbps melalui QoS, margin keamanan kapasitas adalah 5 kali lipat. Latihan: Hitung kebutuhan bandwidth manajemen dan margin terhadap alokasi 20 Mbps untuk 800 perangkat dengan beban rata-rata 5 kbps/perangkat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup instalasi terminal console server fisik OOB.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prinsip keamanan SNMPv3 pada subbab 5.B.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh server monitoring di segmen yang sama dengan jaringan Wi-Fi tamu tanpa isolasi firewall.</p>
</details>

<details open><summary><h3>E. Audit Kepatuhan dan Rotasi Kredensial SNMP Berkala</h3></summary>
<p><em>Mendeteksi penggunaan community lemah dan jadwal penggantian kunci (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prosedur audit rutin untuk memastikan tidak ada perangkat produksi yang tertinggal memakai SNMPv1/default. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inventarisasi versi SNMP aktif pada seluruh node jaringan</li>
<li>Jadwal rotasi kunci SNMPv3 (mis. tiap 6 atau 12 bulan)</li>
<li>Automasi pemindaian kepatuhan dari server NMS saja</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persentase kepatuhan keamanan SNMP dihitung K_SNMP = (N_v3_authPriv / N_total) x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ekspor daftar seluruh host aktif dan versi SNMP dari basis data NMS. 2. Tandai host yang masih memakai v1 atau v2c. 3. Jadwalkan migrasi bertahap dan uji konektivitas setelah setiap rotasi kunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 160 perangkat aktif pada sebuah ISP regional, 128 sudah memakai SNMPv3 authPriv, 24 masih SNMPv2c ber-ACL, dan 8 perangkat lawas memakai SNMPv1. Tingkat kepatuhan SNMPv3 adalah (128 / 160) x 100% = 80%, sedangkan 5% (8 perangkat) berisiko tinggi dan harus diprioritaskan penggantiannya. Latihan: Berapa perangkat lagi yang harus dimigrasikan agar kepatuhan SNMPv3 mencapai minimal 95%?</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas integrasi alat SIEM audit kepatuhan ISO 27001.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola pemantauan jangka panjang pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti kata sandi SNMPv3 di perangkat terlebih dahulu tanpa menyinkronkan profil di NMS sehingga memicu alarm unreachable massal.</p>
</details>

</details>

<details open><summary><h2>Bab 6: Pemantauan Bandwidth, Flow Analysis, dan Baseline Trafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara melengkapi data SNMP dengan pemahaman pola trafik harian (baseline), NetFlow/sFlow, dan perencanaan kapasitas tautan.</p>

<details open><summary><h3>A. Membangun Baseline Trafik Harian dan Mingguan</h3></summary>
<p><em>Membedakan lonjakan wajar jam sibuk dari anomali sejati (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan rentang normal trafik harian menggunakan rata-rata bergerak dan simpangan baku historis. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola diurnal: puncak trafik kerja kantor (09.00–17.00) vs puncak ISP rumahan (19.00–23.00)</li>
<li>Penggunaan baseline mingguan untuk membedakan hari kerja vs akhir pekan</li>
<li>Deteksi penurunan trafik mendadak (trafik nol) yang sering menandakan gangguan terselubung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas atas normal sederhana dapat dimodelkan sebagai U_normal = mu + 2 x sigma (mencakup ~95% variasi wajar pada distribusi normal).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kumpulkan data trafik minimal 2–4 minggu sebelum menetapkan ambang anomali tetap. 2. Kelompokkan baseline berdasarkan jam dan hari. 3. Pasang alert baik untuk lonjakan ekstrem maupun penurunan ekstrem di bawah batas bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pukul 20.00 setiap malam, trafik agregat sebuah ISP rumahan memiliki rata-rata mu = 4,2 Gbps dengan simpangan baku sigma = 0,35 Gbps. Ambang atas wajar dua simpangan baku adalah 4,2 + (2 x 0,35) = 4,90 Gbps, dan ambang bawah wajar adalah 4,2 - 0,70 = 3,50 Gbps. Trafik 2,0 Gbps pada jam 20.00 wajib memicu peringatan. Latihan: Hitung rentang wajar (mu +/- 2 sigma) bila rata-rata jam sibuk adalah 680 Mbps dengan simpangan baku 45 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model pembelajaran mesin prediksi deret waktu LSTM.</p>
<h4>Keterkaitan</h4>
<p>Digunakan dalam perancangan trigger anomali Zabbix pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ambang peringatan statis yang sama sepanjang 24 jam sehingga alarm sering berbunyi pada jam puncak rutin atau diam saat gangguan terjadi tengah malam.</p>
</details>

<details open><summary><h3>B. Konsep NetFlow, IPFIX, dan sFlow sebagai Pelengkap SNMP</h3></summary>
<p><em>Menjawab siapa, ke mana, dan aplikasi apa yang memenuhi tautan (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan informasi volume agregat SNMP dengan rincian aliran per-IP dan per-port dari NetFlow atau sFlow. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>SNMP hanya memberi tahu total byte per interface tanpa rincian sumber/tujuan</li>
<li>NetFlow/IPFIX mengekspor rekaman aliran (5-tuple IP, port, protokol, byte)</li>
<li>sFlow menggunakan sampling statistik paket sehingga ringan pada port 10G/100G</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan laju sampling sFlow 1 dari N paket (1:N), estimasi jumlah byte sebenarnya adalah B_est = B_sampel x N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan SNMP untuk grafik kapasitas dan ketersediaan jangka panjang. 2. Aktifkan NetFlow atau sFlow pada interface uplink utama untuk investigasi top talker. 3. Tentukan rasio sampling yang menjaga keseimbangan akurasi dan beban CPU.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah switch core 40 Gbps mengaktifkan sFlow dengan rasio sampling 1:1.000. Jika kolektor menerima sampel tercatat sebesar 3,2 MB selama 10 detik, estimasi trafik sebenarnya adalah 3,2 x 1.000 = 3.200 MB dalam 10 detik, atau (320 x 8) = 2.560 Mbps (2,56 Gbps). Latihan: Hitung estimasi laju trafik dalam Gbps bila sampel 1:2.000 mencatat 1,8 MB dalam 5 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi dan tuning kolektor aliran terpisah seperti Elastiflow atau ntopng.</p>
<h4>Keterkaitan</h4>
<p>Menjadi konteks tambahan bagi tim NOC ISP pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan NetFlow tanpa sampling (1:1) pada tautan backbone kecepatan tinggi sehingga membebani CPU router utama.</p>
</details>

<details open><summary><h3>C. Pemantauan Redaman Optik SFP (DDM/DOM)</h3></summary>
<p><em>Deteksi dini penurunan kualitas fiber sebelum link benar-benar putus (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan ambang batas peringatan daya terima optik (Rx power) dan suhu transceiver SFP/SFP+. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter DDM/DOM: Tx Power (dBm), Rx Power (dBm), suhu modul, tegangan bias laser</li>
<li>Penurunan daya optik bertahap sebagai indikator konektor kotor atau tekukan kabel fiber</li>
<li>Peringatan berjenjang: Warning sebelum menyentuh batas Receiver Sensitivity</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Margin optik link M_opt = Rx_aktual - Rx_min_sensitivity (dalam satuan dB).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Catat nilai Rx Power awal saat instalasi baru sebagai baseline. 2. Pasang peringatan Warning jika turun 3 dB dari baseline dan Critical jika mendekati batas sensitivitas SFP. 3. Lakukan pemeriksaan fisik bila penurunan berlangsung drastis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tautan fiber SFP+ LR memiliki sensitivitas minimum -14,4 dBm. Saat baru dipasang, Rx Power terbaca -6,4 dBm (margin 8,0 dB). Enam bulan kemudian turun ke -12,9 dBm (margin tinggal 1,5 dB — turun 6,5 dB akibat redaman bertambah). Tim NOC harus menjadwalkan pembersihan sebelum tautan putus total. Latihan: Hitung margin optik saat ini dan besarnya penurunan bila baseline -8,2 dBm, nilai kini -15,0 dBm, dan sensitivitas minimum -18,0 dBm.</p>
<h4>Batas Cakupan</h4>
<p>Nilai ambang batas pasti harus mengacu pada datasheet masing-masing transceiver SFP.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembacaan OID sensor vendor pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau status link up/down tanpa memantau tren redaman optik sehingga gangguan fiber selalu datang tiba-tiba.</p>
</details>

<details open><summary><h3>D. Perhitungan Rasio Pertumbuhan dan Proyeksi Kapasitas Link</h3></summary>
<p><em>Memperkirakan kapan tautan uplink menyentuh ambang upgrade 80% (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memproyeksikan sisa bulan sebelum kapasitas tautan jenuh berdasarkan laju pertumbuhan trafik bulanan. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan tren bulanan dari persentil ke-95 puncak jam sibuk</li>
<li>Ambang pemicu upgrade umumnya 75–80% kapasitas nominal untuk menyisakan cadangan lonjakan</li>
<li>Pertimbangan lead time pengadaan sirkuit fiber baru (1–3 bulan)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu hingga kapasitas ambang K_target tercapai dengan laju pertumbuhan majemuk bulanan g adalah n = ln(K_target / K_0) / ln(1 + g) bulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil kapasitas puncak wajar saat ini K_0. 2. Tetapkan target batas aman K_target = 0,80 x Kapasitas_total. 3. Hitung sisa bulan n dan mulai proses pengadaan sebelum n &lt;= lead time.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah uplink 10 Gbps memiliki batas aman 80% = 8,0 Gbps. Trafik puncak saat ini K_0 = 5,0 Gbps dengan pertumbuhan g = 8% per bulan (0,08). Sisa waktu sebelum menyentuh 8,0 Gbps adalah ln(8,0 / 5,0) / ln(1,08) = 0,4700 / 0,0770 = 6,11 bulan. Latihan: Hitung sisa bulan hingga menyentuh ambang 80% dari tautan 1 Gbps bila trafik saat ini 450 Mbps tumbuh 10% per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Asumsi pertumbuhan eksponensial konstan; perhatikan kejadian musiman seperti Ramadan atau libur panjang.</p>
<h4>Keterkaitan</h4>
<p>Digunakan dalam penyusunan laporan kapasitas manajemen di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Baru mengajukan penambahan kapasitas tautan setelah utilisasi menyentuh 98% sehingga terjadi kongesti selama masa tunggu pemasangan ISP.</p>
</details>

<details open><summary><h3>E. Retensi Data Deret Waktu: History Mentah vs Trends</h3></summary>
<p><em>Perencanaan kapasitas penyimpanan disk untuk histori grafik tahunan (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan ruang disk database pemantauan dengan memisahkan penyimpanan raw history dan agregasi trends per jam. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>History menyimpan setiap nilai mentah (mis. 7–30 hari) untuk analisis detail</li>
<li>Trends merangkum nilai min/avg/max/count per jam (mis. 365 hari) dengan ruang jauh lebih kecil</li>
<li>Trade-off antara resolusi grafik jangka panjang dan ukuran disk SSD/NVMe</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi kebutuhan disk harian raw history adalah S_hist = NVPS x 86.400 x B_baris byte/hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung NVPS server pemantauan. 2. Tetapkan retensi history pendek (7–30 hari) dan retensi trends panjang (1–2 tahun). 3. Tambahkan overhead indeks basis data sebesar 20–30%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server Zabbix melayani 500 NVPS dengan rata-rata ukuran baris 90 byte (termasuk indeks). Kebutuhan ruang raw history per hari adalah 500 x 86.400 x 90 = 3.888.000.000 byte (3,89 GB/hari). Untuk retensi 14 hari dibutuhkan 14 x 3,89 = 54,43 GB. Latihan: Hitung kebutuhan ruang disk untuk retensi raw history 30 hari pada sistem berbeban 300 NVPS dengan ukuran 85 byte/baris.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup tuning kompresi spesifik TimescaleDB chunk.</p>
<h4>Keterkaitan</h4>
<p>Langsung digunakan pada perencanaan instalasi Zabbix di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh metrik raw history berinterval 15 detik selama 2 tahun penuh sehingga disk penuh dan basis data macet.</p>
</details>

</details>

<details open><summary><h2>Bab 7: Konsep Syslog, ICMP Ping, dan Monitoring Ketersediaan Layanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode pemantauan non-SNMP yang penting di NOC: deteksi ICMP (fping), pemantauan port TCP/HTTP, dan korelasi pesan log Syslog.</p>

<details open><summary><h3>A. Pemantauan Ketersediaan dengan ICMP Echo (fping)</h3></summary>
<p><em>Pengukuran RTT, packet loss, dan jitter secara paralel (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi pemeriksaan ICMP paralel yang cepat serta menetapkan ambang packet loss yang tepat. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan fping paralel dibanding perintah ping berurutan</li>
<li>Tiga metrik ICMP utama: status up/down, packet loss (%), dan response time (ms)</li>
<li>Pencegahan false alarm dengan mengirim minimal 3–5 paket per siklus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kehilangan paket L = (P_hilang / P_kirim) x 100%; jitter sederhana dapat didekati dari selisih rata-rata RTT berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan fping dengan jumlah paket 4–5 per pemeriksaan. 2. Setel ambang peringatan (mis. loss &gt; 20%) dan kritis (loss = 100%). 3. Pastikan perangkat tidak menerapkan rate-limit ICMP yang terlalu ketat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Zabbix mengirim 5 paket ICMP ke 200 host cabang setiap 60 detik, total trafik adalah 1.000 paket/menit (~17 pps). Jika satu cabang mengalami 2 paket hilang, nilai packet loss tercatat (2 / 5) x 100% = 40%, cukup untuk memicu status degradasi tautan. Latihan: Hitung persentase packet loss apabila 3 dari 8 paket uji tidak mendapat balasan.</p>
<h4>Batas Cakupan</h4>
<p>Beberapa firewall ISP menurunkan prioritas ICMP sehingga RTT ping dapat sedikit lebih tinggi dari trafik nyata.</p>
<h4>Keterkaitan</h4>
<p>Kombinasi utama bersama SNMP pada template perangkat di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan hanya 1 paket ICMP per siklus sehingga satu paket drop acak langsung memicu peringatan host down palsu.</p>
</details>

<details open><summary><h3>B. Pemantauan Port Layanan TCP dan HTTP/HTTPS (Web Scenarios)</h3></summary>
<p><em>Memastikan layanan hidup dari sudut pandang pengguna, bukan sekadar ping (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pengecekan sintetis untuk port layanan (DNS, SSH, HTTPS) dan kode status respons web. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Host bisa membalas ping walau layanan web/DNS di dalamnya sudah macet</li>
<li>Pengecekan port TCP (net.tcp.service) untuk validasi soket terbuka</li>
<li>Web scenario menguji HTTP 200 OK, keberadaan teks kunci, serta masa berlaku sertifikat TLS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks keberhasilan uji sintetis per jam U_syn = (N_sukses / N_uji) x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Buat skenario HTTP berurutan (status 200, batas waktu respons &lt; 2 detik). 2. Tambahkan pemantauan masa berlaku sertifikat SSL/TLS (mis. peringatan 30 dan 14 hari sebelum kedaluwarsa). 3. Ukur waktu respons TTFB (Time to First Byte).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah portal pelanggan diuji setiap 2 menit (30 kali/jam, 720 kali/hari). Dalam sehari tercatat 714 respons 200 OK dan 6 kali timeout/502. Ketersediaan layanan sintetis harian adalah (714 / 720) x 100% = 99,17%. Latihan: Hitung ketersediaan harian layanan web jika diuji tiap 1 menit (1.440 kali/hari) dan mengalami 18 kali kegagalan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup pengujian UI berbasis browser headless skala penuh (Playwright/Selenium).</p>
<h4>Keterkaitan</h4>
<p>Diaplikasikan pada fitur Web Scenarios di Zabbix Bab 10 dan plugin HTTP di Nagios Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau ping IP server web sehingga tidak sadar saat layanan Nginx mati berjam-jam.</p>
</details>

<details open><summary><h3>C. Pemantauan Log Terpusat Menggunakan Syslog (UDP/TCP 514)</h3></summary>
<p><em>Menangkap kejadian perubahan konfigurasi, link flap, dan percobaan login (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan aliran pesan log perangkat ke dalam sistem pemantauan dan menyaring tingkat keparahan. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tingkat severity Syslog dari 0 (Emergency) hingga 7 (Debugging)</li>
<li>Perbedaan Syslog UDP 514 (ringan, tanpa ACK) dan TCP/TLS (lebih andal dan terenkripsi)</li>
<li>Pemicuan alert berbasis pola kata kunci seperti LINK_UPDOWN atau authentication failure</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume penyimpanan harian Syslog untuk armada M perangkat adalah V = M x R_msg x S_avg x 86.400 byte/hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Atur level logging perangkat di tingkat Notice (5) atau Warning (4) agar tidak membanjiri disk. 2. Terapkan rotasi dan kompresi log harian (gzip). 3. Filter pesan berulang agar hanya anomali relevan yang memicu notifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah enterprise memiliki 80 perangkat jaringan yang mengirim rata-rata 0,5 pesan Syslog/detik per perangkat dengan ukuran 220 byte/pesan. Volume harian mentah adalah 80 x 0,5 x 220 x 86.400 = 760.320.000 byte (760,32 MB/hari). Dengan rasio kompresi gzip 4:1, arsip harian hanya 190,08 MB. Latihan: Hitung volume harian mentah dan terkompresi (rasio 5:1) untuk 120 perangkat yang mengirim 1 pesan/detik berukuran 180 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur klaster Elasticsearch/Loki berskala petabyte.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi data SNMP trap pada Bab 3 dan analitik NOC Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan level debugging permanen di seluruh router sehingga ruang disk server log habis dalam hitungan jam.</p>
</details>

<details open><summary><h3>D. Korelasi Event: Menghindari Badai Alarm (Alert Storm)</h3></summary>
<p><em>Menentukan akar penyebab ketika satu router induk padam (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan dependensi host/trigger agar saat satu gateway utama down, ratusan switch di belakangnya tidak ikut membunyikan alarm. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dampak alert storm: operator NOC mengabaikan peringatan nyata karena kepenuhan pesan</li>
<li>Konsep relasi parent-child (dependensi topologi)</li>
<li>Penekanan (suppression) notifikasi untuk node hilir saat node hulu down</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio peredaman alarm adalah ((A_mentah - A_akar) / A_mentah) x 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Petakan topologi induk-anak (core -&gt; distribusi -&gt; akses). 2. Pasang dependensi trigger/host pada NMS. 3. Pastikan hanya alarm akar penyebab yang dikirim ke ponsel/Telegram operator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat satu router distribusi kampus padam, 45 switch akses dan 120 Access Point di belakangnya ikut terputus (total 166 perangkat down). Tanpa dependensi, NOC menerima 166 notifikasi sekaligus; dengan dependensi parent-child, hanya 1 notifikasi akar penyebab yang dikirim — peredaman kebisingan sebesar (165 / 166) x 100% = 99,40%. Latihan: Hitung rasio peredaman apabila 1 switch core menaungi 80 perangkat hilir.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas korelasi akar penyebab berbasis AI/GNN.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada Trigger Dependencies Zabbix (Bab 14) dan Host Parents Nagios (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan semua host berdiri datar tanpa relasi dependensi sehingga saat satu kabel uplink putus, ponsel tim NOC berbunyi ratusan kali.</p>
</details>

<details open><summary><h3>E. Pemantauan Masa Berlaku Sertifikat TLS dan Layanan DNS</h3></summary>
<p><em>Pencegahan gangguan senyap akibat sertifikat kedaluwarsa atau gagal resolusi (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memantau sisa hari berlaku sertifikat HTTPS serta latensi respons DNS internal dan eksternal. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan masa berlaku sertifikat X.509 dengan peringatan dini (30, 14, 7 hari)</li>
<li>Uji resolusi kueri DNS (A/AAAA record) beserta waktu respons milidetik</li>
<li>Pengecekan sinkronisasi waktu NTP antar-perangkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Margin hari tersisa sertifikat H_sisa = (T_expired - T_sekarang) / 86.400 hari.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftarkan seluruh domain produksi dan portal internal ke item cek sertifikat TLS. 2. Uji kueri DNS langsung ke resolver lokal maupun eksternal untuk mendeteksi masalah resolusi. 3. Pasang eskalasi prioritas meningkat saat H_sisa &lt;= 14 hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sertifikat TLS berlaku 90 hari (Let&#x27;s Encrypt) dengan peringatan Warning di 30 hari sisa dan Critical di 14 hari sisa. Jika otomasi pembaruan gagal pada hari ke-60, tim masih memiliki jeda aman 30 hari penuh (sepertiga masa berlaku) sebelum situs memunculkan peringatan keamanan di peramban pengguna. Latihan: Tentukan tanggal peringatan Warning (30 hari) jika sertifikat akan kedaluwarsa pada 15 Juni 2027.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur penerbitan sertifikat ACME DNS-01.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Web Scenarios pada subbab 7.B.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa sertifikat HTTPS domain utama dan melupakan subdomain API atau panel manajemen internal.</p>
</details>

</details>

<details open><summary><h2>Bab 8: Arsitektur, Instalasi, dan Ukuran Kapasitas Zabbix</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian khusus Zabbix: arsitektur server/database/frontend/agent, kebutuhan perangkat keras, serta parameter tuning utama zabbix_server.conf.</p>

<details open><summary><h3>A. Arsitektur Komponen Zabbix: Server, Database, Frontend, dan Agent</h3></summary>
<p><em>Aliran pengumpulan data dari perangkat hingga tampilan dasbor (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan fungsi tiap komponen utama Zabbix dan port komunikasi standar di antara semuanya. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Zabbix Server: inti pemrosesan polling, evaluasi trigger, dan pengiriman alert (TCP 10051)</li>
<li>Database Backend: MySQL/MariaDB atau PostgreSQL (opsional TimescaleDB)</li>
<li>Frontend PHP/Nginx (HTTP/HTTPS) dan Zabbix Agent/Agent 2 (TCP 10050)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Total port inti yang perlu dipahami meliputi TCP 10050 (passive agent), TCP 10051 (active agent/proxy/trapper), UDP 161/162 (SNMP), dan TCP 443 (frontend).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pisahkan beban basis data ke server terdedikasi untuk skala menengah-besar (&gt; 1.000 NVPS). 2. Gunakan Zabbix Agent 2 (berbasis Go) untuk host baru karena mendukung plugin modern dan koneksi konkuren lebih baik. 3. Aktifkan enkripsi TLS/PSK pada komunikasi antar-komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada instalasi pemantauan 2.000 host dengan rata-rata 40 item/host (80.000 item) pada interval rata-rata 60 detik, Zabbix Server mengolah 80.000 / 60 = 1.333 NVPS. Untuk beban di atas 1.000 NVPS, memisahkan server database ke SSD NVMe terdedikasi menjaga latensi tulis tetap di bawah 10 ms. Latihan: Hitung estimasi NVPS untuk 1.500 host dengan rata-rata 50 item/host dan interval rata-rata 75 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas instalasi Kubernetes Helm chart Zabbix.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar operasional item, template, dan proxy pada Bab 9 hingga Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan Zabbix Server dan database pada disk HDD lambat untuk beban di atas 500 NVPS sehingga antrean history write menumpuk.</p>
</details>

<details open><summary><h3>B. Perhitungan Sizing Server: CPU, RAM, dan IOPS Disk</h3></summary>
<p><em>Estimasi kebutuhan perangkat keras berdasarkan target NVPS (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung alokasi cache memori (ValueCache, HistoryCache, ConfigurationCache) dan kapasitas CPU/RAM Zabbix. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor penentu utama sizing: NVPS, jumlah trigger aktif, dan durasi retensi</li>
<li>Pemisahan alokasi RAM antara sistem operasi, database buffer pool, dan Zabbix caches</li>
<li>Kebutuhan IOPS penyimpanan untuk operasi INSERT terus-menerus dan pembersihan housekeeper</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perkiraan kasar alokasi RAM database (InnoDB buffer pool atau shared_buffers) adalah 40–60% dari total RAM pada server basis data terdedikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung proyeksi NVPS beserta margin pertumbuhan 50%. 2. Alokasikan memori cukup untuk ConfigurationCache dan ValueCache agar tidak sering membaca disk. 3. Gunakan SSD/NVMe untuk partisi data SQL.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server tunggal untuk skala menengah memiliki RAM 32 GB. Pembagian sehat: 16 GB (50%) untuk InnoDB Buffer Pool database, 6 GB (18,75%) untuk cache proses Zabbix Server, 4 GB (12,5%) untuk web frontend/PHP, dan 6 GB (18,75%) cadangan OS serta page cache. Latihan: Susun alokasi RAM untuk server Zabbix berkapasitas 64 GB dengan porsi database 55% dan Zabbix cache 20%.</p>
<h4>Batas Cakupan</h4>
<p>Rekomendasi awal harus selalu divalidasi kembali memakai grafik internal Zabbix Server Health.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tuning parameter konfigurasi pada subbab 8.C.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan ukuran InnoDB buffer pool pada nilai default 128 MB di server ber-RAM 32 GB.</p>
</details>

<details open><summary><h3>C. Tuning Parameter Utama zabbix_server.conf</h3></summary>
<p><em>Menyesuaikan jumlah poller, cache size, dan timeout secara tepat (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan jumlah StartPollers, StartTrappers, StartPingers, serta ukuran CacheSize tanpa memboroskan RAM. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>StartPollers untuk polling pasif SNMP/Agent; StartPollersUnreachable khusus host sedang down</li>
<li>StartPingers untuk proses fping paralel dan StartTrappers untuk active check/proxy</li>
<li>Pemantauan kesehatan internal: Zabbix busy poller processes &lt; 75%</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Utilisasi poller sehat dijaga pada rentang 20–75%; bila rata-rata &gt; 80% secara konsisten, tambahkan jumlah worker sesuai tipe prosesnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa grafik internal Zabbix data gathering process busy. 2. Naikkan jumlah poller secara bertahap (mis. dari 5 ke 15), bukan langsung 200. 3. Pastikan StartPollersUnreachable memadai agar host mati tidak memblokir antrean host sehat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 20 poller mencatat utilisasi rata-rata 92% untuk 800 NVPS, target agar utilisasi turun ke sekitar 55% membutuhkan jumlah poller kira-kira 20 x (92 / 55) = 33,45 -&gt; dibulatkan ke 34–35 poller. Latihan: Hitung estimasi jumlah StartPingers yang dibutuhkan bila 10 pinger saat ini sibuk 85% dan target utilisasi adalah 50%.</p>
<h4>Batas Cakupan</h4>
<p>Menambah poller terlalu banyak justru dapat meningkatkan context-switching CPU dan koneksi database.</p>
<h4>Keterkaitan</h4>
<p>Diperiksa kembali secara rutin melalui dashboard kesehatan sistem pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan nilai StartPollers secara drastis ketika akar masalahnya sebenarnya adalah timeout basis data yang lambat.</p>
</details>

<details open><summary><h3>D. Housekeeper vs Database Partitioning</h3></summary>
<p><em>Mengatasi lonjakan beban I/O saat pembersihan data lama (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan penghapusan baris berkala oleh Zabbix Housekeeper dengan mekanisme partitioning tabel harian/bulanan. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Housekeeper menjalankan perintah SQL DELETE baris demi baris yang memicu fragmentasi dan I/O tinggi</li>
<li>Partitioning (atau TimescaleDB hypertables) menghapus data lama dengan perintah DROP PARTITION yang instan</li>
<li>Penonaktifan internal housekeeper untuk tabel history/trends bila partitioning aktif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menghapus 10 juta baris lama via DELETE bisa memakan puluhan menit I/O berat, sedangkan DROP PARTITION selesai dalam hitungan milidetik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk instalasi kecil (&lt; 200 NVPS), housekeeper standar sudah memadai. 2. Untuk skala menengah-besar (&gt; 500 NVPS), aktifkan TimescaleDB atau partitioning tabel MySQL/PostgreSQL. 3. Pantau grafik busy housekeeper processes.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem berbeban 1.000 NVPS (86,4 juta baris history/hari), proses DELETE housekeeper per jam harus menghapus sekitar 3,6 juta baris setiap jam dan mengunci sumber daya disk. Dengan partitioning harian, 1 partisi berisi 86,4 juta baris cukup di-drop sekali sehari dalam waktu kurang dari 1 detik. Latihan: Hitung jumlah baris history yang harus dibersihkan setiap jam pada beban 450 NVPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip SQL instalasi partisi manual secara baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perencanaan retensi disk Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan internal housekeeper bersamaan di atas TimescaleDB untuk tabel history yang sudah diatur kompresi/retensi otomatis.</p>
</details>

<details open><summary><h3>E. Enkripsi Komunikasi Server-Proxy-Agent (TLS PSK / Sertifikat)</h3></summary>
<p><em>Pengamanan jalur data pemantauan melintasi jaringan publik (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih antara enkripsi Pre-Shared Key (PSK) yang sederhana dan sertifikat X.509 untuk komunikasi antar-komponen Zabbix. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode unencrypted hanya layak di dalam VLAN manajemen tertutup</li>
<li>TLS PSK (Pre-Shared Key) mudah diterapkan untuk koneksi proxy cabang maupun agent</li>
<li>TLS Certificate cocok untuk organisasi dengan infrastruktur PKI internal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang PSK hex disarankan minimal 32 byte (64 karakter heksadesimal / 256 bit entropi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Buat kunci PSK acak unik untuk tiap proxy atau kelompok agent. 2. Terapkan parameter TLSConnect dan TLSAccept pada konfigurasi host maupun proxy. 3. Tolak koneksi plaintext (unencrypted) setelah migrasi selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah perusahaan dengan 15 kantor cabang menghubungkan Zabbix Proxy lewat internet menggunakan TLS PSK 256-bit. Total kunci identitas unik yang perlu dikelola adalah 15 pasangan (PSKIdentity + PSK). Jika seluruhnya dirotasi per 6 bulan, terdapat 30 pembaruan kunci per tahun. Latihan: Hitung jumlah kunci PSK yang perlu dikelola untuk 24 cabang apabila tiap cabang memiliki 2 proxy redundan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan CA PKI enterprise secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keamanan SNMPv3 (Bab 5) pada sisi komunikasi agen Zabbix.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu string PSK lemah dan sama persis di seluruh proxy cabang maupun ratusan server.</p>
</details>

</details>

<details open><summary><h2>Bab 9: Host, Item, Key, Preprocessing, dan Zabbix Agent</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep inti pengumpulan data pada Zabbix: pengorganisasian Host Group, penulisan Item Key, pipeline Preprocessing, serta tipe nilai metrik.</p>

<details open><summary><h3>A. Pengorganisasian Host, Host Group, dan Interface</h3></summary>
<p><em>Struktur penamaan konsisten untuk pengelolaan ratusan perangkat (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun taksonomi Host Group dan konvensi nama host agar pencarian serta izin hak akses tim NOC tetap rapi. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu host dapat masuk ke beberapa Host Group (berdasarkan lokasi, peran, dan vendor)</li>
<li>Penggunaan Host Inventory (manual atau otomatis dari item SNMP/Agent)</li>
<li>Konvensi penamaan berbasis kode lokasi-peran-nomor (mis. JKT-CORE-SW01)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata jumlah perangkat per grup G_avg = N_host / N_grup membantu mengevaluasi keterkelolaan struktur grup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Buat dimensi grup terpisah: Wilayah/Cabang, Jenis Perangkat, dan Tingkat Kekritisan (Tier). 2. Gunakan Visible Name deskriptif bagi operator NOC. 3. Simpan kode unik standar pada field Host Name untuk konsistensi API.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah ISP mengelola 480 perangkat di 12 kota (rata-rata 40 perangkat/kota). Dengan memecah Host Group menjadi 12 grup lokasi + 4 grup peran (Core, Distribusi, Akses, Server) = 16 grup, operator dapat memfilter gangguan per kota maupun per peran dalam 1 klik. Latihan: Rancang struktur jumlah grup minimal untuk 300 perangkat di 6 cabang dengan 3 jenis perangkat utama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas otomatisasi pendaftaran host via Zabbix API.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat pengelolaan template dan hak akses pengguna pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan seluruh 500 perangkat berbeda fungsi ke dalam satu grup tunggal sehingga izin akses dan penyaringan dashboard menjadi kacau.</p>
</details>

<details open><summary><h3>B. Item Key, Tipe Data (Numeric, Character, Text), dan Interval</h3></summary>
<p><em>Pemilihan tipe penyimpanan dan penjadwalan fleksibel jam kerja (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih tipe informasi item yang akurat dan mengoptimalkan jadwal polling menggunakan custom flexible intervals. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tipe informasi: Numeric (unsigned integer), Numeric (float), Character, Log, Text</li>
<li>Update interval fleksibel: rapat saat jam sibuk, longgar di luar jam kerja</li>
<li>Peran item Master dan Dependent untuk mengambil banyak metrik dari satu query</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan nilai yang disimpan saat menggabungkan 1 master item (mis. JSON) untuk mengekstrak 10 dependent item mengurangi jumlah panggilan jaringan sebesar ((10 - 1) / 10) x 100% = 90%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih Numeric (unsigned) untuk counter/byte dan Numeric (float) untuk persentase/suhu/latensi. 2. Gunakan custom interval untuk pengujian non-kritis di malam hari. 3. Terapkan item dependent bila sumber data mengembalikan struktur JSON/teks besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah API firewall mengembalikan 1 respons JSON berisi 25 metrik sekaligus setiap 60 detik: tanpa master-dependent, diperlukan 25 panggilan HTTP/menit; dengan 1 master item + 24 dependent item, cukup 1 panggilan HTTP/menit — menghemat 96% koneksi jaringan. Latihan: Hitung penghematan panggilan jaringan per jam jika 1 master item menggantikan 16 item terpisah dengan interval 30 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuatan item bertipe Script JavaScript kompleks.</p>
<h4>Keterkaitan</h4>
<p>Dipakai langsung dalam perancangan template SNMP dan Agent pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan nilai desimal suhu atau persentase CPU dalam tipe Numeric (unsigned) sehingga proses pengumpulan data gagal karena ketidakcocokan tipe.</p>
</details>

<details open><summary><h3>C. Pipeline Preprocessing: Change per Second, Multiplier, dan JSONPath</h3></summary>
<p><em>Transformasi data mentah perangkat menjadi metrik siap grafik (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun tahapan preprocessing Zabbix untuk menghitung kecepatan bps, penskalaan satuan, dan ekstraksi JSONPath. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah Change per second mengubah counter kumulatif SNMP menjadi laju per detik</li>
<li>Custom multiplier (mis. x8 untuk byte ke bit, x0,1 untuk suhu berskala)</li>
<li>Discard unchanged with heartbeat untuk memangkas duplikasi data identik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi langkah preprocessing Change per second diikuti Custom multiplier 8 menghasilkan nilai akhir V = ((C_2 - C_1) / (t_2 - t_1)) x 8 bps.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji selalu langkah preprocessing menggunakan tombol Test di antarmuka Zabbix sebelum menyimpan. 2. Letakkan Discard unchanged di akhir pipeline agar hanya nilai yang berubah (atau heartbeat) yang ditulis ke database. 3. Gunakan nilai heartbeat (mis. 1 jam) agar grafik tetap tampak hidup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Item status port ifOperStatus jarang berubah (hanya berubah 2 kali dalam sehari dari 1.440 sampel 1 menit). Dengan Discard unchanged with heartbeat 1h, jumlah baris yang ditulis turun dari 1.440 menjadi sekitar 24 + 2 = 26 baris/hari — menghemat ruang disk sebesar (1.414 / 1.440) x 100% = 98,19%. Latihan: Hitung persentase penghematan baris database per hari untuk item yang tidak berubah dengan interval 30 detik dan heartbeat 1 jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup penulisan kode regex panjang untuk pembersihan log tak terstruktur.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori konversi counter Bab 2 ke praktik nyata Zabbix.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan langkah Discard unchanged sebelum langkah JSONPath/ekstraksi saat payload JSON memiliki stempel waktu yang selalu berubah.</p>
</details>

<details open><summary><h3>D. Zabbix Agent (Passive vs Active) dan Zabbix Agent 2</h3></summary>
<p><em>Memilih arah inisiasi koneksi sesuai kebijakan firewall server (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan alur koneksi Passive Check versus Active Check serta kelebihan arsitektur baru Zabbix Agent 2. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Passive check: Zabbix Server menghubungi TCP 10050 di agen</li>
<li>Active check: agen menghubungi TCP 10051 di server (cocok di belakang NAT/firewall ketat)</li>
<li>Zabbix Agent 2 mendukung plugin bawaan (Docker, PostgreSQL, Redis, Nginx) dan penjadwalan konkuren</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk N server di belakang NAT cabang, penggunaan Active Check mengurangi jumlah port firewall masuk yang harus dibuka dari N menjadi 0 port inbound.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan parameter Hostname pada konfigurasi agen sama persis (case-sensitive) dengan nama Host di antarmuka Zabbix. 2. Gunakan Active Check untuk server di cloud/cabang di balik NAT. 3. Gunakan Passive Check bila latensi polling instan dari server diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah perusahaan memiliki 35 server cabang di balik router NAT. Dengan Passive Check diperlukan 35 aturan port forwarding TCP 10050 yang berbeda dan berisiko keamanan; dengan Active Check seluruh 35 agen cukup menghubungi satu alamat publik Zabbix Server port TCP 10051 (0 port forwarding di cabang). Latihan: Sebutkan parameter wajib di file zabbix_agent2.conf agar agen dapat mengirim data ke Zabbix Server/Proxy.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengembangan plugin Go kustom untuk Agent 2.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi pemantauan server Linux/Windows pendamping perangkat SNMP.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan nama Host di web Zabbix berbeda huruf besar-kecil dari parameter Hostname di agen sehingga seluruh Active Check gagal.</p>
</details>

<details open><summary><h3>E. UserParameter dan Pemantauan Skrip Kustom</h3></summary>
<p><em>Menarik metrik aplikasi khusus yang tidak ada di kunci bawaan (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menambahkan kunci kustom aman melalui UserParameter pada agen untuk memantau layanan internal. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Format definisi: UserParameter=key[*],command</li>
<li>Penggunaan batas waktu Timeout dan pembatasan hak akses pengguna zabbix</li>
<li>Pertimbangan keamanan: hindari input tidak tervalidasi pada parameter argumen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keamanan argumen kustom dapat dijaga dengan menonaktifkan UnsafeUserParameters=0 (nilai bawaan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji skrip secara manual sebagai user zabbix sebelum didaftarkan. 2. Pastikan keluaran skrip hanya satu nilai bersih tanpa baris diagnostik berlebih. 3. Simpan waktu eksekusi skrip jauh di bawah Timeout agen (mis. &lt; 3 detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah skrip kustom memantau jumlah antrean email lokal dan membutuhkan waktu eksekusi 0,4 detik. Jika dijalankan setiap 60 detik pada 10 server, total waktu CPU kumulatif adalah 4 detik per menit (~0,67% beban per server). Jika skrip mengalami hang &gt; 3 detik (melebihi Timeout default), item otomatis menjadi Not Supported. Latihan: Jika ada 8 skrip kustom masing-masing berdurasi 0,5 detik yang dipanggil tiap 30 detik di satu host, berapa total detik CPU yang dipakai per menit?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip eksternal (External Checks) berat yang dijalankan langsung oleh server Zabbix.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kemampuan item kustom di luar SNMP dan kunci agen standar.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan skrip berdurasi panjang (&gt; 15 detik) lewat UserParameter sehingga agen selalu timeout dan antrean poller terhambat.</p>
</details>

</details>

<details open><summary><h2>Bab 10: Integrasi SNMP dan Low-Level Discovery (LLD) pada Zabbix</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konfigurasi antarmuka SNMP pada Zabbix, pemetaan item SNMPv2c/v3, serta otomatisasi penemuan antarmuka dan sensor menggunakan Low-Level Discovery.</p>

<details open><summary><h3>A. Konfigurasi Antarmuka SNMPv2c dan SNMPv3 di Zabbix</h3></summary>
<p><em>Pengaturan kredensial, makro komunitas, dan parameter keamanan USM pada host (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi antarmuka SNMP pada host Zabbix secara aman menggunakan makro tingkat host dan autentikasi SNMPv3. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan string komunitas SNMPv2c pada makro ($SNMP_COMMUNITY) di level host atau template</li>
<li>Konfigurasi parameter authPriv SHA-256 dan AES-128 untuk host SNMPv3</li>
<li>Pemisahan timeout, retry, dan penggunaan bulk request untuk efisiensi polling</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bulk request (GETBULK) pada SNMPv2c/v3 memungkinkan Zabbix mengambil banyak nilai OID berurutan dalam satu transaksi UDP sehingga memangkas overhead paket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio penghematan jumlah paket request melalui R = ((N_getnext - N_getbulk) / N_getnext) x 100%, dengan N_getbulk = ceil(N_oid / max_repetitions).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah switch memiliki 120 OID antarmuka yang dipantau. Dengan GETNEXT dibutuhkan 120 paket permintaan, sedangkan GETBULK dengan max-repetitions 20 hanya memerlukan ceil(120 / 20) = 6 paket. Penghematan paket adalah ((120 - 6) / 120) x 100% = 95,00%. Latihan: Hitung persentase penghematan paket apabila 180 OID dipolling dengan GETBULK max-repetitions 30 dibandingkan GETNEXT.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konfigurasi antarmuka SNMP di Zabbix; tidak mengulas teori PDU SNMP dasar (telah dibahas di Bab 3).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat penerapan aturan Low-Level Discovery pada Subbab 10.B dan 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Menulis string komunitas SNMP secara langsung di setiap item alih-alih memakai makro sehingga menyulitkan rotasi kredensial.</p>
</details>

<details open><summary><h3>B. Prinsip Kerja Low-Level Discovery (LLD) dan Format JSON</h3></summary>
<p><em>Otomatisasi pembuatan item, trigger, dan grafik dari data dinamis perangkat (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alur kerja Low-Level Discovery Zabbix dari eksekusi discovery rule hingga instansiasi prototipe item. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur pasangan makro LLD dalam objek JSON seperti (#IFNAME) dan (#SNMPINDEX)</li>
<li>Siklus hidup prototipe item, trigger, dan grafik saat objek baru terdeteksi</li>
<li>Konfigurasi periode retain lost resources untuk mencegah kehilangan histori sementara</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Low-Level Discovery (LLD) adalah mekanisme otomatisasi Zabbix yang memindai sumber daya dinamis perangkat lalu membentuk item dan trigger secara otomatis berdasarkan templat prototipe.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total entitas turunan yang dibuat LLD melalui E_total = N_objek x (I_proto + T_proto + G_proto).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah router core memiliki 48 antarmuka aktif. Jika satu aturan LLD mendefinisikan 6 item prototipe, 2 trigger prototipe, dan 1 grafik prototipe per antarmuka, maka Zabbix membuat 48 x (6 + 2 + 1) = 432 entitas pemantauan secara otomatis. Latihan: Hitung total entitas yang dihasilkan apabila sebuah switch 24 port menerapkan 5 item prototipe dan 3 trigger prototipe per port.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas mekanisme dan perhitungan kapasitas LLD; tidak mengulas sintaks skrip eksternal kompleks.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan optimasi performa database Zabbix pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan interval discovery terlalu rapat (misalnya 30 detik) sehingga membebani CPU perangkat jaringan dan poller Zabbix.</p>
</details>

<details open><summary><h3>C. Filter Regex dan Override pada Rule Discovery</h3></summary>
<p><em>Penyaringan antarmuka relevan agar database bebas dari item sampah (Uytterhoeven &amp; Olups, 2019)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang filter ekspresi reguler dan override pada LLD untuk hanya memantau antarmuka operasional penting. Sumber rujukan: (Uytterhoeven &amp; Olups, 2019).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan aturan filter inklusi dan eksklusi menggunakan makro global regex</li>
<li>Penerapan kondisi AND/OR pada multi-filter nama antarmuka dan tipe ifType</li>
<li>Pemanfaatan LLD override untuk memberi prioritas trigger berbeda pada port uplink</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Filter LLD menyaring objek hasil penemuan sebelum dibuatkan item sehingga port virtual sementara atau loopback yang tidak relevan tidak memenuhi kapasitas penyimpanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pengurangan jumlah item melalui P_hemat = ((N_awal - N_lolos) / N_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server router mengekspos 96 antarmuka virtual dan fisik melalui SNMP. Setelah menerapkan filter regex untuk mengecualikan antarmuka loopback dan null, tersisa 28 antarmuka aktif. Pengurangan item yang dicapai adalah ((96 - 28) / 96) x 100% = 70,83%. Latihan: Hitung persentase pengurangan item jika 140 port terdeteksi dan filter menyisakan 35 port produksi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyaringan LLD di Zabbix; tidak membahas pemrograman regex tingkat lanjut di luar kebutuhan filter antarmuka.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pengendalian pertumbuhan histori dan beban NVPS pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menulis pola regex terlalu sempit sehingga antarmuka uplink pelanggan kritis tidak ikut terpantau.</p>
</details>

<details open><summary><h3>D. Preprocessing Nilai SNMP Counter dan Rate per Detik</h3></summary>
<p><em>Konversi counter kumulatif byte menjadi trafik bit per detik yang akurat (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi rantai preprocessing Zabbix untuk mengubah counter ifHCInOctets 64-bit menjadi satuan bps. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan penggunaan Change per second dan Custom multiplier 8 untuk byte ke bit</li>
<li>Penanganan counter wrap 32-bit versus 64-bit pada tautan gigabit</li>
<li>Penggunaan Discard unchanged with heartbeat untuk metrik status yang jarang berubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Preprocessing Change per second menghitung laju perubahan nilai counter kumulatif terhadap selisih waktu polling sebelum dikonversi ke bit per detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kecepatan trafik melalui R_bps = ((C_2 - C_1) / delta_t) x 8, dengan C dalam byte dan delta_t dalam detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah antarmuka uplink mencatat ifHCInOctets sebesar 12.500.000.000 byte pada t=0 dan 12.650.000.000 byte pada t=60 detik. Trafik masuk rata-rata adalah ((150.000.000) / 60) x 8 = 20.000.000 bps atau 20 Mbps. Latihan: Hitung trafik rata-rata dalam Mbps bila selisih counter 64-bit selama 30 detik adalah 93.750.000 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kalkulasi kompresi trafik atau analisis protokol layer 7.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan pemantauan bandwidth dan baseline pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan multiplier 8 setelah Change per second sehingga grafik menampilkan byte per detik bukan bit per detik.</p>
</details>

<details open><summary><h3>E. Penanganan SNMP Trap melalui snmptrapd dan Zabbix Trapper</h3></summary>
<p><em>Integrasi notifikasi asinkron perangkat ke dalam alur insiden Zabbix (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun alur penerimaan SNMP trap dari perangkat jaringan melalui snmptrapd ke item SNMP trap Zabbix. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi daemon snmptrapd untuk meneruskan trap ke berkas log terformat</li>
<li>Pemetaan regex pada key snmptrap[] di Zabbix agar cocok dengan OID linkDown</li>
<li>Validasi ketepatan waktu dan pencegahan badai trap saat terjadi link flapping</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SNMP Trap adalah pesan asinkron dari agent ke manager untuk melaporkan kejadian mendesak seperti matinya tautan tanpa menunggu jadwal polling berikutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung volume puncak baris trap per jam melalui V = R_flap x N_port x 60, dengan R_flap laju trap per menit per port.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat gangguan fiber distribusi, 12 port switch mengalami flapping dengan rata-rata 4 trap per menit per port selama 15 menit. Total trap yang masuk selama kejadian adalah 4 x 12 x 15 = 720 trap. Latihan: Hitung total SNMP trap selama 20 menit apabila 8 port mengalami flapping dengan laju 3 trap per menit per port.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada integrasi trap di Zabbix; tidak membahas mekanisme routing ulang akibat link down.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi mekanisme alert cepat pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memasang pembatasan atau korelasi trap sehingga operator menerima ratusan notifikasi duplikat dalam satu menit.</p>
</details>

</details>

<details open><summary><h2>Bab 11: Zabbix Proxy, Pemantauan Terdistribusi, dan High Availability</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penskalaan arsitektur Zabbix untuk multi-cabang ISP dan enterprise menggunakan Zabbix Proxy serta cluster High Availability server.</p>

<details open><summary><h3>A. Arsitektur Zabbix Proxy Mode Active vs Passive</h3></summary>
<p><em>Pemilihan mode komunikasi proxy lintas firewall dan NAT cabang (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan Zabbix Proxy mode active dan passive untuk menentukan topologi yang paling cocok di jaringan cabang. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode active di mana proxy menginisiasi koneksi TCP 10051 ke server pusat</li>
<li>Mode passive di mana server pusat menarik data langsung dari proxy</li>
<li>Keamanan enkripsi TLS PSK dan sertifikat antar proxy dan server</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Zabbix Proxy adalah pengumpul data perantara yang menyimpan sementara hasil polling di database lokal (seperti SQLite atau PostgreSQL) lalu meneruskannya ke Zabbix Server utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung buffer lokal minimum yang dibutuhkan proxy saat koneksi WAN putus melalui B_min = NVPS x S_rec x T_putus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah proxy cabang mengumpulkan 45 NVPS dengan ukuran rata-rata 250 byte per record. Bila tautan WAN berpotensi putus selama 4 jam (14.400 detik), buffer minimum adalah 45 x 250 x 14.400 = 162.000.000 byte atau sekitar 154,5 MiB. Latihan: Hitung buffer minimum dalam MiB untuk proxy dengan 60 NVPS, ukuran record 220 byte, dan durasi putus 3 jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi BGP atau failover SD-WAN antar cabang.</p>
<h4>Keterkaitan</h4>
<p>Memperluas arsitektur server tunggal yang dipaparkan pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan mode passive pada cabang yang berada di belakang NAT dinamis sehingga server pusat gagal menjangkau proxy.</p>
</details>

<details open><summary><h3>B. Perhitungan NVPS dan Penyeimbangan Beban Poller</h3></summary>
<p><em>Optimasi proses poller dan cache untuk menjaga latensi pengumpulan data (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai New Values Per Second (NVPS) dan menyesuaikan jumlah proses poller SNMP agar antrean tidak menumpuk. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus perhitungan NVPS agregat dari seluruh item aktif dan interval polling</li>
<li>Indikator kejenuhan proses poller melalui metrik internal busy percentage</li>
<li>Penyesuaian ukuran ValueCache, HistoryCache, dan TrendCache</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>New Values Per Second (NVPS) adalah metrik standar kapasitas Zabbix yang menyatakan jumlah rata-rata sampel pemantauan baru yang diproses setiap detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total NVPS melalui NVPS = sum(N_i / I_i), di mana N_i adalah jumlah item dan I_i adalah interval dalam detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah NOC memantau 3.600 item dengan interval 60 detik, 1.800 item dengan interval 30 detik, dan 1.200 item dengan interval 300 detik. Total NVPS adalah (3.600/60) + (1.800/30) + (1.200/300) = 60 + 60 + 4 = 124 NVPS. Latihan: Hitung total NVPS untuk 2.400 item berinterval 60 detik dan 900 item berinterval 15 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kalkulasi kapasitas poller Zabbix; tidak membahas tuning kernel Linux mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan sizing hardware server pusat dan proxy di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan jumlah StartPollers bawaan saat NVPS sudah menembus ratusan sehingga metrik antrean delayed melonjak.</p>
</details>

<details open><summary><h3>C. Zabbix Server High Availability (HA) Native</h3></summary>
<p><em>Menghindari single point of failure pada pengendali pemantauan pusat (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang klaster Zabbix Server HA native dengan node aktif-standby dan database terkelola. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme pemilihan leader dan failover otomatis berbasis heartbeat database</li>
<li>Pengaturan parameter HANodeName dan NodeAddress di berkas konfigurasi</li>
<li>Perilaku frontend PHP dan proxy saat terjadi perpindahan node aktif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Zabbix HA native menjaga kesinambungan pemantauan dengan membiarkan satu node aktif memproses data sementara node standby memantau status leader secara berkala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi ketersediaan sistem gabungan (paralel aktif-standby) melalui A_total = 1 - (1 - A_1) x (1 - A_2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika masing-masing node Zabbix Server memiliki ketersediaan 99,5% (0,995), maka ketersediaan pasangan HA aktif-standby adalah 1 - (0,005 x 0,005) = 1 - 0,000025 = 0,999975 atau 99,9975%. Latihan: Hitung ketersediaan gabungan apabila dua node masing-masing memiliki ketersediaan 99,2%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas replikasi database PostgreSQL tingkat lanjut secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Mendukung target SLA operasional NOC pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kedua node HA di rak atau hypervisor fisik yang sama sehingga tetap gagal saat listrik atau server mati.</p>
</details>

<details open><summary><h3>D. Kompresi Database dan Kebijakan Housekeeper</h3></summary>
<p><em>Pengelolaan ukuran histori jangka panjang agar kueri grafik tetap responsif (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan kebijakan retensi history dan trend agar pertumbuhan disk terkendali tanpa mengorbankan analisis tren tahunan. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan penyimpanan history mentah harian vs agregasi trend per jam</li>
<li>Penjadwalan housekeeper dan pertimbangan partisi tabel untuk beban tinggi</li>
<li>Estimasi pertumbuhan disk per bulan untuk histori dan tren</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>History menyimpan setiap sampel mentah sesuai interval polling, sedangkan trend menyimpan ringkasan minimum, rata-rata, dan maksimum per jam untuk analisis jangka panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan ruang trend tahunan melalui S_trend = N_item x 24 x 365 x B_row.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 10.000 item aktif dan ukuran baris trend sekitar 128 byte, kebutuhan penyimpanan trend selama 1 tahun adalah 10.000 x 24 x 365 x 128 = 11.212.800.000 byte atau sekitar 10,44 GiB. Latihan: Hitung ukuran penyimpanan trend per tahun dalam GiB untuk 6.000 item dengan ukuran baris 128 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur TimescaleDB internal secara spesifik konfigurasi CLI.</p>
<h4>Keterkaitan</h4>
<p>Menjaga keberlanjutan pelaporan SLA bulanan dan tahunan pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan history mentah selama 365 hari pada ribuan item sehingga kapasitas disk cepat penuh dan grafik melambat.</p>
</details>

<details open><summary><h3>E. Enkripsi TLS PSK dan Pengamanan Kanal Proxy</h3></summary>
<p><em>Perlindungan telemetri jaringan lintas internet publik menggunakan Pre-Shared Key (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan enkripsi TLS berbasis PSK untuk melindungi lalu lintas metrik antara proxy cabang dan server pusat. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan kunci PSK hex acak 256-bit dengan openssl</li>
<li>Pengaturan TLSConnect=psk pada proxy dan TLSAccept=psk di sisi server</li>
<li>Rotasi kunci dan verifikasi handshake tanpa menurunkan throughput</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TLS PSK (Pre-Shared Key) menyediakan kanal terenkripsi ringan antara komponen Zabbix tanpa memerlukan infrastruktur otoritas sertifikat (CA) penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung overhead bandwidth akibat header TLS rata-rata per pengiriman batch melalui O_pct = (B_tls / B_payload) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu batch pengiriman proxy memuat 2.000 byte data JSON dan tambahan overhead header TLS adalah 180 byte, maka persentase overheadnya adalah (180 / 2.000) x 100% = 9,00%. Latihan: Hitung persentase overhead TLS jika payload batch sebesar 4.000 byte dan overhead header 160 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen PKI enterprise secara keseluruhan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi postur keamanan pemantauan pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan berkas kunci PSK dengan izin baca publik sehingga bisa diakses oleh pengguna non-root di server.</p>
</details>

</details>

<details open><summary><h2>Bab 12: Template, Host Group, Tag, dan Manajemen Akses (RBAC) Zabbix</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standarisasi pemantauan berbasis template, klasifikasi host dengan tag, serta pengendalian hak akses operator NOC menggunakan RBAC.</p>

<details open><summary><h3>A. Desain Template Modular dan Pewarisan (Template Nesting)</h3></summary>
<p><em>Membangun hierarki template agar mudah dipelihara untuk ratusan perangkat (Uytterhoeven &amp; Olups, 2019)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur template modular menggunakan pewarisan agar perubahan ambang cukup dilakukan di satu titik. Sumber rujukan: (Uytterhoeven &amp; Olups, 2019).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan template generik ICMP/SNMP dengan template spesifik vendor</li>
<li>Penggunaan template linking tanpa menduplikasi item lintas vendor</li>
<li>Praktik ekspor-impor template dalam format YAML untuk version control</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Template Zabbix adalah cetak biru terpusat berisi item, trigger, grafik, dan aturan discovery yang dapat dikaitkan ke banyak host secara seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan waktu pemeliharaan ambang melalui T_hemat = (N_host x T_manual) - T_template.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang admin perlu mengubah ambang utilisasi CPU pada 80 router. Bila diubah manual per host butuh 3 menit per perangkat (240 menit), sedangkan lewat template pusat hanya 4 menit. Waktu yang dihemat adalah 240 - 4 = 236 menit. Latihan: Hitung penghematan waktu apabila 120 switch dikelola dengan template berdurasi ubah 5 menit dibanding 2,5 menit manual per perangkat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan template vendor proprietary secara baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan manajemen skalabilitas host pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengkloning template untuk setiap cabang kecil sehingga standar ambang terpecah dan sulit diaudit.</p>
</details>

<details open><summary><h3>B. Organisasi Host Group dan Strategi Tagging</h3></summary>
<p><em>Klasifikasi aset berdasarkan lokasi, fungsi, dan tingkat kekritisan layanan (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun taksonomi Host Group bersarang dan tag kunci-nilai untuk mempercepat filter masalah di layar NOC. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hierarki host group berdasarkan wilayah dan lapisan jaringan (core, distribution, access)</li>
<li>Penggunaan tag seperti env:prod, tier:core, dan site:jakarta</li>
<li>Filter dasbor dan penugasan notifikasi berdasarkan kombinasi tag</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tag adalah pasangan kunci-nilai metadata pada host, item, dan trigger yang memudahkan pengelompokan lintas host group serta routing peringatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio cakupan tag lengkap pada inventaris melalui C_tag = (N_bertag / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 185 perangkat jaringan di Zabbix, sebanyak 168 perangkat sudah memiliki tag lengkap (region, role, criticality). Cakupan tag saat ini adalah (168 / 185) x 100% = 90,81%. Latihan: Hitung persentase cakupan tag apabila 210 dari 240 perangkat telah ditandai secara lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur metadata Zabbix; tidak membahas integrasi CMDB eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menunjang pemilahan alert berdasarkan tim pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan penamaan tag tidak konsisten seperti Jakarta, jkt, dan DKI yang memecah hasil filter dasbor.</p>
</details>

<details open><summary><h3>C. User Role, User Group, dan Prinsip Hak Akses Minimum</h3></summary>
<p><em>Pembatasan izin baca-tulis bagi operator NOC L1, engineer L2, dan auditor (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi User Role dan User Group dengan prinsip hak akses minimum (least privilege) sesuai tugas operasional. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan hak akses read-only, read-write, dan admin pada host group</li>
<li>Penonaktifan aksi berbahaya seperti eksekusi skrip bagi akun L1</li>
<li>Pemanfaatan role khusus auditor untuk mengakses laporan SLA saja</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Role-Based Access Control (RBAC) di Zabbix membatasi menu UI, tindakan operasional, dan cakupan host group yang dapat dilihat atau diubah oleh suatu kelompok pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih persentase pengguna berhak admin sebelum dan sesudah penerapan RBAC melalui P_turun = ((A_awal - A_akhir) / N_user) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam tim operasional berjumlah 25 orang, awalnya 10 orang memakai akun Super Admin. Setelah RBAC diterapkan, hanya 2 orang yang memegang hak Super Admin. Penurunan proporsi akun berisiko tinggi adalah ((10 - 2) / 25) x 100% = 32,00%. Latihan: Hitung penurunan proporsi akun Super Admin jika dari 40 pengguna, jumlah admin dikurangi dari 12 menjadi 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas federasi SSO eksternal secara mendetail konfigurasi SAML.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kepatuhan keamanan operasional NOC pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan akun bersama (shared account) kepada beberapa shift NOC sehingga jejak audit perubahan hilang.</p>
</details>

<details open><summary><h3>D. Manajemen Audit Log dan Pelacakan Perubahan</h3></summary>
<p><em>Memantau siapa yang mengubah ambang alert, host, atau maintenance window (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan dan meninjau audit log Zabbix untuk menjaga akuntabilitas operasional dan mempermudah investigasi kesalahan konfigurasi. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kolom kunci pada audit log: waktu, pengguna, alamat IP, aksi, dan rincian perubahan</li>
<li>Pemanfaatan filter audit log untuk menemukan perubahan trigger yang tidak disengaja</li>
<li>Retensi audit log sesuai kebutuhan tata kelola internal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit log mencatat seluruh aktivitas modifikasi konfigurasi dan autentikasi pada antarmuka maupun API Zabbix sehingga setiap perubahan dapat ditelusuri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata perubahan konfigurasi per minggu melalui R_chg = N_chg / N_minggu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama 12 minggu operasional, audit log mencatat 156 perubahan pada template dan trigger. Rata-rata perubahan per minggu adalah 156 / 12 = 13 perubahan/minggu. Latihan: Hitung rata-rata perubahan per minggu bila audit log mencatat 208 kejadian dalam 8 minggu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur audit log internal Zabbix; tidak membahas platform SIEM.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola pemeliharaan pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus audit log terlalu cepat sehingga insiden kesalahan ambang tidak dapat direkonstruksi.</p>
</details>

<details open><summary><h3>E. Otomatisasi Inventaris dan Pemeliharaan Melalui Zabbix API</h3></summary>
<p><em>Penggunaan API JSON-RPC untuk sinkronisasi host secara massal (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami konsep autentikasi API token dan pola permintaan JSON-RPC untuk mempercepat provisioning perangkat baru. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penerbitan API token dengan masa berlaku dan batasan role khusus</li>
<li>Metode host.create dan host.get untuk integrasi dengan sistem inventaris</li>
<li>Validasi hasil provisioning melalui pengujian batch skala kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Zabbix API berbasis JSON-RPC memungkinkan skrip eksternal membaca metrik, mendaftarkan host baru, dan mengelola maintenance window secara terprogram.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi waktu onboarding massal melalui S_faktor = T_manual / T_api.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mendaftarkan 100 perangkat baru secara manual lewat UI memerlukan 300 menit, sedangkan memakai skrip API JSON-RPC hanya memerlukan 6 menit. Faktor percepatan onboarding adalah 300 / 6 = 50 kali lebih cepat. Latihan: Hitung faktor percepatan apabila registrasi 150 host memerlukan 450 menit manual versus 9 menit lewat API.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyertakan kode program penuh, hanya konsep arsitektur dan perhitungan efisiensi.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan otomasi pelaporan pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Membuat API token tanpa batas kedaluwarsa dengan hak Super Admin untuk skrip baca-saja.</p>
</details>

</details>

<details open><summary><h2>Bab 13: Trigger, Ekspresi Masalah, Alerting, dan Integrasi Telegram</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan ekspresi trigger yang akurat, klasifikasi keparahan masalah, serta pengiriman notifikasi cepat ke kanal komunikasi NOC.</p>

<details open><summary><h3>A. Anatomi Ekspresi Trigger dan Fungsi Evaluasi</h3></summary>
<p><em>Pemanfaatan avg, max, min, dan nodata untuk meminimalkan false positive (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ekspresi trigger Zabbix menggunakan fungsi evaluasi waktu agar tidak sensitif terhadap lonjakan sesaat. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan penggunaan fungsi last() dibandingkan avg(5m) atau min(5m)</li>
<li>Penggunaan fungsi nodata(3m) untuk mendeteksi host berhenti melapor</li>
<li>Penetapan recovery expression agar status OK hanya kembali saat kondisi stabil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trigger adalah aturan logika yang mengevaluasi data item secara berkelanjutan untuk menentukan apakah suatu kondisi berada dalam status OK atau PROBLEM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio false positive yang berhasil ditekan melalui F_turun = ((FP_awal - FP_baru) / FP_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penggunaan fungsi last() pada ambang CPU 90% menghasilkan 40 false positive per minggu. Setelah diganti menjadi min(5m) &gt; 90%, jumlah false positive turun menjadi 5 per minggu. Penurunan sebesar ((40 - 5) / 40) x 100% = 87,50%. Latihan: Hitung penurunan false positive apabila jumlahnya berkurang dari 60 menjadi 9 kejadian per minggu.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada logika ekspresi trigger; tidak membahas metode forecasting deret waktu.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pengaturan hysteresis pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan fungsi last() pada metrik trafik yang fluktuatif sehingga menimbulkan badai alert singkat.</p>
</details>

<details open><summary><h3>B. Klasifikasi Tingkat Keparahan (Severity) Masalah</h3></summary>
<p><em>Pemetaan Information, Warning, Average, High, dan Disaster sesuai dampak (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menstandarkan enam tingkat keparahan Zabbix agar operator NOC dapat memprioritaskan penanganan secara konsisten. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi dampak bisnis untuk setiap tingkat severity dari Not Classified hingga Disaster</li>
<li>Pembatasan kategori Disaster hanya untuk putusnya layanan pelanggan massal</li>
<li>Pengaitan severity dengan jalur eskalasi notifikasi telepon atau chat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Severity adalah atribut prioritas pada trigger yang membantu operator membedakan peringatan informatif dari insiden kritis yang membutuhkan respons segera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase alert prioritas tinggi dari total alert bulanan melalui P_kritis = (N_high_disaster / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu bulan, NOC mencatat 500 problem event yang terdiri dari 320 Warning/Average dan 35 High/Disaster (sisanya Information). Proporsi alert kritis adalah (35 / 500) x 100% = 7,00%. Latihan: Hitung persentase alert kritis jika dari 800 kejadian tercatat 64 High/Disaster.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kerangka kerja ITIL incident management secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pencegahan alert fatigue pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memberi label High atau Disaster pada hampir semua peringatan sehingga alert benar-benar darurat tenggelam.</p>
</details>

<details open><summary><h3>C. Action, Condition, Operation, dan Eskalasi Bertingkat</h3></summary>
<p><em>Otomatisasi pengiriman notifikasi berulang dan eskalasi ke manajer (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun alur Trigger Action lengkap dengan langkah eskalasi bertahap jika insiden belum direspons. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyusunan kondisi action berdasarkan severity dan tag layanan</li>
<li>Pengaturan step duration untuk eskalasi dari L1 ke L2 lalu ke manajer NOC</li>
<li>Pengiriman pesan recovery agar tim mengetahui layanan telah pulih</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trigger Action adalah aturan respons otomatis yang mendefinisikan siapa yang menerima notifikasi, lewat media apa, dan kapan pesan diulang atau dieskalasikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu eskalasi ke tingkat berikutnya melalui T_esk = (S_target - 1) x D_step.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika durasi satu langkah (step duration) ditetapkan 10 menit, dan eskalasi ke engineer L2 berada pada langkah ke-3 sementara manajer NOC pada langkah ke-5, maka L2 diberitahu setelah (3 - 1) x 10 = 20 menit dan manajer setelah (5 - 1) x 10 = 40 menit. Latihan: Hitung waktu eskalasi langkah ke-4 dan ke-6 apabila durasi tiap langkah 15 menit.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada mekanisme eskalasi Zabbix; tidak membahas penjadwalan shift SDM.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pencapaian target MTTR pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mencentang opsi Send recovery message sehingga operator mengira gangguan masih berlangsung.</p>
</details>

<details open><summary><h3>D. Integrasi Media Type Webhook untuk Telegram NOC</h3></summary>
<p><em>Pengiriman peringatan real-time terformat langsung ke grup Telegram (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi media type webhook Telegram bawaan Zabbix menggunakan token bot dan ID grup NOC. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembuatan bot Telegram dan pengambilan chat_id grup operasional</li>
<li>Pengisian parameter ParseMode, Subject, Message, dan URL tautan problem</li>
<li>Pengujian pengiriman notifikasi manual dan pemantauan kegagalan di Action log</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Webhook Telegram di Zabbix memanfaatkan HTTP POST terenkripsi dari server pemantauan ke Bot API Telegram untuk menyampaikan rincian gangguan secara instan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi rata-rata waktu tunda pengiriman alert melalui L_total = T_poll + T_eval + T_kirim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika interval polling adalah 60 detik (rata-rata tunggu 30 detik), waktu evaluasi trigger 2 detik, dan transmisi webhook Telegram 1,5 detik, maka latensi deteksi rata-rata adalah 30 + 2 + 1,5 = 33,5 detik. Latihan: Hitung rata-rata latensi notifikasi untuk interval polling 30 detik, evaluasi 1,5 detik, dan pengiriman 2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuatan bot interaktif dua arah di luar notifikasi Zabbix.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kanal operasional utama dalam studi kasus NOC ISP pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan token bot Telegram pada dokumentasi publik sehingga dapat disalahgunakan oleh pihak luar.</p>
</details>

<details open><summary><h3>E. Integrasi Email SMTP dan Kanal Cadangan Alert</h3></summary>
<p><em>Memastikan notifikasi kritis tetap terkirim saat satu kanal komunikasi terganggu (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan kanal pemberitahuan email SMTP sebagai cadangan resmi dan arsip historis insiden. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi autentikasi STARTTLS/SSL pada media type Email Zabbix</li>
<li>Pengaturan fallback media bila pengiriman webhook gagal berulang</li>
<li>Pemformatan isi pesan email dengan host, IP, nilai pemicu, dan waktu kejadian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-channel alerting menjamin peringatan kritis tetap mencapai operator melalui jalur alternatif seperti email ketika layanan chat atau gateway sedang bermasalah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung keandalan pengiriman gabungan dua kanal paralel melalui R_alert = 1 - (1 - R_1) x (1 - R_2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila tingkat keberhasilan kirim Telegram 99,0% dan email SMTP 99,5%, maka keandalan pengiriman alert melalui kedua kanal sekaligus adalah 1 - (0,01 x 0,005) = 0,99995 atau 99,995%. Latihan: Hitung keandalan gabungan bila kanal pertama 98,5% dan kanal kedua 99,2%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konfigurasi media type email di Zabbix; tidak mengulas administrasi mail server penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi mekanisme ketahanan komunikasi NOC pada Bab 13 dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan server SMTP tanpa autentikasi atau di jalur yang sama dengan tautan internet yang sedang dipantau.</p>
</details>

</details>

<details open><summary><h2>Bab 14: Hysteresis, Dependensi Trigger, Korelasi, dan Maintenance Window</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menekan kebisingan alert melalui hysteresis, dependensi topologi, korelasi event, serta penjadwalan pemeliharaan resmi.</p>

<details open><summary><h3>A. Teknik Hysteresis untuk Mencegah Alert Flapping</h3></summary>
<p><em>Penerapan dua ambang terpisah untuk membuka dan menutup masalah (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan hysteresis pada ekspresi trigger agar status problem tidak berkedip saat metrik berada di sekitar ambang. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan ambang pemicu tinggi (problem) dan ambang pemulihan rendah (recovery)</li>
<li>Penentuan lebar pita hysteresis sebesar 5% sampai 15% sesuai volatilitas metrik</li>
<li>Pengukuran pengurangan transisi status OK-PROBLEM</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hysteresis adalah penggunaan dua nilai ambang berbeda sehingga sistem baru menganggap masalah pulih apabila metrik turun cukup jauh di bawah ambang pemicu awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung lebar pita hysteresis melalui H = A_problem - A_recovery.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk utilisasi uplink, trigger problem dipasang pada 85% dan recovery expression pada 70%. Lebar pita hysteresis adalah 85% - 70% = 15 poin persentase, sehingga fluktuasi antara 78% dan 86% tidak memicu siklus alert berulang. Latihan: Tentukan lebar pita hysteresis untuk suhu ruang server dengan ambang problem 30 derajat C dan recovery 24 derajat C.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengulas hysteresis ambang di Zabbix; tidak membahas kontrol otomatis PID.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan perancangan ekspresi trigger dari Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ambang problem dan recovery yang terlalu rapat (misalnya 85% dan 84%) sehingga flapping tetap terjadi.</p>
</details>

<details open><summary><h3>B. Dependensi Trigger Berbasis Topologi Jaringan</h3></summary>
<p><em>Menekan badai alert turunan ketika perangkat induk mengalami kegagalan (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun rantai dependensi trigger dari router core ke distribution hingga access agar hanya akar masalah yang memicu alarm. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan induk-anak antara tautan uplink core dan switch cabang</li>
<li>Pengaturan trigger dependency langsung di template maupun host spesifik</li>
<li>Verifikasi bahwa problem anak tetap tercatat atau ditekan sesuai desain</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trigger dependency adalah relasi hierarki yang memberi tahu Zabbix untuk menahan alarm dari perangkat turunan ketika perangkat induk yang menjadi jalur utamanya sedang down.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio peredaman alert selama gangguan induk melalui P_redam = ((N_anak) / (N_anak + 1)) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu router cabang membawahi 24 switch akses. Tanpa dependensi, matinya router memicu 25 alert (1 induk + 24 anak). Dengan dependensi aktif, hanya 1 alert induk yang dikirim sehingga peredaman kebisingan mencapai (24 / 25) x 100% = 96,00%. Latihan: Hitung persentase peredaman jika 1 router distribusi membawahi 19 perangkat hilir.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma root cause analysis berbasis AI eksternal.</p>
<h4>Keterkaitan</h4>
<p>Mengurangi alert fatigue pada layar operasional NOC di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Membentuk dependensi melingkar (circular dependency) yang ditolak atau mengacaukan urutan penekanan alert.</p>
</details>

<details open><summary><h3>C. Event Correlation Global untuk Pemrosesan Tag</h3></summary>
<p><em>Otomatisasi penutupan event lama dan pengelompokan insiden terkait (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang aturan korelasi event global di Zabbix guna menutup otomatis peringatan sementara yang sudah tertangani oleh event baru. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kondisi pencocokan tag antara event lama dan event baru</li>
<li>Tindakan close old events atau close new event sesuai kebijakan operasional</li>
<li>Skenario penggunaan korelasi pada pesan syslog atau trap pemulihan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Event correlation memungkinkan Zabbix menghubungkan beberapa kejadian secara otomatis berdasarkan kesamaan tag sehingga tumpukan insiden lama dapat ditutup tanpa campur tangan manual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan tiket aktif akibat korelasi melalui T_turun = ((T_awal - T_sisa) / T_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suatu pagi muncul 80 event gangguan sesaat yang semuanya diikuti oleh event pemulihan bertag sama. Aturan korelasi otomatis menutup 68 event lama sehingga tersisa 12 event aktif. Penurunan beban tiket adalah ((80 - 12) / 80) x 100% = 85,00%. Latihan: Hitung persentase penurunan tiket apabila korelasi menutup 54 dari 72 event.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur korelasi bawaan Zabbix; tidak membahas integrasi AIOps eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan akurasi metrik insiden untuk pelaporan bulanan di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menulis aturan korelasi terlalu luas sehingga menutup event kritis yang masih membutuhkan investigasi.</p>
</details>

<details open><summary><h3>D. Penjadwalan Maintenance Window Tanpa Kehilangan Data</h3></summary>
<p><em>Mengelola jeda pemeliharaan rutin dengan akurat dan transparan (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuat maintenance window bertipe With data collection agar histori performa tetap terekam saat notifikasi ditahan. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan mode With data collection versus No data collection</li>
<li>Penjadwalan satu kali, harian, mingguan, dan bulanan per host group atau tag</li>
<li>Pengaturan tag pemeliharaan untuk perubahan darurat singkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Maintenance window adalah jendela waktu terjadwal di mana Zabbix menahan pengiriman alert akibat perubahan terencana namun tetap dapat mengumpulkan data diagnostik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kehilangan visibilitas metrik bulanan bila memakai No data collection melalui L_pct = (T_maint / T_bulan) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah maintenance router bulanan berlangsung selama 6 jam (360 menit) dalam bulan 30 hari (43.200 menit). Bila memakai No data collection, kehilangan data mencapai (360 / 43.200) x 100% = 0,83%. Dengan With data collection, kehilangan adalah 0%. Latihan: Hitung persentase kehilangan data jika No data collection digunakan selama 9 jam dalam bulan 30 hari.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur manajemen perubahan (change management) non-teknis.</p>
<h4>Keterkaitan</h4>
<p>Menjaga keakuratan perhitungan SLA uptime pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menonaktifkan atau membatasi durasi maintenance window sehingga gangguan nyata tidak memicu alarm.</p>
</details>

<details open><summary><h3>E. Penanganan Alert Fatigue dan Audit Berkala Kebisingan</h3></summary>
<p><em>Mengukur rasio alert bermakna versus alert bising secara mingguan (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kesehatan sistem pemantauan menggunakan metrik rasio actionability untuk menjaga fokus operator NOC. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran jumlah alert per shift per operator</li>
<li>Penandaan problem yang sering ditutup tanpa tindakan nyata</li>
<li>Siklus tuning bulanan untuk menyempurnakan ambang yang terlalu sensitif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alert fatigue adalah penurunan kewaspadaan operator akibat menerima terlalu banyak notifikasi yang tidak memerlukan tindakan nyata atau berulang tanpa konteks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung actionable alert ratio melalui AAR = (N_ditindaklanjuti / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu minggu, tim NOC menerima 250 notifikasi, namun hanya 45 yang benar-benar memerlukan intervensi teknis. Nilai AAR adalah (45 / 250) x 100% = 18,00%. Target sehat NOC umumnya di atas 60%. Latihan: Hitung nilai AAR apabila dari 180 notifikasi mingguan, sebanyak 117 menghasilkan tindakan korektif nyata.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada metrik evaluasi kualitas alert; tidak mengulas aspek psikologi kerja klinis.</p>
<h4>Keterkaitan</h4>
<p>Menutup siklus peningkatan kualitas peringatan sebelum masuk ke pelaporan di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menambah lebih banyak alert tanpa menghapus atau merapikan alert lama yang sudah usang.</p>
</details>

<details open><summary><h3>F. Simulasi Pengujian Gangguan Terkendali (Alert Drill)</h3></summary>
<p><em>Validasi menyeluruh dari kegagalan simulasi hingga penerimaan notifikasi (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan pengujian alert drill terjadwal untuk memastikan seluruh rantai polling, trigger, dependensi, dan webhook bekerja nyata. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyusunan skenario uji aman seperti memutus antarmuka lab atau menaikkan ambang uji</li>
<li>Pencatatan waktu aktual mulai simulasi hingga pesan masuk di Telegram</li>
<li>Dokumentasi temuan kegagalan eskalasi dan perbaikan segera</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alert drill adalah latihan simulasi terencana untuk memverifikasi bahwa jalur deteksi gangguan, suppression, dan eskalasi berfungsi sesuai ekspektasi saat krisis sebenarnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih waktu antara target deteksi dan hasil uji aktual melalui D_uji = T_aktual - T_target.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim NOC menetapkan target deteksi dan pengiriman alert Telegram sebesar 120 detik. Pada pengujian drill, pesan masuk pada detik ke-94 sehingga margin keamanannya adalah 94 - 120 = -26 detik (lebih cepat 26 detik dari target). Latihan: Hitung margin waktu terhadap target 150 detik apabila pesan aktual diterima pada detik ke-168.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas chaos engineering pada klaster microservices aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi validasi praproduksi sebelum serah terima operasional NOC di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan asumsi konfigurasi sudah benar tanpa pernah menguji pengiriman notifikasi sampai ke perangkat operator.</p>
</details>

</details>

<details open><summary><h2>Bab 15: Dashboard NOC, Visualisasi Topologi, Pelaporan SLA, dan Kapasitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan dashboard layar besar NOC, peta topologi langsung, pelaporan SLA bulanan, serta perencanaan kapasitas bandwidth.</p>

<details open><summary><h3>A. Prinsip Desain Dashboard Layar Besar NOC</h3></summary>
<p><em>Menyajikan informasi kritis agar terbaca cepat dalam jarak pandang ruang operasi (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tata letak dashboard Zabbix yang ringkas, kontras tinggi, dan bebas kepadatan visual untuk layar monitor NOC. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan widget Problems, Map, Graph, dan Honeycomb untuk ringkasan status</li>
<li>Pembatasan jumlah widget per halaman agar tidak membebani mata operator</li>
<li>Pengaturan rotasi halaman (slideshow) berdasarkan kategori layanan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dashboard NOC adalah tampilan visual terpusat yang merangkum kondisi kesehatan jaringan waktu nyata agar operator segera melihat adanya anomali tanpa menelusuri menu dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung proporsi kepadatan widget kritis melalui K_kritis = (W_kritis / W_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah dashboard dinding utama menampilkan 8 widget, di mana 6 widget berfokus pada ketersediaan link, packet loss, dan problem aktif (sisanya info cuaca/waktu/catatan). Proporsi widget kritis adalah (6 / 8) x 100% = 75,00%. Latihan: Hitung proporsi widget kritis bila 9 dari 12 widget menyajikan metrik kesehatan inti.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada desain visual di Zabbix; tidak membahas kustomisasi CSS frontend.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan tag dan severity yang dirapikan pada Bab 12 dan Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk puluhan grafik garis kecil dalam satu layar sehingga tidak satu pun angka terbaca dari jarak tiga meter.</p>
</details>

<details open><summary><h3>B. Pembuatan Network Map Interaktif dan Status Link</h3></summary>
<p><em>Visualisasi topologi fisik maupun logis yang berubah warna otomatis saat gangguan (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun peta jaringan Zabbix dengan tautan dinamis yang menampilkan laju trafik dan berubah merah saat trigger linkDown aktif. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan ikon core router, distribution switch, dan firewall secara hierarkis</li>
<li>Pengaitan indikator link dengan trigger status serta makro (?last(/host/key))</li>
<li>Penerapan sub-map untuk menjaga peta regional tetap rapi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Network map di Zabbix menampilkan hubungan antar perangkat secara grafis dengan memperbarui warna dan label bandwidth secara otomatis berdasarkan data item serta trigger terkini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata tautan per simpul pada topologi yang dipetakan melalui D_rata = (2 x E) / V.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika peta jaringan backbone memuat 12 router (V) dan 18 tautan fiber antar router (E), maka derajat keterhubungan rata-rata per simpul adalah (2 x 18) / 12 = 3,00 tautan per router. Latihan: Hitung rata-rata tautan per simpul bila terdapat 16 perangkat dan 28 tautan.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas peta statis-dinamis di Zabbix; tidak membahas protokol discovery LLDP.</p>
<h4>Keterkaitan</h4>
<p>Mempercepat penentuan dampak lokasi pada studi kasus ISP Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan ratusan perangkat akses dalam satu gambar peta sehingga garis tautan saling menumpuk.</p>
</details>

<details open><summary><h3>C. Konfigurasi Services dan Pelaporan SLA Bulanan</h3></summary>
<p><em>Menghitung uptime layanan pelanggan secara otomatis berdasarkan trigger inti (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi pohon Service di Zabbix untuk mengukur pencapaian SLA bulanan beserta anggaran downtime (error budget). Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan masalah pada tag layanan ke dalam pohon SLA parent-child</li>
<li>Penentuan target SLA misalnya 99,9% atau 99,95% dan jadwal pengecualian</li>
<li>Ekspor laporan SLA berkala bagi tim manajemen dan pelanggan enterprise</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Service Level Agreement (SLA) adalah komitmen tertulis mengenai persentase waktu layanan harus beroperasi normal dalam periode tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung batas downtime maksimum per bulan 30 hari melalui D_max = (1 - SLA/100) x 43.200 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk layanan enterprise dengan target SLA 99,95% dalam bulan 30 hari (43.200 menit), anggaran downtime maksimum adalah (1 - 0,9995) x 43.200 = 21,60 menit per bulan. Latihan: Hitung batas downtime maksimum per bulan 30 hari untuk target SLA 99,90% dan 99,99%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kalkulasi SLA teknis di Zabbix; tidak membahas aspek kompensasi hukum kontrak.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep metrik ketersediaan dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung SLA berdasarkan rata-rata ping tanpa mengecualikan jadwal pemeliharaan resmi yang disetujui.</p>
</details>

<details open><summary><h3>D. Scheduled Reports PDF dan Otomasi Distribusi</h3></summary>
<p><em>Mengirim ringkasan kinerja mingguan kepada pemangku kepentingan secara konsisten (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan laporan PDF terjadwal di Zabbix agar manajemen menerima ringkasan grafik tanpa harus masuk ke antarmuka web. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemasangan komponen Zabbix Web Service untuk perenderan dashboard ke PDF</li>
<li>Pengaturan periode laporan harian, mingguan, atau bulanan</li>
<li>Pemilihan penerima berdasarkan grup manajemen dan verifikasi ukuran lampiran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Scheduled report mengubah halaman dashboard pilihan menjadi dokumen PDF berkala dan mengirimkannya secara otomatis lewat email sesuai jadwal yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan jam kerja tahunan penyusunan laporan melalui H_hemat = (N_laporan x T_menit) / 60.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila staf NOC biasanya menghabiskan 45 menit setiap minggu untuk menangkap layar grafik dan menyusun laporan PDF (52 laporan/tahun), otomasi laporan menghemat (52 x 45) / 60 = 39,00 jam kerja per tahun. Latihan: Hitung penghematan jam kerja tahunan jika 12 laporan bulanan awalnya memakan 150 menit per laporan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kustomisasi template PDF menggunakan pustaka eksternal.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat komunikasi nilai operasional NOC kepada pimpinan.</p>
<h4>Kesalahan umum</h4>
<p>Melampirkan terlalu banyak grafik resolusi tinggi dalam satu PDF sehingga ditolak batas ukuran server email.</p>
</details>

<details open><summary><h3>E. Perencanaan Kapasitas Bandwidth Berbasis Tren</h3></summary>
<p><em>Memproyeksikan titik jenuh tautan dari histori trend pertumbuhan bulanan (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan tren pertumbuhan trafik historis untuk memprediksi kapan tautan uplink mencapai ambang peningkatan kapasitas. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekstraksi persentil ke-95 (P95) trafik bulanan dari histori trend</li>
<li>Estimasi waktu tersisa sebelum kapasitas mencapai ambang 80%</li>
<li>Penjadwalan pengadaan bandwidth sebelum terjadi kemacetan layanan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perencanaan kapasitas memanfaatkan laju pertumbuhan historis untuk memperkirakan waktu ketika utilisasi sumber daya mencapai batas aman operasional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung sisa bulan menuju ambang kritis melalui M_sisa = (K_ambang - U_sekarang) / G_bulanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah uplink 10 Gbps memiliki ambang aman 80% (8 Gbps). Trafik P95 saat ini adalah 5,6 Gbps dan rata-rata tumbuh 0,4 Gbps per bulan. Sisa waktu menuju ambang kritis adalah (8,0 - 5,6) / 0,4 = 6,0 bulan. Latihan: Hitung sisa bulan menuju ambang 80% pada tautan 20 Gbps jika P95 saat ini 11,5 Gbps dan pertumbuhan 0,75 Gbps/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan regresi statistik lanjut di luar proyeksi linear operasional.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemantauan baseline trafik pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai rata-rata harian untuk perencanaan kapasitas sehingga puncak trafik jam sibuk terabaikan.</p>
</details>

</details>

<details open><summary><h2>Bab 16: Pengenalan Pemantauan Alternatif: Nagios Core dan NRPE</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur Nagios Core berbasis berkas teks dan agen NRPE sebagai pembanding klasik terhadap Zabbix di lingkungan enterprise.</p>

<details open><summary><h3>A. Arsitektur Nagios Core dan Konsep Plugin Eksternal</h3></summary>
<p><em>Struktur pemeriksaan modular berbasis kode status exit code (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara Nagios Core mengeksekusi plugin independen dan menafsirkan kode keluarnya menjadi status layanan. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat kode status standar Nagios: 0 (OK), 1 (WARNING), 2 (CRITICAL), 3 (UNKNOWN)</li>
<li>Pemisahan antara mesin penjadwal Nagios dengan skrip pemeriksaan check_*</li>
<li>Penyimpanan konfigurasi host dan service dalam berkas teks datar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Nagios Core adalah platform pemantauan sumber terbuka klasik yang menggunakan berkas konfigurasi berbasis teks serta plugin eksternal untuk memeriksa kesehatan host dan layanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio waktu pemeriksaan rata-rata terhadap interval melalui U_check = (N_check x T_avg) / I_detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Nagios menjalankan 300 pemeriksaan dengan waktu eksekusi rata-rata 0,4 detik dalam interval 60 detik, total waktu CPU/eksekusi adalah 120 detik per menit sehingga dibutuhkan minimal (120 / 60) = 2 proses eksekusi konkuren. Latihan: Hitung jumlah proses konkuren minimum untuk 480 pemeriksaan berdurasi 0,5 detik dalam interval 60 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengenalan arsitektur Nagios; tidak membahas penyusunan skrip plugin C kustom.</p>
<h4>Keterkaitan</h4>
<p>Memberikan konteks perbandingan platform pemantauan sebelum Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Nagios memiliki penyimpanan grafik tren jangka panjang bawaan tanpa tambahan add-on.</p>
</details>

<details open><summary><h3>B. Struktur Definisi Host, Service, dan Command</h3></summary>
<p><em>Pemetaan objek pemantauan dan perintah check_icmp serta check_snmp (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami relasi antara blok define host, define service, dan define command dalam direktori konfigurasi Nagios. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan parameter host_name, address, check_command, dan check_interval</li>
<li>Penerapan template objek generik menggunakan register 0</li>
<li>Validasi sintaks konfigurasi wajib dengan perintah nagios -v</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi objek di Nagios memisahkan definisi perangkat (host), pemeriksaan metrik (service), dan sintaks pemanggilan plugin (command) agar dapat digunakan ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah total definisi service bila setiap host memakai layanan standar melalui S_total = N_host x N_svc.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah datacenter memantau 45 server Linux dengan 8 pemeriksaan standar per server (ping, CPU, RAM, disk, load, SSH, NTP, SNMP). Total objek service yang perlu dikelola adalah 45 x 8 = 360 service. Latihan: Hitung total objek service apabila 70 perangkat jaringan masing-masing memiliki 6 pemeriksaan standar.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas integrasi Nagios XI komersial.</p>
<h4>Keterkaitan</h4>
<p>Berbeda pendekatan dengan GUI dan template Zabbix di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan restart daemon Nagios tanpa menjalankan validasi sintaks sehingga layanan gagal aktif.</p>
</details>

<details open><summary><h3>C. Mekanisme NRPE untuk Pemeriksaan Lokal Server</h3></summary>
<p><em>Eksekusi plugin lokal secara aman pada host Linux jarak jauh (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami arsitektur Nagios Remote Plugin Executor (NRPE) untuk memantau beban disk, memori, dan proses internal server. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komunikasi terenkripsi TCP port 5666 antara plugin check_nrpe dan daemon NRPE</li>
<li>Daftar putih alamat IP server pemantau melalui direktif allowed_hosts</li>
<li>Pertimbangan keamanan agar tidak mengaktifkan don&#x27;t_blame_nrpe tanpa validasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>NRPE adalah ekstensi Nagios yang memungkinkan server pusat mengeksekusi plugin pemeriksaan lokal di mesin jarak jauh untuk mengambil metrik yang tidak tersedia via SNMP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah koneksi TCP NRPE per jam melalui K_jam = N_host x N_svc x (60 / I_menit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 30 server masing-masing memiliki 5 pemeriksaan NRPE dengan interval 5 menit, maka jumlah koneksi TCP 5666 per jam adalah 30 x 5 x (60 / 5) = 1.800 koneksi/jam. Latihan: Hitung jumlah koneksi NRPE per jam untuk 40 server dengan 4 pemeriksaan berinterval 4 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi kompilasi NRPE dari source code.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan konsep Zabbix Agent pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membuka port 5666 ke seluruh internet tanpa pembatasan firewall dan allowed_hosts.</p>
</details>

<details open><summary><h3>D. State Soft vs Hard dan Pencegahan Alert Sementara</h3></summary>
<p><em>Mengendalikan kapan notifikasi benar-benar dikirim melalui max_check_attempts (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung total waktu konfirmasi gangguan sebelum Nagios mengubah status dari soft ke hard dan mengirim alarm. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transisi status SOFT selama percobaan ulang (retry_interval)</li>
<li>Perubahan menjadi HARD dan pengiriman notifikasi setelah max_check_attempts tercapai</li>
<li>Penyesuaian parameter untuk menyeimbangkan kecepatan deteksi dan stabilitas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Status SOFT menandakan anomali sementara yang masih diperiksa ulang, sedangkan status HARD menandakan gangguan telah terkonfirmasi dan memicu tindakan notifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu konfirmasi maksimum dari gagal pertama hingga notifikasi melalui T_konf = (max_attempts - 1) x retry_interval.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila check_interval 5 menit, retry_interval 1 menit, dan max_check_attempts 4, maka setelah kegagalan pertama Nagios menunggu (4 - 1) x 1 = 3 menit untuk memastikan status HARD sebelum mengirim email/alert. Latihan: Hitung waktu konfirmasi status HARD bila retry_interval 2 menit dan max_check_attempts 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas event handler skrip auto-healing.</p>
<h4>Keterkaitan</h4>
<p>Analog dengan fungsi evaluasi waktu pada trigger Zabbix di Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan max_check_attempts 1 pada layanan yang rentan gangguan jaringan mikro sehingga memicu banyak false alarm.</p>
</details>

<details open><summary><h3>E. Perbandingan Strategis Nagios Core versus Zabbix</h3></summary>
<p><em>Kriteria pemilihan alat sesuai skala tim, kebutuhan grafik, dan pemeliharaan (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kekuatan dan keterbatasan Nagios Core versus Zabbix secara objektif untuk kebutuhan ISP dan enterprise. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kemudahan manajemen berbasis web dan database terpadu di Zabbix</li>
<li>Keringanan jejak sumber daya dan ekosistem plugin klasik pada Nagios Core</li>
<li>Skalabilitas pemantauan multi-site melalui proxy bawaan Zabbix</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan platform monitoring ditentukan oleh ukuran inventaris, kebutuhan pelaporan SLA bawaan, keahlian tim operasional, serta dukungan otomatisasi discovery.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perbandingan biaya jam kerja administrasi per tahun melalui S_jam = (T_nagios - T_zabbix) x 12.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jaringan 200 host, pemeliharaan berkas konfigurasi manual Nagios beserta add-on grafik rata-rata membutuhkan 18 jam/bulan, sedangkan Zabbix dengan LLD membutuhkan 7 jam/bulan. Selisih tahunannya adalah (18 - 7) x 12 = 132 jam/tahun. Latihan: Hitung selisih jam kerja tahunan jika alat A membutuhkan 14 jam/bulan dan alat B 6 jam/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbandingan harga lisensi vendor tertutup.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar matriks pemilihan perangkat bersama PRTG pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memilih alat hanya berdasarkan popularitas historis tanpa menghitung biaya pemeliharaan jangka panjang.</p>
</details>

</details>

<details open><summary><h2>Bab 17: Pengenalan Pemantauan Alternatif: PRTG Network Monitor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep sensor pada PRTG Network Monitor, perhitungan lisensi, serta penggunaan remote probe sebagai solusi komersial berbasis Windows.</p>

<details open><summary><h3>A. Arsitektur PRTG Core Server, Local Probe, dan Remote Probe</h3></summary>
<p><em>Model pengumpulan data terdistribusi dengan agen probe ringan (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran PRTG Core Server dan Remote Probe dalam memantau jaringan pusat maupun kantor cabang secara terpusat. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Core server sebagai pusat penyimpanan data, antarmuka web, dan mesin alert</li>
<li>Remote probe yang mengirim data terenkripsi kembali ke core server</li>
<li>Pemisahan beban pemantauan lintas subnet menggunakan beberapa probe</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PRTG Network Monitor adalah solusi pemantauan jaringan komersial berbasis Windows yang mengorganisasi setiap metrik terpantau ke dalam unit bernama sensor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata beban sensor per probe melalui B_probe = N_sensor / N_probe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah organisasi mengoperasikan 1 core server dengan 4 remote probe cabang untuk memantau 1.800 sensor. Beban rata-rata per probe adalah 1.800 / 4 = 450 sensor per probe. Latihan: Hitung rata-rata sensor per probe apabila 2.500 sensor dibagi merata ke 5 probe.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi Windows Server atau konfigurasi Active Directory.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan konsep Zabbix Proxy pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan ribuan sensor flow dan SNMP pada satu local probe sehingga antarmuka web core server menjadi lambat.</p>
</details>

<details open><summary><h3>B. Konsep Sensor, Channel, dan Perhitungan Kuota Lisensi</h3></summary>
<p><em>Memahami unit penghitungan sensor agar tidak melewati batas paket (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan kebutuhan jumlah sensor PRTG berdasarkan jumlah perangkat, antarmuka uplink, dan layanan yang dipantau. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu perangkat jaringan rata-rata membutuhkan 5 sampai 10 sensor</li>
<li>Satu sensor trafik SNMP biasanya memuat beberapa channel (in, out, total)</li>
<li>Optimalisasi lisensi dengan hanya mengaktifkan sensor pada port bernilai bisnis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sensor adalah satu aspek pengukuran spesifik pada sebuah perangkat di PRTG (misalnya trafik satu port switch atau status ping), sedangkan channel adalah sub-metrik di dalam sensor tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total kebutuhan sensor melalui S_total = N_router x S_r + N_switch x S_s + N_srv x S_v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah enterprise memiliki 10 router (masing-masing 8 sensor), 25 switch (masing-masing 6 sensor), dan 20 server (masing-masing 5 sensor). Total sensor yang dibutuhkan adalah (10 x 8) + (25 x 6) + (20 x 5) = 80 + 150 + 100 = 330 sensor. Latihan: Hitung total sensor untuk 8 router (10 sensor), 15 switch (6 sensor), dan 12 server (7 sensor).</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyebut harga mata uang lisensi yang berubah-ubah dari waktu ke waktu.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan efisiensi seleksi antarmuka pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan auto-discovery tanpa filter sehingga seluruh port akses kosong ikut menghabiskan kuota sensor.</p>
</details>

<details open><summary><h3>C. Sensor SNMP Traffic, NetFlow, dan Ping di PRTG</h3></summary>
<p><em>Pemanfaatan sensor bawaan siap pakai untuk pelaporan visual cepat (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kombinasi sensor SNMP, NetFlow, dan ping agar visibilitas ketersediaan sekaligus analisis pembawa trafik lengkap. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sensor Ping untuk validasi ketersediaan layer 3 dasar</li>
<li>Sensor SNMP Traffic untuk kurva utilisasi per port</li>
<li>Sensor NetFlow/sFlow untuk melihat top talker IP dan aplikasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PRTG menyediakan ratusan sensor siap pakai sehingga operator tidak perlu menulis skrip manual untuk memantau perangkat jaringan standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pembagian jenis sensor melalui P_jenis = (N_jenis / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 400 sensor aktif, terdapat 240 sensor SNMP Traffic, 80 sensor Ping, 40 sensor sistem perangkat, dan 40 sensor NetFlow. Proporsi sensor SNMP Traffic adalah (240 / 400) x 100% = 60,00%. Latihan: Hitung persentase sensor NetFlow jika jumlahnya 60 dari total 500 sensor.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik export NetFlow pada tiap vendor router.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan erat dengan analisis flow pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang terlalu banyak sensor NetFlow resolusi tinggi tanpa menyesuaikan retensi data disk.</p>
</details>

<details open><summary><h3>D. Auto-Discovery, Notification Templates, dan Maps</h3></summary>
<p><em>Pengaturan peringatan otomatis dan peta status bergaya drag-and-drop (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alur kerja notifikasi berbasis trigger state dan threshold pada sensor PRTG. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan batas error dan warning langsung di pengaturan channel sensor</li>
<li>Pembuatan notification template untuk email, push aplikasi mobile, dan webhook</li>
<li>Pembuatan peta status HTML yang dapat dibuka di layar monitor NOC</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notification template PRTG menentukan aksi pengiriman peringatan saat sebuah sensor memasuki status Warning, Down, atau kembali Up.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu jeda notifikasi sebelum alarm dikirim melalui T_alarm = N_jeda x I_scan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila interval pemindaian sensor adalah 60 detik dan notification trigger disetel menunggu 3 siklus Down berturut-turut, maka jeda minimum sebelum peringatan keluar adalah 3 x 60 = 180 detik (3 menit). Latihan: Hitung jeda peringatan bila interval scan 30 detik dan toleransi kegagalan 4 siklus.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konsep alert PRTG; tidak membahas kustomisasi HTML peta tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip reduksi false positive di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur pengiriman alarm instan tanpa jeda siklus sehingga gangguan mikro membanjiri inbox tim.</p>
</details>

<details open><summary><h3>E. Matriks Pemilihan Zabbix vs Nagios Core vs PRTG</h3></summary>
<p><em>Kerangka keputusan teknis bagi ISP dan enterprise di Indonesia (Olups, 2016)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun perbandingan objektif antara Zabbix, Nagios Core, dan PRTG berdasarkan skala, sistem operasi, kurva belajar, dan otomatisasi. Sumber rujukan: (Olups, 2016).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Zabbix unggul untuk sumber terbuka skala besar dengan proxy dan SLA bawaan</li>
<li>Nagios Core sesuai bagi tim Linux yang nyaman dengan konfigurasi berkas teks</li>
<li>PRTG unggul pada kemudahan instalasi awal cepat berbasis Windows</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks keputusan pemilihan alat monitoring memetakan karakteristik teknis setiap platform terhadap keterbatasan SDM, sistem operasi standar, dan target skala jaringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor tertimbang kandidat alat melalui S = sum(w_i x nilai_i), dengan sum(w_i) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal bobot kebutuhan: skala/proxy 0,40; kemudahan GUI 0,30; biaya sumber terbuka 0,30. Alat dengan nilai 9, 8, dan 10 memperoleh skor (0,40 x 9) + (0,30 x 8) + (0,30 x 10) = 3,6 + 2,4 + 3,0 = 9,00. Latihan: Hitung skor tertimbang apabila bobot yang sama diberikan pada nilai 7, 9, dan 6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyertakan penilaian finansial vendor spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan keputusan arsitektur pada studi kasus Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan tiga platform pemantauan berbeda tanpa alasan jelas sehingga informasi gangguan terpecah.</p>
</details>

</details>

<details open><summary><h2>Bab 18: Studi Kasus NOC ISP Indonesia dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum perancangan implementasi pemantauan end-to-end pada ISP regional di Indonesia, audit kepatuhan operasional, serta daftar pustaka terverifikasi.</p>

<details open><summary><h3>A. Rancangan Topologi Pemantauan ISP Multi-POP di Indonesia</h3></summary>
<p><em>Integrasi Zabbix Server HA pusat dan proxy di setiap Point of Presence (Zabbix SIA, 2026)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur pemantauan terdistribusi untuk ISP regional yang mengoperasikan beberapa POP dan ratusan router pelanggan. Sumber rujukan: (Zabbix SIA, 2026).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan Zabbix Server HA dan database PostgreSQL di datacenter utama</li>
<li>Pemasangan Zabbix Proxy lokal di setiap POP kota dengan komunikasi TLS PSK</li>
<li>Pengumpulan metrik SNMPv3 dari router core, OLT, dan switch agregasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur monitoring multi-POP memisahkan pengumpulan data lokal di setiap wilayah layanan dari pemrosesan pusat agar telemetri tidak hilang saat tautan backbone sempat putus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total item dan NVPS agregat sebuah ISP regional melalui NVPS_isp = (N_perangkat x I_rata) / T_poll.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah ISP regional memantau 320 perangkat jaringan (router core, OLT, switch POP) dengan rata-rata 45 item per perangkat pada interval polling 60 detik. Total NVPS agregat adalah (320 x 45) / 60 = 240 NVPS. Latihan: Hitung NVPS agregat untuk 450 perangkat dengan rata-rata 50 item pada interval 60 detik.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada rancangan monitoring ISP; tidak membahas alokasi blok IP APJII atau routing BGP.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan konsep proxy Bab 11 dan LLD Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan polling SNMP langsung dari pusat melintasi koneksi VPN cabang yang sempit tanpa proxy lokal.</p>
</details>

<details open><summary><h3>B. Implementasi Pemantauan Uptime, Latensi, dan Packet Loss</h3></summary>
<p><em>Pemantauan SLA pelanggan korporat di jaringan akses fiber (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun standar ambang pemantauan kualitas tautan (uptime, RTT, packet loss) untuk menjaga kepuasan pelanggan enterprise. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran RTT dan packet loss berkala menuju IP gateway pelanggan</li>
<li>Peringatan dini saat utilisasi link uplink melampaui 75% pada jam sibuk</li>
<li>Integrasi data trigger dengan perhitungan SLA bulanan per segmen pelanggan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Quality of Service (QoS) pemantauan jaringan memadukan ketersediaan (uptime), keterlambatan (latency/RTT), dan kehilangan paket (packet loss) sebagai indikator pengalaman nyata pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase packet loss pada satu jendela uji melalui PL = ((P_kirim - P_terima) / P_kirim) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama pengujian ICMP kontinu 500 paket menuju POP cabang saat jam sibuk, hanya 488 paket yang menerima balasan. Tingkat packet loss adalah ((500 - 488) / 500) x 100% = 2,40%, yang sudah melewati ambang warning 1%. Latihan: Hitung persentase packet loss apabila 784 dari 800 paket ICMP berhasil diterima.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi antrean shaping atau policing QoS di router.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi metodologi pemantauan pada Bab 2 dan pelaporan SLA Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau status interface UP tanpa mengukur latency dan packet loss sehingga degradasi senyap terlewat.</p>
</details>

<details open><summary><h3>C. Tata Kelola Respons Insiden dan Runbook NOC 24x7</h3></summary>
<p><em>Prosedur eskalasi terstruktur mulai dari alarm masuk hingga pemulihan (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun alur kerja standar operator NOC 24x7 ketika menerima peringatan kritis dari Zabbix melalui Telegram dan dashboard. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah verifikasi cepat untuk membedakan false alarm dari gangguan fiber nyata</li>
<li>Pengisian acknowledgment dan catatan awal pada problem Zabbix</li>
<li>Eskalasi terukur ke tim lapangan beserta pembaruan status ke layanan pelanggan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Runbook NOC adalah panduan langkah kerja baku yang memastikan setiap shift operator mengambil tindakan verifikasi, komunikasi, dan eskalasi secara konsisten saat insiden terjadi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata Mean Time to Acknowledge (MTTA) dari sampel insiden melalui MTTA = sum(T_ack - T_alert) / N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 5 insiden kritis minggu ini, jeda waktu antara alert masuk hingga diakui operator adalah 2, 3, 4, 3, dan 5 menit. MTTA mingguan adalah (2 + 3 + 4 + 3 + 5) / 5 = 3,40 menit. Latihan: Hitung nilai MTTA bila waktu pengakuan 4 insiden adalah 1,5; 2,5; 3,0; dan 5,0 menit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada operasional respons monitoring; tidak mengulas negosiasi vendor kabel optik.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan mekanisme alerting Bab 13 dan pelaporan kualitas Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan operator menutup alert secara manual tanpa menambahkan catatan penyebab atau tindakan pemulihan.</p>
</details>

<details open><summary><h3>D. Daftar Periksa Keamanan dan Kepatuhan Sistem Monitoring</h3></summary>
<p><em>Audit rutin sebelum dan sesudah implementasi pemantauan produksi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi tingkat keamanan infrastruktur pemantauan menggunakan daftar periksa SNMPv3, enkripsi TLS, RBAC, dan backup. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penghentian penggunaan komunitas default public/private pada seluruh perangkat</li>
<li>Pengaktifan enkripsi TLS PSK pada komunikasi proxy dan HTTPS pada antarmuka web</li>
<li>Pencadangan berkala database konfigurasi serta uji pemulihan berkala</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit keamanan sistem monitoring memverifikasi bahwa perangkat pengumpul data yang memiliki visibilitas luas terhadap topologi tidak menjadi celah masuk bagi penyerang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kepatuhan keamanan daftar periksa melalui S_patuh = (N_lulus / N_cek) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada audit tahunan terhadap 20 item kontrol keamanan sistem monitoring, sebanyak 18 item telah terpenuhi penuh dan 2 item sedang diperbaiki. Skor kepatuhan saat ini adalah (18 / 20) x 100% = 90,00%. Latihan: Hitung skor kepatuhan apabila 22 dari 25 kontrol keamanan dinyatakan lulus.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada keamanan sistem monitoring; tidak membahas audit firewall penuh (dibahas pada Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh rangkaian keamanan dari Bab 5 dan RBAC Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan cadangan database Zabbix hanya di disk lokal yang sama dengan server produksi.</p>
</details>

<details open><summary><h3>E. Daftar Pustaka Terverifikasi dan Ringkasan Cakupan Blueprint</h3></summary>
<p><em>Referensi utama dan validasi kelengkapan seluruh bab Buku 33 (Mauro &amp; Schmidt, 2005)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan seluruh pustaka primer terverifikasi dan merangkum kelengkapan struktur 18 bab dan 92 subbab Blueprint Buku 33. Sumber rujukan: (Mauro &amp; Schmidt, 2005).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mauro, D. R. &amp; Schmidt, K. J. (2005). Essential SNMP (2nd Ed.). O&#x27;Reilly Media. ISBN 978-0-596-00840-6</li>
<li>Olups, R. (2016). Zabbix Network Monitoring (2nd Ed.). Packt Publishing. ISBN 978-1-78216-128-8</li>
<li>Uytterhoeven, P. &amp; Olups, R. (2019). Zabbix 4 Network Monitoring (3rd Ed.). Packt Publishing. ISBN 978-1-78934-026-6</li>
<li>Julian, M. (2017). Practical Monitoring: Effective Strategies for the Real World. O&#x27;Reilly Media. ISBN 978-1-4919-5735-6</li>
<li>Zabbix SIA (2026). Zabbix Documentation / User Manual. https://www.zabbix.com/documentation/current/en/manual</li>
<li>Kurose, J. F. &amp; Ross, K. W. (2021). Computer Networking: A Top-Down Approach (8th Global Ed.). Pearson. ISBN 978-1-292-40546-9</li>
<li>Stallings, W. (2018). Network Security Essentials: Applications and Standards (6th Ed.). Pearson. ISBN 978-0-13-452733-8</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar pustaka terverifikasi menjamin setiap konsep, notasi metrik, dan prosedur konfigurasi pemantauan jaringan bersumber dari literatur resmi yang diakui industri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi kelengkapan subbab blueprint melalui N_subbab = sum(S_b) untuk b = 1 sampai 18.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ringkasan struktur Blueprint Buku 33 terdiri dari 18 bab dan 92 subbab, dengan 16 bab masing-masing berisi 5 subbab serta Bab 4 dan Bab 14 masing-masing berisi 6 subbab: (16 x 5) + (2 x 6) = 80 + 12 = 92 subbab. Latihan: Periksa kesesuaian jumlah bab dan subbab pada dokumen final sebelum memproduksi naskah bab pertama.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup seluruh referensi resmi Buku 33; tidak membahas network troubleshooting mendalam (dibahas di Buku 35).</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi yang mengikat seluruh pembahasan dari Bab 1 sampai Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan jumlah bab atau subbab yang tidak sinkron dengan isi aktual serta mengutip buku yang tidak relevan dengan topik monitoring.</p>
</details>

</details>
