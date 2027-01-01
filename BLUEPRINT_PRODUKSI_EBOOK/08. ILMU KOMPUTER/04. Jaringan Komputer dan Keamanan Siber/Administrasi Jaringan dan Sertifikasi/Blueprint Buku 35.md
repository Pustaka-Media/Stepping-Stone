<h1>Blueprint Buku 35 — Cloud Networking: VPC dan Direct Connect</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Cloud networking (VPC, subnet, route table, internet gateway, NAT gateway; Direct Connect, VPN cloud); aplikasi (cloud hybrid, enterprise); aplikasi di industri (perbankan, telco). TIDAK membahas cloud umum (dibahas di Buku 19-24, rumpun Komputasi Awan).</p>

<details open><summary><h2>Bab 1: Fondasi Cloud Networking dan Arsitektur Multi-Tenant</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan konsep dasar jaringan di cloud publik, isolasi perangkat lunak berbasis SDN, serta pemisahan peran cloud networking dibanding jaringan on-premises.</p>

<details open><summary><h3>A. Evolusi Jaringan Fisik Menuju Software-Defined Cloud Networking</h3></summary>
<p><em>Pergeseran dari perangkat keras khusus menuju jaringan virtual terprogram (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami perbedaan mendasar antara manajemen switch/router fisik di datacenter dengan jaringan virtual yang didefinisikan melalui perangkat lunak (SDN) di cloud. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Virtualisasi lapisan L2/L3 menggunakan overlay tunneling di atas infrastruktur fisik provider</li>
<li>Konfigurasi seluruh topologi melalui API dan Infrastructure as Code</li>
<li>Pengurangan waktu provisioning jaringan dari hitungan minggu menjadi menit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cloud networking adalah penerapan prinsip jaringan komputer di atas infrastruktur virtual terdistribusi milik penyedia cloud sehingga subnet, perutean, dan keamanan dikelola secara terprogram.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan waktu provisioning jaringan baru melalui P_hemat = ((T_fisik - T_cloud) / T_fisik) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pengadaan VLAN dan firewall fisik di datacenter tradisional memakan waktu 10 hari kerja (240 jam), sedangkan pembentukan VPC baru di cloud selesai dalam 0,5 jam. Penghematan waktu adalah ((240 - 0,5) / 240) x 100% = 99,79%. Latihan: Hitung persentase penghematan waktu bila provisioning turun dari 120 jam menjadi 1,5 jam.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas fondasi jaringan cloud; tidak membahas layanan komputasi/storage cloud umum (dibahas pada Buku 19-24).</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi arsitektur VPC pada Bab 2 sampai Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan topologi jaringan cloud persis sama seperti jaringan datar kantor tanpa merancang isolasi API dan IAM.</p>
</details>

<details open><summary><h3>B. Model Tanggung Jawab Bersama pada Keamanan Jaringan Cloud</h3></summary>
<p><em>Pemisahan kewajiban keamanan infrastruktur fisik cloud dan konfigurasi pelanggan (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan area keamanan jaringan yang dikelola penyedia cloud versus area yang menjadi tanggung jawab penuh pelanggan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyedia cloud mengamankan kabel fiber fisik, switch backbone, dan hypervisor</li>
<li>Pelanggan bertanggung jawab atas CIDR, Security Group, NACL, dan enkripsi transit</li>
<li>Risiko salah konfigurasi publik pada subnet dan tabel perutean</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Shared Responsibility Model mendefinisikan batas tanggung jawab keamanan agar tim jaringan pelanggan fokus melindungi konfigurasi logis dan lalu lintas data miliknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kontrol konfigurasi pelanggan yang telah sesuai kebijakan melalui K_pct = (N_patuh / N_kontrol) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada audit 20 kontrol jaringan sisi pelanggan (NACL, SG, VPC Flow Logs, enkripsi VPN), 17 kontrol telah aktif benar. Skor kepatuhan adalah (17 / 20) x 100% = 85,00%. Latihan: Hitung skor kepatuhan apabila 22 dari 25 kontrol jaringan cloud sudah terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kepatuhan aplikasi SaaS pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan keamanan berlapis pada Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan penyedia cloud otomatis memblokir akses database bila pelanggan membuka aturan 0.0.0.0/0.</p>
</details>

<details open><summary><h3>C. Region, Availability Zone (AZ), dan Desain Multi-AZ</h3></summary>
<p><em>Pemanfaatan pusat data fisik terpisah dalam satu wilayah untuk toleransi gangguan (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penempatan subnet lintas Availability Zone (AZ) guna menghindari titik kegagalan tunggal pada layanan kritis. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Region sebagai klaster geografis terpisah (misalnya Region Jakarta ap-southeast-3)</li>
<li>Availability Zone sebagai fasilitas datacenter independen dengan daya dan fiber terpisah</li>
<li>Latensi rendah antar AZ (umumnya di bawah 2 ms) untuk replikasi sinkron</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Availability Zone (AZ) adalah satu atau lebih pusat data terisolasi dalam satu Region cloud yang saling terhubung melalui tautan fiber privat berlatensi rendah dan berkecepatan tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi ketersediaan arsitektur multi-AZ paralel melalui A_gab = 1 - (1 - A_az)^N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu AZ memiliki target uptime 99,9% (peluang gagal 0,001), penempatan layanan aktif-aktif pada 2 AZ terpisah menghasilkan ketersediaan 1 - (0,001)^2 = 0,999999 (99,9999%). Latihan: Hitung ketersediaan gabungan untuk 2 AZ apabila masing-masing memiliki uptime 99,5%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur replikasi basis data multi-region aktif-aktif.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada desain subnet publik/privat di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh seluruh server produksi dan cadangan di dalam satu Availability Zone yang sama untuk menghemat biaya sesaat.</p>
</details>

<details open><summary><h3>D. Biaya Trafik Jaringan Cloud (Data Transfer In, Out, dan Cross-AZ)</h3></summary>
<p><em>Pemahaman model penagihan egress internet dan antar zona untuk efisiensi biaya (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dampak arsitektur perutean lintas AZ dan egress internet terhadap biaya operasional jaringan cloud. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Trafik masuk (ingress) dari internet umumnya tidak dikenakan biaya</li>
<li>Trafik keluar (egress) ke internet dan lintas AZ dikenakan tarif per GB</li>
<li>Manfaat VPC Endpoint untuk menghindari trafik internal berputar keluar lewat NAT</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Data transfer egress adalah volume data yang keluar dari jaringan penyedia cloud ke internet publik atau berpindah melewati batas zona ketersediaan yang dikenakan biaya per gigabyte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi biaya egress bulanan melalui B_egress = V_gb x Tarif_per_gb.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah aplikasi mengirim 2.500 GB data keluar ke internet per bulan dengan tarif simulasi Rp1.400/GB, biaya egress bulanan mencapai 2.500 x 1.400 = Rp3.500.000. Latihan: Hitung biaya egress bulanan apabila volume keluar 1.800 GB dengan tarif simulasi Rp1.500/GB.</p>
<h4>Batas Cakupan</h4>
<p>Angka tarif hanyalah contoh simulasi pendidikan, bukan daftar harga resmi penyedia cloud.</p>
<h4>Keterkaitan</h4>
<p>Mendukung optimasi NAT Gateway dan VPC Endpoint pada Bab 6 dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan biaya trafik lintas AZ pada klaster database sehingga tagihan jaringan melonjak tak terduga.</p>
</details>

<details open><summary><h3>E. Konteks Industri Cloud Networking di Indonesia</h3></summary>
<p><em>Regulasi residensi data perbankan dan kebutuhan latensi rendah telekomunikasi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan desain jaringan cloud hybrid dengan tuntutan residensi data dan keandalan sektor perbankan serta telco di Indonesia. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kewajiban penempatan data sensitif di region dalam negeri bagi sektor keuangan</li>
<li>Interkoneksi latensi rendah antara kantor pusat Jakarta/Surabaya dan region cloud</li>
<li>Peran Direct Connect dalam menggantikan ketergantungan pada internet publik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedaulatan dan residensi data mewajibkan institusi teregulasi memastikan jalur penyimpanan maupun perutean data sensitif tetap berada pada wilayah hukum yang disetujui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih latensi rata-rata saat menempatkan beban kerja di Region Jakarta dibanding region luar negeri: L_hemat = L_luar - L_lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aplikasi perbankan yang diakses dari Jakarta mencatat RTT 28 ms menuju Region Singapura dan 5 ms menuju Region Jakarta. Penurunan latensi adalah 28 - 5 = 23 ms (turun 82,14%). Latihan: Hitung persentase penurunan latensi apabila RTT turun dari 32 ms menjadi 6 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memberikan nasihat hukum/regulasi OJK formal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi konteks studi kasus industri perbankan dan telco pada Bab 18 dan Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Merancang topologi hybrid lintas negara tanpa memeriksa latensi transaksi dan kebijakan residensi data.</p>
</details>

</details>

<details open><summary><h2>Bab 2: Arsitektur Virtual Private Cloud (VPC) dan Perencanaan CIDR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur logis VPC, pemilihan rentang alamat IP privat RFC 1918, pencegahan tumpang tindih CIDR, serta VPC peering.</p>

<details open><summary><h3>A. Anatomi Virtual Private Cloud (VPC) dan Ruang Alamat Privat</h3></summary>
<p><em>Pembentukan jaringan virtual terisolasi di dalam satu region cloud (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan batasan logis VPC serta aturan pemilihan ukuran blok CIDR utama (antara /16 hingga /28). Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu VPC mencakup satu region penuh dan dapat membentang lintas banyak AZ</li>
<li>Penggunaan blok privat RFC 1918: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16</li>
<li>Pemisahan lingkungan produksi, staging, dan development pada VPC terpisah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Private Cloud (VPC) adalah jaringan virtual terisolasi secara logis yang memberi pelanggan kendali penuh atas rentang alamat IP, subnet, tabel perutean, dan gateway.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total kapasitas alamat IP mentah blok VPC melalui IP_total = 2^(32 - p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah VPC dengan blok CIDR /16 (misalnya 10.10.0.0/16) menyediakan 2^(32 - 16) = 65.536 alamat IP mentah untuk dibagi ke dalam puluhan subnet lintas AZ. Latihan: Hitung total alamat IP mentah yang tersedia pada blok VPC /18.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas IPv6 ULA secara mendalam (dibahas pada Subbab 2.E).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan pembagian subnet pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih blok CIDR terlalu kecil (/24) untuk VPC produksi sehingga ruang IP habis saat aplikasi mulai berkembang.</p>
</details>

<details open><summary><h3>B. Perencanaan IP Non-Overlapping untuk Hybrid Cloud</h3></summary>
<p><em>Pencegahan tabrakan alamat IP antara kantor cabang, datacenter, dan cloud (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun skema alokasi CIDR terpusat (IPAM) agar VPC dapat terhubung mulus ke jaringan on-premises via VPN maupun Direct Connect. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencatatan seluruh blok IP kantor pusat, cabang, dan region cloud dalam satu tabel</li>
<li>Penggunaan blok terstruktur seperti 10.10.0.0/16 untuk Cloud Dev dan 10.20.0.0/16 untuk Prod</li>
<li>Alokasi ruang cadangan untuk ekspansi masa depan dan akuisisi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skema alamat non-overlapping menjamin setiap jaringan yang saling terhubung dalam arsitektur hybrid memiliki prefiks IP unik sehingga perutean tidak mengalami konflik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah blok /16 yang dapat dibuat di dalam ruang 10.0.0.0/8 melalui N = 2^(16 - 8).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ruang alamat besar 10.0.0.0/8 dapat dipecah menjadi 2^8 = 256 blok /16 terpisah untuk menampung kebutuhan berbagai region, anak perusahaan, dan datacenter tanpa tumpang tindih. Latihan: Hitung jumlah blok /20 yang dapat dibuat dari satu blok /16.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alat IPAM komersial spesifik.</p>
<h4>Keterkaitan</h4>
<p>Sangat penting sebelum mengonfigurasi VPN Cloud (Bab 12) dan Direct Connect (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Memakai rentang bawaan 192.168.0.0/16 di cloud yang langsung bertabrakan dengan jaringan Wi-Fi rumah karyawan.</p>
</details>

<details open><summary><h3>C. Secondary CIDR Blocks dan Ekspansi Ruang Alamat VPC</h3></summary>
<p><em>Penambahan rentang IP sekunder tanpa membangun ulang jaringan produksi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara memperluas kapasitas alamat VPC menggunakan secondary CIDR block ketika blok utama mulai menipis. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penambahan blok CIDR sekunder yang tidak bertabrakan dengan blok utama</li>
<li>Kegunaan khusus rentang terpisah seperti 100.64.0.0/10 untuk node Kubernetes (pod)</li>
<li>Pembaruan rute otomatis pada route table utama VPC</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Secondary CIDR block memungkinkan administrator menambahkan ruang alamat IP baru ke dalam VPC yang sudah beroperasi tanpa mengganggu instans atau subnet lama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total gabungan alamat IP VPC setelah menambah blok /18 ke blok /16 melalui IP_gab = 65.536 + 16.384.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah VPC awal /16 (65.536 IP) yang ditambahkan secondary CIDR /18 (16.384 IP) memiliki total kapasitas 65.536 + 16.384 = 81.920 alamat IP mentah. Latihan: Hitung total kapasitas gabungan bila VPC /17 ditambah blok sekunder /19.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mekanisme CNI plugin Kubernetes secara detail.</p>
<h4>Keterkaitan</h4>
<p>Mendukung desain klaster container berskala besar.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan penambahan rute blok CIDR sekunder pada tabel rute firewall on-premises saat terhubung hybrid.</p>
</details>

<details open><summary><h3>D. VPC Peering dan Keterbatasan Non-Transitive Routing</h3></summary>
<p><em>Koneksi privat titik-ke-titik antar dua VPC tanpa melewati internet publik (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja VPC Peering serta memetakan mengapa topologi mesh peering tidak skalabel pada puluhan VPC. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komunikasi lintas VPC memakai jaringan backbone privat penyedia cloud</li>
<li>Sifat non-transitif: jika A peering ke B dan B ke C, maka A tidak otomatis mencapai C</li>
<li>Perbedaan peering intra-region vs inter-region beserta implikasi latensi dan biaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Peering adalah koneksi jaringan langsung satu-ke-satu antar dua VPC yang memungkinkan komunikasi privat menggunakan alamat IP internal seolah berada dalam jaringan yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah koneksi VPC Peering untuk N VPC dalam topologi Full Mesh melalui P_mesh = (N x (N - 1)) / 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menghubungkan 8 VPC secara langsung satu sama lain melalui VPC Peering, dibutuhkan (8 x 7) / 2 = 28 koneksi peering beserta pemeliharaan puluhan tabel rute. Latihan: Hitung jumlah koneksi VPC Peering Full Mesh untuk 12 VPC.</p>
<h4>Batas Cakupan</h4>
<p>Transisi ke topologi hub pusat dibahas mendalam pada Bab 11 (Transit Gateway).</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding langsung arsitektur hub-and-spoke Transit Gateway.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap lalu lintas dapat melompat melalui VPC tengah (transitive routing) pada koneksi peering biasa.</p>
</details>

<details open><summary><h3>E. Dukungan Dual-Stack IPv4/IPv6 pada VPC</h3></summary>
<p><em>Menyiapkan migrasi masa depan tanpa bergantung pada ketersediaan IPv4 publik (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alokasi blok IPv6 /56 pada VPC dan pembagian subnet /64 guna mendukung layanan modern dual-stack. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap subnet IPv6 standar di cloud umumnya berukuran tetap /64</li>
<li>Penggunaan Egress-Only Internet Gateway untuk melindungi server privat IPv6</li>
<li>Pencegahan ketergantungan pada NAT44 untuk komunikasi modern</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur dual-stack menjalankan protokol IPv4 dan IPv6 secara bersamaan pada antarmuka virtual cloud sehingga layanan tetap kompatibel dengan klien lama maupun baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah subnet /64 yang dapat dibentuk dari satu blok VPC /56 melalui N_sub = 2^(64 - 56).</p>
<h4>Contoh &amp; latihan</h4>
<p>Blok IPv6 /56 yang dialokasikan ke satu VPC dapat dipecah menjadi 2^8 = 256 subnet berukuran /64 terpisah. Latihan: Hitung jumlah subnet /64 yang tersedia apabila satu organisasi mendapat alokasi blok /48.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas terjemahan protokol NAT64/DNS64 secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi desain subnet IPv4 pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan IPv6 pada subnet privat tanpa memasang Egress-Only Internet Gateway sehingga server menjadi dapat diakses dari luar.</p>
</details>

</details>

<details open><summary><h2>Bab 3: Perancangan Subnet Publik, Privat, dan Terisolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu segmentasi VPC ke dalam subnet publik, privat, dan terisolasi lintas AZ lengkap dengan perhitungan alamat IP yang direservasi cloud.</p>

<details open><summary><h3>A. Anatomi Subnet Publik, Privat, dan Isolated Subnet</h3></summary>
<p><em>Pemisahan lapisan web, aplikasi, dan basis data berdasarkan paparan internet (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan ketiga tipe subnet berdasarkan keberadaan rute ke Internet Gateway dan NAT Gateway. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Public subnet memiliki rute default 0.0.0.0/0 ke Internet Gateway (IGW)</li>
<li>Private subnet memiliki rute default ke NAT Gateway untuk akses keluar satu arah</li>
<li>Isolated subnet tidak memiliki rute sama sekali ke internet (khusus database inti)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tipe subnet di cloud ditentukan sepenuhnya oleh isi tabel perutean (route table) yang diasosiasikan padanya, bukan sekadar label penamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung distribusi persentase subnet bila dari 6 subnet (2 AZ), 2 publik, 2 privat, dan 2 terisolasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Arsitektur 3-tier klasik lintas 2 AZ memakai 6 subnet: 33,33% publik (load balancer/bastion), 33,33% privat (server aplikasi), dan 33,33% terisolasi (database). Latihan: Hitung persentase tiap tipe bila topologi 3 AZ menggunakan 3 publik, 6 privat, dan 3 terisolasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penempatan pod serverless di luar VPC.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan langsung pada konfigurasi route table di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh server basis data di dalam public subnet hanya untuk memudahkan koneksi remote pengembang.</p>
</details>

<details open><summary><h3>B. Alamat IP yang Direservasi Penyedia Cloud pada Setiap Subnet</h3></summary>
<p><em>Menghitung kapasitas host usable riil setelah dikurangi 5 alamat cadangan cloud (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah alamat IP yang benar-benar dapat dipakai oleh mesin virtual atau load balancer setelah dikurangi reservasi penyedia cloud. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada VPC cloud umum (seperti AWS), 5 alamat IP pertama/terakhir direservasi per subnet</li>
<li>Alamat reservasi: network, router VPC, DNS resolver, cadangan masa depan, broadcast</li>
<li>Perbandingan reservasi 5 IP cloud versus 2 IP pada subnet jaringan tradisional</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dari jaringan fisik yang mereservasi 2 alamat IP per subnet, banyak penyedia cloud mereservasi 5 alamat IP per subnet untuk layanan routing dan DNS internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah host usable pada subnet cloud melalui H_cloud = 2^(32 - p) - 5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk subnet cloud berukuran /24 (256 IP total), jumlah alamat IP usable bagi sumber daya adalah 256 - 5 = 251 IP. Untuk subnet kecil /28 (16 IP), hanya tersisa 16 - 5 = 11 IP usable. Latihan: Hitung jumlah alamat IP usable pada subnet cloud berukuran /25 dan /27.</p>
<h4>Batas Cakupan</h4>
<p>Sebagian penyedia cloud lain mereservasi 4 alamat IP (verifikasi dokumentasi vendor).</p>
<h4>Keterkaitan</h4>
<p>Sangat menentukan ukuran subnet untuk autoscaling di Bab 3.D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus tradisional -2 sehingga mengira subnet /28 masih cukup menampung 14 kontainer.</p>
</details>

<details open><summary><h3>C. Strategi Pembagian CIDR Subnet Lintas Multi-AZ</h3></summary>
<p><em>Penyelarasan ukuran blok subnet simetris di dua atau tiga Availability Zone (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang peta alokasi subnet yang terstruktur dan simetris antar AZ agar kapasitas aplikasi tetap seimbang saat failover. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengalokasikan subnet berukuran sama besar pada AZ-a, AZ-b, dan AZ-c</li>
<li>Penggunaan pola penomoran mudah diingat (misalnya 10.10.1.0/24 untuk AZ-a)</li>
<li>Menyisakan ruang kosong di dalam VPC untuk penambahan tier baru kelak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alokasi subnet simetris memastikan jika satu Availability Zone mengalami gangguan, zona cadangan memiliki kapasitas IP yang identik untuk menampung seluruh beban kerja yang dipindahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total alamat IP terpakai versus ruang cadangan di dalam VPC /20 (4.096 IP).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 2 AZ masing-masing dialokasikan 1 subnet publik /24 (256 IP), 1 privat /22 (1.024 IP), dan 1 database /24 (256 IP), total terpakai adalah 2 x (256 + 1.024 + 256) = 3.072 IP. Ruang cadangan tersisa di VPC /20 adalah 4.096 - 3.072 = 1.024 IP (25,00%). Latihan: Hitung sisa alamat IP cadangan bila VPC /19 (8.192 IP) memakai 3 AZ dengan total 1.536 IP per AZ.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas VLSM rumit di jaringan kantor fisik.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan perencanaan CIDR dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan seluruh blok IP VPC ke 2 subnet raksasa sehingga tidak ada ruang tersisa saat menambah AZ ketiga.</p>
</details>

<details open><summary><h3>D. Ukuran Subnet untuk Autoscaling, Load Balancer, dan Kontainer</h3></summary>
<p><em>Menghindari kehabisan IP (IP exhaustion) saat lonjakan trafik otomatis (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kapasitas minimum subnet privat agar mampu menampung lonjakan instans saat event promosi maupun deployment rolling. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Autoscaling group dapat melipatgandakan kebutuhan IP dalam hitungan menit</li>
<li>Deployment rolling/blue-green memerlukan hingga 2x kapasitas IP sementara</li>
<li>Penggunaan minimal /22 atau /23 pada tier aplikasi bertrafik tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>IP exhaustion di cloud terjadi saat semua alamat IP usable dalam subnet habis terpakai sehingga server baru atau proses pemulihan otomatis gagal dijalankan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan IP puncak saat rolling update dengan buffer 1,5x melalui IP_puncak = ceil(N_normal x 1,5) + IP_lb.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah aplikasi berjalan normal pada 120 pod/instans dalam satu AZ dan membutuhkan 16 IP untuk load balancer serta fungsi internal. Saat rolling update (1,5x), kebutuhan puncak mencapai (120 x 1,5) + 16 = 196 IP. Subnet /24 (251 IP usable) cukup ketat sehingga /23 (507 IP usable) lebih aman. Latihan: Hitung kebutuhan IP puncak bila normal 180 instans, buffer 1,5x, dan 20 IP internal.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi cluster autoscaler Kubernetes.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kestabilan layanan produksi.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasikan subnet /26 (59 IP usable) untuk tier aplikasi yang menargetkan ekspansi autoscaling hingga 100 instans.</p>
</details>

<details open><summary><h3>E. Penempatan Elastic Network Interface (ENI) dan IP Publik Otomatis</h3></summary>
<p><em>Memahami konsep antarmuka virtual yang menampung IP privat, publik, dan Elastic IP (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan perilaku IP publik dinamis sementara dengan Elastic IP statis yang terikat pada ENI. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>ENI adalah kartu jaringan virtual yang dapat dipindahkan antar instans di AZ sama</li>
<li>Elastic IP (EIP) bersifat statis namun dikenakan biaya bila menganggur atau tidak terpasang</li>
<li>Nonaktifkan auto-assign public IP pada seluruh subnet privat dan database</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elastic Network Interface (ENI) merepresentasikan antarmuka jaringan virtual di dalam VPC yang memegang atribut alamat IP privat, alamat MAC virtual, dan asosiasi Security Group.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total throughput IP privat yang dibutuhkan bila satu server memakai beberapa ENI terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu instans menggunakan 3 ENI (data produksi 800 Mbps, manajemen 50 Mbps, replikasi backup 1.200 Mbps), total laju trafik lintas ENI adalah 800 + 50 + 1.200 = 2.050 Mbps (2,05 Gbps). Latihan: Hitung total laju trafik apabila 3 ENI masing-masing membawa 600 Mbps, 100 Mbps, dan 900 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi SR-IOV tingkat hypervisor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju konfigurasi gateway di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan banyak Elastic IP statis yang tidak terpakai sehingga menimbulkan biaya bulanan tersembunyi.</p>
</details>

<details open><summary><h3>F. Tata Kelola Penamaan Subnet dan Tagging Inventaris</h3></summary>
<p><em>Standarisasi label agar mudah diaudit oleh tim jaringan, keamanan, dan FinOps (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun konvensi penamaan dan tag wajib pada setiap subnet VPC untuk mempermudah otomasi Infrastructure as Code. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola nama konsisten: vpc-env-tier-az (contoh: prod-app-aza)</li>
<li>Tag wajib seperti Environment, Tier, Owner, CostCenter, dan NetworkType</li>
<li>Penggunaan tag otomatis untuk penemuan subnet oleh load balancer cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Standarisasi tagging subnet memungkinkan skrip otomasi, alat pemantau biaya, dan kebijakan keamanan mengenali peran setiap segmen jaringan tanpa menebak dari rentang IP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tingkat kepatuhan tagging inventaris subnet melalui P_tag = (N_lengkap / N_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 24 subnet yang beroperasi di dua region cloud, sebanyak 21 subnet telah memiliki 5 tag wajib lengkap. Tingkat kepatuhan tagging adalah (21 / 24) x 100% = 87,50%. Latihan: Hitung persentase kepatuhan bila 34 dari 40 subnet telah ditandai lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema kebijakan IAM condition berbasis tag.</p>
<h4>Keterkaitan</h4>
<p>Mendukung manajemen operasional lintas tim di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memberi nama subnet secara acak seperti subnet-baru-2 sehingga menyulitkan identifikasi saat insiden darurat.</p>
</details>

</details>

<details open><summary><h2>Bab 4: Route Table dan Mekanisme Perutean Internal VPC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas logika perutean virtual VPC, aturan longest prefix match, rute lokal otomatis, serta pemisahan tabel rute antar zona.</p>

<details open><summary><h3>A. Anatomi Route Table dan Rute Lokal Otomatis</h3></summary>
<p><em>Memahami komponen Destination CIDR, Target Gateway, dan sifat rute lokal (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan isi dasar tabel perutean VPC termasuk rute lokal yang tidak dapat dihapus untuk komunikasi antar subnet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap route table VPC selalu memiliki satu entri local menuju blok CIDR VPC sendiri</li>
<li>Rute lokal memungkinkan seluruh subnet di dalam VPC saling berkomunikasi di lapisan L3</li>
<li>Setiap subnet hanya dapat diasosiasikan ke tepat satu route table dalam satu waktu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Route table adalah kumpulan aturan perutean logis yang menentukan ke mana paket jaringan keluar dari sebuah subnet harus diteruskan berdasarkan alamat IP tujuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pengisian kapasitas tabel rute bila batas maksimum default 50 rute per tabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu route table produksi memuat 1 rute lokal, 1 rute default ke IGW/NAT, 6 rute VPC peering, dan 12 rute subnet on-premises (total 20 rute), pemakaian kuota adalah (20 / 50) x 100% = 40,00%. Latihan: Hitung persentase pemakaian kuota apabila terdapat 35 rute aktif dari batas maksimum 50.</p>
<h4>Batas Cakupan</h4>
<p>Batas kuota rute dapat berbeda atau dinaikkan pada masing-masing penyedia cloud.</p>
<h4>Keterkaitan</h4>
<p>Mengendalikan perilaku subnet yang dirancang pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh subnet menempel pada main route table default sehingga perubahan tidak sengaja mengenai semua lapisan sekaligus.</p>
</details>

<details open><summary><h3>B. Algoritma Longest Prefix Match (LPM) pada Cloud Router</h3></summary>
<p><em>Menentukan rute pemenang ketika beberapa entri prefiks saling tumpang tindih (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aturan longest prefix match untuk memprediksi jalur tepat sebuah paket di dalam tabel perutean cloud. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prefiks lebih spesifik (angka mask lebih besar, misal /24) mengalahkan prefiks lebih luas (/16 atau /0)</li>
<li>Peran rute /32 untuk mengarahkan trafik menuju satu IP khusus melalui firewall appliance</li>
<li>Kasus konflik antara rute statis dan rute propagasi BGP</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Longest Prefix Match (LPM) adalah aturan standar perutean IP yang selalu memilih entri rute dengan panjang prefiks bit paling cocok dan paling spesifik terhadap alamat tujuan paket.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan spesifisitas rute: /24 memiliki 2^8 = 256 alamat, /16 memiliki 65.536 alamat, sehingga /24 selalu menang atas /16 dan /0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk paket menuju 10.50.12.45, jika tabel rute berisi 0.0.0.0/0 (NAT), 10.50.0.0/16 (VPN), dan 10.50.12.0/24 (Direct Connect), maka rute pemenangnya adalah 10.50.12.0/24 menuju Direct Connect karena prefiks /24 paling panjang. Latihan: Tentukan rute pemenang bagi tujuan 172.16.8.10 bila tersedia entri 0.0.0.0/0, 172.16.0.0/16, dan 172.16.8.0/25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas implementasi struktur data trie di perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Menentukan pemilihan jalur antara VPN cadangan dan Direct Connect di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menulis rute terlalu spesifik tanpa memahami bahwa rute tersebut akan menimpa jalur utama.</p>
</details>

<details open><summary><h3>C. Main Route Table vs Custom Route Table per Tier</h3></summary>
<p><em>Praktik terbaik mengisolasi perutean subnet publik, privat, dan database (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struktur route table kustom terpisah untuk setiap tier dan setiap AZ guna meningkatkan ketahanan terhadap gangguan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Main route table dibiarkan tanpa rute internet sebagai pengaman bawaan</li>
<li>Custom route table terpisah per AZ untuk memastikan trafik privat memakai NAT di AZ yang sama</li>
<li>Pengurangan biaya cross-AZ dan risiko kegagalan berantai saat satu AZ terganggu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Custom route table membatasi dampak perubahan rute hanya pada subnet yang secara eksplisit terhubung dengannya sehingga mengurangi risiko putusnya seluruh VPC akibat satu salah ketik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah total route table minimum untuk arsitektur 3 tier pada 3 AZ dengan NAT per AZ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan 1 route table publik bersama, 3 route table privat (satu per AZ agar mengarah ke NAT AZ lokal), dan 1 route table terisolasi, total diperlukan 1 + 3 + 1 = 5 custom route table (ditambah 1 main route table default = 6). Latihan: Hitung jumlah custom route table bila 2 AZ memakai 1 publik, 2 privat terpisah, dan 2 isolated terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tabel rute khusus gateway edge routing.</p>
<h4>Keterkaitan</h4>
<p>Menunjang desain redundansi NAT Gateway pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu custom route table privat bersama untuk semua AZ yang mengarah ke satu NAT Gateway di AZ-a saja.</p>
</details>

<details open><summary><h3>D. Propagasi Rute Otomatis (Route Propagation) pada Hybrid Cloud</h3></summary>
<p><em>Integrasi dinamis prefiks on-premises dari VPN atau Direct Connect ke VPC (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan route propagation agar tabel rute privat secara otomatis mempelajari subnet kantor pusat tanpa entri manual. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kemudahan saat cabang kantor menambah subnet baru melalui BGP</li>
<li>Risiko penuhnya kuota route table bila ratusan prefiks spesifik disiarkan tanpa agregasi</li>
<li>Pentingnya ringkasan rute (route summarization) dari sisi on-premises</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Route propagation adalah fitur cloud yang secara otomatis menyuntikkan rute jaringan eksternal yang dipelajari melalui BGP (dari VPN atau Direct Connect) ke dalam route table VPC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan entri tabel rute menggunakan agregasi (supernetting) 16 subnet /24 menjadi satu /20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila kantor cabang menyiarkan 16 blok /24 berurutan secara terpisah, tabel rute VPC terisi 16 entri. Setelah diringkas menjadi satu blok /20 di router cabang, jumlah entri turun menjadi 1 (hemat 15 entri atau 93,75%). Latihan: Hitung penghematan entri jika 8 blok /24 diringkas menjadi 1 blok /21.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas filter BGP route-map sisi datacenter.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah operasional hybrid pada Bab 12 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan propagasi rute langsung pada route table yang tidak memerlukan akses ke kantor pusat.</p>
</details>

<details open><summary><h3>E. Asymmetric Routing dan Pencegahannya di Cloud</h3></summary>
<p><em>Menjaga jalur pergi dan pulang melewati perangkat firewall stateful yang sama (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi penyebab rute asimetris pada topologi hybrid dengan dua jalur (Direct Connect + VPN) dan cara mencegahnya. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan jalur masuk dan keluar menyebabkan firewall stateful menjatuhkan paket</li>
<li>Penyelarasan prioritas BGP (AS-Path prepending dan local preference)</li>
<li>Pengujian traceroute dua arah setelah perubahan rute hybrid</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Asymmetric routing terjadi ketika paket pergi melintasi satu jalur (misalnya Direct Connect) sementara paket balasan kembali lewat jalur berbeda (misalnya VPN), yang kerap memutus koneksi melalui firewall stateful.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih RTT antara jalur pergi 6 ms dan jalur pulang 28 ms akibat rute asimetris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika paket menuju cloud memakai Direct Connect satu arah 3 ms lalu balasan memutar lewat VPN 14 ms, RTT total menjadi 3 + 14 = 17 ms dibanding jalur simetris ideal 3 + 3 = 6 ms (naik 183,33%). Latihan: Hitung RTT total asimetris jika pergi 4 ms dan pulang 18 ms dibanding simetris 4 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ECMP hash flow balancing detail.</p>
<h4>Keterkaitan</h4>
<p>Menjadi topik kritis pada redundansi Direct Connect + VPN di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan metrik prioritas jalur masuk saja tanpa menyelaraskan kebijakan pengumuman rute keluar.</p>
</details>

</details>

<details open><summary><h2>Bab 5: Internet Gateway (IGW) dan Egress-Only Internet Gateway</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan peran Internet Gateway sebagai gerbang terkelola skala horizontal untuk subnet publik serta pengamanan trafik IPv6 keluar.</p>

<details open><summary><h3>A. Arsitektur Horizontal Internet Gateway (IGW)</h3></summary>
<p><em>Gateway terkelola tanpa bottleneck kapasitas bandwidth maupun titik kegagalan tunggal (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara kerja Internet Gateway (IGW) dalam melakukan translasi 1:1 antara IP privat instans dan IP publiknya. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>IGW bersifat redundan penuh dan otomatis menskalakan kapasitas sesuai trafik</li>
<li>Hanya satu IGW yang dapat ditempelkan ke satu VPC dalam satu waktu</li>
<li>Syarat akses internet dua arah: IGW + rute 0.0.0.0/0 + IP publik + SG/NACL mengizinkan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Internet Gateway (IGW) adalah komponen VPC yang diskalakan secara horizontal dan redundan untuk memungkinkan komunikasi dua arah antara sumber daya di public subnet dengan internet publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kesiapan jalur publik apabila dari 4 syarat wajib baru 3 yang terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika IGW sudah terpasang, route table mengarah ke IGW, dan IP publik aktif, namun Security Group belum membuka port 443, maka koneksi HTTPS tetap gagal (0% trafik berhasil) hingga keempat syarat terpenuhi lengkap. Latihan: Sebutkan 4 syarat wajib berturut-turut agar server web di public subnet dapat melayani HTTPS dari internet.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas WAF atau proteksi DDoS lapisan 7 di depan IGW.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan subnet publik (Bab 3) dengan jaringan luar.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pemasangan IGW saja otomatis memberi akses internet ke seluruh subnet privat tanpa NAT Gateway.</p>
</details>

<details open><summary><h3>B. Mekanisme NAT 1:1 pada Internet Gateway</h3></summary>
<p><em>Bagaimana instans cloud hanya melihat IP privat pada antarmuka OS-nya (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan translasi alamat IP otomatis oleh platform cloud saat paket keluar atau masuk melalui Internet Gateway. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Instans di public subnet tidak memegang IP publik langsung di kartu jaringan OS</li>
<li>IGW memetakan IP privat ke IP publik atau Elastic IP secara transparan</li>
<li>Implikasi keamanan saat melakukan konfigurasi bind IP aplikasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transparan 1:1 NAT pada IGW memetakan satu alamat IP privat ke satu alamat IP publik pada lapisan infrastruktur cloud sehingga konfigurasi OS server tetap menggunakan IP privat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah Elastic IP minimum untuk N load balancer atau server web mandiri melalui EIP_min = N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika terdapat 4 server bastion/gateway terpisah yang masing-masing membutuhkan alamat publik statis tetap, maka diperlukan 4 Elastic IP (1:1). Bila ditaruh di balik 1 load balancer multi-AZ, cukup 2 atau 1 endpoint publik terkelola. Latihan: Bandingkan jumlah IP publik yang dibutuhkan untuk 6 server web langsung versus di balik 1 load balancer.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penugasan alamat IPv6 publik.</p>
<h4>Keterkaitan</h4>
<p>Berbeda dengan NAT Many-to-One pada NAT Gateway di Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur aplikasi web untuk bind ke alamat IP publik sehingga layanan gagal start di dalam OS cloud.</p>
</details>

<details open><summary><h3>C. Egress-Only Internet Gateway untuk IPv6</h3></summary>
<p><em>Memberikan akses keluar aman bagi server IPv6 privat tanpa menerima koneksi masuk (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi Egress-Only Internet Gateway agar instans IPv6 di subnet privat dapat mengunduh patch tanpa terekspos ke internet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>IPv6 di cloud bersifat dapat dirutekan secara global sehingga tidak memakai NAT tradisional</li>
<li>Egress-Only IGW bersifat stateful: hanya mengizinkan balasan trafik yang diinisiasi dari dalam</li>
<li>Rute default IPv6 ::/0 pada private route table diarahkan ke Egress-Only IGW</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Egress-Only Internet Gateway adalah komponen stateful khusus IPv6 yang memungkinkan trafik keluar dari subnet privat ke internet sekaligus memblokir seluruh koneksi baru dari internet masuk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya layanan per jam bila menggunakan Egress-Only IGW gratis dibanding gateway berbayar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan NAT Gateway IPv4 berbiaya simulasi Rp750 per jam per AZ. Untuk 2 AZ selama 720 jam/bulan, biaya tetapnya 2 x 720 x 750 = Rp1.080.000/bulan. Untuk beban kerja IPv6 murni, Egress-Only IGW memangkas komponen biaya tetap tersebut menjadi Rp0. Latihan: Hitung penghematan biaya tetap tahunan untuk 3 AZ dengan asumsi biaya simulasi Rp700/jam.</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku untuk trafik IPv4 biasa.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan dual-stack VPC dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengarahkan rute ::/0 subnet privat langsung ke IGW reguler sehingga seluruh server IPv6 bisa dipindai dari internet.</p>
</details>

<details open><summary><h3>D. Pemantauan Trafik Edge pada Internet Gateway</h3></summary>
<p><em>Mengukur volume ingress, egress, dan mendeteksi anomali pemindaian publik (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan metrik monitoring cloud dan VPC Flow Logs di tepi subnet publik untuk mengamati lonjakan trafik tidak wajar. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemantauan laju paket masuk dan keluar pada jam puncak aplikasi</li>
<li>Identifikasi percobaan koneksi berulang yang ditolak (REJECT) oleh NACL/SG</li>
<li>Peringatan dini saat terjadi lonjakan egress mendadak indikasi kebocoran data</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemantauan perimeter cloud mengumpulkan catatan metadata trafik masuk dan keluar agar tim operasional dapat segera melihat anomali bandwidth maupun pola serangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase rasio paket yang ditolak di perimeter melalui R_tolak = (P_reject / P_total) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selama satu jam sibuk, flow log pada subnet publik mencatat 400.000 aliran koneksi, di mana 64.000 aliran berstatus REJECT. Proporsi penolakan perimeter adalah (64.000 / 400.000) x 100% = 16,00%. Latihan: Hitung persentase penolakan apabila 90.000 dari 600.000 aliran berstatus REJECT.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mendalam VPC Flow Logs ada pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan pemantauan jaringan pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Tidak mengaktifkan peringatan lonjakan egress sehingga tagihan cloud membengkak akibat kebocoran data.</p>
</details>

<details open><summary><h3>E. Menghindari Eksposur Langsung Berbahaya pada Public Subnet</h3></summary>
<p><em>Meminimalkan jumlah sumber daya yang memegang IP publik langsung (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prinsip penempatan aset agar hanya load balancer atau proxy terkelola yang berada di public subnet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pindahkan seluruh server aplikasi dan worker ke private subnet</li>
<li>Gantikan jump host SSH publik dengan layanan akses berbasis sesi/agent tanpa port terbuka</li>
<li>Audit otomatis berkala terhadap keberadaan IP publik tidak sah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip minimal public exposure membatasi titik masuk internet hanya pada gerbang terkelola yang sudah dilindungi kontrol keamanan berlapis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penurunan jumlah aset terekspos publik melalui P_turun = ((N_awal - N_akhir) / N_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya terdapat 30 instans cloud yang semuanya diberi IP publik. Setelah dipindahkan ke belakang 2 node load balancer, aset yang terekspos langsung menyusut dari 30 menjadi 2 (turun ((30 - 2) / 30) x 100% = 93,33%). Latihan: Hitung penurunan persentase bila 40 instans dipindahkan ke belakang 2 load balancer.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas layanan WAF atau DDoS Shield lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan IGW sebelum masuk ke NAT Gateway pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan public subnet sebagai jalan pintas agar tim pengembang tidak perlu menyiapkan NAT Gateway.</p>
</details>

</details>

<details open><summary><h2>Bab 6: NAT Gateway dan Manajemen Akses Keluar Subnet Privat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur NAT Gateway terkelola, penempatan HA per AZ, perbandingan dengan NAT Instance, serta optimasi biaya egress.</p>

<details open><summary><h3>A. Arsitektur dan Cara Kerja NAT Gateway Terkelola</h3></summary>
<p><em>Translasi many-to-one agar ribuan server privat berbagi satu Elastic IP keluar (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penempatan NAT Gateway di public subnet serta fungsinya melayani trafik keluar satu arah dari private subnet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>NAT Gateway ditempatkan di public subnet dan wajib memiliki Elastic IP</li>
<li>Route table private subnet mengarahkan 0.0.0.0/0 ke ID NAT Gateway</li>
<li>Skalabilitas otomatis hingga puluhan Gbps tanpa pemeliharaan OS oleh pelanggan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>NAT Gateway adalah layanan terkelola penyedia cloud yang memungkinkan instans di subnet privat mengakses layanan internet untuk pembaruan atau API eksternal sambil menolak koneksi masuk yang tidak diminta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kapasitas port konkuren satu IP publik NAT Gateway (sekitar 55.000 port per tujuan IP).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu instans aplikasi membuka rata-rata 500 koneksi simultan menuju satu endpoint API eksternal yang sama, maka 1 Elastic IP NAT Gateway dapat mendukung hingga 55.000 / 500 = 110 instans sebelum terjadi port exhaustion. Latihan: Hitung jumlah instans maksimum bila rata-rata 250 koneksi simultan per instans menuju tujuan sama.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi iptables MASQUERADE Linux (dibahas di Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Mengamankan akses keluar untuk tier aplikasi di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan NAT Gateway di dalam private subnet sehingga gagal menjangkau Internet Gateway.</p>
</details>

<details open><summary><h3>B. Desain High Availability NAT Gateway per Availability Zone</h3></summary>
<p><em>Menghindari kegagalan lintas zona dan biaya data transfer antar AZ (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penempatan satu NAT Gateway pada setiap AZ produksi untuk menjamin toleransi kegagalan zona dan efisiensi biaya. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu NAT Gateway bersifat zonal sehingga tidak otomatis failover lintas AZ</li>
<li>Setiap private route table AZ-x diarahkan khusus ke NAT Gateway di AZ-x</li>
<li>Menghilangkan latensi tambahan dan biaya trafik cross-AZ pada setiap akses keluar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur zonal NAT Gateway memastikan gangguan daya atau jaringan pada satu Availability Zone tidak memutus akses internet keluar milik server produksi di zona lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya data transfer cross-AZ bulanan jika 3.000 GB keluar melewati NAT lokal bukan lintas AZ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan tarif simulasi cross-AZ Rp300/GB (dua arah: keluar zona dan kembali = Rp300/GB sekali lewat), mengarahkan 3.000 GB trafik langsung ke NAT AZ lokal menghemat 3.000 x 300 = Rp900.000 per bulan. Latihan: Hitung penghematan bulanan bila volume trafik 5.000 GB dan tarif simulasi Rp320/GB.</p>
<h4>Batas Cakupan</h4>
<p>Untuk lingkungan dev/testing hemat biaya, satu NAT bersama kadang dapat ditoleransi.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan desain route table per AZ pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Memasang satu NAT Gateway saja di AZ-a untuk melayani produksi di AZ-a, AZ-b, dan AZ-c sekaligus.</p>
</details>

<details open><summary><h3>C. Perbandingan NAT Gateway Terkelola vs NAT Instance Mandiri</h3></summary>
<p><em>Evaluasi aspek keandalan, throughput, biaya, dan beban operasional tim (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan trade-off antara menggunakan layanan NAT Gateway terkelola versus mengelola mesin virtual NAT Instance sendiri. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>NAT Gateway bebas patching OS dan otomatis menskalakan bandwidth tinggi</li>
<li>NAT Instance dapat menekan biaya tetap pada volume trafik rendah di lingkungan lab</li>
<li>NAT Instance membutuhkan menonaktifkan source/destination check dan skrip failover</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan antara NAT Gateway dan NAT Instance menyeimbangkan biaya langganan infrastruktur versus biaya jam kerja pemeliharaan dan risiko kegagalan operasional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung titik impas (break-even) volume trafik bulanan antara kedua opsi berdasarkan biaya simulasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal NAT Gateway berbiaya tetap Rp750.000/bulan + Rp700/GB, sedangkan NAT Instance berbiaya tetap Rp1.200.000/bulan (termasuk pemeliharaan) + Rp0/GB tambahan internal. Selisih biaya tetap adalah Rp450.000. Titik impas volume terjadi pada 450.000 / 700 = 642,86 GB/bulan. Latihan: Hitung titik impas dalam GB bila selisih tetap Rp600.000 dan tarif per GB Rp750.</p>
<h4>Batas Cakupan</h4>
<p>Angka biaya hanya model simulasi untuk latihan analisis arsitektur.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan konsep firewall Linux Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan NAT Instance ukuran kecil di produksi lalu kewalahan saat trafik lonjakan melebihi batas NIC VM.</p>
</details>

<details open><summary><h3>D. Mengatasi Port Exhaustion pada NAT Gateway</h3></summary>
<p><em>Mendeteksi dan memperbaiki kehabisan port keluar saat trafik koneksi tinggi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami indikator metrik error port allocation pada NAT Gateway dan solusi mitigasi melalui penambahan IP sekunder atau HTTP keep-alive. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebab utama: ribuan koneksi pendek menuju satu alamat IP tujuan yang sama</li>
<li>Mitigasi aplikasi: aktifkan HTTP keep-alive dan connection pooling</li>
<li>Mitigasi jaringan: tambahkan Elastic IP sekunder pada NAT Gateway untuk menggandakan pool port</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SNAT port exhaustion terjadi ketika semua nomor port ephemeral yang tersedia pada IP publik NAT Gateway sedang terpakai aktif menuju satu pasangan IP dan port tujuan tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung peningkatan kapasitas port koneksi bila menambahkan 3 Elastic IP sekunder pada NAT Gateway.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 IP publik menyediakan 55.000 port menuju satu tujuan, penambahan 3 IP sekunder (total 4 IP) menaikkan kapasitas menjadi 4 x 55.000 = 220.000 koneksi simultan (kenaikan 300%). Latihan: Hitung kapasitas port maksimum bila sebuah NAT Gateway memakai 5 Elastic IP.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tuning aplikasi backend secara baris kode.</p>
<h4>Keterkaitan</h4>
<p>Mendukung kestabilan sistem bertrafik tinggi.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan error port allocation terjadi berulang tanpa memantau metrik ErrorPortAllocation.</p>
</details>

<details open><summary><h3>E. Penghematan Biaya NAT Menggunakan VPC Endpoint</h3></summary>
<p><em>Mengalihkan trafik layanan cloud internal agar tidak melewati NAT berbayar (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Gateway Endpoint dan Interface Endpoint agar akses ke layanan objek storage atau registry container tetap privat dan hemat biaya. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gateway Endpoint (misalnya ke object storage) umumnya gratis dan diintegrasikan lewat route table</li>
<li>Trafik ke layanan internal tidak perlu keluar ke internet publik lewat NAT</li>
<li>Keamanan meningkat karena data tetap mengalir di backbone privat penyedia cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Endpoint menyediakan koneksi privat langsung antara subnet di dalam VPC dengan layanan terkelola cloud tanpa melewati Internet Gateway maupun NAT Gateway.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya proses data NAT bulanan bila 80% dari 10.000 GB trafik adalah akses object storage.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan tarif pemrosesan NAT simulasi Rp700/GB, mengalihkan 80% trafik (8.000 GB) melalui Gateway Endpoint gratis menghemat 8.000 x 700 = Rp5.600.000 per bulan. Latihan: Hitung penghematan bulanan bila 75% dari 6.000 GB trafik dialihkan dari NAT bertarif Rp750/GB.</p>
<h4>Batas Cakupan</h4>
<p>Detail arsitektur PrivateLink/Endpoint dibahas lebih lanjut pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan efisiensi biaya jaringan pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengunduh terabyte data backup dari object storage melewati NAT Gateway berbayar padahal Gateway Endpoint tersedia gratis.</p>
</details>

</details>

<details open><summary><h2>Bab 7: Security Group: Firewall Virtual Stateful Tingkat Instans</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara kerja Security Group sebagai firewall virtual stateful pada ENI, aturan inbound/outbound, serta referensi antar grup.</p>

<details open><summary><h3>A. Prinsip Kerja Security Group (Allow-Only &amp; Stateful)</h3></summary>
<p><em>Perlindungan langsung di tingkat kartu jaringan virtual setiap sumber daya cloud (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan karakteristik utama Security Group yang hanya memiliki aturan izin (allow) dan otomatis melacak status koneksi balasan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tidak ada aturan eksplisit deny; semua yang tidak diizinkan otomatis ditolak</li>
<li>Bersifat stateful: trafik masuk yang diizinkan otomatis mendapat izin keluar balasannya</li>
<li>Seluruh aturan dievaluasi bersamaan tanpa bergantung pada nomor urutan baris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Security Group adalah firewall virtual stateful yang menempel pada Elastic Network Interface (ENI) sumber daya cloud untuk mengontrol lalu lintas masuk dan keluar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan baris aturan Security Group dibanding aturan stateless dua arah melalui S_hemat = N_stateless - N_stateful.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membuka 8 port layanan aplikasi masuk, firewall stateless memerlukan 8 aturan masuk plus aturan port ephemeral keluar (total 9–16 aturan), sedangkan Security Group cukup 8 aturan masuk saja (hemat hingga 50%). Latihan: Bandingkan jumlah aturan minimum untuk 12 layanan masuk pada model stateful versus stateless dua arah.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan firewall stateless NACL ada pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjadi lapisan pertahanan mikro di dalam subnet Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mencari cara membuat aturan DENY untuk satu IP penyerang di dalam Security Group.</p>
</details>

<details open><summary><h3>B. Referensi Antar Security Group (Chaining)</h3></summary>
<p><em>Mengizinkan akses berdasarkan identitas grup bukan alamat IP statis (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan ID Security Group sebagai sumber aturan masuk agar kebijakan tetap akurat saat jumlah instans berubah dinamis. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tier database hanya menerima port 5432 dari Security Group tier aplikasi</li>
<li>Tier aplikasi hanya menerima port 8080 dari Security Group load balancer</li>
<li>Tidak perlu mengubah aturan setiap kali server aplikasi bertambah atau berganti IP</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Security Group chaining mengikat izin komunikasi antar lapisan aplikasi menggunakan identitas grup logis sehingga tetap konsisten pada lingkungan autoscaling yang dinamis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan pembaruan aturan selama satu bulan jika server autoscaling berganti IP 40 kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aturan memakai IP statis, tim harus mengubah aturan database 40 kali per bulan. Dengan Security Group chaining, jumlah pembaruan manual aturan akibat perubahan IP adalah 0 kali (penghematan 100%). Latihan: Jelaskan mengapa referensi ID SG lebih aman daripada menulis CIDR subnet seluruh VPC pada aturan database.</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan batas referensi SG lintas region atau peering tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip least privilege dari Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan akses port database dari seluruh blok CIDR VPC 10.0.0.0/16 alih-alih hanya dari SG server aplikasi.</p>
</details>

<details open><summary><h3>C. Pembatasan Aturan Egress (Outbound Security Group)</h3></summary>
<p><em>Mencegah eksfiltrasi data dan koneksi tidak sah keluar dari server sensitif (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengganti aturan outbound default all-traffic (0.0.0.0/0) dengan daftar tujuan spesifik pada server database dan backend kritis. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Default outbound Security Group mengizinkan semua trafik keluar ke mana saja</li>
<li>Pembatasan outbound membantu memutus koneksi balik malware (C2 callback)</li>
<li>Minimalisir izin hanya ke endpoint pembaruan patch atau API yang benar-benar diperlukan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembatasan egress (outbound filtering) membatasi server agar hanya dapat menghubungi tujuan yang sudah disetujui sehingga memperkecil dampak apabila aplikasi berhasil diretas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase penyusutan port keluar yang terbuka apabila dari 65.535 port hanya dibuka 2 port (443 dan 5432).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan membatasi outbound dari seluruh port (65.535) menjadi hanya 2 port resmi, pengurangan permukaan port keluar adalah ((65.535 - 2) / 65.535) x 100% = 99,997%. Latihan: Hitung persentase pengurangan port keluar jika hanya 3 port layanan yang diizinkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proxy filter DNS lapisan 7.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi postur keamanan berlapis pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan outbound 0.0.0.0/0 terbuka pada seluruh Security Group database produksi.</p>
</details>

<details open><summary><h3>D. Pengelolaan Batas Aturan dan Desain SG Modular</h3></summary>
<p><em>Menghindari satu Security Group raksasa yang sulit diaudit dan melampaui kuota (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecah aturan Security Group berdasarkan fungsi peran layanan serta memantau kuota aturan per ENI. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hindari menggabungkan aturan web, SSH, database, dan monitoring dalam satu grup</li>
<li>Satu ENI dapat menempel ke beberapa SG sekaligus secara modular</li>
<li>Pantau batas kuota perkalian jumlah SG per ENI dengan jumlah aturan per SG</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Desain Security Group modular memisahkan tanggung jawab kebijakan ke dalam grup kecil yang dapat dipakai ulang sehingga mudah ditinjau oleh tim keamanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total aturan yang dievaluasi pada satu ENI melalui R_total = sum(R_sg_i) dibanding batas kuota.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika satu ENI menempel pada 4 SG yang masing-masing berisi 15, 10, 8, dan 12 aturan, total aturan yang dievaluasi adalah 15 + 10 + 8 + 12 = 45 aturan (masih aman di bawah kuota umum 60–100 aturan per ENI). Latihan: Hitung total aturan ENI bila 5 SG berisi 12, 14, 9, 11, dan 10 aturan.</p>
<h4>Batas Cakupan</h4>
<p>Nilai kuota default berbeda antar penyedia cloud.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah audit kepatuhan Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk seluruh aturan aplikasi berbeda ke satu SG bernama default-all sehingga siapa pun bisa mengakses semua port.</p>
</details>

<details open><summary><h3>E. Audit Otomatis dan Pencegahan Aturan 0.0.0.0/0</h3></summary>
<p><em>Deteksi dini pembukaan port manajemen SSH/RDP ke seluruh internet (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan pemeriksaan konfigurasi otomatis untuk mendeteksi dan memblokir aturan SG berisiko tinggi seperti SSH/RDP publik. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prioritas tertinggi audit: aturan inbound 0.0.0.0/0 pada port 22, 3389, 5432, dan 3306</li>
<li>Pemanfaatan peringatan otomatis saat terjadi perubahan Security Group</li>
<li>Dokumentasi alasan bisnis bila port 80/443 memang harus dibuka ke publik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit otomatis Security Group terus memeriksa konfigurasi aktual terhadap kebijakan keamanan perusahaan agar celah akibat kesalahan manusia segera ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kebersihan SG dari sampel 80 grup jika 76 grup bebas eksposur port berbahaya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tingkat kepatuhan Security Group perusahaan adalah (76 / 80) x 100% = 95,00%, dengan 4 grup tersisa wajib diperbaiki dalam 24 jam. Latihan: Hitung skor kebersihan apabila 114 dari 120 grup bebas dari aturan publik berbahaya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip Lambda/Cloud Function remedi otomatis secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengawasan pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengecekan manual setahun sekali sudah cukup untuk lingkungan cloud yang berubah setiap hari.</p>
</details>

</details>

<details open><summary><h2>Bab 8: Network ACL (NACL): Firewall Virtual Stateless Tingkat Subnet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan peran Network ACL sebagai pertahanan perimeter subnet yang stateless, urutan nomor aturan, dan izin port ephemeral.</p>

<details open><summary><h3>A. Mekanisme Evaluasi Stateless dan Nomor Urut Aturan</h3></summary>
<p><em>Memahami aturan allow/deny bernomor dari nilai terkecil hingga bintang (*) (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana NACL mengevaluasi setiap paket secara independen berdasarkan nomor aturan terendah menuju tertinggi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>NACL mendukung aturan ALLOW maupun DENY secara eksplisit</li>
<li>Evaluasi berhenti segera pada kecocokan nomor urut pertama (first-match)</li>
<li>Aturan bintang (*) di akhir selalu menolak semua trafik yang tidak cocok</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Network Access Control List (NACL) adalah lapisan firewall virtual opsional yang bekerja pada batas subnet secara stateless sehingga melindungi seluruh instans di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan selisih ruang penyisipan aturan baru bila menggunakan kelipatan nomor 100 (100, 200, 300).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan menaruh aturan pada nomor kelipatan 100, administrator memiliki 99 nomor kosong di antara dua aturan berurutan (misal 101 sampai 199) untuk menyisipkan blokir IP darurat kapan saja tanpa merombak tabel. Latihan: Berapa ruang sisipan tersedia bila aturan menggunakan kelipatan 10?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batas maksimum jumlah aturan per NACL di tiap vendor.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Security Group (Bab 7) sebagai lapisan pertahanan kedua.</p>
<h4>Kesalahan umum</h4>
<p>Memberi nomor urut rapat 1, 2, 3 sehingga tidak ada ruang untuk menyisipkan aturan blokir darurat di atasnya.</p>
</details>

<details open><summary><h3>B. Izin Rentang Port Ephemeral untuk Trafik Balasan Stateless</h3></summary>
<p><em>Menghindari terputusnya koneksi sah akibat lupa membuka port balasan klien (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan rentang port ephemeral yang tepat pada aturan inbound/outbound NACL agar balasan TCP tidak terbuang. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karena stateless, koneksi keluar ke port 443 memerlukan izin masuk pada port ephemeral</li>
<li>Rentang standar port ephemeral Linux/IANA: 32.768–60.999 atau 49.152–65.535</li>
<li>Batas aman praktis di cloud umumnya 1024–65535 untuk kompatibilitas lintas OS klien</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Port ephemeral adalah nomor port sumber sementara berangka tinggi yang dipilih oleh sistem operasi klien saat menginisiasi koneksi jaringan baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah port yang dicakup rentang ephemeral 1024 hingga 65535 melalui N_port = 65.535 - 1.024 + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rentang ephemeral 1024–65535 mencakup 65.535 - 1.024 + 1 = 64.512 nomor port TCP/UDP. Latihan: Hitung jumlah port dalam rentang Linux 32.768 hingga 60.999.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi sysctl ip_local_port_range Linux.</p>
<h4>Keterkaitan</h4>
<p>Poin kesalahan paling umum saat mengonfigurasi NACL produksi.</p>
<h4>Kesalahan umum</h4>
<p>Membuka port 443 outbound pada NACL subnet privat namun lupa membuka rentang ephemeral inbound sehingga unduhan patch macet.</p>
</details>

<details open><summary><h3>C. Pemblokiran Eksplisit IP Penyerang di Tingkat Subnet</h3></summary>
<p><em>Pemanfaatan aturan DENY pada NACL untuk menghentikan trafik berbahaya sedini mungkin (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menempatkan aturan DENY pada nomor kecil NACL guna memblokir alamat IP atau subnet penyerang sebelum mencapai Security Group. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>NACL adalah lokasi tepat untuk memblokir IP sumber tertentu secara eksplisit</li>
<li>Hanya berlaku bagi trafik yang melintasi batas subnet (bukan trafik intra-subnet)</li>
<li>Evaluasi rutin agar daftar blokir statis tidak memenuhi batas kuota NACL</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Explicit deny di NACL memungkinkan tim keamanan menghentikan lalu lintas dari alamat IP berbahaya di pintu masuk subnet tanpa mengubah konfigurasi setiap Security Group.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kuota NACL terpakai bila batas rekomendasi 20 aturan dan sudah terisi 14 aturan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pemakaian kuota aturan NACL saat ini adalah (14 / 20) x 100% = 70,00%, menyisakan 6 slot sebelum disarankan memakai WAF atau firewall terkelola. Latihan: Hitung persentase kuota bila 18 dari 20 slot aturan NACL telah terisi.</p>
<h4>Batas Cakupan</h4>
<p>Untuk blokir ribuan IP dinamis gunakan WAF/Network Firewall bukan NACL.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan kapan memakai NACL dibanding SG pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memblokir komunikasi antar dua server di dalam subnet yang sama menggunakan NACL.</p>
</details>

<details open><summary><h3>D. Perbandingan Strategis NACL vs Security Group</h3></summary>
<p><em>Menyusun pembagian peran agar kedua lapisan tidak tumpang tindih rumit (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan lingkup, status koneksi, aturan deny, dan urutan evaluasi antara NACL dan Security Group. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Security Group bekerja di tingkat ENI, stateful, hanya allow, evaluasi bersama</li>
<li>NACL bekerja di tingkat subnet, stateless, allow &amp; deny, evaluasi berurutan</li>
<li>Penggunaan praktis: SG untuk kontrol ketat aplikasi, NACL untuk guardrail subnet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menggabungkan NACL dan Security Group menciptakan pertahanan berlapis yang menjaga agar satu kesalahan konfigurasi di tingkat instans tidak langsung membuka subnet sensitif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung probabilitas gagal lolos apabila kedua kontrol dievaluasi independen (misal SG lolos 0,05 dan NACL lolos 0,10).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika peluang salah konfigurasi SG adalah 0,05 dan NACL 0,10 secara independen, peluang trafik terlarang menembus kedua lapisan sekaligus turun menjadi 0,05 x 0,10 = 0,005 (0,50%). Latihan: Hitung peluang tembus gabungan bila peluang gagal masing-masing 0,04 dan 0,15.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur Network Firewall stateful terkelola penuh.</p>
<h4>Keterkaitan</h4>
<p>Mengikat Bab 7 dan Bab 8 menjadi satu strategi di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menduplikasi seluruh aturan kompleks aplikasi ke NACL sehingga menyulitkan pemeliharaan harian.</p>
</details>

<details open><summary><h3>E. Asosiasi NACL dan Pencegahan Gangguan Lintas Subnet</h3></summary>
<p><em>Prosedur aman memodifikasi NACL produksi dan rollback cepat (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan praktik uji perubahan NACL yang hati-hati karena satu aturan salah dapat langsung memutus seluruh server dalam subnet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap subnet hanya menempel pada tepat satu NACL dalam satu waktu</li>
<li>Periksa dampak terhadap seluruh tier yang berbagi subnet sebelum menerapkan DENY</li>
<li>Catat aturan lama sebelum melakukan modifikasi agar mudah dikembalikan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Asosiasi NACL bersifat satu-ke-banyak: satu NACL dapat melindungi banyak subnet, sehingga setiap perubahan langsung memengaruhi seluruh sumber daya di subnet tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah instans terdampak bila satu NACL melindungi 3 subnet masing-masing berisi 25 instans.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengubah aturan DENY secara keliru pada NACL bersama tersebut langsung memengaruhi 3 x 25 = 75 instans sekaligus. Latihan: Hitung jumlah instans terdampak bila 1 NACL menempel pada 4 subnet berisi rata-rata 18 instans.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deployment Terraform/CloudFormation.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembahasan pertahanan terpadu cloud pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengedit langsung NACL produksi utama tanpa memisahkan subnet pengujian terlebih dahulu.</p>
</details>

</details>

<details open><summary><h2>Bab 9: Keamanan Berlapis Cloud: Network Firewall dan Private DNS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan pertahanan cloud lanjutan seperti Cloud Network Firewall, pemfilteran DNS, serta mekanisme akses privat aman ke server.</p>

<details open><summary><h3>A. Cloud Network Firewall Stateful dan Inspeksi Domain</h3></summary>
<p><em>Penyaringan trafik keluar berdasarkan nama domain FQDN dan aturan IPS (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran Cloud Network Firewall terkelola dalam menyediakan penyaringan FQDN, DPI, dan aturan bergaya Suricata/Snort. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan firewall endpoint di subnet khusus (firewall subnet) per AZ</li>
<li>Pemfilteran trafik egress berbasis nama domain (SNI TLS dan HTTP Host)</li>
<li>Integrasi mudah dengan arsitektur Transit Gateway untuk inspeksi terpusat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cloud Network Firewall adalah layanan firewall terkelola berkinerja tinggi yang menyediakan inspeksi paket mendalam dan pemfilteran domain di tingkat VPC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penurunan kompleksitas manajemen bila 10 VPC menggunakan 1 VPC inspeksi terpusat dibanding 10 firewall terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan memusatkan inspeksi pada 1 VPC firewall bersama, jumlah klaster aturan yang harus dirawat turun dari 10 menjadi 1 (pengurangan ((10 - 1) / 10) x 100% = 90,00%). Latihan: Hitung pengurangan persentase bila 8 VPC memakai 1 klaster inspeksi terpusat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan aturan Suricata lengkap (analog dengan Snort Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pertahanan VPC dengan Transit Gateway pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan server aplikasi langsung di dalam firewall subnet yang sama sehingga memutus alur perutean inspeksi.</p>
</details>

<details open><summary><h3>B. DNS Firewall dan Resolusi Domain Privat di Cloud</h3></summary>
<p><em>Mencegah koneksi ke domain berbahaya sejak tahap resolusi nama DNS (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan DNS Resolver privat dan aturan DNS Firewall untuk memblokir eksfiltrasi DNS maupun domain phishing. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemanfaatan zona DNS privat (Private Hosted Zone) untuk nama layanan internal</li>
<li>Daftar putih/hitam domain pada DNS Firewall di tingkat VPC</li>
<li>Pencatatan kueri DNS (query logging) untuk deteksi anomali cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DNS Firewall memantau dan menyaring permintaan resolusi nama domain dari seluruh subnet VPC sebelum koneksi TCP/UDP sempat dibentuk menuju alamat berbahaya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kueri berbahaya yang terdeteksi lebih awal bila dari 200.000 kueri harian terdapat 1.200 blokir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proporsi ancaman yang dicegat di lapisan DNS adalah (1.200 / 200.000) x 100% = 0,60%, menghemat pemrosesan lebih lanjut pada firewall dan load balancer. Latihan: Hitung persentase kueri terblokir jika 1.500 dari 250.000 kueri harian diblokir.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas DNSSEC untuk domain publik.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan pemblokiran DNSBL pada Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan server privat menggunakan DNS publik luar sehingga kebijakan DNS Firewall internal terlewati.</p>
</details>

<details open><summary><h3>C. Hybrid DNS Forwarding Antara Cloud dan On-Premises</h3></summary>
<p><em>Menyatukan resolusi nama domain internal agar mulus melintasi Direct Connect (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang Inbound dan Outbound DNS Resolver Endpoint agar kantor pusat dan VPC cloud saling mengenali nama host internal. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inbound endpoint menerima kueri DNS dari server on-premises menuju domain privat cloud</li>
<li>Outbound endpoint meneruskan kueri domain perusahaan dari cloud ke Active Directory kantor</li>
<li>Aturan conditional forwarding berbasis nama domain spesifik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hybrid DNS forwarding memungkinkan perangkat di kantor pusat memanggil layanan cloud menggunakan nama domain ramah alih-alih mengingat alamat IP internal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi penghematan latensi DNS bila menggunakan caching resolver lokal dibanding kueri lintas WAN.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kueri lintas VPN/WAN memerlukan 25 ms sementara cache lokal resolver hanya 1 ms, dan rasio cache hit adalah 85%, rata-rata waktu resolusi menjadi (0,85 x 1) + (0,15 x 25) = 0,85 + 3,75 = 4,60 ms (hemat 81,60%). Latihan: Hitung rata-rata waktu resolusi bila cache hit 80% dengan latensi lokal 2 ms dan WAN 30 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas replikasi zona Active Directory penuh.</p>
<h4>Keterkaitan</h4>
<p>Mendukung operasional hybrid pada Bab 12 dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengatur forwarding DNS tanpa aturan loop prevention sehingga kueri berputar tanpa henti antara cloud dan kantor.</p>
</details>

<details open><summary><h3>D. Akses Administrasi Server Privat Tanpa Bastion Publik</h3></summary>
<p><em>Menggantikan port SSH publik menggunakan tunnel agen terkelola (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghapus kebutuhan membuka port 22/3389 ke internet dengan memanfaatkan manajemen sesi berbasis IAM dan enkripsi HTTPS keluar. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Seluruh sesi admin diautentikasi lewat peran IAM dan tercatat lengkap dalam log audit</li>
<li>Tidak memerlukan IP publik, pembukaan port masuk Security Group, atau pengelolaan kunci SSH</li>
<li>Mengurangi biaya menjalankan mesin virtual bastion 24x7</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Akses manajemen tanpa bastion (bastionless access) memanfaatkan kanal keluar terenkripsi dari agen server menuju kontrol panel cloud sehingga menghilangkan eksposur port administrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya tahunan dengan mematikan 2 mesin bastion virtual seharga simulasi Rp600.000/bulan per unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mematikan 2 VM bastion menghemat 2 x 600.000 x 12 = Rp14.400.000 per tahun selain memangkas beban patching dan audit port 22. Latihan: Hitung penghematan tahunan bila 3 VM bastion @Rp500.000/bulan dihapus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen hak istimewa PAM pihak ketiga.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip minimal eksposur dari Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Tetap membiarkan port SSH 22 terbuka ke 0.0.0.0/0 pada server bastion lama.</p>
</details>

<details open><summary><h3>E. Checklist Keamanan Berlapis VPC Sebelum Masuk Produksi</h3></summary>
<p><em>Verifikasi akhir isolasi subnet, SG, NACL, DNS, dan audit akses (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit kelengkapan kontrol keamanan dasar VPC sebelum memindahkan beban kerja produksi pelanggan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Database berada di isolated subnet tanpa rute internet maupun IP publik</li>
<li>Seluruh SG tidak membuka port 22/3389/DB ke 0.0.0.0/0</li>
<li>VPC Flow Logs dan DNS query logging aktif menuju penyimpanan terpusat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Checklist pra-produksi menjamin seluruh standar keamanan dasar cloud telah terverifikasi secara konsisten sebelum layanan dibuka kepada pelanggan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kesiapan pra-produksi bila dari 15 item kontrol wajib sebanyak 15 terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor kesiapan mencapai (15 / 15) x 100% = 100,00%, menandakan VPC aman untuk masuk tahap produksi. Latihan: Hitung persentase kesiapan jika 13 dari 16 item sudah selesai diverifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup uji penetrasi aplikasi web.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok dasar VPC sebelum konektivitas lanjutan di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Langsung meluncurkan aplikasi produksi dengan rencana mengamankan jaringan belakangan.</p>
</details>

</details>

<details open><summary><h2>Bab 10: VPC Endpoint dan PrivateLink untuk Konektivitas Privat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan Gateway Endpoint dan Interface Endpoint (PrivateLink) untuk menjaga lalu lintas layanan tetap di dalam jaringan privat penyedia cloud.</p>

<details open><summary><h3>A. Perbedaan Gateway Endpoint vs Interface Endpoint</h3></summary>
<p><em>Memilih mekanisme rute tabel gratis versus ENI privat berfitur lintas jaringan (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan karakteristik teknis antara Gateway Endpoint (khusus layanan tertentu) dan Interface Endpoint berbasis PrivateLink. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gateway Endpoint bekerja melalui entri prefix list di dalam route table VPC</li>
<li>Interface Endpoint membuat ENI ber-IP privat di dalam subnet dengan perlindungan SG</li>
<li>Interface Endpoint dapat diakses dari kantor pusat melewati VPN atau Direct Connect</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Endpoint menjaga komunikasi antara VPC dan layanan cloud tetap mengalir di jaringan backbone privat tanpa melintasi internet publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung perbandingan biaya bulanan jika hanya memakai Gateway Endpoint gratis untuk object storage dibandingkan 2 Interface Endpoint berbiaya simulasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 2 AZ memakai Interface Endpoint seharga simulasi Rp150.000/AZ/bulan + Rp150/GB (2.000 GB), total biaya adalah Rp300.000 + Rp300.000 = Rp600.000/bulan. Untuk object storage murni dari dalam VPC saja, Gateway Endpoint menghemat 100% biaya tersebut. Latihan: Hitung penghematan bulanan bila Interface Endpoint berbiaya Rp200.000/AZ untuk 3 AZ plus 1.000 GB @Rp150/GB.</p>
<h4>Batas Cakupan</h4>
<p>Untuk akses object storage dari on-premises melalui Direct Connect, Interface Endpoint tetap dibutuhkan.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti optimasi biaya NAT Gateway dari Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengakses Gateway Endpoint secara langsung dari jaringan kantor cabang melewati Direct Connect.</p>
</details>

<details open><summary><h3>B. Arsitektur PrivateLink untuk Publikasi Layanan Privat</h3></summary>
<p><em>Berbagi API antar VPC atau akun berbeda tanpa mengekspos ke internet maupun peering (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang layanan produsen dan konsumen menggunakan PrivateLink agar tidak terjadi masalah overlapping CIDR antar organisasi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sangat cocok saat VPC klien dan penyedia memiliki rentang IP CIDR yang sama</li>
<li>Akses bersifat searah: konsumen memanggil produsen tanpa akses balik</li>
<li>Koneksi terhubung langsung ke Network Load Balancer produsen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PrivateLink mengekspos satu layanan aplikasi tertentu ke dalam VPC lain sebagai antarmuka IP privat lokal tanpa membuka perutean penuh antar kedua jaringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan risiko eksposur lateral bila 1 layanan dibuka via PrivateLink dibanding membuka peering penuh ke 50 server.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dibandingkan membuka peering penuh ke subnet berisi 50 server, PrivateLink membatasi eksposur tepat pada 1 endpoint layanan (pengurangan 49 server atau 98,00%). Latihan: Hitung persentase pengurangan eksposur bila 1 endpoint menggantikan akses peering ke 40 server.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perizinan lintas akun IAM detail.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi keterbatasan VPC Peering pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Membuka VPC Peering dua arah penuh hanya untuk mengakses satu endpoint API mitra pihak ketiga.</p>
</details>

<details open><summary><h3>C. Endpoint Policy untuk Kontrol Akses Halus</h3></summary>
<p><em>Membatasi layanan, bucket, atau akun mana saja yang boleh diakses lewat endpoint (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis kebijakan JSON pada VPC Endpoint agar server di subnet privat hanya dapat mengakses sumber daya resmi perusahaan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip hak akses minimum diterapkan pada tingkat jalur jaringan endpoint</li>
<li>Mencegah eksfiltrasi data menuju bucket penyimpanan milik akun eksternal</li>
<li>Penggabungan dengan kebijakan IAM pengguna untuk pertahanan ganda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Endpoint Policy adalah dokumen kebijakan akses yang ditempelkan langsung ke endpoint guna membatasi siapa dan sumber daya mana yang boleh menggunakan jalur privat tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio pembatasan akses bila dari 20 bucket di organisasi hanya 2 bucket produksi yang diizinkan lewat endpoint.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan membatasi akses hanya ke 2 bucket dari 20 bucket yang ada, eksposur data menyusut sebesar ((20 - 2) / 20) x 100% = 90,00%. Latihan: Hitung persentase pengurangan akses bila hanya 3 dari 25 sumber daya diizinkan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan kebijakan IAM panjang baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kepatuhan perlindungan data Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kebijakan endpoint default Allow * sehingga server tetap dapat mengirim data ke akun pribadi pihak luar.</p>
</details>

<details open><summary><h3>D. Resolusi Private DNS pada Interface Endpoint</h3></summary>
<p><em>Memastikan aplikasi tetap memakai alamat FQDN resmi tanpa mengubah kode (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan fitur Private DNS name pada Interface Endpoint agar nama domain standar layanan otomatis mengarah ke IP privat VPC. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aplikasi tidak perlu diubah konfigurasinya saat berpindah dari internet publik ke PrivateLink</li>
<li>Wajib mengaktifkan opsi DNS support dan DNS hostnames pada VPC</li>
<li>Hindari konflik nama apabila menghubungkan beberapa VPC lewat Transit Gateway</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Private DNS pada Interface Endpoint secara transparan mengganti hasil resolusi alamat layanan cloud publik menjadi alamat IP privat lokal milik ENI di dalam VPC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu pengembangan yang dihemat bila 12 microservices tidak perlu diubah konfigurasi endpoint-nya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila pembaruan manual konfigurasi dan pengujian ulang tiap microservice memakan waktu 4 jam, Private DNS menghemat 12 x 4 = 48 jam kerja tim pengembang. Latihan: Hitung jam kerja yang dihemat untuk 18 microservices dengan estimasi 3 jam per layanan.</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan arsitektur terpusat DNS bila memakai banyak VPC.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan hybrid DNS pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan Private DNS tanpa mengaktifkan DNS hostnames di VPC sehingga resolusi tetap keluar ke internet.</p>
</details>

<details open><summary><h3>E. Pola Desain VPC Endpoint Terpusat pada Multi-Account</h3></summary>
<p><em>Menekan biaya tetap ENI dengan berbagi satu kumpulan endpoint di jaringan hub (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pola Shared Services VPC yang menampung Interface Endpoint bersama bagi puluhan akun spoke perusahaan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghindari duplikasi puluhan Interface Endpoint identik di setiap VPC kecil</li>
<li>Integrasi resolusi DNS terpusat melalui Private Hosted Zone yang dibagikan</li>
<li>Analisis trade-off antara penghematan biaya tetap vs tambahan trafik hub</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemusatan VPC Endpoint pada akun layanan bersama meminimalkan biaya tetap bulanan dengan memanfaatkan Transit Gateway sebagai penghubung antar VPC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya tetap bulanan apabila 10 VPC masing-masing mengurangi 3 Interface Endpoint per AZ (2 AZ) menjadi terpusat di 1 VPC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tanpa pemusatan, terdapat 10 x 3 x 2 = 60 ENI endpoint. Dengan pemusatan, hanya tersisa 3 x 2 = 6 ENI endpoint (pengurangan 54 ENI atau 90,00%). Jika biaya simulasi Rp150.000/ENI/bulan, penghematannya mencapai 54 x 150.000 = Rp8.100.000/bulan. Latihan: Hitung penghematan bulanan bila 8 VPC berbagi 4 jenis endpoint di 2 AZ dengan tarif simulasi Rp160.000/ENI.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen billing organisasi cloud.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar langsung ke Transit Gateway pada Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Memusatkan endpoint namun melupakan pembagian zona DNS sehingga aplikasi spoke tetap memanggil IP publik.</p>
</details>

</details>

<details open><summary><h2>Bab 11: Transit Gateway dan Topologi Hub-and-Spoke Multi-VPC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyederhanaan interkoneksi puluhan VPC dan jaringan on-premises menggunakan Transit Gateway sebagai router hub terpusat.</p>

<details open><summary><h3>A. Keterbatasan VPC Peering dan Peran Transit Gateway</h3></summary>
<p><em>Mengubah topologi jaring laba-laba kompleks menjadi satu hub perutean terpusat (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kompleksitas pemeliharaan koneksi VPC Peering Full Mesh versus Transit Gateway (TGW) hub-and-spoke. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit Gateway bertindak sebagai cloud router regional yang mendukung routing transitif</li>
<li>Menghubungkan ratusan VPC, koneksi Site-to-Site VPN, dan Direct Connect dalam satu titik</li>
<li>Pengelolaan tabel rute terpusat melalui attachment dan route table TGW</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transit Gateway (TGW) adalah layanan hub jaringan cloud terkelola yang menyederhanakan koneksi antar banyak VPC dan jaringan lokal tanpa perlu membentuk peering berpasangan satu per satu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan koneksi bila beralih dari Full Mesh ke Hub-and-Spoke untuk N VPC melalui K_hemat = (N x (N - 1) / 2) - N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 15 VPC, Full Mesh Peering memerlukan (15 x 14) / 2 = 105 koneksi peering. Dengan Transit Gateway, hanya dibutuhkan 15 attachment VPC (hemat 90 koneksi atau 85,71%). Latihan: Hitung penghematan jumlah koneksi untuk 20 VPC.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fitur peering TGW lintas benua secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi batasan non-transitif VPC Peering dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Tetap membangun puluhan koneksi peering manual ketika organisasi sudah memiliki lebih dari 8 VPC.</p>
</details>

<details open><summary><h3>B. Transit Gateway Attachment, Route Table, dan Segmentasi</h3></summary>
<p><em>Isolasi domain produksi, pengembangan, dan layanan bersama di dalam satu hub (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang beberapa tabel rute TGW untuk memisahkan komunikasi lingkungan Prod dan Dev secara ketat sambil berbagi akses ke Shared Services. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan association dan propagation pada route table Transit Gateway</li>
<li>VPC Prod dan VPC Dev tidak dapat saling berkomunikasi meski terhubung ke TGW sama</li>
<li>VPC Shared Services dan koneksi hybrid dapat diakses oleh keduanya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Segmentasi Transit Gateway menggunakan tabel rute terpisah memungkinkan satu router hub melayani berbagai domain keamanan tanpa mencampur lalu lintas lingkungan berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah domain isolasi bila satu TGW memiliki route table untuk Prod, Non-Prod, Inspection, dan Hybrid (4 domain).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan memisahkan 4 tabel rute khusus (Prod, Non-Prod, Inspection, Hybrid), organisasi memperoleh isolasi penuh tanpa perlu membeli 4 Transit Gateway terpisah (penghematan 75% overhead hub). Latihan: Hitung pengurangan jumlah hub apabila 1 TGW menggantikan 5 router hub terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batasan kuota maksimum route per TGW.</p>
<h4>Keterkaitan</h4>
<p>Mendukung prinsip isolasi lingkungan dari Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan seluruh attachment ke default route table TGW sehingga lingkungan development bebas mengakses produksi.</p>
</details>

<details open><summary><h3>C. Pola Centralized Egress dan VPC Inspeksi Trafik</h3></summary>
<p><em>Mengarahkan seluruh trafik keluar dan antar-VPC melalui satu klaster firewall (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang arsitektur centralized egress dan traffic inspection agar semua VPC spoke melewati firewall pusat sebelum menuju internet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghilangkan kebutuhan memasang NAT Gateway terpisah pada puluhan VPC spoke kecil</li>
<li>Semua trafik 0.0.0.0/0 dari spoke dikirim ke TGW lalu diarahkan ke Inspection/Egress VPC</li>
<li>Kewajiban mode appliance pada TGW attachment agar trafik pergi-pulang tetap simetris di AZ sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Centralized egress memusatkan NAT Gateway dan firewall inspeksi di satu VPC khusus agar kebijakan keamanan konsisten dan biaya perangkat jaringan terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan jumlah NAT Gateway bila 12 VPC spoke (@2 AZ) beralih ke 1 Centralized Egress VPC (@2 AZ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya dibutuhkan 12 x 2 = 24 NAT Gateway. Dengan pemusatan, cukup 1 x 2 = 2 NAT Gateway (hemat 22 NAT Gateway). Dengan biaya simulasi Rp750.000/unit/bulan, penghematan biaya tetap mencapai 22 x 750.000 = Rp16.500.000/bulan. Latihan: Hitung penghematan biaya tetap bulanan bila 8 VPC spoke (@2 AZ) dipusatkan dengan tarif simulasi Rp700.000/NAT.</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan tambahan biaya pemrosesan GB di Transit Gateway saat menghitung total TCO.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan NAT Gateway (Bab 6) dan Network Firewall (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Melupakan aktivasi Appliance Mode pada attachment VPC inspeksi sehingga trafik asimetris diputus oleh firewall.</p>
</details>

<details open><summary><h3>D. ECMP dan Agregasi Bandwidth Multi-VPN di Transit Gateway</h3></summary>
<p><em>Menggabungkan beberapa tunnel VPN IPSec untuk melampaui batas 1,25 Gbps (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan Equal-Cost Multi-Path (ECMP) pada Transit Gateway agar throughput VPN hybrid dapat diskalakan secara horizontal. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu tunnel IPSec cloud standar umumnya dibatasi sekitar 1,25 Gbps</li>
<li>ECMP membagi aliran trafik secara merata melintasi beberapa koneksi VPN paralel</li>
<li>Kewajiban menggunakan BGP dinamis dan nilai AS-Path setara di semua tunnel</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Equal-Cost Multi-Path (ECMP) adalah mekanisme perutean yang menyebarkan aliran lalu lintas secara paralel melalui beberapa jalur dengan metrik biaya sama guna meningkatkan kapasitas agregat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total kapasitas bandwidth teoritis dengan menggabungkan N koneksi VPN masing-masing 1,25 Gbps melalui B_agg = N x 1,25.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan menggabungkan 4 koneksi Site-to-Site VPN paralel melalui ECMP di Transit Gateway, kapasitas teoritis naik menjadi 4 x 1,25 = 5,00 Gbps. Latihan: Hitung kapasitas agregat teoritis apabila 6 koneksi VPN 1,25 Gbps digabung dengan ECMP.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku apabila kedua sisi mendukung BGP ECMP.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif cepat sebelum Direct Connect aktif di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan ECMP dengan panjang AS-Path yang berbeda antar tunnel sehingga trafik tetap hanya lewat satu jalur.</p>
</details>

<details open><summary><h3>E. Evaluasi Biaya dan Kapan Memilih Peering vs Transit Gateway</h3></summary>
<p><em>Kerangka keputusan teknis berbasis jumlah VPC, pola trafik, dan anggaran (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan titik optimal kapan sebuah perusahaan cukup memakai VPC Peering dibanding harus mengadopsi Transit Gateway. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>VPC Peering hemat biaya untuk koneksi antar 2–4 VPC dengan trafik volume sangat besar</li>
<li>Transit Gateway unggul pada efisiensi operasional saat jumlah VPC tumbuh di atas 5</li>
<li>Strategi hibrida: pakai TGW untuk semua, tetapi beri jalur Peering khusus untuk trafik replikasi raksasa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pendekatan hibrida memadukan kemudahan manajemen Transit Gateway dengan efisiensi biaya VPC Peering bagi pasangan beban kerja bertrafik terabyte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya pemrosesan data bila 50.000 GB replikasi database dialihkan dari TGW (simulasi Rp300/GB) ke Peering langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengalihkan 50.000 GB trafik intra-region dari TGW ke Peering langsung memangkas biaya perantara sebesar 50.000 x 300 = Rp15.000.000/bulan. Latihan: Hitung penghematan bulanan bila 30.000 GB dialihkan dari TGW bertarif simulasi Rp280/GB.</p>
<h4>Batas Cakupan</h4>
<p>Tarif data TGW dan peering dapat bervariasi antar region.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok konektivitas internal cloud sebelum masuk ke konektivitas hybrid di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa seluruh trafik replikasi big data melewati Transit Gateway tanpa mengevaluasi biaya per gigabyte.</p>
</details>

</details>

<details open><summary><h2>Bab 12: Site-to-Site VPN Cloud untuk Konektivitas Hybrid</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyambungan jaringan on-premises ke cloud melalui layanan Site-to-Site VPN terkelola yang dilengkapi dua tunnel redundan.</p>

<details open><summary><h3>A. Arsitektur Site-to-Site VPN Cloud dan Dual Tunnel Redundancy</h3></summary>
<p><em>Pemanfaatan dua endpoint VPN terpisah di zona berbeda untuk toleransi gangguan (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami komponen Virtual Private Gateway (VGW) atau TGW, Customer Gateway (CGW), serta pasangan dua tunnel IPSec aktif. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap koneksi Site-to-Site VPN cloud otomatis menyediakan 2 tunnel independen</li>
<li>Customer Gateway merepresentasikan router/firewall kantor pusat yang memegang IP publik</li>
<li>Konfigurasi wajib mengaktifkan kedua tunnel agar SLA konektivitas terpenuhi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Site-to-Site VPN terkelola cloud membangun terowongan IPSec terenkripsi melewati internet publik antara datacenter perusahaan dengan VPC cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ketersediaan gabungan bila masing-masing dari 2 tunnel IPSec memiliki uptime 99,5%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan kedua tunnel aktif di perangkat atau AZ terpisah, ketersediaan gabungan meningkat menjadi 1 - (0,005 x 0,005) = 0,999975 (99,9975%). Latihan: Hitung ketersediaan gabungan bila masing-masing tunnel memiliki uptime 99,2%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi IPSec Linux dasar (telah dibahas di Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan jaringan kantor ke arsitektur VPC pada Bab 2 sampai Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengonfigurasi satu tunnel saja sehingga koneksi terputus saat penyedia cloud melakukan pemeliharaan rutin.</p>
</details>

<details open><summary><h3>B. Static Routing vs Dynamic Routing (BGP) pada VPN Cloud</h3></summary>
<p><em>Keunggulan BGP untuk failover otomatis dan pembelajaran rute tanpa intervensi (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan penerapan rute statis sederhana dengan dynamic routing BGP pada interkoneksi cloud hybrid. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rute statis cocok untuk lab atau router cabang lama yang tidak mendukung BGP</li>
<li>BGP otomatis memindahkan trafik ke tunnel kedua dalam hitungan detik bila tunnel pertama down</li>
<li>Penggunaan ASN privat (64512–65534) untuk sesi eBGP antara kantor dan cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Border Gateway Protocol (BGP) memungkinkan router kantor dan gateway cloud saling bertukar daftar prefiks jaringan secara dinamis serta mendeteksi putusnya tunnel melalui mekanisme keepalive.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah nomor ASN privat 16-bit yang tersedia antara 64.512 hingga 65.534 melalui N_asn = 65.534 - 64.512 + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ruang ASN privat 16-bit standar menyediakan 65.534 - 64.512 + 1 = 1.023 nomor AS unik untuk berbagai datacenter dan gateway cloud perusahaan. Latihan: Berapa banyak nomor ASN privat yang tersisa apabila organisasi sudah memakai 48 nomor ASN?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ASN privat 32-bit secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi Direct Connect pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nomor AS yang sama persis di sisi cloud dan on-premises sehingga pembentukan sesi eBGP ditolak.</p>
</details>

<details open><summary><h3>C. Tuning IPSec: IKEv2, AES-256-GCM, MTU, dan DPD</h3></summary>
<p><em>Memastikan kinerja throughput stabil dan keamanan enkripsi mutakhir di jalur cloud (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyetel parameter kriptografi IKEv2 dan TCP MSS clamping agar tidak terjadi fragmentasi paket melewati tunnel cloud. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih IKEv2 dengan cipher AES-256-GCM dan DH Group 19/20 bila didukung perangkat kantor</li>
<li>Setel MTU tunnel 1.400–1.420 byte dan MSS clamping 1.360–1.379 byte</li>
<li>Aktifkan Dead Peer Detection (DPD) dengan interval singkat untuk failover cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tuning parameter IPSec memastikan terowongan hybrid cloud aman secara kriptografis sekaligus bebas dari masalah koneksi aplikasi yang melambat akibat fragmentasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ukuran MSS aman pada VPN cloud apabila MTU link 1.500 byte, overhead total 80 byte, dan IP+TCP 40 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ukuran MSS aman adalah 1.500 - 80 - 40 = 1.380 byte. Latihan: Hitung MSS aman apabila MTU link PPPoE 1.492 byte, overhead 80 byte, dan IP+TCP 40 byte.</p>
<h4>Batas Cakupan</h4>
<p>Rincian algoritma IKEv2 dan ESP telah dibahas mendalam di Buku 34.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada konfigurasi firewall kantor (pfSense/FortiGate) di Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan MSS default tanpa clamping sehingga unggahan berkas besar menuju cloud selalu timeout.</p>
</details>

<details open><summary><h3>D. VPN Cloud untuk Akses Cabang Tanpa Direct Connect</h3></summary>
<p><em>Solusi cepat dan ekonomis bagi cabang regional berskala kecil hingga menengah (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang konektivitas puluhan cabang kecil menuju cloud menggunakan kombinasi internet lokal dan tunnel IPSec terkelola. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Waktu aktif cepat dalam hitungan jam dibanding berminggu-minggu untuk fiber khusus</li>
<li>Biaya tetap rendah tanpa perlu kontrak sirkuit fisik operator telekomunikasi</li>
<li>Cocok untuk beban kerja ERP cabang atau sebagai jalur cadangan Direct Connect</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Site-to-Site VPN berbasis internet menyediakan jalur hybrid yang lincah dan ekonomis bagi kantor cabang yang belum memerlukan jaminan latensi tetap fiber privat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu implementasi yang dihemat untuk menghubungkan 5 cabang dengan VPN (2 hari/cabang) dibanding sirkuit privat (45 hari/cabang).</p>
<h4>Contoh &amp; latihan</h4>
<p>Total waktu deployment paralel berurutan dapat dihemat secara drastis: 45 - 2 = 43 hari lebih cepat (penurunan 95,56%). Latihan: Hitung selisih hari jika VPN memakan 3 hari dan sirkuit khusus memakan 30 hari.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menjamin latensi dan jitter stabil seperti Direct Connect.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan perbandingan terhadap Direct Connect pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan VPN internet murah untuk replikasi database transaksi perbankan berlatensi kritis.</p>
</details>

<details open><summary><h3>E. Pemantauan Status Tunnel dan Peringatan Failover</h3></summary>
<p><em>Integrasi status up/down tunnel cloud ke sistem alerting NOC (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memantau metrik TunnelState, TunnelDataIn, dan TunnelDataOut untuk mendeteksi saat salah satu tunnel cadangan diam-diam terputus. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peringatan segera jika jumlah tunnel aktif turun dari 2 menjadi 1</li>
<li>Pemantauan rasio kehilangan paket dan jitter pada koneksi internet ISP kantor</li>
<li>Catatan uji failover periodik setiap kuartal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemantauan redundansi tunnel VPN memastikan jalur cadangan tetap sehat dan siap mengambil alih kapan pun tautan utama terputus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase kehilangan redundansi bila dari 20 tunnel (10 pasangan HA), 3 tunnel individual sedang berstatus DOWN.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proporsi tunnel sehat saat ini adalah ((20 - 3) / 20) x 100% = 85,00%, menandakan 3 lokasi sedang berjalan tanpa redundansi penuh dan perlu segera diperiksa. Latihan: Hitung persentase tunnel sehat jika 2 dari 16 tunnel sedang DOWN.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi Zabbix secara detail (lihat Buku 33).</p>
<h4>Keterkaitan</h4>
<p>Menutup blok VPN Cloud sebelum masuk ke Direct Connect pada Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Tidak pernah menyalakan peringatan ketika satu dari dua tunnel down karena koneksi ke cloud masih terasa normal.</p>
</details>

</details>

<details open><summary><h2>Bab 13: Arsitektur Direct Connect: Koneksi Privat Dedicated ke Cloud</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan konsep koneksi fiber privat Direct Connect, perbandingan terhadap internet publik, serta model koneksi Dedicated vs Hosted.</p>

<details open><summary><h3>A. Pengertian Direct Connect dan Keunggulannya atas Internet Publik</h3></summary>
<p><em>Melewati jaringan internet umum untuk memperoleh latensi stabil dan bandwidth terjamin (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana Direct Connect menghubungkan router perusahaan langsung ke backbone privat penyedia cloud melalui fasilitas kolokasi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Trafik tidak pernah melewati router internet publik yang tidak terprediksi</li>
<li>Jaminan bandwidth simetris (1 Gbps, 10 Gbps, hingga 100 Gbps) dan jitter rendah</li>
<li>Biaya data transfer egress via Direct Connect umumnya lebih murah dibanding internet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Direct Connect adalah layanan koneksi jaringan fisik terdedikasi yang menghubungkan datacenter on-premises langsung ke jaringan privat penyedia cloud untuk kinerja yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya egress bulanan untuk volume 20.000 GB bila tarif internet simulasi Rp1.400/GB dibanding Direct Connect Rp450/GB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selisih tarif egress per GB adalah 1.400 - 450 = Rp950/GB. Untuk 20.000 GB/bulan, penghematan biaya transfer data mencapai 20.000 x 950 = Rp19.000.000/bulan. Latihan: Hitung penghematan egress bulanan untuk 15.000 GB bila selisih tarif adalah Rp850/GB.</p>
<h4>Batas Cakupan</h4>
<p>Bandingkan penghematan egress dengan biaya sewa sirkuit fiber dan port bulanan.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan performa VPN internet pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memesan Direct Connect untuk beban kerja kecil tanpa menghitung titik impas biaya sirkuit fisik bulanan.</p>
</details>

<details open><summary><h3>B. Komponen Fisik: Cross-Connect, Meet-Me-Room, dan Port Cloud</h3></summary>
<p><em>Rantai sambungan fisik dari perangkat pelanggan hingga port router provider (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan tahapan pemasangan fisik Direct Connect melalui surat izin LOA-CFA di pusat data kolokasi (seperti Jakarta/Cyber). Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran fasilitas Direct Connect Location (datacenter kolokasi netral operator)</li>
<li>Letter of Authorization and Connecting Facility Assignment (LOA-CFA) sebagai dokumen sambung fiber</li>
<li>Sambungan fiber single-mode 1000BASE-LX atau 10GBASE-LR menuju port cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>LOA-CFA adalah dokumen otorisasi resmi dari penyedia cloud yang memberi izin kepada pengelola datacenter kolokasi untuk menarik kabel cross-connect ke port pelanggan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total redaman optik sederhana pada sambungan cross-connect fiber sepanjang 0,4 km dengan 2 konektor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi redaman kabel single-mode 0,35 dB/km dan 0,5 dB per pasang konektor, total redaman estimasi adalah (0,4 x 0,35) + (2 x 0,5) = 0,14 + 1,00 = 1,14 dB (jauh di dalam anggaran daya optik transceiver). Latihan: Hitung estimasi redaman bila panjang fiber 0,8 km dengan 3 konektor.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar fisik pengujian OTDR serat optik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi konteks implementasi di datacenter kolokasi Indonesia Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memesan modul optik transceiver SFP/SFP+ yang cocok (single-mode LR/LX) saat hari pemasangan cross-connect.</p>
</details>

<details open><summary><h3>C. Model Dedicated Connection vs Hosted Connection</h3></summary>
<p><em>Memilih port fisik penuh 1G/10G atau kapasitas terbagi lewat mitra operator (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan keuntungan port Dedicated milik sendiri dengan Hosted Connection berkecepatan 50 Mbps sampai 10 Gbps melalui partner jaringan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dedicated Connection memberikan port fisik penuh 1G/10G/100G dan dukungan multi-VIF</li>
<li>Hosted Connection tersedia dalam kapasitas fleksibel lebih kecil (50M, 100M, 200M, 500M)</li>
<li>Waktu pemasangan Hosted Connection lebih cepat karena mitra sudah terhubung ke cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hosted Connection adalah layanan Direct Connect yang disediakan melalui mitra operator telekomunikasi (telco/partner) yang berbagi kapasitas port fisik induk dengan isolasi VLAN IEEE 802.1Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio utilisasi bandwidth bila kebutuhan rata-rata cabang 120 Mbps dan memilih Hosted 200 Mbps dibanding Dedicated 1 Gbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Hosted 200 Mbps, utilisasi awal adalah (120 / 200) x 100% = 60,00% (efisien). Pada Dedicated 1.000 Mbps, utilisasi baru (120 / 1.000) x 100% = 12,00% sehingga 88% kapasitas menganggur. Latihan: Hitung persentase utilisasi bila trafik 350 Mbps melewati Hosted 500 Mbps versus Dedicated 1.000 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbedaan daftar mitra operator lokal tertentu.</p>
<h4>Keterkaitan</h4>
<p>Mendukung pemilihan arsitektur perbankan dan telco di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyewa port Dedicated 10 Gbps padahal trafik puncak harian hanya 180 Mbps.</p>
</details>

<details open><summary><h3>D. Kriptografi dan Keamanan Jalur Direct Connect (MACsec &amp; IPsec)</h3></summary>
<p><em>Memahami bahwa jalur privat fisik tidak otomatis mengenkripsi data secara bawaan (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menambahkan lapisan enkripsi pada lalu lintas Direct Connect menggunakan MACsec lapisan 2 atau IPSec VPN di atas koneksi privat. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Direct Connect menyediakan privasi jalur namun tidak mengenkripsi payload secara default</li>
<li>MACsec (IEEE 802.1AE) mengamankan tautan fiber titik-ke-titik di lapisan 2 kecepatan penuh</li>
<li>Alternatif universal: menjalankan tunnel IPSec VPN di atas Private/Transit VIF</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip pertahanan berlapis mewajibkan data sensitif perbankan atau pemerintahan tetap terenkripsi meskipun melintasi sirkuit fiber privat terdedikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih throughput bersih saat menambahkan IPSec (overhead 6%) pada jalur Direct Connect 1.000 Mbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Apabila jalur 1.000 Mbps diberi lapisan enkripsi IPSec dengan overhead protokol sekitar 6%, throughput payload bersih maksimum kira-kira 1.000 x (1 - 0,06) = 940 Mbps. Latihan: Hitung estimasi throughput bersih bila overhead IPSec 7% pada jalur 500 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi detail MACsec CKN/CAK vendor router.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan kepatuhan keamanan perbankan pada Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua data yang lewat Direct Connect otomatis terenkripsi tanpa memeriksa kebutuhan regulasi.</p>
</details>

<details open><summary><h3>E. Perbandingan Strategis Direct Connect vs Site-to-Site VPN</h3></summary>
<p><em>Matriks evaluasi biaya, latensi, bandwidth, keamanan, dan waktu setup (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun panduan keputusan objektif antara memakai VPN internet, Direct Connect, atau kombinasi keduanya. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>VPN unggul pada biaya awal murah, enkripsi bawaan, dan aktivasi hitungan jam</li>
<li>Direct Connect unggul pada latensi deterministik, kapasitas besar, dan efisiensi egress</li>
<li>Best practice enterprise: Direct Connect sebagai jalur utama + VPN sebagai cadangan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Evaluasi objektif memastikan perusahaan tidak membayar mahal sirkuit privat sebelum kebutuhan latensi dan volume trafik benar-benar membenarkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor tertimbang untuk Direct Connect dengan bobot stabilitas 0,50 (skor 10), bandwidth 0,30 (skor 9), kecepatan setup 0,20 (skor 4).</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor tertimbang adalah (0,50 x 10) + (0,30 x 9) + (0,20 x 4) = 5,0 + 2,7 + 0,8 = 8,50 dari skala 10. Latihan: Hitung skor tertimbang VPN dengan bobot sama jika nilainya masing-masing 6, 6, dan 10.</p>
<h4>Batas Cakupan</h4>
<p>Menjadi jembatan menuju konfigurasi logis VIF dan BGP di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi seluruh pilihan hybrid cloud dari Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Memilih Direct Connect tanpa menyiapkan jalur cadangan VPN saat kabel fiber operator mengalami gangguan.</p>
</details>

</details>

<details open><summary><h2>Bab 14: Virtual Interface (VIF), VLAN Tagging, dan BGP pada Direct Connect</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konfigurasi logis di atas tautan fisik Direct Connect menggunakan Private, Public, dan Transit VIF serta perutean BGP.</p>

<details open><summary><h3>A. Tipe Virtual Interface: Private, Public, dan Transit VIF</h3></summary>
<p><em>Pemilihan antarmuka logis sesuai tujuan koneksi VPC, layanan publik, atau TGW (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kegunaan ketiga jenis Virtual Interface (VIF) yang berjalan di atas koneksi fisik Direct Connect. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Private VIF untuk mengakses langsung satu VPC melalui Virtual Private Gateway</li>
<li>Public VIF untuk mengakses layanan publik cloud (seperti object storage) tanpa internet</li>
<li>Transit VIF untuk terhubung ke Transit Gateway dan menjangkau banyak VPC sekaligus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Interface (VIF) adalah antarmuka logis terisolasi berbasis VLAN IEEE 802.1Q yang menentukan segmen jaringan cloud mana yang dapat dijangkau melalui koneksi Direct Connect.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah VIF logis yang dibutuhkan bila satu koneksi fisik mengakses 1 TGW (Transit VIF), 1 VPC terisolasi (Private VIF), dan object storage (Public VIF).</p>
<h4>Contoh &amp; latihan</h4>
<p>Total diperlukan 1 + 1 + 1 = 3 VIF terpisah di atas satu port fisik dengan ID VLAN berbeda (misalnya VLAN 101, 102, 103). Latihan: Hitung total VIF bila organisasi memiliki 2 VPC mandiri (Private VIF), 1 TGW (Transit VIF), dan 1 layanan publik (Public VIF).</p>
<h4>Batas Cakupan</h4>
<p>Hosted connection umumnya hanya mendukung 1 VIF per koneksi.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan arsitektur fisik Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengakses layanan object storage publik melalui Private VIF tanpa menyiapkan Interface Endpoint.</p>
</details>

<details open><summary><h3>B. Trunking VLAN IEEE 802.1Q dan Sub-Interface Router</h3></summary>
<p><em>Memisahkan beberapa VIF dalam satu kabel fiber fisik menggunakan tag VLAN (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi sub-interface bertag VLAN 802.1Q dan pengalamatan point-to-point /30 pada router on-premises. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap VIF memiliki VLAN ID unik (1 hingga 4094) dan sesi eBGP tersendiri</li>
<li>Penggunaan subnet kecil /30 (2 IP usable) untuk tautan titik-ke-titik router</li>
<li>Penyelarasan ukuran MTU 1.500 byte atau Jumbo Frame 8.500–9.001 byte bila didukung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VLAN tagging IEEE 802.1Q menambahkan label 4 byte pada frame Ethernet sehingga banyak jaringan logis terisolasi dapat berbagi satu tautan serat optik fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan port router fisik bila 6 koneksi logis digabung ke dalam 1 port trunk 10G melalui P_hemat = ((6 - 1) / 6) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penggabungan 6 tautan logis ke dalam 1 port fisik memangkas kebutuhan port optik sebesar ((6 - 1) / 6) x 100% = 83,33%. Latihan: Hitung persentase penghematan port bila 8 VIF berbagi 1 port trunk fisik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi sintaks vendor router tertentu baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep trunking VLAN dari jaringan kampus ke cloud.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan VLAN ID yang tidak cocok antara sisi konsol cloud dan sub-interface router kantor.</p>
</details>

<details open><summary><h3>C. Konfigurasi Sesi eBGP, ASN, dan MD5 Authentication</h3></summary>
<p><em>Pertukaran prefiks otomatis yang aman antara router perusahaan dan cloud (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi parameter wajib eBGP seperti peer IP, ASN pelanggan, ASN cloud, serta autentikasi kunci MD5 pada sesi kontrol. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sesi eBGP memisahkan AS number pelanggan dari AS number penyedia cloud</li>
<li>Kunci autentikasi MD5 melindungi sesi BGP dari penyuntikan rute palsu</li>
<li>Verifikasi status Established dan jumlah prefiks yang diterima maupun dikirim</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>External BGP (eBGP) adalah protokol perutean dinamis standar yang bertukar daftar jaringan antar dua organisasi atau sistem otonom berbeda pada sambungan Direct Connect.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase pemakaian batas prefiks BGP bila batas default 100 prefiks dan kantor menyiarkan 45 subnet.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tingkat pemakaian kuota prefiks BGP adalah (45 / 100) x 100% = 45,00%. Jika diringkas menjadi 5 blok agregat, pemakaian turun menjadi 5,00%. Latihan: Hitung persentase pemakaian kuota bila 72 prefiks dikirim menuju batas 100.</p>
<h4>Batas Cakupan</h4>
<p>Perhatikan batas prefiks berbeda antara Private VIF dan Transit VIF.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan BGP VPN dari Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menyiarkan ribuan rute detail internal tanpa agregasi sehingga sesi BGP otomatis diputus oleh batas maksimum prefiks cloud.</p>
</details>

<details open><summary><h3>D. Pengaturan Jumbo Frames (MTU 8500–9001) pada Direct Connect</h3></summary>
<p><em>Meningkatkan efisiensi transfer data besar antar datacenter dan cloud (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kapan Jumbo Frames layak diaktifkan untuk mengurangi jumlah paket per detik dan overhead CPU saat migrasi data masif. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Header tetap Ethernet/IP/TCP menjadi jauh lebih efisien pada payload 8.500 byte</li>
<li>Syarat wajib: seluruh hop router dan antarmuka di sepanjang jalur harus mendukung MTU sama</li>
<li>Bila tidak konsisten, paket berukuran besar akan terbuang diam-diam (PMTUD blackhole)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumbo Frame memperbesar ukuran muatan maksimum satu frame Ethernet melampaui standar 1.500 byte sehingga memangkas jumlah paket dan beban pemrosesan header untuk transfer data besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan jumlah paket per detik (PPS) untuk mengirim 1.000 MB data memakai MTU 8.500 vs MTU 1.500.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengirim 1.000.000.000 byte (sekitar 1 GB) dengan payload bersih 1.460 byte membutuhkan sekitar 684.932 paket. Dengan payload bersih 8.460 byte, hanya dibutuhkan 118.203 paket (turun 82,74%). Latihan: Hitung penurunan persentase jumlah paket saat membandingkan payload 1.460 byte versus 8.960 byte untuk 1 GB.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku pada Private VIF dan Transit VIF yang mendukung Jumbo Frame.</p>
<h4>Keterkaitan</h4>
<p>Mendukung skenario replikasi basis data bervolume besar.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan MTU 9001 hanya di sisi cloud tanpa mengubah MTU router kantor dan switch perantara.</p>
</details>

<details open><summary><h3>E. BGP Communities dan Kontrol Ruang Lingkup Pengumuman Rute</h3></summary>
<p><em>Membatasi penyebaran rute regional agar efisien di topologi global multi-region (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan tag BGP Community resmi penyedia cloud untuk mengatur apakah rute hanya disiarkan lokal satu region atau lintas seluruh region global. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Community scope: lokal region, lintas benua, atau global</li>
<li>Mengurangi jumlah entri tabel rute pada router cabang yang hanya butuh satu region</li>
<li>Pengujian dampak perubahan community sebelum diterapkan pada jadwal produksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>BGP Community adalah label metadata opsional pada pengumuman rute yang memberi instruksi kepada router cloud tentang seberapa luas suatu prefiks boleh disebarluaskan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan entri rute di cabang jika dari 4 region (masing-masing 20 subnet), community membatasi hanya 1 region lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan membatasi iklan rute hanya ke 1 region lokal, tabel rute router cabang berkurang dari 80 menjadi 20 entri (pengurangan 60 entri atau 75,00%). Latihan: Hitung pengurangan entri apabila dari 3 region (@25 subnet) dibatasi menjadi 1 region.</p>
<h4>Batas Cakupan</h4>
<p>Nilai kode community berbeda di setiap penyedia cloud.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan desain redundansi dan failover pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyebarkan seluruh rute pengujian dev secara global ke semua datacenter cabang.</p>
</details>

</details>

<details open><summary><h2>Bab 15: High Availability, Redundansi, dan Failover Hybrid Cloud</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan arsitektur redundansi Direct Connect ganda, failover otomatis ke VPN cadangan, serta percepatan deteksi dengan BFD.</p>

<details open><summary><h3>A. Model Ketahanan Direct Connect: High Resiliency vs Maximum Resiliency</h3></summary>
<p><em>Menggabungkan dua lokasi kolokasi berbeda dan empat koneksi fisik untuk SLA tertinggi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan tingkat ketersediaan satu koneksi tunggal, dua koneksi di dua lokasi (High Resiliency), dan empat koneksi (Maximum Resiliency). Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu lokasi kolokasi tetap memiliki risiko padam listrik/fiber tunggal</li>
<li>High Resiliency (2 koneksi di 2 lokasi terpisah) menargetkan SLA 99,9%</li>
<li>Maximum Resiliency (4 koneksi di 2 lokasi dengan 2 perangkat per lokasi) menargetkan SLA 99,99%</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model resiliensi Direct Connect memastikan tidak ada satu pun kabel putus, kerusakan router, atau gangguan fasilitas kolokasi yang mampu memutus hubungan perusahaan ke cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung anggaran downtime tahunan maksimum untuk target SLA 99,9% vs 99,99% (1 tahun = 525.600 menit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada SLA 99,9%, downtime maksimum adalah 0,001 x 525.600 = 525,60 menit/tahun (8,76 jam). Pada SLA 99,99%, downtime turun sepuluh kali menjadi 52,56 menit/tahun. Latihan: Hitung downtime tahunan maksimum pada target SLA 99,95%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas biaya kontrak ganda dari operator fiber berbeda.</p>
<h4>Keterkaitan</h4>
<p>Sangat penting bagi arsitektur perbankan pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyewa dua kabel dari operator fiber yang ternyata melewati galian jalan fisik yang sama.</p>
</details>

<details open><summary><h3>B. Failover Otomatis Direct Connect ke Site-to-Site VPN</h3></summary>
<p><em>Menjadikan VPN internet murah sebagai jaring pengaman darurat tanpa putus lama (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengatur prioritas rute BGP agar Direct Connect selalu menjadi jalur utama sementara Site-to-Site VPN hanya aktif saat Direct Connect terganggu. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cloud secara alami memprioritaskan rute Direct Connect di atas rute BGP VPN</li>
<li>Penggunaan AS-Path prepending di router kantor agar trafik balik tidak memilih VPN saat normal</li>
<li>Pentingnya menjaga kesesuaian prefiks yang diumumkan pada kedua jalur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur backup VPN menyediakan jalur cadangan ekonomis yang langsung mengambil alih trafik aplikasi penting ketika sirkuit fiber Direct Connect terputus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih biaya tahunan memakai 1 Direct Connect + 1 VPN cadangan dibandingkan 2 Direct Connect fisik penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal 1 Direct Connect berbiaya simulasi Rp20.000.000/bulan dan VPN cadangan Rp1.500.000/bulan (total Rp258.000.000/tahun), sedangkan 2 Direct Connect berbiaya Rp480.000.000/tahun. Penghematannya adalah Rp222.000.000/tahun. Latihan: Hitung selisih biaya tahunan jika DX Rp15.000.000/bulan dan VPN Rp1.200.000/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Throughput saat failover dibatasi kapasitas VPN (kecuali memakai ECMP).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 12 dan Bab 14 menjadi desain praktis.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan konfigurasi AS-Path prepending sehingga trafik keluar lewat Direct Connect namun kembali lewat VPN.</p>
</details>

<details open><summary><h3>C. Bidirectional Forwarding Detection (BFD) untuk Konvergensi Sub-Detik</h3></summary>
<p><em>Memangkas waktu deteksi putusnya fiber dari 90 detik menjadi di bawah 2 detik (Kurose &amp; Ross, 2021)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan BFD pada sesi BGP Direct Connect agar perpindahan jalur ke koneksi cadangan berlangsung nyaris tidak terasa oleh pengguna. Sumber rujukan: (Kurose &amp; Ross, 2021).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Timer BGP default (Hold Time 90 detik) terlalu lambat untuk aplikasi transaksi perbankan</li>
<li>BFD mengirim paket deteksi ringan setiap 300 ms dengan multiplier 3</li>
<li>Begitu BFD mendeteksi link mati, sesi BGP langsung dirobohkan seketika</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidirectional Forwarding Detection (BFD) adalah protokol deteksi kegagalan tautan berlatensi sangat rendah yang bekerja mendampingi BGP untuk mempercepat failover.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung waktu deteksi kegagalan BFD melalui T_bfd = Interval_ms x Multiplier.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan interval 300 ms dan multiplier 3, BFD mendeteksi jalur mati dalam 300 x 3 = 900 ms (0,90 detik). Dibanding Hold Time BGP default 90 detik, failover menjadi 90 / 0,90 = 100 kali lebih cepat. Latihan: Hitung waktu deteksi BFD dalam detik bila interval 500 ms dan multiplier 3.</p>
<h4>Batas Cakupan</h4>
<p>Pastikan kedua sisi router mendukung BFD asinkron.</p>
<h4>Keterkaitan</h4>
<p>Mendukung SLA ketat aplikasi real-time telco dan finansial.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan timer BGP default aktif sehingga transaksi gagal selama lebih dari satu menit saat terjadi cut fiber.</p>
</details>

<details open><summary><h3>D. Diversitas Jalur Fisik (Physical Path Diversity)</h3></summary>
<p><em>Memastikan dua operator fiber tidak berbagi saluran ducting atau gedung yang sama (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi peta jalur kabel fisik (KMZ) dari dua operator telekomunikasi sebelum menandatangani kontrak redundansi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu galian jalan atau tiang roboh dapat memutus dua kabel berbeda operator jika satu jalur</li>
<li>Mintalah rute keluar gedung berbeda (diverse building entry) di datacenter</li>
<li>Penggunaan dua Direct Connect Location berbeda (misal DC A dan DC B)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diversitas jalur fisik menjamin kedua sirkuit cadangan benar-benar terpisah secara geografis sehingga satu bencana lokal tidak melumpuhkan keduanya bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung peluang gagal bersamaan dua jalur independen (p=0,002) versus jalur yang berbagi titik rawan tunggal (p_common=0,01).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua jalur independen memiliki peluang putus serentak 0,002 x 0,002 = 0,000004 (0,0004%), sedangkan bila berbagi satu titik ducting rawan peluangnya langsung melonjak ke 0,01 (1,00%) atau 2.500 kali lebih berisiko. Latihan: Bandingkan peluang gagal serentak untuk dua jalur independen (0,005) dibanding risiko titik bersama 0,02.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas survei fisik sipil penggalian kabel.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat wajib dalam audit kesiapan bencana Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyewa layanan dari dua merek ISP berbeda yang ternyata sama-sama menyewa kabel backbone dari satu operator induk.</p>
</details>

<details open><summary><h3>E. Jadwal Pengujian Failover Terkendali (DR Drill)</h3></summary>
<p><em>Membuktikan rute cadangan benar-benar bekerja sebelum terjadi insiden nyata (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang prosedur pengujian failover terjadwal dengan mematikan sesi BGP utama secara terkendali di luar jam sibuk. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencatatan waktu tepat sejak link utama ditutup hingga ping/transaksi kembali normal</li>
<li>Verifikasi tidak ada aturan firewall on-premises yang menghalangi jalur VPN cadangan</li>
<li>Pemulihan terkendali kembali ke jalur utama setelah validasi selesai</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengujian pemulihan bencana (DR drill) adalah verifikasi berkala yang memastikan perubahan aturan atau firmware tidak merusak kemampuan failover otomatis jaringan hybrid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata waktu putus aktual (failover gap) dari 4 uji coba: 1,2; 1,5; 1,1; dan 1,4 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rata-rata jeda perpindahan trafik adalah (1,2 + 1,5 + 1,1 + 1,4) / 4 = 1,30 detik. Latihan: Hitung rata-rata jeda perpindahan bila 5 uji menghasilkan 0,9; 1,2; 1,1; 1,3; dan 1,0 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas failover basis data lintas region.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok konektivitas hybrid sebelum masuk ke observabilitas pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menunda uji failover tahunan karena takut mengganggu layanan padahal kegagalan tak terduga jauh lebih merugikan.</p>
</details>

</details>

<details open><summary><h2>Bab 16: Observabilitas dan Monitoring Jaringan Cloud</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengumpulan VPC Flow Logs, pemantauan metrik kesehatan Direct Connect/VPN, serta alat diagnosa jalur paket virtual.</p>

<details open><summary><h3>A. VPC Flow Logs: Struktur Record dan Kasus Penggunaan</h3></summary>
<p><em>Menangkap metadata aliran IP masuk/keluar pada level VPC, subnet, atau ENI (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaktifkan dan membaca field penting VPC Flow Logs untuk audit keamanan dan investigasi gangguan konektivitas. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Field utama: srcaddr, dstaddr, srcport, dstport, protocol, packets, bytes, action</li>
<li>Status action ACCEPT versus REJECT untuk melacak blokir SG atau NACL</li>
<li>Perbedaan log level VPC penuh vs hanya subnet sensitif untuk hemat biaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Flow Logs adalah fitur pencatatan metadata lalu lintas jaringan cloud tanpa memengaruhi kinerja paket karena dieksekusi di luar jalur utama data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi biaya penyimpanan log harian untuk 20.000.000 record berukuran 120 byte terkompresi 80%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ukuran mentah harian adalah 20.000.000 x 120 = 2.400.000.000 byte (sekitar 2,24 GiB). Setelah kompresi 80% (sisa 20%), ukuran tersimpan adalah sekitar 0,45 GiB/hari (13,41 GiB/bulan). Latihan: Hitung ukuran tersimpan per bulan dalam GiB untuk 15.000.000 record/hari, 120 byte, sisa kompresi 25%.</p>
<h4>Batas Cakupan</h4>
<p>Flow logs mencatat header/metadata saja, bukan payload isi paket.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan prinsip pemantauan NOC pada Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan VPC Flow Logs di produksi demi hemat biaya kecil sehingga tidak ada jejak saat terjadi insiden keamanan.</p>
</details>

<details open><summary><h3>B. Pemantauan Metrik Gateway: IGW, NAT, VPN, dan Direct Connect</h3></summary>
<p><em>Mengawasi kesehatan optik, utilisasi bandwidth, dan status BGP secara real-time (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan daftar metrik kunci dan ambang peringatan untuk seluruh gerbang konektivitas cloud. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Direct Connect: ConnectionState, VirtualInterfaceBpsIngress/Egress, level daya optik</li>
<li>NAT Gateway: ErrorPortAllocation, BytesOutToDestination, ActiveConnectionCount</li>
<li>Transit Gateway: BytesDropCountNoRoute dan PacketDropCountBlackhole</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemantauan metrik gerbang cloud memberikan sinyal dini apabila terjadi kemacetan kapasitas, kehilangan rute, atau penurunan kualitas sinyal optik sebelum layanan pengguna terganggu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio drop paket blackhole pada Transit Gateway bila 45.000 paket dibuang dari total 90.000.000 paket.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rasio kehilangan akibat rute blackhole adalah (45.000 / 90.000.000) x 100% = 0,05%, yang langsung menjadi indikasi adanya subnet tujuan belum terhubung atau konfigurasi rute salah. Latihan: Hitung rasio drop jika 120.000 dari 80.000.000 paket terjatuh.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konfigurasi detail dasbor Grafana eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan metodologi Golden Signals dari Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memantau utilisasi CPU server aplikasi tanpa mengawasi metrik kesehatan gerbang jaringan cloud.</p>
</details>

<details open><summary><h3>C. Traffic Mirroring untuk Inspeksi Paket Mendalam</h3></summary>
<p><em>Menggandakan salinan paket ENI menuju perangkat IDS/analisis tanpa agen OS (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kegunaan fitur Traffic Mirroring cloud untuk mengirimkan salinan trafik ENI ke sensor Snort/Suricata terpusat. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Filter mirroring membatasi hanya trafik penting (misal HTTP/DNS) agar hemat bandwidth</li>
<li>Mendukung analisis anomali mendalam dan pemecahan masalah protokol rumit</li>
<li>Pentingnya memperhitungkan beban jaringan tambahan pada ENI sumber</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>VPC Traffic Mirroring menyalin lalu lintas jaringan langsung dari antarmuka virtual server dan meneruskannya ke perangkat inspeksi keamanan untuk analisis paket penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tambahan volume bandwidth mirroring bila filter hanya menyalin 25% dari trafik antarmuka 800 Mbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beban trafik salinan yang dikirim menuju sensor inspeksi adalah 800 x 0,25 = 200 Mbps. Latihan: Hitung bandwidth mirroring bila filter menyalin 30% dari trafik antarmuka 1.200 Mbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan fungsi pencegahan inline seperti IPS.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan penempatan sensor Snort di Buku 34.</p>
<h4>Kesalahan umum</h4>
<p>Mengaktifkan mirroring seluruh trafik tanpa filter pada puluhan server berkecepatan tinggi sehingga sensor kewalahan.</p>
</details>

<details open><summary><h3>D. Reachability Analyzer dan Pengujian Jalur Virtual</h3></summary>
<p><em>Memverifikasi aturan rute, SG, dan NACL secara logis sebelum mengubah produksi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan alat analisis jalur virtual bawaan cloud untuk segera menemukan komponen mana yang memblokir koneksi antara dua titik. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menganalisis rute, Security Group, NACL, dan gateway tanpa perlu mengirim paket uji</li>
<li>Mengidentifikasi titik blokir eksak dalam hitungan detik (misal SG kurang aturan port)</li>
<li>Cocok untuk verifikasi otomatis pasca deployment Infrastructure as Code</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Reachability Analyzer mengevaluasi seluruh model konfigurasi jaringan virtual secara matematis untuk membuktikan apakah dua endpoint dapat saling berkomunikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan waktu diagnosa bila pengecekan manual 4 komponen memakan 20 menit dibanding analisis otomatis 1 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penghematan waktu per tiket gangguan adalah 20 - 1 = 19 menit (hemat 95,00%). Latihan: Hitung total waktu yang dihemat dalam sebulan untuk 30 tiket bila rata-rata hemat 15 menit per tiket.</p>
<h4>Batas Cakupan</h4>
<p>Analisis bersifat statis terhadap konfigurasi, tidak menggantikan uji aplikasi penuh.</p>
<h4>Keterkaitan</h4>
<p>Menurunkan MTTR operasional jaringan cloud.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menyalahkan tim aplikasi sebelum memvalidasi jalur konektivitas jaringan lintas subnet.</p>
</details>

<details open><summary><h3>E. Integrasi Peringatan Cloud dengan Kanal Operasional NOC</h3></summary>
<p><em>Menyatukan alarm Direct Connect/VPN dengan pemantauan pusat (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan peristiwa status jaringan cloud menuju webhook chat tim atau sistem tiket agar respons insiden tetap terkoordinasi. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peringatan kritis (Severity High) untuk Direct Connect DOWN atau BGP loss</li>
<li>Peringatan peringatan (Warning) saat utilisasi link melampaui 75%</li>
<li>Pengurangan alarm palsu dengan evaluasi beberapa periode data berturut-turut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Integrasi peringatan cloud menyatukan visibilitas infrastruktur on-premises dan virtual ke dalam satu ruang kendali NOC sehingga tim tidak perlu memantau banyak layar terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih waktu deteksi rata-rata jika polling pasif 15 menit diganti notifikasi event otomatis 2 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penurunan MTTD adalah ((15 - 2) / 15) x 100% = 86,67%. Latihan: Hitung persentase penurunan MTTD bila waktu deteksi turun dari 12 menit menjadi 1,5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi webhook kustom penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup observabilitas sebelum otomasi pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan notifikasi gangguan Direct Connect terkirim hanya ke email akun billing yang jarang dibuka.</p>
</details>

</details>

<details open><summary><h2>Bab 17: Otomasi Jaringan Cloud dengan Infrastructure as Code (IaC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pengelolaan topologi VPC, subnet, route table, dan Security Group secara konsisten dan dapat diaudit menggunakan kode deklaratif.</p>

<details open><summary><h3>A. Mengapa Pengelolaan Jaringan Cloud Wajib Berbasis Kode</h3></summary>
<p><em>Menghilangkan perubahan manual klik-konsol dan penyimpangan konfigurasi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keuntungan Infrastructure as Code (IaC) dalam menjamin reproduksibilitas, riwayat perubahan Git, dan pencegahan human error. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Seluruh perubahan subnet, rute, dan SG terdokumentasi rapi di version control</li>
<li>Pembuatan ulang lingkungan Staging identik dengan Produksi dalam hitungan menit</li>
<li>Mendeteksi dan mengembalikan perubahan manual darurat (configuration drift)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Infrastructure as Code (IaC) mengelola sumber daya jaringan virtual melalui berkas deklaratif yang dapat ditinjau, diuji otomatis, dan diterapkan ulang secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi waktu replikasi 3 lingkungan (Dev, Staging, Prod) melalui IaC dibanding manual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembuatan manual satu VPC kompleks memakan waktu 6 jam (3 lingkungan = 18 jam). Dengan template IaC modular, penyiapan awal butuh 4 jam dan tiap replikasi hanya 0,25 jam (total 4,5 jam). Waktu yang dihemat adalah 18 - 4,5 = 13,5 jam (75,00%). Latihan: Hitung penghematan waktu untuk 4 lingkungan bila manual 5 jam/VPC vs IaC awal 3 jam + 0,5 jam/VPC.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengajarkan sintaks bahasa Terraform baris demi baris.</p>
<h4>Keterkaitan</h4>
<p>Mendukung tata kelola perubahan tim jaringan.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah aturan produksi langsung di konsol web sehingga kode repositori menjadi usang dan tidak sinkron.</p>
</details>

<details open><summary><h3>B. Desain Modul VPC Reusable untuk Multi-Account</h3></summary>
<p><em>Membungkus standar subnet, route table, NAT, dan Flow Logs dalam satu paket (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang modul standar jaringan cloud yang cukup menerima parameter blok CIDR dan jumlah AZ untuk membangun VPC patuh kebijakan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter input minimal: nama lingkungan, CIDR VPC, jumlah AZ, flag NAT/Endpoint</li>
<li>Standar keamanan seperti Flow Logs dan isolasi DB selalu aktif secara bawaan</li>
<li>Pemberian nomor versi semantik pada modul agar perubahan tidak merusak VPC lama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Modul IaC reusable adalah cetak biru teruji yang memastikan setiap tim produk baru mendapatkan jaringan VPC yang aman tanpa merancang ulang dari nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung pengurangan baris konfigurasi yang harus ditulis untuk 10 VPC bila memakai modul bersama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila satu VPC penuh membutuhkan 400 baris konfigurasi (10 VPC = 4.000 baris), pemakaian modul cukup menulis 25 baris pemanggilan per VPC ditambah 400 baris kode modul (total 650 baris). Pengurangan kode adalah ((4.000 - 650) / 4.000) x 100% = 83,75%. Latihan: Hitung persentase pengurangan kode bila 12 VPC @350 baris memakai modul 350 + (12 x 20) baris.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi pipeline CI/CD spesifik.</p>
<h4>Keterkaitan</h4>
<p>Mempermudah ekspansi arsitektur hub-and-spoke Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin-tempel ratusan baris kode VPC antar proyek sehingga perbaikan keamanan tidak tersebar merata.</p>
</details>

<details open><summary><h3>C. Manajemen State, Validasi Praterap (Plan), dan Peer Review</h3></summary>
<p><em>Mencegah perubahan destruktif yang menghapus subnet atau tabel rute aktif (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan alur tinjauan kode dan inspeksi rencana perubahan sebelum mengeksekusi modifikasi jaringan di produksi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simpan berkas state IaC secara terenkripsi di penyimpanan terpusat dengan penguncian</li>
<li>Wajib periksa ringkasan perubahan (add, change, destroy) sebelum persetujuan</li>
<li>Larang perintah apply otomatis tanpa tinjauan rekan untuk perubahan rute inti</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Praterap validasi (plan review) memperlihatkan dampak tepat suatu modifikasi jaringan sebelum dieksekusi sehingga penghapusan tak sengaja pada subnet atau gateway dapat dicegah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio pencegahan insiden bila 18 dari 20 potensi salah rute berhasil tertangkap pada tahap peer review.</p>
<h4>Contoh &amp; latihan</h4>
<p>Efektivitas penyaringan perubahan praproduksi adalah (18 / 20) x 100% = 90,00%. Latihan: Hitung persentase pencegahan apabila 22 dari 25 kesalahan berhasil ditangkap saat review kode.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kebijakan OPA/Sentinel tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menjaga keamanan produksi Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan berkas state jaringan secara lokal di laptop pribadi satu orang engineer.</p>
</details>

<details open><summary><h3>D. Pengelolaan Kuota Layanan dan Deteksi Drift Otomatis</h3></summary>
<p><em>Memantau batas jumlah VPC, EIP, route table, dan perubahan manual di luar kode (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengawasi batas kuota jaringan cloud serta menjalankan pemeriksaan berkala untuk menemukan perbedaan antara kode dan kondisi aktual. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peringatan dini saat pemakaian kuota VPC, subnet, atau EIP melewati 80%</li>
<li>Pemindaian drift terjadwal harian untuk mendeteksi aturan SG manual dadakan</li>
<li>Prosedur rekonsiliasi cepat antara perubahan darurat dan repositori kode</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Configuration drift terjadi ketika keadaan aktual jaringan cloud menyimpang dari spesifikasi resmi di dalam kode akibat perubahan manual darurat yang belum disinkronkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tingkat kepatuhan drift bila dari 50 sumber daya jaringan, 48 sesuai persis dengan repositori kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor konsistensi kode terhadap kondisi nyata adalah (48 / 50) x 100% = 96,00%. Latihan: Hitung skor konsistensi bila 76 dari 80 sumber daya jaringan sinkron dengan kode.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skrip remedi otomatis.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi observabilitas pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kuota Elastic IP atau jumlah route mencapai 100% saat masa puncak promosi.</p>
</details>

<details open><summary><h3>E. FinOps Dasar untuk Jaringan Cloud: Memangkas Pemborosan</h3></summary>
<p><em>Audit berkala terhadap gateway menganggur, EIP tak terpakai, dan trafik lintas AZ (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan evaluasi biaya jaringan rutin untuk menghilangkan komponen tidak efisien tanpa menurunkan keandalan. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hapus Elastic IP menganggur dan NAT Gateway pada lingkungan uji coba yang sudah mati</li>
<li>Gunakan Gateway Endpoint gratis untuk akses storage internal</li>
<li>Tinjau ulang penempatan instans agar trafik besar tetap berada dalam AZ yang sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>FinOps jaringan cloud menyatukan disiplin rekayasa arsitektur dengan kesadaran biaya agar pertumbuhan trafik bisnis tidak menyebabkan pembengkakan tagihan tak terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total penghematan tahunan dari menghapus 5 EIP nganggur (@Rp55.000/bln) dan 2 NAT non-prod (@Rp750.000/bln).</p>
<h4>Contoh &amp; latihan</h4>
<p>Penghematan bulanan adalah (5 x 55.000) + (2 x 750.000) = 275.000 + 1.500.000 = Rp1.775.000/bulan, atau 1.775.000 x 12 = Rp21.300.000/tahun. Latihan: Hitung penghematan tahunan bila menghapus 8 EIP (@Rp50.000/bln) dan 1 NAT non-prod (@Rp750.000/bln).</p>
<h4>Batas Cakupan</h4>
<p>Angka tarif merupakan simulasi edukasi.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan studi kasus industri di Bab 18 dan Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Fokus hanya mengoptimasi biaya server komputasi sambil mengabaikan kebocoran biaya egress jaringan.</p>
</details>

</details>

<details open><summary><h2>Bab 18: Studi Kasus Industri Perbankan dan Finansial Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip VPC, Transit Gateway, Direct Connect, dan keamanan berlapis pada kebutuhan ketat sektor perbankan di Indonesia.</p>

<details open><summary><h3>A. Arsitektur Hybrid Cloud Core Banking di Region Jakarta</h3></summary>
<p><em>Integrasi datacenter utama bank dengan VPC produksi berlatensi rendah (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang topologi jaringan hybrid untuk institusi finansial yang memisahkan beban kerja core banking on-premises dan kanal digital di cloud. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan beban kerja di Region Jakarta untuk memenuhi residensi data dan latensi rendah</li>
<li>Model Maximum Resiliency Direct Connect lintas 2 kolokasi netral di Jabodetabek</li>
<li>Isolasi penuh subnet database transaksi tanpa rute internet langsung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur hybrid perbankan menuntut ketersediaan tinggi, latensi stabil, dan segmentasi ketat antara sistem inti di datacenter dengan layanan digital pelanggan di cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung estimasi anggaran waktu respons jaringan end-to-end (RTT) dari kantor pusat ke database cloud.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika latensi akses lokal cabang ke pusat 4 ms, Direct Connect Jakarta 3 ms, dan inspeksi firewall cloud 1,5 ms, total waktu jaringan satu putaran adalah 4 + 3 + 1,5 = 8,5 ms (jauh di bawah anggaran 50 ms untuk transaksi real-time). Latihan: Hitung total RTT bila akses lokal 6 ms, Direct Connect 4 ms, dan firewall 2 ms.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar teknis kepatuhan aplikasi PCI-DSS secara detail.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 3, Bab 11, dan Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan koneksi internet VPN tunggal untuk menghubungkan kanal mobile banking jutaan nasabah ke core banking.</p>
</details>

<details open><summary><h3>B. Enkripsi End-to-End dan Isolasi Trafik Pembayaran</h3></summary>
<p><em>Penerapan MACsec/IPSec di atas Direct Connect ditambah inspeksi TLS internal (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun strategi keamanan transmisi berlapis untuk memastikan data nasabah tidak pernah melintas dalam teks biasa. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kombinasi MACsec/IPSec pada sirkuit Direct Connect antar datacenter dan cloud</li>
<li>Seluruh panggilan API mikroservis di dalam VPC menggunakan TLS 1.3</li>
<li>Pembatasan ketat kebijakan Endpoint dan Security Group chaining</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Enkripsi end-to-end memastikan meskipun satu lapisan jaringan berhasil disadap atau mengalami salah konfigurasi, isi transaksi nasabah tetap terlindungi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung total overhead bandwidth gabungan jika IPSec menambah 5% dan TLS 1.3 menambah 2% pada payload 200 Mbps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Estimasi beban trafik kotor di jalur fiber adalah 200 x 1,05 x 1,02 = 214,20 Mbps (kenaikan total 7,10% yang masih sangat ringan bagi port 1 Gbps atau 10 Gbps). Latihan: Hitung trafik kotor bila payload 400 Mbps dengan faktor 1,06 dan 1,02.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perangkat Hardware Security Module (HSM) perbankan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan lapisan enkripsi dari Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mematikan enkripsi TLS antar layanan internal dengan asumsi sudah aman di dalam VPC privat.</p>
</details>

<details open><summary><h3>C. Audit Log Terpusat, Retensi, dan Kesiapan Pemeriksaan Regulator</h3></summary>
<p><em>Sentralisasi VPC Flow Logs, DNS Logs, dan jejak perubahan IaC (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pipeline pengumpulan log jaringan yang tidak dapat diubah (immutable) untuk keperluan audit keamanan dan regulasi. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengiriman salinan VPC Flow Logs dan firewall logs ke akun arsip keamanan terpisah</li>
<li>Penguncian retensi berkas log agar tidak dapat dihapus bahkan oleh admin operasional</li>
<li>Sinkronisasi jam NTP dan pencatatan perubahan rute berbasis tiket resmi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsip log terpisah dan tidak dapat diubah menjamin bukti investigasi tetap utuh apabila terjadi insiden keamanan atau pemeriksaan audit kepatuhan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan ruang simpan log arsip terkompresi selama 365 hari bila rata-rata 0,8 GiB per hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk retensi penuh 1 tahun (365 hari), kapasitas arsip yang diperlukan adalah 365 x 0,8 = 292,00 GiB (sekitar 0,29 TiB). Latihan: Hitung kebutuhan ruang simpan untuk retensi 5 tahun (1.825 hari) dengan laju 0,6 GiB/hari.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penafsiran hukum masa retensi dokumen bank.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 16 tentang observabilitas.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan seluruh log jaringan di dalam akun produksi yang sama dengan server aplikasi.</p>
</details>

<details open><summary><h3>D. Skenario Pemulihan Bencana (DR) Antar Zona dan Pusat Data</h3></summary>
<p><em>Uji rutin failover trafik transaksi ke situs DR tanpa kehilangan ketersediaan (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun runbook pemulihan jaringan apabila salah satu lokasi kolokasi Direct Connect atau AZ produksi mengalami gangguan total. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengalihan otomatis BGP dengan BFD ke lokasi kolokasi cadangan</li>
<li>Fallback darurat ke Site-to-Site VPN terenkripsi bila kedua fiber putus bersamaan</li>
<li>Validasi konektivitas aplikasi pembayaran ke database replika di AZ sekunder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan DR jaringan membuktikan bahwa rencana kontinuitas bisnis perbankan tidak sekadar tertulis di dokumen tetapi mampu mempertahankan layanan saat krisis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih pencapaian target RTO apabila target 60 detik dan uji failover penuh selesai dalam 18 detik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Margin keamanan pemulihan adalah 60 - 18 = 42 detik lebih cepat dari batas SLA DR. Latihan: Hitung margin keamanan bila target RTO 90 detik dan hasil uji 24 detik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup prosedur DR aplikasi core banking.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan desain redundansi Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Tidak pernah menguji jalur DR kedua karena khawatir menimbulkan gangguan sesaat.</p>
</details>

<details open><summary><h3>E. Checklist Validasi Desain Jaringan Keuangan</h3></summary>
<p><em>Penilaian akhir kepatuhan arsitektur sebelum serah terima produksi (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kesesuaian seluruh kontrol jaringan perbankan melalui daftar periksa terstruktur. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>CIDR non-overlapping telah disahkan oleh tim jaringan dan keamanan</li>
<li>Jalur Direct Connect terdiversifikasi di 2 gedung kolokasi berbeda</li>
<li>Tidak ada port database atau manajemen terbuka ke internet publik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi akhir memastikan seluruh persyaratan keamanan, kinerja, dan ketahanan sektor finansial terpenuhi sebelum aplikasi melayani nasabah nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kesiapan jika 24 dari 24 kontrol keamanan finansial terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor kesiapan mencapai (24 / 24) x 100% = 100,00%. Latihan: Hitung skor kesiapan apabila 21 dari 25 kontrol telah selesai diverifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Menyiapkan perbandingan ke sektor telco pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Mengikat seluruh konsep Bab 1 sampai Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memulai produksi sebelum proses penutupan temuan audit kritis selesai.</p>
</details>

</details>

<details open><summary><h2>Bab 19: Studi Kasus Industri Telekomunikasi (Telco) dan ISP</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan throughput tinggi, peering banyak mitra, serta efisiensi egress pada penyedia layanan telekomunikasi dan ISP di Indonesia.</p>

<details open><summary><h3>A. Arsitektur Interkoneksi Multi-Region untuk Beban Kerja Telco</h3></summary>
<p><em>Menghubungkan platform OSS/BSS cloud dengan inti jaringan regional ISP (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tulang punggung jaringan hybrid berkecepatan tinggi antara sistem operasi telco di datacenter dan analitik/CRM di cloud. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koneksi Direct Connect 10 Gbps atau 100 Gbps dengan LAG (Link Aggregation Group)</li>
<li>Penggunaan Transit Gateway untuk menghubungkan ratusan VPC layanan pelanggan</li>
<li>Segmentasi ketat trafik manajemen perangkat BTS/OLT dari trafik portal pelanggan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur telco di cloud menuntut skalabilitas agregasi bandwidth tinggi dan pemisahan domain operasional jaringan dari aplikasi komersial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kapasitas gabungan Link Aggregation Group (LAG) berisi 4 port 10 Gbps dengan cadangan 1 port (N+1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan skema redundansi N+1, total kapasitas fisik terpasang 40 Gbps namun kapasitas operasi aman tanpa penurunan saat 1 port gagal adalah (4 - 1) x 10 = 30 Gbps. Latihan: Hitung kapasitas operasi aman N+1 untuk LAG berisi 6 port 10 Gbps.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas arsitektur radio 5G core UPF secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi studi kasus perbankan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan trafik analitik big data berukuran gigabyte dengan trafik kontrol jaringan kritis tanpa QoS.</p>
</details>

<details open><summary><h3>B. Strategi Optimasi Egress Bandwidth Skala Besar</h3></summary>
<p><em>Pemanfaatan VPC Endpoint, caching edge, dan jalur privat langsung ke ISP (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menekan biaya egress terabyte bulanan pada layanan pelanggan digital telco melalui perutean privat dan distribusi konten. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Offloading konten statis ke edge cache/CDN agar tidak ditarik ulang dari VPC</li>
<li>Pemakaian Direct Connect untuk trafik pertukaran data internal ke datacenter ISP</li>
<li>Pemantauan tren top-talker egress per aplikasi melalui Flow Logs</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi egress skala telco sangat krusial karena selisih kecil biaya per gigabyte dapat berarti penghematan ratusan juta rupiah setiap bulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan biaya tahunan bila 60% dari 100.000 GB trafik/bulan dipindahkan dari egress internet (Rp1.400/GB) ke Direct Connect (Rp450/GB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Volume yang dipindahkan adalah 60.000 GB/bulan. Selisih tarif Rp950/GB menghasilkan penghematan 60.000 x 950 = Rp57.000.000/bulan atau Rp684.000.000/tahun. Latihan: Hitung penghematan tahunan bila 50% dari 80.000 GB/bulan dipindahkan dengan selisih tarif Rp900/GB.</p>
<h4>Batas Cakupan</h4>
<p>Tarif bersifat ilustrasi simulasi edukasi.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti prinsip FinOps pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan seluruh trafik unduhan file pelanggan melewati jalur internet publik cloud bertarif tinggi.</p>
</details>

<details open><summary><h3>C. Peering Aman dengan Mitra Ekosistem Menggunakan PrivateLink</h3></summary>
<p><em>Menyediakan API tagihan atau SMS gateway bagi ratusan mitra tanpa konflik IP (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan PrivateLink agar mitra korporat dapat mengakses layanan API telco secara privat tanpa mengharuskan perencanaan ulang CIDR. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghilangkan kebutuhan membuat ratusan koneksi IPSec VPN dengan mitra eksternal</li>
<li>Setiap mitra terhubung aman walau memakai rentang 10.0.0.0/16 yang sama</li>
<li>Pembatasan akses masuk per mitra menggunakan daftar izin prinsipal akun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PrivateLink sangat ideal untuk ekosistem B2B telco karena menyederhanakan koneksi API lintas organisasi sekaligus mengeliminasi risiko tabrakan alamat IP.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung penghematan jumlah tunnel VPN dan peering manual untuk 50 mitra bisnis B2B yang beralih ke 1 layanan PrivateLink.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari 50 koneksi VPN individual yang rumit dirawat, perusahaan cukup mengelola 1 layanan Network Load Balancer + PrivateLink endpoint service (pengurangan beban pemeliharaan koneksi sebesar ((50 - 1) / 50) x 100% = 98,00%). Latihan: Hitung persentase pengurangan untuk 80 mitra B2B.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas manajemen kuota API gateway atau throttling.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 10 pada skala ekosistem.</p>
<h4>Kesalahan umum</h4>
<p>Menyetujui pembukaan VPC Peering penuh dengan mitra luar hanya untuk mengakses satu endpoint API.</p>
</details>

<details open><summary><h3>D. Pemantauan SLA, Latensi Regional, dan Perencanaan Ekspansi</h3></summary>
<p><em>Menjaga pengalaman pelanggan di berbagai kota Indonesia tetap konsisten (Julian, 2017)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pemantauan aktif lintas kota menuju endpoint cloud untuk merencanakan penambahan kapasitas Direct Connect secara proaktif. Sumber rujukan: (Julian, 2017).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran RTT dan packet loss dari beberapa POP regional (Jakarta, Surabaya, Medan)</li>
<li>Peringatan perencanaan kapasitas saat utilisasi LAG puncak menembus 70%</li>
<li>Penjadwalan upgrade kapasitas sebelum musim puncak trafik nasional</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemantauan SLA regional memberi visibilitas nyata terhadap kualitas koneksi yang dirasakan pelanggan di berbagai pulau sebelum keluhan muncul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung sisa bulan menuju batas aman 70% pada tautan 20 Gbps (ambang 14 Gbps) bila trafik puncak kini 10,4 Gbps dan tumbuh 0,6 Gbps/bulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sisa ruang aman adalah 14,0 - 10,4 = 3,6 Gbps, sehingga waktu tersisa menuju pemesanan upgrade adalah 3,6 / 0,6 = 6,0 bulan. Latihan: Hitung sisa bulan menuju ambang 70% pada tautan 30 Gbps jika trafik saat ini 15,0 Gbps dan tumbuh 1,0 Gbps/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kapasitas radio seluler POP.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan kapasitas perencanaan di Buku 33.</p>
<h4>Kesalahan umum</h4>
<p>Baru mengajukan peningkatan sirkuit Direct Connect setelah utilisasi harian menyentuh 95% dan terjadi packet drop.</p>
</details>

<details open><summary><h3>E. Integrasi Keamanan Perimeter Telco dengan Sistem Monitoring</h3></summary>
<p><em>Korelasi antara Flow Logs, metrik BGP, dan peringatan NOC 24x7 (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatukan visibilitas keamanan jaringan cloud ke dalam operasi NOC telco 24x7 agar insiden lintas jaringan cepat ditangani. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deteksi anomali lonjakan paket atau pemindaian port dari luar ke VPC publik</li>
<li>Automasi pengiriman status BGP flap Direct Connect ke grup darurat NOC</li>
<li>Peninjauan pascainsiden berkala untuk menyempurnakan kebijakan keamanan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi terpadu antara tim jaringan telco dan tim keamanan cloud memastikan tidak ada celah komunikasi saat terjadi gangguan layanan skala besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rata-rata waktu tanggap (MTTA) tim NOC gabungan dari 5 kejadian: 3, 2, 4, 3, dan 3 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Nilai MTTA gabungan adalah (3 + 2 + 4 + 3 + 3) / 5 = 3,00 menit. Latihan: Hitung MTTA bila 4 kejadian mencatat waktu tanggap 2, 4, 3, dan 5 menit.</p>
<h4>Batas Cakupan</h4>
<p>Menyiapkan penutup dan daftar pustaka pada Bab 20.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan keamanan Bab 9 dan observabilitas Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Memisahkan laporan gangguan cloud dan laporan gangguan jaringan fisik ke dua tim yang tidak saling terhubung.</p>
</details>

</details>

<details open><summary><h2>Bab 20: Evaluasi Arsitektur, Checklist Final, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum audit mandiri arsitektur cloud networking, penegasan batas cakupan terhadap cloud umum, serta daftar pustaka resmi terverifikasi.</p>

<details open><summary><h3>A. Checklist Audit Desain VPC, Subnet, dan Route Table</h3></summary>
<p><em>Verifikasi akhir CIDR non-overlapping, isolasi tier, dan rute lokal (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan daftar periksa arsitektur VPC untuk memastikan tidak ada celah isolasi, konflik IP, atau kekurangan kapasitas subnet. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Blok CIDR tidak bertabrakan dengan kantor pusat, cabang, atau VPC lain</li>
<li>Subnet privat dan terisolasi tidak memiliki rute langsung ke Internet Gateway</li>
<li>Kapasitas subnet cukup menampung kebutuhan autoscaling dan reservasi 5 IP cloud</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit desain VPC memvalidasi fondasi pengalamatan dan perutean agar sistem tetap stabil saat berkembang maupun terhubung ke datacenter hybrid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung skor kesiapan bila 18 dari 20 item audit desain VPC telah terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skor kesiapan saat ini adalah (18 / 20) x 100% = 90,00%. Latihan: Hitung skor kesiapan apabila 23 dari 25 item telah lulus audit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas audit aplikasi atau keamanan kontainer runtime.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 2 sampai Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Memindahkan aplikasi produksi sebelum memperbaiki masalah tumpang tindih blok IP CIDR.</p>
</details>

<details open><summary><h3>B. Checklist Audit Keamanan SG, NACL, Endpoint, dan DNS</h3></summary>
<p><em>Memastikan kontrol pertahanan berlapis dan akses privat aktif seluruhnya (Stallings, 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kelengkapan kontrol firewall virtual, kebijakan endpoint, dan pemfilteran DNS guna mencegah kebocoran data. Sumber rujukan: (Stallings, 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nihil aturan SG inbound 0.0.0.0/0 untuk port administrasi dan basis data</li>
<li>Kebijakan Endpoint dan DNS Firewall sudah diuji tidak mengizinkan akun luar</li>
<li>VPC Flow Logs dan pencatatan DNS aktif terkirim ke arsip keamanan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit keamanan cloud memastikan seluruh mekanisme isolasi logis beroperasi sesuai prinsip hak akses minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase perbaikan bila dari 12 temuan audit awal, 10 temuan kritis sudah ditutup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tingkat penyelesaian remediasi adalah (10 / 12) x 100% = 83,33%. Latihan: Hitung persentase penyelesaian apabila 14 dari 16 temuan telah ditutup.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengujian penetrasi web eksternal.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 7 sampai Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menutup temuan audit hanya di dokumen spreadsheet tanpa memperbarui kode IaC.</p>
</details>

<details open><summary><h3>C. Checklist Audit Hybrid: VPN Cloud, Transit Gateway, dan Direct Connect</h3></summary>
<p><em>Validasi redundansi ganda, BFD, simetri rute, dan uji failover DR (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan seluruh koneksi hybrid cloud tahan gangguan tunggal dan bebas dari masalah routing asimetris. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua tunnel VPN atau sirkuit Direct Connect terdiversifikasi di fasilitas terpisah</li>
<li>BFD aktif dan failover BGP sudah diuji langsung minimal satu kali setahun</li>
<li>Enkripsi end-to-end sesuai standar keamanan perusahaan dan regulasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Audit hybrid memverifikasi kesiapan operasional jalur penghubung utama antara kantor perusahaan dan infrastruktur cloud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase uji failover lulus bila 6 dari 6 skenario gangguan simulasi kembali normal di bawah target RTO.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tingkat keberhasilan uji failover adalah (6 / 6) x 100% = 100,00%. Latihan: Hitung persentase kelulusan bila 7 dari 8 skenario memenuhi target RTO.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemantauan kualitas radio seluler cabang.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 11 sampai Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pemasangan dua kabel Direct Connect otomatis aman tanpa memverifikasi jalur fisik dan failover BGP.</p>
</details>

<details open><summary><h3>D. Batas Cakupan terhadap Cloud Umum dan Langkah Lanjut</h3></summary>
<p><em>Memisahkan rekayasa jaringan cloud dari komputasi, storage, dan administrasi cloud (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menegaskan batasan fokus Buku 35 pada jaringan virtual dan konektivitas hybrid serta mengarahkan topik cloud umum ke buku yang sesuai. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 35 fokus pada VPC, subnet, route table, IGW/NAT, TGW, Direct Connect, dan VPN cloud</li>
<li>Pembahasan komputasi cloud umum, storage, dan IAM dasar berada di Buku 19-24</li>
<li>Pemantauan SNMP/Zabbix berada di Buku 33 dan Firewall/VPN on-premises di Buku 34</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan cakupan menjaga kedalaman pembahasan rekayasa jaringan cloud agar pembaca memperoleh rujukan teknis yang fokus dan praktis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung persentase subbab Buku 35 yang tepat berada di dalam cakupan cloud networking.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seluruh 101 subbab pada Blueprint Buku 35 berada tepat dalam ruang lingkup cloud networking dan hybrid connectivity tanpa melenceng ke materi cloud umum. Skor kesesuaian adalah (101 / 101) x 100% = 100,00%. Latihan: Periksa kesesuaian cakupan tiap bab baru sebelum menulis naskah penuh.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orkestrasi serverless Lambda atau komputasi GPU.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan posisi Buku 35 dalam seri Administrasi Jaringan.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan panduan subnetting VPC dengan tutorial dasar penggunaan virtual machine atau database cloud.</p>
</details>

<details open><summary><h3>E. Daftar Pustaka Terverifikasi dan Ringkasan Struktur Blueprint</h3></summary>
<p><em>Rujukan resmi terverifikasi dan validasi kelengkapan 20 bab Buku 35 (Chauhan et al., 2018)</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendokumentasikan seluruh pustaka primer terverifikasi dan merangkum kelengkapan struktur 20 bab dan 101 subbab Blueprint Buku 35. Sumber rujukan: (Chauhan et al., 2018).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Chauhan, S., et al. (2018). AWS Certified Advanced Networking Official Study Guide: Specialty Exam. Wiley/Sybex. ISBN 978-1-119-54900-0</li>
<li>Kurose, J. F. &amp; Ross, K. W. (2021). Computer Networking: A Top-Down Approach (8th Global Ed.). Pearson. ISBN 978-1-292-40546-9</li>
<li>Stallings, W. (2018). Network Security Essentials: Applications and Standards (6th Ed.). Pearson. ISBN 978-0-13-452733-8</li>
<li>Julian, M. (2017). Practical Monitoring: Effective Strategies for the Real World. O&#x27;Reilly Media. ISBN 978-1-4919-5735-6</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar pustaka terverifikasi menjamin setiap prinsip arsitektur VPC, perutean BGP, keamanan berlapis, dan Direct Connect bersumber dari literatur resmi yang diakui industri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi kelengkapan subbab blueprint melalui N_subbab = sum(S_b) untuk b = 1 sampai 20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ringkasan struktur Blueprint Buku 35 terdiri dari 20 bab dan 101 subbab, dengan 19 bab masing-masing berisi 5 subbab serta Bab 3 berisi 6 subbab: (19 x 5) + 6 = 95 + 6 = 101 subbab. Latihan: Pastikan seluruh 20 bab dan 101 subbab lulus audit otomatis sebelum produksi naskah dimulai.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup seluruh referensi resmi Buku 35; tidak membahas cloud umum (dibahas di Buku 19-24).</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup resmi yang mengikat seluruh isi Blueprint Buku 35.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan angka jumlah bab atau subbab yang tidak sesuai dengan dokumen akhir atau mengutip referensi yang tidak relevan.</p>
</details>

</details>
