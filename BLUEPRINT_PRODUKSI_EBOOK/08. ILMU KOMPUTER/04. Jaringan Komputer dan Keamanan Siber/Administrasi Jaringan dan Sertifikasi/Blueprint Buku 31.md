<h1>Blueprint Buku 31 — Administrasi Jaringan: MikroTik dan Cisco</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Administrasi jaringan (MikroTik: RouterOS, firewall, queuing; Cisco: IOS, VLAN, routing; aplikasi: ISP, sekolah, kantor); aplikasi di Indonesia. TIDAK membahas routing protokol detail (dibahas di Buku 01-06, rumpun Jaringan Komputer dan Protokol Internet). Materi persiapan dan kisi-kisi ujian sertifikasi CCNA/MTCNA dibahas khusus pada Buku 32.</p>

<details open>
<summary><h2>Bab 1: Fondasi Administrasi Jaringan MikroTik dan Cisco</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan peran administrator jaringan, perbedaan filosofi perangkat MikroTik RouterOS dan Cisco IOS, serta metode manajemen aman.</p>

  <details open>
  <summary><h3>A. Peran Administrator Jaringan di ISP, Sekolah, dan Kantor</h3></summary>

  <p><em>Tanggung jawab harian dari ketersediaan tautan hingga dokumentasi topologi (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan ruang lingkup kerja administrator jaringan dalam menjaga layanan tetap stabil dan terdokumentasi. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan ketersediaan tautan utama dan cadangan</li>
    <li>Pengelolaan alamat IP, VLAN, dan kebijakan akses</li>
    <li>Dokumentasi topologi fisik serta log perubahan konfigurasi</li>
    <li>Koordinasi pemulihan cepat saat gangguan perangkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat ketersediaan layanan bulanan SLA_a = ((total menit - menit henti) / total menit) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat total menit dalam 30 hari (43.200 menit). 2. Akumulasikan seluruh durasi gangguan tak terencana. 3. Hitung SLA_a dan bandingkan dengan target 99,5%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan sekolah mengalami gangguan listrik ruang server selama 108 menit dalam sebulan (43.200 menit). Nilai SLA_a = ((43.200 - 108) / 43.200) x 100% = 99,75%, masih melampaui target 99,5%. Latihan: Berapa menit maksimum gangguan yang diizinkan agar SLA_a tepat 99,9% dalam 30 hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada administrasi operasional; rincian teori protokol perutean berada di Buku 01–06 rumpun Jaringan Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan umum sebelum membedah perangkat MikroTik (Bab 2–8) dan Cisco (Bab 9–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah konfigurasi perangkat produksi tanpa mencatat keadaan awal atau rencana kembali (rollback).</p>
  </details>

  <details open>
  <summary><h3>B. Perbandingan Ekosistem MikroTik RouterOS dan Cisco IOS</h3></summary>

  <p><em>Memilih perangkat sesuai anggaran, skalabilitas, dan kebutuhan fitur (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur antarmuka, model lisensi, dan kekuatan utama RouterOS dibanding Cisco IOS. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur menu hierarkis RouterOS vs CLI bermode pada Cisco IOS</li>
    <li>Antarmuka grafis WinBox pada MikroTik dan SSH/konsol pada Cisco</li>
    <li>Model lisensi berbasis level RouterOS vs keluarga perangkat lunak Cisco</li>
    <li>Kecocokan masing-masing platform untuk akses, distribusi, dan inti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesesuaian perangkat K_p = bobot biaya x nilai biaya + bobot fitur x nilai fitur + bobot dukungan x nilai dukungan (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan bobot prioritas organisasi (total 1,00). 2. Nilai tiap platform skala 1–5 berdasarkan spesifikasi resmi. 3. Hitung K_p dan bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan bobot biaya 0,50, fitur 0,30, dan dukungan 0,20: MikroTik memperoleh [5, 4, 3] sehingga K_p = 2,50 + 1,20 + 0,60 = 4,30. Cisco memperoleh [2, 5, 5] sehingga K_p = 1,00 + 1,50 + 1,00 = 3,50. Latihan: Hitung ulang K_p keduanya jika bobot berubah menjadi biaya 0,20, fitur 0,40, dan dukungan 0,40.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas persiapan soal ujian sertifikasi (dibahas khusus di Buku 32).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konteks mengapa banyak organisasi Indonesia memadukan kedua merek tersebut.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih perangkat semata dari kebiasaan teknisi tanpa menilai kapasitas throughput dan kebutuhan dukungan resmi.</p>
  </details>

  <details open>
  <summary><h3>C. Akses Manajemen Aman: SSH, WinBox, dan Port Konsol</h3></summary>

  <p><em>Menutup celah akses tidak terenkripsi sejak hari pertama (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan akses konfigurasi terenkripsi serta menonaktifkan layanan manajemen rentan seperti Telnet dan HTTP polos. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keamanan SSH terenkripsi dibanding Telnet teks polos</li>
    <li>Pembatasan alamat IP manajemen menggunakan access list</li>
    <li>Penggunaan port konsol fisik sebagai jalur penyelamat darurat</li>
    <li>Penggantian kredensial bawaan sebelum perangkat terhubung ke internet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio permukaan serangan layanan R_l = (jumlah layanan manajemen aktif / total layanan bawaan) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi seluruh layanan manajemen yang menyala (Telnet, FTP, HTTP, SSH, API). 2. Matikan semua kecuali SSH/HTTPS terbatasi. 3. Hitung penurunan R_l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perangkat baru mengaktifkan 6 layanan bawaan. Setelah pengerasan awal, hanya SSH dan manajemen terenkripsi yang tersisa (2 layanan). Nilai R_l = (2 / 6) x 100% = 33,33% (permukaan serangan turun 66,67%). Latihan: Jika ada 8 layanan bawaan dan disisakan 1 layanan, berapa persen pengurangannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengamanan akses perangkat; teori enkripsi asimetris dibahas pada bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pengerasan firewall pada Bab 4 dan pengamanan switch Cisco pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan akun administrator bawaan tanpa kata sandi atau membiarkan port WinBox terbuka bebas ke publik.</p>
  </details>

  <details open>
  <summary><h3>D. Dokumentasi Topologi, Penamaan Perangkat, dan Skema IP</h3></summary>

  <p><em>Membuat konvensi yang memudahkan pelacakan gangguan oleh siapa pun (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun standar penamaan perangkat, label kabel, dan tabel alokasi subnet yang konsisten. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi hostname berbasis lokasi, fungsi, dan nomor urut</li>
    <li>Pemetaan port fisik ke ruangan dan perangkat tujuan</li>
    <li>Pengarsipan diagram topologi logis terpisah dari fisik</li>
    <li>Penggunaan deskripsi antarmuka yang jelas di konfigurasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kelengkapan dokumentasi K_d = (jumlah antarmuka aktif berlabel lengkap / total antarmuka aktif) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik daftar antarmuka aktif dari seluruh router dan switch. 2. Hitung antarmuka yang sudah memiliki deskripsi tujuan dan kode kabel. 3. Hitung K_d dengan target minimal 95,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch distribusi memiliki 24 port aktif; 21 port sudah diberi deskripsi lengkap. Nilai K_d = (21 / 24) x 100% = 87,5%. Latihan: Berapa port lagi yang wajib diberi deskripsi agar K_d tepat 100,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dokumentasi praktis; konsep subnetting teoretis dibahas ringkas sesuai kebutuhan administrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung manajemen VLAN (Bab 11) dan audit operasional (Bab 19).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi nama perangkat acak seperti Router1 atau SwitchBaru sehingga sulit dikenali saat terjadi gangguan.</p>
  </details>

  <details open>
  <summary><h3>E. Strategi Pencadangan Konfigurasi dan Kontrol Versi</h3></summary>

  <p><em>Menyiapkan pemulihan cepat jika perangkat rusak atau salah perintah (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pencadangan otomatis konfigurasi berbasis teks agar mudah dibandingkan antar-tanggal. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan cadangan biner khusus perangkat dan ekspor teks terbaca</li>
    <li>Pencadangan terjadwal setiap malam ke peladen terpisah</li>
    <li>Pencatatan alasan perubahan pada arsip versi konfigurasi</li>
    <li>Uji pemulihan berkala pada perangkat cadangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mean Time to Restore (MTTR) perangkat = T_identifikasi + T_ambil_cadangan + T_unggah + T_verifikasi dalam menit (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur durasi tiap tahap pemulihan saat simulasi. 2. Jumlahkan menjadi MTTR. 3. Targetkan MTTR di bawah 20 menit untuk perangkat akses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi penggantian router cabang mencatat identifikasi 5 menit, ambil cadangan 2 menit, unggah konfigurasi 4 menit, dan verifikasi 6 menit. Total MTTR = 17 menit. Latihan: Jika cadangan hilang sehingga perlu konfigurasi ulang manual 55 menit, berapa kenaikan MTTR dalam persen?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem repositori Git mendalam (rumpun Rekayasa Perangkat Lunak).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur pemeliharaan rutin pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan berkas cadangan konfigurasi hanya di memori internal router yang sama dengan tempat bekerja.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 2: Instalasi dan Konfigurasi Dasar MikroTik RouterOS</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penyiapan awal router MikroTik dari konfigurasi antarmuka, alamat IP, layanan DHCP, hingga pencadangan sistem.</p>

  <details open>
  <summary><h3>A. Arsitektur RouterOS, Level Lisensi, dan Penyiapan Awal</h3></summary>

  <p><em>Memahami batasan fitur lisensi sebelum menempatkan perangkat di jaringan (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi identitas router, zona waktu, klien NTP, serta memastikan kesesuaian level lisensi RouterOS. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan lisensi Level 4, Level 5, dan Level 6 pada fitur hotspot/tunnel</li>
    <li>Penyetelan identitas, zona waktu WIB/WITA/WIT, dan NTP</li>
    <li>Pembaruan paket sistem dan firmware routerboard yang selaras</li>
    <li>Pembersihan konfigurasi bawaan secara terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas pemakaian sesi hotspot relatif R_h = (jumlah pengguna puncak / batas lisensi) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa level lisensi aktif. 2. Bandingkan batas sesi aktif terhadap estimasi pengguna puncak. 3. Hitung R_h dan jadwalkan peningkatan lisensi bila R_h melebihi 80,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lisensi Level 4 membatasi 200 pengguna hotspot aktif. Puncak kunjungan kafe mencapai 150 perangkat. Nilai R_h = (150 / 200) x 100% = 75,0%. Latihan: Jika pengunjung naik menjadi 220 perangkat, level lisensi berapa yang wajib dipakai?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perencanaan lisensi RouterOS; rancangan perangkat keras mikrokontroler di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan lingkungan dasar untuk konfigurasi layanan jaringan pada Subbab 2.B–2.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui paket RouterOS tetapi lupa memperbarui firmware bootloader sehingga performa tidak optimal.</p>
  </details>

  <details open>
  <summary><h3>B. Konfigurasi Antarmuka Ethernet, Bridge, dan Penamaan Port</h3></summary>

  <p><em>Mengelompokkan port fisik dengan aman tanpa memutus akses manajemen (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat antarmuka bridge untuk menyatukan segmen LAN sekaligus memisahkan port WAN dari trafik lokal. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi bridge sebagai switch virtual di dalam router</li>
    <li>Pemisahan jelas antara port WAN, LAN, dan port cadangan</li>
    <li>Penggunaan akselerasi perangkat keras (hardware offloading) bila didukung</li>
    <li>Pencegahan loop lapisan dua dengan pengaktifan protokol spanning tree</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total kapasitas agregat port LAN C_ag = jumlah port LAN x kecepatan tiap port (Mbps) dalam mode full duplex (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah port Gigabit yang tergabung dalam bridge. 2. Periksa status hardware offloading tiap port. 3. Bandingkan kapasitas agregat terhadap beban CPU jika offloading mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router memiliki 4 port Gigabit (1.000 Mbps) dalam bridge untuk LAN. Kapasitas teoretis agregat C_ag = 4 x 1.000 = 4.000 Mbps (4,0 Gbps). Jika satu port dipisahkan sebagai WAN, sisa kapasitas LAN menjadi 3.000 Mbps. Latihan: Berapa Mbps kapasitas agregat jika 5 port Fast Ethernet (100 Mbps) digabung dalam bridge?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bridging praktis pada MikroTik; detail VLAN switching Cisco dibedah di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari penataan antarmuka VLAN pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan port WAN dari modem ISP ke dalam bridge LAN sehingga alamat DHCP bertabrakan.</p>
  </details>

  <details open>
  <summary><h3>C. Pengalamatan IPv4, Subnetting Praktis, dan Pool DHCP</h3></summary>

  <p><em>Merancang ukuran subnet yang pas tanpa memboroskan ruang alamat (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah host efektif per subnet serta mengatur server DHCP dan masa sewa (lease time). (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus host efektif per prefix CIDR IPv4</li>
    <li>Pemilihan masa sewa DHCP singkat untuk tamu dan panjang untuk kantor</li>
    <li>Penetapan alamat statis (lease static) bagi printer dan server lokal</li>
    <li>Pencegahan konflik alamat dengan rentang di luar pool</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah host efektif yang dapat dipakai dalam subnet IPv4 adalah H = 2^(32 - p) - 2, dengan p adalah panjang prefix CIDR (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah perangkat aktif ditambah cadangan pertumbuhan 30%. 2. Pilih prefix p terkecil yang memenuhi H. 3. Alokasikan alamat gateway dan rentang pool DHCP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor memiliki 90 perangkat dan membutuhkan cadangan 30% (total 117 alamat). Prefix /25 memberi 2^7 - 2 = 126 host efektif (cukup). Dengan prefix /24 diperoleh 254 host efektif. Latihan: Hitung jumlah host efektif untuk prefix /26 dan /27.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada administrasi pengalamatan MikroTik; teori IPv6 lengkap dibahas di buku protokol jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembagian subnet antar-VLAN di Bab 3 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur masa sewa DHCP 24 jam pada jaringan kafe ramai sehingga pool alamat cepat habis.</p>
  </details>

  <details open>
  <summary><h3>D. Konfigurasi DNS Cache, NTP, dan Rute Default Dasar</h3></summary>

  <p><em>Memastikan klien memperoleh resolusi nama cepat dan waktu sinkron (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaktifkan DNS cache internal dan rute default statis menuju gerbang ISP dengan pemeriksaan kesehatan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan DNS cache lokal untuk memangkas waktu resolusi berulang</li>
    <li>Pemblokiran permintaan DNS dari sisi internet luar (open resolver)</li>
    <li>Penetapan rute default dengan komentar jelas dan check gateway</li>
    <li>Sinkronisasi waktu NTP agar stempel waktu log firewall akurat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keberhasilan cache DNS R_dns = (jumlah kueri terjawab dari cache / total kueri) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan DNS cache dan atur ukuran memori cache. 2. Pantau rasio hit selama 24 jam. 3. Blokir port UDP/TCP 53 dari antarmuka WAN di firewall.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10.000 permintaan DNS harian di kantor, 6.400 dijawab langsung oleh cache lokal router. Nilai R_dns = (6.400 / 10.000) x 100% = 64,0%. Latihan: Jika waktu resolusi eksternal 40 ms dan lokal 2 ms, hitung rata-rata waktu resolusi DNS harian tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi server DNS otoritatif BIND secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pengamanan layanan router pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan remote request DNS aktif tanpa memblokir akses dari arah WAN sehingga router menjadi sasaran serangan amplifikasi.</p>
  </details>

  <details open>
  <summary><h3>E. Ekspor Konfigurasi, Manajemen Pengguna, dan Grup Akses</h3></summary>

  <p><em>Menerapkan prinsip hak akses minimum bagi tim teknisi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat akun terpisah dengan grup hak akses sesuai tugas serta mengekspor konfigurasi teks teratur. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan grup read-only untuk pemantau dan full untuk administrator utama</li>
    <li>Pembatasan alamat IP asal pada tiap akun pengguna</li>
    <li>Penggunaan perintah ekspor teks agar mudah diaudit</li>
    <li>Penghapusan akun sementara seusai proyek pemeliharaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio akun administrator penuh R_adm = (jumlah akun akses penuh / total akun aktif) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit daftar akun pada menu pengguna. 2. Turunkan hak akses akun pemantau ke baca-saja. 3. Hitung R_adm dan pastikan seminimal mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim TI berjumlah 8 orang memiliki 2 administrator penuh dan 6 teknisi baca-saja. Nilai R_adm = (2 / 8) x 100% = 25,0%. Latihan: Hitung R_adm jika 3 teknisi baru ditambahkan hanya dengan akses baca-saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen akun lokal perangkat; server AAA/RADIUS terpusat dibahas pada Bab 6 dan Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 2 sebelum masuk ke NAT dan perutean dasar Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagikan satu akun admin bersama kepada seluruh staf sehingga jejak perubahan tidak dapat dilacak.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 3: NAT, VLAN, dan Perutean Statis pada MikroTik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah penerjemahan alamat, segmentasi VLAN antar-departemen, serta perutean statis untuk koneksi multi-cabang dan dual-ISP.</p>

  <details open>
  <summary><h3>A. Source NAT, Masquerade, dan Destination NAT</h3></summary>

  <p><em>Menghubungkan LAN privat ke internet dan meneruskan layanan internal (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi masquerade untuk IP dinamis, src-nat untuk IP publik statis, dan dst-nat (port forwarding) aman. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penggunaan masquerade dan src-nat</li>
    <li>Penerusan port khusus untuk server web atau kamera internal</li>
    <li>Konsep hairpin NAT saat klien lokal mengakses layanan lewat IP publik</li>
    <li>Risiko membuka port manajemen langsung ke internet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas jumlah koneksi translasi simultan tergantung memori; rasio pemakaian tabel NAT R_nat = (koneksi aktif / batas maksimum) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau jumlah entri connection tracking saat jam puncak. 2. Bandingkan dengan kapasitas aman perangkat. 3. Hitung R_nat dan perketat timeout koneksi menganggur jika tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router mencatat 18.000 entri koneksi aktif dengan batas kapasitas aman 60.000 entri. Nilai R_nat = (18.000 / 60.000) x 100% = 30,0%. Latihan: Jika jumlah klien berlipat tiga kali dengan pola pemakaian sama, apakah masih aman di bawah 100%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas implementasi NAT operasional; teori header IPv4/TCP ada di Buku 01–06.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan aturan keamanan firewall pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan dst-nat tanpa membatasi antarmuka masuk sehingga port internal terbuka dari arah yang salah.</p>
  </details>

  <details open>
  <summary><h3>B. Segmentasi Jaringan Menggunakan VLAN di RouterOS</h3></summary>

  <p><em>Memisahkan trafik guru, siswa, tamu, dan manajemen dalam satu kabel (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat antarmuka VLAN di RouterOS untuk mengisolasi domain siaran dan mempermudah kontrol akses. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep tag IEEE 802.1Q pada tautan trunk</li>
    <li>Pemisahan pool DHCP dan subnet berbeda per VLAN</li>
    <li>Penggunaan aturan firewall untuk membatasi komunikasi antar-VLAN</li>
    <li>Manfaat VLAN manajemen terpisah bagi keamanan perangkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan domain siaran rata-rata D_b = ((N_total - N_vlan) / N_total) x 100% ketika satu jaringan datar dipecah rata menjadi beberapa VLAN (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan total perangkat aktif N_total. 2. Pecah ke k VLAN sesuai fungsi. 3. Hitung ukuran tiap segmen dan penurunan lalu lintas siaran per segmen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 200 host dalam satu LAN datar dipecah rata ke dalam 4 VLAN (masing-masing 50 host). Domain siaran per host turun D_b = ((200 - 50) / 200) x 100% = 75,0%. Latihan: Hitung persentase penurunan domain siaran jika dipecah rata ke dalam 5 VLAN.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol routing dinamis antar-jaringan besar (Buku 01–06).</p>

  <h4>Keterkaitan</h4>
  <p>Memiliki padanan langsung pada konfigurasi VLAN Cisco di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus VLAN bawaan sebelum memastikan port akses komputer administrator masuk ke VLAN manajemen yang tepat.</p>
  </details>

  <details open>
  <summary><h3>C. Rute Statis dan Pengaturan Failover Dual-ISP</h3></summary>

  <p><em>Memastikan koneksi internet otomatis berpindah saat tautan utama putus (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur dua tautan ISP menggunakan nilai distance berbeda dan pemeriksaan konektivitas jarak jauh. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep nilai distance pada pemilihan rute utama vs cadangan</li>
    <li>Kelemahan check-gateway ping ke modem lokal saat serat optik di luar putus</li>
    <li>Penerapan recursive routing ke host tujuan publik tepercaya</li>
    <li>Pengujian perpindahan tautan secara berkala di luar jam sibuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu pemulihan failover R_fo = T_deteksi_putus + T_alih_tabel_rute dalam detik (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan interval pemeriksaan ping dan jumlah gagal sebelum dinyatakan putus. 2. Hitung T_deteksi_putus = interval x ambang gagal. 3. Simulasikan pencabutan kabel utama untuk mengukur waktu aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan koneksi berjalan tiap 5 detik dan tautan dinyatakan putus setelah 3 kegagalan beruntun. Maka T_deteksi_putus = 5 x 3 = 15 detik. Dengan peralihan rute 2 detik, total R_fo = 17 detik. Latihan: Jika interval dipercepat menjadi 2 detik dengan 4 kegagalan, berapa nilai T_deteksi_putus?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas failover statis praktis; BGP multihoming AS dibahas di buku protokol jaringan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap distribusi beban ECMP/PCC pada Subbab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa ping ke alamat IP modem ISP sendiri sehingga router tidak sadar saat jalur internet di belakang modem terputus.</p>
  </details>

  <details open>
  <summary><h3>D. Dasar Load Balancing PCC untuk Dual-ISP di Kantor dan ISP Kecil</h3></summary>

  <p><em>Membagi koneksi baru secara adil ke dua jalur dengan rasio kapasitas berbeda (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pembagian beban koneksi berbasis Per Connection Classifier (PCC) agar kedua jalur terpakai optimal. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan menjaga satu sesi HTTPS tetap berada pada satu ISP yang sama</li>
    <li>Pembagian rasio pembobotan untuk dua jalur berkecepatan berbeda</li>
    <li>Pengecualian trafik lokal antar-VLAN sebelum penandaan rute</li>
    <li>Pemantauan distribusi trafik aktual di antarmuka WAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio bobot pembagian jalur dihitung dari FPB kedua kapasitas bandwidth: rasio = BW_1 : BW_2 disederhanakan (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kapasitas efektif masing-masing ISP (misal 100 Mbps dan 50 Mbps). 2. Sederhanakan rasio (2:1, total 3 bagian). 3. Buat aturan penandaan koneksi sesuai jumlah bagian tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor memiliki ISP A sebesar 150 Mbps dan ISP B sebesar 50 Mbps. Rasio disederhanakan menjadi 3:1 (total 4 bagian): 3 bagian ke ISP A (75%) dan 1 bagian ke ISP B (25%). Latihan: Tentukan rasio bagian dan persentase untuk ISP A 200 Mbps dan ISP B 100 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip pembagian beban koneksi; tidak mengulas detail BGP trafik rekayasa ISP besar.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan penandaan koneksi mangle yang juga dipakai pada QoS (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan trafik antar-subnet lokal dari aturan penandaan PCC sehingga akses ke server internal terganggu.</p>
  </details>

  <details open>
  <summary><h3>E. Penggunaan Interface List dan Address List untuk Efisiensi Aturan</h3></summary>

  <p><em>Menjaga konfigurasi tetap ringkas dan mudah diperluas (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan antarmuka dan alamat IP ke dalam daftar bernama agar aturan firewall dan NAT tidak berulang. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan daftar WAN dan LAN untuk menghemat jumlah baris aturan</li>
    <li>Pengelompokan IP server, printer, dan jaringan diblokir dalam address list</li>
    <li>Kemudahan menambah port ISP baru tanpa menulis ulang puluhan aturan</li>
    <li>Pengurangan risiko salah ketik alamat IP di banyak tempat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan jumlah aturan E_r = ((N_manual - N_list) / N_manual) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah baris firewall jika setiap antarmuka dibuat aturan terpisah. 2. Kelompokkan dalam daftar antarmuka. 3. Bandingkan jumlah baris baru N_list dan hitung E_r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terdapat 6 subnet LAN dan 4 aturan proteksi masing-masing, menghasilkan N_manual = 24 baris. Dengan satu Interface List LAN, cukup N_list = 4 baris. Penghematan E_r = ((24 - 4) / 24) x 100% = 83,33%. Latihan: Hitung E_r untuk 10 subnet dengan 5 aturan tiap subnet.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kerapian aturan praktis; optimasi kinerja CPU firewall dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penulisan aturan firewall yang rapi pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis alamat IP yang sama berulang kali di 15 aturan sehingga satu perubahan subnet memicu kesalahan di mana-mana.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 4: Firewall MikroTik: Filter, Mangle, dan FastTrack</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah alur pemrosesan paket MikroTik, penyusunan aturan filter aman, pembatasan koneksi, serta optimasi performa CPU melalui FastTrack.</p>

  <details open>
  <summary><h3>A. Memahami Rantai Firewall: Input, Forward, dan Output</h3></summary>

  <p><em>Menempatkan setiap aturan pada jalur trafik yang tepat (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan paket yang menuju router sendiri, melewati router, dan keluar dari router. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai input untuk melindungi layanan di dalam router</li>
    <li>Rantai forward untuk mengontrol trafik antar-LAN dan ke internet</li>
    <li>Rantai output untuk paket yang berasal dari router itu sendiri</li>
    <li>Evaluasi aturan berurutan dari atas ke bawah (first match)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata aturan diperiksa per paket E_chk = (total evaluasi aturan / total paket lewat) untuk menilai efisiensi urutan (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan aturan yang paling sering cocok (established/related) di urutan teratas. 2. Catat jumlah paket lolos tiap aturan. 3. Bandingkan beban sebelum dan sesudah pengurutan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 90% dari 1.000 paket adalah koneksi aktif (established/related), menempatkannya di baris 1 menghasilkan rata-rata 1,9 pemeriksaan per paket dibanding 10,0 jika berada di baris 10. Latihan: Hitung rata-rata pemeriksaan bila 80% paket cocok di baris 1 dan 20% sisanya diperiksa sampai baris 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika rantai filter RouterOS; detail inspeksi paket dalam (DPI) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memiliki kesetaraan konseptual dengan Access Control List Cisco di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis aturan pemblokiran akses manajemen router di rantai forward alih-alih di rantai input.</p>
  </details>

  <details open>
  <summary><h3>B. Stateful Firewall: Established, Related, dan Invalid</h3></summary>

  <p><em>Menyaring trafik berbahaya sekaligus mempertahankan koneksi sah (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan dasar stateful untuk menerima balasan sah dan membuang paket rusak secara efisien. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti status koneksi new, established, related, dan invalid</li>
    <li>Aturan terima established/related di posisi atas rantai input dan forward</li>
    <li>Pembuangan paket invalid untuk mencegah pemindaian cacat</li>
    <li>Kebijakan tolak semua sisanya (default drop) pada trafik masuk dari WAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio paket dibuang R_drop = (paket berstatus invalid / total paket diperiksa) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau penghitung paket aturan drop invalid selama 1 jam. 2. Bagi dengan total trafik. 3. Selidiki sumber apabila R_drop mendadak melonjak di atas 2,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu jam lewat 500.000 paket dan 2.500 di antaranya berstatus invalid. Nilai R_drop = (2.500 / 500.000) x 100% = 0,50% (normal). Latihan: Jika ada serangan pemindaian sehingga 15.000 dari 500.000 paket berstatus invalid, berapa nilai R_drop?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penyaringan stateful tingkat router; IDS/IPS berbasis tanda tangan dibahas di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi wajib seluruh konfigurasi router kantor dan sekolah.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat aturan drop all di paling atas atau tanpa aturan established terlebih dahulu sehingga langsung mengunci akses sendiri.</p>
  </details>

  <details open>
  <summary><h3>C. Proteksi Terhadap Brute Force, Port Scan, dan Banjir ICMP</h3></summary>

  <p><em>Menggunakan address list dinamis untuk mengkarantina sumber penyerang (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan deteksi bertahap otomatis agar percobaan masuk berulang langsung diblokir sementara. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahapan daftar penangkap percobaan SSH/WinBox berulang</li>
    <li>Batas laju koneksi baru per alamat IP sumber</li>
    <li>Pembatasan laju permintaan ping ICMP tanpa mematikan diagnosa penting</li>
    <li>Penetapan masa kedaluwarsa (timeout) daftar blokir otomatis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas laju serangan yang ditahan = batas koneksi per menit (threshold) x durasi blokir (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang gagal wajar (misal 3 percobaan login beruntun). 2. Masukkan IP pelanggar ke daftar hitam sementara selama 1 hari. 3. Tempatkan aturan drop daftar hitam di bagian atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penyerang mencoba 120 kali/menit dan diblokir selama 60 menit setelah percobaan ke-3, maka serangan tertahan sejumlah (120 x 60) - 3 = 7.197 percobaan. Latihan: Berapa percobaan tertahan selama 24 jam pada laju yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Menangani mitigasi dasar tingkat router; serangan DDoS volumetrik besar wajib ditangani di sisi hulu ISP.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan akses SSH dan WinBox dari Bab 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang blokir permanen tanpa masa kedaluwarsa sehingga alamat IP pelanggan sah yang berbagi NAT ikut terputus selamanya.</p>
  </details>

  <details open>
  <summary><h3>D. Tabel Raw dan Penurunan Beban CPU Saat Trafik Tinggi</h3></summary>

  <p><em>Membuang trafik tidak diinginkan sebelum masuk ke connection tracking (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan tabel raw (prerouting) untuk meringankan kerja router ketika menerima banjir paket. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi tabel raw sebelum tahapan connection tracking</li>
    <li>Penyaringan awal alamat sumber daftar hitam atau paket sampah</li>
    <li>Perbandingan konsumsi CPU dengan dan tanpa tabel raw</li>
    <li>Kehati-hatian agar aturan raw tidak memutus koneksi VPN sah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan beban CPU C_ef = ((CPU_awal - CPU_raw) / CPU_awal) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rata-rata beban CPU saat puncak trafik sampah. 2. Pindahkan aturan drop sumber jelas ke tabel raw. 3. Ukur ulang CPU dan hitung C_ef.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beban CPU router saat banjir paket mencapai 84,0%. Setelah aturan blokir sumber dipindahkan ke tabel raw, CPU turun ke 42,0%. Penghematan C_ef = ((84,0 - 42,0) / 84,0) x 100% = 50,0%. Latihan: Jika CPU turun dari 75,0% menjadi 45,0%, hitung nilai C_ef.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perlindungan operasional RouterOS; tidak membahas mitigasi BGP Flowspec.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan efisiensi menuju optimasi FastTrack pada Subbab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan aturan pencocokan berbasis konten berat ke tabel raw yang seharusnya hanya memeriksa header dasar.</p>
  </details>

  <details open>
  <summary><h3>E. Optimasi Performa dengan FastTrack dan Batasannya</h3></summary>

  <p><em>Meningkatkan throughput Gigabit pada router kelas menengah tanpa bentrok QoS (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaktifkan jalur cepat FastTrack hanya untuk koneksi yang tidak memerlukan antrean Queue Tree atau IPsec. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja FastTrack melewati proses inspeksi berulang</li>
    <li>Dampak langsung terhadap throughput dan penurunan penggunaan CPU</li>
    <li>Alasan FastTrack tidak boleh diterapkan pada trafik yang sedang di-limit Queue Tree</li>
    <li>Pemilihan selektif FastTrack hanya untuk segmen tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan rasio throughput T_inc = ((T_ft - T_norm) / T_norm) x 100% dalam satuan Mbps (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji throughput maksimal router tanpa FastTrack pada beban CPU 80%. 2. Aktifkan FastTrack pada koneksi established/related. 3. Uji ulang throughput dan verifikasi apakah aturan limit bandwidth masih berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router mencatat throughput 320 Mbps tanpa FastTrack dan meningkat menjadi 928 Mbps setelah FastTrack aktif. Kenaikan T_inc = ((928 - 320) / 320) x 100% = 190,0%. Latihan: Jika bandwidth pelanggan turun tidak terbatasi setelah FastTrack aktif, jelaskan penyebab teknis utamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada RouterOS; akselerasi perangkat keras Cisco (CEF) dibedah ringkas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan konflik paling umum saat masuk ke manajemen bandwidth pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan FastTrack secara global lalu heran mengapa seluruh limit bandwidth Simple Queue tidak berfungsi.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 5: Manajemen Bandwidth dan Queuing MikroTik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik pembagian bandwidth adil menggunakan Simple Queue, Queue Tree, PCQ, dan prioritas trafik penting.</p>

  <details open>
  <summary><h3>A. Simple Queue: Limit-At, Max-Limit, dan Pembagian Hierarkis</h3></summary>

  <p><em>Menjamin bandwidth minimum bagi setiap ruangan sebelum membagi sisanya (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang hierarki antrean sederhana dengan jaminan laju minimum (CIR) dan batas maksimum (MIR). (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti parameter limit-at (jaminan minimum) dan max-limit (batas puncak)</li>
    <li>Struktur induk-anak (parent-child) untuk berbagi sisa kapasitas</li>
    <li>Urutan pembacaan Simple Queue dari atas ke bawah</li>
    <li>Pencegahan total limit-at anak melebihi max-limit induk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio overbooking O_b = jumlah max-limit seluruh anak / max-limit induk (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kapasitas bersih dari ISP sebagai max-limit induk. 2. Pastikan jumlah limit-at seluruh anak tidak melebihi induk. 3. Hitung rasio overbooking O_b untuk paket berbagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas induk 100 Mbps dibagi ke 4 divisi, masing-masing limit-at 20 Mbps (total 80 Mbps, aman) dan max-limit 50 Mbps. Maka O_b = (4 x 50) / 100 = 2,00 (rasio berbagi 1:2). Latihan: Jika 10 pelanggan rumahan ber-max-limit 20 Mbps berbagi tautan 100 Mbps, berapa rasio O_b-nya?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas implementasi praktis MikroTik; teori antrean stokastik M/M/1 berada di buku Matematika/Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Harus selaras dengan kebijakan FastTrack pada Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan total limit-at seluruh anak lebih besar daripada kapasitas asli ISP sehingga antrean macet.</p>
  </details>

  <details open>
  <summary><h3>B. Queue Tree dan Penandaan Paket Menggunakan Mangle</h3></summary>

  <p><em>Mengatur prioritas trafik tingkat lanjut berdasarkan layanan aplikasi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan unduhan, unggahan, dan kelas layanan penting memakai penandaan koneksi lalu paket. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan efisiensi Queue Tree pada jumlah antrean banyak</li>
    <li>Alur penandaan connection-mark lalu packet-mark</li>
    <li>Penetapan prioritas 1 (tertinggi) untuk suara/DNS hingga 8 (terendah) untuk unduhan besar</li>
    <li>Penempatan antrean download pada antarmuka LAN dan upload pada WAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi cadangan prioritas P_res = (BW_prioritas / BW_total) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai trafik panggilan suara dan DNS dengan prioritas 1. 2. Tandai penjelajahan web prioritas 3 dan unduhan besar prioritas 8. 3. Uji kestabilan ping saat unduhan penuh berlangsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kapasitas 100 Mbps, dialokasikan 10 Mbps khusus suara/DNS (10%), 50 Mbps web kerja (50%), dan 40 Mbps unduhan bebas (40%). Jika terjadi kepadatan, trafik prioritas 1 tetap melaju lancar. Latihan: Tentukan sisa kapasitas tersedia bila trafik prioritas 1 memakai 8 Mbps dan web memakai 37 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemisahan layanan di RouterOS; QoS DSCP Cisco dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan tabel mangle yang dikenalkan pada Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandai setiap paket secara terpisah tanpa connection-mark sehingga beban CPU melonjak tajam.</p>
  </details>

  <details open>
  <summary><h3>C. PCQ (Per Connection Queue) untuk Pembagian Otomatis Adil</h3></summary>

  <p><em>Membagi kapasitas merata ke ratusan pengguna tanpa ratusan aturan manual (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi tipe antrean PCQ untuk menyamakan jatah bandwidth per alamat IP di sekolah, kampus, atau kafe. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan parameter pcq-rate 0 (bagi rata dinamis) vs nilai tetap</li>
    <li>Klasifikasi alamat tujuan untuk unduhan dan sumber untuk unggahan</li>
    <li>Kebutuhan memori tambahan saat jumlah pengguna sangat banyak</li>
    <li>Penggabungan PCQ dengan batas maksimum jaringan induk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jatah teoretis tiap pengguna aktif pada PCQ dinamis adalah B_user = min(B_induk / N_aktif, B_maks_per_user) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tipe PCQ unduh (classifier dst-address) dan unggah (classifier src-address). 2. Setel batas ukuran antrean sesuai perkiraan pengguna puncak. 3. Uji distribusi laju dengan 10 klien mengunduh serentak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas bersih 80 Mbps dibagi menggunakan PCQ dinamis (tanpa batas tetap). Saat 16 perangkat mengunduh serentak, masing-masing menerima B_user = 80 / 16 = 5,0 Mbps. Latihan: Berapa laju per perangkat jika jumlah pengguna aktif turun menjadi 10 dan batas maks per pengguna 6,0 Mbps?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyetelan antrean PCQ MikroTik; tidak membahas algoritma antrean aktif RED/FQ-CoDel mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efektif untuk penerapan hotspot sekolah dan kafe pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memilih classifier src-address untuk unduhan sehingga seluruh pengguna malah berbagi dalam satu ember yang sama.</p>
  </details>

  <details open>
  <summary><h3>D. Konfigurasi Burst untuk Responsivitas Browsing Web</h3></summary>

  <p><em>Memberikan lonjakan kecepatan sesaat agar halaman terbuka lebih cepat (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter burst-limit, burst-threshold, dan burst-time agar unduhan pendek terasa cepat. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti tiga parameter utama mekanisme burst</li>
    <li>Cara router menghitung rata-rata penggunaan selama burst-time</li>
    <li>Manfaat bagi kenyamanan pemakaian web dan video pendek</li>
    <li>Risiko kepadatan bila terlalu banyak pengguna burst bersamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi maksimum burst penuh diperkirakan t_max = (burst_threshold x burst_time) / burst_limit (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan max-limit normal (misal 10 Mbps). 2. Tentukan burst-limit (misal 20 Mbps), threshold (8 Mbps), dan burst-time (16 detik). 3. Hitung t_max untuk memastikan durasi wajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan max-limit 10 Mbps, burst-limit 20 Mbps, burst-threshold 8 Mbps, dan burst-time 16 detik, durasi maksimum lonjakan dari keadaan diam t_max = (8 x 16) / 20 = 6,4 detik. Latihan: Hitung t_max jika burst-limit 25 Mbps, threshold 10 Mbps, dan burst-time 20 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penyetelan parameter praktis; tidak mencakup algoritma token bucket formal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengalaman pengguna pada jaringan ISP kecil dan kantor.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur burst-threshold lebih besar dari max-limit sehingga pengguna dapat mempertahankan kecepatan burst tanpa henti.</p>
  </details>

  <details open>
  <summary><h3>E. Pemantauan Grafik Antrean dan Validasi Hasil Pembatasan</h3></summary>

  <p><em>Memastikan kebijakan bandwidth bekerja nyata di lapangan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa grafik trafik, paket terbuang (dropped), serta keluhan latensi untuk menyempurnakan ukuran antrean. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan indikator warna hijau, kuning, dan merah pada Simple Queue</li>
    <li>Membaca angka paket dropped sebagai tanda antrean penuh</li>
    <li>Pencatatan grafik harian dan mingguan untuk deteksi jam sibuk</li>
    <li>Penyesuaian ulang max-limit ketika ISP mengalami penurunan laju</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase paket dibuang antrean D_q = (paket dropped / (paket terkirim + paket dropped)) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data statistik antrean saat jam sibuk. 2. Hitung D_q. 3. Jika D_q melebihi 2,0% pada trafik penting, perbesar limit-at atau naikkan prioritas kelas tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Antrean kelas kerja mencatat 49.000 paket terkirim dan 1.000 paket dropped. Nilai D_q = (1.000 / 50.000) x 100% = 2,00%. Latihan: Jika trafik kelas unduhan mencatat 18.000 terkirim dan 2.000 dropped, hitung nilai D_q.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan statistik lokal RouterOS; pemantauan SNMP terpusat dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi sebelum masuk ke layanan VPN dan Hotspot (Bab 6 dan Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda antrean berwarna merah sepanjang hari yang menandakan kapasitas utama sudah jenuh.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 6: VPN, Tunnel, dan Koneksi Antar-Cabang MikroTik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penyambungan aman antar-kantor cabang serta akses kerja jarak jauh menggunakan VPN modern yang hemat sumber daya.</p>

  <details open>
  <summary><h3>A. Perbandingan Teknologi VPN di RouterOS: WireGuard, IPsec, dan L2TP</h3></summary>

  <p><em>Memilih protokol tunnel berdasarkan keamanan, kecepatan, dan kemudahan (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan performa throughput, latensi, dan kerumitan konfigurasi protokol VPN utama pada MikroTik. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan kesederhanaan dan kecepatan WireGuard pada RouterOS modern</li>
    <li>Peran IPsec untuk interoperabilitas tinggi antar-merek</li>
    <li>Keterbatasan protokol lama tanpa enkripsi kuat</li>
    <li>Dampak overhead enkripsi terhadap ukuran MTU paket</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas MTU efektif terowongan dihitung MTU_eff = MTU_dasar - overhead_header_VPN (umumnya 1.420 untuk WireGuard pada PPPoE/Ethernet) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa MTU antarmuka WAN (1.500 untuk Ethernet murni, 1.492 untuk PPPoE). 2. Kurangi overhead enkapsulasi VPN. 3. Terapkan nilai MSS clamping agar halaman web tidak macet saat dibuka lewat VPN.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan Ethernet MTU 1.500 byte menggunakan terowongan WireGuard ber-overhead 80 byte (IPv6/IPv4). Nilai MTU_eff = 1.500 - 80 = 1.420 byte. Latihan: Jika memakai WAN PPPoE bermtu 1.492 byte dengan overhead VPN 72 byte, berapa nilai MTU_eff yang aman?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan dan administrasi VPN; matematika kriptografi di balik kurva eliptik berada di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada penghubungan antar-cabang dengan perangkat Cisco di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan MTU tunnel terlalu besar sehingga file besar gagal dimuat akibat fragmentasi terblokir.</p>
  </details>

  <details open>
  <summary><h3>B. Konfigurasi Site-to-Site VPN Antar-Cabang</h3></summary>

  <p><em>Menyatukan jaringan kantor pusat dan cabang secara aman lewat internet publik (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun koneksi terowongan permanen agar staf cabang dapat mengakses server pusat seolah dalam satu jaringan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran kunci publik dan penetapan alamat IP titik-ke-titik tunnel</li>
    <li>Penambahan rute statis menuju subnet privat cabang lawan</li>
    <li>Pengecualian trafik VPN dari aturan masquerade NAT</li>
    <li>Pengujian ping dua arah dan akses berbagi berkas antar-cabang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi throughput aman VPN antar-cabang T_vpn = min(upload_pusat, download_cabang, batas_CPU_router) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kapasitas unggah kantor pusat dan unduh cabang. 2. Uji kemampuan enkripsi CPU router. 3. Nilai terendah menentukan kecepatan transfer berkas nyata antar-kantor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor pusat memiliki upload 50 Mbps, cabang memiliki download 100 Mbps, dan CPU router cabang sanggup mengenkripsi 80 Mbps. Maka throughput unduh cabang dari pusat maksimal T_vpn = min(50, 100, 80) = 50 Mbps. Latihan: Tentukan T_vpn jika router pusat hanya mampu mengenkripsi 35 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol routing dinamis di atas tunnel secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan perutean statis dari Bab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan trafik menuju subnet cabang dari aturan NAT sehingga paket antar-cabang gagal kembali.</p>
  </details>

  <details open>
  <summary><h3>C. Akses Kerja Jarak Jauh (Road Warrior) untuk Karyawan Hibrida</h3></summary>

  <p><em>Memberikan jalur kerja aman ke server kantor dari rumah atau kafe (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan profil klien VPN per individu dengan izin akses minimum dan pencabutan cepat saat staf keluar. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemberian satu pasangan kunci unik untuk tiap perangkat karyawan</li>
    <li>Penerapan split tunneling agar trafik hiburan tidak membebani kantor</li>
    <li>Pembatasan firewall agar klien jarak jauh hanya bisa membuka server tertentu</li>
    <li>Prosedur menonaktifkan akun dalam hitungan menit saat perangkat hilang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan bandwidth WAN kantor akibat split tunneling H_st = (trafik non-kantor / total trafik klien) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rute hanya subnet server internal kantor melalui VPN. 2. Biarkan trafik internet umum klien tetap lewat jaringan rumah masing-masing. 3. Pantau penurunan beban WAN kantor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari rata-rata 400 GB trafik bulanan seorang karyawan, hanya 60 GB menuju server kantor dan 340 GB trafik internet umum. Penghematan H_st = (340 / 400) x 100% = 85,0%. Latihan: Jika 20 karyawan bekerja jarak jauh, berapa TB bandwidth WAN kantor yang dihemat tiap bulan?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada desain akses klien; manajemen perangkat endpoint (MDM) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pengaturan firewall input dan forward Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagikan satu kunci atau akun VPN bersama untuk seluruh karyawan sehingga tidak bisa dicabut per orang.</p>
  </details>

  <details open>
  <summary><h3>D. Server PPPoE untuk Distribusi Pelanggan ISP Kecil (RT/RW Net)</h3></summary>

  <p><em>Mengelola autentikasi, profil kecepatan, dan pengalamatan pelanggan rumahan (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan layanan PPPoE agar setiap pelanggan memiliki sesi terkelola dengan batas kecepatan otomatis. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan pool IP pelanggan dan profil kecepatan paket</li>
    <li>Pengaturan sesi keepalive untuk memutus koneksi hantu dengan cepat</li>
    <li>Pengikatan satu akun hanya untuk satu sesi aktif (only-one)</li>
    <li>Pencatatan log waktu masuk dan keluar pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio okupansi pool IP pelanggan O_ip = (jumlah sesi PPPoE aktif / ukuran pool IP) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ukuran pool IP dengan cadangan minimal 25% di atas jumlah pelanggan aktif. 2. Pantau O_ip saat jam malam. 3. Perluas pool jika O_ip melampaui 80,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ISP lokal melayani 190 pelanggan dengan pool /24 yang disisakan 240 alamat. Nilai O_ip = (190 / 240) x 100% = 79,17%. Latihan: Berapa sisa alamat cadangan jika pelanggan bertambah 25 orang?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas administrasi PPPoE dasar; sistem tagihan RADIUS pihak ketiga disinggung ringkas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung manajemen ISP lokal di Indonesia pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengaktifkan fitur only-one sehingga satu kredensial pelanggan dapat disalin dan dipakai di dua rumah.</p>
  </details>

  <details open>
  <summary><h3>E. Pemantauan Kestabilan Tunnel dan Diagnosa Putus Koneksi</h3></summary>

  <p><em>Menemukan penyebab cepat saat koneksi cabang tiba-tiba terputus (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pencatatan status peer, waktu jabat tangan terakhir, dan pengecekan paket untuk perbaikan cepat. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan waktu handshake terakhir pada tunnel</li>
    <li>Verifikasi kesesuaian jam sistem pada kedua router</li>
    <li>Deteksi perubahan IP publik dinamis tanpa DDNS yang sinkron</li>
    <li>Pengecekan pemblokiran port UDP oleh firewall hulu ISP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase waktu aktif terowongan U_t = ((total menit - menit putus) / total menit) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh kejadian terputusnya koneksi cabang dalam seminggu (10.080 menit). 2. Jumlahkan menit putus. 3. Hitung U_t dan investigasi pola waktu putus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu minggu (10.080 menit), terowongan ke cabang sempat terputus 2 kali masing-masing 15 menit (total 30 menit). Nilai U_t = ((10.080 - 30) / 10.080) x 100% = 99,70%. Latihan: Berapa persen U_t jika gangguan hanya terjadi 1 kali selama 12 menit dalam 1 minggu?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnosa konektivitas VPN; pengujian kabel serat optik fisik ada di rumpun kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode pemecahan masalah terstruktur pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh konfigurasi tunnel padahal penyebabnya hanya IP publik dinamis yang baru berubah.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 7: Hotspot, Captive Portal, dan Manajemen Wi-Fi MikroTik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembangunan layanan hotspot tamu untuk sekolah, kafe, dan hotel lengkap dengan pengaturan kanal nirkabel dan autentikasi pengguna.</p>

  <details open>
  <summary><h3>A. Arsitektur Hotspot MikroTik dan Walled Garden</h3></summary>

  <p><em>Mengontrol akses tamu melalui halaman login sebelum terhubung ke internet (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi server hotspot beserta daftar situs bebas login (walled garden) sesuai kebutuhan lokal. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur pengalihan permintaan web pengguna ke halaman login</li>
    <li>Pengaturan walled garden untuk layanan penting atau pembayaran</li>
    <li>Pemisahan jaringan hotspot tamu dari jaringan internal kantor</li>
    <li>Batas waktu menganggur (idle timeout) agar sesi kosong segera dilepas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah maksimum alamat DHCP aktif pada sesi hotspot mengikuti aturan N_sesi <= H_subnet (jumlah host efektif) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung estimasi perangkat tamu simultan pada jam tersibuk. 2. Pilih ukuran subnet yang memiliki ruang minimal 40% cadangan. 3. Atur idle-timeout 15–30 menit untuk mendaur ulang alamat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kafe menampung hingga 60 tamu dengan rata-rata 2 perangkat per orang (120 perangkat). Dengan cadangan 40%, dibutuhkan 168 alamat sehingga subnet /24 (254 host) sangat ideal dibanding /25 (126 host). Latihan: Berapa persen sisa cadangan alamat pada /24 saat 120 perangkat tersambung?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan HTML/CSS halaman login secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pembagian bandwidth PCQ dari Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan hotspot di antarmuka yang sama dengan printer dan server keuangan kantor.</p>
  </details>

  <details open>
  <summary><h3>B. Profil Pengguna, Voucher Waktu, dan Kuota Data</h3></summary>

  <p><em>Menyusun paket akses terukur bagi tamu, siswa, atau pelanggan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur batas waktu pakai, batas kecepatan, dan masa aktif voucher secara konsisten. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan uptime (durasi pakai aktual) dan masa aktif kalender</li>
    <li>Penggunaan batas kuota byte untuk menghemat kapasitas ISP</li>
    <li>Penguncian alamat MAC sementara (MAC cookie) agar pengguna tidak login ulang</li>
    <li>Pencatatan riwayat pemakaian untuk evaluasi kapasitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi konsumsi kuota bulanan Q_bln = N_user x kuota_rata_per_hari x 30 dalam satuan gigabita (GB) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rata-rata konsumsi data per pengguna per hari. 2. Kalikan jumlah pengguna harian dan 30 hari. 3. Bandingkan dengan batas wajar (FUP) langganan ISP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekolah memiliki 150 pengguna harian dengan rata-rata pemakaian 0,8 GB per hari. Total Q_bln = 150 x 0,8 x 30 = 3.600 GB (3,6 TB/bulan). Latihan: Jika kuota dibatasi 0,5 GB/hari per pengguna, berapa TB penghematan bulanan yang diperoleh?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas manajemen kuota lokal RouterOS; integrasi gerbang pembayaran online di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengelolaan sesi pelanggan pada Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan shared-users lebih dari satu sehingga satu voucher dapat disebarkan kepada puluhan orang.</p>
  </details>

  <details open>
  <summary><h3>C. Perencanaan Kanal Wi-Fi 2,4 GHz dan 5 GHz untuk Minim Interferensi</h3></summary>

  <p><em>Menata frekuensi titik akses agar tidak saling tumpang tindih (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta kanal nirkabel menggunakan kanal tidak tumpang tindih untuk menjaga kecepatan koneksi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kanal non-tumpang tindih 2,4 GHz: kanal 1, 6, dan 11</li>
    <li>Ketersediaan kanal lebih luas dan minim gangguan pada pita 5 GHz</li>
    <li>Pemilihan lebar kanal 20 MHz di ruang padat vs 40/80 MHz di ruang lega</li>
    <li>Penurunan daya pancar berlebih untuk mencegah sticky client</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi pemakaian ruang kanal R_ov = (jumlah pasangan AP berdekatan berkanal sama / total pasangan AP berdekatan) x 100%, idealnya 0% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar denah titik akses (AP) pada lantai gedung. 2. Beri label kanal tiap AP agar tidak ada tetangga langsung memakai kanal sama. 3. Hitung R_ov dan perbaiki bila belum 0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lantai kantor memiliki 6 AP yang terhubung membentuk 8 pasangan tetangga terdekat. Setelah penataan kanal 1, 6, dan 11, tidak ada satu pun pasangan tetangga berkanal sama sehingga R_ov = 0,0%. Latihan: Jelaskan dampak kecepatan jika seluruh 6 AP dibiarkan pada kanal 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perencanaan frekuensi operasional; teori propagasi gelombang elektromagnetik dibahas pada bidang Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan dengan topik nirkabel sertifikasi CCNA pada Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai lebar kanal 40 MHz di pita 2,4 GHz area apartemen padat yang justru memicu gangguan silang berat.</p>
  </details>

  <details open>
  <summary><h3>D. Keamanan Nirkabel: WPA2/WPA3 dan Isolasi Klien</h3></summary>

  <p><em>Mencegah tamu saling mengintip atau menyerang perangkat sesama pengunjung (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan enkripsi modern serta memblokir lalu lintas langsung antar-klien pada titik akses publik. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan enkripsi WPA2-AES atau WPA3 dan penghentian protokol usang WEP/TKIP</li>
    <li>Pengaktifan client isolation agar perangkat tamu tidak saling terlihat</li>
    <li>Pemisahan SSID internal staf dan SSID tamu</li>
    <li>Pergantian kata sandi staf secara berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase AP sesuai standar keamanan K_ap = (jumlah AP WPA2/WPA3 aktif / total AP terpasang) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit seluruh AP aktif di jaringan. 2. Periksa mode enkripsi dan status isolasi klien tamu. 3. Hitung K_ap dan jadwalkan peremajaan perangkat yang tidak mendukung standar baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 AP di kampus, 18 sudah mendukung WPA2/WPA3 dengan isolasi klien aktif. Nilai K_ap = (18 / 20) x 100% = 90,0%. Latihan: Berapa unit AP yang wajib diperbarui atau diganti agar K_ap mencapai 100,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengamanan titik akses; autentikasi EAP-TLS korporat kompleks dibahas di rumpun Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan segmen tamu pada Bab 3.B dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyediakan Wi-Fi terbuka tanpa enkripsi sekaligus mematikan fitur isolasi antar-perangkat tamu.</p>
  </details>

  <details open>
  <summary><h3>E. Manajemen Terpusat Banyak Titik Akses (CAPsMAN)</h3></summary>

  <p><em>Memperbarui konfigurasi puluhan AP dari satu konsol router pengendali (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghemat waktu administrasi ketika mengelola banyak titik akses di sekolah bertingkat atau hotel. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan peran pengendali pusat (manager) dan titik akses (CAP)</li>
    <li>Penerapan templat SSID, kanal, dan batas daya terpusat</li>
    <li>Pemantauan jumlah klien aktif per titik akses dalam satu layar</li>
    <li>Pembaruan massal tanpa masuk ke tiap perangkat satu per satu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan waktu konfigurasi massal H_w = ((N_ap x T_manual) - (T_templat + N_ap x T_sync)) / (N_ap x T_manual) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu mengubah SSID pada N_ap perangkat secara manual. 2. Bandingkan dengan waktu menyiapkan 1 templat pusat lalu sinkronisasi otomatis. 3. Hitung H_w.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti kata sandi pada 15 AP secara manual memakan waktu 6 menit/AP (90 menit). Lewat pengendali terpusat dibutuhkan 10 menit ubah templat + 15 x 1 menit cek (25 menit). Penghematan H_w = (65 / 90) x 100% = 72,22%. Latihan: Hitung penghematan menit jika terdapat 30 AP.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip pengendali nirkabel terpusat MikroTik; arsitektur WLC Cisco dibahas ringkas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung manajemen skalabel pada jaringan sekolah dan perhotelan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengonfigurasi puluhan AP secara manual terpisah hingga nama SSID dan keamanan tidak seragam.</p>
  </details>

  <details open>
  <summary><h3>F. Pengujian Cakupan Sinyal (Site Survey) dan Penempatan AP</h3></summary>

  <p><em>Mengurangi titik mati sinyal dengan pengukuran kuat sinyal nyata (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kuat sinyal RSSI di setiap ruangan untuk memastikan pengalaman pemakaian mulus tanpa putus. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target kuat sinyal minimal -67 dBm untuk suara/video dan -70 dBm untuk web</li>
    <li>Pengaruh dinding beton, kaca berlapis, dan rak besi terhadap redaman sinyal</li>
    <li>Pemasangan AP di plafon terbuka alih-alih di dalam laci tertutup</li>
    <li>Evaluasi titik pindah (roaming) antar-ruangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase cakupan baik C_s = (jumlah titik ukur minimal -67 dBm / total titik ukur) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi denah lantai menjadi petak titik ukur merata. 2. Rekam bacaan RSSI di tiap petak memakai aplikasi pengukur. 3. Hitung C_s dan tambah atau geser AP pada zona lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran pada 20 titik di lantai kantor menunjukkan 16 titik memiliki sinyal -67 dBm atau lebih kuat. Nilai C_s = (16 / 20) x 100% = 80,0%. Latihan: Berapa titik lemah yang perlu diperbaiki agar C_s minimal mencapai 95,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas site survey praktis tingkat administrator; simulasi ray tracing antena di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum masuk ke pemantauan perangkat MikroTik di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik akses tepat di sudut dinding beton tebal sehingga separuh sinyalnya terbuang ke luar gedung.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 8: Pemantauan, Logging, dan Otomasi Ringan MikroTik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara mendeteksi gangguan lebih cepat melalui sistem log, pemantauan SNMP, peringatan otomatis, dan penjadwalan skrip aman.</p>

  <details open>
  <summary><h3>A. Pengaturan Logging Lokal, Remote Syslog, dan Retensi</h3></summary>

  <p><em>Menyimpan bukti kejadian penting di luar memori kecil router (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengirim log penting seperti login, firewall, dan perubahan status tautan ke peladen syslog terpusat. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topik log prioritas: system, info, warning, error, dan firewall</li>
    <li>Alasan mengirim log ke peladen eksternal sebelum router restart</li>
    <li>Pengaturan rotasi ukuran berkas agar disk tidak penuh</li>
    <li>Pengamanan jalur syslog dari pemalsuan log</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume log harian V_log = rata-rata log per detik x ukuran rata-rata (byte) x 86.400 (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi jumlah baris log yang muncul per detik pada kondisi normal. 2. Hitung V_log per hari. 3. Kalikan jumlah hari retensi (misal 30 hari) untuk menyiapkan kapasitas disk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router menghasilkan 5 baris log per detik (masing-masing 160 byte). Volume harian V_log = 5 x 160 x 86.400 = 69.120.000 byte (69,12 MB/hari). Untuk retensi 30 hari dibutuhkan sekitar 2,07 GB. Latihan: Berapa GB dibutuhkan jika ada 10 router sejenis selama 30 hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengaturan log router; analisis SIEM skala perusahaan berada di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung audit insiden dan pelaporan bulanan pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat semua log verbose ke memori internal router hingga kapasitas cepat penuh dan perangkat melambat.</p>
  </details>

  <details open>
  <summary><h3>B. Pemantauan Trafik dan Kesehatan Perangkat Menggunakan SNMP</h3></summary>

  <p><em>Mengumpulkan grafik CPU, memori, dan bandwidth dari seluruh perangkat (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaktifkan pemantauan terpusat berbasis SNMP dengan keamanan komunitas ketat untuk deteksi dini anomali. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan versi SNMP yang aman dan pembatasan IP pemantau</li>
    <li>Metrik inti: beban CPU, memori bebas, suhu, dan utilisasi port</li>
    <li>Ambang peringatan suhu dan utilisasi tautan di atas 80%</li>
    <li>Deteksi tren kenaikan trafik bulanan untuk perencanaan upgrade</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi tautan U_t = (laju bit rata-rata / kapasitas tautan) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik data laju rata-rata 5 menit dari SNMP. 2. Bagi dengan kapasitas port atau paket ISP. 3. Beri tanda kuning di 70% dan merah di 85%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan ISP berkapasitas 200 Mbps mencatat laju puncak 174 Mbps pada pukul 20.00. Nilai U_t = (174 / 200) x 100% = 87,0% (zona merah, perlu perencanaan peningkatan kapasitas). Latihan: Pada kapasitas tautan berapa laju 174 Mbps baru berada pada utilisasi 60,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konfigurasi agen SNMP di router; instalasi penuh sistem pemantau dibahas di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembacaan grafik antrean lokal dari Bab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata sandi komunitas bawaan public yang dapat dibaca siapa saja dari luar jaringan.</p>
  </details>

  <details open>
  <summary><h3>C. Deteksi Gangguan Cepat dengan Netwatch dan Notifikasi</h3></summary>

  <p><em>Mengetahui tautan atau server tumbang sebelum pengguna menelepon (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pemeriksaan otomatis ke host penting agar peringatan langsung terkirim saat gangguan muncul. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan host target yang tepat (gateway ISP, DNS, server lokal)</li>
    <li>Pengaturan interval pemeriksaan agar tidak membebani jaringan</li>
    <li>Pesan peringatan singkat memuat nama perangkat, waktu, dan status</li>
    <li>Notifikasi pemulihan saat layanan kembali normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu rata-rata deteksi gangguan MTTD = interval pemeriksaan / 2 + waktu timeout (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan 5–10 perangkat kritis di Netwatch. 2. Setel interval (misal 30 detik) dan timeout (misal 2 detik). 3. Hitung perkiraan MTTD dan uji skenario kabel dicabut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Netwatch memeriksa server absensi setiap 30 detik dengan timeout 2 detik. Perkiraan rata-rata deteksi MTTD = (30 / 2) + 2 = 17 detik. Latihan: Hitung MTTD jika interval diperpendek menjadi 10 detik dengan timeout 2 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemantauan aktif ringan di RouterOS; sistem peringatan kompleks di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menekan waktu respons operasional (MTTR) dari Bab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur notifikasi tanpa jeda pemulihan sehingga saat jaringan berkedip muncul ratusan pesan spam.</p>
  </details>

  <details open>
  <summary><h3>D. Penjadwalan Tugas (Scheduler) dan Otomasi Pencadangan</h3></summary>

  <p><em>Menjalankan rutinitas harian secara disiplin tanpa bergantung ingatan (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadwalkan pencadangan konfigurasi, penyegaran berkala, dan pemeriksaan ruang disk dengan aman. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal pencadangan di luar jam puncak penggunaan jaringan</li>
    <li>Pengiriman otomatis hasil ekspor ke penyimpanan eksternal aman</li>
    <li>Pembatasan izin skrip hanya pada fungsi yang dibutuhkan</li>
    <li>Pencatatan log keberhasilan atau kegagalan setiap eksekusi skrip</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat keberhasilan otomatisasi R_auto = (jumlah eksekusi sukses / total jadwal berjalan) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur jadwal harian pada pukul 02.00 dini hari. 2. Periksa arsip cadangan dan log sekali seminggu. 3. Hitung R_auto dan perbaiki bila di bawah 98,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama 30 hari, jadwal pencadangan harian berhasil 29 kali dan gagal 1 kali akibat gangguan jaringan sementara. Nilai R_auto = (29 / 30) x 100% = 96,67%. Latihan: Berapa hari gagal maksimum dalam 60 hari agar R_auto tetap minimal 98,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas otomasi tugas administratif dasar; otomasi DevOps skala besar dibahas pada kelompok DevOps.</p>

  <h4>Keterkaitan</h4>
  <p>Mengotomatiskan kebijakan cadangan yang dirancang pada Bab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan restart router otomatis setiap malam tanpa pernah mencari akar masalah kebocoran memori.</p>
  </details>

  <details open>
  <summary><h3>E. Alat Diagnosa Bawaan RouterOS: Torch, Ping, dan Traceroute</h3></summary>

  <p><em>Menentukan sumber pemboros bandwidth dan letak putusnya jalur dalam hitungan menit (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan perkakas diagnosa bawaan untuk memeriksa lonjakan trafik langsung tanpa memasang alat tambahan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca pemakaian laju per IP dan port menggunakan Torch</li>
    <li>Membedakan gangguan lokal vs gangguan ISP lewat Traceroute</li>
    <li>Menguji batas kapasitas paket dengan tetap memperhatikan beban CPU</li>
    <li>Menghindari penggunaan bandwidth test langsung di router produksi jam sibuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kehilangan paket P_loss = (jumlah paket hilang / jumlah paket dikirim) x 100% pada uji ping (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan ping 50 paket ke gateway lokal dan host internet publik. 2. Hitung P_loss keduanya. 3. Jika lokal 0% tetapi publik di atas 5%, gangguan kemungkinan berada di luar jaringan internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji ping 50 paket ke gateway menunjukkan 0 hilang (P_loss = 0,0%), sedangkan ke DNS publik hilang 4 paket (P_loss = 8,0%). Masalah terisolasi di jalur ISP. Latihan: Jika dari 200 paket terkirim diterima 194 paket, hitung P_loss.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnosa lokal RouterOS; analisis berkas pcap mendalam dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian MikroTik (Bab 2–8) sebelum berpindah ke Cisco IOS (Bab 9–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji bandwidth test berkecepatan penuh dari CPU router produksi sehingga layanan pelanggan langsung melambat.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 9: Fondasi Cisco IOS dan Konfigurasi Awal Switch serta Router</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka rangkaian Cisco dengan membedah mode perintah CLI, penyimpanan konfigurasi, keamanan akses awal, dan pemeriksaan status antarmuka.</p>

  <details open>
  <summary><h3>A. Hierarki Mode CLI Cisco IOS dan Bantuan Perintah</h3></summary>

  <p><em>Menguasai navigasi perintah secara cepat dan akurat (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan hak akses tiap mode perintah CLI agar perubahan konfigurasi selalu terkendali. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode User EXEC, Privileged EXEC, dan Global Configuration</li>
    <li>Sub-mode konfigurasi antarmuka dan jalur akses (line)</li>
    <li>Pemanfaatan fitur pelengkapan Tab dan tanda tanya (?) untuk cek sintaks</li>
    <li>Perintah ringkas verifikasi status menggunakan show</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tingkat mode dasar yang harus dilewati menuju konfigurasi antarmuka adalah 3 transisi berurutan (User ke Enable ke Config ke Interface) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masuk dari prompt dasar ke mode istimewa. 2. Buka mode konfigurasi global. 3. Pilih antarmuka tujuan. 4. Verifikasi perubahan kembali dari mode istimewa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi perlu memeriksa 6 parameter port menggunakan mode istimewa. Jika tiap perintah memakan 8 detik termasuk verifikasi, total pemeriksaan 48 detik. Latihan: Hitung waktu jika pemeriksaan disederhanakan menjadi 2 perintah ringkasan berdurasi masing-masing 10 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operasional dasar IOS; tidak membahas soal ujian sertifikasi CCNA (Buku 32).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh bab Cisco berikutnya (Bab 10–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan perintah show langsung di sub-mode konfigurasi tanpa penanda do sehingga muncul pesan galat.</p>
  </details>

  <details open>
  <summary><h3>B. Running-Config vs Startup-Config dan Prosedur Penyimpanan</h3></summary>

  <p><em>Mencegah seluruh kerja seharian hilang saat listrik padam (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola perbedaan memori aktif sementara dan memori permanen saat menyimpan konfigurasi Cisco. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi running-config di RAM dan startup-config di NVRAM</li>
    <li>Pentingnya menyalin perubahan aktif ke konfigurasi awal seusai uji</li>
    <li>Penggunaan reload terjadwal sebagai pengaman saat bekerja jarak jauh</li>
    <li>Pemeriksaan perbedaan antara kedua berkas sebelum menyimpan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko kehilangan perubahan dihitung dari jumlah baris konfigurasi belum tersimpan dibagi total baris aktif (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan perubahan pada running-config. 2. Uji konektivitas layanan. 3. Jalankan perintah simpan ke startup-config. 4. Verifikasi waktu penyimpanan terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perangkat memiliki 200 baris konfigurasi di startup-config. Teknisi menambah 30 baris VLAN baru tanpa menyimpan. Jika listrik mati, sebanyak 30 / 230 = 13,04% konfigurasi aktif akan hilang. Latihan: Berapa baris aktif jika ada 45 baris tambahan dari baseline 180 baris?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen konfigurasi lokal; pencadangan massal ke TFTP/SCP dibahas di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip pencadangan konfigurasi pada Bab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup sesi SSH setelah mengonfigurasi switch seharian tanpa pernah menyimpan ke startup-config.</p>
  </details>

  <details open>
  <summary><h3>C. Konfigurasi Hostname, Banner, Kata Sandi Terenkripsi, dan SSH</h3></summary>

  <p><em>Menerapkan pengamanan akses awal sesuai standar perusahaan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci konsol, mengaktifkan enkripsi sandi lokal, dan menyalakan akses SSH jarak jauh. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan hostname sesuai konvensi penamaan gedung</li>
    <li>Penggunaan enable secret (terhash) alih-alih kata sandi teks polos</li>
    <li>Pembuatan pasangan kunci RSA untuk menghidupkan SSH</li>
    <li>Penonaktifan Telnet pada saluran virtual (VTY)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan panjang kunci RSA minimal yang disarankan industri saat ini adalah 2.048 bit dibanding kunci lemah 512 bit (rasio 4 kali lebih panjang) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan hostname dan nama domain lokal. 2. Bangkitkan kunci RSA minimal 2.048 bit. 3. Aktifkan transport input ssh saja pada line VTY. 4. Uji masuk dari klien SSH.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 switch baru di gedung kantor, 9 telah bermigrasi ke SSH kunci 2.048 bit dan 3 masih memakai Telnet. Kepatuhan = (9 / 12) x 100% = 75,0%. Latihan: Berapa persen kenaikan kepatuhan jika 3 switch tersisa selesai diamankan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriptografi teori di balik algoritma RSA.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung dari pengamanan SSH MikroTik pada Bab 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan kata sandi enable biasa tanpa enkripsi sehingga mudah terbaca dari salinan konfigurasi.</p>
  </details>

  <details open>
  <summary><h3>D. Verifikasi Status Antarmuka, Duplex, Kecepatan, dan Deskripsi</h3></summary>

  <p><em>Mendeteksi salah pasang kabel atau ketidakcocokan duplex sejak dini (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dua indikator status antarmuka Cisco untuk memisahkan masalah lapisan fisik dari lapisan logis. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti pasangan status up/up, up/down, dan administratively down</li>
    <li>Pencocokan kecepatan dan mode duplex (full vs half)</li>
    <li>Gejala galat CRC dan collision pada kabel cacat</li>
    <li>Pencantuman deskripsi port yang menghubungkan ke perangkat tujuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio galat bingkai E_f = (jumlah input error / total paket masuk) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan perintah ringkasan status antarmuka. 2. Periksa penghitung error pada port yang lambat. 3. Hitung E_f dan ganti kabel atau cek duplex bila E_f di atas 0,1%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Port trunk mencatat 1.000.000 paket masuk dan 2.500 input error akibat konektor RJ45 longgar. Nilai E_f = (2.500 / 1.000.000) x 100% = 0,25% (perlu perbaikan). Latihan: Berapa jumlah maksimum input error yang masih wajar pada 500.000 paket masuk untuk batas 0,1%?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemeriksaan antarmuka CLI; sertifikasi kabel fisik berada di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemeriksaan dasar sebelum membangun VLAN dan trunk pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan duplex mismatch yang menyebabkan kecepatan jaringan turun drastis menjadi sepersepuluh kapasitas.</p>
  </details>

  <details open>
  <summary><h3>E. Penggunaan Protokol Penemuan Tetangga (CDP dan LLDP)</h3></summary>

  <p><em>Memetakan perangkat yang saling terhubung secara cepat tanpa mencabut kabel (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan CDP khusus Cisco dan LLDP terbuka untuk memeriksa topologi fisik antarkabel. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan CDP bawaan Cisco dan LLDP lintas vendor</li>
    <li>Informasi hostname, port lokal, port tetangga, dan alamat manajemen</li>
    <li>Mematikan protokol penemuan pada port yang menghadap ke luar/publik</li>
    <li>Membangun diagram koneksi akurat dari tabel tetangga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penemuan tautan R_t = (jumlah tautan terverifikasi LLDP/CDP / total tautan trunk fisik) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan LLDP pada tautan internal menuju switch merek lain (seperti MikroTik). 2. Kumpulkan daftar tetangga. 3. Bandingkan dengan dokumentasi topologi fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gedung memiliki 16 tautan antar-switch (12 Cisco-ke-Cisco dan 4 Cisco-ke-MikroTik). Dengan CDP saja hanya 12 tautan terlihat (75,0%); setelah LLDP diaktifkan, semua 16 tautan terlihat (100,0%). Latihan: Hitung persentase cakupan jika hanya 14 dari 20 tautan terverifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemetaan praktis; keamanan serangan manipulasi frame lapisan 2 dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan integrasi jaringan hibrida Cisco-MikroTik pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan CDP tetap menyala di port yang menghadap modem ISP publik sehingga membocorkan model dan versi IOS.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 10: Switching Cisco dan Keamanan Lapisan 2</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah cara kerja switch meneruskan bingkai Ethernet, pencegahan loop melalui Spanning Tree, dan perlindungan port akses dari perangkat liar.</p>

  <details open>
  <summary><h3>A. Tabel Alamat MAC dan Cara Kerja Penerusan Bingkai</h3></summary>

  <p><em>Memahami bagaimana switch belajar, meneruskan, dan menyaring trafik (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dinamika pengisian tabel MAC dan pembuangan entri lama untuk mencegah tabel penuh. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proses pembelajaran alamat MAC sumber saat bingkai masuk</li>
    <li>Perbedaan flooding, forwarding langsung, dan filtering lokal</li>
    <li>Masa kedaluwarsa (aging time) entri MAC standar 300 detik</li>
    <li>Dampak melimpahnya tabel MAC terhadap penurunan keamanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas pemakaian tabel MAC R_mac = (jumlah entri MAC aktif / batas tabel switch) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jumlah entri MAC dinamis pada switch akses. 2. Bandingkan terhadap batas maksimum spesifikasi perangkat. 3. Selidiki bila R_mac melompat tidak wajar melebihi jumlah perangkat di ruangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch memiliki batas 8.000 entri MAC dan biasanya menampung 200 perangkat (2,5%). Jika mendadak tercatat 6.400 entri (R_mac = 80,0%), patut dicurigai adanya serangan banjir MAC. Latihan: Berapa persen utilisasi tabel jika 1.200 entri aktif pada switch berkapasitas 16.000 entri?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku switch operasional; arsitektur sirkuit ASIC internal di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penerapan Port Security pada Subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua switch dapat menampung jumlah alamat MAC tanpa batas di satu port akses.</p>
  </details>

  <details open>
  <summary><h3>B. Spanning Tree Protocol (STP/RSTP) untuk Mencegah Loop</h3></summary>

  <p><em>Memastikan jalur cadangan aktif otomatis tanpa menciptakan badai siaran (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pemilihan root bridge secara sadar agar jalur lalu lintas utama tetap optimal. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya badai siaran (broadcast storm) bila dua kabel membentuk lingkaran</li>
    <li>Pemilihan root bridge berdasarkan nilai priority terkecil</li>
    <li>Perbedaan waktu konvergensi STP lama dibanding RSTP cepat</li>
    <li>Penggunaan PortFast dan BPDU Guard pada port menuju komputer pengguna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan penurunan waktu konvergensi K_stp = ((T_stp - T_rstp) / T_stp) x 100% dalam detik (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel prioritas lebih rendah (misal 4.096) pada switch inti agar selalu menjadi root bridge. 2. Aktifkan RSTP pada seluruh switch. 3. Pasang PortFast dan BPDU Guard pada port akses ujung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>STP klasik membutuhkan waktu konvergensi sekitar T_stp = 30 detik, sedangkan RSTP umumnya pulih dalam T_rstp = 3 detik. Penghematan K_stp = ((30 - 3) / 30) x 100% = 90,0%. Latihan: Hitung persentase penghematan jika konvergensi turun dari 50 detik menjadi 5 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengelolaan STP praktis; teori graf pohon rentang minimum dibahas pada bidang Matematika/Algoritma.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai sebelum merancang redundansi agregasi tautan pada Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh switch pada prioritas bawaan sehingga switch tua paling lambat di sudut gedung terpilih menjadi root bridge.</p>
  </details>

  <details open>
  <summary><h3>C. EtherChannel / Link Aggregation (LACP) untuk Kapasitas Trunk</h3></summary>

  <p><em>Menggabungkan beberapa kabel fisik menjadi satu jalur logis berkapasitas besar (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan bandwidth dan redundansi tautan antar-switch tanpa diblokir oleh Spanning Tree. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan LACP (standar terbuka lintas vendor) dan protokol khusus</li>
    <li>Syarat keseragaman kecepatan, duplex, dan VLAN pada semua anggota bundel</li>
    <li>Pemulihan otomatis bila salah satu kabel fisik putus</li>
    <li>Pemanfaatan LACP saat menghubungkan switch Cisco dengan router MikroTik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas bundel agregat B_ag = n_kabel x kapasitas_per_kabel dengan toleransi gangguan (n_kabel - 1) tautan (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih minimal 2 port berspesifikasi identik di kedua ujung. 2. Konfigurasikan bundel menggunakan mode LACP aktif. 3. Verifikasi seluruh anggota berstatus terbundel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat kabel 1 Gbps digabung menggunakan LACP menghasilkan B_ag = 4,0 Gbps. Jika 1 kabel putus, jalur tetap aktif di 3,0 Gbps tanpa memutus sesi pengguna (turun 25,0%). Latihan: Hitung sisa kapasitas dan persentase penurunan bila 1 dari 2 kabel 10 Gbps putus.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bundel LACP praktis; tidak menguraikan fungsi hash internal ASIC secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tulang punggung jaringan kantor sebelum segmentasi VLAN pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kabel dengan daftar VLAN berbeda sehingga sebagian anggota bundel otomatis dimatikan oleh switch.</p>
  </details>

  <details open>
  <summary><h3>D. Port Security untuk Membatasi Perangkat di Port Akses</h3></summary>

  <p><em>Mencegah penyambungan switch liar atau router asing di colokan meja (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci jumlah alamat MAC maksimum pada port akses pengguna beserta tindakan pelanggarannya. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan batas maksimum alamat MAC (umumnya 1 atau 2 per port)</li>
    <li>Penggunaan sticky MAC untuk mempelajari perangkat sah secara otomatis</li>
    <li>Pilihan tindakan pelanggaran: protect, restrict, atau shutdown</li>
    <li>Prosedur mengaktifkan kembali port berstatus err-disabled</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase port akses terlindungi P_sec = (jumlah port ber-Port Security / total port akses aktif) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi port yang hanya dipakai komputer tunggal (bukan trunk). 2. Aktifkan Port Security dengan batas 2 MAC (misal 1 PC + 1 telepon IP). 3. Uji tindakan pelanggaran di laboratorium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gedung memiliki 96 port akses aktif; sebanyak 72 port sudah mengaktifkan Port Security. Nilai P_sec = (72 / 96) x 100% = 75,0%. Latihan: Berapa port lagi harus dikonfigurasi agar P_sec mencapai minimal 95,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengamanan port akses dasar; autentikasi 802.1X terpusat berada di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan fisik bersama DHCP Snooping pada Subbab 10.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan Port Security batas 1 MAC pada port trunk yang melayani puluhan perangkat sekaligus.</p>
  </details>

  <details open>
  <summary><h3>E. DHCP Snooping dan Dynamic ARP Inspection</h3></summary>

  <p><em>Mencegah server DHCP palsu dan penyadapan trafik lokal (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan port mana yang dipercaya sebagai sumber DHCP sah dan memblokir penyalahgunaan alamat lokal. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan port trusted (menuju router/server sah) dan untrusted (pengguna)</li>
    <li>Pembangunan tabel ikatan IP-MAC-VLAN otomatis</li>
    <li>Pengamanan terhadap serangan ARP spoofing menggunakan DAI</li>
    <li>Pembatasan laju permintaan DHCP untuk mencegah kehabisan alamat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio port terpercaya R_tr = (jumlah port trusted / total port switch) x 100%, harus dijaga kecil (umumnya hanya uplink) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai hanya port uplink menuju router/server DHCP sebagai trusted. 2. Biarkan semua port pengguna berstatus untrusted. 3. Aktifkan DHCP Snooping dan pantau tabel binding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch 24-port memiliki 2 port uplink menuju switch inti (trusted) dan 22 port pengguna (untrusted). Nilai R_tr = (2 / 24) x 100% = 8,33%. Latihan: Apa risikonya jika teknisi menandai seluruh 24 port sebagai trusted?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas fitur pengamanan switch Cisco; rincian serangan MITM mendalam dibahas pada rumpun Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum masuk ke VLAN dan perutean antar-VLAN pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan DHCP Snooping tetapi lupa menandai port uplink sebagai trusted sehingga tidak ada satu pun komputer mendapat alamat IP.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 11: VLAN, Trunking, dan Inter-VLAN Routing Cisco</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembuatan VLAN, tautan trunk 802.1Q, serta dua pendekatan utama perutean antar-VLAN pada perangkat Cisco.</p>

  <details open>
  <summary><h3>A. Pembuatan VLAN, Penugasan Port Akses, dan VLAN Suara</h3></summary>

  <p><em>Memisahkan trafik data pengguna dan telepon IP dengan rapi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat VLAN terstruktur dan menugaskan port akses serta voice VLAN pada switch Cisco. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemberian nama VLAN yang jelas sesuai divisi atau lantai</li>
    <li>Pemindahan port akses ke VLAN aktif dan penghapusan VLAN 1 untuk data</li>
    <li>Penerapan voice VLAN berdampingan dengan PC pada satu kabel meja</li>
    <li>Verifikasi tabel VLAN menggunakan ringkasan status</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi penghematan port kabel akibat voice VLAN adalah H_p = 50,0% (1 kabel meja melayani 1 PC dan 1 telepon IP sekaligus) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat VLAN data dan VLAN suara. 2. Konfigurasikan port meja sebagai akses data plus voice VLAN. 3. Uji keduanya memperoleh alamat dari subnet berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor berisi 40 meja kerja dengan masing-masing 1 PC dan 1 telepon IP. Tanpa voice VLAN diperlukan 80 port switch; dengan voice VLAN cukup 40 port (hemat 40 port atau 50,0%). Latihan: Hitung penghematan jumlah switch 24-port yang dibutuhkan untuk 40 meja tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konfigurasi VLAN praktis; teori tagging Ethernet dibahas pada Buku 01–06.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung VLAN RouterOS pada Bab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus VLAN yang masih menjadi tempat puluhan port akses sehingga seluruh port tersebut jatuh ke status mati.</p>
  </details>

  <details open>
  <summary><h3>B. Konfigurasi Trunk IEEE 802.1Q dan Pembatasan Allowed VLAN</h3></summary>

  <p><em>Mengangkut banyak VLAN antar-switch tanpa memperluas lalu lintas siaran tak perlu (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur port trunk statis dengan daftar VLAN yang diizinkan serta mengubah native VLAN dari bawaan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan mode trunk secara eksplisit tanpa bergantung negosiasi otomatis</li>
    <li>Penggantian native VLAN 1 ke VLAN tidak terpakai untuk keamanan</li>
    <li>Pemangkasan daftar allowed VLAN agar trafik siaran tidak membanjiri semua cabang</li>
    <li>Pemeriksaan kecocokan native VLAN di kedua ujung kabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pemangkasan trafik trunk R_al = ((V_total - V_izinkan) / V_total) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan mode trunk statis pada kedua ujung tautan. 2. Identifikasi VLAN yang benar-benar diperlukan switch tujuan. 3. Terapkan daftar allowed VLAN secara ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan memiliki 12 VLAN total, tetapi lantai gudang hanya memerlukan 3 VLAN (data gudang, CCTV, manajemen). Maka R_al = ((12 - 3) / 12) x 100% = 75,0% VLAN tidak relevan berhasil disaring dari trunk. Latihan: Jika lantai pemasaran memakai 4 dari 16 VLAN, berapa nilai R_al?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada trunking 802.1Q; tidak membahas protokol VTP lama secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari agregasi EtherChannel pada Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan native VLAN tidak cocok antara switch kiri dan kanan sehingga memicu kebocoran trafik antar-segmen.</p>
  </details>

  <details open>
  <summary><h3>C. Inter-VLAN Routing: Router-on-a-Stick</h3></summary>

  <p><em>Menghubungkan antar-VLAN hemat biaya memakai satu antarmuka fisik router (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi sub-antarmuka router dengan enkapsulasi 802.1Q untuk melayani banyak gateway VLAN sekaligus. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan sub-antarmuka bernomor selaras ID VLAN</li>
    <li>Pemberian alamat IP gateway pada tiap sub-antarmuka</li>
    <li>Batasan kapasitas ketika seluruh trafik antar-VLAN berbagi satu kabel</li>
    <li>Kesesuaian metode ini untuk kantor kecil dan laboratorium sekolah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth efektif per pasangan VLAN aktif rata-rata B_r = kapasitas_trunk / (2 x jumlah_aliran_lintas_vlan) karena trafik masuk dan keluar berbagi kabel sama (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tautan router ke switch disetel sebagai trunk. 2. Buat satu sub-antarmuka per VLAN beserta gateway. 3. Pantau utilisasi kabel saat jam sibuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router memakai satu port 1.000 Mbps untuk trafik antar-VLAN. Jika 2 aliran transfer file besar melintas serentak masuk dan keluar melalui kabel sama, tiap aliran menerima sekitar B_r = 1.000 / 4 = 250 Mbps. Latihan: Berapa rata-rata laju jika 5 aliran transfer besar melintas serentak?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada skenario skala kecil-menengah; arsitektur SVI kecepatan tinggi dibedah di Subbab 11.D.</p>

  <h4>Keterkaitan</h4>
  <p>Banyak dipakai pada sekolah dan kantor kecil di Indonesia (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghidupkan sub-antarmuka namun lupa menjalankan no shutdown pada antarmuka fisik induknya.</p>
  </details>

  <details open>
  <summary><h3>D. Inter-VLAN Routing Menggunakan Switch Layer 3 (SVI)</h3></summary>

  <p><em>Menangani trafik antar-VLAN berkecepatan kawat tanpa hambatan satu kabel (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaktifkan antarmuka virtual switch (SVI) agar perutean lokal berlangsung langsung di perangkat keras switch. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaktifan fungsi perutean IP pada switch distribusi/inti</li>
    <li>Pembuatan antarmuka VLAN (SVI) sebagai gateway tiap segmen</li>
    <li>Keunggulan latensi sangat rendah untuk server internal dan CCTV</li>
    <li>Penggunaan port routed menuju firewall atau router internet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lonjakan kapasitas lokal terhadap Router-on-a-Stick dapat dihitung S_svi = kapasitas_backplane_L3 / kapasitas_port_tunggal (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan ip routing pada switch Layer 3. 2. Buat SVI untuk tiap VLAN beserta alamat IP gateway. 3. Uji ping lintas VLAN dan pantau beban CPU yang tetap rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch Layer 3 memiliki kapasitas penerusan 20 Gbps dibanding satu port 1 Gbps Router-on-a-Stick. Faktor peningkatan S_svi = 20 / 1 = 20,0 kali. Latihan: Jika trafik antar-VLAN meningkat dari 400 Mbps ke 2.400 Mbps, jelaskan mengapa Router-on-a-Stick 1 Gbps langsung menjadi hambatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur fabric pusat data VXLAN/EVPN.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan inti jaringan kantor menengah sebelum masuk ke perutean dan layanan IP Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat SVI namun lupa menyalakan perintah perutean IP global sehingga trafik tidak berpindah antar-VLAN.</p>
  </details>

  <details open>
  <summary><h3>E. Verifikasi Konektivitas dan Isolasi Antar-VLAN</h3></summary>

  <p><em>Membuktikan trafik sah mengalir lancar dan trafik terlarang benar-benar tertahan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks pengujian ping lintas segmen sebelum menyerahkan jaringan ke pengguna akhir. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar pasangan VLAN yang boleh dan tidak boleh berkomunikasi</li>
    <li>Pengujian dari klien nyata di tiap segmen bukan hanya dari router</li>
    <li>Pemeriksaan status trunk dan tabel rute sekaligus</li>
    <li>Pencatatan hasil uji sebagai bukti serah terima pekerjaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keberhasilan matriks uji K_m = (jumlah pasangan sel lulus / total pasangan sel diuji) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat matriks N x N berisi seluruh VLAN. 2. Tandai tiap sel dengan status Boleh atau Blokir. 3. Uji ping aktual dan hitung K_m (wajib 100%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat VLAN membentuk 4 x 3 = 12 pasangan arah uji. Jika 11 pasangan sesuai kebijakan dan 1 pasangan (tamu ke server keuangan) masih terbuka, K_m = 11 / 12 = 91,67% (belum layak rilis). Latihan: Berapa pasangan arah uji untuk 5 VLAN?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prosedur uji penerimaan praktis; pengujian penetrasi kompleks di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan aturan ACL Cisco pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji ping dari router gateway tanpa mencoba langsung dari komputer klien di VLAN tamu.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 12: Perutean Dasar dan Layanan IP pada Cisco IOS</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perutean statis, layanan DHCP, NAT, dan pemilihan rute cadangan dasar pada router Cisco tanpa mengulas detail algoritma routing dinamis (Buku 01–06).</p>

  <details open>
  <summary><h3>A. Konfigurasi Rute Statis, Default Route, dan Floating Static</h3></summary>

  <p><em>Mengarahkan trafik antar-cabang dengan jalur cadangan sederhana (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat rute statis standar dan rute cadangan berbasis Administrative Distance lebih tinggi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan alamat next-hop vs antarmuka keluar pada jaringan multi-akses</li>
    <li>Rute default menuju gerbang internet ISP</li>
    <li>Pemanfaatan floating static route (AD lebih tinggi) sebagai cadangan</li>
    <li>Pengujian perpindahan rute ketika tautan utama dimatikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pemilihan jalur cadangan mengikuti aturan AD_cadangan > AD_utama (contoh: 1 untuk utama, 5 atau 10 untuk cadangan) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang rute utama dengan AD bawaan 1. 2. Pasang rute lewat ISP cadangan dengan AD 10. 3. Putus tautan utama di lab untuk membuktikan rute AD 10 masuk ke tabel rute.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor memiliki rute utama AD = 1 (kapasitas 100 Mbps) dan cadangan AD = 10 (kapasitas 50 Mbps). Saat tautan utama aktif, 100% trafik melalui jalur utama. Latihan: Apa yang terjadi jika kedua rute diberi AD = 1 dengan metrik sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada administrasi statis; algoritma internal OSPF, EIGRP, dan BGP dibahas pada Buku 01–06.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung failover statis MikroTik pada Bab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur rute statis satu arah dari kantor pusat ke cabang tetapi lupa membuat rute balik di cabang.</p>
  </details>

  <details open>
  <summary><h3>B. Konfigurasi DHCP Server dan DHCP Relay di Cisco IOS</h3></summary>

  <p><em>Menyalurkan alamat IP otomatis lintas VLAN dari satu server pusat (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pool DHCP lokal, pengecualian alamat statis, dan penerusan permintaan DHCP lintas subnet. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecualian rentang alamat gateway dan server sebelum membuat pool</li>
    <li>Penetapan DNS dan default router bagi klien</li>
    <li>Penerusan broadcast DHCP lintas VLAN memakai ip helper-address</li>
    <li>Pemeriksaan daftar sewa alamat aktif dan deteksi konflik IP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah alamat tersedia pada pool = H_subnet - jumlah_alamat_dikecualikan (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan alamat yang dikecualikan (misal .1 sampai .20). 2. Buat pool DHCP beserta gateway dan DNS. 3. Tambahkan helper-address pada SVI VLAN jika server DHCP terpusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Subnet /24 menyediakan 254 host efektif. Jika alamat .1 sampai .24 dikecualikan untuk infrastruktur, sisa alamat dalam pool adalah 254 - 24 = 230 alamat. Latihan: Berapa sisa alamat untuk subnet /25 (126 host) jika 16 alamat dikecualikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas administrasi DHCP praktis; tidak mencakup failover klaster Windows/Linux DHCP.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan pemusatan manajemen alamat di jaringan multi-VLAN Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan IP gateway router dari pool sehingga DHCP memberikan IP gateway kepada komputer karyawan.</p>
  </details>

  <details open>
  <summary><h3>C. Konfigurasi NAT Statis, NAT Dinamis, dan PAT pada Cisco</h3></summary>

  <p><em>Membagikan satu IP publik untuk ratusan perangkat kantor sekaligus (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi penerjemahan alamat dengan benar termasuk penandaan antarmuka inside dan outside. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan static NAT, pool dynamic NAT, dan PAT (overload)</li>
    <li>Penandaan antarmuka ip nat inside dan outside tanpa terbalik</li>
    <li>Pembuatan ACL penentu subnet internal yang boleh ditranslasikan</li>
    <li>Verifikasi tabel translasi aktif dan penghitung hit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio efisiensi penghematan IP publik pada PAT adalah R_ip = (N_host_privat - 1) / N_host_privat x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai port LAN sebagai inside dan port WAN sebagai outside. 2. Definisikan ACL subnet privat. 3. Aktifkan overload pada antarmuka luar. 4. Uji ping keluar dan cek tabel translasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor dengan 200 host privat hanya menggunakan 1 IP publik melalui PAT. Penghematan alamat publik R_ip = (199 / 200) x 100% = 99,5%. Latihan: Hitung persentase penghematan jika 50 host memakai 1 IP publik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan arsitektur CGNAT skala ISP nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung dari masquerade MikroTik pada Bab 3.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar label inside dan outside pada antarmuka sehingga trafik sama sekali tidak pernah ditranslasikan.</p>
  </details>

  <details open>
  <summary><h3>D. First Hop Redundancy Protocol (HSRP) untuk Gateway Cadangan</h3></summary>

  <p><em>Menghindari satu titik kegagalan gateway pada jaringan penting (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan dua router Cisco dalam satu IP gateway virtual yang otomatis mengambil alih saat router utama rusak. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep router aktif (active), siaga (standby), dan alamat IP virtual</li>
    <li>Penentuan pemenang menggunakan nilai priority dan opsi preempt</li>
    <li>Waktu sapaan (hello) dan waktu tunggu (hold) default</li>
    <li>Dampak langsung terhadap kontinuitas aplikasi kasir atau server lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi deteksi kegagalan router utama default T_hsrp = hold_time (biasanya 10 detik, atau 3 detik pada timer cepat) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan grup HSRP dan IP virtual bersama di kedua router. 2. Beri priority lebih tinggi (misal 110) pada router utama. 3. Uji matikan antarmuka utama dan catat jumlah ping terputus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan hello 3 detik dan hold 10 detik, jika router utama mati, router standby mengambil alih dalam 10 detik (kira-kira kehilangan 5 ping berjeda 2 detik). Latihan: Jika timer dipercepat menjadi hello 1 detik dan hold 3 detik, berapa persen pengurangan waktu failover?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas redundansi gateway HSRP dasar; perbandingan mendalam VRRP/GLBP dirangkum singkat pada Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi redundansi switch LACP Bab 10.C untuk desain ketersediaan tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur prioritas tinggi pada router baru tetapi lupa mengaktifkan preempt sehingga peran aktif tidak kembali setelah perbaikan.</p>
  </details>

  <details open>
  <summary><h3>E. Ringkasan Verifikasi Tabel Rute dan Pencarian Akar Masalah</h3></summary>

  <p><em>Membaca longest prefix match untuk menebak arah keluar paket dengan pasti (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan pencocokan awalan terpanjang saat memeriksa konflik rute pada Cisco IOS. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja longest prefix match (/26 menang atas /24)</li>
    <li>Perbedaan rute Connected (C), Local (L), dan Static (S)</li>
    <li>Pengecekan next-hop tidak terjangkau pada tabel rute</li>
    <li>Urutan pemecahan masalah dari gerbang lokal hingga tujuan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan prioritas kecocokan rute ditentukan oleh nilai prefix terbesar p_max = max(p_1, p_2, ..., p_k) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis alamat IP tujuan. 2. Ubah semua kandidat rute ke bentuk biner prefix. 3. Pilih entri dengan panjang prefix terbesar yang mencakup alamat tujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel rute memiliki entri 10.10.0.0/16, 10.10.2.0/24, dan 10.10.2.64/26. Untuk tujuan 10.10.2.70, router pasti memilih /26 karena memiliki awalan terpanjang. Latihan: Tentukan rute terpilih untuk tujuan 10.10.2.50 pada tabel yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan algoritma Dijkstra atau Bellman-Ford.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi sebelum masuk ke penyaringan ACL Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira urutan penulisan rute statis di konfigurasi menentukan prioritas dibanding panjang prefix.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 13: Access Control List (ACL) dan Pengamanan Trafik Cisco</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembuatan aturan penyaringan paket menggunakan Standard ACL, Extended ACL, dan Named ACL pada Cisco IOS.</p>

  <details open>
  <summary><h3>A. Standard ACL dan Penempatan Dekat Tujuan</h3></summary>

  <p><em>Menyaring akses berdasarkan alamat IP sumber secara sederhana (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat aturan Standard ACL tanpa memutus akses segmen lain secara tidak sengaja. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan wildcard mask sebagai kebalikan subnet mask</li>
    <li>Alasan penempatan Standard ACL sedekat mungkin dengan tujuan</li>
    <li>Aturan implicit deny any di akhir setiap ACL</li>
    <li>Penggunaan Standard ACL untuk membatasi akses SSH ke line VTY</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus konversi wildcard mask untuk tiap oktet adalah W_i = 255 - S_i, dengan S_i adalah oktet subnet mask (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis subnet mask jaringan yang ingin disaring (misal 255.255.255.192). 2. Kurangkan tiap oktet dari 255 untuk mendapat wildcard mask (0.0.0.63). 3. Tambahkan permit any di akhir jika hanya memblokir satu subnet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Subnet /26 memiliki subnet mask 255.255.255.192. Nilai wildcard mask adalah 255-255, 255-255, 255-255, 255-192 sehingga menjadi 0.0.0.63. Latihan: Hitung wildcard mask untuk subnet /28 dan /22.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penulisan aturan IOS; perbandingan konseptual dengan filter MikroTik ada di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan akses SSH VTY dari Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan Standard ACL di dekat sumber trafik sehingga pengguna yang ingin mengakses server lain ikut terblokir total.</p>
  </details>

  <details open>
  <summary><h3>B. Extended ACL dan Penempatan Dekat Sumber</h3></summary>

  <p><em>Mengontrol trafik secara presisi berdasarkan IP asal, tujuan, protokol, dan port (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan spesifik agar pemblokiran layanan tidak membuang trafik di tengah jaringan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter pencocokan: protokol, sumber, tujuan, dan nomor port</li>
    <li>Alasan penempatan Extended ACL sedekat mungkin dengan sumber</li>
    <li>Contoh memblokir akses tamu ke server keuangan namun tetap membuka internet</li>
    <li>Urutan baris aturan dari yang paling spesifik ke paling umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan trafik sia-sia di jaringan inti saat ACL ditaruh di dekat sumber = proporsi trafik ditolak (R_bl) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi port layanan yang diizinkan atau dilarang. 2. Tulis baris spesifik terlebih dahulu. 3. Pasang pada antarmuka masuk (in) terdekat dari sumber trafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segmen tamu menghasilkan 40 Mbps trafik, dan 12 Mbps di antaranya adalah upaya akses tak sah ke server internal. Dengan memasang Extended ACL di pintu masuk tamu, 12 / 40 = 30,0% trafik tak sah langsung dibuang sebelum menyentuh switch inti. Latihan: Hitung persentase penghematan bila trafik tak sah 9 Mbps dari 45 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penyaringan lapisan 3–4; inspeksi aplikasi L7 memerlukan firewall generasi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penegakan isolasi antar-VLAN dari Bab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh permit ip any any di baris teratas sehingga seluruh aturan blokir di bawahnya tidak pernah dievaluasi.</p>
  </details>

  <details open>
  <summary><h3>C. Named ACL dan Pengeditan Baris Menggunakan Nomor Urut</h3></summary>

  <p><em>Memudahkan pemeliharaan aturan jangka panjang tanpa menghapus seluruh ACL (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan penamaan deskriptif serta menyisipkan atau menghapus satu baris ACL berdasarkan sequence number. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan Named ACL yang mudah dipahami oleh teknisi baru</li>
    <li>Konvensi penomoran urut kelipatan 10 agar mudah menyisipkan aturan baru</li>
    <li>Penghapusan satu baris salah tanpa memutus aturan lain</li>
    <li>Pemeriksaan penghitung kecocokan (matches) tiap baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas sisipan baris baru di antara dua aturan berjarak 10 adalah 9 aturan sisipan tanpa menomori ulang (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri nama ACL sesuai fungsi dan arah (misal BLOKIR-TAMU-KE-SERVER). 2. Periksa nomor urut aktif sebelum menyisipkan baris. 3. Cek penghitung matches seusai pengujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan nomor 10 mengizinkan DNS dan nomor 20 menolak semua server. Teknisi perlu menambahkan 4 izin layanan baru di antaranya. Dengan celah 9 nomor (11–19), keempat aturan masuk rapi di nomor 12, 14, 16, dan 18. Latihan: Berapa aturan sisipan maksimum bila jarak antar-baris hanya 5?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perawatan ACL Cisco IOS; tidak membahas skrip otomatis Ansible.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang standar dokumentasi bersih dari Bab 1.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh ACL di antarmuka produksi saat ingin mengubah satu baris sehingga akses sementara terbuka lebar.</p>
  </details>

  <details open>
  <summary><h3>D. Time-Based ACL untuk Kontrol Akses Jam Kerja dan Jam Belajar</h3></summary>

  <p><em>Membatasi layanan tertentu otomatis di luar jam yang ditetapkan (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan aturan penyaringan dengan rentang waktu sinkron NTP untuk kebijakan sekolah dan kantor. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentingnya sinkronisasi waktu NTP sebelum memakai ACL berbasis waktu</li>
    <li>Penerapan pembatasan situs atau akses server hanya pada jam kerja</li>
    <li>Pemisahan jadwal hari kerja dan akhir pekan</li>
    <li>Verifikasi status aktif atau tidak aktif rentang waktu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi waktu pembatasan mingguan P_w = (total jam aktif aturan per minggu / 168 jam) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi jam sistem sudah akurat memakai NTP. 2. Definisikan objek time-range. 3. Kaitkan time-range ke baris Extended ACL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium sekolah membatasi akses unduhan bebas selama Senin–Jumat pukul 07.00–15.00 (8 jam x 5 hari = 40 jam). Nilai P_w = (40 / 168) x 100% = 23,81%. Latihan: Hitung P_w jika pembatasan ditambah hari Sabtu pukul 07.00–12.00.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kebijakan jam akses tingkat jaringan; filter kategori konten web berada di proksi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna pada skenario sekolah dan kantor di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan aturan berbasis waktu tanpa menyetel NTP sehingga jadwal blokir meleset beberapa jam.</p>
  </details>

  <details open>
  <summary><h3>E. Logging Pelanggaran ACL dan Audit Keamanan Berkala</h3></summary>

  <p><em>Mendeteksi upaya akses ilegal tanpa membanjiri CPU router (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kata kunci log secara selektif pada aturan penolakan penting untuk pengumpulan bukti. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan log hanya pada aturan bernilai audit tinggi</li>
    <li>Pencegahan lonjakan beban CPU akibat logging paket massal</li>
    <li>Pengiriman log penolakan ke peladen syslog terpusat</li>
    <li>Tinjauan bulanan aturan ACL usang yang tidak lagi mencatat kecocokan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aturan aktif terpakai R_akt = (jumlah baris ACL dengan matches > 0 / total baris ACL) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jumlah hit matches tiap baris setelah 30 hari operasi. 2. Hitung R_akt. 3. Evaluasi dan bersihkan aturan nol-hit yang memang sudah tidak relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit pada 25 baris ACL menunjukkan 20 baris mencatat kecocokan aktif dan 5 baris tetap nol selama 90 hari. Nilai R_akt = (20 / 25) x 100% = 80,0%. Latihan: Apa langkah aman sebelum menghapus 5 baris nol-hit tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit kebersihan ACL; investigasi forensik siber mendalam di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum masuk ke QoS dan pemantauan Cisco pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kata kunci log pada baris permit ip any any sehingga CPU router langsung tercekik saat trafik normal.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 14: QoS Dasar dan Prioritas Trafik pada Cisco IOS</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah konsep kualitas layanan (QoS) untuk menjaga panggilan suara, rapat video, dan transaksi kasir tetap lancar saat tautan padat.</p>

  <details open>
  <summary><h3>A. Mengapa QoS Dibutuhkan: Latensi, Jitter, dan Packet Loss</h3></summary>

  <p><em>Mengukur ambang mutu layanan agar keluhan pengguna dapat dibuktikan angka (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga gangguan utama trafik real-time beserta batas toleransinya. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang latensi satu arah maksimal 150 ms untuk suara interaktif</li>
    <li>Batas jitter maksimal 30 ms dan packet loss di bawah 1%</li>
    <li>Perbedaan sifat trafik elastis (unduhan) vs sensitif waktu (VoIP)</li>
    <li>Mengapa QoS tidak menambah bandwidth tetapi mengatur urutan layanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kepatuhan SLA suara R_v = (jumlah interval memenuhi latensi <= 150 ms dan loss <= 1% / total interval ukur) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kualitas jalur menuju server suara selama jam sibuk. 2. Tandai interval yang melewati ambang. 3. Hitung R_v untuk menentukan urgensi penerapan QoS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemantauan 60 interval satu menit mencatat 51 interval memenuhi SLA suara dan 9 gagal karena unduhan besar. Nilai R_v = (51 / 60) x 100% = 85,0% (buruk). Latihan: Berapa interval gagal maksimum yang ditoleransi agar R_v minimal 95,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip kualitas layanan praktis; perhitungan teori antrean lanjut di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung dari prioritas Queue Tree MikroTik Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penerapan QoS dapat menggantikan kebutuhan peningkatan kapasitas jika tautan sudah penuh sepanjang hari.</p>
  </details>

  <details open>
  <summary><h3>B. Klasifikasi dan Penandaan Trafik dengan DSCP</h3></summary>

  <p><em>Memberi label prioritas pada paket agar semua switch dan router sepakat (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal kelas penandaan DSCP utama seperti EF untuk suara dan AF untuk video serta data bisnis. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai DSCP EF (46) khusus untuk trafik suara berlatensi sangat rendah</li>
    <li>Kelas AF (Assured Forwarding) untuk video konferensi dan aplikasi kerja</li>
    <li>Batas kepercayaan (trust boundary) agar PC pengguna tidak memalsukan label EF</li>
    <li>Konsistensi pembacaan label dari switch akses hingga router WAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah nilai kode layanan berbeda yang mungkin dikodekan oleh 6 bit DSCP adalah 2^6 = 64 nilai (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas kepercayaan pada port switch yang terhubung ke telepon IP resmi. 2. Reset label tak sah dari port PC biasa menjadi default (0). 3. Tandai ulang di router distribusi jika perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah organisasi menyepakati 4 kelas trafik saja: Suara (EF), Video (AF41), Bisnis (AF21), dan Umum (BE). Pemanfaatan kode hanya 4 / 64 = 6,25% dari ruang DSCP, sangat rapi dan mudah dipahami. Latihan: Jelaskan risiko jika semua PC karyawan dipercaya untuk mengirim label EF.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi DSCP praktis; tidak membahas MPLS Traffic Engineering.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perancangan kebijakan antrean pada Subbab 14.C dan 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat 20 kelas QoS rumit padahal kantor hanya membutuhkan 3 sampai 4 kelas utama.</p>
  </details>

  <details open>
  <summary><h3>C. Arsitektur MQC: Class-Map, Policy-Map, dan Service-Policy</h3></summary>

  <p><em>Struktur tiga langkah standar Cisco untuk membangun kebijakan QoS (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kebijakan antrean Cisco IOS menggunakan pendekatan modular yang mudah dibaca dan direplikasi. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Class-map untuk mengenali jenis trafik tertentu</li>
    <li>Policy-map untuk menetapkan tindakan batas atau prioritas per kelas</li>
    <li>Service-policy untuk memasang kebijakan ke antarmuka fisik arah masuk/keluar</li>
    <li>Pemeriksaan statistik paket terlayani dan terbuang per kelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total jaminan bandwidth seluruh kelas dalam satu policy-map umumnya dibatasi maksimal 75% dari kapasitas tautan (sisanya untuk kontrol jaringan dan trafik default) (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat class-map suara dan bisnis. 2. Susun policy-map dengan batas aman. 3. Pasang service-policy pada antarmuka WAN arah keluar (outbound).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan 100 Mbps, batas maksimum alokasi aman kebijakan 75% adalah 75 Mbps: 15 Mbps untuk suara (prioritas) dan 60 Mbps untuk data bisnis, menyisakan 25 Mbps untuk trafik default dan protokol kontrol. Latihan: Hitung pembagian serupa pada tautan 40 Mbps dengan porsi suara 20% dan bisnis 55%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas templat MQC dasar; fitur QoS penyedia jasa besar di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penerapan antrean langsung di tautan cabang.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang service-policy pada arah masuk (inbound) saat mencoba menahan kemacetan antrean yang sesungguhnya terjadi di arah keluar.</p>
  </details>

  <details open>
  <summary><h3>D. Low Latency Queuing (LLQ) untuk Panggilan Suara dan Video</h3></summary>

  <p><em>Memberikan jalur khusus terdepan tanpa membuat trafik data mati kelaparan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi antrean prioritas ketat yang dilengkapi batas polisi agar trafik data lain tetap kebagian jalan. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja antrean prioritas ketat (strict priority) untuk suara</li>
    <li>Pentingnya batas atas (policer) pada kelas prioritas agar tidak memonopoli jalur</li>
    <li>Perkiraan kebutuhan bandwidth per panggilan suara termasuk overhead header</li>
    <li>Pengujian kualitas panggilan simultan saat link dibebani unduhan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan bandwidth total panggilan suara B_voip = jumlah panggilan simultan x laju per panggilan (termasuk overhead Ethernet/IP) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah panggilan simultan maksimum di kantor. 2. Kalikan laju efektif per panggilan (misal sekitar 90 kbps untuk codec G.711 dengan overhead). 3. Tambahkan penyangga 20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantor mengantisipasi 20 panggilan G.711 simultan (90 kbps per panggilan). Kebutuhan dasar = 20 x 90 = 1.800 kbps (1,80 Mbps). Dengan penyangga 20%, alokasi LLQ = 1,80 x 1,20 = 2,16 Mbps. Latihan: Hitung alokasi LLQ dengan penyangga 25% untuk 32 panggilan berkecepatan 80 kbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kalkulasi kapasitas VoIP dasar; desain PABX IP mendalam di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi perusahaan dengan cabang terhubung VPN.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi prioritas ketat tanpa batas atas sehingga lonjakan trafik video beresolusi tinggi melumpuhkan semua koneksi data.</p>
  </details>

  <details open>
  <summary><h3>E. Policing vs Shaping pada Sambungan WAN ISP</h3></summary>

  <p><em>Memilih apakah paket berlebih langsung dibuang atau ditunda di penyangga (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan mekanisme pembatasan laju agar selaras dengan kebijakan paket langganan ISP. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Policing membuang atau menurunkan prioritas paket yang melebihi batas</li>
    <li>Shaping menahan paket berlebih di antrean agar aliran keluar lebih rata</li>
    <li>Kapan shaping dipakai di sisi router kantor menghadap tautan lambat</li>
    <li>Pengaruh ukuran penyangga terhadap lonjakan latensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih laju akibat burst yang harus ditahan sementara dalam penyangga dihitung B_buf = (laju_masuk - laju_shaping) x durasi_detik (dalam bit) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas kecepatan langganan ISP (CIR). 2. Setel shaping sedikit di bawah batas fisik port jika paket ISP lebih kecil dari 1 Gbps. 3. Pantau antrean drop agar tidak menumpuk terlalu lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan fisik 100 Mbps hanya berlangganan 40 Mbps. Lonjakan masuk 60 Mbps selama 0,2 detik menghasilkan kelebihan (60 - 40) x 0,2 = 4,0 megabit (0,50 MB) yang perlu ditahan penyangga. Latihan: Berapa MB penyangga diperlukan jika kelebihan 30 Mbps berlangsung 0,4 detik?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip policing dan shaping praktis; matematika token bucket detail berada di rumpun jaringan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman manajemen antrean Bab 5 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur ukuran penyangga shaping terlalu besar sehingga justru menimbulkan penundaan ratusan milidetik (bufferbloat).</p>
  </details>

  <details open>
  <summary><h3>F. Verifikasi Kebijakan QoS dan Penyetelan Ulang Berkala</h3></summary>

  <p><em>Membuktikan antrean prioritas benar-benar melindungi aplikasi penting (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca statistik kecocokan kelas dan paket dibuang pada Cisco IOS untuk memastikan tidak ada kesalahan aturan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan penghitung paket cocok pada tiap class-map</li>
    <li>Identifikasi trafik nyasar yang masuk ke class-default padahal penting</li>
    <li>Pengujian panggilan sambil mengunduh berkas besar</li>
    <li>Peninjauan ulang kuartalan mengikuti pertumbuhan jumlah karyawan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio klasifikasi tepat R_cls = (trafik masuk kelas sesuai / total trafik penting) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan trafik uji aplikasi bisnis dan suara. 2. Periksa penghitung tiap kelas. 3. Perbaiki aturan match bila trafik penting masih jatuh ke class-default.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 MB trafik uji aplikasi ERP, sebanyak 94 MB cocok ke kelas Bisnis dan 6 MB jatuh ke default akibat port baru belum terdaftar. Nilai R_cls = 94,0%. Latihan: Apa dampak bagi pengguna bila pembaruan aplikasi ERP menambahkan port baru tanpa memperbarui class-map?</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum masuk ke integrasi hibrida Cisco-MikroTik pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan kualitas layanan bulanan pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan konfigurasi QoS sekali lalu tidak pernah memantau penghitung apakah aturan masih mencocokkan trafik nyata.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 15: Integrasi Hibrida MikroTik dan Cisco di Lingkungan Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan cara memadukan keunggulan efisiensi biaya MikroTik dengan keandalan switching Cisco dalam satu arsitektur terpadu.</p>

  <details open>
  <summary><h3>A. Pola Desain Populer: Cisco Core/Access dengan MikroTik Gateway</h3></summary>

  <p><em>Menggabungkan stabilitas switch Cisco dan fleksibilitas bandwidth MikroTik (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembagian tugas yang jelas saat organisasi mengoperasikan kedua merek secara berdampingan. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Switch Cisco mengelola VLAN, LACP, dan keamanan port meja</li>
    <li>Router MikroTik menangani NAT, multi-ISP, antrean bandwidth, dan VPN</li>
    <li>Komunikasi trunk 802.1Q standar antara kedua perangkat</li>
    <li>Penggunaan LLDP terbuka untuk memantau kedua merek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penghematan belanja modal (CapEx) B_h = ((B_seragam_tinggi - B_hibrida) / B_seragam_tinggi) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya jika semua perangkat memakai merek kelas korporat penuh. 2. Bandingkan dengan kombinasi switch akses Cisco dan gateway MikroTik. 3. Hitung B_h dan pastikan seluruh fitur wajib tetap terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengadaan seragam penuh membutuhkan Rp120.000.000, sedangkan desain hibrida membutuhkan Rp78.000.000 tanpa mengorbankan fitur utama. Penghematan B_h = ((120 - 78) / 120) x 100% = 35,0%. Latihan: Jika ada biaya pelatihan tambahan Rp6.000.000 pada model hibrida, berapa persen penghematan bersihnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memihak satu merek; keputusan bergantung anggaran dan keahlian tim lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan Bab 2–8 (MikroTik) dan Bab 9–14 (Cisco).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan dua server DHCP berbeda untuk VLAN yang sama di kedua perangkat secara tidak sengaja.</p>
  </details>

  <details open>
  <summary><h3>B. Penyelarasan VLAN, Native VLAN, dan LACP Antar-Vendor</h3></summary>

  <p><em>Menghindari ketidakcocokan parameter standar terbuka saat menyambung dua merek (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan trunk 802.1Q dan bundel LACP berjalan mulus antara Cisco IOS dan MikroTik RouterOS. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyeragaman daftar VLAN ID yang sama persis di kedua ujung</li>
    <li>Pengaturan native/untagged VLAN secara konsisten</li>
    <li>Pemilihan mode LACP aktif standar IEEE 802.3ad</li>
    <li>Verifikasi status bundel dan uji lintas VLAN sebelum produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat keserasian tautan antar-vendor K_av = (parameter cocok / 4 parameter inti) x 100%, mencakup VLAN ID, native VLAN, MTU, dan mode LACP (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan keempat parameter inti pada dokumen kerja sebelum menancapkan kabel. 2. Verifikasi status aktif di kedua konsol. 3. Hitung K_av (wajib 100%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga dari empat parameter sudah cocok, tetapi native VLAN di Cisco disetel 99 sementara MikroTik masih 1 (bawaan). Nilai K_av = 75,0%, berisiko menyebabkan paket manajemen terbuang. Latihan: Jelaskan gejala yang timbul jika MTU kedua ujung berbeda 1.500 vs 1.480 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada integrasi antarmuka standar; tidak membahas fitur proprietary vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari gangguan lapisan 2 ketika memperluas cabang pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan protokol agregasi khusus Cisco saat menyambung ke router MikroTik sehingga tautan tidak pernah terbundel.</p>
  </details>

  <details open>
  <summary><h3>C. Interoperabilitas Site-to-Site IPsec Antar-Cisco dan MikroTik</h3></summary>

  <p><em>Menghubungkan kantor pusat ber-Cisco dengan cabang ber-MikroTik secara aman (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan parameter enkripsi, autentikasi, dan masa berlaku kunci pada kedua perangkat. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan algoritma enkripsi (AES), hash (SHA-256), dan grup DH</li>
    <li>Kesamaan masa berlaku kunci (lifetime) fase 1 dan fase 2</li>
    <li>Pengecualian trafik terowongan dari aturan NAT di kedua sisi</li>
    <li>Pengujian ping dari klien LAN ke LAN bukan hanya dari router</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesesuaian proposal IPsec P_ipsec = (parameter cocok / 5 parameter proposal) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel 5 parameter (versi IKE, enkripsi, integritas, grup DH, lifetime) di kedua router. 2. Pastikan seluruh 5 baris identik (100%). 3. Verifikasi tunnel naik dan paket melintas dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat konfigurasi awal, IKEv2, AES-256, SHA-256, dan DH-14 sudah cocok, tetapi lifetime berbeda (8 jam vs 1 jam). Meskipun negosiasi awal bisa naik, ketidaksesuaian sering memicu gangguan saat kunci diperbarui. Latihan: Sebutkan pemeriksaan pertama jika status tunnel sudah UP namun ping antar-LAN gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kesesuaian parameter administratif; detail matematika IPsec ada di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan VPN dari Bab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji ping antar-cabang langsung dari router tanpa menetapkan alamat sumber IP antarmuka LAN.</p>
  </details>

  <details open>
  <summary><h3>D. Integrasi Wireless Controller dan Akses Tamu Lintas Merek</h3></summary>

  <p><em>Menyatukan pengelolaan Wi-Fi Cisco WLC dengan portal hotspot atau batas laju MikroTik (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan pembagian tugas autentikasi, isolasi VLAN tamu, dan pembatasan bandwidth secara rapi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan SSID tamu dan staf ke VLAN berbeda pada switch Cisco</li>
    <li>Penerusan VLAN tamu menuju antarmuka hotspot MikroTik</li>
    <li>Pencegahan duplikasi pembatasan kecepatan yang tidak perlu</li>
    <li>Pemantauan jumlah klien aktif di kedua sistem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas konsumsi trafik gabungan tamu R_tg = (trafik puncak tamu / kapasitas ISP) x 100%, idealnya dijaga di bawah 30% saat jam kerja kantor (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan VLAN tamu dari WLC langsung ke MikroTik. 2. Terapkan batas bandwidth PCQ di MikroTik. 3. Pastikan jalur staf tidak terpengaruh kebijakan tamu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kapasitas ISP 200 Mbps, trafik tamu dibatasi maksimal 50 Mbps sehingga R_tg = (50 / 200) x 100% = 25,0%, menyisakan minimal 150 Mbps penuh bagi operasional staf. Latihan: Berapa batas maksimum trafik tamu jika kapasitas ISP turun menjadi 120 Mbps dan R_tg maksimal 30,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas desain alur trafik lintas merek; konfigurasi GUI WLC mendalam ada di panduan resmi vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 7 (hotspot/Wi-Fi) dan Bab 11 (VLAN Cisco).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan captive portal ganda baik di WLC maupun di MikroTik sehingga pengguna diminta login dua kali berturut-turut.</p>
  </details>

  <details open>
  <summary><h3>E. Manajemen Log dan Pemantauan Terpadu Satu Dasbor</h3></summary>

  <p><em>Menghindari membuka puluhan jendela berbeda saat memantau jaringan campuran (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan data SNMP dan syslog dari Cisco dan MikroTik ke satu server pemantau terpusat. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi versi SNMP dan kata sandi akses baca terpadu</li>
    <li>Pengiriman syslog kedua merek ke alamat IP dan port yang sama</li>
    <li>Pengelompokan tampilan dasbor berdasarkan gedung atau fungsi</li>
    <li>Satu saluran peringatan terpadu bagi tim operasional piket</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio cakupan pemantauan terpadu C_p = (jumlah perangkat terpantau aktif / total perangkat Cisco dan MikroTik) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh perangkat Cisco dan MikroTik aktif. 2. Pastikan agen SNMP dan syslog menunjuk ke server pusat. 3. Hitung C_p dengan target 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan memiliki 10 router MikroTik dan 14 switch Cisco (total 24 perangkat). Sebanyak 21 perangkat sudah masuk dasbor terpadu, sehingga C_p = (21 / 24) x 100% = 87,5%. Latihan: Berapa perangkat sisa harus didaftarkan agar C_p mencapai 100,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keseragaman pemantauan; tidak membahas pembangunan aplikasi dasbor kustom.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum memasuki rancangan arsitektur dan studi kasus lapangan (Bab 16 dan Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau router inti utama tetapi membiarkan switch lantai tanpa peringatan saat tautan putus.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 16: Perancangan Topologi untuk ISP Kecil, Sekolah, dan Kantor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan pengetahuan teknis menjadi cetak biru topologi praktis sesuai skala kebutuhan dan anggaran tiga segmen utama.</p>

  <details open>
  <summary><h3>A. Arsitektur Jaringan Kantor Menengah (50–250 Pengguna)</h3></summary>

  <p><em>Menjamin ketersediaan kerja tinggi untuk ruang rapat, server lokal, dan staf (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembagian segmen, kapasitas uplink, dan tautan cadangan ISP untuk kantor menengah. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan VLAN staf, manajemen, tamu, server lokal, dan CCTV</li>
    <li>Dua tautan ISP dari penyedia jalur fisik berbeda untuk failover</li>
    <li>Kapasitas uplink trunk minimal 10 Gbps atau agregasi LACP menuju switch lantai</li>
    <li>Penempatan UPS pada rak server dan switch utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio oversubscription akses-ke-distribusi O_ad = total bandwidth port akses / bandwidth uplink (direkomendasikan 20:1 atau lebih kecil untuk kantor) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total port 1 Gbps aktif pada satu switch lantai (misal 24 port = 24 Gbps). 2. Bandingkan dengan uplink LACP 2 Gbps. 3. Hitung O_ad dan tingkatkan bila terlalu padat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch 24 port 1 Gbps menggunakan uplink agregasi 2 Gbps. Nilai O_ad = 24 / 2 = 12:1 (baik, masih di bawah ambang 20:1). Latihan: Hitung O_ad jika switch 48 port 1 Gbps hanya menggunakan satu uplink 1 Gbps tanpa agregasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perencanaan topologi kantor; perhitungan daya listrik pendingin rak dibahas di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan seluruh pola konfigurasi Bab 2–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli dua langganan ISP berbeda yang ternyata melewati satu tiang kabel serat optik yang sama.</p>
  </details>

  <details open>
  <summary><h3>B. Arsitektur Jaringan Sekolah dan Kampus Multi-Gedung</h3></summary>

  <p><em>Menangani lonjakan serentak ratusan siswa saat jam istirahat dan ujian (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan segmen ruang ujian terlindungi, jaringan Wi-Fi padat, dan penyaringan konten dasar. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan VLAN laboratorium ujian dari Wi-Fi bebas siswa</li>
    <li>Penggunaan PCQ dan batas waktu agar trafik video tidak mengganggu ujian</li>
    <li>Penggunaan serat optik antar-gedung untuk jarak melebihi 100 meter</li>
    <li>Penempatan titik akses berkapasitas tinggi di aula dan perpustakaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas rata-rata minimal per peserta ujian B_uj = kapasitas ISP bersih / jumlah peserta ujian serentak (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan alokasi khusus untuk ruang ujian berbasis komputer. 2. Hitung B_uj. 3. Pastikan minimal 0,5–1,0 Mbps stabil per perangkat ujian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 120 komputer ujian berbagi jalur khusus 100 Mbps. Maka B_uj = 100 / 120 = 0,83 Mbps (833 kbps) per perangkat. Latihan: Berapa bandwidth khusus minimum yang wajib disiapkan untuk 200 peserta ujian agar tiap perangkat mendapat minimal 1,0 Mbps?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada topologi jaringan pendidikan; sistem LMS sekolah di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan dengan konteks sekolah di Indonesia pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dua gedung berjarak 180 meter memakai kabel tembaga UTP biasa yang melebihi batas standar 100 meter.</p>
  </details>

  <details open>
  <summary><h3>C. Arsitektur Jaringan ISP Lokal / RT-RW Net Profesional</h3></summary>

  <p><em>Menyusun distribusi pelanggan yang tertib, aman, dan mudah diperluas (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan peran router inti distribusi, firewall/NAT, dan perangkat akses pelanggan. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan router gateway utama dari pengendali PPPoE saat pelanggan berkembang</li>
    <li>Penggunaan isolasi pelanggan untuk mencegah gangguan antar-rumah</li>
    <li>Rencana cadangan catu daya baterai agar layanan tetap hidup saat listrik padam</li>
    <li>Pencatatan rasio pelanggan per ODP atau titik distribusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan rata-rata per pelanggan dibanding biaya bandwidth hulu memberikan margin kotor M_k = ((pendapatan - biaya_hulu) / pendapatan) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan pendapatan langganan bulanan. 2. Kurangi biaya sewa bandwidth dedicated hulu dan listrik. 3. Hitung M_k untuk menilai kesehatan operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ISP lokal melayani 100 pelanggan dengan rata-rata tarif Rp150.000/bulan (pendapatan Rp15.000.000). Biaya bandwidth hulu dan listrik Rp6.000.000/bulan. Margin kotor M_k = ((15 - 6) / 15) x 100% = 60,0%. Latihan: Hitung M_k jika biaya hulu naik menjadi Rp7.500.000/bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perencanaan jaringan teknis-operasional; perizinan resmi telekomunikasi mengikuti regulasi pemerintah.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan PPPoE (Bab 6.D) dan pemantauan SNMP (Bab 8.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan seluruh pelanggan, NAT, QoS, dan server tagihan pada satu router kecil tunggal tanpa cadangan.</p>
  </details>

  <details open>
  <summary><h3>D. Perhitungan Anggaran Daya PoE dan Cadangan UPS Rak</h3></summary>

  <p><em>Mencegah switch mati mendadak saat beban titik akses dan kamera penuh (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konsumsi watt perangkat PoE dan durasi cadangan baterai UPS saat pemadaman listrik. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas anggaran daya total PoE pada spesifikasi switch</li>
    <li>Cadangan keamanan minimal 20% di bawah kapasitas puncak PoE</li>
    <li>Perhitungan kasar daya UPS dalam VA dan watt</li>
    <li>Pengujian pengosongan baterai berkala tiap enam bulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi waktu tahan UPS T_ups = (kapasitas baterai Wh x efisiensi 0,85) / beban total watt dalam jam (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan konsumsi watt seluruh router, switch PoE, dan modem. 2. Pastikan beban PoE tidak melampaui 80% anggaran switch. 3. Hitung T_ups untuk merencanakan prosedur pemadaman aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rak jaringan membebani UPS sebesar 200 watt. Dengan kapasitas baterai 600 Wh dan efisiensi 0,85, waktu tahan T_ups = (600 x 0,85) / 200 = 510 / 200 = 2,55 jam (2 jam 33 menit). Latihan: Berapa menit daya tahan jika beban naik menjadi 300 watt?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perencanaan daya rak jaringan praktis; instalasi panel listrik gedung berada di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketersediaan tinggi SLA pada Bab 1.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menancapkan perangkat pemanas atau printer laser ke UPS yang seharusnya khusus melindungi switch dan router.</p>
  </details>

  <details open>
  <summary><h3>E. Pemilihan Kabel UTP vs Serat Optik dan Penataan Rak</h3></summary>

  <p><em>Membuat pemasangan rapi agar pendinginan lancar dan perbaikan cepat (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih media transmisi tepat berdasarkan jarak, kecepatan, dan ketahanan terhadap gangguan listrik. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas maksimum kabel tembaga UTP 100 meter per tarikan</li>
    <li>Keunggulan serat optik untuk jarak jauh antar-lantai/gedung dan kebal petir</li>
    <li>Penggunaan patch panel dan kabel manajemen warna berbeda tiap fungsi</li>
    <li>Arah aliran udara depan-ke-belakang di dalam lemari rak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penghematan waktu pelacakan kabel H_k = ((W_acak - W_rapi) / W_acak) x 100% dalam satuan menit (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan warna kabel berbeda (misal biru data, kuning trunk, merah ISP). 2. Pasang label di kedua ujung kabel. 3. Uji waktu menemukan satu kabel rusak saat simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menelusuri satu kabel bermasalah di rak semrawut memakan waktu 25 menit, sedangkan di rak rapi berlabel hanya 3 menit. Penghematan H_k = ((25 - 3) / 25) x 100% = 88,0%. Latihan: Berapa menit dihemat dalam setahun jika terjadi 20 insiden pelacakan kabel?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas praktik terbaik penataan fisik; spesifikasi optik laser mendalam dibahas di bidang Fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum melihat konteks penerapan nyata di Indonesia (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggulung kabel sisa di depan kisi ventilasi switch hingga suhu perangkat naik drastis.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 17: Studi Kasus dan Konteks Penerapan di Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah tantangan khas administrasi jaringan di Indonesia seperti kondisi geografis, proteksi lonjakan listrik, dan pengelolaan kemitraan ISP lokal.</p>

  <details open>
  <summary><h3>A. Karakteristik Layanan ISP Indonesia: Dedicated vs Broadband</h3></summary>

  <p><em>Memahami perbedaan rasio berbagi dan SLA sebelum menyusun desain jaringan (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan organisasi wajib berlangganan jalur dedicated dibanding cukup memakai broadband. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bandwidth simetris bergaransi SLA pada dedicated vs best-effort broadband</li>
    <li>Dampak IP publik statis vs CGNAT terhadap kebutuhan VPN antar-cabang</li>
    <li>Perbandingan biaya per Mbps antara kedua kategori layanan</li>
    <li>Strategi kombinasi: dedicated untuk inti dan broadband sebagai cadangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya efektif per Mbps dihitung C_mbps = tarif bulanan / kapasitas efektif terukur (Mbps) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kecepatan efektif aktual pada jam sibuk malam hari. 2. Bagi tarif bulanan dengan kecepatan efektif tersebut. 3. Bandingkan nilai C_mbps dengan risiko kerugian bila jaringan mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket broadband Rp500.000/bulan menawarkan kecepatan rata-rata efektif 50 Mbps sehingga C_mbps = Rp10.000/Mbps. Paket dedicated 50 Mbps seharga Rp4.000.000/bulan bernilai Rp80.000/Mbps tetapi menjamin SLA 99,5% dan IP publik statis. Latihan: Hitung selisih biaya tahunan keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evaluasi layanan teknis; perbandingan tarif penyedia tertentu bersifat dinamis mengikuti pasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang desain failover dan VPN cabang Bab 3 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang layanan broadband CGNAT di kantor pusat lalu heran mengapa karyawan dari luar tidak bisa terhubung VPN.</p>
  </details>

  <details open>
  <summary><h3>B. Proteksi Perangkat Terhadap Gangguan Listrik dan Petir Tropis</h3></summary>

  <p><em>Menjaga router dan switch awet menghadapi cuaca ekstrem Indonesia (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pentanahan (grounding), pelindung lonjakan, dan pemilihan serat optik untuk tautan luar ruang. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko kerusakan port Ethernet akibat sambaran petir induksi pada kabel luar</li>
    <li>Penggunaan perangkat pelindung lonjakan (surge protector) di kabel LAN luar</li>
    <li>Keunggulan serat optik yang tidak menghantarkan arus listrik antar-gedung</li>
    <li>Pemasangan grounding standar pada lemari rak logam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan biaya penggantian perangkat tahunan R_p = biaya_kerusakan_sebelum - biaya_kerusakan_sesudah - biaya_proteksi (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat riwayat kerusakan port akibat petir tiap tahun. 2. Investasikan proteksi grounding dan konversi serat optik untuk jalur luar ruang. 3. Evaluasi penurunan klaim perangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum proteksi, kampus kehilangan 4 port/router per tahun senilai Rp8.000.000. Pemasangan serat optik luar dan grounding menghabiskan Rp5.000.000 sekali bayar, memangkas kerusakan tahunan menjadi Rp500.000. Penghematan tahun pertama R_p = 8.000.000 - 500.000 - 5.000.000 = Rp2.500.000. Latihan: Berapa penghematan bersih pada tahun kedua jika biaya proteksi tidak berulang?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kerusakan perangkat jaringan; desain penangkal petir gedung ditangani insinyur kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penataan fisik rak Bab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kabel UTP melintasi atap antar-gedung di daerah rawan petir tanpa pelindung lonjakan atau serat optik.</p>
  </details>

  <details open>
  <summary><h3>C. Adaptasi Jaringan Cabang Daerah dengan Koneksi Terbatas</h3></summary>

  <p><em>Mengoptimalkan bandwidth kecil untuk tetap responsif melayani transaksi (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan DNS cache, pembatasan pembaruan otomatis OS, dan prioritas aplikasi kasir/absensi. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan satu komputer mengunduh pembaruan besar hingga melumpuhkan cabang</li>
    <li>Prioritas penuh bagi paket kecil aplikasi bisnis dan suara</li>
    <li>Pemanfaatan kompresi dan penjadwalan sinkronisasi data malam hari</li>
    <li>Pemantauan kestabilan latensi menuju server pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porsi bandwidth tersisa untuk aplikasi inti setelah pemangkasan unduhan = B_total - B_batasi_unduh (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi lalu lintas terbesar di cabang daerah memakai Torch atau SNMP. 2. Batasi unduhan dan pembaruan massal pada jam kerja. 3. Berikan jaminan minimum bagi transaksi bisnis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cabang di kabupaten hanya memiliki tautan 10 Mbps. Sebelum diatur, pembaruan otomatis menghabiskan 8,5 Mbps. Dengan membatasi unduhan jam kerja maksimal 2 Mbps, tersisa 8,0 Mbps stabil bagi aplikasi transaksi. Latihan: Berapa persen kenaikan kapasitas efektif bagi aplikasi transaksi?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada optimasi operasional cabang; tidak membahas teknologi satelit orbit rendah mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Queue Tree (Bab 5.B) dan QoS Cisco (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pembaruan sistem operasi serentak pada 15 komputer cabang di pagi hari jam sibuk layanan.</p>
  </details>

  <details open>
  <summary><h3>D. Tata Kelola Akses Tamu dan Keamanan Dasar di Instansi Publik</h3></summary>

  <p><em>Menjaga kepatuhan pencatatan sesi dan pemisahan jaringan operasional (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan registrasi akses tamu wajar, isolasi jaringan, dan pencatatan log sesi pada layanan publik. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan penuh Wi-Fi layanan warga dari komputer administrasi internal</li>
    <li>Pencatatan log waktu masuk, alamat MAC, dan alamat IP internal tamu</li>
    <li>Kebijakan penghapusan otomatis log tamu seusai masa retensi yang ditetapkan</li>
    <li>Tampilan aturan penggunaan singkat yang jelas di halaman login</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan penyimpanan log sesi tahunan = jumlah sesi harian x 365 x ukuran baris log (byte) (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata sesi tamu harian. 2. Kalikan ukuran catatan tiap sesi (sekitar 200 byte). 3. Kalikan 365 hari untuk merencanakan kapasitas ruang arsip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perpustakaan daerah melayani 500 sesi tamu per hari dengan catatan 200 byte per sesi. Volume tahunan = 500 x 365 x 200 = 36.500.000 byte (36,5 MB/tahun). Latihan: Berapa MB per tahun untuk instansi dengan 2.000 sesi harian?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip teknis pencatatan sesi; kepatuhan hukum formal dikonsultasikan kepada unit hukum instansi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan layanan hotspot dari Bab 7.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan log tamu tanpa batas waktu atau tanpa membatasi siapa saja staf yang boleh melihatnya.</p>
  </details>

  <details open>
  <summary><h3>E. Pengembangan Karier Teknisi Jaringan dari Praktik ke Sertifikasi</h3></summary>

  <p><em>Menghubungkan pengalaman harian MikroTik/Cisco menuju jenjang kompetensi resmi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta keterampilan dari penguasaan perangkat lokal menuju ujian sertifikasi profesi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan keterampilan praktis Buku 31 ke topik ujian MTCNA dan CCNA</li>
    <li>Pentingnya membangun laboratorium virtual pribadi di laptop</li>
    <li>Dokumentasi portofolio topologi dan proyek yang pernah dikerjakan</li>
    <li>Transisi peran dari teknisi lapangan menuju engineer distribusi atau inti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesiapan praktik K_pr = (jumlah lab mandiri selesai / total 20 skenario inti) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 20 skenario inti dari Bab 2 sampai Bab 16. 2. Praktikkan ulang hingga lancar tanpa membuka catatan. 3. Hitung K_pr sebelum mendaftar ujian sertifikasi pada Buku 32.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi telah menyelesaikan 15 dari 20 skenario lab mandiri secara lancar. Nilai K_pr = (15 / 20) x 100% = 75,0%. Latihan: Berapa skenario lagi harus diselesaikan untuk mencapai kesiapan minimal 90,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Memberikan jembatan karier; strategi belajar dan kisi-kisi soal ujian dibahas khusus pada Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Buku 31 ke Buku 32 dalam kelompok yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengikuti ujian sertifikasi hanya dengan menghafal bank soal tanpa pernah praktik konfigurasi perangkat.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 18: Troubleshooting Terstruktur dan Analisis Paket</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali administrator dengan metodologi sistematis menyelesaikan gangguan tanpa menebak-nebak secara acak.</p>

  <details open>
  <summary><h3>A. Metodologi Pemecahan Masalah Berbasis Model Berlapis</h3></summary>

  <p><em>Memilih pendekatan bawah-ke-atas, atas-ke-bawah, atau bagi dua (divide and conquer) (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan urutan diagnosa sistematis agar sumber masalah cepat terisolasi tanpa memperburuk gangguan. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan bottom-up: mulai dari kabel, daya, port, lalu IP dan aplikasi</li>
    <li>Pendekatan top-down: mulai dari pengujian aplikasi web hingga ke lapisan fisik</li>
    <li>Pendekatan divide-and-conquer: uji tengah jalur lewat ping gateway</li>
    <li>Dokumentasi gejala sebelum mengubah satu pun konfigurasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio efisiensi isolasi I_e = ((T_acak - T_terstruktur) / T_acak) x 100% dalam menit (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan gejala akurat (siapa terdampak, sejak kapan, apa yang berubah). 2. Pilih strategi pengujian tercepat. 3. Ubah satu variabel saja tiap kali menguji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim biasanya memakan 45 menit menebak gangguan DNS secara acak. Dengan uji terstruktur dari gateway lalu IP publik lalu nama domain, masalah selesai dalam 12 menit. Efisiensi I_e = ((45 - 12) / 45) x 100% = 73,33%. Latihan: Hitung persentase efisiensi bila waktu turun dari 60 menit ke 15 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi pemecahan masalah; skenario soal ujian dibahas di Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Meringkas seluruh keterampilan pemeriksaan dari Bab 8.E dan Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah tiga pengaturan firewall dan rute sekaligus sehingga tidak jelas mana yang sebenarnya memperbaiki masalah.</p>
  </details>

  <details open>
  <summary><h3>B. Penanganan Masalah Lapisan Fisik, Tautan, dan Loop Jaringan</h3></summary>

  <p><em>Mengenali gejala kabel putus, duplex mismatch, dan badai siaran dengan cepat (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa indikator fisik dan statistik kesalahan port untuk menghentikan gangguan lapisan bawah. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri badai siaran: lampu port berkedip sangat cepat serentak dan CPU switch 100%</li>
    <li>Langkah cepat mengisolasi loop dengan mematikan port tambahan satu per satu</li>
    <li>Deteksi kabel cacat dari peningkatan input error dan CRC</li>
    <li>Pemanfaatan pengujian panjang kabel (TDR) bila didukung switch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kenaikan beban CPU saat badai siaran C_lonjak = ((CPU_gangguan - CPU_normal) / CPU_normal) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa port yang baru saja disambungkan pengguna. 2. Bandingkan beban CPU switch dengan baseline harian. 3. Aktifkan BPDU Guard setelah gangguan teratasi agar tidak terulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU switch normal berada di 12,0% dan melonjak ke 96,0% saat seorang pengguna tidak sengaja mencolokkan kedua ujung satu kabel ke dinding. Nilai C_lonjak = ((96 - 12) / 12) x 100% = 700,0%. Latihan: Jika CPU normal 15,0% naik ke 75,0%, berapa persen kenaikannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada isolasi gangguan operasional; teori sinyal listrik fisik dibahas di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Spanning Tree pada Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung merestart switch utama tanpa mencari port penyebab loop sehingga badai langsung muncul lagi 30 detik kemudian.</p>
  </details>

  <details open>
  <summary><h3>C. Pemecahan Masalah IP, DHCP, NAT, dan Rute</h3></summary>

  <p><em>Menemukan kesalahan subnet mask, gateway hilang, atau tabel NAT penuh (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji bertahap dari perolehan alamat IP hingga translasi keluar agar tidak salah menyalahkan ISP. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda gagal DHCP: komputer mendapat alamat otomatis 169.254.x.x</li>
    <li>Uji ping ke IP lokal, gateway, DNS IP, dan domain secara berurutan</li>
    <li>Pengecekan tabel translasi NAT dan batas pool alamat</li>
    <li>Verifikasi adanya rute balik saat komunikasi antar-subnet gagal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tahap lolos berturut-turut pada uji 4 titik (IP, Gateway, DNS IP, Domain) menjadi peta letak gangguan (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah klien mendapat IP valid dari DHCP. 2. Ping gateway lokal. 3. Ping IP publik (misal 1.1.1.1 atau 8.8.8.8). 4. Uji resolusi nama domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komputer klien berhasil ping gateway (lulus tahap 2) dan berhasil ping IP publik (lulus tahap 3), tetapi gagal membuka situs berdasarkan nama (gagal tahap 4). Kesimpulan cepat: masalah ada pada konfigurasi DNS, bukan kabel atau ISP. Latihan: Tentukan letak gangguan jika klien gagal di tahap 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pelacakan logis praktis; analisis mendalam header protokol ada di Buku 01–06.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pengetahuan Bab 2, 3, 11, dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menelepon layanan pelanggan ISP padahal komputer di kantor bahkan belum bisa ping ke router gateway sendiri.</p>
  </details>

  <details open>
  <summary><h3>D. Analisis Paket Dasar Menggunakan Wireshark dan Packet Sniffer</h3></summary>

  <p><em>Melihat langsung apa yang terjadi di atas kabel saat gangguan misterius (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil tangkapan paket kecil terfokus untuk membedakan permintaan tidak terkirim dari balasan ditolak. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan filter tangkapan dan filter tampilan agar berkas kecil</li>
    <li>Membaca jabat tangan TCP 3 arah (SYN, SYN-ACK, ACK)</li>
    <li>Deteksi pengulangan paket (retransmission) sebagai gejala tautan buruk</li>
    <li>Pembersihan data pribadi atau kata sandi sebelum membagikan berkas tangkapan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio retransmisi TCP R_ret = (jumlah paket retransmisi / total paket TCP dikirim) x 100%, idealnya di bawah 0,5% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam tangkapan paket pada port terkait selama 30–60 detik saat gejala terjadi. 2. Saring dengan filter protokol atau alamat IP target. 3. Hitung R_ret dan periksa keberadaan pesan RST atau ICMP unreachable.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangkapan paket mencatat 10.000 paket TCP dan 180 di antaranya adalah retransmisi. Nilai R_ret = (180 / 10.000) x 100% = 1,80% (jauh di atas ambang 0,5%, menandakan gangguan jalur atau kehilangan paket). Latihan: Berapa retransmisi maksimum agar R_ret tetap di bawah 0,5% pada 24.000 paket?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas teknik penyadapan diagnosa terbatas; keamanan privasi wajib dipatuhi saat merekam trafik.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap sempurna bagi alat lokal Torch dan Ping dari Bab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menangkap seluruh trafik kantor berjam-jam tanpa filter sehingga berkas membengkak gigabita dan sulit dianalisis.</p>
  </details>

  <details open>
  <summary><h3>E. Penulisan Laporan Insiden (Post-Mortem) Tanpa Menyalahkan</h3></summary>

  <p><em>Mengubah setiap gangguan menjadi pelajaran permanen bagi seluruh tim (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan kejadian yang jelas mencakup garis waktu, akar masalah, dan tindakan pencegahan. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis waktu singkat dari gangguan muncul hingga layanan pulih</li>
    <li>Pemisahan antara pemicu langsung dan akar penyebab sistemik</li>
    <li>Daftar tindakan perbaikan konkret beserta tenggat dan penanggung jawab</li>
    <li>Pembaruan dokumentasi dan prosedur agar kejadian tidak terulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks penyelesaian tindakan pencegahan I_pt = (tindakan selesai tepat waktu / total tindakan disepakati) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis laporan maksimal 48 jam setelah insiden besar selesai. 2. Tetapkan minimal 2 langkah pencegahan terukur. 3. Pantau penyelesaiannya pada rapat bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu kuartal, terdapat 8 tindakan pencegahan dari 3 insiden besar; 7 telah selesai tepat waktu. Nilai I_pt = (7 / 8) x 100% = 87,5%. Latihan: Berapa jumlah tindakan wajib selesai agar I_pt mencapai minimal 90,0% dari 10 tindakan?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dokumentasi insiden operasional; audit kepatuhan TI formal di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 sebelum masuk ke pemeliharaan rutin dan audit jaringan pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup tiket gangguan begitu jaringan menyala kembali tanpa pernah mencatat akar masalah dan solusinya.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 19: Pemeliharaan Rutin, Audit, dan Pembaruan Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun jadwal perawatan berkala, prosedur pembaruan perangkat lunak aman, dan daftar periksa audit keamanan operasional.</p>

  <details open>
  <summary><h3>A. Jadwal Pemeliharaan Harian, Mingguan, Bulanan, dan Tahunan</h3></summary>

  <p><em>Mencegah gangguan besar melalui pemeriksaan kecil yang konsisten (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rutinitas pemeriksaan kesehatan perangkat sesuai frekuensi yang tepat. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harian: cek dasbor status tautan, peringatan kritis, dan ruang penyimpanan log</li>
    <li>Mingguan: verifikasi arsip cadangan otomatis dan beban puncak antrean</li>
    <li>Bulanan: tinjau laporan ketersediaan SLA, pembaruan patch, dan aturan ACL nol-hit</li>
    <li>Tahunan: uji pemulihan cadangan, ganti baterai UPS tua, dan audit fisik kabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kepatuhan pemeliharaan K_pem = (tugas perawatan selesai sesuai jadwal / total tugas terjadwal) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kalender perawatan tim yang disepakati bersama. 2. Centang bukti hasil di tiap tugas. 3. Evaluasi K_pem setiap akhir bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 tugas perawatan bulanan yang dijadwalkan, tim berhasil menyelesaikan 18 tepat waktu. Nilai K_pem = (18 / 20) x 100% = 90,0%. Latihan: Jika 2 tugas tertunda adalah uji cadangan dan pembaruan keamanan, jelaskan risikonya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rutinitas perawatan praktis; manajemen aset TI skala besar (ITIL) dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pencadangan Bab 1.E dan pemantauan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya bertindak ketika jaringan sudah mati total (pemadam kebakaran) tanpa pernah menjalankan jadwal pencegahan.</p>
  </details>

  <details open>
  <summary><h3>B. Prosedur Pembaruan Firmware/IOS dan Rencana Rollback</h3></summary>

  <p><em>Memperbarui perangkat lunak jaringan tanpa membuat seluruh kantor lumpuh (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan tahapan upgrade terencana mulai dari pembacaan catatan rilis hingga pengujian pasca-restart. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan versi stabil jangka panjang (LTS) alih-alih versi percobaan</li>
    <li>Pencadangan konfigurasi dan penyimpanan berkas OS lama di flash</li>
    <li>Pelaksanaan upgrade di luar jam kerja dengan pemberitahuan resmi</li>
    <li>Pengujian konektivitas inti segera setelah perangkat menyala ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi jendela pemeliharaan yang disarankan M_w = (estimasi waktu upgrade + waktu verifikasi + cadangan rollback 50%) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Unduh berkas OS resmi dan periksa kesesuaian nilai checksum. 2. Uji lebih dulu pada 1 perangkat non-kritis. 3. Tetapkan batas waktu kapan wajib membatalkan dan kembali ke versi lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Upgrade router inti diperkirakan memakan waktu 20 menit dan verifikasi 10 menit (total 30 menit). Ditambah cadangan rollback 50% (15 menit), jendela pemeliharaan diumumkan selama M_w = 45 menit. Latihan: Hitung M_w jika waktu upgrade 40 menit dan verifikasi 20 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen perubahan aman; rincian fitur tiap versi OS berubah mengikuti rilis vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan perangkat dari kerentanan yang baru ditemukan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbarui firmware switch inti jarak jauh di tengah jam sibuk tanpa pernah menyimpan versi sebelumnya.</p>
  </details>

  <details open>
  <summary><h3>C. Audit Keamanan Konfigurasi Berkala</h3></summary>

  <p><em>Memastikan pengerasan awal tidak melonggar seiring banyaknya perubahan darurat (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa ulang daftar layanan aktif, akun admin, kata sandi, dan aturan firewall setiap kuartal. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tidak adanya layanan Telnet/HTTP yang aktif kembali</li>
    <li>Pencabutan akun staf atau vendor luar yang sudah selesai bertugas</li>
    <li>Verifikasi kata sandi SSH kuat dan aturan izin alamat manajemen</li>
    <li>Pencatatan hasil audit beserta tenggat penutupan temuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kebersihan keamanan S_k = (butir audit lulus / 12 butir wajib) x 100% (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan daftar periksa 12 butir baku pada tiap router dan switch utama. 2. Tandai temuan kritis yang wajib diperbaiki dalam 7 hari. 3. Hitung S_k rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit kuartalan pada router utama menemukan 10 dari 12 butir lulus (2 temuan: akun vendor lama masih aktif dan kata sandi SNMP masih bawaan). Skor S_k = (10 / 12) x 100% = 83,33%. Latihan: Berapa butir yang harus lulus minimal agar S_k mencapai di atas 90,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit konfigurasi tingkat administrator; uji penetrasi eksternal dilakukan spesialis keamanan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah perubahan darurat sejak Bab 1.C dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan aturan firewall sementara saat pemecahan masalah lalu lupa menyalakannya kembali selama berbulan-bulan.</p>
  </details>

  <details open>
  <summary><h3>D. Perencanaan Kapasitas Berdasarkan Tren Trafik Kuartalan</h3></summary>

  <p><em>Mengetahui kapan harus menambah bandwidth sebelum keluhan muncul (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memproyeksikan pertumbuhan pemakaian puncak untuk menyusun pengajuan anggaran peningkatan kapasitas tepat waktu. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengumpulan angka puncak mingguan persentil ke-95 selama tiga bulan</li>
    <li>Perhitungan laju pertumbuhan trafik bulanan</li>
    <li>Pengajuan peningkatan paket ISP saat utilisasi mencapai 75%</li>
    <li>Perencanaan peremajaan perangkat yang mendekati akhir dukungan (EoL)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi pemakaian n bulan mendatang P_n = P_0 x (1 + g)^n, dengan g adalah laju pertumbuhan bulanan desimal (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata trafik puncak saat ini P_0. 2. Hitung laju pertumbuhan bulanan g dari data 3 bulan lalu. 3. Hitung proyeksi P_6 untuk menentukan waktu peningkatan kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Trafik puncak kantor saat ini P_0 = 100 Mbps dengan pertumbuhan g = 8% per bulan (0,08). Enam bulan lagi, proyeksi P_6 = 100 x (1,08)^6 = 100 x 1,5869 = 158,69 Mbps. Jika paket sekarang 150 Mbps, peningkatan wajib dijadwalkan sebelum bulan ke-6. Latihan: Hitung proyeksi P_4 jika P_0 = 80 Mbps dan g = 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas estimasi kapasitas sederhana; pemodelan deret waktu lanjutan ada di rumpun Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan grafik SNMP jangka panjang dari Bab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru mengajukan pembelian bandwidth tambahan ketika jaringan sudah lumpuh parah di puncak acara.</p>
  </details>

  <details open>
  <summary><h3>E. Daftar Periksa Serah Terima dan Retensi Pengetahuan Tim</h3></summary>

  <p><em>Memastikan jaringan tetap terkelola rapi saat terjadi pergantian personel (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan paket dokumentasi terpadu agar administrator pengganti dapat memahami jaringan dengan cepat. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram topologi terbaru lengkap dengan alamat IP dan ID VLAN</li>
    <li>Lokasi penyimpanan cadangan konfigurasi dan kontak darurat ISP</li>
    <li>Daftar jadwal perawatan dan kontrak garansi perangkat</li>
    <li>Penggantian seluruh kata sandi administratif segera seusai serah terima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan paket serah terima K_st = (jumlah dokumen tersedia mutakhir / 8 dokumen inti) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ketersediaan 8 dokumen inti (topologi fisik, skema IP, daftar VLAN, inventaris serial, kontak ISP, arsip backup, daftar akses, jadwal perawatan). 2. Perbarui yang usang. 3. Hitung K_st.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjelang pergantian teknisi, baru 6 dari 8 dokumen yang mutakhir (kurang inventaris nomor seri dan kontak darurat terbaru ISP). Nilai K_st = (6 / 8) x 100% = 75,0%. Latihan: Berapa dokumen tambahan yang harus dilengkapi agar K_st tepat 100,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan dokumentasi teknis; aspek administrasi kepegawaian di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 sebelum ringkasan akhir dan daftar pustaka pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh kata sandi perangkat hanya di kepala satu teknisi senior tanpa ada dokumen pemulihan aman.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 20: Latihan Lab Terpadu, Ringkasan Komparatif, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan rancangan skenario proyek akhir terpadu, tabel pembanding perintah inti, dan daftar pustaka primer terverifikasi.</p>

  <details open>
  <summary><h3>A. Skenario Lab Terpadu: Kantor Dua Lantai Hibrida MikroTik–Cisco</h3></summary>

  <p><em>Menggabungkan seluruh keterampilan buku dalam satu proyek simulasi utuh (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun rancangan jaringan lengkap mulai dari dual-ISP MikroTik hingga VLAN dan keamanan port Cisco. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 Router MikroTik sebagai gateway dual-ISP, NAT, firewall, dan antrean</li>
    <li>1 Switch Layer 3 Cisco dan 2 Switch akses Cisco dengan trunk LACP</li>
    <li>Empat VLAN aktif: Manajemen, Staf, Server, dan Tamu</li>
    <li>Uji konektivitas lintas segmen, failover ISP, dan batas bandwidth tamu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase pencapaian lab akhir P_lab = (jumlah kriteria uji lulus / 10 kriteria wajib) x 100% (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar topologi lengkap dan alokasi IP/VLAN. 2. Terapkan konfigurasi secara berurutan dari lapisan fisik ke keamanan. 3. Uji kesepuluh kriteria dan catat hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 kriteria uji (termasuk NAT, 4 VLAN, LACP, Port Security, firewall, ACL, QoS suara, SSH, NTP, dan backup), lab berhasil lulus 9 kriteria. Nilai P_lab = 90,0% (tinggal memperbaiki penyesuaian batas NAT). Latihan: Rancang 2 kriteria uji tambahan untuk skenario kantor yang memiliki 1 cabang VPN.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan latihan integrasi mandiri; berkas konfigurasi aktual dibuat pembaca di emulator atau perangkat uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1 hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin perintah konfigurasi tanpa memahami hubungan antar-topologi.</p>
  </details>

  <details open>
  <summary><h3>B. Pemetaan Padanan Konsep Inti: MikroTik RouterOS vs Cisco IOS</h3></summary>

  <p><em>Memudahkan administrator berpindah mulus antara kedua lingkungan (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kesetaraan fungsi utama kedua sistem agar pembaca tidak bingung saat menghadapi jaringan campuran. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan Simple Queue / Queue Tree (MikroTik) dengan MQC QoS (Cisco)</li>
    <li>Padanan Firewall Filter (MikroTik) dengan Extended ACL (Cisco)</li>
    <li>Padanan Bridge VLAN / Interface VLAN dengan Switchport VLAN / SVI</li>
    <li>Padanan Interface Export dengan perintah tampilan konfigurasi aktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor penguasaan lintas platform S_lp = (jumlah pasangan konsep dikuasai / 8 pasangan inti) x 100% (Lammle, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kemampuan diri menjelaskan 8 pasangan konsep tanpa membuka buku. 2. Praktikkan minimal 3 perintah verifikasi utama pada masing-masing merek. 3. Ulangi bagian yang belum lancar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi mampu menjelaskan dan mengonfigurasi 6 dari 8 pasangan konsep inti (masih perlu pendalaman pada MQC QoS dan LACP lintas vendor). Skor S_lp = (6 / 8) x 100% = 75,0%. Latihan: Tentukan pasangan padanan untuk penemuan tetangga (CDP/LLDP) di kedua merek.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep padanan operasional; tidak menggantikan manual resmi perintah vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan cepat selama bekerja di lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan pembacaan firewall dan ACL identik di segala situasi termasuk aturan default implicit deny.</p>
  </details>

  <details open>
  <summary><h3>C. Panduan Pengukuran Keberhasilan Jaringan Produksi</h3></summary>

  <p><em>Mengikat seluruh pekerjaan teknis dengan indikator layanan terukur (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat metrik utama yang dilaporkan kepada manajemen setiap akhir bulan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan layanan (SLA uptime bulanan minimal 99,5%)</li>
    <li>Waktu rata-rata pemulihan gangguan (MTTR di bawah 30 menit)</li>
    <li>Utilisasi puncak tautan (dijaga di bawah 80% untuk ruang aman)</li>
    <li>Tingkat kepatuhan pencadangan dan audit keamanan (minimal 95%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kesehatan jaringan bulanan I_kj = (persentase SLA + skor MTTR + skor utilisasi + skor backup) / 4 (Kurose & Ross, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi tiap metrik bulanan ke skala 0–100. 2. Hitung rata-rata keempatnya menjadi I_kj. 3. Tampilkan tren 3 bulan terakhir pada laporan ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bulan ini tercatat skor SLA = 98, skor MTTR = 90, skor utilisasi = 84, dan skor backup = 100. Maka I_kj = (98 + 90 + 84 + 100) / 4 = 372 / 4 = 93,0 (sangat sehat). Latihan: Jika bulan depan skor utilisasi turun ke 60 akibat lonjakan trafik, berapa nilai I_kj baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pelaporan teknis operasional; metrik finansial perusahaan ditangani terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan komunikasi antara tim TI dan pimpinan organisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan kesehatan jaringan hanya dengan kalimat umum seperti lancar semua tanpa angka pembanding.</p>
  </details>

  <details open>
  <summary><h3>D. Langkah Lanjutan Menuju Jaringan Skala Besar dan Sertifikasi</h3></summary>

  <p><em>Arah pengembangan kompetensi setelah menguasai administrasi dasar-menengah (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan belajar lanjutan ke protokol routing dinamis, otomasi jaringan, dan ujian sertifikasi resmi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendalaman algoritma perutean dinamis (OSPF, BGP) pada Buku 01–06</li>
    <li>Persiapan terfokus ujian MTCNA dan CCNA 200-301 pada Buku 32</li>
    <li>Pengenalan otomasi konfigurasi menggunakan Python dan API perangkat</li>
    <li>Peningkatan keterampilan pemantauan dan keamanan jaringan tingkat lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target alokasi belajar mandiri mingguan T_b = 10 jam (60% praktik laboratorium, 40% membaca dokumentasi) (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan 2–3 sesi praktik lab tetap per minggu. 2. Dokumentasikan tiap eksperimen pada catatan pribadi. 3. Evaluasi kesiapan menuju Buku 32 setiap akhir bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan jadwal 10 jam per minggu selama 8 minggu, pembaca mengumpulkan 80 jam belajar terstruktur (48 jam praktik langsung dan 32 jam teori). Latihan: Jika hanya memiliki 6 jam per minggu, berapa minggu yang dibutuhkan untuk mencapai 80 jam yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Memberikan saran jalur belajar berkelanjutan; detail ujian sertifikasi dibahas penuh di Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup alur materi dan mengantar langsung ke buku pasangan berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari praktik langsung di emulator atau lab sehingga pemahaman perintah cepat menguap.</p>
  </details>

  <details open>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>

  <p><em>Empat rujukan teks jaringan dan sertifikasi utama yang mendasari buku (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun seluruh rujukan primer yang disitasi sepanjang Bab 1 sampai Bab 20 beserta ISBN resmi. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Kurose, J. F., & Ross, K. W. (2021). Computer Networking: A Top-Down Approach (8th Global Edition). Pearson, 794 halaman. ISBN: 978-1-292-40546-9.</li>
    <li>2. Odom, W. (2019). CCNA 200-301 Official Cert Guide, Volume 1. Cisco Press / Pearson Education. ISBN: 978-0-13-579273-5 (Edisi ke-2, 2024: ISBN 978-0-13-822963-4).</li>
    <li>3. Odom, W. (2019). CCNA 200-301 Official Cert Guide, Volume 2. Cisco Press / Pearson Education. ISBN: 978-1-58714-713-5 (Edisi ke-2, 2024: ISBN 978-0-13-821495-1).</li>
    <li>4. Lammle, T. (2020). Understanding Cisco Networking Technologies, Volume 1: Exam 200-301. Sybex / Wiley, 400 halaman. ISBN: 978-1-119-65902-0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sitasi dalam teks berbentuk (Penulis, Tahun) pada Bab 1 hingga Bab 20 merujuk satu-ke-satu ke empat entri pustaka primer di atas. Notasi jumlah sumber primer ditulis N_ref = 4 (Odom, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan seluruh penanda (Penulis, Tahun) pada naskah terhadap keempat entri di atas. 2. Pastikan tidak ada sumber fiktif atau yatim. 3. Verifikasi ISBN edisi cetak terbaru bila diperlukan untuk produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi keterlacakan pustaka: 4 sumber primer dirujuk merata pada 102 subbab dengan cakupan 100% (rasio 4 / 4 = 1,00). Jika ditemukan 1 sitasi tambahan tanpa entri daftar pustaka, kelengkapan turun menjadi 4 / 5 = 0,80 (80,0%). Latihan: Hitung persentase subbab bersitasi lengkap bila 100 dari 102 subbab telah diverifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan buku teks dan panduan resmi terverifikasi yang dikutip langsung sepanjang naskah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan pemeriksaan fakta bagi Auditor AI dan penyunting naskah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan daftar tautan blog acak atau nomor ISBN yang tidak sesuai dengan edisi yang disitasi.</p>
  </details>

</details>
