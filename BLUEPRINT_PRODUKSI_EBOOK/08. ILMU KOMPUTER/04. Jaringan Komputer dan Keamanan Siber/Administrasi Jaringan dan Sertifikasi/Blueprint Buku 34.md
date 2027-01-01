<h1>Blueprint Buku 34 — Network Security: Firewall dan VPN</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Network security (firewall: iptables, pfSense, Fortinet; VPN: IPSec, OpenVPN, WireGuard; IDS/IPS: Snort); aplikasi (perusahaan, remote work); aplikasi di Indonesia. TIDAK membahas ethical hacking (dibahas di Buku 07-12, rumpun Keamanan Siber dan Ethical Hacking).</p>

<details open><summary><h2>Bab 1: Fondasi Keamanan Jaringan dan Model Ancaman Enterprise</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan prinsip keamanan jaringan (CIA triad, defense in depth), permukaan serangan modern, serta peran firewall, VPN, dan IDS/IPS di perusahaan Indonesia.</p>

<details open><summary><h3>A. Prinsip CIA Triad dan Defense in Depth</h3></summary>
<p><em>Penerapan lapisan keamanan berlapis untuk melindungi aset jaringan perusahaan (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan konsep kerahasiaan, integritas, dan ketersediaan serta bagaimana pertahanan berlapis mengurangi risiko kegagalan tunggal. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Confidentiality, Integrity, dan Availability dalam operasional jaringan</li>
<li>Konsep defense in depth dari perimeter hingga endpoint</li>
<li>Pemetaan peran firewall, VPN, dan IDS/IPS pada tiap lapisan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Defense in depth adalah strategi keamanan berlapis yang menempatkan kontrol teknis independen secara berurutan agar kegagalan satu kontrol tidak langsung membuka akses ke aset kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung probabilitas kegagalan gabungan tiga lapisan independen melalui P_tembus = p_1 x p_2 x p_3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah perusahaan memasang firewall perimeter (peluang lolos 0,10), IPS internal (0,20), dan segmentasi VLAN ketat (0,15), peluang serangan menembus ketiga lapisan sekaligus adalah 0,10 x 0,20 x 0,15 = 0,003 atau 0,30%. Latihan: Hitung peluang tembus gabungan apabila ketiga lapisan masing-masing memiliki peluang lolos 0,08; 0,25; dan 0,20.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas fondasi konsep keamanan jaringan; tidak membahas teknik penetration testing (dibahas pada Buku 07-12).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan perancangan arsitektur firewall pada Bab 2 sampai Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu perangkat firewall perimeter mahal tanpa menerapkan segmentasi internal dan autentikasi VPN.</p>
</details>

<details open><summary><h3>B. Klasifikasi Ancaman dan Permukaan Serangan Jaringan</h3></summary>
<p><em>Identifikasi vektor serangan pasif maupun aktif pada lalu lintas TCP/IP (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan serangan pasif seperti penyadapan dari serangan aktif seperti spoofing dan denial of service. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Eavesdropping dan traffic analysis pada jalur tidak terenkripsi</li>
<li>IP spoofing, man-in-the-middle, dan serangan DoS/DDoS</li>
<li>Pemetaan eksposur port terbuka sebagai bagian dari permukaan serangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan serangan (attack surface) adalah keseluruhan titik masuk seperti port TCP/UDP terbuka, layanan VPN, dan antarmuka manajemen yang dapat dieksploitasi oleh pihak tidak berwenang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pengurangan permukaan serangan melalui R_ekspos = ((P_awal - P_akhir) / P_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil pemindaian internal menunjukkan 28 port layanan terbuka pada gateway perimeter. Setelah penutupan port tidak perlu dan pembatasan manajemen lewat VPN, tersisa 4 port publik. Penurunan eksposur adalah ((28 - 4) / 28) x 100% = 85,71%. Latihan: Hitung persentase pengurangan port terbuka bila dari 35 port tersisa 7 port.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas taksonomi malware endpoint secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mendukung aturan penyaringan paket ketat pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan port manajemen SSH atau antarmuka web firewall terbuka langsung ke seluruh alamat IP internet.</p>
</details>

<details open><summary><h3>C. Prinsip Hak Akses Minimum dan Kebijakan Default Deny</h3></summary>
<p><em>Pendekatan whitelist yang memblokir semua trafik selain yang diizinkan eksplisit (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang kebijakan keamanan berbasis default deny (implicit deny) untuk meminimalkan celah izin berlebih. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan model default allow (blacklist) versus default deny (whitelist)</li>
<li>Dokumentasi kebutuhan port dan protokol sebelum pembuatan aturan firewall</li>
<li>Peninjauan berkala aturan kedaluwarsa (stale rules)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kebijakan default deny menolak seluruh lalu lintas jaringan yang tidak secara eksplisit cocok dengan aturan izin (allow) yang sudah disetujui dan terdokumentasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio aturan usang yang berhasil dibersihkan melalui P_bersih = (N_hapus / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit semesteran menemukan 140 aturan firewall, dan 35 di antaranya sudah tidak menerima traffic hit selama 6 bulan. Setelah dibersihkan, proporsi aturan yang dipangkas adalah (35 / 140) x 100% = 25,00%. Latihan: Hitung persentase aturan usang yang dibersihkan apabila 42 dari 210 aturan tidak aktif lagi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip kebijakan akses; tidak membahas prosedur persetujuan finansial.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada konfigurasi iptables, pfSense, dan FortiGate di Bab 4 sampai Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh aturan allow any-to-any di baris teratas sementara untuk troubleshooting lalu lupa menghapusnya.</p>
</details>

<details open><summary><h3>D. Kriptografi Praktis untuk Keamanan Transmisi Jaringan</h3></summary>
<p><em>Peran enkripsi simetris, asimetris, dan fungsi hash dalam firewall dan VPN (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran masing-masing algoritma kriptografi dalam menjamin kerahasiaan dan keaslian paket VPN. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan kecepatan enkripsi simetris (AES-GCM, ChaCha20) vs pertukaran kunci asimetris (RSA, ECDH)</li>
<li>Fungsi hash kriptografis (SHA-256) untuk integritas pesan dan autentikasi</li>
<li>Pentingnya manajemen kunci dan Perfect Forward Secrecy (PFS)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kriptografi hibrida memadukan pertukaran kunci asimetris untuk menyepakati kunci sesi rahasia lalu menggunakan enkripsi simetris berkecepatan tinggi untuk melindungi payload trafik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah kombinasi kunci pada ruang kunci biner melalui K = 2^n untuk panjang kunci n bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kunci simetris AES-128 memiliki 2^128 kemungkinan kunci (sekitar 3,40 x 10^38), sedangkan AES-256 memiliki 2^256 kemungkinan. Penambahan 128 bit memperbesar ruang kunci sebesar faktor 2^128 kali lipat. Latihan: Nyatakan perbandingan faktor ruang kunci antara kunci 112 bit dan 128 bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian matematis teori bilangan di balik RSA atau kurva eliptik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat teknis untuk IPSec, OpenVPN, dan WireGuard pada Bab 9 sampai Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Masih memilih cipher usang seperti DES, 3DES, atau MD5 karena menyalin contoh konfigurasi lama dari internet.</p>
</details>

<details open><summary><h3>E. Kepatuhan Regulasi dan Konteks Keamanan Siber Indonesia</h3></summary>
<p><em>Penyelarasan desain firewall dan VPN dengan UU PDP serta standar industri (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan penerapan kontrol keamanan jaringan dengan kewajiban perlindungan data pribadi dan kesiapan audit perusahaan. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip pengamanan teknis dalam transmisi data pribadi lintas jaringan</li>
<li>Kewajiban pencatatan log akses dan retensi untuk keperluan investigasi insiden</li>
<li>Segmentasi lingkungan produksi yang memproses data sensitif pelanggan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan keamanan jaringan memastikan arsitektur enkripsi, kontrol akses, dan pencatatan log perusahaan selaras dengan regulasi perlindungan data yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total kapasitas penyimpanan log harian melalui S_log = N_eps x 86.400 x B_event.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah firewall menghasilkan rata-rata 50 event per detik (EPS) dengan ukuran rata-rata 400 byte per baris log. Volume log harian mentah adalah 50 x 86.400 x 400 = 1.728.000.000 byte atau sekitar 1,61 GiB/hari. Latihan: Hitung volume log harian dalam GiB bila laju log 80 EPS dengan ukuran 350 byte per event.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memberikan nasihat hukum formal (dibahas sebagai konteks rekayasa teknis).</p>
<h4>Keterkaitan</h4>
<p>Menutup fondasi sebelum masuk ke arsitektur firewall pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemasangan enkripsi VPN saja sudah cukup memenuhi seluruh standar keamanan tanpa logging dan kontrol akses.</p>
</details>

</details>

<details open><summary><h2>Bab 2: Arsitektur Firewall dan Evolusi Teknologi Penyaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi teknologi firewall dari packet filtering stateless, stateful inspection, hingga Next-Generation Firewall (NGFW).</p>

<details open><summary><h3>A. Stateless Packet Filtering dan Access Control List</h3></summary>
<p><em>Pemeriksaan header L3/L4 per paket secara independen tanpa tabel koneksi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara kerja penyaringan paket stateless beserta kelebihan kecepatan dan kelemahan terhadap serangan spoofing. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Field header yang diperiksa: IP sumber, IP tujuan, protokol, port sumber, dan port tujuan</li>
<li>Keterbatasan stateless karena tidak memahami arah balasan sesi TCP</li>
<li>Penggunaan cocok pada router perimeter berkecepatan tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Stateless packet filtering mengevaluasi setiap paket secara terisolasi berdasarkan aturan header lapisan jaringan dan transport tanpa menyimpan riwayat koneksi sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung beban pemeriksaan worst-case per paket melalui O_rule = N_rule x N_pps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika router menangani 50.000 paket per detik (PPS) dengan daftar ACL berisi 120 aturan linear, evaluasi worst-case mencapai 120 x 50.000 = 6.000.000 perbandingan aturan per detik. Latihan: Hitung perbandingan aturan per detik worst-case untuk 80.000 PPS dan 90 aturan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sintaks konfigurasi ACL spesifik vendor router.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung terhadap stateful firewall pada Subbab 2.B.</p>
<h4>Kesalahan umum</h4>
<p>Membuka rentang port ephemeral terlalu lebar pada aturan masuk demi mengizinkan trafik balasan stateless.</p>
</details>

<details open><summary><h3>B. Stateful Inspection dan Tabel Status Koneksi</h3></summary>
<p><em>Pelacakan siklus hidup TCP/UDP agar hanya trafik balasan sah yang diizinkan (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme state table dalam membedakan koneksi baru, mapan (established), dan terkait (related). Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pelacakan status TCP: NEW, ESTABLISHED, RELATED, INVALID</li>
<li>Pengukuran kebutuhan memori tabel koneksi untuk mencegah exhaustion</li>
<li>Timeout sesi TCP idle vs UDP untuk efisiensi memori</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Stateful inspection melacak status aktif setiap sesi jaringan di dalam tabel memori sehingga paket balasan hanya lolos jika sesuai dengan koneksi yang diinisiasi secara sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi kebutuhan RAM tabel state melalui M_state = N_sesi x B_entri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu entri sesi memerlukan 512 byte RAM dan gateway mendukung 200.000 sesi konkuren, total memori tabel state adalah 200.000 x 512 = 102.400.000 byte atau sekitar 97,66 MiB. Latihan: Hitung kebutuhan RAM dalam MiB untuk 500.000 sesi konkuren dengan ukuran 512 byte per entri.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas akselerasi hardware ASIC vendor tertentu secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar kerja Netfilter/conntrack di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan timeout sesi UDP terlalu lama sehingga serangan banjir paket menghabiskan kapasitas tabel state.</p>
</details>

<details open><summary><h3>C. Proxy Firewall dan Application Gateway</h3></summary>
<p><em>Pemutusan koneksi di lapisan aplikasi untuk inspeksi payload mendalam (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami konsep proxy firewall yang mengintersepsi permintaan HTTP/HTTPS di lapisan aplikasi sebelum diteruskan ke tujuan. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan arsitektur forward proxy dan reverse proxy</li>
<li>Keunggulan isolasi TCP penuh antara klien luar dan server dalam</li>
<li>Dampak latensi tambahan dan kebutuhan CPU saat melakukan inspeksi TLS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Proxy firewall (application gateway) bertindak sebagai perantara penuh yang mengakhiri koneksi klien, memeriksa isi protokol aplikasi, lalu membuka koneksi baru ke server tujuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tambahan latensi transaksi akibat pemrosesan proxy melalui L_total = L_jaringan + L_tls + L_inspeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila latensi jaringan dasar 18 ms, proses dekripsi/enkripsi TLS proxy 6 ms, dan inspeksi konten 4 ms, maka total latensi menjadi 18 + 6 + 4 = 28 ms (naik 55,56%). Latihan: Hitung total latensi dan persentase kenaikan bila L_jaringan 25 ms, L_tls 5 ms, dan L_inspeksi 5 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi caching konten CDN.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan inspeksi SSL/TLS pada NGFW di Subbab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan inspeksi TLS penuh pada situs perbankan atau layanan dengan certificate pinning tanpa pengecualian.</p>
</details>

<details open><summary><h3>D. Next-Generation Firewall (NGFW) dan Deep Packet Inspection</h3></summary>
<p><em>Integrasi App-ID, identitas pengguna, dan IPS dalam satu platform terpadu (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fitur pembeda NGFW dibanding firewall tradisional serta memperhitungkan penurunan throughput saat fitur inspeksi aktif. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi aplikasi independen dari nomor port (Layer 7 App-ID)</li>
<li>Integrasi kontrol berbasis identitas pengguna (Active Directory/LDAP)</li>
<li>Pengukuran throughput firewall murni vs throughput NGFW penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Next-Generation Firewall (NGFW) menggabungkan stateful firewall dengan inspeksi paket mendalam (DPI), identifikasi aplikasi lapisan 7, kontrol pengguna, serta pencegahan intrusi terpadu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase penurunan throughput saat DPI diaktifkan melalui D_tp = ((TP_fw - TP_ngfw) / TP_fw) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah perangkat memiliki throughput firewall murni 10 Gbps namun turun menjadi 3,2 Gbps ketika DPI, IPS, dan inspeksi SSL diaktifkan bersamaan. Penurunan throughput adalah ((10 - 3,2) / 10) x 100% = 68,00%. Latihan: Hitung penurunan throughput jika TP_fw 8 Gbps dan TP_ngfw 2,8 Gbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbandingan skor uji independen antar merek komersial.</p>
<h4>Keterkaitan</h4>
<p>Diaplikasikan langsung pada pembahasan FortiGate di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Membeli perangkat firewall hanya berdasarkan angka throughput datasheet tanpa memperhitungkan beban IPS dan TLS inspection.</p>
</details>

<details open><summary><h3>E. Penempatan Firewall: Perimeter, DMZ, dan Segmentasi Internal</h3></summary>
<p><em>Pola desain three-homed firewall dan screened subnet untuk server publik (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang topologi penempatan firewall yang memisahkan jaringan internet tidak tepercaya, zona DMZ, dan jaringan LAN internal. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Zona Untrust (WAN), Trust (LAN), dan Demilitarized Zone (DMZ)</li>
<li>Aliran yang diizinkan: Untrust ke DMZ diperbolehkan terbatas, Untrust ke LAN ditolak</li>
<li>Manfaat mikrosegmentasi internal untuk menahan pergerakan lateral (lateral movement)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Demilitarized Zone (DMZ) adalah segmen jaringan terisolasi yang menampung server layanan publik seperti web atau mail agar kompromi server luar tidak langsung menembus jaringan internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah segmen isolasi potensial dari satu antarmuka trunk VLAN melalui N_seg = N_vlan - N_cadangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah firewall memiliki 1 antarmuka fisik 10G menuju switch core yang membawa 16 VLAN produksi dan 2 VLAN manajemen cadangan. Jumlah segmen lalu lintas produksi yang terisolasi adalah 16 - 2 = 14 segmen. Latihan: Hitung jumlah segmen produksi jika terdapat 24 VLAN total dan 4 VLAN dicadangkan untuk manajemen.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada desain topologi keamanan; tidak membahas konfigurasi routing VLAN di switch.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan tata letak antarmuka pfSense (Bab 6) dan FortiGate (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan server web publik di dalam subnet LAN yang sama dengan basis data karyawan internal.</p>
</details>

</details>

<details open><summary><h2>Bab 3: Perancangan Aturan Firewall, NAT, dan Urutan Evaluasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disiplin penyusunan rulebase firewall, mekanisme urutan pencocokan pertama (first-match), serta interaksi aturan dengan NAT.</p>

<details open><summary><h3>A. Mekanisme First-Match dan Hierarki Urutan Aturan</h3></summary>
<p><em>Strategi penempatan aturan spesifik di atas aturan umum untuk akurasi dan kinerja (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun urutan aturan firewall sesuai prinsip first-match agar trafik paling spesifik dan paling sering diproses dievaluasi lebih awal. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Evaluasi berurutan dari baris teratas hingga menemukan kecocokan pertama</li>
<li>Bahaya rule shadowing ketika aturan luas menutupi aturan spesifik di bawahnya</li>
<li>Penempatan aturan blokir darurat dan pencatatan log di baris paling bawah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>First-match evaluation menghentikan pemeriksaan rulebase segera setelah sebuah paket cocok dengan satu aturan, sehingga urutan penulisan menentukan hasil akhir keamanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata posisi pencarian aturan bila trafik dominan ditaruh di urutan teratas melalui R_avg = sum(p_i x i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 80% trafik cocok pada aturan ke-1, 15% pada aturan ke-2, dan 5% pada aturan ke-10, maka rata-rata aturan yang diperiksa per paket adalah (0,80 x 1) + (0,15 x 2) + (0,05 x 10) = 0,80 + 0,30 + 0,50 = 1,60 aturan. Latihan: Hitung rata-rata pemeriksaan per paket jika 70% cocok di aturan 1, 20% di aturan 3, dan 10% di aturan 15.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma hash lookup pada hardware FPGA.</p>
<h4>Keterkaitan</h4>
<p>Berlaku pada iptables (Bab 4), pfSense (Bab 6), dan FortiGate (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Menaruh aturan izin subnet luas di atas aturan blokir IP tertentu sehingga pemblokiran tidak pernah dieksekusi.</p>
</details>

<details open><summary><h3>B. Interaksi Source NAT, Destination NAT, dan Port Forwarding</h3></summary>
<p><em>Memahami urutan perubahan alamat IP paket sebelum dan sesudah aturan filter (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kapan translasi alamat SNAT dan DNAT terjadi relatif terhadap evaluasi aturan penyaringan firewall. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>DNAT (port forwarding) memetakan IP publik ke IP privat server DMZ</li>
<li>SNAT/Masquerade mengganti IP sumber privat saat trafik keluar ke internet</li>
<li>Ketepatan penulisan IP tujuan asli vs tertranslasi pada aturan firewall</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Network Address Translation (NAT) mengubah alamat IP atau port pada header paket saat melintasi gateway sehingga beberapa host privat dapat berbagi alamat publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung batas maksimum koneksi simultan satu IP publik melalui K_max = N_ip x (P_akhir - P_awal + 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah firewall memiliki 2 IP publik dan mengalokasikan rentang port ephemeral 49.152 hingga 65.535 (16.384 port per IP). Total koneksi TCP/UDP simultan teoritis menuju satu tujuan yang sama adalah 2 x 16.384 = 32.768 koneksi. Latihan: Hitung kapasitas koneksi maksimum untuk 4 IP publik dengan rentang port 50.000 sampai 65.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi carrier-grade NAT (CGNAT) ISP.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan erat dengan alur paket Netfilter pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis aturan firewall memakai IP publik setelah proses DNAT berjalan sehingga paket server DMZ gagal cocok.</p>
</details>

<details open><summary><h3>C. Penyusunan Rule Matrix Terdokumentasi</h3></summary>
<p><em>Standarisasi dokumentasi pemilik, tujuan bisnis, port, dan masa berlaku aturan (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks aturan firewall yang mencantumkan sumber, tujuan, protokol, port, aksi, tiket perubahan, dan tanggal tinjau ulang. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kolom wajib pada dokumentasi rulebase enterprise</li>
<li>Penamaan deskripsi objek alamat dan grup layanan yang konsisten</li>
<li>Penggunaan batas waktu kedaluwarsa bagi akses vendor pihak ketiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rule matrix adalah dokumen acuan formal yang menghubungkan setiap baris aturan teknis firewall dengan kebutuhan bisnis dan pemilik layanan yang sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase aturan yang sudah terdokumentasi pemiliknya melalui D_pct = (N_dok / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 160 aturan aktif pada firewall pusat, sebanyak 136 aturan sudah memiliki pemilik layanan dan tiket persetujuan. Tingkat kelengkapan dokumentasi adalah (136 / 160) x 100% = 85,00%. Latihan: Hitung persentase kelengkapan jika 198 dari 220 aturan memiliki pemilik resmi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat lunak manajemen tiket eksternal tertentu.</p>
<h4>Keterkaitan</h4>
<p>Memudahkan audit kepatuhan tahunan pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membuat aturan sementara tanpa pemilik dan tanggal kedaluwarsa sehingga menumpuk bertahun-tahun.</p>
</details>

<details open><summary><h3>D. Rate Limiting dan Perlindungan Dasar Terhadap Flooding</h3></summary>
<p><em>Pembatasan laju koneksi baru untuk meredam brute force dan SYN flood (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan batas koneksi baru per detik dan ukuran burst guna menjaga stabilitas CPU firewall saat terjadi lonjakan trafik. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep token bucket untuk mengatur rate dan burst koneksi</li>
<li>Pembatasan laju khusus pada port SSH, RDP, dan portal VPN</li>
<li>Pengaktifan SYN cookies atau SYN flood protection pada perangkat perimeter</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rate limiting membatasi jumlah paket atau koneksi baru yang diterima dari satu sumber dalam satuan waktu tertentu agar sumber daya layanan tidak habis oleh trafik abnormal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih trafik puncak yang dibuang melalui B_drop = R_masuk - R_izin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu alamat IP mengirimkan 1.200 permintaan SYN per detik ke server web sementara batas rate limit ditetapkan 200 per detik, maka 1.200 - 200 = 1.000 paket per detik akan ditolak di perimeter. Latihan: Hitung jumlah paket yang ditolak per menit jika masuk 500 paket/detik dan batasnya 150 paket/detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada proteksi tingkat firewall perimeter; tidak membahas layanan scrubbing DDoS ISP.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan menggunakan modul hashlimit iptables di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memasang rate limit terlalu ketat pada antarmuka kantor NAT bersama sehingga pengguna sah ikut terblokir.</p>
</details>

<details open><summary><h3>E. Validasi Logging, Shadow Rule, dan Pengujian Rulebase</h3></summary>
<p><em>Verifikasi bahwa setiap aturan bekerja sesuai rencana tanpa membuka celah tak disengaja (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan pencatatan log selektif dan hit counter untuk menguji efektivitas aturan setelah perubahan konfigurasi. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aktifkan log pada aturan deny akhir dan aturan akses sensitif</li>
<li>Hindari logging berlebihan pada trafik normal volume sangat tinggi</li>
<li>Pengujian positif dan negatif dari segmen jaringan terkendali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengujian rulebase menggabungkan pemeriksaan hit counter aturan dan uji koneksi nyata guna membuktikan bahwa trafik sah diizinkan sementara trafik terlarang benar-benar ditolak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pengujian aturan yang lulus verifikasi melalui L_uji = (N_sesuai / N_uji) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setelah migrasi kebijakan, tim menguji 40 skenario koneksi (20 positif dan 20 negatif). Sebanyak 38 skenario berperilaku sesuai desain, sehingga tingkat kelulusan awal adalah (38 / 40) x 100% = 95,00%. Latihan: Hitung persentase kelulusan jika 48 dari 50 skenario berhasil.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alat otomasi pengujian penetrasi penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prosedur wajib sebelum produksi di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan verifikasi hanya dari satu host di jaringan manajemen tanpa menguji dari zona klien yang sebenarnya.</p>
</details>

</details>

<details open><summary><h2>Bab 4: Firewall Linux: Arsitektur Netfilter dan Dasar iptables</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara kerja subsistem Netfilter di kernel Linux, struktur tabel dan chain iptables, serta penyusunan aturan dasar yang aman.</p>

<details open><summary><h3>A. Alur Paket Kernel Linux pada Netfilter Hooks</h3></summary>
<p><em>Pemetaan lima hook utama: PREROUTING, INPUT, FORWARD, OUTPUT, dan POSTROUTING (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menelusuri jalur perjalanan paket masuk, diteruskan, dan keluar melewati kelima hook Netfilter pada kernel Linux. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jalur trafik lokal menuju host melalui PREROUTING lalu INPUT</li>
<li>Jalur trafik transit router melalui PREROUTING, FORWARD, lalu POSTROUTING</li>
<li>Jalur trafik yang berasal dari proses lokal melalui OUTPUT lalu POSTROUTING</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Netfilter adalah kerangka kerja pemrosesan paket bawaan kernel Linux yang menyediakan lima titik kait (hook) untuk inspeksi, penyaringan, dan modifikasi paket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total hop hook yang dilalui paket transit dibandingkan paket lokal melalui selisih H_beda = H_transit - H_lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Paket yang menuju proses lokal melewati 2 hook utama (PREROUTING dan INPUT) dan balasan keluar melewati 2 hook (OUTPUT dan POSTROUTING), sedangkan paket transit satu arah melewati 3 hook (PREROUTING, FORWARD, POSTROUTING). Untuk arus bolak-balik penuh transit, paket melewati 6 titik evaluasi hook. Latihan: Hitung total evaluasi hook untuk 100 paket bolak-balik lokal versus 100 paket transit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur Netfilter; tidak membahas pemrograman modul kernel C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi sintaks iptables di Subbab 4.B sampai Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menulis aturan penyaringan untuk trafik VPN/LAN yang melintasi router Linux di chain INPUT alih-alih chain FORWARD.</p>
</details>

<details open><summary><h3>B. Struktur Tabel (filter, nat, mangle, raw) dan Chain</h3></summary>
<p><em>Pemisahan fungsi penyaringan, translasi alamat, penandaan paket, dan bypass conntrack (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kegunaan empat tabel utama iptables agar setiap aturan ditempatkan pada tabel yang tepat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel filter sebagai lokasi utama aturan ACCEPT, DROP, dan REJECT</li>
<li>Tabel nat khusus untuk operasi SNAT, DNAT, dan MASQUERADE</li>
<li>Tabel mangle untuk modifikasi TTL/TOS/mark dan tabel raw untuk NOTRACK</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel pada iptables mengelompokkan chain berdasarkan tujuan fungsionalnya sehingga pemrosesan modifikasi paket dan penyaringan akses tetap terstruktur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total waktu pemrosesan estimasi per paket melalui T_pkt = sum(t_tabel_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu paket transit melewati evaluasi tabel raw (1 mikrodetik), nat (3 mikrodetik), dan filter (2 mikrodetik), total overhead pemrosesan adalah 1 + 3 + 2 = 6 mikrodetik per paket (kapasitas teoritis sekitar 166.666 PPS per core). Latihan: Hitung kapasitas PPS teoritis per core bila total waktu pemrosesan per paket adalah 8 mikrodetik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transisi sintaks lengkap menuju nftables.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan penempatan aturan lanjutan di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menempatkan target ACCEPT sebagai aturan keamanan di dalam tabel nat.</p>
</details>

<details open><summary><h3>C. Sintaks Aturan iptables dan Perbedaan DROP vs REJECT</h3></summary>
<p><em>Penggunaan flag -A, -I, -p, -s, -d, --dport, dan pemilihan aksi respons (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun aturan iptables baris perintah yang bersih serta memilih antara aksi DROP diam atau REJECT eksplisit sesuai konteks. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan penggunaan -A (append ke akhir) versus -I (insert di posisi atas)</li>
<li>Perbandingan perilaku DROP tanpa balasan dengan REJECT ICMP/TCP RST</li>
<li>Penggunaan antarmuka eksplisit -i dan -o untuk mencegah spoofing</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aksi DROP membuang paket secara diam-diam tanpa memberi informasi balik ke pengirim, sedangkan REJECT membuang paket sekaligus mengirimkan pesan penolakan ICMP atau TCP reset.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu tunggu koneksi klien yang terkena DROP dibanding REJECT melalui rasio R_tunggu = T_drop / T_reject.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika klien internal terkena DROP dan menunggu timeout TCP 30 detik, sedangkan REJECT langsung memutus koneksi dalam 0,05 detik, rasio penundaannya adalah 30 / 0,05 = 600 kali lebih lama pada DROP. Latihan: Hitung rasio waktu tunggu bila timeout DROP 20 detik dan respons REJECT 0,04 detik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada iptables dasar; tidak mencakup skrip otomasi Ansible.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada pengamanan server Linux dan gateway di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan DROP pada layanan internal yang sering salah konfigurasi sehingga aplikasi tampak macet lama.</p>
</details>

<details open><summary><h3>D. Modul Connection Tracking (conntrack) dan State ESTABLISHED</h3></summary>
<p><em>Menulis aturan firewall stateful ringkas yang mengizinkan trafik balasan (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi modul -m conntrack --ctstate untuk menjaga sesi koneksi sah sambil membuang paket INVALID. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menaruh aturan ESTABLISHED,RELATED di posisi teratas untuk efisiensi CPU</li>
<li>Membuang paket berstatus INVALID agar mengurangi anomali header TCP</li>
<li>Memeriksa utilisasi tabel /proc/sys/net/netfilter/nf_conntrack_count</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Connection tracking (conntrack) adalah subsistem Netfilter yang merekam status setiap sesi TCP, UDP, dan ICMP sehingga firewall Linux dapat bekerja secara stateful.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pemakaian tabel conntrack melalui U_ct = (N_aktif / N_maks) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila nf_conntrack_max disetel 262.144 dan jumlah entri aktif saat jam sibuk mencapai 196.608, utilisasi tabel adalah (196.608 / 262.144) x 100% = 75,00%. Latihan: Hitung utilisasi tabel conntrack jika jumlah aktif 98.304 dari batas maksimum 131.072.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyesuaian parameter sysctl kernel TCP lanjut.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan konsep stateful inspection pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pemantauan nf_conntrack_count sehingga server tiba-tiba menjatuhkan koneksi sah saat tabel penuh.</p>
</details>

<details open><summary><h3>E. Persistensi Aturan, Backup, dan Strategi Anti-Lockout</h3></summary>
<p><em>Menyimpan aturan agar bertahan saat reboot dan mencegah terkuncinya sesi SSH (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan prosedur aman saat mengubah aturan firewall jarak jauh serta menyimpan konfigurasi permanen dengan iptables-save. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan iptables-save dan iptables-restore untuk backup atomik</li>
<li>Aturan wajib mengizinkan loopback (lo) dan sesi SSH aktif sebelum ubah policy</li>
<li>Pemanfaatan paket iptables-persistent atau unit systemd saat boot</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persistensi aturan firewall memastikan kebijakan keamanan kernel dimuat ulang secara otomatis setiap kali mesin Linux melakukan restart.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih waktu pemulihan rollback melalui T_hemat = T_manual - T_restore.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika penulisan ulang 80 aturan iptables secara manual memakan waktu 25 menit, sementara memulihkan berkas cadangan melalui iptables-restore hanya membutuhkan 0,5 menit, waktu yang dihemat adalah 24,5 menit. Latihan: Hitung penghematan waktu apabila penulisan manual butuh 40 menit dan restore butuh 1 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen konfigurasi terpusat multi-server.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup dasar iptables sebelum fitur lanjutan di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah policy default INPUT ke DROP dari sesi SSH tanpa terlebih dulu mengizinkan koneksi ESTABLISHED dan port SSH.</p>
</details>

<details open><summary><h3>F. Penanganan IPv6 dengan ip6tables dan Dual-Stack Security</h3></summary>
<p><em>Menutup celah bypass kebijakan saat host Linux mengaktifkan alamat IPv6 (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan aturan penyaringan keamanan firewall Linux diterapkan secara setara pada IPv4 dan IPv6 agar tidak ada jalur pintas tanpa filter. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kewajiban menyalin kebijakan default deny ke ip6tables pada server dual-stack</li>
<li>Izin khusus pesan ICMPv6 penting (Neighbor Discovery, Router Advertisement)</li>
<li>Bahaya memblokir seluruh ICMPv6 secara membabi buta yang memutus konektivitas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keamanan dual-stack mewajibkan kebijakan firewall diterapkan konsisten pada protokol IPv4 dan IPv6 agar perangkat yang aktif di kedua protokol tidak meninggalkan satu jalur terbuka.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase cakupan proteksi firewall pada antarmuka dual-stack melalui C_ds = (N_terfilter / N_total_protokol) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila sebuah server memiliki 2 protokol aktif (IPv4 dan IPv6) namun hanya IPv4 yang dipasangi aturan iptables, cakupan proteksinya baru (1 / 2) x 100% = 50,00%. Setelah ip6tables aktif penuh, cakupan menjadi 100,00%. Latihan: Hitung persentase cakupan proteksi jika dari 12 server dual-stack, 9 server sudah mengamankan ip6tables dan 3 belum.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur pengalamatan IPv6 tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan dasar Netfilter pada Bab 4 sebelum NAT lanjutan di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengamankan iptables IPv4 dengan ketat namun membiarkan ip6tables berada pada kebijakan ACCEPT semua.</p>
</details>

</details>

<details open><summary><h2>Bab 5: Firewall Linux Lanjutan: NAT, Logging, dan Optimasi iptables</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas implementasi praktis NAT, rate limiting dengan modul hashlimit, pencatatan log terukur, serta penggunaan ipset untuk daftar blokir besar.</p>

<details open><summary><h3>A. Implementasi MASQUERADE, SNAT, dan DNAT di Linux</h3></summary>
<p><em>Konfigurasi gateway internet kantor dan penerusan port menuju server DMZ (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan penggunaan target MASQUERADE untuk IP publik dinamis versus SNAT statis pada router Linux. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aktifkan ip_forward=1 agar kernel Linux dapat meneruskan paket antar antarmuka</li>
<li>Aturan PREROUTING DNAT dikombinasikan dengan izin FORWARD menuju server internal</li>
<li>Efisiensi SNAT statis dibanding MASQUERADE saat IP WAN tetap</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Target MASQUERADE secara otomatis menyesuaikan alamat sumber dengan IP terkini antarmuka keluar, sedangkan SNAT menetapkan alamat IP publik tetap secara langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi kapasitas NAT dengan jumlah sesi rata-rata per klien melalui N_klien = K_maks / S_klien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah gateway Linux memiliki kapasitas 64.000 port/sesi aktif per IP publik dan setiap pengguna kantor rata-rata membuka 80 sesi simultan, maka satu IP publik sanggup melayani 64.000 / 80 = 800 pengguna. Latihan: Hitung jumlah maksimum pengguna bila kapasitas 48.000 sesi dan rata-rata 60 sesi per pengguna.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi HAProxy atau load balancer lapisan 7.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan konsep NAT yang dibahas di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan aturan FORWARD yang mengizinkan paket hasil DNAT menuju IP privat tujuan.</p>
</details>

<details open><summary><h3>B. Rate Limiting dan Anti-Brute Force dengan Modul Recent/Limit</h3></summary>
<p><em>Meredam percobaan tebak sandi SSH dan banjir permintaan HTTP/ICMP (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan modul limit atau hashlimit pada iptables untuk membatasi laju koneksi berulang dari alamat IP yang sama. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan hitungan per IP sumber menggunakan modul hashlimit</li>
<li>Penerapan batas percobaan SSH misalnya maksimal 4 koneksi baru per menit</li>
<li>Kombinasi aksi LOG dengan batas kecepatan agar disk log tidak penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Modul hashlimit mencatat laju kedatangan paket untuk setiap IP sumber atau tujuan secara independen menggunakan tabel hash sehingga pembatasan tidak berdampak pada pengguna lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung laju percobaan tebak sandi maksimum per jam setelah rate limit melalui R_jam = B_menit x 60.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tanpa pembatasan, bot dapat mencoba 300 sandi SSH per menit (18.000/jam). Dengan hashlimit 4 koneksi baru per menit per IP, percobaan dibatasi menjadi 4 x 60 = 240 kali/jam (penurunan 98,67%). Latihan: Hitung percobaan maksimum per jam bila batas disetel 3 koneksi baru per menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi fail2ban secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip rate limiting Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memasang target LOG tanpa rate limit sehingga serangan banjir paket memenuhi kapasitas partisi /var/log.</p>
</details>

<details open><summary><h3>C. Skalabilitas Daftar Blokir Besar Menggunakan ipset</h3></summary>
<p><em>Menggantikan ribuan baris aturan linear iptables dengan pencarian hash O(1) (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan ipset bertipe hash:net atau hash:ip untuk mengelola puluhan ribu alamat IP ancaman tanpa membebani CPU. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur data hash set untuk lookup cepat independen dari jumlah entri</li>
<li>Pembaruan daftar IP dinamis tanpa harus memuat ulang seluruh rulebase iptables</li>
<li>Perbandingan beban CPU pencarian linear vs pencarian hash</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ipset adalah ekstensi Linux yang memungkinkan penyimpanan ribuan alamat IP atau blok CIDR dalam struktur tabel hash agar dapat dirujuk oleh satu baris aturan iptables saja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perbandingan operasi evaluasi antara daftar linear dan hash melalui F_hemat = N_entri / 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah perusahaan memblokir 10.000 alamat IP berbahaya memakai aturan iptables linear, paket harus memeriksa hingga 10.000 baris aturan. Dengan satu aturan ipset hash:ip, pencarian rata-rata konstan O(1) sehingga mengurangi beban evaluasi hingga ribuan kali. Latihan: Bandingkan jumlah baris aturan yang dibutuhkan bila memblokir 4.500 subnet secara linear versus memakai satu set ipset.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sumber feed threat intelligence berbayar.</p>
<h4>Keterkaitan</h4>
<p>Mengoptimalkan urutan aturan yang dijelaskan pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan ribuan aturan DROP per IP langsung ke rantai iptables sehingga latensi router melonjak.</p>
</details>

<details open><summary><h3>D. Pencatatan Log Terstruktur dengan Prefix dan rsyslog</h3></summary>
<p><em>Memisahkan log firewall ke berkas khusus agar mudah diaudit dan dianalisis (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi prefix log unik pada iptables dan mengarahkannya ke berkas terpisah menggunakan aturan rsyslog. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Format prefix deskriptif seperti FW_DROP_WAN: atau FW_SSH_BLOCK:</li>
<li>Pengaturan --log-level 4 dan pembatasan --limit 5/min</li>
<li>Rotasi berkas log otomatis memakai logrotate agar ruang disk tetap aman</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Logging terstruktur memisahkan catatan peristiwa keamanan firewall dari log sistem umum sehingga operator lebih cepat melakukan penelusuran insiden.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan ruang disk selama 30 hari dengan kompresi gzip 80% melalui S_simpan = S_harian x 30 x (1 - 0,80).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika log firewall harian mentah berukuran 500 MiB dan setelah rotasi/kompresi ukurannya menyusut 80% (tersisa 20%), maka ruang simpan untuk 30 hari adalah 500 x 30 x 0,20 = 3.000 MiB atau sekitar 2,93 GiB. Latihan: Hitung kebutuhan ruang simpan 60 hari dalam GiB bila log mentah 400 MiB/hari dan kompresi 75%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi Elasticsearch/ELK stack secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Mendukung kebutuhan audit kepatuhan Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan seluruh log paket drop ke /var/log/syslog tanpa rotasi berkala.</p>
</details>

<details open><summary><h3>E. Pengenalan Transisi Arsitektur Menuju nftables</h3></summary>
<p><em>Perbandingan konseptual iptables tradisional dengan kerangka kerja modern nftables (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alasan Linux beralih ke nftables termasuk sintaks terpadu IPv4/IPv6 dan pemrosesan bytecode yang lebih efisien. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu utilitas nft menggantikan iptables, ip6tables, arptables, dan ebtables</li>
<li>Dukungan bawaan untuk set dan map tanpa perlu alat ipset terpisah</li>
<li>Strategi migrasi bertahap menggunakan iptables-nft pada distribusi modern</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>nftables adalah pengganti modern iptables di kernel Linux yang menyatukan manajemen penyaringan paket IPv4 dan IPv6 dengan mesin evaluasi bytecode terpadu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan jumlah berkas skrip aturan terpisah melalui P_kurang = ((N_lama - N_baru) / N_lama) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan memigrasikan 4 utilitas terpisah (iptables, ip6tables, arptables, ebtables) menjadi 1 berkas konfigurasi keluarga inet pada nftables, jumlah alat terpisah turun sebesar ((4 - 1) / 4) x 100% = 75,00%. Latihan: Hitung persentase pengurangan jumlah skrip bila awalnya terdapat 6 berkas aturan terpisah dan disatukan menjadi 2 berkas.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas seluruh sintaks pemrograman nftables baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Menutup segmen firewall Linux sebelum berpindah ke pfSense pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur aturan iptables-legacy dan iptables-nft pada mesin yang sama sehingga memicu konflik kebijakan.</p>
</details>

</details>

<details open><summary><h2>Bab 6: Firewall Open Source: Arsitektur dan Administrasi pfSense</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penerapan pfSense berbasis FreeBSD dan Packet Filter (PF), meliputi pengaturan zona antarmuka, alias, aturan firewall, dan NAT.</p>

<details open><summary><h3>A. Arsitektur pfSense Berbasis FreeBSD dan Packet Filter (PF)</h3></summary>
<p><em>Keunggulan manajemen firewall GUI berbasis web dengan keandalan kernel PF (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami komponen inti pfSense dari sistem operasi FreeBSD, mesin firewall PF, hingga antarmuka administrasi berbasis web. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran FreeBSD Packet Filter (PF) sebagai mesin stateful berkecepatan tinggi</li>
<li>Kebutuhan hardware CPU, RAM, dan NIC berbasis chipset andal (Intel)</li>
<li>Posisi pfSense dalam infrastruktur perusahaan kecil hingga menengah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>pfSense adalah distribusi firewall dan router sumber terbuka berbasis FreeBSD yang menyediakan antarmuka web terpadu untuk mengelola Packet Filter, NAT, VPN, dan pemantauan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung cadangan RAM bebas setelah alokasi layanan melalui RAM_bebas = RAM_total - (RAM_os + RAM_pf + RAM_pkg).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server pfSense memiliki 8.192 MiB RAM. Jika sistem dasar memakai 1.024 MiB, state table dan cache 1.536 MiB, serta paket tambahan (IDS/proxy) 2.560 MiB, RAM bebas yang tersisa adalah 8.192 - 5.120 = 3.072 MiB (37,50%). Latihan: Hitung sisa RAM bebas dan persentasenya jika total RAM 4.096 MiB dan total pemakaian 2.560 MiB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbandingan edisi lisensi komersial Netgate secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep firewall perimeter dari Bab 2 pada platform GUI.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kartu jaringan (NIC) murah berkualitas rendah yang sering menyebabkan packet drop pada beban tinggi.</p>
</details>

<details open><summary><h3>B. Konfigurasi Antarmuka WAN, LAN, dan OPT (DMZ/Guest)</h3></summary>
<p><em>Pemisahan fisik maupun VLAN pada antarmuka pfSense (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi penugasan antarmuka WAN, LAN, dan OPT pada pfSense guna mengisolasi jaringan tamu serta server DMZ. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemblokiran otomatis jaringan privat (RFC 1918) dan bogon pada antarmuka WAN</li>
<li>Penyiapan VLAN tagging IEEE 802.1Q pada satu antarmuka trunk</li>
<li>Aktivasi layanan DHCP server terpisah per segmen OPT</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Antarmuka OPT pada pfSense digunakan untuk memperluas topologi melampaui WAN dan LAN guna membentuk zona DMZ, jaringan Wi-Fi tamu, atau segmen server terisolasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah host maksimum yang tersedia dalam segmen subnet DMZ melalui H = 2^(32 - p) - 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk segmen DMZ dengan prefiks /27, jumlah alamat host yang dapat digunakan adalah 2^(32 - 27) - 2 = 32 - 2 = 30 host. Latihan: Hitung jumlah host yang dapat digunakan pada subnet jaringan tamu /25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi dynamic routing BGP pada pfSense.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan desain DMZ pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mematikan blokir RFC 1918 saat memasang WAN pfSense di balik router ISP privat dalam skenario lab.</p>
</details>

<details open><summary><h3>C. Aturan Firewall Floating, Interface Tab, dan Aliases</h3></summary>
<p><em>Pengelolaan aturan terpusat lintas banyak antarmuka dengan objek alias (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan Alias dan tab Floating Rules di pfSense untuk menyederhanakan pemeliharaan aturan berulang lintas banyak zona. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan evaluasi: Floating Rules diproses terlebih dahulu sebelum aturan per antarmuka</li>
<li>Pembuatan Alias tipe Host, Network, Port, dan URL Table</li>
<li>Pemanfaatan aturan anti-lockout otomatis pada antarmuka LAN</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alias di pfSense adalah objek nama yang mengelompokkan beberapa alamat IP, subnet, atau nomor port sehingga satu perubahan cukup dilakukan di satu lokasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan baris aturan melalui pemakaian Alias: R_hemat = (N_ip x N_port) - 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 5 server aplikasi perlu dibuka pada 4 port TCP berbeda dari LAN, tanpa alias dibutuhkan 5 x 4 = 20 aturan terpisah. Dengan menggabungkan keduanya ke dalam Alias Host dan Alias Port, cukup 1 aturan (penghematan 19 baris). Latihan: Hitung jumlah aturan yang dihemat bila 6 server dibuka pada 3 port berbeda menggunakan Alias.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kustomisasi skrip XML backup pfSense.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip efisiensi rulebase di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan opsi Quick yang salah pada Floating Rule sehingga menimpa kebijakan blokir di tab antarmuka.</p>
</details>

<details open><summary><h3>D. Outbound NAT, Port Forward, dan 1:1 NAT di pfSense</h3></summary>
<p><em>Pengaturan translasi trafik keluar, akses server publik, dan mode manual (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih mode Outbound NAT yang tepat (Automatic, Hybrid, Manual) serta membuat Port Forward terikat aturan filter otomatis. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode Hybrid Outbound NAT untuk kebutuhan pemetaan IP khusus tanpa mengganggu default</li>
<li>Pembuatan aturan Port Forward yang otomatis membentuk rule filter terkait</li>
<li>Penggunaan NAT 1:1 untuk server yang memiliki alamat IP publik khusus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mode Hybrid Outbound NAT pada pfSense mempertahankan translasi keluar otomatis sekaligus mengizinkan admin menambahkan aturan pemetaan khusus untuk segmen tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah IP publik yang masih tersedia dari blok IP statis ISP melalui IP_sisa = IP_guna - IP_terpakai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Perusahaan menyewa blok /29 dari ISP yang menyediakan 6 IP publik dapat dipakai. Setelah 1 IP dipakai antarmuka WAN firewall dan 2 IP dipetakan 1:1 ke server DMZ, tersisa 6 - 3 = 3 IP publik. Latihan: Hitung sisa IP publik dapat dipakai dari blok /28 jika 1 dipakai WAN dan 5 dipakai NAT 1:1.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyeimbangan beban HAProxy add-on.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep NAT dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus aturan firewall otomatis yang dihasilkan Port Forward tanpa menggantinya dengan aturan manual.</p>
</details>

<details open><summary><h3>E. Multi-WAN, Policy-Based Routing, dan Backup Konfigurasi XML</h3></summary>
<p><em>Redundansi dua ISP dengan failover otomatis dan pencadangan rutin (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang grup gateway Multi-WAN di pfSense untuk menjaga konektivitas perusahaan tetap hidup saat salah satu ISP gangguan. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi Gateway Monitoring IP untuk mendeteksi putusnya tautan hulu</li>
<li>Pembuatan Gateway Group dengan Tier 1 (utama) dan Tier 2 (cadangan)</li>
<li>Pencadangan berkas config.xml terenkripsi untuk pemulihan bencana cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Failover Multi-WAN memantau latensi dan packet loss masing-masing gateway ISP lalu mengalihkan seluruh trafik ke tautan cadangan secara otomatis saat gateway utama down.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ketersediaan gabungan dua koneksi ISP independen melalui A_gab = 1 - (1 - A_1) x (1 - A_2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ISP utama memiliki uptime 99,5% dan ISP cadangan 99,0%, ketersediaan gabungan sistem Multi-WAN adalah 1 - (0,005 x 0,010) = 0,99995 atau 99,995%. Latihan: Hitung ketersediaan gabungan bila dua ISP masing-masing memiliki uptime 99,2% dan 98,5%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi BGP multihoming AS number penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju fitur lanjutan pfSense pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan IP gateway lokal ISP sebagai monitor target sehingga failover tidak terjadi saat gangguan terjadi di luar modem ISP.</p>
</details>

</details>

<details open><summary><h2>Bab 7: Fitur Lanjutan pfSense: High Availability, Traffic Shaper, dan Paket</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas implementasi cluster pfSense HA menggunakan CARP/pfsync, manajemen bandwidth, serta integrasi paket pengaman tambahan.</p>

<details open><summary><h3>A. Cluster High Availability pfSense dengan CARP dan pfsync</h3></summary>
<p><em>Redundansi perangkat firewall aktif-standby tanpa memutus sesi aktif (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur dua node pfSense HA menggunakan Virtual IP CARP, sinkronisasi state pfsync, dan replikasi konfigurasi XMLRPC. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran Virtual IP CARP untuk failover alamat gateway LAN dan WAN</li>
<li>Antarmuka sinkronisasi khusus pfsync agar sesi TCP aktif tidak terputus</li>
<li>Sinkronisasi aturan otomatis satu arah dari Primary ke Secondary via XMLRPC</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Common Address Redundancy Protocol (CARP) memungkinkan beberapa firewall berbagi satu alamat IP virtual sehingga node cadangan langsung mengambil alih saat node utama mengalami kegagalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu pemulihan downtime per tahun pada target HA melalui D_tahun = (1 - A/100) x 525.600 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan cluster HA yang mencapai ketersediaan 99,99%, total downtime maksimum per tahun adalah (1 - 0,9999) x 525.600 = 52,56 menit/tahun. Latihan: Hitung downtime tahunan maksimum bila ketersediaan meningkat menjadi 99,995%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi cluster multi-site aktif-aktif.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep redundansi dari Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan lalu lintas sinkronisasi pfsync di antarmuka produksi yang sama sehingga tidak terlindungi dan padat.</p>
</details>

<details open><summary><h3>B. Traffic Shaping dan Prioritas Layanan dengan Limiters</h3></summary>
<p><em>Pengendalian bandwidth untuk mencegah satu pengguna menghabiskan jalur internet (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi Limiters FQ-CoDel atau pembagian antrean pada pfSense guna menekan bufferbloat dan menjaga kualitas panggilan suara. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep bufferbloat dan perbaikan latensi menggunakan algoritma FQ-CoDel</li>
<li>Pembuatan Limiter pipa download dan upload dengan pembagian merata per IP</li>
<li>Penetapan alokasi prioritas tinggi bagi trafik VoIP dan konferensi video</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Traffic shaping mengatur urutan dan kecepatan pengiriman paket keluar agar aplikasi sensitif latensi tetap lancar meskipun tautan internet sedang penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung batas aman bandwidth shaping (umumnya 90% kapasitas riil) melalui B_shape = B_isp x 0,90.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tautan fiber simetris 200 Mbps, batas shaper ditetapkan 200 x 0,90 = 180 Mbps agar antrean paket dikendalikan di firewall lokal bukan di router ISP. Latihan: Hitung batas shaper 88% untuk tautan 150 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas QoS DSCP end-to-end di seluruh switch backbone.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan pengelolaan trafik kantor cabang.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan batas shaping lebih tinggi dari kecepatan riil ISP sehingga antrean tetap menumpuk di modem luar.</p>
</details>

<details open><summary><h3>C. DNS Resolver (Unbound) dan Pemblokiran Domain dengan pfBlockerNG</h3></summary>
<p><em>Pencegahan akses menuju domain berbahaya dan pelacakan iklan di tingkat DNS (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan DNS Resolver lokal dan pfBlockerNG untuk memblokir domain phishing maupun daftar IP berbahaya di perimeter. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan Unbound dengan dukungan DNS over TLS (DoT) terenkripsi</li>
<li>Konfigurasi feed blokir berbasis daftar reputasi IP dan DNSBL</li>
<li>Pengecualian (whitelist) aman bila terjadi false positive pada aplikasi bisnis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DNSBL (DNS Blocklist) mencegat permintaan resolusi domain berbahaya di server DNS internal lalu mengembalikannya ke alamat lokal kosong sebelum klien terhubung ke server jahat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kueri DNS yang terblokir sebagai ancaman melalui P_blok = (K_blok / K_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 120.000 kueri DNS harian di jaringan perusahaan, sebanyak 4.800 kueri cocok dengan daftar DNSBL phishing/malware. Tingkat pencegahan awal adalah (4.800 / 120.000) x 100% = 4,00%. Latihan: Hitung persentase kueri yang diblokir apabila 3.150 dari 90.000 kueri cocok dengan DNSBL.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembangunan authoritative DNS publik.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan pencegahan intrusi Snort pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan semua daftar feed blokir agresif tanpa pengujian sehingga layanan bisnis resmi ikut terblokir.</p>
</details>

<details open><summary><h3>D. Monitoring Status, Firewall Logs, dan Diagnostik Paket</h3></summary>
<p><em>Pemanfaatan paket capture internal dan status RRD grafik untuk investigasi cepat (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis log blokir firewall dan grafik utilisasi RRD di pfSense untuk memecahkan masalah konektivitas secara sistematis. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca kolom log: antarmuka, aksi, IP sumber/tujuan, port, dan alasan blokir</li>
<li>Penggunaan fitur Packet Capture terfilter untuk memverifikasi alur TCP handshake</li>
<li>Ekspor syslog jarak jauh menuju server pemantauan terpusat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Packet capture pada firewall menangkap salinan frame jaringan yang melintasi antarmuka terpilih agar admin dapat memastikan apakah paket benar-benar masuk dan dijawab oleh server tujuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perkiraan ukuran berkas tangkapan paket melalui S_pcap = (R_bps / 8) x T_detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika admin merekam antarmuka sibuk berkecepatan 40 Mbps selama 20 detik, perkiraan ukuran berkas capture adalah (40.000.000 / 8) x 20 = 100.000.000 byte atau sekitar 95,37 MiB. Latihan: Hitung perkiraan ukuran pcap dalam MiB untuk laju 24 Mbps selama 30 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas analisis protokol forensik Wireshark mendalam.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan kebutuhan logging pemantauan Zabbix pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan paket capture tanpa filter IP atau durasi pada link 10G sehingga disk cepat penuh.</p>
</details>

<details open><summary><h3>E. Pemeliharaan Patch, Upgrade Aman, dan Checklist Hardening pfSense</h3></summary>
<p><em>Prosedur pembaruan sistem tanpa gangguan berkepanjangan pada jam produksi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan pembaruan versi pfSense secara terkendali melalui backup pra-upgrade, snapshot VM, dan verifikasi pasca-restart. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghapus paket tambahan tidak terpakai untuk mengecilkan permukaan serangan</li>
<li>Mengaktifkan autentikasi SSH berbasis kunci publik dan menonaktifkan login root langsung</li>
<li>Membatasi akses WebGUI hanya dari subnet manajemen atau VPN admin</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hardening firewall bertujuan menutup seluruh layanan administrasi non-esensial dan memastikan setiap celah kernel segera tertambal melalui jadwal pembaruan rutin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kepatuhan daftar periksa hardening melalui K_pct = (C_lulus / C_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 16 kontrol hardening pfSense yang diuji, sebanyak 14 kontrol telah aktif dan 2 masih menunggu jendela maintenance. Skor kepatuhan sementara adalah (14 / 16) x 100% = 87,50%. Latihan: Hitung skor kepatuhan apabila 18 dari 20 kontrol hardening terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen patch sistem operasi server aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan pfSense sebelum beralih ke platform enterprise FortiGate pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan upgrade mayor langsung di perangkat produksi tanpa mengunduh salinan config.xml terlebih dahulu.</p>
</details>

</details>

<details open><summary><h2>Bab 8: Firewall Enterprise: Arsitektur FortiGate dan Kebijakan Keamanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur akselerasi perangkat keras FortiGate, manajemen objek kebijakan keamanan, profil UTM, serta SD-WAN dasar.</p>

<details open><summary><h3>A. Arsitektur Security Fabric dan Akselerasi ASIC/NP pada FortiGate</h3></summary>
<p><em>Pemrosesan paket berkecepatan tinggi melalui prosesor jaringan dan konten khusus (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran chip akselerasi perangkat keras pada firewall enterprise seperti FortiGate untuk meminimalkan latensi inspeksi. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan tugas antara CPU umum, Network Processor (NP), dan Content Processor (CP)</li>
<li>Manfaat offloading enkripsi IPSec dan pemeriksaan signature pada perangkat keras</li>
<li>Peran integrasi Security Fabric antar firewall, switch, dan access point</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Akselerasi perangkat keras ASIC/NP memindahkan tugas penyaringan paket rutin dan enkripsi VPN dari CPU utama ke sirkuit khusus sehingga throughput tetap tinggi dengan latensi rendah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio percepatan latensi akibat hardware offloading melalui S_offload = L_sw / L_hw.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila pemrosesan paket penuh melalui CPU perangkat lunak memerlukan latensi 120 mikrodetik sedangkan jalur akselerasi NP hanya 15 mikrodetik, faktor percepatannya adalah 120 / 15 = 8,00 kali lebih cepat. Latihan: Hitung faktor percepatan jika latensi CPU 150 mikrodetik dibanding hardware 25 mikrodetik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail arsitektur silikon internal proprietary.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding enterprise terhadap firewall berbasis x86 pfSense (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Menulis kebijakan dengan fitur tidak kompatibel sehingga lalu lintas gagal masuk jalur offloading dan membebani CPU.</p>
</details>

<details open><summary><h3>B. Desain Firewall Policy, Address Object, dan Zone di FortiOS</h3></summary>
<p><em>Pengelompokan antarmuka ke dalam Zone untuk menyederhanakan kebijakan lintas segmen (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang objek alamat, layanan, dan zona antarmuka pada FortiGate guna menghasilkan kebijakan keamanan yang rapi dan mudah diaudit. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan Zone untuk menyatukan beberapa VLAN sejenis di satu kebijakan</li>
<li>Penerapan Central NAT vs Policy-based NAT sesuai standar operasional</li>
<li>Konvensi penamaan objek dan pengisian kolom komentar tiket perubahan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Zone pada FortiOS adalah wadah logis yang menggabungkan satu atau lebih antarmuka fisik maupun VLAN sehingga kebijakan dapat diterapkan secara seragam tanpa duplikasi aturan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi pengurangan aturan dengan penggabungan antarmuka ke Zone: P_turun = ((R_awal - R_akhir) / R_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 4 VLAN cabang awalnya masing-masing memerlukan 12 aturan menuju datacenter (48 aturan), menyatukannya dalam 1 Zone mengurangi jumlah aturan menjadi 12 aturan. Pengurangan sebesar ((48 - 12) / 48) x 100% = 75,00%. Latihan: Hitung persentase pengurangan apabila 5 VLAN dengan 10 aturan disatukan ke dalam 1 Zone.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen multi-tenant VDOM tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip dokumentasi rule matrix pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan aturan kebijakan berstatus implicit allow atau tanpa mengaktifkan logging pada aturan penting.</p>
</details>

<details open><summary><h3>C. Profil Keamanan UTM: Web Filter, App Control, dan IPS</h3></summary>
<p><em>Penerapan profil inspeksi terpadu untuk melindungi trafik pengguna korporat (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan profil keamanan Web Filter, Application Control, Antivirus, dan IPS pada kebijakan keluar menuju internet. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembatasan kategori situs berisiko tinggi menggunakan Web Filter</li>
<li>Pengendalian aplikasi chat, streaming, dan file sharing lewat App Control</li>
<li>Pemilihan mode flow-based vs proxy-based inspection sesuai kebutuhan fitur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Unified Threat Management (UTM) memadukan berbagai mesin pemeriksaan keamanan dalam satu kebijakan firewall sehingga administrator tidak perlu memasang banyak perangkat terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih penggunaan RAM antara mode proxy-based dan flow-based melalui S_ram = RAM_proxy - RAM_flow.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada unit gateway menengah dengan ribuan sesi konkuren, inspeksi proxy-based mengonsumsi 3.200 MiB RAM sementara flow-based mengonsumsi 1.920 MiB RAM. Penghematan memori mode flow-based adalah 3.200 - 1.920 = 1.280 MiB (40,00%). Latihan: Hitung penghematan RAM dalam MiB dan persen bila proxy memakai 4.000 MiB dan flow memakai 2.600 MiB.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rincian biaya langganan bundle UTM komersial.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep NGFW dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan inspeksi penuh antivirus pada trafik backup data internal berukuran ratusan gigabyte.</p>
</details>

<details open><summary><h3>D. SSL/TLS Deep Inspection dan Manajemen Sertifikat CA</h3></summary>
<p><em>Menangani visibilitas trafik terenkripsi HTTPS secara etis dan aman (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami perbedaan Certificate Inspection dan Deep Inspection serta syarat distribusi sertifikat CA internal ke perangkat klien. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Certificate Inspection hanya membaca SNI dan sertifikat server tanpa mendekripsi isi</li>
<li>Deep Inspection mendekripsi payload HTTPS untuk mendeteksi malware tersembunyi</li>
<li>Daftar pengecualian wajib bagi layanan perbankan, kesehatan, dan aplikasi privat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SSL/TLS Deep Inspection memungkinkan firewall memeriksa isi lalu lintas terenkripsi dengan bertindak sebagai otoritas sertifikat perantara yang dipercaya oleh perangkat pengguna di jaringan perusahaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase trafik web yang kini terenkripsi bila dari total volume diukur rasio HTTPS: P_enc = (V_https / V_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 800 GB trafik web harian perusahaan, sebanyak 736 GB menggunakan HTTPS/TLS. Proporsi trafik terenkripsi adalah (736 / 800) x 100% = 92,00%, sehingga tanpa inspeksi TLS sebagian besar payload tidak terlihat oleh IPS tradisional. Latihan: Hitung persentase trafik terenkripsi apabila 540 GB dari 600 GB trafik web adalah HTTPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek hukum privasi karyawan secara detail.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi penerapan proxy firewall pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan Deep Inspection sebelum sertifikat CA firewall terpasang di perangkat klien sehingga muncul peringatan keamanan browser.</p>
</details>

<details open><summary><h3>E. SD-WAN Dasar, Health Check SLA, dan High Availability FGCP</h3></summary>
<p><em>Pemilihan jalur WAN cerdas berdasarkan latensi serta redundansi perangkat aktif-pasif (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi aturan SD-WAN sederhana berbasis metrik latensi/packet loss serta memahami konsep klaster FortiGate Clustering Protocol (FGCP). Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Performance SLA health check untuk memantau kualitas masing-masing link ISP</li>
<li>Pengalihan otomatis trafik video/ERP ke link dengan jitter terendah</li>
<li>Mode HA Active-Passive dengan sinkronisasi sesi antar unit identik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SD-WAN pada firewall enterprise memantau kualitas beberapa koneksi internet secara waktu nyata lalu mengarahkan trafik aplikasi kritis melalui jalur terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih latensi yang dihemat melalui pemilihan jalur SD-WAN: L_hemat = L_link1 - L_link2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ISP A mengalami lonjakan latensi 145 ms saat jam sibuk sementara ISP B stabil di 28 ms, aturan SD-WAN memindahkan trafik rapat video sehingga memangkas latensi sebesar 145 - 28 = 117 ms. Latihan: Hitung penghematan latensi jika trafik berpindah dari jalur 110 ms ke jalur 24 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas SD-WAN overlay BGP berskala ratusan cabang.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok firewall sebelum berpindah ke teknologi VPN pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memasangkan dua unit firewall berbeda model perangkat keras dalam satu klaster HA aktif-pasif.</p>
</details>

</details>

<details open><summary><h2>Bab 9: Fondasi Virtual Private Network (VPN) dan Tunneling</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan konsep tunneling, enkapsulasi paket, pemilihan arsitektur Site-to-Site versus Remote Access, serta perencanaan MTU.</p>

<details open><summary><h3>A. Konsep Tunneling, Enkapsulasi, dan Overhead MTU</h3></summary>
<p><em>Menghitung ukuran payload maksimum agar tidak terjadi fragmentasi paket VPN (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pengaruh overhead header enkapsulasi VPN terhadap Maximum Transmission Unit (MTU) dan Maximum Segment Size (MSS). Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur header tambahan pada paket VPN (outer IP, UDP/ESP, IV, tag autentikasi)</li>
<li>Dampak fragmentasi paket terhadap penurunan throughput dan lonjakan CPU</li>
<li>Penerapan TCP MSS clamping untuk memastikan koneksi HTTP/HTTPS lancar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tunneling VPN membungkus paket IP asli di dalam header protokol luar yang terenkripsi sehingga data internal dapat melintasi jaringan publik tanpa terbuka isinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ukuran payload TCP maksimum (MSS) melalui MSS = MTU_link - Overhead_vpn - Header_ip_tcp.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada link Ethernet MTU 1.500 byte, bila overhead tunnel VPN adalah 60 byte dan header IP+TCP inner adalah 40 byte, maka MSS aman adalah 1.500 - 60 - 40 = 1.400 byte. Latihan: Hitung MSS aman apabila MTU link 1.492 byte (PPPoE), overhead VPN 80 byte, dan header IP+TCP 40 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail format byte header masing-masing cipher (dibahas di Bab 10-13).</p>
<h4>Keterkaitan</h4>
<p>Berlaku untuk seluruh teknologi VPN: IPSec, OpenVPN, dan WireGuard.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan MSS standar 1.460 pada jalur VPN sehingga halaman web tertentu macet saat memuat konten besar.</p>
</details>

<details open><summary><h3>B. Topologi Site-to-Site VPN vs Remote Access VPN</h3></summary>
<p><em>Pemilihan arsitektur konektivitas kantor cabang dibandingkan pekerja jarak jauh (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kebutuhan teknis antara VPN penghubung antar kantor (site-to-site) dengan akses karyawan jarak jauh (remote access). Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Site-to-Site menghubungkan subnet LAN cabang ke datacenter secara permanen</li>
<li>Remote Access melayani perangkat individu laptop/ponsel dengan autentikasi pengguna</li>
<li>Skalabilitas topologi Hub-and-Spoke versus Full Mesh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Topologi VPN Hub-and-Spoke mengarahkan semua cabang menuju satu pusat utama agar jumlah tunnel terkendali, sedangkan Full Mesh menghubungkan setiap pasangan cabang secara langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah tunnel yang dibutuhkan Full Mesh melalui T_mesh = (N x (N - 1)) / 2 dibanding Hub-and-Spoke T_hub = N - 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 10 lokasi kantor, topologi Full Mesh memerlukan (10 x 9) / 2 = 45 tunnel, sedangkan Hub-and-Spoke hanya memerlukan 10 - 1 = 9 tunnel (hemat 36 tunnel). Latihan: Hitung selisih jumlah tunnel antara Full Mesh dan Hub-and-Spoke untuk 12 lokasi kantor.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas MPLS layer 3 milik operator telekomunikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan desain interkoneksi cabang Indonesia pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Full Mesh pada puluhan cabang kecil sehingga biaya manajemen kunci dan routing membengkak.</p>
</details>

<details open><summary><h3>C. Split Tunneling vs Full Tunneling untuk Remote Work</h3></summary>
<p><em>Menyeimbangkan performa bandwidth pusat dengan kontrol keamanan lalu lintas internet (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi konsekuensi keamanan dan kebutuhan bandwidth pusat antara mode split tunneling dan full tunneling. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Full tunneling mengalirkan seluruh trafik karyawan (termasuk browsing umum) lewat kantor</li>
<li>Split tunneling hanya melewatkan trafik aplikasi internal melalui terowongan VPN</li>
<li>Pertimbangan kepatuhan keamanan endpoint pada mode split tunneling</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Split tunneling mengarahkan trafik tujuan subnet perusahaan masuk ke terowongan VPN sementara trafik internet publik langsung keluar melalui koneksi lokal pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan bandwidth pusat bila menerapkan split tunneling melalui B_hemat = B_total x P_publik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 200 pekerja jarak jauh masing-masing menggunakan rata-rata 4 Mbps (total 800 Mbps), dan 70% merupakan trafik rapat/video publik, penerapan split tunneling memangkas beban gateway kantor sebesar 800 x 0,70 = 560 Mbps. Latihan: Hitung bandwidth gateway kantor yang dihemat untuk 150 pekerja bertrafik 3 Mbps dengan porsi trafik publik 65%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas produk SASE/SSE komersial berbasis cloud.</p>
<h4>Keterkaitan</h4>
<p>Relevan bagi implementasi kerja jarak jauh pada Bab 12 dan Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh trafik streaming video karyawan lewat VPN kantor sehingga link datacenter jenuh.</p>
</details>

<details open><summary><h3>D. Autentikasi VPN: PSK, Sertifikat PKI, dan MFA</h3></summary>
<p><em>Peningkatan jaminan identitas pengguna dan perangkat sebelum tunnel terbentuk (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih mekanisme autentikasi VPN yang tepat dari Pre-Shared Key hingga autentikasi dua faktor berbasis sertifikat dan TOTP. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Risiko penggunaan PSK statis bersama pada banyak perangkat</li>
<li>Keunggulan sertifikat X.509 yang dapat dicabut (CRL) per perangkat</li>
<li>Kewajiban MFA bagi seluruh akses remote pengguna akhir</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Multi-Factor Authentication (MFA) menambahkan faktor verifikasi kedua seperti kode waktu (TOTP) atau notifikasi push selain kata sandi agar kebocoran kredensial tidak langsung membuka akses jaringan internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi rasio reduksi risiko pengambilalihan akun apabila MFA aktif melalui metrik perbandingan skenario risiko.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika peluang kebocoran kata sandi pengguna dalam setahun diasumsikan 0,04 (4%) dan peluang kompromi faktor kedua independen 0,01 (1%), maka peluang akses tidak sah berhasil turun menjadi 0,04 x 0,01 = 0,0004 (0,04%), atau turun 99,00%. Latihan: Hitung peluang akses berhasil bila peluang bocor sandi 0,05 dan faktor kedua 0,02.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur FIDO2 hardware key secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada konfigurasi OpenVPN (Bab 12) dan akses Remote Work (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan karyawan mengakses VPN perusahaan hanya dengan username dan password statis tanpa MFA.</p>
</details>

<details open><summary><h3>E. Perbandingan Ringkas Protokol: IPSec vs OpenVPN vs WireGuard</h3></summary>
<p><em>Menentukan protokol VPN paling sesuai berdasarkan throughput, latensi, dan kompatibilitas (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan karakteristik teknis ketiga protokol VPN utama untuk mendukung keputusan arsitektur yang tepat. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>IPSec sebagai standar industri lintas vendor router/firewall hardware</li>
<li>OpenVPN fleksibel di atas TCP/UDP 443 untuk melewati jaringan terbatas</li>
<li>WireGuard minimalis dengan kriptografi modern dan throughput kernel tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan protokol VPN mempertimbangkan kesesuaian vendor, kemampuan menembus NAT/firewall ketat, efisiensi CPU pada perangkat keras, serta kemudahan audit kode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi kode audit relatif berdasarkan ukuran baris kode (LoC) melalui R_loc = LoC_lama / LoC_baru.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebagai gambaran arsitektur, implementasi WireGuard sekitar 4.000 baris kode dibandingkan protokol VPN tradisional yang dapat melampaui 100.000 baris kode; rasio kesederhanaannya adalah 100.000 / 4.000 = 25 kali lebih ringkas untuk diaudit. Latihan: Hitung rasio ukuran kode apabila suatu implementasi 80.000 baris dibandingkan dengan implementasi 4.000 baris.</p>
<h4>Batas Cakupan</h4>
<p>Detail teknis tiap protokol dibahas mendalam pada Bab 10 sampai Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta navigasi untuk keempat bab VPN berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Memilih OpenVPN TCP di atas koneksi internet dengan packet loss tinggi yang memicu efek TCP meltdown.</p>
</details>

</details>

<details open><summary><h2>Bab 10: Protokol VPN IPSec: IKEv2, ESP, dan Kriptografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme negosiasi IPSec, perbedaan protokol AH dan ESP, mode Tunnel versus Transport, serta pemilihan cipher Suite B.</p>

<details open><summary><h3>A. Arsitektur IPSec: Security Association (SA) dan SPI</h3></summary>
<p><em>Identifikasi sesi enkripsi searah di dalam tabel basis data SAD dan SPD (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran Security Policy Database (SPD) dan Security Association Database (SAD) dalam membentuk koneksi IPSec. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>SA bersifat satu arah sehingga komunikasi dua arah memerlukan sepasang SA</li>
<li>Security Parameter Index (SPI) sebagai pengenal unik paket IPSec</li>
<li>Pemisahan antara kebijakan lalu lintas (SPD) dan parameter kunci aktif (SAD)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Security Association (SA) adalah kontrak keamanan satu arah antara dua peer VPN yang menetapkan algoritma enkripsi, kunci sesi, dan masa berlaku koneksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total jumlah SA aktif yang dibutuhkan untuk N tunnel dua arah melalui SA_total = 2 x N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah firewall pusat melayani 25 tunnel site-to-site dua arah ke cabang menggunakan IPSec ESP. Karena setiap tunnel membutuhkan satu SA masuk dan satu SA keluar, total SA ESP aktif adalah 2 x 25 = 50 SA. Latihan: Hitung total SA ESP aktif jika terdapat 40 tunnel dua arah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi baris perintah vendor router spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi negosiasi IKEv2 pada Subbab 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu pasangan kunci dapat dipakai selamanya tanpa mengatur batas masa hidup (lifetime) SA.</p>
</details>

<details open><summary><h3>B. Perbandingan Mode Transport vs Tunnel serta AH vs ESP</h3></summary>
<p><em>Memilih enkapsulasi ESP mode Tunnel untuk komunikasi antar jaringan cabang (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan proteksi AH (tanpa enkripsi) dengan ESP (enkripsi + integritas) serta mode Transport dengan mode Tunnel. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>AH hanya melindungi integritas header dan payload tetapi tidak mengenkripsi isi</li>
<li>ESP mengenkripsi payload sekaligus memberikan autentikasi integritas</li>
<li>Mode Tunnel membungkus seluruh paket IP asli agar IP privat tidak terlihat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mode Tunnel IPSec dengan Encapsulating Security Payload (ESP) mengenkripsi keseluruhan paket IP asli beserta isinya lalu menambahkan header IP luar baru untuk perutean antar gateway.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase overhead ukuran paket ESP AES-CBC untuk payload tertentu melalui O_pct = (B_oh / B_payload) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada paket suara VoIP kecil berukuran 160 byte, tambahan overhead tunnel ESP sekitar 72 byte menghasilkan rasio overhead (72 / 160) x 100% = 45,00%. Latihan: Hitung persentase overhead bila overhead ESP 68 byte diterapkan pada paket data 1.360 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma enkripsi kuno seperti DES-CBC.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan perencanaan MTU pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan AH pada jalur yang melewati perangkat NAT sehingga validasi integritas selalu gagal.</p>
</details>

<details open><summary><h3>C. Mekanisme Negosiasi IKEv2 vs IKEv1</h3></summary>
<p><em>Efisiensi pertukaran kunci empat pesan pada IKEv2 dan dukungan MOBIKE (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keunggulan protokol negosiasi IKEv2 dibandingkan IKEv1 dari segi keamanan, jumlah pesan, dan ketahanan NAT. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>IKEv2 hanya memerlukan 4 pesan (IKE_SA_INIT dan IKE_AUTH) untuk membentuk tunnel</li>
<li>Dukungan bawaan NAT Traversal (UDP 4500) dan Dead Peer Detection</li>
<li>Ekstensi MOBIKE untuk perpindahan jaringan Wi-Fi ke seluler secara mulus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Internet Key Exchange versi 2 (IKEv2) adalah protokol standar untuk menegosiasikan parameter keamanan dan kunci sesi IPSec secara cepat, tahan DoS, dan lebih sederhana dibanding IKEv1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan waktu setup tunnel dengan mengurangi round-trip time melalui T_hemat = (RTT_v1 - RTT_v2) x RTT_ms.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika IKEv1 Main Mode memerlukan 4,5 RTT dan IKEv2 memerlukan 2 RTT pada tautan berlatensi 40 ms per RTT, waktu negosiasi turun dari 180 ms menjadi 80 ms (hemat 100 ms atau 55,56%). Latihan: Hitung penghematan waktu negosiasi jika RTT bernilai 60 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas autentikasi EAP-SIM untuk jaringan seluler operator.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada konfigurasi Site-to-Site Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan IKEv1 Aggressive Mode dengan PSK lemah yang rentan terhadap serangan brute force offline.</p>
</details>

<details open><summary><h3>D. Pemilihan Cipher Suite, Diffie-Hellman Group, dan PFS</h3></summary>
<p><em>Menstandarkan AES-256-GCM, SHA-256, dan DH Group 19/20 sesuai praktik modern (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kombinasi algoritma enkripsi, hash, dan grup Diffie-Hellman yang aman dan kompatibel di kedua ujung tunnel. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enkripsi terautentikasi (AEAD) seperti AES-GCM menggabungkan kerahasiaan dan integritas</li>
<li>Penghentian penggunaan grup DH lemah (Group 1, 2, 5) dan SHA-1</li>
<li>Aktivasi Perfect Forward Secrecy (PFS) saat rekeying Phase 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perfect Forward Secrecy (PFS) memastikan kunci sesi baru dihasilkan secara independen melalui pertukaran Diffie-Hellman segar sehingga kebocoran satu kunci tidak membuka rekaman trafik masa lalu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung frekuensi rekeying Phase 2 dalam 24 jam melalui N_rekey = 86.400 / T_life.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila lifetime SA Phase 2 disetel 3.600 detik (1 jam), maka kedua ujung firewall melakukan rekeying sebanyak 86.400 / 3.600 = 24 kali dalam sehari. Latihan: Hitung jumlah rekeying harian bila lifetime SA disetel 1.800 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas algoritma pascakuantum eksperimental.</p>
<h4>Keterkaitan</h4>
<p>Menguatkan kepatuhan keamanan pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan parameter Phase 1 atau Phase 2 yang berbeda satu nilai pun antara kantor pusat dan cabang sehingga negosiasi macet.</p>
</details>

<details open><summary><h3>E. Dead Peer Detection (DPD) dan NAT Traversal (NAT-T)</h3></summary>
<p><em>Menjaga keandalan tunnel melewati perangkat modem ISP yang menerapkan NAT (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi Dead Peer Detection untuk membersihkan sesi mati dan memahami pembungkusan ESP di dalam UDP port 4500. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme keepalive DPD untuk mendeteksi peer cabang yang putus mendadak</li>
<li>Peran UDP port 500 untuk negosiasi awal dan UDP port 4500 untuk NAT-T</li>
<li>Pengaturan interval dan retry DPD agar tidak memicu reset palsu saat latensi tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>NAT Traversal (NAT-T) membungkus paket IPSec ESP di dalam header UDP port 4500 agar paket terenkripsi dapat melewati router NAT tanpa merusak checksum atau identitas sesi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total waktu deteksi peer mati DPD melalui T_dpd = N_retry x T_interval.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika interval pemeriksaan DPD adalah 10 detik dengan batas 3 kali percobaan tanpa balasan, tunnel dianggap mati setelah 3 x 10 = 30 detik. Latihan: Hitung waktu deteksi mati DPD jika interval disetel 15 detik dengan 4 kali percobaan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas troubleshooting packet capture mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan implementasi praktis IPSec pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memblokir UDP port 4500 pada firewall hulu sehingga koneksi IPSec di balik NAT gagal meneruskan data.</p>
</details>

<details open><summary><h3>F. Fragmentasi Paket IKEv2 dan Pengukuran MTU Jalur IPSec</h3></summary>
<p><em>Mencegah kegagalan negosiasi sertifikat besar akibat pemotongan paket UDP (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan dukungan IKEv2 fragmentation agar pertukaran sertifikat X.509 berukuran besar tidak terjatuh oleh router perantara. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukuran pesan IKE_AUTH dengan sertifikat sering melampaui MTU 1.500 byte</li>
<li>Keunggulan IKEv2 fragmentation dibanding fragmentasi IP lapisan 3</li>
<li>Pengujian MTU jalur memakai perintah ping DF-bit sebelum aktivasi produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fragmentasi IKEv2 memecah pesan kontrol berukuran besar di tingkat protokol IKE sendiri sehingga tidak mudah dibuang oleh firewall ISP yang menolak fragmen IP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah fragmen IKEv2 yang diperlukan untuk mengirim sertifikat berukuran B_cert pada batas fragmen B_frag melalui N_frag = ceil(B_cert / B_frag).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pesan IKE_AUTH memuat rantai sertifikat sebesar 3.400 byte dan batas fragmen aman ditetapkan 1.280 byte, dibutuhkan ceil(3.400 / 1.280) = 3 fragmen IKE. Latihan: Hitung jumlah fragmen yang diperlukan untuk pesan 4.200 byte dengan batas fragmen 1.200 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi sertifikat wildcard publik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi stabilitas negosiasi IPSec sebelum masuk ke Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mengira masalah tunnel gagal UP selalu disebabkan PSK salah padahal sertifikat terpotong di tengah jalan.</p>
</details>

</details>

<details open><summary><h2>Bab 11: Implementasi Site-to-Site IPSec: Policy-Based vs Route-Based</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan VPN IPSec berbasis kebijakan dan berbasis antarmuka rute (VTI), termasuk pemanfaatan protokol routing dinamis di atas tunnel.</p>

<details open><summary><h3>A. Policy-Based IPSec dan Traffic Selector (Phase 2)</h3></summary>
<p><em>Penentuan subnet sumber dan tujuan yang dienkripsi melalui daftar kebijakan statis (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kerja traffic selector pada IPSec policy-based beserta batasannya saat jumlah subnet cabang berkembang pesat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencocokan tepat antara subnet lokal dan subnet remote di kedua sisi</li>
<li>Keterbatasan tidak adanya antarmuka virtual untuk routing dinamis</li>
<li>Penggunaan praktis pada interkoneksi dua lokasi sederhana</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Policy-based IPSec mengaitkan trafik ke dalam terowongan terenkripsi berdasarkan daftar pasangan subnet (traffic selector) statis alih-alih tabel routing IP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total pasangan traffic selector Phase 2 untuk menghubungkan dua lokasi melalui P = N_lokal x N_remote.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kantor pusat memiliki 6 subnet VLAN internal dan cabang memiliki 4 subnet LAN, pendekatan policy-based membutuhkan 6 x 4 = 24 pasangan traffic selector Phase 2. Latihan: Hitung jumlah pasangan traffic selector bila pusat memiliki 8 subnet dan cabang 5 subnet.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi spesifik perangkat Cisco IOS lama.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan negosiasi IPSec di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan satu subnet baru di cabang tanpa memperbarui Phase 2 selector di pusat sehingga trafik gagal terenkripsi.</p>
</details>

<details open><summary><h3>B. Route-Based IPSec dengan Virtual Tunnel Interface (VTI)</h3></summary>
<p><em>Fleksibilitas perutean trafik memakai antarmuka virtual dan route table standar (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tunnel IPSec berbasis rute menggunakan Virtual Tunnel Interface (VTI) dengan selector universal 0.0.0.0/0. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Seluruh pemilihan trafik dikendalikan lewat tabel routing statis atau dinamis</li>
<li>Kemudahan menerapkan PBR, failover ganda, dan aturan firewall per antarmuka VTI</li>
<li>Dukungan lintas platform pfSense, FortiGate, dan router Linux modern</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Route-based IPSec membentuk sebuah antarmuka virtual titik-ke-titik (VTI) sehingga router dapat mengarahkan subnet mana pun ke dalam tunnel hanya dengan mengubah tabel routing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan entri Phase 2 dari policy-based ke route-based melalui E_hemat = (N_lokal x N_remote) - 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada interkoneksi pusat (6 subnet) dan cabang (4 subnet), route-based VTI hanya memerlukan 1 SA universal dibanding 24 SA policy-based, menghemat 24 - 1 = 23 entri Phase 2. Latihan: Hitung jumlah entri Phase 2 yang dihemat apabila pusat memiliki 10 subnet dan cabang 6 subnet.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tunneling GRE/IPSec bertingkat secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah manajemen routing dinamis pada Subbab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan rute default ke antarmuka VTI tanpa mengecualikan IP publik peer remote sehingga tunnel terputus berulang.</p>
</details>

<details open><summary><h3>C. Routing Dinamis OSPF/BGP di Atas Tunnel IPSec</h3></summary>
<p><em>Otomatisasi pertukaran rute cabang dan pengalihan jalur cadangan seketika (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keuntungan menggabungkan antarmuka VTI dengan protokol routing dinamis untuk failover multi-ISP otomatis. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertukaran prefiks subnet antar cabang tanpa konfigurasi rute statis berulang</li>
<li>Deteksi jalur putus dengan timer Hello/Dead atau BFD</li>
<li>Pencegahan loop rute antara jalur MPLS utama dan VPN cadangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Routing dinamis di atas VTI memungkinkan firewall mempelajari perubahan topologi cabang secara otomatis dan memindahkan trafik ke jalur VPN cadangan ketika link utama terganggu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu konvergensi failover OSPF default dibandingkan BFD melalui T_hemat = T_ospf - T_bfd.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika dead interval OSPF default 40 detik sedangkan BFD mendeteksi putus dalam 1,5 detik, waktu pemulihan jalur terpangkas sebesar 40 - 1,5 = 38,5 detik. Latihan: Hitung selisih waktu pemulihan bila timeout routing lama 30 detik dan timer baru 2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tuning atribut BGP AS-Path prepending mendalam.</p>
<h4>Keterkaitan</h4>
<p>Terkait erat dengan konsep redundansi WAN Bab 6 dan Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menerapkan prefix-list atau route filter sehingga satu cabang salah menyiarkan rute default ke seluruh perusahaan.</p>
</details>

<details open><summary><h3>D. Penanganan IP WAN Dinamis pada Cabang (IKE ID &amp; FQDN)</h3></summary>
<p><em>Koneksi aman kantor cabang kecil tanpa biaya IP publik statis (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan IPSec mode responder/dial-up pada pusat agar cabang dengan IP publik dinamis tetap dapat terhubung aman. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan FQDN atau DDNS sebagai identitas peer IKEv2</li>
<li>Autentikasi kuat memakai sertifikat perangkat atau PSK unik per cabang</li>
<li>Konfigurasi dial-up server di pusat dengan subnet pool khusus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dial-up IPSec memungkinkan kantor pusat bertindak sebagai penerima koneksi dari cabang yang memiliki alamat IP publik berubah-ubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung potensi penghematan biaya tahunan memakai IP dinamis untuk N cabang melalui B_hemat = N x (C_statis - C_dinamis) x 12.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika selisih sewa IP publik statis dibandingkan paket broadband dinamis adalah Rp250.000 per bulan per cabang, maka untuk 12 cabang perusahaan menghemat 12 x 250.000 x 12 = Rp36.000.000 per tahun. Latihan: Hitung penghematan tahunan untuk 8 cabang dengan selisih biaya Rp300.000 per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku bila cabang tidak terkurung di belakang CGNAT tanpa port forwarding.</p>
<h4>Keterkaitan</h4>
<p>Mendukung desain jaringan cabang retail di Indonesia pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memakai PSK identik untuk semua cabang dial-up sehingga kebocoran satu lokasi membahayakan seluruh cabang.</p>
</details>

<details open><summary><h3>E. Diagnostik dan Monitoring Kesehatan Tunnel IPSec</h3></summary>
<p><em>Pemantauan status Phase 1/2, counter byte, dan penyebab kegagalan negosiasi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan pemeriksaan status tunnel dan log negosiasi untuk mempercepat diagnosis ketidakcocokan parameter IPSec. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Memeriksa kesesuaian proposal kriptografi, PSK, dan traffic selector</li>
<li>Pemantauan trafik masuk/keluar SA untuk memastikan tunnel tidak sekadar UP kosong</li>
<li>Integrasi status up/down tunnel ke Zabbix melalui SNMP atau trap</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi kesehatan IPSec memastikan kedua Security Association tidak hanya berstatus terhubung secara kontrol, melainkan juga benar-benar mengalirkan paket data dua arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio ketersediaan tunnel VPN dalam bulan 30 hari melalui A_vpn = ((43.200 - D_menit) / 43.200) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama satu bulan (43.200 menit), sebuah tunnel cabang sempat terputus total selama 21,6 menit akibat gangguan ISP lokal. Tingkat ketersediaan tunnel adalah ((43.200 - 21,6) / 43.200) x 100% = 99,95%. Latihan: Hitung ketersediaan tunnel dalam persen bila total downtime bulanan 43,2 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas packet tracing kernel mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan operasional VPN dengan monitoring Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek status Phase 1 UP tanpa menguji ping/trafik aplikasi melintasi tunnel Phase 2.</p>
</details>

</details>

<details open><summary><h2>Bab 12: VPN Fleksibel: OpenVPN Berbasis TLS dan PKI</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu arsitektur OpenVPN berbasis SSL/TLS, pembangunan Public Key Infrastructure (PKI), pemilihan UDP vs TCP, serta akses jarak jauh karyawan.</p>

<details open><summary><h3>A. Arsitektur OpenVPN: Mode TUN (Routing) vs TAP (Bridging)</h3></summary>
<p><em>Pemilihan antarmuka virtual layer 3 TUN yang efisien dibandingkan layer 2 TAP (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan cara kerja mode TUN (layer 3 routed) dan TAP (layer 2 bridged) untuk memilih opsi paling skalabel pada VPN perusahaan. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode TUN hanya meneruskan paket IP sehingga hemat bandwidth dan bebas broadcast</li>
<li>Mode TAP meneruskan seluruh frame Ethernet untuk kebutuhan protokol non-IP khusus</li>
<li>Rekomendasi default mode TUN untuk remote work maupun site-to-site</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>OpenVPN adalah solusi VPN sumber terbuka fleksibel yang membangun terowongan terenkripsi berbasis pustaka SSL/TLS melalui antarmuka jaringan virtual TUN atau TAP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi penghematan header layer 2 pada mode TUN vs TAP melalui S_oh = B_eth_hdr x N_pps x 8.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu tunnel membawa 5.000 paket per detik (PPS), header Ethernet tambahan 14 byte pada mode TAP menambah beban sebesar 14 x 5.000 x 8 = 560.000 bps (0,56 Mbps) dibandingkan mode TUN. Latihan: Hitung tambahan beban dalam Mbps bila laju paket 12.000 PPS dengan header Ethernet 14 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi paket OS server secara langkah demi langkah.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan fondasi enkapsulasi pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memilih mode TAP untuk ratusan karyawan remote sehingga trafik broadcast ARP memenuhi bandwidth VPN.</p>
</details>

<details open><summary><h3>B. Pilihan Transport OpenVPN: UDP 1194 vs TCP 443</h3></summary>
<p><em>Menghindari efek TCP-over-TCP meltdown sambil tetap mampu melewati firewall ketat (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih protokol transport UDP sebagai standar kinerja tinggi dan memahami kapan TCP port 443 dibutuhkan sebagai jalur cadangan. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>UDP memberikan throughput tinggi dan latensi stabil pada jaringan lossy</li>
<li>Risiko TCP meltdown akibat mekanisme retransmisi ganda saat packet loss tinggi</li>
<li>Penggunaan TCP 443 hanya untuk melewati Wi-Fi publik/hotel yang memblokir UDP</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TCP meltdown terjadi ketika protokol transport VPN berbasis TCP dan aplikasi TCP di dalamnya sama-sama melakukan retransmisi ulang secara bertabrakan saat terjadi kehilangan paket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perbandingan beban transmisi ganda sederhana bila paket hilang 5% (ilustrasi dampak retransmisi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada koneksi UDP, kehilangan 5% paket hanya diulang satu kali oleh lapisan TCP dalam tunnel (total trafik sekitar 1,05x). Pada TCP-over-TCP, lonjakan timeout dapat menurunkan throughput efektif hingga 50% atau lebih dibanding UDP. Jika kapasitas jalur 100 Mbps, penurunan 50% menyisakan sekitar 50 Mbps. Latihan: Hitung sisa throughput efektif bila kapasitas 80 Mbps turun sebesar 45%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas modifikasi algoritma congestion control kernel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi panduan pemilihan protokol Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan seluruh tunnel site-to-site permanen di atas OpenVPN TCP sehingga performa turun drastis saat ISP berfluktuasi.</p>
</details>

<details open><summary><h3>C. Pembangunan PKI Internal dan Sertifikat X.509 dengan Easy-RSA</h3></summary>
<p><em>Penerbitan CA, sertifikat server/klien unik, dan pencabutan akses melalui CRL (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang siklus hidup sertifikat X.509 di OpenVPN menggunakan Certificate Authority internal agar setiap perangkat memiliki identitas unik. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyimpanan kunci privat CA secara offline di luar server VPN produksi</li>
<li>Penerbitan sertifikat unik per pengguna beserta masa berlaku terjadwal</li>
<li>Pencabutan akses cepat menggunakan Certificate Revocation List (CRL)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Public Key Infrastructure (PKI) memungkinkan OpenVPN memverifikasi keaslian identitas server dan setiap klien secara kriptografis serta mencabut akses satu perangkat tanpa mengganti kunci pengguna lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pengurangan waktu pencabutan akses satu karyawan melalui T_turun = ((T_lama - T_baru) / T_lama) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika penggantian kunci bersama (shared key) pada 50 pengguna memakan waktu 120 menit, sedangkan pencabutan satu sertifikat via CRL hanya butuh 3 menit, waktu respons berkurang sebesar ((120 - 3) / 120) x 100% = 97,50%. Latihan: Hitung persentase pengurangan waktu bila penggantian manual 80 menit dibandingkan CRL 4 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas CA komersial publik untuk HTTPS web.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan autentikasi berbasis sertifikat dari Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kunci privat ca.key di direktori yang sama dengan server OpenVPN yang terhubung ke internet.</p>
</details>

<details open><summary><h3>D. Penguatan Keamanan OpenVPN: tls-crypt, Data Ciphers, dan Hardening</h3></summary>
<p><em>Menyembunyikan handshake TLS dari pemindai port dan membuang cipher lemah (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan direktif tls-crypt serta membatasi negotiation data-ciphers ke AES-256-GCM atau ChaCha20-Poly1305. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tls-auth (autentikasi) vs tls-crypt (autentikasi + enkripsi paket kontrol)</li>
<li>Menonaktifkan kompresi LZO/LZ4 untuk mencegah serangan sisi-saluran VORACLE</li>
<li>Menjalankan proses daemon OpenVPN dengan user/group tanpa hak root</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Direktif tls-crypt menambahkan lapisan enkripsi dan autentikasi simetris pada paket kontrol awal OpenVPN sehingga pemindai internet tidak dapat mendeteksi layanan VPN yang aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung overhead ukuran tambahan tls-crypt terhadap paket handshake awal melalui P_oh = (B_tag / B_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika paket kontrol awal berukuran 120 byte dan tambahan header serta tag autentikasi tls-crypt adalah 48 byte, kenaikan ukuran paket handshake awal adalah (48 / 120) x 100% = 40,00%, namun tidak menambah beban pada aliran paket data sesudah sesi terbentuk. Latihan: Hitung persentase overhead handshake bila paket awal 160 byte dan tambahan tls-crypt 48 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rincian serangan kriptanalisis kompresi HTTP.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip hardening pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Tetap mengaktifkan comp-lzo karena menyalin template konfigurasi lama sehingga membuka risiko kebocoran data.</p>
</details>

<details open><summary><h3>E. Penerapan Akses Remote Work: Push Routes, DNS, dan Multi-Factor</h3></summary>
<p><em>Konfigurasi otomatis klien jarak jauh agar hanya mengakses sumber daya berizin (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang dorongan rute (push route), DNS internal, serta pengaitan autentikasi MFA pada server OpenVPN perusahaan. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi push route khusus subnet aplikasi untuk mode split tunneling</li>
<li>Pemberian IP statis melalui client-config-dir (ccd) bagi admin atau vendor</li>
<li>Integrasi autentikasi PAM/LDAP dengan kode TOTP</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Client-config-dir (ccd) di OpenVPN memungkinkan administrator memberikan alamat IP virtual tetap serta aturan rute spesifik kepada pengguna tertentu agar kebijakan firewall dapat diterapkan secara presisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kapasitas alamat IP pool subnet /22 untuk klien remote melalui H_vpn = 2^(32 - 22) - 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Subnet virtual /22 menyediakan 2^10 - 2 = 1.022 alamat host yang dapat dibagikan kepada klien remote (dengan topologi subnet modern). Latihan: Hitung jumlah host usable pada pool subnet OpenVPN /23 dengan topologi subnet.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip deployment installer MDM Windows/macOS.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar skenario kerja jarak jauh di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan klien OpenVPN mengakses seluruh subnet LAN kantor tanpa filter firewall berdasarkan grup pengguna.</p>
</details>

</details>

<details open><summary><h2>Bab 13: VPN Modern: WireGuard Berbasis Kernel dan Kriptografi Ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur WireGuard yang bekerja di ruang kernel, konsep Cryptokey Routing, pertukaran kunci Noise, serta skalabilitas performa.</p>

<details open><summary><h3>A. Arsitektur WireGuard: Kesederhanaan Kode dan Kinerja Kernel</h3></summary>
<p><em>Desain VPN modern tanpa state rumit dengan jejak kode sekitar 4.000 baris (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami keunggulan arsitektur WireGuard yang berjalan langsung di kernel Linux menggunakan kriptografi modern tetap. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak ada negosiasi cipher suit rumit sehingga mencegah serangan downgrade</li>
<li>Eksekusi langsung di kernel space menghindari context switching user-kernel</li>
<li>Pengurangan konsumsi baterai pada perangkat mobile melalui desain silent/stateless</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>WireGuard adalah protokol VPN modern yang memetakan kunci publik ke alamat IP internal di dalam kernel sehingga mencapai latensi sangat rendah dan throughput tinggi dengan kode yang ringkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi penghematan perpindahan konteks (context switch) CPU bila pemrosesan sepenuhnya di kernel melalui rasio pemrosesan paket.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan OpenVPN user-space memerlukan 2 context switch per paket sedangkan WireGuard kernel-space 0 context switch per paket. Pada laju 50.000 PPS, WireGuard menghindari 2 x 50.000 = 100.000 context switch per detik. Latihan: Hitung jumlah context switch yang dihindari per detik pada laju 75.000 PPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas detail implementasi wireguard-go user-space.</p>
<h4>Keterkaitan</h4>
<p>Memperluas perbandingan protokol dari Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira WireGuard memiliki fitur autentikasi username/password dan push route bawaan seperti OpenVPN.</p>
</details>

<details open><summary><h3>B. Primitive Kriptografi WireGuard (ChaCha20, Curve25519, BLAKE2s)</h3></summary>
<p><em>Keamanan opiniated yang menghilangkan kebingungan konfigurasi algoritma (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali sekumpulan algoritma kriptografi tetap pada WireGuard beserta alasan teknis pemilihannya. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Curve25519 untuk pertukaran kunci ECDH cepat dan tahan serangan waktu</li>
<li>ChaCha20-Poly1305 untuk enkripsi terautentikasi cepat bahkan tanpa AES-NI</li>
<li>BLAKE2s untuk hashing cepat dan SipHash24 untuk perlindungan tabel hash</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pendekatan opinionated cryptography pada WireGuard membuang opsi algoritma usang sehingga administrator tidak mungkin secara tidak sengaja memilih cipher lemah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi ukuran overhead paket WireGuard IPv4 standar melalui O_wg = 20 (IP) + 8 (UDP) + 32 (WG header &amp; tag).</p>
<h4>Contoh &amp; latihan</h4>
<p>Total overhead enkapsulasi WireGuard pada IPv4 adalah 20 + 8 + 32 = 60 byte. Pada tautan Ethernet MTU 1.500 byte, MTU antarmuka WireGuard aman adalah 1.500 - 60 = 1.440 byte (sering disetel 1.420 byte untuk margin aman PPPoE). Latihan: Hitung MTU antarmuka WireGuard aman pada jalur IPv6 (header IPv6 = 40 byte) dengan MTU fisik 1.500 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas modifikasi kernel untuk menyisipkan algoritma khusus.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan konsep kriptografi terautentikasi Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah MTU WireGuard menjadi 1.500 byte di atas koneksi internet PPPoE 1.492 byte sehingga paket terpotong.</p>
</details>

<details open><summary><h3>C. Konsep Cryptokey Routing dan Pengaturan AllowedIPs</h3></summary>
<p><em>Pengikatan langsung antara kunci publik peer dengan prefiks IP yang diizinkan (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi pasangan kunci publik/privat dan parameter AllowedIPs agar routing keluar sekaligus penyaringan masuk bekerja presisi. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>AllowedIPs berperan ganda: sebagai tabel routing keluar dan filter ACL sumber masuk</li>
<li>Pencegahan IP spoofing otomatis karena paket ditolak bila IP tidak cocok kunci peer</li>
<li>Pengaturan AllowedIPs = 0.0.0.0/0 untuk mode full tunnel pada perangkat klien</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cryptokey routing adalah mekanisme inti WireGuard yang mengikat setiap kunci publik rekan (peer) dengan daftar prefiks alamat IP yang sah dikirim atau diterima dari peer tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah entri AllowedIPs yang harus unik tanpa tumpang tindih pada server hub melalui total subnet unik cabang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah server hub WireGuard terhubung ke 15 cabang, masing-masing mengelola 2 subnet unik. Total entri prefiks AllowedIPs non-overlapping pada hub adalah 15 x 2 = 30 prefiks. Latihan: Hitung total entri AllowedIPs unik bila 20 cabang masing-masing memiliki 3 subnet terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penggabungan dengan protokol dynamic routing FRR/BIRD.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan pengaturan split vs full tunnel pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menulis AllowedIPs 0.0.0.0/0 pada dua peer berbeda di satu antarmuka yang sama sehingga memicu konflik routing.</p>
</details>

<details open><summary><h3>D. Manajemen Kunci, Pre-Shared Key (PSK), dan Roaming Otomatis</h3></summary>
<p><em>Operasionalisasi rotasi kunci serta keandalan koneksi saat pengguna berpindah jaringan (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola pembuatan pasangan kunci aman, penambahan lapisan PSK pascakuantum opsional, dan pemahaman roaming IP transparan. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembangkitan kunci unik di perangkat masing-masing (privat key tidak pernah dikirim)</li>
<li>Penambahan PresharedKey per pasangan peer untuk pertahanan jangka panjang</li>
<li>Fitur roaming otomatis sehingga tunnel tetap hidup saat pindah dari Wi-Fi ke 4G/5G</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>WireGuard bersifat senyap (stealthy) dan mendukung roaming otomatis: setiap paket terautentikasi terbaru memperbarui alamat endpoint peer tanpa memutus sesi aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ukuran penyimpanan total konfigurasi kunci publik untuk N peer melalui S_kunci = N x 44 byte (Base64).</p>
<h4>Contoh &amp; latihan</h4>
<p>Setiap kunci publik Curve25519 berukuran 32 byte (44 karakter Base64). Untuk mengelola 500 peer karyawan, total penyimpanan daftar kunci publik murni hanya 500 x 44 = 22.000 byte (sekitar 21,5 KiB). Latihan: Hitung ukuran penyimpanan Base64 untuk 1.200 kunci publik peer.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas platform kontrol komersial berbasis WireGuard.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan konektivitas remote pekerja mobile pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin kunci privat yang sama ke beberapa laptop berbeda sehingga fitur identifikasi dan pencabutan peer rusak.</p>
</details>

<details open><summary><h3>E. Benchmark Throughput, PersistentKeepalive, dan Batas NAT</h3></summary>
<p><em>Pengukuran kinerja WireGuard dan penyesuaian keepalive untuk perangkat di balik NAT (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapan PersistentKeepalive diperlukan agar koneksi di balik NAT tetap dapat dijangkau dari sisi pusat. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Default WireGuard diam saat tidak ada trafik (hemat daya dan bandwidth)</li>
<li>Penggunaan PersistentKeepalive = 25 detik hanya pada sisi di balik NAT</li>
<li>Evaluasi performa throughput dan latensi terhadap IPSec dan OpenVPN</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PersistentKeepalive mengirimkan paket UDP kosong kecil secara berkala agar pemetaan port pada router NAT ISP tidak kedaluwarsa saat tunnel sedang sepi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung volume trafik keepalive per bulan per klien bila mengirim 1 paket 96 byte setiap 25 detik: V = (2.592.000 / 25) x 96.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam satu bulan 30 hari (2.592.000 detik), sebuah klien mengirim 103.680 paket keepalive. Dengan perkiraan ukuran total 96 byte per paket, total kuota yang terpakai hanya 103.680 x 96 = 9.953.280 byte atau sekitar 9,49 MiB/bulan. Latihan: Hitung kuota bulanan dalam MiB bila interval keepalive 30 detik dan ukuran paket 96 byte.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas hasil benchmark spesifik chipset router komersial tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok VPN sebelum masuk ke IDS/IPS Snort pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan PersistentKeepalive di kedua sisi (termasuk server publik) padahal hanya diperlukan di sisi belakang NAT.</p>
</details>

</details>

<details open><summary><h2>Bab 14: Sistem Deteksi dan Pencegahan Intrusi (IDS/IPS) dengan Snort</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan konsep IDS pasif versus IPS inline, arsitektur mesin Snort, penempatan sensor pada topologi jaringan, dan strategi manajemen signature.</p>

<details open><summary><h3>A. Perbedaan Arsitektur IDS (Pasif) vs IPS (Inline)</h3></summary>
<p><em>Memilih mode pemantauan deteksi atau pemblokiran aktif sesuai toleransi risiko (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan peran IDS yang menganalisis salinan trafik secara pasif dari IPS yang berdiri di jalur trafik untuk menjatuhkan paket berbahaya. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>IDS menerima salinan trafik lewat SPAN/mirror port atau network TAP tanpa risiko memutus layanan</li>
<li>IPS beroperasi inline sehingga mampu memblokir serangan seketika namun berisiko bottleneck</li>
<li>Pemilihan mekanisme bypass hardware (fail-open vs fail-close) pada IPS</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Intrusion Detection System (IDS) memantau salinan lalu lintas untuk membangkitkan peringatan, sedangkan Intrusion Prevention System (IPS) berada langsung di jalur paket agar dapat menghentikan serangan secara waktu nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tambahan latensi akibat inspeksi IPS inline pada jalur 1 Gbps melalui rasio terhadap latensi dasar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika latensi LAN internal adalah 0,8 ms dan pemrosesan inline IPS menambah 0,6 ms, latensi total menjadi 1,4 ms (kenaikan 75,00%). Untuk aplikasi transaksional sensitif, nilai ini harus diuji sebelum mode IPS diaktifkan penuh. Latihan: Hitung latensi total dan persentase kenaikan bila latensi dasar 1,2 ms dan tambahan IPS 0,3 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi EDR pada perangkat endpoint.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi lapisan firewall stateful pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengaktifkan mode blokir inline pada hari pertama pemasangan tanpa masa pengamatan false positive.</p>
</details>

<details open><summary><h3>B. Arsitektur Internal Snort dan Pipeline Pemrosesan Paket</h3></summary>
<p><em>Perjalanan paket melewati packet decoder, preprocessor, detection engine, dan logger (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tahapan pemrosesan paket di dalam Snort mulai dari pembacaan frame hingga pembangkitan peringatan. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap Packet Decoder untuk membedah header Ethernet, IP, dan TCP/UDP</li>
<li>Tahap Preprocessor untuk menyusun ulang fragmen IP dan aliran TCP stream</li>
<li>Tahap Detection Engine mencocokkan paket terhadap aturan signature lalu memicu alert</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Snort adalah sistem deteksi dan pencegahan intrusi jaringan sumber terbuka ringan yang memeriksa paket secara real-time menggunakan aturan signature untuk mengenali pola serangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi kebutuhan CPU teoritis untuk beban paket puncak melalui C_perlu = ceil(R_pps / K_core).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu thread pemrosesan Snort sanggup menangani sekitar 80.000 PPS pada profil aturan standar dan trafik puncak jaringan mencapai 220.000 PPS, maka diperlukan minimal ceil(220.000 / 80.000) = 3 thread pemrosesan. Latihan: Hitung jumlah thread minimum bila trafik puncak 350.000 PPS dan kapasitas per thread 75.000 PPS.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan preprocessor C kustom.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi penulisan aturan Snort pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menonaktifkan TCP stream reassembly sehingga penyerang mudah mengelabui aturan dengan memecah payload ke beberapa segmen kecil.</p>
</details>

<details open><summary><h3>C. Penempatan Sensor Snort: Sebelum vs Sesudah Firewall</h3></summary>
<p><em>Menentukan lokasi pemasangan sensor untuk visibilitas ancaman maksimal (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi perbedaan visibilitas log antara menempatkan sensor IDS di luar firewall (WAN) versus di dalam (LAN/DMZ). Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sensor di luar firewall mencatat semua kebisingan pemindaian internet mentah</li>
<li>Sensor di dalam firewall fokus pada ancaman yang lolos dari aturan perimeter</li>
<li>Pemanfaatan network TAP pasif pada tautan fiber untuk akurasi tangkapan 100%</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penempatan sensor menentukan rasio antara noise internet publik dengan insiden nyata yang berhasil mencapai segmen aset kritis perusahaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kebisingan alert yang berhasil disaring jika sensor diletakkan di belakang firewall melalui P_kurang = ((A_luar - A_dalam) / A_luar) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor di sisi WAN mencatat 15.000 alert pemindaian per hari, sementara sensor di belakang firewall hanya mencatat 450 alert bermakna. Pengurangan noise sebesar ((15.000 - 450) / 15.000) x 100% = 97,00%. Latihan: Hitung persentase pengurangan noise jika alert WAN 12.000 dan alert LAN 600.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi sensor NDR berbasis cloud.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan desain zona DMZ pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai port SPAN yang oversubscribed pada switch sibuk sehingga paket penting terlewat tanpa terinspeksi.</p>
</details>

<details open><summary><h3>D. Manajemen Paket Aturan (Ruleset) dan Pembaruan Signature</h3></summary>
<p><em>Pengelolaan aturan komunitas, aturan terdaftar, dan pembaruan berkala (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kategori aturan Snort serta pentingnya pembaruan tanda tangan (signature) harian secara otomatis. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan aturan Community, Registered, dan Subscriber untuk kebutuhan enterprise</li>
<li>Otomatisasi pembaruan signature menggunakan utilitas manajemen ruleset</li>
<li>Pengelompokan aturan aktif sesuai sistem operasi dan aplikasi nyata di jaringan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ruleset Snort adalah kumpulan pola tanda tangan (signature) terstruktur yang memetakan karakteristik serangan dikenal agar dapat dideteksi otomatis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio aturan relevan setelah pemangkasan aturan OS yang tidak dipakai melalui R_relevan = (N_aktif / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 35.000 aturan yang tersedia dalam paket lengkap, perusahaan Linux-only mengaktifkan 8.750 aturan yang relevan dengan layanannya. Proporsi aturan aktif adalah (8.750 / 35.000) x 100% = 25,00%, sehingga beban CPU berkurang drastis. Latihan: Hitung proporsi aturan aktif bila 9.600 dari 32.000 aturan diaktifkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas harga lisensi langganan ruleset komersial.</p>
<h4>Keterkaitan</h4>
<p>Mendukung optimasi tuning aturan di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan seluruh puluhan ribu aturan tanpa memilah sehingga throughput sensor jatuh drastis.</p>
</details>

<details open><summary><h3>E. Evaluasi Akurasi Deteksi: TP, FP, TN, FN, dan Precision</h3></summary>
<p><em>Mengukur efektivitas sensor IDS/IPS secara kuantitatif (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung metrik akurasi deteksi seperti Precision dan Recall untuk mengevaluasi kinerja ruleset Snort. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengertian True Positive (serangan terdeteksi) dan False Positive (alarm palsu)</li>
<li>Bahaya False Negative saat serangan nyata lolos tanpa peringatan</li>
<li>Peningkatan nilai Precision melalui penyetelan aturan dan pengecualian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Precision mengukur seberapa besar proporsi peringatan IDS yang benar-benar merupakan ancaman nyata dibandingkan total seluruh peringatan yang dibangkitkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Precision melalui P = TP / (TP + FP) dan Recall melalui R = TP / (TP + FN).</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama pengujian, Snort menghasilkan 40 True Positive, 10 False Positive, dan melewatkan 5 serangan (False Negative). Nilai Precision adalah 40 / (40 + 10) = 0,80 (80,00%), dan Recall adalah 40 / (40 + 5) = 0,8889 (88,89%). Latihan: Hitung Precision dan Recall apabila TP = 54, FP = 6, dan FN = 10.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva ROC untuk model pembelajaran mesin.</p>
<h4>Keterkaitan</h4>
<p>Mendasari proses tuning pengurangan false positive pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Hanya berfokus menekan False Positive hingga mematikan aturan penting yang justru menaikkan False Negative.</p>
</details>

</details>

<details open><summary><h2>Bab 15: Anatomi Aturan Snort, Tuning False Positive, dan Respons Insiden</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sintaks penulisan aturan Snort kustom, teknik menekan false positive, serta integrasi log peringatan ke alur respons insiden.</p>

<details open><summary><h3>A. Anatomi Rule Header Snort (Action, Protocol, IP, Port, Direction)</h3></summary>
<p><em>Struktur dasar kepala aturan Snort untuk menentukan trafik yang diperiksa (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca dan menyusun bagian Rule Header Snort yang mencakup aksi, protokol, alamat sumber/tujuan, port, dan operator arah. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aksi standar: alert, log, pass, drop, dan reject</li>
<li>Operator arah tunggal (-&gt;) versus dua arah (&lt;&gt;)</li>
<li>Pemanfaatan variabel jaringan $HOME_NET dan $EXTERNAL_NET</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rule Header adalah bagian pertama dari aturan Snort yang mendefinisikan cakupan lalu lintas (siapa, ke mana, dan lewat protokol apa) sebelum isi payload diperiksa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah kombinasi aturan bila memetakan beberapa port manual dibanding memakai variabel grup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila satu variabel $WEB_PORTS menyimpan 4 port (80, 443, 8080, 8443) dan diterapkan pada 3 aturan, total cakupan port adalah 4 x 3 = 12 pemeriksaan dalam hanya 3 baris aturan. Latihan: Hitung cakupan port jika variabel menyimpan 5 port dan dipakai pada 6 aturan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sintaks klasik yang didukung luas; tidak mengulas seluruh fitur Snort 3 lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep detection engine pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan $HOME_NET sebagai any sehingga kehilangan konteks arah serangan masuk versus keluar.</p>
</details>

<details open><summary><h3>B. Rule Options: msg, content, nocase, sid, dan rev</h3></summary>
<p><em>Pencocokan pola string payload yang akurat dan identifikasi unik aturan (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis bagian Rule Options Snort yang mengandung pesan deskriptif, pencocokan konten, serta pengenal unik sid. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atribut wajib sid (Snort ID) di atas 1.000.000 untuk aturan kustom lokal</li>
<li>Opsi content dan nocase untuk mencari tanda tangan teks di dalam payload</li>
<li>Penggunaan fast_pattern untuk mempercepat penyaringan awal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rule Options berada di dalam tanda kurung setelah header dan berisi syarat pemeriksaan isi paket secara rinci beserta metadata pelaporan peringatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rentang nomor sid kustom yang tersedia antara 1.000.000 hingga 1.999.999.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan mengalokasikan blok sid lokal mulai 1.000.000 hingga 1.000.499 bagi satu tim keamanan, tersedia tepat 500 nomor aturan kustom unik tanpa bentrok dengan aturan resmi komunitas. Latihan: Hitung jumlah sid unik dalam rentang 1.001.000 sampai 1.002.249.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ekspresi PCRE kompleks yang berisiko memperlambat performa.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada penyusunan aturan deteksi khusus di Subbab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai sid di bawah 1.000.000 pada aturan kustom sehingga tertimpa saat pembaruan ruleset resmi.</p>
</details>

<details open><summary><h3>C. Aturan Pembatasan Ambang (detection_filter dan threshold)</h3></summary>
<p><em>Mengendalikan banjir alert dari pemindaian port atau percobaan brute force (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan filter ambang berbasis count dan seconds agar Snort membangkitkan satu alert bermakna alih-alih ribuan baris duplikat. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mode limit, threshold, dan both untuk pengendalian frekuensi alert</li>
<li>Pengelompokan hitungan berdasarkan track by_src atau track by_dst</li>
<li>Contoh deteksi brute force SSH bila gagal lebih dari 10 kali dalam 60 detik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Detection filter memastikan sebuah aturan hanya memicu peringatan apabila pola mencurigakan muncul berulang melampaui jumlah dan jendela waktu tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio pengurangan volume alert akibat filter count 10 dalam 60 detik terhadap 120 percobaan: R = ((120 - 1) / 120) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika penyerang mengirimkan 120 paket login dalam 1 menit dan mode threshold disetel melaporkan 1 kali setiap 10 kejadian (maksimal 1 alert per menit dengan limit), volume log berkurang dari 120 baris menjadi 12 baris atau 1 baris (hemat 99,17%). Latihan: Hitung persentase pengurangan log bila 80 kejadian diringkas menjadi 4 peringatan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas korelasi multi-event lintas sensor.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip reduksi alert fatigue pada pemantauan NOC.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan aturan pemindaian tanpa threshold sehingga satu scanner memenuhi jutaan baris log dalam sejam.</p>
</details>

<details open><summary><h3>D. Strategi Tuning False Positive dan Suppress List</h3></summary>
<p><em>Menonaktifkan atau mengecualikan alarm palsu secara bedah tanpa melemahkan proteksi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun aturan suppress berbasis sid dan alamat IP tertentu untuk membungkam alarm palsu yang telah diverifikasi sah. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prioritaskan suppress spesifik per IP daripada mematikan seluruh aturan</li>
<li>Dokumentasikan alasan bisnis setiap pengecualian pada komentar konfigurasi</li>
<li>Tinjau ulang daftar pengecualian secara berkala setiap kuartal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suppress list memungkinkan administrator mengecualikan kombinasi aturan dan alamat IP tepercaya tertentu dari peringatan tanpa mematikan deteksi terhadap host lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kenaikan nilai Precision sesudah menekan 18 False Positive pada sampel 60 peringatan (awalnya TP=30, FP=30).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelum tuning, Precision adalah 30 / (30 + 30) = 50,00%. Setelah 18 False Positive yang terverifikasi sah ditekan (tersisa FP=12), Precision meningkat menjadi 30 / (30 + 12) = 71,43%. Latihan: Hitung Precision baru apabila TP=45, FP awal=35, lalu 20 FP berhasil ditekan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas otomasi pembelajaran pengecualian berbasis AI.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti evaluasi metrik akurasi dari Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mematikan aturan berbahaya sepenuhnya hanya karena memicu alarm palsu dari satu server pemindai internal.</p>
</details>

<details open><summary><h3>E. Integrasi Alert Snort ke Syslog Terpusat dan Dashboard</h3></summary>
<p><em>Menyatukan temuan IDS/IPS dengan log firewall untuk investigasi menyeluruh (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengarahkan format peringatan terstruktur Snort menuju server log terpusat agar tim keamanan dapat mengorelasikan serangan lintas perangkat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan format output terstruktur (unified2/JSON) agar mudah diparsing</li>
<li>Korelasi antara alert Snort dan aksi blokir firewall di waktu yang sama</li>
<li>Pengiriman notifikasi instan khusus untuk alert prioritas 1 (Severity High)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sentralisasi log keamanan menggabungkan peringatan Snort, firewall, dan VPN ke satu tempat penyimpanan sehingga kronologi serangan dapat direkonstruksi dengan cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan waktu investigasi insiden rata-rata melalui T_hemat = T_terpisah - T_pusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tanpa log terpusat, analis membutuhkan rata-rata 45 menit membuka SSH ke 4 perangkat berbeda untuk mencocokkan waktu serangan. Dengan log terpusat, investigasi selesai dalam 8 menit (hemat 37 menit atau 82,22%). Latihan: Hitung penghematan waktu dalam menit dan persen bila 60 menit turun menjadi 12 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas instalasi lengkap platform SIEM enterprise.</p>
<h4>Keterkaitan</h4>
<p>Menutup segmen IDS/IPS sebelum integrasi arsitektur di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan log alert Snort hanya secara lokal di disk sensor yang berisiko penuh atau terhapus saat insiden.</p>
</details>

</details>

<details open><summary><h2>Bab 16: Integrasi Pertahanan: Firewall, VPN, dan IDS/IPS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh komponen keamanan menjadi arsitektur pertahanan terpadu, lengkap dengan kebijakan segmentasi dan mitigasi pergerakan lateral.</p>

<details open><summary><h3>A. Pola Desain Perimeter Terpadu untuk Perusahaan Menengah</h3></summary>
<p><em>Sinergi gateway firewall, terminator VPN, dan sensor IPS dalam satu alur (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang topologi jaringan enterprise yang menempatkan firewall perimeter, DMZ, VPN gateway, dan sensor IDS secara saling melengkapi. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan fungsi antara traffic internet publik, akses remote karyawan, dan interkoneksi cabang</li>
<li>Penempatan sensor IDS pada segmen DMZ dan uplink core LAN</li>
<li>Dokumentasi titik kegagalan tunggal (SPOF) dan jalur redundansi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur perimeter terpadu menyelaraskan kebijakan firewall, autentikasi VPN, dan pemantauan IDS agar tidak terdapat jalur pintas (backdoor) yang melewati kontrol keamanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tingkat ketersediaan jalur masuk apabila firewall dan VPN berjalan dalam pasangan HA paralel (A=99,6% masing-masing).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketersediaan gabungan satu pasangan HA aktif-standby dengan node 99,6% adalah 1 - (0,004 x 0,004) = 0,999984 atau 99,9984%. Latihan: Hitung ketersediaan gabungan jika masing-masing node memiliki uptime 99,4%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat Web Application Firewall (WAF) khusus cloud.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 2, Bab 9, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menyediakan jalur VPN cadangan yang langsung masuk ke LAN produksi tanpa melewati aturan firewall utama.</p>
</details>

<details open><summary><h3>B. Segmentasi VLAN, Zero Trust Dasar, dan Pencegahan Lateral Movement</h3></summary>
<p><em>Membatasi jangkauan serangan jika satu perangkat karyawan berhasil disusupi (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan segmentasi antar VLAN dan kontrol akses ketat di firewall internal guna memutus jalur pergerakan lateral penyerang. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan VLAN karyawan, VLAN server produksi, VLAN manajemen, dan VLAN tamu</li>
<li>Blokir komunikasi langsung antar perangkat di jaringan tamu (client isolation)</li>
<li>Izin khusus satu arah dari workstation admin menuju antarmuka manajemen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pergerakan lateral (lateral movement) adalah taktik penyerang yang berpindah dari satu perangkat terkompromi ke server lain di dalam jaringan internal apabila tidak ada pembatasan segmentasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase penyusutan potensi target host yang dapat dijangkau dari satu subnet melalui P_kurang = ((N_flat - N_seg) / N_flat) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jaringan datar berisi 250 host, satu laptop terinfeksi dapat memindai 249 host lainnya. Dengan segmentasi menjadi 5 VLAN terisolasi (@50 host), eksposur langsung turun menjadi 49 host (penurunan (200 / 249) x 100% = 80,32%). Latihan: Hitung penurunan eksposur jika jaringan datar 400 host dibagi menjadi 8 VLAN terisolasi merata.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kerangka Zero Trust identitas aplikasi cloud penuh.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip default deny Bab 1 ke dalam jaringan internal.</p>
<h4>Kesalahan umum</h4>
<p>Membuat banyak VLAN tetapi memasang aturan firewall allow any-to-any di antara semua VLAN.</p>
</details>

<details open><summary><h3>C. Hardening Akses Administrasi dan Manajemen Out-of-Band</h3></summary>
<p><em>Melindungi antarmuka kelola firewall, VPN, dan sensor dari akses tidak sah (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan jalur administrasi perangkat keamanan ke jaringan out-of-band (OOB) khusus yang hanya dapat diakses melalui jump host terenkripsi. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menonaktifkan HTTP/Telnet tidak terenkripsi pada semua perangkat keamanan</li>
<li>Pembatasan akses SSH/WebGUI hanya melalui VLAN manajemen dan IP jump host</li>
<li>Kewajiban autentikasi kunci SSH serta MFA pada portal administrasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Manajemen out-of-band memisahkan trafik kontrol dan administrasi perangkat jaringan dari trafik data produksi sehingga peretasan jaringan pengguna tidak mengekspos panel admin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penurunan jumlah alamat IP yang dapat menjangkau panel admin melalui P_hemat = ((IP_lama - IP_baru) / IP_lama) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya panel admin firewall dapat diakses dari seluruh LAN berisi 512 alamat IP. Setelah dibatasi hanya ke subnet admin /28 (14 alamat), eksposur menyusut sebesar ((512 - 14) / 512) x 100% = 97,27%. Latihan: Hitung persentase penyusutan eksposur bila dari 254 alamat dibatasi menjadi 6 alamat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas switch KVM serial konsol fisik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prosedur hardening pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kredensial admin yang sama pada seluruh firewall, VPN, dan server monitoring.</p>
</details>

<details open><summary><h3>D. Manajemen Log Terpusat, Korelasi Waktu NTP, dan Retensi</h3></summary>
<p><em>Sinkronisasi jam seluruh perangkat agar urutan insiden akurat saat audit (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi sinkronisasi waktu NTP yang seragam serta perencanaan penyimpanan log keamanan gabungan untuk kebutuhan forensik. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Seluruh firewall, VPN, dan sensor Snort wajib mengacu ke server NTP yang sama</li>
<li>Penggunaan zona waktu standar (UTC atau WIB tercatat jelas) pada format log</li>
<li>Perhitungan kuota disk penyimpanan log terpusat 90 hari sampai 1 tahun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sinkronisasi waktu NTP sangat penting dalam investigasi keamanan karena selisih beberapa detik saja dapat membalikkan urutan sebab-akibat antara log firewall dan alert Snort.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total kapasitas log terkompresi untuk 180 hari dari 3 sumber melalui S_tot = (E_1 + E_2 + E_3) x 86.400 x B x 180 x r_komp.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika firewall (40 EPS), VPN (10 EPS), dan Snort (20 EPS) menghasilkan total 70 EPS berukuran rata-rata 350 byte per baris dengan rasio kompresi sisa 25% (0,25), kebutuhan ruang simpan 180 hari adalah 70 x 86.400 x 350 x 180 x 0,25 = 95.256.000.000 byte atau sekitar 88,71 GiB. Latihan: Hitung kebutuhan ruang simpan 90 hari dalam GiB untuk total 50 EPS, ukuran 300 byte, rasio sisa 20%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kepatuhan arsip hukum jangka sangat panjang.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan logging Bab 1, Bab 5, dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan jam pada firewall berbeda 7 menit dari sensor IDS sehingga korelasi insiden gagal.</p>
</details>

<details open><summary><h3>E. Strategi Pengujian Keamanan dan Validasi Failover</h3></summary>
<p><em>Uji rutin simulasi kegagalan perangkat dan penetrasi terkendali internal (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun skenario uji terencana untuk memastikan aturan firewall, tunnel VPN cadangan, dan alarm IDS bekerja nyata. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simulasi pencabutan tautan ISP utama untuk memvalidasi failover VPN dan SD-WAN</li>
<li>Pengujian aturan blokir dengan mencoba akses ke port terlarang dari zona tamu</li>
<li>Uji pemulihan backup konfigurasi ke mesin cadangan di lingkungan lab</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi operasional memastikan seluruh rancangan redundansi dan keamanan di atas kertas benar-benar bekerja saat terjadi gangguan atau percobaan serangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu pemulihan rata-rata (RTO) hasil uji failover melalui RTO_rata = sum(T_uji) / N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam 4 kali pengujian failover WAN dan firewall HA, tercatat waktu pulih 8, 12, 10, dan 10 detik. Rata-rata RTO aktual adalah (8 + 12 + 10 + 10) / 4 = 10,00 detik. Latihan: Hitung rata-rata RTO bila 5 uji menghasilkan waktu 6, 9, 8, 11, dan 6 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelaksanaan red teaming pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju studi kasus Indonesia di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Tidak pernah menguji pemulihan backup hingga hari perangkat produksi benar-benar rusak.</p>
</details>

</details>

<details open><summary><h2>Bab 17: Studi Kasus Aplikasi: Perusahaan Multi-Cabang dan Remote Work Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan firewall, VPN, dan IDS pada skenario nyata perusahaan multi-cabang serta tenaga kerja jarak jauh (WFH/hybrid) di Indonesia.</p>

<details open><summary><h3>A. Arsitektur Jaringan Kantor Pusat dan 10 Cabang Regional</h3></summary>
<p><em>Kombinasi FortiGate/pfSense HA di pusat dan tunnel IPSec/WireGuard cabang (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang topologi interkoneksi kantor pusat Jakarta dengan 10 cabang regional yang mengutamakan keamanan dan efisiensi biaya ISP. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Firewall HA aktif-pasif di pusat dengan dua ISP independen</li>
<li>Cabang utama memakai IPSec route-based VTI, cabang kecil memakai WireGuard</li>
<li>Segmentasi trafik ERP internal dari trafik internet karyawan lokal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur hibrida memungkinkan perusahaan besar mengombinasikan keandalan VPN hardware di kantor pusat dengan fleksibilitas konektivitas berbiaya rendah di cabang kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung agregat kebutuhan bandwidth VPN di kantor pusat melalui B_pusat = N_cabang x B_cabang x F_konkuren.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 10 cabang yang masing-masing membutuhkan puncak 20 Mbps trafik ERP menuju pusat dengan faktor keserempakan (concurrency) 0,70, kapasitas VPN minimal di kantor pusat adalah 10 x 20 x 0,70 = 140 Mbps. Latihan: Hitung kapasitas minimum pusat untuk 15 cabang @16 Mbps dengan faktor keserempakan 0,65.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengadaan fisik link fiber leased line operator.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 8, Bab 11, dan Bab 13 secara terpadu.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan seluruh trafik browsing cabang melewati kantor pusat sehingga link datacenter cepat penuh.</p>
</details>

<details open><summary><h3>B. Skema Remote Work Aman (WFH/Hybrid) untuk 300 Karyawan</h3></summary>
<p><em>Penerapan VPN split tunneling, MFA wajib, dan kontrol akses berbasis peran (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang layanan akses jarak jauh yang cepat dan aman bagi karyawan hybrid menggunakan kombinasi OpenVPN/WireGuard dan MFA. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembagian profil akses: Staf umum, Developer, Keuangan, dan Admin TI</li>
<li>Wajib MFA dan sertifikat/kunci unik perangkat untuk setiap koneksi</li>
<li>Split tunneling agar konferensi video berjalan mulus di internet rumah masing-masing</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Desain akses kerja jarak jauh modern menyeimbangkan kenyamanan kecepatan bagi karyawan dengan pembatasan hak akses minimum menuju aplikasi internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan bandwidth gateway remote work saat 60% karyawan aktif bersamaan (rata-rata 1,5 Mbps ERP/kolaborasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 300 karyawan, beban puncak bersamaan adalah 300 x 0,60 = 180 pengguna aktif. Dengan rata-rata 1,5 Mbps per pengguna untuk aplikasi internal, kebutuhan bandwidth adalah 180 x 1,5 = 270 Mbps. Latihan: Hitung kebutuhan bandwidth untuk 400 karyawan dengan rasio aktif 55% dan rata-rata 1,2 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen laptop perusahaan via MDM.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan konsep split tunneling Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membuka akses RDP server internal langsung ke internet sebagai jalan pintas kerja dari rumah.</p>
</details>

<details open><summary><h3>C. Perlindungan Layanan Publik DMZ (Portal Web &amp; API)</h3></summary>
<p><em>Pembatasan trafik masuk, port forwarding terfilter, dan sensor IDS Snort (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengamankan server aplikasi pelanggan di zona DMZ menggunakan aturan firewall ketat dan deteksi serangan HTTP dengan Snort. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hanya membuka TCP port 443 dari publik menuju reverse proxy DMZ</li>
<li>Sensor Snort memantau percobaan SQL injection, XSS, dan pemindaian kerentanan</li>
<li>Koneksi dari DMZ ke database internal dibatasi tepat pada IP dan port database</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Isolasi DMZ ganda memastikan server publik yang terekspos ke internet tetap diawasi oleh IPS dan tidak dapat langsung menjangkau jaringan kerja karyawan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio pengurangan port terbuka ke server database internal melalui P_kurang = ((P_semua - P_izin) / P_semua) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 65.535 port TCP yang ada, aturan firewall DMZ-ke-DB hanya mengizinkan 1 port database spesifik (5432). Pengurangan eksposur port mencapai ((65.535 - 1) / 65.535) x 100% = 99,998%. Latihan: Hitung persentase pengurangan eksposur port bila hanya 2 port layanan diizinkan dari total 65.535 port.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tuning aplikasi web reverse proxy Nginx.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan penempatan sensor Bab 14 dan DMZ Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan izin akses penuh dari server web DMZ menuju seluruh subnet internal untuk kemudahan pengembangan.</p>
</details>

<details open><summary><h3>D. Skenario Respons Saat Terdeteksi Percobaan Intrusi</h3></summary>
<p><em>Langkah terukur isolasi IP, analisis log, dan pemulihan layanan tanpa panik (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan alur respons insiden jaringan mulai dari verifikasi peringatan Snort hingga pemblokiran IP penyerang di firewall perimeter. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Validasi alert Snort dengan mencocokkan log akses firewall dan server DMZ</li>
<li>Penerapan blokir sementara pada IP sumber berbahaya menggunakan alias atau ipset</li>
<li>Dokumentasi kronologi, akar masalah, dan penutupan celah permanen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Respons insiden terstruktur meminimalkan dampak serangan sekaligus mencegah pemblokiran keliru yang dapat mengganggu pelanggan sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai Mean Time to Contain (MTTC) dari beberapa simulasi insiden: MTTC = sum(T_blok - T_deteksi) / N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 4 simulasi insiden penetrasi, waktu yang dibutuhkan tim untuk memvalidasi lalu memblokir IP sumber adalah 6, 8, 5, dan 9 menit. MTTC rata-rata adalah (6 + 8 + 5 + 9) / 4 = 7,00 menit. Latihan: Hitung MTTC apabila 5 simulasi membutuhkan waktu 4, 7, 5, 6, dan 8 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur forensik disk komputer penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan kemampuan deteksi Bab 15 dan pemblokiran Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan seluruh antarmuka WAN saat muncul satu peringatan pemindaian kecil sehingga layanan bisnis berhenti total.</p>
</details>

<details open><summary><h3>E. Evaluasi Biaya, Keahlian Tim, dan Pilihan Open Source vs Komersial</h3></summary>
<p><em>Kerangka keputusan memilih Linux/pfSense dibandingkan perangkat FortiGate (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan total biaya kepemilikan dan ketersediaan SDM saat menentukan platform firewall dan VPN yang paling tepat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>pfSense/Linux unggul pada biaya lisensi awal rendah bagi tim dengan keahlian kuat</li>
<li>FortiGate unggul pada dukungan vendor 24x7, ASIC offloading, dan kemudahan audit</li>
<li>Strategi hibrida yang realistis untuk perusahaan berkembang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keputusan arsitektur keamanan yang matang selalu mempertimbangkan kemampuan SDM internal, kebutuhan SLA dukungan resmi vendor, dan pertumbuhan beban trafik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perbandingan TCO 3 tahun dua opsi melalui TCO = Biaya_awal + (Biaya_tahunan x 3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan Opsi A (open source) membutuhkan perangkat keras awal Rp25.000.000 dan biaya pemeliharaan SDM tahunan Rp18.000.000 (TCO 3 tahun = Rp79.000.000). Opsi B (komersial) membutuhkan awal Rp45.000.000 dan langganan tahunan Rp15.000.000 (TCO 3 tahun = Rp90.000.000). Selisih 3 tahun adalah Rp11.000.000. Latihan: Hitung selisih TCO 3 tahun bila awal A Rp20.000.000/tahun Rp12.000.000 dan awal B Rp40.000.000/tahun Rp14.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Angka simulasi hanya sebagai model perhitungan komparatif bukan daftar harga resmi vendor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pertimbangan strategis sebelum bab operasi dan audit.</p>
<h4>Kesalahan umum</h4>
<p>Memilih platform murah tanpa menghitung ketersediaan tenaga ahli internal untuk memeliharanya.</p>
</details>

</details>

<details open><summary><h2>Bab 18: Operasi Harian, Pemeliharaan, dan Kinerja Keamanan Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rutinitas operasional administrator keamanan jaringan, pencadangan konfigurasi, pembaruan firmware, dan pelaporan manajemen.</p>

<details open><summary><h3>A. Jadwal Pemeliharaan Rutin (Harian, Mingguan, Bulanan)</h3></summary>
<p><em>Disiplin operasional agar konfigurasi firewall, VPN, dan IDS tetap prima (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kalender pemeliharaan rutin untuk mencegah penumpukan aturan usang, penuhnya disk log, atau sertifikat kedaluwarsa. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Harian: pemeriksaan alert kritis, status tunnel VPN, dan utilisasi CPU/RAM</li>
<li>Mingguan: tinjauan log blokir anomali dan pembaruan signature IDS</li>
<li>Bulanan: audit aturan tidak terpakai, uji backup, dan pemeriksaan tanggal sertifikat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Disiplin pemeliharaan rutin menjaga postur keamanan jaringan tetap efektif menghadapi perubahan ancaman dan pertumbuhan pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio penyelesaian tugas pemeliharaan tepat waktu melalui K_pm = (N_tepat / N_jadwal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama satu kuartal, terdapat 48 jadwal tugas pemeliharaan rutin keamanan jaringan dan 45 di antaranya selesai sesuai tenggat. Tingkat kepatuhan jadwal adalah (45 / 48) x 100% = 93,75%. Latihan: Hitung tingkat kepatuhan apabila 54 dari 60 tugas selesai tepat waktu.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kerangka layanan TI non-jaringan.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola pemantauan pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan sistem keamanan berjalan bertahun-tahun tanpa peninjauan aturan maupun pembaruan patch.</p>
</details>

<details open><summary><h3>B. Manajemen Sertifikat Kedaluwarsa dan Rotasi Kunci</h3></summary>
<p><em>Mencegah putusnya VPN produksi akibat lupa memperpanjang masa berlaku sertifikat (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan pengingat otomatis 30–60 hari sebelum tanggal kedaluwarsa sertifikat OpenVPN, TLS Deep Inspection, atau IPSec. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inventaris seluruh tanggal kedaluwarsa sertifikat CA, server, dan klien</li>
<li>Rotasi berkala kunci PSK pada tunnel penting setiap 6 sampai 12 bulan</li>
<li>Prosedur perpanjangan tanpa memutus koneksi pengguna secara mendadak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Manajemen siklus hidup kunci dan sertifikat mencegah gangguan operasional mendadak serta memperkecil jendela waktu penyalahgunaan kredensial lama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase sertifikat yang diperpanjang tepat waktu sebelum H-14 melalui P_tepat = (N_aman / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 60 sertifikat server dan VPN perusahaan, 57 diperpanjang lebih dari 14 hari sebelum kedaluwarsa. Tingkat keberhasilan manajemen sertifikat adalah (57 / 60) x 100% = 95,00%. Latihan: Hitung persentase keberhasilan bila 76 dari 80 sertifikat diperpanjang tepat waktu.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas protokol otomasi ACME publik untuk situs web.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan PKI OpenVPN pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur masa berlaku sertifikat terlalu singkat tanpa sistem pengingat pemantauan otomatis.</p>
</details>

<details open><summary><h3>C. Strategi Pencadangan Konfigurasi dan Uji Pemulihan (DR)</h3></summary>
<p><em>Memastikan pemulihan firewall dan VPN cepat saat terjadi kerusakan perangkat (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aturan backup 3-2-1 untuk berkas konfigurasi iptables, XML pfSense, FortiOS, dan basis data kunci terenkripsi. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencadangan otomatis setiap kali ada perubahan kebijakan yang disetujui</li>
<li>Enkripsi berkas backup karena memuat hash kredensial dan kunci privat</li>
<li>Uji coba pemulihan di perangkat cadangan minimal dua kali setahun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Strategi backup 3-2-1 menyimpan sedikitnya tiga salinan konfigurasi pada dua media berbeda dengan satu salinan berada di lokasi terpisah dari ruang server utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu pemulihan total dari kerusakan perangkat hingga layanan normal melalui T_pulih = T_siap_hw + T_restore + T_uji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika penyiapan unit firewall cadangan membutuhkan 25 menit, unggah backup konfigurasi 5 menit, dan validasi koneksi 10 menit, total waktu pemulihan adalah 25 + 5 + 10 = 40 menit. Latihan: Hitung total waktu pemulihan bila penyiapan hardware 30 menit, restore 6 menit, dan uji 9 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas replikasi VM penuh hypervisor.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi uji failover pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan salinan backup konfigurasi firewall dalam teks biasa tanpa enkripsi pada folder berbagi umum.</p>
</details>

<details open><summary><h3>D. Pemantauan Kinerja dan Perencanaan Kapasitas Keamanan</h3></summary>
<p><em>Menghindari kemacetan CPU, RAM, atau tabel state saat trafik perusahaan tumbuh (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memantau tren pertumbuhan utilisasi CPU, memori, sesi konkuren, dan throughput VPN agar upgrade dilakukan tepat waktu. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas peringatan awal utilisasi CPU/RAM firewall pada angka 70%–75%</li>
<li>Pemantauan laju pertumbuhan jumlah sesi konkuren selama jam sibuk bulanan</li>
<li>Proyeksi kapan perangkat keamanan saat ini mencapai batas aman kapasitas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perencanaan kapasitas keamanan memproyeksikan titik jenuh perangkat keras firewall atau gateway VPN sebelum terjadi penurunan kualitas koneksi pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung sisa bulan menuju batas aman 80% sesi konkuren melalui M_sisa = (S_ambang - S_kini) / G_bulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Firewall saat ini mendukung 250.000 sesi konkuren (ambang aman 80% = 200.000 sesi). Jumlah sesi puncak sekarang 140.000 dan naik 10.000 sesi per bulan. Sisa waktu menuju ambang aman adalah (200.000 - 140.000) / 10.000 = 6,0 bulan. Latihan: Hitung sisa bulan bila batas aman 180.000 sesi, kondisi saat ini 132.000, dan pertumbuhan 8.000 sesi/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proyeksi anggaran pengadaan hardware tahun depan.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemantauan kapasitas pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Baru mengganti perangkat firewall setelah CPU menyentuh 100% dan koneksi seluruh kantor lumpuh.</p>
</details>

<details open><summary><h3>E. Pelaporan Metrik Keamanan untuk Manajemen Eksekutif</h3></summary>
<p><em>Menerjemahkan data teknis blokir dan uptime menjadi ringkasan risiko bisnis (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun laporan bulanan ringkas berisi ketersediaan VPN, tren serangan yang dicegah, kepatuhan patch, dan rekomendasi perbaikan. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>KPI utama: uptime firewall/VPN, MTTD/MTTC, dan jumlah aturan dibersihkan</li>
<li>Visualisasi ringkas tren ancaman tanpa membanjiri pimpinan dengan log mentah</li>
<li>Rekomendasi prioritas aksi berbasis dampak risiko dan biaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelaporan eksekutif keamanan menjembatani tim teknis dengan pimpinan perusahaan agar investasi infrastruktur keamanan mendapatkan dukungan yang tepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase perubahan jumlah insiden kritis dari bulan lalu ke bulan ini melalui P_ubah = ((I_kini - I_lalu) / I_lalu) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika bulan lalu tercatat 20 insiden prioritas tinggi dan bulan ini turun menjadi 14 insiden, persentase perubahannya adalah ((14 - 20) / 20) x 100% = -30,00% (penurunan 30%). Latihan: Hitung persentase perubahan apabila insiden turun dari 25 menjadi 17 kejadian.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format laporan audit finansial eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan bahan evaluasi penutup di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengirimkan berkas CSV berisi ribuan baris log firewall mentah sebagai laporan bulanan kepada direksi.</p>
</details>

</details>

<details open><summary><h2>Bab 19: Audit Kepatuhan Keamanan, Checklist Final, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan kerangka audit mandiri rulebase firewall, VPN, dan IDS/IPS, verifikasi batasan cakupan buku, serta daftar pustaka resmi.</p>

<details open><summary><h3>A. Checklist Audit Rulebase Firewall dan NAT</h3></summary>
<p><em>Daftar periksa sistematis untuk mengidentifikasi izin berlebih dan shadow rule (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan audit mandiri rulebase guna memastikan tidak ada aturan allow any-to-any, port manajemen terbuka, atau aturan tanpa pemilik. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi keberadaan aturan deny akhir disertai pencatatan log</li>
<li>Pencarian aturan tanpa traffic hit selama lebih dari 180 hari</li>
<li>Pemeriksaan pemetaan DNAT yang mengekspos layanan sensitif langsung ke internet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit rulebase firewall adalah proses peninjauan berkala setiap aturan izin dan translasi alamat untuk membuang celah akses usang dan menjaga prinsip hak akses minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kebersihan rulebase melalui S_bersih = (N_patuh / N_cek) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada audit terhadap 120 aturan aktif, sebanyak 108 aturan memiliki dokumentasi pemilik lengkap, port spesifik, dan tanpa shadow rule. Skor kebersihan adalah (108 / 120) x 100% = 90,00%. Latihan: Hitung skor kebersihan apabila 135 dari 150 aturan dinyatakan patuh.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alat audit komersial berbayar.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan prinsip Bab 1 dan Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan aturan sementara hasil troubleshooting tetap aktif selamanya karena tidak pernah diaudit.</p>
</details>

<details open><summary><h3>B. Checklist Audit Keamanan VPN (IPSec, OpenVPN, WireGuard)</h3></summary>
<p><em>Verifikasi kekuatan cipher, autentikasi MFA, dan kebijakan split tunneling (Donenfeld, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kesehatan kriptografi dan manajemen identitas seluruh layanan VPN aktif perusahaan sebelum dan sesudah implementasi. Sumber rujukan: (Donenfeld, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penghentian cipher lemah (DES, 3DES, MD5, SHA-1) pada IPSec dan OpenVPN</li>
<li>Verifikasi kewajiban MFA dan kunci unik pada seluruh akun remote work</li>
<li>Validasi MTU/MSS clamping serta berjalannya rotasi kunci dan pencabutan CRL</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit keamanan VPN memastikan seluruh terowongan terenkripsi memakai standar kriptografi mutakhir dan hanya dapat diakses oleh pengguna serta perangkat sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase tunnel yang telah memenuhi standar kriptografi modern melalui P_modern = (N_modern / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 20 tunnel site-to-site aktif, sebanyak 17 sudah memakai IKEv2 AES-256-GCM atau WireGuard, sementara 3 masih menggunakan IPSec IKEv1 lama. Tingkat kesiapan modern adalah (17 / 20) x 100% = 85,00%. Latihan: Hitung tingkat kesiapan apabila 22 dari 25 tunnel sudah bermigrasi ke cipher modern.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas audit perangkat mobile MDM karyawan.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 9 sampai Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Memfokuskan audit hanya pada IPSec site-to-site dan mengabaikan akses OpenVPN/WireGuard pekerja jarak jauh.</p>
</details>

<details open><summary><h3>C. Checklist Audit Efektivitas Sensor IDS/IPS Snort</h3></summary>
<p><em>Pemeriksaan pembaruan signature, nilai Precision, dan integrasi log pusat (Roesch, 1999)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan sensor Snort tetap mutakhir, akurat menangkap serangan, dan seluruh peringatan terkirim ke penyimpanan log terpusat. Sumber rujukan: (Roesch, 1999).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi pembaruan signature harian berjalan tanpa galat</li>
<li>Pemeriksaan tidak ada packet drop berlebih pada antarmuka tangkapan sensor</li>
<li>Pengujian berkala memakai lalu lintas simulasi aman untuk membuktikan alert hidup</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit efektivitas IDS memastikan sensor tidak berubah menjadi kotak hitam diam yang melewatkan serangan akibat signature usang atau tautan SPAN terputus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tingkat kehilangan paket sensor (sensor drop rate) melalui D_sensor = (P_drop / P_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Statistik Snort menunjukkan 12.000 paket dijatuhkan dari total 4.000.000 paket yang dipantau selama jam sibuk. Tingkat drop sensor adalah (12.000 / 4.000.000) x 100% = 0,30%. Latihan: Hitung drop rate sensor bila 18.000 dari 3.600.000 paket gagal diproses.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sertifikasi keamanan independen laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 14 dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tidak adanya alert sama dengan jaringan aman padahal proses Snort sedang berhenti atau kehilangan mirror port.</p>
</details>

<details open><summary><h3>D. Pemisahan Cakupan terhadap Ethical Hacking dan Langkah Lanjut</h3></summary>
<p><em>Penegasan batas materi keamanan defensif vs pengujian ofensif (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan pemahaman pembaca tetap fokus pada rekayasa pertahanan jaringan dan mengarahkan kebutuhan ofensif ke buku yang tepat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 34 berfokus pada pencegahan, enkripsi, dan deteksi (blue team defensif)</li>
<li>Topik eksploitasi, penetration testing, dan ethical hacking dibahas pada Buku 07-12</li>
<li>Topik cloud networking VPC dan Direct Connect dibahas pada Buku 35</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas cakupan menjaga kedalaman pembahasan rekayasa pertahanan agar pembaca memperoleh panduan operasional firewall, VPN, dan IDS/IPS yang utuh dan terukur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kesesuaian cakupan subbab terhadap ruang lingkup resmi melalui K_ruang = (N_sesuai / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 97 subbab Blueprint Buku 34, seluruh 97 subbab berada di dalam batas cakupan defensif jaringan (firewall, VPN, IDS/IPS) tanpa menyimpang ke materi ethical hacking ofensif. Skor kesesuaian adalah (97 / 97) x 100% = 100,00%. Latihan: Verifikasi kesesuaian cakupan pada setiap bab baru sebelum memulai penulisan naskah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas topik keamanan aplikasi web OWASP secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 34 dengan rangkaian buku keamanan siber lainnya.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan panduan konfigurasi firewall produksi dengan tutorial eksploitasi kerentanan.</p>
</details>

<details open><summary><h3>E. Daftar Pustaka Terverifikasi dan Ringkasan Struktur Blueprint</h3></summary>
<p><em>Dokumentasi seluruh rujukan ilmiah dan validasi kelengkapan 19 bab Buku 34 (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan seluruh pustaka primer terverifikasi dan merangkum kelengkapan struktur 19 bab dan 97 subbab Blueprint Buku 34. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Stallings, W. (2018). Network Security Essentials: Applications and Standards (6th Ed.). Pearson. ISBN 978-0-13-452733-8</li>
<li>Donenfeld, J. A. (2017). WireGuard: Next Generation Kernel Network Tunnel. NDSS Symposium 2017. DOI 10.14722/ndss.2017.23160</li>
<li>Roesch, M. (1999). Snort — Lightweight Intrusion Detection for Networks. USENIX LISA &#x27;99, pp. 229-238. https://www.usenix.org/event/lisa99/full_papers/roesch/roesch.pdf</li>
<li>Kurose, J. F. &amp; Ross, K. W. (2021). Computer Networking: A Top-Down Approach (8th Global Ed.). Pearson. ISBN 978-1-292-40546-9</li>
<li>Julian, M. (2017). Practical Monitoring: Effective Strategies for the Real World. O&#x27;Reilly Media. ISBN 978-1-4919-5735-6</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar pustaka terverifikasi menjamin setiap konsep firewall, VPN, dan IDS/IPS pada Buku 34 bertumpu pada literatur akademik dan standar industri yang dapat dipertanggungjawabkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi kelengkapan subbab blueprint melalui N_subbab = sum(S_b) untuk b = 1 sampai 19.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ringkasan struktur Blueprint Buku 34 terdiri dari 19 bab dan 97 subbab, dengan 17 bab masing-masing berisi 5 subbab serta Bab 4 dan Bab 10 masing-masing berisi 6 subbab: (17 x 5) + (2 x 6) = 85 + 12 = 97 subbab. Latihan: Pastikan seluruh 19 bab dan 97 subbab lulus pemeriksaan audit otomatis sebelum tahap produksi naskah dimulai.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup seluruh rujukan utama Buku 34; tidak membahas ethical hacking (dibahas pada Buku 07-12).</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi yang mengikat seluruh isi Blueprint Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan angka jumlah bab/subbab yang tidak cocok dengan isi aktual atau menyertakan rujukan di luar topik keamanan jaringan.</p>
</details>

</details>
