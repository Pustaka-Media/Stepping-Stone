<h1>Blueprint Buku 32 — Sertifikasi Jaringan: CCNA dan MTCNA</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Sertifikasi (CCNA: 200-301, MTCNA; topologi, konfigurasi, troubleshooting; aplikasi: karier network engineer); aplikasi di Indonesia (kominfo, ISP). TIDAK membahas administrasi praktis (dibahas di Buku 31).</p>

<details open>
<summary><h2>Bab 1: Peta Sertifikasi Jaringan: CCNA 200-301 dan MTCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan struktur ujian, bobot domain resmi, persyaratan kelulusan, serta jalur karier sertifikasi Cisco CCNA 200-301 dan MikroTik MTCNA.</p>

  <details open>
  <summary><h3>A. Arsitektur Ujian Cisco CCNA 200-301 dan Bobot Domain</h3></summary>

  <p><em>Pemetaan enam domain utama CCNA beserta alokasi waktu ujian (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan proporsi enam domain ujian CCNA 200-301 dan implikasinya terhadap strategi belajar berbatas waktu. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 6 domain: Network Fundamentals (20%), Network Access (20%), IP Connectivity (25%), IP Services (10%), Security Fundamentals (15%), Automation (10%)</li>
    <li>Durasi ujian 120 menit dengan format pilihan ganda, drag-and-drop, dan simlet</li>
    <li>Strategi alokasi jam belajar proporsional terhadap bobot skor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot domain w_i menyatakan persentase soal yang berasal dari domain ke-i pada bank soal ujian dengan total 100%; nilai batas lulus Cisco menggunakan skala skor 300–1.000 dengan ambang umum sekitar 825. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung target jam belajar per domain dengan T_i = T_total x (w_i / 100). Perkirakan waktu rata-rata per butir soal melalui t_soal = T_ujian / N_soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan total belajar 120 jam, domain IP Connectivity (25%) memperoleh 120 x 0,25 = 30 jam, sedangkan Security Fundamentals (15%) memperoleh 120 x 0,15 = 18 jam. Jika ujian berdurasi 120 menit berisi 100 soal, anggaran rata-rata adalah 120 / 100 = 1,2 menit atau 72 detik per soal. Latihan: Tentukan jam belajar tiap domain bila total waktu persiapan adalah 90 jam dan hitung waktu per soal jika ujian berisi 105 butir.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pemetaan kurikulum ujian CCNA 200-301; tidak membahas konfigurasi operasional harian ISP (dibahas pada Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi penjadwalan studi bagi Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi waktu belajar sama rata untuk semua domain sehingga mengorbankan IP Connectivity yang berbobot paling tinggi.</p>

  </details>

  <details open>
  <summary><h3>B. Struktur Ujian MikroTik MTCNA dan Prasyarat Kelulusan</h3></summary>

  <p><em>Komposisi modul ujian daring MTCNA dan aturan skor minimum 60% (MikroTik, 2026)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan sembilan modul resmi MTCNA, durasi 60 menit, dan ambang kelulusan sertifikasi MikroTik tingkat dasar. (MikroTik, 2026)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modul ujian: Pengantar, DHCP, Bridge, Routing, Wireless, Firewall, QoS, Tunnel, Misc</li>
    <li>Ambang lulus 60% untuk sertifikat resmi dan 75% untuk syarat instruktur</li>
    <li>Kebijakan masa berlaku sertifikat 3 tahun dan aturan remedial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor persentase ujian S dinyatakan sebagai S = (B / N) x 100% dengan B adalah jumlah jawaban benar dan N adalah total butir soal ujian MTCNA (umumnya 25 soal). (MikroTik, 2026)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi jumlah soal aktif pada sesi ujian resmi. 2. Hitung batas minimum jawaban benar B_min = ceil(0,60 x N). 3. Selesaikan soal konseptual sebelum menghitung subnetting atau urutan rule.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ujian MTCNA berisi 25 soal berdurasi 60 menit, batas lulus 60% menuntut minimal 0,60 x 25 = 15 jawaban benar, sedangkan batas 75% menuntut ceil(0,75 x 25) = 19 jawaban benar. Waktu rata-rata per soal adalah 60 / 25 = 2,4 menit atau 144 detik. Latihan: Bila sebuah simulasi MTCNA berisi 30 soal dengan target pribadi 80%, berapa minimal soal yang harus dijawab benar?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada persyaratan dan struktur ujian MTCNA; tidak mencakup modul lanjut seperti MTCRE atau MTCSE.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan fokus pendalaman materi RouterOS pada Bab 12 hingga Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira soal MTCNA hanya menguji hafalan menu WinBox tanpa memahami urutan pemrosesan paket.</p>

  </details>

  <details open>
  <summary><h3>C. Perbandingan Kompetensi CCNA dan MTCNA bagi Network Engineer</h3></summary>

  <p><em>Analisis irisan teori, ekosistem vendor, dan kebutuhan pasar kerja (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan cakupan konsep inti dan posisi pasar sertifikasi CCNA versus MTCNA bagi calon teknisi jaringan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fokus: enterprise multi-cabang Cisco vs ISP dan UKM MikroTik</li>
    <li>Kompetensi irisan: model OSI, TCP/IP, subnetting, VLAN, dan NAT</li>
    <li>Strategi mengambil MTCNA terlebih dahulu atau paralel dengan CCNA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks irisan materi J diukur sebagai perbandingan jumlah topik bersama terhadap gabungan topik kedua silabus: J = |A irisan B| / |A gabungan B|. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan topik inti masing-masing silabus ke dalam matriks kompetensi. 2. Kelompokkan topik fundamental yang dapat dipelajari sekali untuk kedua ujian. 3. Pisahkan sintaks perintah spesifik vendor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan dari 40 topik gabungan kedua silabus, terdapat 16 topik irisan (subnetting, ARP, DHCP, NAT, static route, firewall dasar). Nilai indeks irisan adalah J = 16 / 40 = 0,40 atau 40%. Artinya, peserta yang menguasai 16 topik inti sudah memangkas 40% beban konsep saat berpindah dari MTCNA ke CCNA. Latihan: Jika jumlah topik irisan menjadi 20 dari 50 topik gabungan, hitung efisiensi penghematan topik dalam persen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi gaji atau kontrak kerja perusahaan telekomunikasi secara hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konteks jalur karier dan peta kompetensi industri pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kelulusan MTCNA otomatis menjamin kesiapan menghadapi sintaks CLI Cisco IOS di ujian CCNA.</p>

  </details>

  <details open>
  <summary><h3>D. Ekosistem Regulasi, SKKNI, dan Kebutuhan ISP di Indonesia</h3></summary>

  <p><em>Keterkaitan sertifikasi vendor dengan standar kompetensi nasional (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kompetensi CCNA dan MTCNA dengan kebutuhan tenaga jaringan tersertifikasi pada ISP, kampus, dan lembaga di Indonesia. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengakuan CCNA dan MTCNA pada tender proyek infrastruktur serta NOC ISP lokal</li>
    <li>Penyelarasan materi ujian dengan unit kompetensi SKKNI bidang jaringan komputer</li>
    <li>Peran Kominfo dan asosiasi penyedia jasa internet dalam peningkatan SDM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesiapan staf tersertifikasi R_s dihitung sebagai R_s = (N_cert / N_total) x 100%, dengan N_cert jumlah teknisi bersertifikat aktif dan N_total seluruh teknisi operasional. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi jumlah teknisi yang wajib memiliki sertifikat aktif. 2. Jadwalkan perpanjangan sebelum masa berlaku 3 tahun berakhir. 3. Arsipkan nomor lisensi resmi untuk verifikasi audit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah NOC ISP regional mempekerjakan 20 teknisi dengan target kepatuhan sertifikasi minimal 65%. Jika saat ini baru 9 teknisi yang memegang sertifikat aktif, rasio awal adalah (9 / 20) x 100% = 45%, sehingga dibutuhkan tambahan ceil(0,65 x 20) - 9 = 13 - 9 = 4 teknisi tersertifikasi. Latihan: Hitung tambahan teknisi bersertifikat untuk tim berjumlah 32 orang agar rasio naik dari 37,5% menjadi 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan prosedur hukum pendaftaran izin penyelenggaraan ISP di kementerian.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada strategi karier dan sertifikasi lanjutan di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda perpanjangan sertifikat hingga kedaluwarsa sehingga harus mengulang seluruh ujian dari awal.</p>

  </details>

  <details open>
  <summary><h3>E. Merancang Jadwal Persiapan dan Laboratorium Latihan</h3></summary>

  <p><em>Konstruksi rencana belajar terukur menggunakan simulator dan emulator (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalender persiapan berbasis target mingguan dan memilih lingkungan lab (Packet Tracer, GNS3, CHR). (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan Cisco Packet Tracer, EVE-NG, dan MikroTik Cloud Hosted Router (CHR)</li>
    <li>Target mingguan gabungan bacaan, lab konfigurasi, dan latihan soal</li>
    <li>Pencatatan error log pribadi sebagai bank revisi cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban belajar mingguan B_m dihitung dari total jam persiapan T_total dibagi jumlah minggu M: B_m = T_total / M, dengan porsi lab sebesar p_lab x B_m. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tanggal target ujian untuk menetapkan M. 2. Bagi porsi 40% teori, 40% lab, dan 20% simulasi soal. 3. Evaluasi skor latihan setiap akhir pekan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk persiapan 100 jam dalam 10 minggu, beban mingguan adalah 100 / 10 = 10 jam/minggu. Dengan komposisi 40% teori, 40% lab, dan 20% soal, tiap minggu terdiri atas 4 jam teori, 4 jam lab, dan 2 jam tryout. Latihan: Susun alokasi jam teori, lab, dan soal per minggu untuk target 84 jam dalam 6 minggu dengan porsi lab 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya merancang lingkungan belajar pribadi; tidak membahas pembangunan lab fisik skala kampus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan eksekusi praktis untuk seluruh latihan topologi pada Bab 2 hingga Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca buku teks tanpa menyentuh CLI dan topologi simulasi sehingga panik saat menghadapi soal lab.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 2: Model Referensi OSI, TCP/IP, dan Enkapsulasi Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah alur enkapsulasi protokol lapis demi lapis yang kerap muncul pada soal analisis paket dan pemecahan masalah CCNA maupun MTCNA.</p>

  <details open>
  <summary><h3>A. Pemetaan Lapisan OSI dan Arsitektur TCP/IP</h3></summary>

  <p><em>Korelasi tujuh lapisan OSI dengan empat lapisan operasional TCP/IP (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan protokol, PDU, dan perangkat jaringan pada setiap lapisan model OSI serta padanannya pada TCP/IP. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Layer 1 hingga Layer 7 dan unit data (bit, frame, paket, segmen, data)</li>
    <li>Posisi perangkat: hub/repeater, switch L2, router/switch L3, firewall</li>
    <li>Pola soal jebakan terkait lapisan DHCP, ARP, dan ICMP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protocol Data Unit (PDU) adalah nama paket data pada lapisan tertentu: segmen (Layer 4), paket (Layer 3), frame (Layer 2), dan bit (Layer 1). (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis alamat yang dibaca perangkat (MAC vs IP vs port). 2. Petakan protokol ke lapisan sesuai fungsinya. 3. Periksa batas domain broadcast dan collision.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah header aplikasi membawa payload 1.000 byte, lalu ditambah header TCP 20 byte, header IPv4 20 byte, serta header dan trailer Ethernet 18 byte, maka ukuran frame total adalah 1.000 + 20 + 20 + 18 = 1.058 byte. Efisiensi muatan aplikasi adalah (1.000 / 1.058) x 100% = 94,52%. Latihan: Hitung ukuran frame total dan efisiensi jika payload turun menjadi 200 byte dengan overhead yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ASIC perangkat keras switch secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman header Ethernet dan IP pada Bab 3 serta Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan ARP di Layer 3 murni tanpa menyadari bahwa frame ARP berjalan langsung di atas header Ethernet Layer 2.</p>

  </details>

  <details open>
  <summary><h3>B. Proses Enkapsulasi, Dekapsulasi, dan Overhead Header</h3></summary>

  <p><em>Perhitungan MTU, MSS, dan efisiensi transmisi data (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran MTU, MSS, dan dampak penambahan tag VLAN atau enkapsulasi tunnel terhadap efisiensi tautan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara payload TCP, header IPv4/IPv6, dan MTU Ethernet 1.500 byte</li>
    <li>Penambahan tag 802.1Q (4 byte) dan PPPoE (8 byte)</li>
    <li>Penyebab fragmentasi paket saat melintasi tunnel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maximum Segment Size (MSS) didefinisikan sebagai MSS = MTU - H_IP - H_TCP, dengan H_IP = 20 byte (IPv4 standar) atau 40 byte (IPv6) dan H_TCP = 20 byte. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan MTU tautan terkecil pada jalur (path MTU). 2. Kurangi header IP, header TCP, dan overhead tunnel bila ada. 3. Terapkan nilai MSS clamping yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan PPPoE standar dengan MTU 1.492 byte di atas IPv4 dan TCP tanpa opsi, nilai MSS maksimum adalah 1.492 - 20 - 20 = 1.452 byte. Jika payload aplikasi sebesar 14.520 byte dikirim, jumlah segmen TCP penuh yang diperlukan adalah 14.520 / 1.452 = 10 segmen. Latihan: Hitung MSS maksimum dan jumlah segmen untuk mengirim 12.000 byte pada tautan IPv6 dengan MTU 1.280 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi MTU jumbo frame pada storage area network (SAN).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemecahan masalah tunnel VPN dan PPPoE pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai MTU dengan MSS sehingga menyebabkan paket berukuran besar terfragmentasi atau dibuang di jalur VPN.</p>

  </details>

  <details open>
  <summary><h3>C. Karakteristik TCP versus UDP dalam Soal Ujian</h3></summary>

  <p><em>Mekanisme handshake, nomor urut, acknowledgement, dan kontrol aliran (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku TCP yang berorientasi koneksi dan UDP yang tanpa koneksi beserta pasangan nomor port pentingnya. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Three-way handshake (SYN, SYN-ACK, ACK) dan penghentian sesi (FIN)</li>
    <li>Windowing, acknowledgement number, dan retransmisi</li>
    <li>Pasangan protokol dan port: HTTP (80), HTTPS (443), SSH (22), DNS (53), DHCP (67/68), SNMP (161/162)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika host mengirim segmen berukuran L byte dengan Sequence Number awal Seq, maka Acknowledgement Number balasan yang diharapkan adalah Ack = Seq + L. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bendera TCP pada cuplikan paket ujian. 2. Jumlahkan nilai Seq dan panjang payload segmen terakhir. 3. Pastikan apakah protokol memakai TCP, UDP, atau keduanya (seperti DNS).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah server menerima segmen TCP dengan Seq = 4.200 dan payload 1.460 byte, disusul segmen kedua dengan Seq = 5.660 dan payload 1.460 byte. Nilai Ack kumulatif yang dikirim server adalah 5.660 + 1.460 = 7.120. Latihan: Hitung nilai Ack yang dikirim bila segmen awal memiliki Seq = 12.500 dengan tiga segmen berurutan masing-masing 1.200 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan dinamika kendali kemacetan TCP CUBIC atau BBR.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam penulisan Access Control List (ACL) di Bab 11 dan Firewall Filter di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap DNS hanya menggunakan UDP 53 dan mengabaikan TCP 53 untuk transfer zona atau respons di atas 512 byte.</p>

  </details>

  <details open>
  <summary><h3>D. Domain Broadcast, Domain Collision, dan Perilaku Perangkat</h3></summary>

  <p><em>Analisis isolasi domain pada hub, switch, dan router (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah domain broadcast dan domain collision pada gambar topologi ujian sertifikasi. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap port switch membentuk satu domain collision terpisah</li>
    <li>Setiap port router atau interface VLAN membatasi satu domain broadcast</li>
    <li>Dampak ukuran domain broadcast terhadap kinerja host</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada topologi murni switch dan router, jumlah domain broadcast sama dengan jumlah segmen Layer 3 (interface router atau VLAN aktif yang tidak saling terhubung di L2). (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai semua port router yang terhubung ke jaringan LAN. 2. Hitung setiap kelompok switch yang terhubung ke satu port router sebagai satu domain broadcast. 3. Hitung tiap tautan point-to-point switch atau router sebagai satu domain collision.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router memiliki 3 interface LAN aktif: Interface A terhubung ke switch 24 port berisi 15 PC, Interface B ke switch 12 port berisi 8 PC, dan Interface C ke hub 8 port berisi 5 PC. Jumlah domain broadcast adalah 3. Jumlah domain collision adalah 15 (tautan PC di A) + 8 (tautan PC di B) + 1 (tautan router-ke-switch A) + 1 (router-ke-switch B) + 1 (seluruh segmen hub di C) = 26. Latihan: Hitung jumlah domain broadcast dan collision jika hub di Interface C diganti switch 8 port penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan probabilitas tabrakan CSMA/CD Ethernet lawas.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan segmentasi VLAN pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung setiap port hub sebagai domain collision terpisah padahal seluruh port hub berbagi satu domain collision.</p>

  </details>

  <details open>
  <summary><h3>E. Alur ARP, MAC Learning, dan Perubahan Header Antar-Hop</h3></summary>

  <p><em>Pelacakan alamat sumber dan tujuan dari PC pengirim hingga server (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak alamat IP dan MAC mana yang tetap serta mana yang berubah setiap kali paket melewati router. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alamat IP sumber dan tujuan tetap (tanpa NAT) sepanjang perjalanan ujung-ke-ujung</li>
    <li>Alamat MAC sumber dan tujuan selalu ditulis ulang pada setiap hop router</li>
    <li>Mekanisme broadcast ARP Request dan unicast ARP Reply</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan berisi H hop router antara sumber dan tujuan, terdapat H + 1 pasangan alamat MAC sumber-tujuan yang berbeda sepanjang lintasan. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah IP tujuan berada di subnet lokal atau jarak jauh. 2. Jika jarak jauh, gunakan MAC default gateway sebagai MAC tujuan frame pertama. 3. Ubah pasangan MAC setiap kali melewati router, pertahankan IP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paket dikirim dari PC1 melewati 4 router menuju Server Web di subnet lain. Sepanjang perjalanan tanpa NAT, jumlah pasangan alamat IP sumber-tujuan adalah 1, sedangkan jumlah pergantian frame Ethernet (pasangan MAC) adalah 4 + 1 = 5 segmen frame. Latihan: Jika paket melintasi 2 router dan 3 switch Layer 2 transparan, berapa kali header MAC dan header IP berubah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup Proxy ARP atau Gratuitous ARP untuk skenario cluster HA.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis pelacakan frame dan tabel ARP saat menjawab soal routing di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti IP tujuan dengan IP default gateway saat paket dikirim keluar subnet lokal.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 3: Pengalamatan IPv4, Subnetting, dan VLSM untuk Ujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kecepatan dan akurasi hitung biner, CIDR, FLSM, VLSM, serta supernetting tanpa kalkulator yang wajib dikuasai peserta CCNA dan MTCNA.</p>

  <details open>
  <summary><h3>A. Konversi Biner-Desimal dan Anatomi Kelas Alamat IPv4</h3></summary>

  <p><em>Teknik konversi cepat menggunakan tabel bobot pangkat dua (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi oktet desimal ke biner 8-bit dan mengenali rentang alamat privat RFC 1918 serta loopback. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai bobot bit: 128, 64, 32, 16, 8, 4, 2, 1</li>
    <li>Rentang alamat privat: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16</li>
    <li>Alamat khusus: APIPA 169.254.0.0/16 dan loopback 127.0.0.0/8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah oktet biner b_7 b_6 ... b_0 memiliki nilai desimal D = jumlah b_k x 2^k untuk k dari 0 sampai 7. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangi nilai desimal dengan bobot pangkat dua terbesar yang lebih kecil atau sama. 2. Tulis bit 1 pada posisi yang dipakai dan 0 pada sisanya. 3. Periksa kembali penjumlahan bobot aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengonversi angka 198 ke biner: 198 - 128 = 70 (bit 1), 70 - 64 = 6 (bit 1), 32 dan 16 dan 8 dilewati (0, 0, 0), 6 - 4 = 2 (bit 1), 2 - 2 = 0 (bit 1), sisa 0 (bit 0). Hasilnya adalah 11000110. Latihan: Konversikan 219 dan 172 ke format biner 8-bit lalu verifikasi jumlah bobotnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah panjang pengalokasian IPv4 kelas penuh oleh IANA.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat kecepatan hitung untuk subbab subnetting 3.B hingga 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengenali batas atas kelas privat 172.16.0.0/12 sebagai 172.32.255.255 padahal batasnya adalah 172.31.255.255.</p>

  </details>

  <details open>
  <summary><h3>B. Menghitung Network ID, Broadcast, dan Host Aktif dengan Cepat</h3></summary>

  <p><em>Metode magic number untuk menyelesaikan soal prefix di bawah 30 detik (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan alamat jaringan, broadcast, dan rentang host valid untuk sembarang kombinasi IP dan prefix CIDR. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi oktet menarik tempat batas prefix jatuh</li>
    <li>Perhitungan block size atau magic number: 256 - nilai oktet mask</li>
    <li>Jumlah host usable: 2^h - 2 dengan h = 32 - prefix</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prefix /p dengan jumlah bit host h = 32 - p, total alamat adalah A = 2^h dan host yang dapat dipakai adalah H = 2^h - 2 (kecuali /31 dan /32). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan oktet tempat prefix berada. 2. Hitung block size m = 256 - mask_oktet. 3. Cari kelipatan m terbesar yang <= nilai IP pada oktet tersebut sebagai Network ID.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan 192.168.45.138/26. Mask oktet ke-4 adalah 192, sehingga block size m = 256 - 192 = 64. Kelipatan 64 terdekat di bawah 138 adalah 128. Maka Network ID = 192.168.45.128, Broadcast = 192.168.45.191, rentang host = 192.168.45.129 hingga 192.168.45.190, dan jumlah host usable = 2^6 - 2 = 62. Latihan: Tentukan Network ID, Broadcast, dan host usable dari 10.24.100.75/21.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik IP unnumbered pada antarmuka serial lawas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai berulang dalam soal routing table longest-match pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 1 dari broadcast yang keliru saat menyeberang batas oktet ketiga, misalnya menuliskan .255 menjadi .256.</p>

  </details>

  <details open>
  <summary><h3>C. Desain VLSM untuk Topologi Multi-Cabang</h3></summary>

  <p><em>Pengalokasian subnet dari kebutuhan host terbesar hingga terkecil (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun skema pengalamatan VLSM tanpa tumpang tindih untuk skenario kantor cabang dan tautan point-to-point. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan kebutuhan subnet dari host terbanyak ke paling sedikit</li>
    <li>Alokasikan blok /30 untuk tautan antar-router point-to-point</li>
    <li>Cek ruang alamat tersisa untuk ekspansi masa depan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kebutuhan N_req host valid, pilih h terkecil sehingga 2^h - 2 >= N_req, lalu gunakan prefix /p dengan p = 32 - h. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan departemen menurun berdasarkan N_req. 2. Tentukan ukuran blok masing-masing. 3. Tetapkan alamat awal berurutan tepat setelah broadcast blok sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari blok 172.16.10.0/24 dibutuhkan LAN A (100 host), LAN B (50 host), dan 2 tautan WAN (2 host). Urutan alokasi: LAN A memakai /25 (126 host) di 172.16.10.0/25 (.0–.127); LAN B memakai /26 (62 host) di 172.16.10.128/26 (.128–.191); WAN 1 memakai /30 di .192/30 (.192–.195); WAN 2 memakai /30 di .196/30 (.196–.199). Sisa ruang adalah 256 - 200 = 56 alamat. Latihan: Alokasikan VLSM dari 192.168.80.0/24 untuk kebutuhan 55, 28, 12, dan 2 host.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas skema VLSM untuk ujian; perencanaan IPAM perusahaan berskala besar dirujuk ke Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat konfigurasi DHCP pool pada Bab 10 dan OSPF multi-area pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan subnet kecil di awal blok sehingga memecah ruang bebas dan membuat subnet besar gagal ditempatkan tanpa tumpang tindih.</p>

  </details>

  <details open>
  <summary><h3>D. Ringkasan Rute (Route Summarization) dan Supernetting</h3></summary>

  <p><em>Menghitung prefix terpanjang yang merangkum beberapa subnet berdekatan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas sekumpulan jaringan IPv4 berurutan menjadi satu entri rute agregat secara akurat. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi oktet yang berbeda ke format biner</li>
    <li>Cari jumlah bit paling kiri yang identik di seluruh subnet</li>
    <li>Hitung alamat jaringan ringkasan dan pastikan tidak ada rute luar yang bocor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang prefix ringkasan p sama dengan jumlah bit dari kiri ke kanan yang bernilai sama pada seluruh alamat jaringan yang akan digabungkan. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis semua subnet dalam bentuk biner pada oktet pembeda. 2. Tarik garis vertikal setelah bit identik terakhir. 3. Set semua bit setelah garis menjadi 0 untuk mendapatkan network ringkasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk meringkas 192.168.16.0/24, 192.168.17.0/24, 192.168.18.0/24, dan 192.168.19.0/24: biner oktet ke-3 adalah 00010000, 00010001, 00010010, 00010011. Enam bit pertama sama (000100), sehingga prefix ringkasan adalah 16 + 6 = 22. Rute ringkasannya adalah 192.168.16.0/22. Latihan: Tentukan rute ringkasan optimal untuk 10.10.8.0/24 sampai dengan 10.10.15.0/24.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan agregasi BGP lintas AS internet publik.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah ledakan tabel routing saat mengerjakan soal OSPF dan static route di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih prefix terlalu pendek sehingga merangkum jaringan yang seharusnya tidak termasuk (over-summarization).</p>

  </details>

  <details open>
  <summary><h3>E. Subnetting Tautan Point-to-Point /30 versus /31 (RFC 3021)</h3></summary>

  <p><em>Efisiensi alamat IPv4 publik pada tautan antar-router (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penghematan alamat IP antara alokasi /30 dan /31 pada jaringan ISP serta router ujian. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan /30: 4 alamat per tautan (2 host usable)</li>
    <li>Penggunaan /31: 2 alamat per tautan khusus point-to-point RFC 3021</li>
    <li>Kesesuaian dukungan /31 pada perangkat Cisco IOS dan MikroTik RouterOS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tautan point-to-point maksimum dari blok /p adalah L_30 = 2^(32-p) / 4 dengan /30, atau L_31 = 2^(32-p) / 2 dengan /31. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah tautan WAN point-to-point dalam topologi. 2. Bandingkan kebutuhan alamat total memakai /30 versus /31. 3. Pilih /30 bila perangkat ujian tidak mengizinkan /31.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari satu blok /24 (256 alamat), skema /30 hanya menyediakan 256 / 4 = 64 tautan point-to-point, sedangkan skema /31 menyediakan 256 / 2 = 128 tautan — penghematan tepat 50% alamat IP publik. Latihan: Berapa blok /28 minimum yang dibutuhkan untuk menyediakan 20 tautan point-to-point dengan skema /30 dibandingkan /31?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada skenario penghitungan tautan WAN pada ujian sertifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik subnetting efisien sebelum beralih ke IPv6 pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan /31 pada segmen LAN multi-akses Ethernet yang membutuhkan alamat broadcast.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 4: Pengalamatan IPv6 dan Transisi Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aturan kompresi alamat 128-bit, jenis alamat unikast/multikast, SLAAC, serta mekanisme konfigurasi IPv6 yang diuji pada CCNA 200-301.</p>

  <details open>
  <summary><h3>A. Aturan Penulisan dan Kompresi Alamat IPv6</h3></summary>

  <p><em>Penyederhanaan heksadesimal 128-bit menurut RFC 5952 (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memendekkan dan mengembalikan alamat IPv6 lengkap secara akurat sesuai standar soal pilihan ganda CCNA. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan leading zero pada tiap hextet 16-bit</li>
    <li>Penggunaan tanda titik dua ganda (::) hanya boleh satu kali</li>
    <li>Format kanonis huruf kecil menurut RFC 5952</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alamat IPv6 terdiri dari 128 bit yang dibagi menjadi 8 hextet, masing-masing 16 bit atau 4 digit heksadesimal. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hapus angka nol di depan setiap hextet. 2. Temukan rangkaian hextet nol berurutan terpanjang. 3. Ganti satu rangkaian terpanjang tersebut dengan tanda ::.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alamat penuh 2001:0db8:0000:0000:0000:00ff:0042:8329 setelah hapus leading zero menjadi 2001:db8:0:0:0:ff:42:8329, lalu kompresi nol menghasilkan 2001:db8::ff:42:8329 — menghemat 16 karakter dari 39 karakter awal menjadi 23 karakter. Latihan: Kompresikan alamat FE80:0000:0000:0001:0000:0000:0000:0005 dan hitung jumlah hextet yang diwakili oleh tanda ::.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kebijakan alokasi IPv6 tingkat RIR (APNIC/IDNIC).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pembacaan konfigurasi dan tabel routing IPv6 pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua tanda :: dalam satu alamat sehingga menciptakan ambiguitas jumlah blok nol.</p>

  </details>

  <details open>
  <summary><h3>B. Jenis Alamat IPv6: Global Unicast, Link-Local, dan Multicast</h3></summary>

  <p><em>Identifikasi fungsi alamat dari prefix heksadesimal pertama (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan alamat IPv6 berdasarkan prefix dan cakupan jangkauannya pada jaringan lokal maupun global. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Global Unicast (2000::/3), Unique Local (FC00::/7 atau FD00::/8), dan Link-Local (FE80::/10)</li>
    <li>Alamat multicast penting: FF02::1 (semua node) dan FF02::2 (semua router)</li>
    <li>Ketiadaan alamat broadcast pada arsitektur IPv6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah subnet standar /64 yang dapat dibentuk dari alokasi Global Unicast /p (dengan p <= 64) adalah S = 2^(64 - p). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tiga digit heksadesimal pertama untuk mengidentifikasi jenis alamat. 2. Gunakan prefix /48 atau /56 untuk menghitung ketersediaan subnet /64. 3. Pastikan link-local selalu aktif di interface.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah perusahaan menerima blok Global Unicast 2001:db8:abcd::/48 dari ISP. Dengan standar subnet LAN /64, jumlah bit subnet adalah 64 - 48 = 16 bit, sehingga tersedia 2^16 = 65.536 subnet LAN terpisah. Latihan: Hitung jumlah subnet /64 yang tersedia dari alokasi rumah tangga /56 dan dari alokasi cabang /60.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan keamanan multicast MLD snooping secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada penulisan ACL IPv6 dan filter neighbor discovery di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan alamat link-local FE80:: untuk komunikasi lintas router tanpa menyadari cakupannya terbatas pada satu segmen L2.</p>

  </details>

  <details open>
  <summary><h3>C. Pembentukan Interface ID Modified EUI-64</h3></summary>

  <p><em>Konversi alamat MAC 48-bit menjadi akhiran IPv6 64-bit (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Interface ID 64-bit menggunakan algoritma Modified EUI-64 dari alamat MAC Ethernet yang diketahui. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyisipan pola 16-bit FFFE di tengah alamat MAC</li>
    <li>Pembalikan bit ke-7 (bit Universal/Local) dari oktet pertama</li>
    <li>Penggunaan EUI-64 pada alamat link-local dan SLAAC lama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada oktet pertama MAC, pembalikan bit ke-7 dilakukan dengan operasi XOR terhadap nilai heksadesimal 0x02 (desimal 2). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan MAC menjadi dua bagian 24-bit. 2. Sisipkan FF:FE di tengahnya. 3. Balik bit ke-7 pada oktet pertama dengan XOR 0x02.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan MAC 00:1A:2B:3C:4D:5E. Disisipi FFFE menjadi 001A:2BFF:FE3C:4D5E. Oktet pertama 0x00 (biner 00000000) di-XOR 0x02 menjadi 0x02 (biner 00000010). Interface ID EUI-64 lengkapnya adalah 021A:2BFF:FE3C:4D5E. Latihan: Hitung Interface ID EUI-64 untuk alamat MAC 52:54:00:AB:CD:EF.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma alamat acak privasi RFC 8981 pada sistem operasi modern.</p>

  <h4>Keterkaitan</h4>
  <p>Sering muncul sebagai soal hitungan singkat di bagian Network Fundamentals CCNA.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik bit ke-7 setelah menyisipkan FFFE sehingga jawaban salah tepat satu digit heksadesimal pertama.</p>

  </details>

  <details open>
  <summary><h3>D. SLAAC, Neighbor Discovery Protocol (NDP), dan DHCPv6</h3></summary>

  <p><em>Mekanisme konfigurasi alamat otomatis tanpa ARP (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pesan RS, RA, NS, dan NA serta peran flag M dan O dalam mengarahkan host ke DHCPv6. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Router Solicitation (RS) dan Router Advertisement (RA) berbasis ICMPv6</li>
    <li>Neighbor Solicitation (NS) dan Neighbor Advertisement (NA) pengganti ARP</li>
    <li>Kombinasi flag M (Managed) dan O (Other) untuk SLAAC, Stateless DHCPv6, dan Stateful DHCPv6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode pesan ICMPv6 inti meliputi tipe 133 (RS), 134 (RA), 135 (NS), dan 136 (NA); seluruhnya menggunakan hop limit 255 untuk mencegah spoofing lintas router. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek flag M=0, O=0 untuk SLAAC murni. 2. Cek flag M=0, O=1 untuk SLAAC plus DNS dari DHCPv6. 3. Cek flag M=1 untuk Stateful DHCPv6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segmen LAN dengan 200 host aktif yang mengirim RA setiap 200 detik berukuran 110 byte per frame, lalu lintas RA per jam adalah (3.600 / 200) x 110 = 18 x 110 = 1.980 byte/jam atau hanya 4,4 bit/detik. Latihan: Hitung bandwidth RA dalam bit/detik jika interval RA dipercepat menjadi 15 detik dengan ukuran frame 128 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas serangan keamanan RA Guard tingkat lanjut secara operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme layanan alamat otomatis sebelum Bab 10 (Layanan IP).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap firewall yang memblokir seluruh ICMPv6 tetap aman padahal akan melumpuhkan resolusi alamat NDP.</p>

  </details>

  <details open>
  <summary><h3>E. Strategi Transisi: Dual-Stack dan Mekanisme Tunneling</h3></summary>

  <p><em>Koeksistensi IPv4 dan IPv6 pada infrastruktur transisi (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan header dan overhead ketika menjalankan dual-stack dibandingkan tunnel 6in4. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur Dual-Stack menjalankan tumpukan IPv4 dan IPv6 bersamaan</li>
    <li>Tunneling membungkus paket IPv6 (header 40 byte) di dalam paket IPv4 (header 20 byte)</li>
    <li>Konsep dasar translasi NAT64 dan DNS64</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran MTU efektif di dalam tunnel 6in4 tanpa opsi tambahan adalah MTU_efektif = MTU_fisik - 20 byte. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi segmen mana yang hanya mendukung IPv4. 2. Gunakan dual-stack bila seluruh hop mendukung IPv6. 3. Gunakan tunnel statis dan kurangi ukuran MTU jika melintasi backbone IPv4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tautan fisik Ethernet memiliki MTU 1.500 byte dan paket IPv6 dilewatkan melalui tunnel 6in4 (overhead IPv4 20 byte), maka MTU efektif IPv6 adalah 1.500 - 20 = 1.480 byte. Dengan header IPv6 40 byte dan TCP 20 byte, MSS IPv6 turun menjadi 1.480 - 60 = 1.420 byte. Latihan: Hitung MTU efektif dan MSS IPv6 jika tunnel menambahkan overhead GRE 24 byte di atas IPv4.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas migrasi carrier-grade NAT64 pada inti operator seluler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konfigurasi IPv4 dan IPv6 pada soal routing lintas versi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan MTU tunnel IPv6 tetap 1.500 byte sehingga paket data penuh selalu memicu fragmentasi di router ujung.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 5: Switching Layer 2: Mekanisme Frame dan Tabel MAC</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar kerja switch Ethernet, pembacaan tabel alamat MAC, negosiasi duplex, serta deteksi masalah fisik pada antarmuka Cisco maupun MikroTik.</p>

  <details open>
  <summary><h3>A. Proses Learning, Forwarding, Filtering, dan Flooding Switch</h3></summary>

  <p><em>Simulasi pembacaan dan pembaruan tabel CAM pada soal topologi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi tindakan switch terhadap frame masuk berdasarkan isi tabel MAC saat ini. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Learning selalu memeriksa Source MAC alamat frame yang masuk</li>
    <li>Forwarding/Filtering memeriksa Destination MAC di tabel CAM</li>
    <li>Flooding mengirim unknown unicast dan broadcast ke seluruh port aktif kecuali port masuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas maksimum entri tabel MAC dinyatakan C_MAC, dengan nilai aging time standar Cisco IOS sebesar T_age = 300 detik. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui tabel MAC dengan pasangan (Source MAC, Ingress Port). 2. Cari Destination MAC pada tabel. 3. Lakukan forward ke satu port, filter jika port sama, atau flood jika tidak ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah switch 24 port baru menyala (tabel kosong). PC-A (port 1) mengirim frame unicast ke PC-B (port 5). Switch mencatat MAC PC-A di port 1, lalu mem-flood frame ke 23 port lainnya. Saat PC-B membalas, switch mencatat MAC PC-B di port 5 dan meneruskan balasan hanya ke port 1 (1 port). Rasio penurunan traffic flooding balasan adalah (23 - 1) / 23 x 100% = 95,65%. Latihan: Hitung jumlah port yang menerima frame banjir jika switch memiliki 48 port aktif dan seluruhnya berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma hash memori TCAM di perangkat keras datacenter.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar troubleshooting konektivitas LAN di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira switch mempelajari alamat Destination MAC ke dalam tabel alih-alih Source MAC.</p>

  </details>

  <details open>
  <summary><h3>B. Metode Switching: Store-and-Forward versus Cut-Through</h3></summary>

  <p><em>Analisis latensi transmisi dan pemeriksaan kesalahan FCS (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan waktu tunda (latensi) dan keandalan deteksi error antara store-and-forward dan cut-through. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Store-and-forward menunggu seluruh frame dan memverifikasi CRC/FCS 4 byte</li>
    <li>Cut-through membaca 6 byte Destination MAC lalu langsung meneruskan frame</li>
    <li>Fragment-free memeriksa 64 byte pertama untuk menyaring runt frame</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu serialisasi frame berukuran L byte pada tautan berkecepatan R bit/detik adalah t_ser = (L x 8) / R detik. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi ukuran frame ke bit (kalikan 8). 2. Bagi dengan kecepatan tautan dalam bit/detik. 3. Bandingkan pembacaan 14 byte (preamble+MAC) pada cut-through versus L byte penuh pada store-and-forward.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan 1 Gbps (10^9 bps) untuk frame 1.518 byte, waktu serialisasi store-and-forward adalah (1.518 x 8) / 10^9 = 12,144 mikrodetik. Untuk cut-through yang mulai meneruskan setelah 6 byte MAC tujuan (plus 8 byte preamble = 14 byte), latensinya hanya (14 x 8) / 10^9 = 0,112 mikrodetik — lebih cepat 12,032 mikrodetik. Latihan: Hitung selisih latensi kedua metode pada tautan 100 Mbps untuk frame 1.000 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi cut-through buffer pada switch ultra-low-latency perdagangan saham.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kemunculan error counter runt dan CRC pada antarmuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode cut-through dapat membuang frame korup di tengah payload padahal bit FCS belum diterima.</p>

  </details>

  <details open>
  <summary><h3>C. Negosiasi Kecepatan, Duplex Mismatch, dan Kabel Ethernet</h3></summary>

  <p><em>Membaca gejala late collision dan error antarmuka pada output CLI (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis ketidakcocokan speed/duplex serta jenis media tembaga dan serat optik dalam soal ujian. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan IEEE 802.3 auto-negotiation fallback ke half-duplex jika sisi lawan statis full-duplex</li>
    <li>Gejala klasik duplex mismatch: late collision di sisi half dan CRC/runts di sisi full</li>
    <li>Batas panjang kabel UTP Cat5e/Cat6 (100 m) versus serat optik single-mode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi tautan praktis akibat retransmisi dapat didekati dengan E = 1 - (N_err / N_total) ketika rasio frame rusak diketahui. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa output show interfaces untuk status speed/duplex kedua ujung. 2. Amati counter CRC, input errors, dan late collisions. 3. Samakan konfigurasi kedua sisi ke auto atau statis yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu antarmuka menerima 400.000 frame dan mencatat 1.600 input errors akibat duplex mismatch, laju error adalah (1.600 / 400.000) x 100% = 0,40%, sehingga efisiensi penerimaan bersihnya adalah 99,60%. Latihan: Berapa jumlah late collision yang akan terjadi dalam 1 jam jika rata-rata 350 frame/detik dikirim dengan rasio tabrakan lambat 0,05%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail spesifikasi sertifikasi kabel TIA-568 untuk gedung bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat menafsirkan output CLI troubleshooting di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa satu ujung antarmuka menjadi full-duplex statis sementara ujung lawan dibiarkan auto-negotiation.</p>

  </details>

  <details open>
  <summary><h3>D. Analisis Statistik Antarmuka: Runts, Giants, dan CRC</h3></summary>

  <p><em>Interpretasi cepat counter error perangkat Cisco dan MikroTik (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan setiap jenis counter error Layer 2 ke penyebab fisik atau konfigurasi yang paling mungkin. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Runts: frame lebih kecil dari 64 byte akibat kolisi atau kabel pendek buruk</li>
    <li>Giants: frame lebih besar dari 1.518 byte (atau 1.522 dengan 802.1Q) tanpa jumbo frame</li>
    <li>CRC error: bit berubah selama transit karena interferensi elektromagnetik atau konektor kotor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase error CRC dihitung melalui P_CRC = (CRC / Total_Input_Packets) x 100%. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan pertumbuhan counter dari waktu ke waktu, bukan angka kumulatif lama. 2. Identifikasi apakah error berasal dari ukuran frame (runts/giants) atau integritas bit (CRC). 3. Periksa konektor fiber dan redaman optik dBm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada link trunk fiber 10G, tercatat 50.000.000 frame masuk dengan 2.500 frame CRC. Nilai P_CRC adalah (2.500 / 50.000.000) x 100% = 0,005%. Setelah pembersihan konektor LC, nilai turun menjadi 5 frame per 50 juta paket (turun 99,8%). Latihan: Jika paket input sebesar 2.000.000 dan ditemukan 120 CRC error, hitung persentase error tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan alat OTDR fisik untuk pelacakan putus kabel fiber.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu menjawab soal berbasis potongan output show interfaces status.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ada serangan siber hanya karena melihat angka error kumulatif lama yang belum pernah di-clear.</p>

  </details>

  <details open>
  <summary><h3>E. Arsitektur Bridge pada MikroTik RouterOS untuk MTCNA</h3></summary>

  <p><em>Penggabungan port fisik dan pemrosesan Hardware Offload (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami cara kerja interface bridge pada MikroTik RouterOS beserta dampaknya terhadap beban CPU. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep bridge software versus switch chip hardware offload (tanda H)</li>
    <li>Pengaruh fast-forward dan setting use-ip-firewall pada bridge</li>
    <li>Keterkaitan antara alamat MAC bridge dan layanan DHCP server</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Throughput bridge efektif dengan batas pemrosesan CPU B_cpu dinyatakan min(R_port, B_cpu) bila hardware offload nonaktif. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan flag H aktif pada daftar bridge port untuk lalu lintas L2 murni. 2. Nonaktifkan opsi use-ip-firewall jika tidak ada filter L3 antar-port bridge. 3. Pastikan alamat IP ditempelkan pada interface bridge, bukan port slave.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router board memiliki CPU yang sanggup memproses bridge software hingga 600 Mbps, sedangkan tautan Ethernet 1 Gbps. Jika hardware offload mati, throughput maksimal terpotong di 600 Mbps sehingga terjadi penurunan kapasitas (1.000 - 600) / 1.000 x 100% = 40%. Latihan: Hitung persentase kapasitas tautan yang hilang jika link 2,5 Gbps dibatasi pemrosesan CPU sebesar 1,75 Gbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada konsep ujian MTCNA; tidak membahas konfigurasi VLAN filtering CRS3xx lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konsep menuju Bab 6 (VLAN) dan Bab 12 (Dasar RouterOS).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan alamat IP LAN di salah satu interface slave yang sudah tergabung di dalam bridge.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 6: VLAN, Trunking 802.1Q, dan Inter-VLAN Routing</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan salah satu porsi terbesar dalam ujian CCNA (Network Access) yang menguji segmentasi logis Layer 2 dan komunikasi antar-VLAN.</p>

  <details open>
  <summary><h3>A. Konsep VLAN, Tag IEEE 802.1Q, dan Native VLAN</h3></summary>

  <p><em>Anatomi tag 4-byte 802.1Q dan risiko ketidakcocokan Native VLAN (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan struktur tag 802.1Q (TPID, PCP, DEI, VID) dan dampak mismatch Native VLAN pada trunk. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang VLAN ID 12-bit: 0–4.095 dengan rentang standar 1–1.005 dan extended 1.006–4.094</li>
    <li>Native VLAN dikirim tanpa tag pada tautan trunk</li>
    <li>Risiko kebocoran trafik antar-VLAN bila Native VLAN kedua ujung berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena field VLAN Identifier (VID) berukuran 12 bit, terdapat 2^12 = 4.096 nilai ID, namun nilai 0 dan 4.095 dicadangkan sehingga hanya 4.094 VLAN yang dapat dipakai. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi allowed VLAN list pada kedua ujung trunk. 2. Pastikan Native VLAN identik di kedua switch. 3. Hindari memakai VLAN 1 untuk trafik pengguna atau manajemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu frame Ethernet normal berukuran 1.518 byte (14 header + 1.500 payload + 4 FCS). Ketika melewati trunk 802.1Q, tag 4 byte disisipkan sehingga panjang frame menjadi 1.518 + 4 = 1.522 byte. Untuk 1.000.000 frame bertag, tambahan overhead tag adalah 4.000.000 byte atau 4 MB (3,81 MiB). Latihan: Hitung total overhead tag 802.1Q dalam megabyte (basis 10^6) untuk 2.500.000 frame.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Q-in-Q (802.1ad) penyedia layanan metro Ethernet.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar konfigurasi trunk Cisco dan VLAN filtering pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan Native VLAN switch A di VLAN 10 dan switch B di VLAN 20 sehingga trafik tanpa tag melompat antar-segmen.</p>

  </details>

  <details open>
  <summary><h3>B. Konfigurasi Access Port, Trunk Port, dan DTP</h3></summary>

  <p><em>Mode switchport dynamic auto/desirable serta hasil negosiasi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi status akhir tautan (trunk atau access) dari kombinasi mode DTP pada kedua sisi switch. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi mode: access, trunk, dynamic auto, dynamic desirable</li>
    <li>Kegagalan negosiasi saat kedua sisi sama-sama dynamic auto</li>
    <li>Praktik ujian: gunakan nonegotiate untuk menonaktifkan DTP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks negosiasi DTP menghasilkan trunk hanya bila minimal satu sisi disetel desirable atau trunk (selama lawan bukan access). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek mode administratif kedua ujung dari show interfaces switchport. 2. Evaluasi apakah salah satu ujung aktif mengirim paket DTP. 3. Pastikan encapsulation dot1q cocok pada kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 mode utama (access, trunk, auto, desirable), terdapat 4 x 4 = 16 pasangan kombinasi. Pasangan (access, trunk) menimbulkan mismatch (1 kombinasi), (auto, auto) dan (auto, access) dan (access, access) menjadi access (4 kombinasi terhitung dua arah), dan sisanya trunk. Latihan: Sebutkan apakah pasangan (dynamic desirable, dynamic auto) menghasilkan status access atau trunk dan jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>DTP bersifat proprietary Cisco dan tidak dipakai pada perangkat MikroTik.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan keamanan port dan mitigasi VLAN hopping pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua port default Cisco switch (dynamic auto) akan otomatis membentuk trunk saat dihubungkan.</p>

  </details>

  <details open>
  <summary><h3>C. Inter-VLAN Routing: Router-on-a-Stick (ROAS)</h3></summary>

  <p><em>Sub-interface router, enkapsulasi dot1q, dan batas bottleneck (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis konfigurasi sub-interface router yang gagal meneruskan paket antar-VLAN. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian satu interface fisik menjadi banyak sub-interface logis</li>
    <li>Kesesuaian nomor tag encapsulation dot1Q <vlan-id> dengan VLAN switch</li>
    <li>Pola kegagalan umum: lupa no shutdown pada interface fisik utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N VLAN berkomunikasi penuh melalui satu tautan fisik ROAS berkecepatan R, maka bandwidth efektif per aliran dua arah lintas VLAN adalah R / 2 (efek hairpin). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan interface fisik utama dengan no shutdown. 2. Buat sub-interface dan tentukan encapsulation dot1q sebelum atau sesudah IP. 3. Pastikan port switch mengarah ke router berstatus trunk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router dihubungkan ke core switch melalui satu tautan 1 Gbps memakai ROAS. Karena setiap paket antar-VLAN harus masuk dan keluar melalui kabel fisik yang sama, kapasitas agregat trafik antar-VLAN maksimum adalah 1.000 / 2 = 500 Mbps per arah serentak. Latihan: Hitung kapasitas maksimum trafik antar-VLAN serentak jika tautan ROAS ditingkatkan ke 2,5 Gbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konfigurasi VRF untuk isolasi antar-tenant pada router ISP.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif dari metode Switch Virtual Interface (SVI) pada subbab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka ID sub-interface (mis. g0/0.20) namun salah menulis tag VLAN (encapsulation dot1q 30).</p>

  </details>

  <details open>
  <summary><h3>D. Multilayer Switch dan Switch Virtual Interface (SVI)</h3></summary>

  <p><em>Routing antar-VLAN berkecepatan perangkat keras dengan perintah ip routing (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi syarat aktifnya interface VLAN (SVI) dan fungsi routing Layer 3 pada switch multilayer. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat SVI up/up: VLAN ada di database, tidak di-shutdown, minimal 1 port aktif di VLAN tersebut</li>
    <li>Kewajiban perintah global ip routing agar switch dapat merutekan antar-SVI</li>
    <li>Perbandingan kinerja switching ASIC versus bottleneck ROAS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Throughput internal backplane multilayer switch B_sw jauh melebihi kapasitas link tunggal ROAS R_link, menghasilkan rasio keunggulan B_sw / R_link. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan perintah ip routing sudah aktif. 2. Cek status autostate dan port aktif pada masing-masing VLAN. 3. Konfigurasikan alamat IP default gateway pada setiap SVI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 VLAN masing-masing menghasilkan trafik 400 Mbps menuju VLAN lain (total 1.600 Mbps), ROAS dengan link 1 Gbps mengalami kemacetan sebesar 1.600 - 500 = 1.100 Mbps, sedangkan multilayer switch berkapasitas 32 Gbps memproses seluruh 1.600 Mbps dengan beban hanya (1.600 / 32.000) x 100% = 5%. Latihan: Hitung persentase utilisasi backplane switch 48 Gbps untuk 6 VLAN yang masing-masing bertukar trafik 800 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur Cisco StackWise atau spine-leaf VXLAN.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat routing dinamis OSPF antar-SVI pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengaktifkan ip routing sehingga SVI dapat di-ping dari lokal tetapi gagal meneruskan paket lintas subnet.</p>

  </details>

  <details open>
  <summary><h3>E. Troubleshooting VLAN dan Trunking pada Skenario Ujian</h3></summary>

  <p><em>Daftar periksa terstruktur membaca show vlan brief dan show interfaces trunk (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan akar masalah isolasi host atau kegagalan komunikasi lintas switch menggunakan output show. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan daftar VLAN di database lokal dengan VLAN yang diizinkan di trunk</li>
    <li>Pemeriksaan status STP forwarding pada port trunk untuk tiap VLAN</li>
    <li>Validasi port keanggotaan host di show vlan brief</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesuksesan konektivitas lintas switch adalah (jumlah VLAN konsisten di kedua ujung / total VLAN terencana) x 100%. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan show vlan brief di kedua switch. 2. Jalankan show interfaces trunk untuk memeriksa pruning dan allowed list. 3. Uji ping gateway dari host.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 VLAN yang direncanakan pada gedung kampus, perintah show interfaces trunk menunjukkan hanya VLAN 1–8 dan 11–12 yang masuk allowed list (VLAN 9 dan 10 terlewat). Persentase VLAN aktif adalah (10 / 12) x 100% = 83,33%. Latihan: Bila terdapat 15 VLAN terencana dan 3 VLAN hanya ada di database switch A (belum dibuat di switch B), hitung persentase kegagalan konektivitas lintas switch.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis output CLI ujian CCNA; perbaikan kabel fisik dikaji terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan troubleshooting menyeluruh pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa IP host terlebih dahulu dan mengabaikan fakta bahwa port switch masih berada di VLAN 1 atau status pruned.</p>

  </details>

  <details open>
  <summary><h3>F. Perbandingan Konsep VLAN Cisco dan MikroTik RouterOS</h3></summary>

  <p><em>Translasi istilah access, trunk, dan SVI ke menu bridge VLAN MikroTik (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan konfigurasi VLAN Cisco IOS ke konsep tagged, untagged, PVID, dan interface VLAN pada RouterOS. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cisco access port setara dengan untagged + PVID pada MikroTik</li>
    <li>Cisco trunk port setara dengan tagged port di tabel /interface bridge vlan</li>
    <li>Cisco SVI setara dengan interface VLAN yang menempel pada interface bridge</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah entri aturan bridge VLAN minimum untuk M VLAN adalah M baris tabel yang masing-masing mendaftarkan himpunan port tagged dan untagged. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan daftar VLAN ID dan interface bridge induk. 2. Daftarkan port trunk sebagai tagged dan port access sebagai untagged beserta PVID. 3. Aktifkan vlan-filtering hanya setelah akses manajemen aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah router MikroTik dengan 1 port trunk uplink dan 12 port access yang terbagi rata untuk 4 VLAN (3 port/VLAN), tabel VLAN memiliki 4 baris aturan: setiap baris memuat 1 port tagged dan 3 port untagged, sehingga total relasi keanggotaan adalah 4 x (1 + 3) = 16 pemetaan port-VLAN. Latihan: Hitung total pemetaan port-VLAN jika terdapat 6 VLAN dengan 1 trunk dan 4 port access per VLAN.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi switch chip lawas berbasis menu /interface ethernet switch.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan peserta MTCNA untuk soal bridge dan isolasi segmen di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan vlan-filtering sebelum menambahkan interface bridge sebagai tagged untuk VLAN manajemen sehingga akses WinBox terputus.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 7: Spanning Tree Protocol (STP), RSTP, dan EtherChannel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pemilihan Root Bridge, peran port STP/RSTP, serta kalkulasi agregasi tautan EtherChannel yang sering keluar sebagai soal gambar topologi.</p>

  <details open>
  <summary><h3>A. Pemilihan Root Bridge dan Bridge ID (BID)</h3></summary>

  <p><em>Analisis prioritas default, Extended System ID, dan pemecah seri MAC (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan switch pemenang Root Bridge berdasarkan nilai Bridge ID terendah pada setiap skenario topologi. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen Bridge ID 8 byte: Priority 4-bit, Extended System ID 12-bit (VLAN ID), MAC 48-bit</li>
    <li>Default priority 32.768 ditambah VLAN ID (misal VLAN 1 menjadi 32.769)</li>
    <li>Pemecah seri terakhir selalu alamat MAC numerik terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai prioritas STP harus kelipatan 4.096 (0, 4.096, 8.192, ..., 61.440) sehingga BID efektif = Priority + VLAN_ID. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai Priority + VLAN ID seluruh switch. 2. Jika sama, bandingkan alamat MAC dari digit heksadesimal paling kiri. 3. Pemenang nilai terendah menjadi Root Bridge.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada VLAN 10, Switch A memiliki priority default (32.768 + 10 = 32.778) dengan MAC 0001.0001.0001, Switch B priority 28.672 (+ 10 = 28.682) dengan MAC 0009.9999.9999, dan Switch C priority 28.672 (+ 10 = 28.682) dengan MAC 0002.1111.1111. Switch C menang menjadi Root Bridge karena nilai prioritasnya sama dengan B namun MAC-nya lebih kecil (0002 < 0009). Latihan: Tentukan Root Bridge untuk VLAN 50 bila Switch X priority 32.768 MAC AABB.CC00.0100 dan Switch Y priority 24.576 MAC AABB.CC00.0900.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi Multiple Spanning Tree (MSTP) antar-region.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama menentukan seluruh peran port pada subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka prioritas 32.768 lebih menang daripada 24.576 atau mengabaikan penambahan VLAN ID pada Extended System ID.</p>

  </details>

  <details open>
  <summary><h3>B. Penentuan Root Port, Designated Port, dan Alternate Port</h3></summary>

  <p><em>Kalkulasi path cost STP IEEE 802.1D dan 802.1w (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan peran setiap port switch (RP, DP, Blocking/Alternate) menggunakan akumulasi biaya jalur ke Root Bridge. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya port standar: 10 Mbps (100), 100 Mbps (19), 1 Gbps (4), 10 Gbps (2)</li>
    <li>Aturan satu Root Port per switch non-Root dan satu Designated Port per segmen</li>
    <li>Urutan tie-breaker: lowest root path cost, lowest sender BID, lowest sender port priority/number</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya jalur dari switch ke Root Bridge adalah Cost_total = jumlah Cost_link sepanjang jalur tersebut menuju Root. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai semua port di Root Bridge sebagai Designated Port (DP). 2. Pilih satu Root Port (RP) biaya terendah di tiap switch non-Root. 3. Pada setiap segmen tersisa, pilih satu DP berdasarkan BID terendah dan blokir sisi lawan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Switch D terhubung ke Root Bridge melalui dua jalur: Jalur 1 melewati satu tautan 100 Mbps (biaya 19), Jalur 2 melewati dua tautan 1 Gbps berurutan (biaya 4 + 4 = 8). Jalur 2 dipilih sebagai Root Port karena 8 < 19 meskipun jumlah hop-nya lebih banyak. Latihan: Bandingkan biaya jalur 1 tautan 1 Gbps + 1 tautan 100 Mbps melawan 4 tautan 1 Gbps berurutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan tabel biaya klasik 802.1D/802.1w yang menjadi standar soal ujian CCNA.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan fitur konvergensi cepat RSTP di subbab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih Root Port berdasarkan jumlah hop tersedikit alih-alih total path cost terendah.</p>

  </details>

  <details open>
  <summary><h3>C. Evolusi RSTP (802.1w) dibandingkan STP Klasik (802.1D)</h3></summary>

  <p><em>Perubahan state, peran port, dan waktu konvergensi failover (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan konvergensi dan status port antara STP tradisional (50 detik) dan Rapid STP (di bawah 2 detik). (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status RSTP: Discarding, Learning, Forwarding</li>
    <li>Peran baru: Alternate Port (cadangan RP) dan Backup Port (cadangan DP)</li>
    <li>Mekanisme proposal-agreement dan link type (point-to-point vs edge)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu konvergensi maksimum STP klasik adalah T_STP = MaxAge + ForwardDelay + ForwardDelay = 20 + 15 + 15 = 50 detik. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali port edge yang langsung terhubung ke PC agar aktif cepat. 2. Identifikasi Alternate Port sebagai pengganti RP langsung. 3. Bandingkan waktu padam layanan antara kedua protokol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tautan utama putus dan STP klasik membutuhkan 50 detik untuk beralih sementara RSTP pulih dalam 2 detik, maka RSTP mempercepat pemulihan sebesar (50 - 2) / 50 x 100% = 96%. Pada aliran suara 64 kbps, kehilangan data turun dari (64 x 50) / 8 = 400 KB menjadi (64 x 2) / 8 = 16 KB. Latihan: Hitung pengurangan durasi downtime tahunan jika dalam setahun terjadi 6 gangguan tautan dan jaringan migrasi dari STP klasik ke RSTP (asumsi 1,5 detik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail pengkodean bit flag BPDU Proposal/Agreement.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme proteksi PortFast dan BPDU Guard pada subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan Alternate Port (cadangan jalur ke Root) dengan Backup Port (dua kabel dari switch yang sama menuju satu hub).</p>

  </details>

  <details open>
  <summary><h3>D. PortFast, BPDU Guard, dan Root Guard</h3></summary>

  <p><em>Pengamanan topologi Layer 2 dari loop dan pembajakan Root Bridge (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih fitur pengaman STP yang tepat untuk port akses pengguna versus port distribusi antar-switch. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PortFast melewati status listening dan learning agar host segera dapat DHCP</li>
    <li>BPDU Guard memutus port (err-disabled) bila menerima BPDU tak diundang</li>
    <li>Root Guard menahan port di status root-inconsistent bila ada superior BPDU</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunggu aktivasi port akses turun dari 30 detik (2 x ForwardDelay 15 s) menjadi mendekati 0 detik dengan PortFast. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan PortFast dan BPDU Guard hanya pada port akses ujung pengguna. 2. Terapkan Root Guard pada port distribusi mengarah ke switch cabang. 3. Gunakan recovery cause atau shutdown/no shutdown untuk memulihkan err-disabled.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laboratorium memiliki 40 komputer yang dinyalakan serentak. Tanpa PortFast, setiap port menunggu 30 detik sehingga koneksi DHCP melampaui timeout klien; dengan PortFast, port langsung Forwarding dan hemat waktu tunggu 30 detik per event link-up (total 40 x 30 = 1.200 port-detik per boot). Latihan: Sebutkan status port akses ber-BPDU Guard apabila teknisi salah menancapkan switch baru yang mengirim BPDU.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Loop Guard atau UDLD untuk kegagalan fiber satu arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan pengamanan akses LAN pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang PortFast pada port trunk antar-switch yang berpotensi menciptakan loop sementara saat kabel dicolokkan.</p>

  </details>

  <details open>
  <summary><h3>E. EtherChannel: LACP, PAgP, dan Pemecahan Masalah Bundel</h3></summary>

  <p><em>Syarat konsistensi port dan metode load balancing hash (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kombinasi mode LACP/PAgP yang membentuk bundel aktif serta memeriksa syarat parameter identik. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>LACP (IEEE 802.3ad): active/passive; PAgP (Cisco): desirable/auto; statis: on</li>
    <li>Parameter wajib sama: speed, duplex, mode trunk/access, allowed VLAN, Native VLAN</li>
    <li>Batas standar 8 tautan aktif per grup EtherChannel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas agregat bundel adalah B_bundle = N x R_link untuk N tautan berkecepatan R_link, sementara satu aliran TCP tunggal tetap dibatasi maksimum 1 x R_link. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa pasangan mode LACP/PAgP (hindari passive-passive atau auto-auto). 2. Cek kesamaan speed, duplex, dan allowed VLAN. 3. Verifikasi flag SU (Layer 2 in-use) atau RU (Layer 3 in-use) pada show etherchannel summary.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah Port-Channel berisi 4 tautan 1 Gbps (total 4 Gbps) menggunakan algoritma hash src-dst-ip. Jika terdapat 8 aliran video masing-masing 400 Mbps yang tersebar merata (2 aliran per kabel), utilisasi tiap kabel adalah 2 x 400 = 800 Mbps (80%). Namun bila 1 aliran tunggal meminta 1,2 Gbps, ia tetap mentok pada 1 Gbps kapasitas satu kabel fisik. Latihan: Hitung utilisasi rata-rata tiap tautan bila 6 link 1 Gbps memikul beban merata sebesar 3,6 Gbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi vPC atau MLAG lintas dua sasis switch berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi kalkulasi path cost STP karena EtherChannel diperlakukan sebagai satu tautan logis berbiaya lebih rendah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel satu sisi ke LACP active dan sisi lawan ke statis on sehingga bundel gagal terbentuk.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 8: Routing Statis, Tabel Routing, dan Longest Prefix Match</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas logika pemilihan rute terbaik (IP Connectivity) berbasis longest prefix match, administrative distance, dan static route pada Cisco serta MikroTik.</p>

  <details open>
  <summary><h3>A. Aturan Longest Prefix Match pada Pembacaan Tabel Routing</h3></summary>

  <p><em>Evaluasi bit prefix paling spesifik untuk menentukan next-hop (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan entri rute pemenang untuk alamat IP tujuan tertentu dari daftar panjang tabel routing ujian. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan longest prefix match selalu menang atas administrative distance maupun metric</li>
    <li>Posisi default route 0.0.0.0/0 sebagai pilihan terakhir</li>
    <li>Pengecekan rentang alamat setiap subnet kandidat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua entri rute /p1 dan /p2 sama-sama mencakup alamat IP tujuan, maka router memilih rute dengan nilai prefix p = maks(p1, p2). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saring semua entri rute yang rentang IP-nya mencakup alamat tujuan. 2. Bandingkan panjang prefix /p masing-masing kandidat. 3. Pilih satu kandidat dengan /p terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel routing memiliki entri 10.0.0.0/8 (AD 110), 10.1.0.0/16 (AD 120), 10.1.4.0/22 (AD 1), dan 10.1.5.0/24 (AD 110). Untuk tujuan 10.1.5.42, keempat entri cocok. Pemenangnya adalah 10.1.5.0/24 karena /24 adalah prefix paling panjang walaupun AD-nya 110 (bukan AD 1). Latihan: Dari kandidat 192.168.0.0/16, 192.168.12.0/22, 192.168.14.0/23, dan 0.0.0.0/0, tentukan rute pemenang untuk tujuan 192.168.15.90.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian struktur data trie/LC-trie di perangkat keras router.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci utama untuk seluruh soal tabulasi routing pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rute ber-AD lebih kecil (static route /16) padahal tersedia rute OSPF /24 yang lebih spesifik.</p>

  </details>

  <details open>
  <summary><h3>B. Administrative Distance (AD) dan Metric Antar-Protokol</h3></summary>

  <p><em>Hierarki kepercayaan sumber rute pada Cisco IOS dan MikroTik (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan nilai default Administrative Distance pada Cisco IOS dan Distance pada MikroTik RouterOS. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai AD Cisco: Connected (0), Static (1), eBGP (20), EIGRP (90), OSPF (110), RIP (120)</li>
    <li>Peran metric hanya digunakan untuk membandingkan rute dari protokol yang sama</li>
    <li>Perbandingan istilah Administrative Distance (Cisco) dan Distance (MikroTik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rute terpilih untuk prefix identik ditentukan oleh min(AD_k); bila AD sama, baru dipakai min(Metric_k). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan dua rute memiliki jaringan dan prefix yang persis sama. 2. Bandingkan AD terlebih dahulu. 3. Bandingkan metric hanya jika kedua rute berasal dari protokol identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Router menerima informasi jaringan 172.16.20.0/24 yang sama dari RIP (AD 120, metric 1 hop), OSPF (AD 110, metric 65), dan EIGRP internal (AD 90, metric 30.720). Yang dimasukkan ke tabel routing utama adalah EIGRP karena AD 90 < 110 < 120. Latihan: Jika OSPF dan rute statis floating (AD 150) sama-sama mengiklankan 10.50.0.0/16, rute mana yang aktif di tabel routing?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan nilai AD khusus yang dipengaruhi policy-based routing.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep failover jalur cadangan pada subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka metric OSPF (cost) secara langsung dengan angka hop count RIP.</p>

  </details>

  <details open>
  <summary><h3>C. Static Route IPv4 dan IPv6: Next-Hop vs Exit Interface</h3></summary>

  <p><em>Sintaks penulisan ip route dan ipv6 route serta syarat rekursif (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perintah static route jaringan, host (/32), dan default route (0.0.0.0/0 atau ::/0) secara tepat. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Static route dengan IP next-hop pada jaringan multi-akses Ethernet</li>
    <li>Risiko Proxy ARP bila memakai exit interface saja di Ethernet</li>
    <li>Penggunaan link-local sebagai next-hop IPv6 dengan menyebut exit interface</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Static route default dinyatakan 0.0.0.0/0 (IPv4) atau ::/0 (IPv6) dan hanya dipilih apabila tidak ada prefix lebih panjang yang cocok. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jaringan tujuan dan subnet mask. 2. Pastikan router mengetahui rute ke IP next-hop. 3. Tambahkan static route balik di router tujuan agar komunikasi dua arah berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router cabang membutuhkan akses ke 4 subnet kantor pusat: 10.10.0.0/24, 10.10.1.0/24, 10.10.2.0/24, dan 10.10.3.0/24 melalui next-hop 203.0.113.1. Dengan merangkumnya menjadi satu entri 10.10.0.0/22, jumlah baris konfigurasi berkurang dari 4 menjadi 1 (hemat 75%). Latihan: Hitung pengurangan baris rute bila 8 subnet /24 berurutan diganti satu rute ringkasan /21.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan sintaks static route dalam konteks VRF khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam studi kasus failover ISP MikroTik di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuat static route pergi tanpa menambahkan static route kembali di router lawan sehingga ping timeout.</p>

  </details>

  <details open>
  <summary><h3>D. Floating Static Route untuk Failover Cadangan</h3></summary>

  <p><em>Pengaturan AD lebih tinggi dari protokol dinamis atau rute utama (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang mekanisme rute cadangan otomatis saat jalur utama terputus pada Cisco IOS dan MikroTik. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan AD lebih tinggi dari rute utama (mis. AD 130 > OSPF 110)</li>
    <li>Rute cadangan hanya muncul di tabel routing ketika rute utama hilang</li>
    <li>Pemantauan keaktifan jalur dengan IP SLA atau check-gateway ping</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat agar floating static route tetap standby adalah AD_cadangan > AD_utama. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi AD jalur utama (mis. AD 1 atau AD 110). 2. Tambahkan static route jalur cadangan dengan nilai AD lebih tinggi. 3. Uji pemutusan tautan utama untuk memastikan rute cadangan naik ke tabel routing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kantor memakai OSPF (AD 110) lewat fiber utama dan ingin link LTE cadangan menjadi floating static route. Jika router dipasangi static route AD 125 ke LTE, saat fiber normal rute LTE tersembunyi (AD 125 > 110). Bila bandwidth fiber 100 Mbps dan LTE 20 Mbps, kapasitas saat failover menyisakan (20 / 100) x 100% = 20% dari kapasitas normal. Latihan: Tentukan nilai AD floating static route yang tepat untuk menjadi cadangan bagi eBGP (AD 20) sekaligus kalah dari OSPF (AD 110).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur BFD (Bidirectional Forwarding Detection) sub-detik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peserta pada soal redundansi dan failover pada Bab 13 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menaikkan AD rute cadangan sehingga router terus memilih static route (AD 1) dan mengabaikan jalur utama OSPF.</p>

  </details>

  <details open>
  <summary><h3>E. Troubleshooting Tabel Routing dan Verifikasi Jalur Balik</h3></summary>

  <p><em>Alur pelacakan hop demi hop menggunakan show ip route dan traceroute (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisolasi router tempat paket terputus atau mengalami routing loop melalui analisis simetri rute. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan ping, extended ping, dan traceroute untuk melokalisasi titik putus</li>
    <li>Ciri routing loop pada traceroute: dua hop IP bergantian berulang hingga TTL habis</li>
    <li>Pemeriksaan kesalahan subnet mask atau next-hop salah ketik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap paket IP yang melintasi router mengalami pengurangan nilai Time to Live sebesar 1 (TTL_baru = TTL_lama - 1); paket dibuang bila TTL mencapai 0. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji ping ke default gateway lokal terlebih dahulu. 2. Gunakan traceroute untuk mencatat hop terakhir yang merespons. 3. Periksa tabel routing pada hop tersebut dan pastikan jalur baliknya ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika PC mengirim paket dengan TTL awal 64 dan terjadi routing loop antara Router A dan Router B, paket memantul terus menerus hingga TTL habis setelah tepat 64 lompatan antar-router (32 kali bolak-balik A-B). Latihan: Berapa nilai TTL yang diterima server tujuan apabila paket berasal dari host Windows (TTL awal 128) dan melewati 7 router?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemecahan masalah routing IPv4/IPv6 dasar tingkat sertifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada latihan skenario troubleshooting menyeluruh di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa jalur pergi dari sumber ke tujuan dan lupa mengecek tabel routing balik dari tujuan ke sumber.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 9: OSPFv2 Single-Area dan Pemilihan DR/BDR</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan materi protokol routing dinamis utama pada ujian CCNA 200-301: arsitektur OSPFv2, metrik biaya, state tetangga, dan pemilihan DR/BDR.</p>

  <details open>
  <summary><h3>A. Konsep Link-State, LSDB, dan Status Tetangga OSPF</h3></summary>

  <p><em>Siklus pembentukan adjacency dari Down hingga Full (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan tujuh status neighbor OSPF dan menjelaskan syarat agar adjacency mencapai tahap Full. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status berurutan: Down, Init, 2-Way, ExStart, Exchange, Loading, Full</li>
    <li>Perbedaan hubungan 2-Way antar-DROTHER versus Full dengan DR/BDR</li>
    <li>Persyaratan wajib cocok: Area ID, Hello/Dead interval, subnet mask, autentikasi, MTU</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan broadcast multi-akses berisi N router, jumlah adjacency penuh yang terbentuk melalui DR/BDR adalah 2 x (N - 2) + 1 = 2N - 3, dibandingkan full-mesh N(N - 1) / 2. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek hasil show ip ospf neighbor. 2. Jika tertahan di ExStart/Exchange, periksa kecocokan MTU. 3. Jika tidak muncul sama sekali, cek Area ID dan timer Hello/Dead.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebuah segmen Ethernet dengan 10 router OSPF, mode full-mesh tanpa DR/BDR membutuhkan (10 x 9) / 2 = 45 adjacency. Dengan DR dan BDR, jumlah adjacency penuh hanya (2 x 8) + 1 = 17, menghemat 45 - 17 = 28 hubungan (turun 62,22%). Latihan: Hitung jumlah adjacency penuh dengan DR/BDR versus full-mesh untuk segmen LAN berisi 16 router OSPF.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas OSPFv2 single-area sesuai cakupan CCNA; multi-area OSPF lanjutan dibahas di seri jaringan inti.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar troubleshooting tetangga OSPF pada subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Panik melihat status 2-WAY/DROTHER di show ip ospf neighbor padahal hal itu normal untuk dua router non-DR/BDR.</p>

  </details>

  <details open>
  <summary><h3>B. Penentuan Router ID dan Kalkulasi Cost OSPF</h3></summary>

  <p><em>Prioritas pemilihan RID serta penyesuaian auto-cost reference-bandwidth (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Router ID pemenang dan biaya jalur OSPF dengan referensi bandwidth standar 100 Mbps maupun yang diubah. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan RID: perintah manual router-id, IP tertinggi Loopback up, IP tertinggi fisik up</li>
    <li>Rumus biaya standar: reference-bandwidth / interface-bandwidth (minimum 1)</li>
    <li>Kelemahan default reference 100 Mbps pada tautan 1 Gbps dan 10 Gbps</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai biaya (cost) OSPF dihitung melalui Cost = maks(1, floor(BW_ref / BW_link)) dengan nilai bawaan BW_ref = 100 Mbps. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah ada perintah router-id manual. 2. Periksa reference bandwidth yang dikonfigurasi pada router. 3. Jumlahkan seluruh cost interface keluar sepanjang jalur menuju tujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan default reference bandwidth 100 Mbps, tautan FastEthernet (100 Mbps) bernilai 100 / 100 = 1, GigabitEthernet (1 Gbps) bernilai floor(100 / 1.000) yang dibulatkan minimal 1, dan 10G juga 1 — sehingga OSPF gagal membedakan kecepatan! Jika dinaikkan menjadi 10.000 Mbps (10G), maka 10G = 1, 1G = 10, dan 100M = 100. Latihan: Tentukan nilai cost tautan 100 Mbps, 1 Gbps, dan 40 Gbps bila BW_ref disetel ke 100.000 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas OSPF opaque LSA atau segment routing.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemecahan masalah pemilihan jalur di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah auto-cost reference-bandwidth hanya pada satu router saja sehingga perhitungan jalur menjadi tidak konsisten.</p>

  </details>

  <details open>
  <summary><h3>C. Pemilihan DR dan BDR serta Sifat Non-Preemptive</h3></summary>

  <p><em>Aturan prioritas antarmuka, Router ID, dan multicast 224.0.0.5/224.0.0.6 (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan router DR, BDR, dan DROTHER pada segmen broadcast termasuk dampak router baru bergabung. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas interface default 1 (rentang 0–255; nilai 0 tidak pernah ikut pemilihan)</li>
    <li>Router ID tertinggi menjadi pemenang tie-breaker bila prioritas sama</li>
    <li>Sifat non-preemptive: router baru dengan prioritas lebih tinggi tidak langsung merebut DR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh router OSPF mendengar multicast 224.0.0.5 (AllSPFRouters), sedangkan hanya DR dan BDR yang mendengar 224.0.0.6 (AllDRouters). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Singkirkan router dengan priority 0 dari kandidat DR/BDR. 2. Pilih priority interface tertinggi, lalu RID tertinggi. 3. Pastikan status tidak berubah hingga proses OSPF di-reset atau DR/BDR gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga router menyala serentak di LAN: R1 (prio 1, RID 1.1.1.1), R2 (prio 1, RID 2.2.2.2), R3 (prio 0, RID 9.9.9.9). R3 langsung menjadi DROTHER karena prio 0; R2 menang menjadi DR dan R1 menjadi BDR. Bila 5 menit kemudian R4 (prio 100, RID 4.4.4.4) bergabung, R2 tetap DR karena sifat non-preemptive. Latihan: Siapa yang menjadi BDR bila R2 tiba-tiba mati dalam skenario tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan NBMA Frame Relay lama.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan ketepatan jawaban soal simulasi tipe jaringan broadcast versus point-to-point.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan router baru berprioritas 255 langsung menggantikan DR yang sedang aktif tanpa me-restart proses OSPF.</p>

  </details>

  <details open>
  <summary><h3>D. Konfigurasi OSPFv2 Dasar, Passive Interface, dan Default Route</h3></summary>

  <p><em>Perintah wildcard mask, area 0, dan default-information originate (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfigurasi OSPFv2 single-area secara tepat serta menghemat trafik Hello menggunakan passive-interface. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan wildcard mask = 255.255.255.255 - subnet mask</li>
    <li>Kewajiban passive-interface pada port LAN agar tidak mengirim Hello ke PC</li>
    <li>Distribusi rute default menuju ISP lewat default-information originate</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wildcard mask diperoleh dari komplemen biner subnet mask: tiap oktet w_i = 255 - m_i. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan wildcard mask yang cocok dengan subnet interface. 2. Aktifkan passive-interface default atau pada port LAN tertentu. 3. Verifikasi rute O bertanda O*E2 saat menyebarkan default route.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengaktifkan OSPF pada seluruh interface dalam subnet 192.168.12.64/26 (mask 255.255.255.192), wildcard mask dihitung per oktet: 255-255=0, 255-255=0, 255-255=0, 255-192=63, sehingga perintahnya network 192.168.12.64 0.0.0.63 area 0. Latihan: Hitung wildcard mask tepat untuk subnet 10.20.48.0/20 dan 172.16.80.128/25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas redistribusi dua arah antara OSPF dan BGP.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan konfigurasi static route pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan subnet mask (255.255.255.0) sebagai ganti wildcard mask (0.0.0.255) pada perintah network Cisco IOS.</p>

  </details>

  <details open>
  <summary><h3>E. Troubleshooting OSPFv2 Menggunakan Output CLI</h3></summary>

  <p><em>Diagnosa ketidakcocokan timer, area ID, dan tipe jaringan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kegagalan adjacency OSPF dari perbandingan output show ip ospf interface dan neighbor. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Default timer Ethernet: Hello 10 detik, Dead 40 detik</li>
    <li>Perbedaan tipe jaringan broadcast vs point-to-point menyebabkan masalah tabel rute</li>
    <li>Verifikasi passive-interface yang tidak sengaja dipasang pada link antar-router</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio standar timer OSPF adalah Dead Interval = 4 x Hello Interval pada konfigurasi normal. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan Area ID dan wildcard network statement. 2. Cocokkan nilai Hello dan Dead interval pada kedua sisi. 3. Pastikan tipe jaringan (broadcast vs point-to-point) identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika administrator mengubah Hello timer menjadi 3 detik pada interface broadcast tanpa mengubah sisi lawan (default 10 detik), adjacency langsung putus. Pada nilai Hello 3 detik, Dead interval yang konsisten adalah 4 x 3 = 12 detik. Latihan: Jika Dead timer diubah menjadi 20 detik, berapa Hello timer yang sesuai agar rasio standar tetap terjaga?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup skenario troubleshooting OSPFv2 single-area.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam studi kasus simulasi ujian Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan passive-interface pada link transit antar-router sehingga adjacency langsung menghilang.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 10: Layanan IP Esensial: DHCP, NAT, DNS, NTP, dan Syslog</h2></summary>

<p><strong>Catatan:</strong> Bab ini mencakup domain IP Services (10% bobot CCNA) serta modul DHCP dan NAT penting pada MTCNA.</p>

  <details open>
  <summary><h3>A. Alur Kerja DHCP (DORA) dan DHCP Relay Agent</h3></summary>

  <p><em>Peran Discover, Offer, Request, Acknowledge serta ip helper-address (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pertukaran empat pesan DORA serta cara router meneruskan broadcast DHCP melintasi subnet. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat pesan DORA: Discover (broadcast), Offer, Request (broadcast), Acknowledge</li>
    <li>Penggunaan port UDP 67 (server) dan UDP 68 (klien)</li>
    <li>Fungsi perintah ip helper-address pada interface menghadap klien untuk mengubah broadcast menjadi unicast</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas alamat tersedia dalam pool DHCP dihitung H_pool = H_subnet - N_excluded - N_static. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah host yang dikecualikan (gateway, printer, server). 2. Periksa urutan excluded-address sebelum pool aktif. 3. Pasang ip helper-address pada gateway subnet bila server berada di jaringan lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Subnet 192.168.50.0/24 memiliki 254 host usable. Bila 10 alamat pertama (.1–.10) dicadangkan untuk router/switch dan 5 alamat (.250–.254) untuk server, maka kapasitas dinamis pool DHCP adalah 254 - 10 - 5 = 239 alamat. Dengan pemakaian puncak 180 perangkat, sisa cadangan alamat adalah 239 - 180 = 59 alamat. Latihan: Hitung sisa alamat pada pool /25 jika 12 alamat dikecualikan dan terdapat 98 klien aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur failover DHCP dual-server tingkat enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pengamanan DHCP Snooping pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang ip helper-address pada interface yang mengarah ke DHCP server alih-alih interface yang menghadap klien.</p>

  </details>

  <details open>
  <summary><h3>B. Konsep NAT: Inside/Outside Local dan Global, serta PAT</h3></summary>

  <p><em>Pelacakan translasi alamat IP dan port pada tabel NAT ujian (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keempat istilah alamat NAT Cisco (Inside Local, Inside Global, Outside Local, Outside Global) dan cara kerja PAT. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Static NAT (1-ke-1), Dynamic NAT (banyak-ke-pool), dan PAT/Overload (banyak-ke-1 IP dengan port)</li>
    <li>Identifikasi Inside Local (IP privat asal) versus Inside Global (IP publik setelah NAT)</li>
    <li>Kesalahan klasik: lupa menandai ip nat inside dan ip nat outside</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu alamat IP publik pada PAT secara teoretis menyediakan hingga 65.535 nomor port TCP/UDP (sekitar 64.511 port ephemeral di atas port 1.024) per tujuan unik. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan interface inside dan outside. 2. Identifikasi IP privat klien (Inside Local) dan IP publik router (Inside Global). 3. Periksa Access Control List yang mengizinkan trafik untuk ditranslasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kantor dengan 300 klien aktif masing-masing membuka rata-rata 45 sesi TCP bersamaan menggunakan satu IP publik PAT. Total pemetaan port yang dipakai adalah 300 x 45 = 13.500 port. Terhadap batas praktis 60.000 port sementara, utilisasinya adalah (13.500 / 60.000) x 100% = 22,5%. Latihan: Berapa rata-rata sesi per klien bila 1.200 klien aktif memakai 2 IP publik (kapasitas total 120.000 port) dengan batas utilisasi aman 75%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Carrier-Grade NAT (CGNAT) RFC 6598 secara operasional ISP.</p>

  <h4>Keterkaitan</h4>
  <p>Berkorelasi dengan aturan masquerade dan dst-nat MikroTik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar definisi Inside Global (IP publik kita) dengan Outside Global (IP publik server internet).</p>

  </details>

  <details open>
  <summary><h3>C. DNS, NTP, dan Sinkronisasi Waktu Stratum</h3></summary>

  <p><em>Resolusi nama domain dan pentingnya ketepatan waktu log audit (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran hierarki stratum NTP, perhitungan drift waktu, serta fungsi DNS dalam layanan jaringan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hirarki NTP: Stratum 0 (jam atom/GPS), Stratum 1 (server terhubung langsung), Stratum 2–15</li>
    <li>Resolusi rekursif dan iteratif DNS serta caching TTL</li>
    <li>Kaitan ketepatan jam NTP dengan korelasi log Syslog dan validasi sertifikat TLS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika jam perangkat mengalami penyimpangan d milidetik per jam, akumulasi drift dalam D hari adalah Drift_total = d x 24 x D milidetik. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan perangkat merujuk minimal dua sumber NTP terpercaya. 2. Setel zona waktu lokal (WIB/WITA/WIT) secara seragam. 3. Verifikasi status synchronized pada show ntp status.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah switch tanpa NTP mengalami drift jam 150 milidetik per jam. Dalam 30 hari, selisih waktunya mencapai 150 x 24 x 30 = 108.000 ms = 108 detik (1,8 menit), cukup untuk menggagalkan korelasi log insiden lintas perangkat. Latihan: Hitung total penyimpangan waktu dalam detik selama 45 hari jika drift sebesar 80 milidetik per jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi bind9 DNS otoritatif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keakuratan timestamp Syslog pada subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap NTP Stratum 0 adalah server publik di internet padahal Stratum 0 adalah sumber referensi jam fisik (GPS/atom).</p>

  </details>

  <details open>
  <summary><h3>D. Syslog dan Delapan Tingkat Severity</h3></summary>

  <p><em>Urutan prioritas pesan log dari Emergency (0) hingga Debugging (7) (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan delapan level severity Syslog beserta implikasi volume penyimpanan server log. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debugging</li>
    <li>Menyetel level N akan mencatat level 0 sampai N</li>
    <li>Penggunaan port UDP 514 untuk pengiriman Syslog standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume harian log dapat diperkirakan dengan V = R_pesan x S_avg x 86.400 byte/hari. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan level 4 (Warning) atau 5 (Notice) untuk operasional normal. 2. Hindari level 7 (Debugging) secara permanen di router produksi. 3. Kirim log ke server pusat agar tidak hilang saat perangkat reboot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu router menghasilkan rata-rata 5 pesan log per detik dengan ukuran 180 byte/pesan pada mode Informational, volume per hari adalah 5 x 180 x 86.400 = 77.760.000 byte (77,76 MB/hari). Untuk armada 20 router selama 30 hari, kapasitas penyimpanan yang diperlukan adalah 77,76 x 20 x 30 = 46.656 MB atau 46,66 GB. Latihan: Hitung kebutuhan penyimpanan 14 hari untuk 15 router yang mengirim 3 pesan/detik berukuran 200 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parsing pipeline SIEM/ELK.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menganalisis peringatan keamanan dan link flap di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira level severity 7 berarti paling kritis padahal level 0 (Emergency) adalah tingkat kegawatdaruratan tertinggi.</p>

  </details>

  <details open>
  <summary><h3>E. SNMP (v2c vs v3), SSH, dan Transfer Berkas TFTP/FTP/SCP</h3></summary>

  <p><em>Pembandingan keamanan manajemen perangkat dalam ujian sertifikasi (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih protokol manajemen dan pencadangan konfigurasi yang aman dibanding protokol plaintext lawas. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SNMPv1/v2c berbasis community string plaintext vs SNMPv3 dengan autentikasi & enkripsi</li>
    <li>Perbandingan SSH (TCP 22) vs Telnet (TCP 23)</li>
    <li>Keunggulan SCP (terenkripsi) dibanding TFTP (UDP 69 tanpa autentikasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu transfer cadangan berkas IOS berukuran S MB pada tautan manajemen efektif R Mbps adalah t = (S x 8) / R detik. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nonaktifkan Telnet dan ganti dengan SSHv2 (minimal RSA 2.048 bit). 2. Gunakan SNMPv3 mode authPriv pada lingkungan produksi. 3. Verifikasi hash checksum setelah mengunduh citra firmware.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencadangkan citra firmware Cisco IOS berukuran 450 MB melalui jaringan manajemen efektif 30 Mbps membutuhkan waktu (450 x 8) / 30 = 120 detik (2 menit). Bila dilakukan untuk 12 perangkat secara berurutan, total waktu pemeliharaan adalah 12 x 2 = 24 menit. Latihan: Hitung waktu transfer paralel jika 3 perangkat dapat dicadangkan serentak masing-masing memperoleh 10 Mbps untuk berkas 300 MB.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi manajemen API NETCONF/RESTCONF (dibahas khusus di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan prinsip pengamanan akses manajemen pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan SNMPv2c community string rw dengan nama default private pada router yang terhubung ke internet.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 11: Keamanan Jaringan Dasar, ACL, dan Proteksi Layer 2 CCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas domain Security Fundamentals (15% bobot CCNA), mencakup Access Control List (ACL), Port Security, DHCP Snooping, dan Dynamic ARP Inspection.</p>

  <details open>
  <summary><h3>A. Access Control List (ACL) Standar dan Extended Cisco IOS</h3></summary>

  <p><em>Urutan evaluasi baris atas-ke-bawah serta aturan implicit deny any (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis dan menelusuri aturan Standard ACL (dekat tujuan) dan Extended ACL (dekat sumber) pada soal analisis paket. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standard ACL (1–99, 1.300–1.999) hanya memfilter alamat IP sumber</li>
    <li>Extended ACL (100–199, 2.000–2.699) memfilter IP sumber/tujuan, protokol, dan port</li>
    <li>Keberadaan implicit deny any di bagian paling akhir setiap ACL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pemeriksaan baris rata-rata pada ACL berjumlah N aturan sebelum paket cocok secara acak adalah sekitar (N + 1) / 2 operasi pencocokan. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan aturan paling spesifik di baris paling atas. 2. Pastikan terdapat minimal satu baris permit agar tidak memutus seluruh trafik. 3. Terapkan Standard ACL dekat tujuan dan Extended ACL dekat sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ACL memiliki 19 aturan deny/permit spesifik dan diakhiri permit ip any any. Jika 80% trafik sah langsung cocok di aturan baris ke-1 dan ke-2 (rata-rata 1,5 cek), sedangkan 20% sisanya mencapai baris ke-20 (20 cek), maka rata-rata evaluasi per paket adalah (0,80 x 1,5) + (0,20 x 20) = 1,2 + 4,0 = 5,2 cek/paket. Latihan: Hitung rata-rata cek per paket bila aturan paling sering cocok (85% trafik) dipindahkan ke baris ke-1 dan 15% sisanya mencapai baris ke-12.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Reflexive ACL atau Zone-Based Policy Firewall tingkat CCNP.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama konsep port TCP/UDP pada Bab 2 dan keamanan RouterOS pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan aturan deny ip any any di baris atas atau meletakkan Standard ACL di interface dekat sumber sehingga memblokir tujuan lain yang sah.</p>

  </details>

  <details open>
  <summary><h3>B. Konfigurasi dan Mode Pelanggaran Port Security</h3></summary>

  <p><em>Pembatasan jumlah alamat MAC dan respons protect, restrict, shutdown (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan perilaku ketiga mode violation Port Security serta perhitungan batas maksimum MAC pada port akses. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode protect: membuang frame berlebih tanpa log atau SNMP trap</li>
    <li>Mode restrict: membuang frame, menambah counter pelanggaran, dan mengirim log</li>
    <li>Mode shutdown (default): menempatkan port ke status err-disabled</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas maksimum alamat MAC aman di satu switch 24 port dengan batas M alamat per port adalah T_MAC = 24 x M entri. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah port menjadi switchport mode access sebelum menyalakan port-security. 2. Tentukan batas maximum dan opsi sticky MAC bila dibutuhkan. 3. Pilih mode violation sesuai kebijakan NOC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah switch 48 port menerapkan Port Security dengan maximum 2 (1 PC + 1 IP Phone) per port. Total kapasitas MAC aman di tabel adalah 48 x 2 = 96 alamat. Jika suatu hari 3 port berada dalam mode restrict dan masing-masing menerima 15 frame dari MAC ilegal, counter violation bertambah 3 x 15 = 45 tanpa mematikan port. Latihan: Berapa total maksimum MAC aman pada 3 switch 24 port bila 4 port trunk dikecualikan dan tiap port akses diizinkan 3 MAC?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup autentikasi berbasis sertifikat 802.1X/RADIUS secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mekanisme proteksi Layer 2 sebelum subbab 11.C dan 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan switchport port-security pada port trunk atau port dynamic tanpa mengubahnya ke mode access.</p>

  </details>

  <details open>
  <summary><h3>C. DHCP Snooping dan Konsep Trusted vs Untrusted Port</h3></summary>

  <p><em>Mitigasi serangan rogue DHCP server dan pembatasan laju request (Lammle, 2020)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan port mana yang harus trusted dan untrusted pada topologi switch serta menghitung batas rate-limit DHCP. (Lammle, 2020)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Port mengarah ke DHCP server sah disetel trusted; port pengguna tetap untrusted</li>
    <li>Pembuatan tabel DHCP Snooping Binding Database (MAC, IP, VLAN, port, lease)</li>
    <li>Penerapan rate limit pesan DHCP per detik guna mencegah serangan starvation</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika batas rate limit disetel r paket/detik untuk sebuah port akses, maka volume maksimum pesan DHCP dalam T menit adalah V_max = r x 60 x T paket. (Lammle, 2020)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan DHCP snooping global dan pada VLAN target. 2. Tandai port uplink menuju server DHCP sebagai trusted. 3. Pasang batas rate-limit moderat (mis. 15 pps) pada port akses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada VLAN berisi 200 host, satu port akses disetel limit 10 paket DHCP/detik. Seorang penyerang mencoba membanjiri 500 paket DHCP Discover dalam 1 detik; switch membuang 500 - 10 = 490 paket (98% diblokir) dan menjaga DHCP server tetap responsif. Latihan: Hitung persentase paket yang ditolak jika lonjakan serangan mencapai 250 pps pada port berbatas 15 pps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi Option 82 relay insertion pada penyedia broadband.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat tabel binding untuk Dynamic ARP Inspection pada subbab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menandai port uplink menuju router/DHCP server sebagai trusted sehingga seluruh klien gagal mendapat alamat IP.</p>

  </details>

  <details open>
  <summary><h3>D. Dynamic ARP Inspection (DAI) untuk Pencegahan ARP Spoofing</h3></summary>

  <p><em>Validasi paket ARP menggunakan DHCP Snooping Binding Database (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alur inspeksi ARP pada switch Layer 2 dan syarat integrasinya dengan DHCP Snooping maupun ARP ACL statis. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh port pengguna disetel untrusted; uplink antar-switch trusted</li>
    <li>Validasi pasangan MAC-IP pada frame ARP terhadap tabel binding</li>
    <li>Kebutuhan ARP ACL statis untuk perangkat ber-IP statis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah host sah yang membutuhkan pengecualian ARP ACL adalah N_statis = N_total - N_dhcp. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan dan verifikasi DHCP Snooping terlebih dahulu. 2. Buat ARP ACL untuk server atau printer ber-IP statis. 3. Aktifkan DAI per VLAN dan tandai port uplink antar-switch sebagai trusted.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah VLAN berisi 120 perangkat: 108 perangkat memakai DHCP dan 12 perangkat (printer, server lokal, AP) memakai IP statis. Agar DAI tidak memutus layanan perangkat statis, administrator wajib mendaftarkan 12 entri pada ARP ACL (10% dari total perangkat). Latihan: Jika terdapat 250 host dengan 88% memakai DHCP, berapa jumlah host IP statis yang harus dimasukkan ke ARP ACL?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup keamanan IPv6 RA Guard dan ND Inspection.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan DHCP Snooping (subbab 11.C) dalam soal keamanan akses CCNA.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan DAI tanpa menyediakan ARP ACL bagi host ber-IP statis sehingga konektivitas server lokal langsung terputus.</p>

  </details>

  <details open>
  <summary><h3>E. Standar Keamanan Nirkabel: WPA2, WPA3, dan Arsitektur WLC</h3></summary>

  <p><em>Evolusi enkripsi TKIP/AES/GCMP serta konsep Split-MAC LWAPP/CAPWAP (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme keamanan Wi-Fi (WPA2/WPA3 Personal dan Enterprise) serta arsitektur Lightweight AP pada CCNA. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>WPA2-PSK (AES/CCMP) vs WPA2-Enterprise (802.1X/RADIUS) vs WPA3 (SAE)</li>
    <li>Peran Wireless LAN Controller (WLC) dan tunnel CAPWAP (UDP 5246 kontrol, UDP 5247 data)</li>
    <li>Konsep mode AP: Local, FlexConnect, Sniffer, Rogue Detector</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kecepatan teoretis kanal nirkabel bergantung pada lebar kanal dan skema modulasi; misal overhead enkripsi CCMP menambah 16 byte per frame. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan WPA3 atau minimal WPA2-AES; hindari WEP dan TKIP. 2. Petakan port UDP 5246/5247 pada firewall antara AP dan WLC. 3. Bedakan kebutuhan jaringan kampus (Enterprise) vs rumah/kantor kecil (Personal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah AP mengelola 45 klien aktif dengan rata-rata pengiriman 120 frame/detik per klien, overhead tambahan enkripsi CCMP 16 byte per frame menghasilkan total overhead 45 x 120 x 16 = 86.400 byte/detik atau 0,691 Mbps. Latihan: Hitung total overhead CCMP dalam Mbps untuk 80 klien yang masing-masing mengirim 200 frame/detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan RF site survey Ekahau atau desain antena MIMO tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh cakupan keamanan nirkabel pada ujian CCNA 200-301.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh trafik pengguna nirkabel selalu lewat port UDP 5246 padahal port 5246 adalah control plane dan 5247 adalah data plane.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 12: Fondasi MikroTik RouterOS untuk Ujian MTCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur antarmuka RouterOS, akses manajemen WinBox/CLI, sistem lisensi, serta konfigurasi dasar DHCP dan Bridge yang diujikan pada MTCNA.</p>

  <details open>
  <summary><h3>A. Hierarki Akses RouterOS: WinBox, WebFig, SSH, dan MAC-Telnet</h3></summary>

  <p><em>Manajemen awal aman dan penonaktifan layanan tidak perlu (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode akses manajemen MikroTik yang aman dan mengidentifikasi port bawaan untuk keperluan soal MTCNA. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Port bawaan: WinBox (TCP 8291), WebFig/HTTP (80), HTTPS (443), SSH (22), Telnet (23), API (8728/8729)</li>
    <li>Koneksi Layer 2 via MAC-WinBox ketika router belum memiliki IP</li>
    <li>Pembuatan grup user (read, write, full) dan pembatasan alamat asal IP</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan permukaan serangan (attack surface) dihitung sebagai ((L_awal - L_aktif) / L_awal) x 100%. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masuk lewat WinBox/SSH dan ubah kredensial bawaan admin. 2. Matikan Telnet, FTP, WWW, dan API yang tidak terpakai. 3. Batasi IP sumber pada layanan WinBox dan SSH.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 7 layanan manajemen bawaan RouterOS (Telnet, FTP, WWW, SSH, API, API-SSL, WinBox), administrator mematikan 5 layanan tidak terpakai dan hanya menyisakan SSH serta WinBox. Pengurangan permukaan serangan layanan adalah (5 / 7) x 100% = 71,43%. Latihan: Hitung persentase pengurangan layanan jika dari 8 layanan hanya 2 layanan terenkripsi (SSH dan API-SSL) yang dibiarkan aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen terpusat multi-router skala ISP menggunakan Dude Server lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat akses aman sebelum konfigurasi Bridge dan Firewall di Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka port WinBox 8291 ke seluruh internet publik tanpa aturan filter alamat sumber.</p>

  </details>

  <details open>
  <summary><h3>B. Tingkatan Lisensi RouterOS dan Manajemen Paket/Upgrade</h3></summary>

  <p><em>Perbandingan Level 3, 4, 5, dan 6 serta fungsi Netinstall (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kapabilitas setiap level lisensi RouterOS serta prosedur pemulihan firmware menggunakan Netinstall. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 3 (WISP CPE, tanpa mode AP), Level 4 (AP WISP, 200 user Hotspot), Level 5 (500 user), Level 6 (tanpa batas)</li>
    <li>Perbedaan upgrade paket RouterOS (system package) vs RouterBOARD bootloader firmware</li>
    <li>Penggunaan Netinstall untuk instalasi ulang bersih ketika router gagal booting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pemakaian kuota sesi aktif terhadap batas lisensi dihitung U_lis = (S_aktif / S_maks) x 100%. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek level lisensi perangkat dengan perintah /system license print. 2. Pastikan ruang flash mencukupi sebelum mengunggah paket upgrade. 3. Samakan versi RouterBOARD firmware pasca-reboot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kafe memakai router berlisensi Level 4 dengan batas 200 pengguna Hotspot aktif bersamaan. Saat akhir pekan tercatat 156 perangkat terhubung. Utilisasi lisensinya adalah (156 / 200) x 100% = 78%, menyisakan 44 slot kosong sebelum sistem menolak klien baru. Latihan: Jika jumlah perangkat diproyeksikan tumbuh menjadi 310 sesi serentak, level lisensi minimum mana yang harus dipilih dan berapa persentase utilisasinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema berlangganan Cloud Hosted Router (CHR) P1/P10/P-Unlimited secara komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman pemeliharaan perangkat untuk modul Misc MTCNA pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perintah /system reboot otomatis memperbarui bootloader RouterBOARD tanpa menjalankan /system routerboard upgrade.</p>

  </details>

  <details open>
  <summary><h3>C. Konfigurasi IP Address, DHCP Client, dan DHCP Server MikroTik</h3></summary>

  <p><em>Alur /ip pool, jaringan, DNS, serta status lease static/dynamic (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun layanan pengalamatan otomatis MikroTik dan menganalisis konflik alamat serta masa sewa (lease time). (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur setup: IP Address di interface -> IP Pool -> DHCP Network -> DHCP Server</li>
    <li>Perbedaan dynamic lease dan static lease (make-static)</li>
    <li>Pengaturan add-arp pada DHCP server untuk mengunci pasangan IP-MAC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika masa sewa (lease time) disetel L menit dan terdapat K klien stabil yang memperbarui sewa pada 50% waktu (T1), frekuensi pesan pembaruan adalah F = K / (0,5 x L) per menit. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang alamat IP gateway pada interface LAN/bridge. 2. Buat rentang pool yang tidak memuat alamat IP gateway. 3. Sesuaikan lease time (pendek untuk Wi-Fi tamu, panjang untuk kantor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan Wi-Fi tamu dengan 240 klien aktif dan lease time 60 menit, klien memperbarui sewa rata-rata setiap 30 menit (0,5 x 60). Beban pembaruan adalah 240 / 30 = 8 permintaan/menit. Jika lease time dipangkas menjadi 10 menit, beban naik menjadi 240 / 5 = 48 permintaan/menit (naik 6 kali lipat). Latihan: Hitung jumlah permintaan pembaruan per menit untuk 400 klien dengan lease time 40 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi DHCP Option 43 atau server DHCP berjenjang.</p>

  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan manajemen bandwidth Simple Queue pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan alamat IP router gateway ke dalam rentang /ip pool sehingga terjadi konflik IP saat klien memperoleh alamat pertama.</p>

  </details>

  <details open>
  <summary><h3>D. Backup Biner (.backup) vs Export Skrip (.rsc) dan Keamanan</h3></summary>

  <p><em>Perbedaan kegunaan pemulihan penuh vs migrasi konfigurasi lintas model (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format pencadangan yang tepat untuk pemulihan perangkat identik dibandingkan migrasi ke seri hardware berbeda. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas .backup bersifat biner, terenkripsi opsional, dan terikat pada perangkat identik (termasuk MAC/user)</li>
    <li>Berkas .rsc (hasil /export) berupa teks polos yang dapat dibaca, diedit, dan diimpor ke model lain</li>
    <li>Praktik show-sensitive vs hide-sensitive pada RouterOS v7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pemulihan rata-rata (MTTR) berkas konfigurasi bergantung pada rasio ukuran; skrip teks .rsc jauh lebih ringkas dibanding biner. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat file .backup dengan kata sandi enkripsi untuk arsip lokal. 2. Jalankan /export file=nama untuk dokumentasi perubahan dan migrasi. 3. Simpan salinan di luar perangkat (off-device).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas .backup router berukuran 420 KB sedangkan berkas /export (.rsc) berisi aturan teks berukuran 35 KB. Penghematan ukuran penyimpanan saat mengarsipkan 30 snapshot harian per router dalam format .rsc adalah (420 - 35) x 30 = 11.550 KB (11,55 MB) per router — hemat 91,67%. Latihan: Hitung total penghematan penyimpanan (dalam MB) untuk armada 25 router selama 60 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi backup otomatis Ansible/Oxidized (dibahas pada konsep otomasi Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan administrasi dasar sebelum masuk ke routing MikroTik di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengembalikan file .backup dari RB750 ke CRS326 sehingga menyebabkan benturan interface dan duplikasi alamat MAC.</p>

  </details>

  <details open>
  <summary><h3>E. Alat Diagnostik Bawaan MTCNA: Torch, Ping, Traceroute, dan Profile</h3></summary>

  <p><em>Pengukuran trafik real-time dan beban CPU untuk pemecahan masalah (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih utilitas diagnostik RouterOS yang paling tepat saat menghadapi lonjakan trafik atau beban CPU tinggi. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Torch: memantau aliran IP, protokol, port, dan kecepatan TX/RX per interface</li>
    <li>Tool Profile: memisahkan pemakaian CPU berdasarkan subsistem (firewall, queuing, ethernet)</li>
    <li>Ping dan Traceroute dengan parameter src-address dan routing-table</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase beban CPU akibat pemrosesan paket L3 dihitung dari P_L3 = P_firewall + P_routing + P_queuing. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan /tool profile untuk mengetahui subsistem penyebab lonjakan CPU. 2. Gunakan Torch pada interface tersibuk untuk menemukan IP atau port dominan. 3. Pastikan alat Torch segera dimatikan setelah selesai agar tidak membebani CPU.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat keluhan koneksi lambat terjadi, /tool profile mencatat total CPU 88%: firewall 34%, queuing 28%, ethernet 14%, management 7%, lainnya 5%. Kontribusi pemrosesan paket L3 (firewall + queuing) adalah 34 + 28 = 62% dari seluruh CPU (atau 70,45% dari beban aktif 88%). Latihan: Jika total CPU 75% dengan firewall 25%, routing 15%, queuing 20%, hitung porsi beban L3 terhadap total kapasitas CPU dan terhadap beban aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas packet sniffer eksternal Wireshark secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung latihan troubleshooting terpadu pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jendela Torch aktif di banyak sesi WinBox terus-menerus sehingga justru menambah beban CPU router produksi.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 13: Routing Dasar, Static Route, dan Failover pada MTCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembacaan flag tabel rute RouterOS, jarak rute (Distance), check-gateway, serta mekanisme failover dual-ISP yang sering muncul pada ujian MTCNA.</p>

  <details open>
  <summary><h3>A. Membaca Flag Tabel Routing RouterOS (D, A, C, S, O, B)</h3></summary>

  <p><em>Arti kode status aktif, dinamis, terhubung, dan statis (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan setiap flag rute pada perintah /ip route print untuk memastikan rute aktif mana yang digunakan. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D (Dynamic), A (Active), C (Connected), S (Static), r (RIP), o (OSPF), b (BGP)</li>
    <li>Perbedaan rute aktif (AS) versus rute cadangan/tidak aktif (S)</li>
    <li>Prioritas pemilihan rute: prefix terpanjang terlebih dahulu, lalu Distance terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua entri rute identik sama-sama memenuhi syarat, entri aktif adalah yang memiliki nilai Distance d = min(d_1, d_2). (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa prefix tujuan yang paling spesifik. 2. Cek apakah rute memiliki flag A (Active) dan S (Static). 3. Bila tidak aktif, periksa keterjangkauan gateway (unreachable).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada /ip route print terdapat tiga entri untuk 0.0.0.0/0: ISP-1 (Distance 1, status unreachable), ISP-2 (Distance 2, reachable), dan ISP-3 (Distance 3, reachable). Rute yang mendapat flag AS (Active Static) adalah ISP-2 karena ISP-1 tidak terjangkau dan Distance 2 < 3. Latihan: Jika rute spesifik 10.20.0.0/16 memiliki Distance 10 dan 0.0.0.0/0 memiliki Distance 1, rute mana yang dipakai paket menuju 10.20.5.8?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas BGP route filter atau OSPF multi-area pada MTCRE.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep Longest Prefix Match Cisco pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rute dengan Distance 1 selalu menang meskipun statusnya invalid/unreachable atau prefix-nya lebih pendek.</p>

  </details>

  <details open>
  <summary><h3>B. Konfigurasi Default Route dan Gateway Check (Ping/ARP)</h3></summary>

  <p><em>Deteksi putusnya koneksi hulu tanpa menunggu interface fisik mati (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang mekanisme deteksi gangguan ISP menggunakan parameter check-gateway=ping dan recursive routing dasar. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limitasi link fisik Ethernet yang tetap running walau modem ISP putus internet</li>
    <li>Opsi check-gateway=ping mengirim probe tiap 10 detik dan memicu failover setelah kegagalan beruntun</li>
    <li>Konsep target-scope dan scope pada recursive routing sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan interval probe check-gateway t_p = 10 detik dan toleransi k = 2 kegagalan berturut-turut, waktu deteksi dasar adalah T_det = k x t_p = 20 detik. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ISP utama dengan Distance 1 dan check-gateway=ping. 2. Tetapkan ISP cadangan dengan Distance 2. 3. Untuk pemantauan hingga internet publik (bukan sekadar modem), gunakan recursive route ke host eksternal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kantor memiliki uptime tautan ISP utama 99,5% dalam satu bulan (30 hari = 43.200 menit), durasi gangguan ISP utama adalah 0,005 x 43.200 = 216 menit. Dengan failover otomatis ke ISP kedua ber-uptime 99,5% yang independen, peluang keduanya putus bersamaan turun menjadi 0,005 x 0,005 = 0,000025 (downtime bersama hanya 1,08 menit/bulan). Latihan: Hitung estimasi downtime bulanan gabungan untuk dua ISP independen dengan uptime masing-masing 99,2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konsep dasar untuk MTCNA; rekayasa ECMP dan PCC kompleks dirujuk ke Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan ketahanan koneksi pada subbab 13.C dan 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa ping ke IP modem lokal (192.168.1.1) sehingga failover gagal terjadi saat jalur fiber di luar modem putus.</p>

  </details>

  <details open>
  <summary><h3>C. Konsep Policy-Based Routing dan Routing Table Sederhana</h3></summary>

  <p><em>Pemisahan jalur trafik berdasarkan sumber jaringan atau tanda mangle (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan routing mark atau tabel routing terpisah diperlukan untuk mengarahkan trafik tertentu ke ISP khusus. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan routing berbasis tujuan (destination-based) vs berbasis sumber/layanan</li>
    <li>Penggunaan routing-mark (RouterOS v6) atau routing-table (RouterOS v7)</li>
    <li>Syarat FastTrack tidak boleh diterapkan pada trafik yang memakai mangle routing</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi beban dua tautan R_1 dan R_2 dalam proporsi b_1 : b_2 mengalokasikan fraksi trafik f_1 = R_1 / (R_1 + R_2). (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel routing khusus untuk ISP kedua. 2. Tandai trafik dengan mangle prerouting (jika memakai penandaan koneksi/rute). 3. Pastikan trafik lokal LAN dikecualikan agar komunikasi antar-subnet tidak terlempar ke internet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sekolah memiliki ISP-A berkecepatan 120 Mbps dan ISP-B berkecepatan 80 Mbps. Total kapasitas adalah 200 Mbps. Fraksi beban proporsional untuk ISP-A adalah (120 / 200) x 100% = 60% dan untuk ISP-B adalah 40%. Latihan: Tentukan rasio pembagian aliran (paling sederhana) jika ISP-A sebesar 150 Mbps dan ISP-B sebesar 50 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi skrip failover PCC penuh secara baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Berkorelasi dengan pemrosesan firewall mangle pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan trafik ke subnet LAN lokal dari aturan routing mark sehingga pengguna gagal mengakses server lokal.</p>

  </details>

  <details open>
  <summary><h3>D. Equal-Cost Multi-Path (ECMP) pada RouterOS</h3></summary>

  <p><em>Pembagian jalur dengan menuliskan beberapa gateway pada satu rute (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelebihan dan keterbatasan pembagian beban ECMP per pasangan sumber-tujuan pada jaringan kecil. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan beberapa gateway dalam satu baris default route (RouterOS v6/v7)</li>
    <li>Pembagian beban per pasangan IP (per-connection hash) agar sesi tidak melompat-lompat</li>
    <li>Penanganan gateway tidak simetris dengan mengulang IP gateway lebih cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio alokasi bandwidth pada ECMP dengan pengulangan entri n_1 dan n_2 adalah n_1 : n_2. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kapasitas dan latensi kedua tautan sebanding. 2. Masukkan rasio pengulangan gateway bila bandwidth asimetris (mis. 2:1). 3. Perhatikan potensi perubahan IP sumber publik pada sesi HTTPS/perbankan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua ISP dengan rasio kapasitas 100 Mbps : 50 Mbps (2 : 1), konfigurasi ECMP memasukkan gateway ISP-1 sebanyak 2 kali dan gateway ISP-2 sebanyak 1 kali. Dari 300 aliran koneksi baru yang tersebar merata, ISP-1 menerima (2 / 3) x 300 = 200 aliran dan ISP-2 menerima 100 aliran. Latihan: Berapa pengulangan minimal masing-masing gateway untuk menyeimbangkan tautan 120 Mbps dan 90 Mbps?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario ECMP BGP datacenter.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis load balancing dasar dan pemecahan masalah koneksi bank/HTTPS.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode per-packet load balancing untuk koneksi HTTPS sehingga sesi perbankan sering putus.</p>

  </details>

  <details open>
  <summary><h3>E. Debugging Masalah Routing MikroTik di Skenario Ujian</h3></summary>

  <p><em>Pemeriksaan sistematis rute, ARP, dan aturan masquerade (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurai alasan klasik mengapa router MikroTik bisa ping ke internet tetapi klien LAN tidak dapat mengakses internet. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ping dari router (sumber IP publik) vs ping dengan src-address IP LAN</li>
    <li>Verifikasi apakah default gateway pada klien sesuai IP LAN router</li>
    <li>Pemeriksaan aturan NAT masquerade pada out-interface yang benar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju keberhasilan ping dihitung P_sukses = ((N_kirim - N_hilang) / N_kirim) x 100%. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji ping dari klien ke IP LAN router. 2. Uji ping dari router ke 8.8.8.8 dan dari router dengan src-address=IP_LAN. 3. Periksa log firewall filter dan aturan NAT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat pengujian dengan 200 paket ICMP ke gateway ISP tercatat 14 paket hilang. Tingkat packet loss adalah (14 / 200) x 100% = 7%, atau tingkat keberhasilan 93%. Angka packet loss di atas 2% biasanya sudah mengganggu panggilan VoIP dan permainan daring. Latihan: Hitung jumlah paket maksimum yang boleh hilang dari 500 paket uji agar packet loss tetap di bawah 1,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik routing dan konektivitas tingkat ujian MTCNA.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan kerangka troubleshooting menyeluruh Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan ping dari terminal router tanpa menyertakan src-address LAN sehingga kegagalan NAT tidak terdeteksi.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 14: Firewall Filter, NAT, dan Connection Tracking MTCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan salah satu domain terpenting dalam ujian MTCNA yang menguji logika rantai input/forward/output, status koneksi, serta urutan pemrosesan NAT.</p>

  <details open>
  <summary><h3>A. Arsitektur Chain Firewall: Input, Forward, dan Output</h3></summary>

  <p><em>Penentuan chain yang tepat berdasarkan asal dan tujuan paket (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan setiap skenario trafik ke dalam chain input, forward, atau output secara tanpa ragu. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Chain input: paket yang ditujukan ke router itu sendiri (mis. WinBox, SSH, DNS router)</li>
    <li>Chain forward: paket yang hanya melintasi router (mis. LAN menuju internet)</li>
    <li>Chain output: paket yang berasal dari router itu sendiri (mis. ping dari terminal router)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total evaluasi aturan firewall per detik pada router adalah E_s = P_s x R_avg, dengan P_s paket/detik dan R_avg rata-rata aturan yang dilalui. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan apakah tujuan akhir paket adalah alamat IP milik router (input). 2. Jika bukan milik router dan bukan berasal dari router, gunakan forward. 3. Gunakan output hanya untuk trafik keluar milik router.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router melayani trafik forward 40.000 paket/detik. Jika seorang administrator membiarkan 25 aturan tanpa established/related di atas sehingga rata-rata evaluasi adalah 18 aturan/paket, router melakukan 40.000 x 18 = 720.000 cek/detik. Dengan menempatkan accept established/related di posisi ke-1 (85% trafik cocok di 1 cek), rata-rata cek turun menjadi (0,85 x 1) + (0,15 x 18) = 3,55 cek/paket (turun 80,28%). Latihan: Hitung jumlah cek/detik yang dihemat bila trafik forward 60.000 pps turun dari rata-rata 20 cek menjadi 4 cek.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur bridge firewall ebtables secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama seluruh aturan pengamanan MTCNA di subbab 14.B hingga 14.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Memblokir akses WinBox ke router menggunakan chain forward alih-alih chain input.</p>

  </details>

  <details open>
  <summary><h3>B. Connection Tracking dan State Paket (New, Established, Related, Invalid)</h3></summary>

  <p><em>Optimasi performa stateful firewall RouterOS (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan keempat status connection tracking untuk membangun firewall stateful yang cepat dan aman. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>New: paket pertama pembentuk sesi koneksi baru</li>
    <li>Established: paket lanjutan dari sesi yang sudah tercatat di tabel koneksi</li>
    <li>Related: koneksi baru yang terkait sesi ada (mis. ICMP error atau FTP data); Invalid: paket cacat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemakaian memori tabel connection tracking kira-kira M_ct = N_sesi x S_entri byte (umumnya sekitar 250–350 byte per entri). (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan aturan accept established,related,untracked di baris teratas input dan forward. 2. Buang paket invalid segera setelahnya. 3. Filter koneksi new secara spesifik di baris bawahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router ISP mengelola 80.000 sesi connection tracking bersamaan dengan ukuran rata-rata 320 byte per entri. Konsumsi RAM khusus tabel koneksi adalah 80.000 x 320 = 25.600.000 byte atau 25,6 MB. Latihan: Berapa MB RAM yang dipakai jika beban puncak melonjak menjadi 250.000 sesi dengan ukuran 300 byte per entri?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning timeout TCP/UDP connection tracking di router core ISP.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan aturan FastTrack pada subbab 14.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan aturan drop invalid sebelum aturan accept established/related secara salah tanpa mengerti efek urutan.</p>

  </details>

  <details open>
  <summary><h3>C. SRC-NAT, Masquerade, dan DST-NAT (Port Forwarding)</h3></summary>

  <p><em>Translasi alamat keluar dan penerusan port server internal (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kapan memakai masquerade versus src-nat serta menyusun aturan dst-nat port forwarding dengan benar. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masquerade digunakan saat IP publik WAN bersifat dinamis (DHCP/PPPoE)</li>
    <li>Src-nat (to-addresses) lebih efisien untuk IP publik statis karena tidak menghapus tabel koneksi saat link flap</li>
    <li>Dst-nat pada chain dstnat untuk meneruskan port publik menuju server lokal LAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang perjalanan pemrosesan NAT hanya mengevaluasi paket pertama (state new) per sesi koneksi; paket berikutnya langsung mengikuti tabel koneksi. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah IP WAN statis (pakai src-nat) atau dinamis (pakai masquerade). 2. Sertakan out-interface atau out-interface-list=WAN agar tidak me-NAT trafik lokal. 3. Pastikan aturan dst-nat diikuti izin di filter forward bila default drop aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah server CCTV lokal di 192.168.10.50:8080 dibuka ke luar melalui IP publik router port 9080 memakai dst-nat. Bila 50 pengguna jarak jauh masing-masing membuka 2 koneksi, hanya 100 paket SYN pertama yang dievaluasi aturan NAT sementara 99.900 paket berikutnya langsung diterjemahkan melalui tabel koneksi (hemat 99,9% evaluasi rule NAT). Latihan: Hitung persentase paket yang perlu dievaluasi aturan NAT bila 1 koneksi mentransfer 2.000 paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan Hairpin NAT ganda untuk skenario multiserver kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Setara konseptual dengan NAT/PAT Cisco pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat aturan masquerade tanpa menyebut out-interface sehingga seluruh trafik antar-LAN juga berubah menjadi IP router.</p>

  </details>

  <details open>
  <summary><h3>D. Address List dan Filter Lapisan Akses Berkelompok</h3></summary>

  <p><em>Penyederhanaan aturan firewall menggunakan daftar IP dinamis (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan banyak subnet atau IP pengganggu ke dalam address-list agar aturan firewall ringkas dan efisien. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan src-address-list dan dst-address-list sebagai pengganti puluhan baris aturan terpisah</li>
    <li>Pengisian address-list dinamis dengan parameter timeout (mis. port scanner blocker)</li>
    <li>Penerapan daftar IP RFC 1918 (bogon) untuk pengamanan interface WAN</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan jumlah baris aturan firewall akibat pengelompokan K alamat menjadi 1 aturan adalah D = K - 1 baris. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat address-list dengan nama deskriptif (mis. ADMIN_IP, BOGON_LIST). 2. Rujuk daftar tersebut pada satu baris firewall filter. 3. Gunakan opsi timeout agar IP terblokir otomatis bersih setelah masa sanksi selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika administrator harus memblokir 48 alamat IP botnet yang berbeda, penulisan satu-per-satu menghasilkan 48 baris filter berurutan. Dengan memindahkannya ke address-list BOTNET, jumlah baris aturan turun menjadi 1 baris (penghematan 47 baris atau 97,92% lebih ringkas). Latihan: Hitung penghematan persentase baris aturan jika 20 grup subnet digabung menjadi 2 aturan berbasis address-list.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi daftar ancaman eksternal BGP/Feed otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan efisiensi pembacaan dan eksekusi aturan di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan alamat IP terlalu luas ke dalam address-list blacklist sehingga ikut memblokir gateway ISP atau server DNS sendiri.</p>

  </details>

  <details open>
  <summary><h3>E. Diagram Packet Flow Dasar MikroTik RouterOS</h3></summary>

  <p><em>Urutan pemrosesan dari Prerouting, Input/Forward, hingga Postrouting (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak urutan lintasan paket saat melewati prerouting (dstnat), routing decision, filter (forward/input), dan postrouting (srcnat). (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dstnat dijalankan sebelum keputusan routing (sebelum forward filter melihat IP lokal tujuan)</li>
    <li>Srcnat dijalankan di postrouting setelah seluruh filter forward selesai</li>
    <li>Implikasi urutan tersebut terhadap pencocokan dst-address dan src-address di firewall filter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika paket masuk melewati prerouting -> dstnat -> routing -> forward -> postrouting -> srcnat, maka IP tujuan pada forward filter sudah merupakan IP hasil dstnat (IP lokal server). (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah paket telah diubah oleh dstnat sebelum menulis aturan filter forward. 2. Gunakan connection-nat-state=dstnat pada filter forward untuk mengizinkan seluruh trafik port-forwarding dengan satu baris. 3. Ingat bahwa srcnat belum terjadi ketika filter forward berjalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paket dari internet menuju IP publik 203.0.113.10:8080 diubah oleh dstnat menjadi 192.168.1.20:80. Jika administrator membuat 4 tahap log pelacakan (prerouting, routing, forward, postrouting), ada tepat 2 tahap (routing dan forward) yang sudah melihat IP tujuan 192.168.1.20, sedangkan 1 tahap terakhir (postrouting) menjalankan srcnat bila diperlukan. Latihan: Alamat IP sumber mana yang dilihat oleh aturan firewall filter forward untuk paket dari klien LAN 192.168.1.50 menuju 8.8.8.8?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas jalur packet flow IPv4 L3 inti untuk ujian MTCNA (tanpa IPsec/bridge L2 kompleks).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan urutan evaluasi aturan NAT sebelum trafik masuk ke antrean Queue pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis aturan firewall filter forward untuk mengizinkan port-forwarding dengan memakai IP publik router sebagai dst-address padahal sudah diubah menjadi IP privat server.</p>

  </details>

  <details open>
  <summary><h3>F. FastTrack Connection dan Interaksinya dengan Simple Queue</h3></summary>

  <p><em>Peningkatan throughput CPU serta konsekuensi pemintasan antrean (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat kecepatan FastTrack pada RouterOS sekaligus mengapa FastTrack memutus kerja Simple Queue dan mangle. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FastTrack melompati pemrosesan connection tracking, firewall, mangle, dan Simple Queue untuk paket established/related</li>
    <li>Beban CPU turun drastis pada router kelas SOHO dengan koneksi broadband cepat</li>
    <li>Aturan seleksi FastTrack: jangan diterapkan pada trafik yang butuh manajemen bandwidth</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan siklus CPU per paket melalui FastTrack mencapai sekitar R_save = (C_normal - C_ft) / C_normal x 100%. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi apakah router menggunakan Simple Queue atau policy routing. 2. Jika hanya memakai firewall dasar + NAT, aktifkan FastTrack di baris atas forward. 3. Kecualikan subnet yang wajib dilimitasi bila FastTrack tetap ingin dipakai selektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah router SOHO pada koneksi 300 Mbps mengalami beban CPU 85% tanpa FastTrack. Setelah FastTrack diaktifkan, beban CPU turun menjadi 22%. Penurunan beban relatif adalah (85 - 22) / 85 x 100% = 74,12%. Latihan: Jika kapasitas tanpa FastTrack mentok di 280 Mbps dan dengan FastTrack mencapai 700 Mbps, hitung persentase kenaikan kapasitas throughput-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi Queue Tree khusus FastTrack bypass multi-ISP.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bug klasik pada bab manajemen bandwidth (Bab 15) ketika limitasi Simple Queue tampak tidak bekerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan FastTrack di router sekolah lalu bingung karena limitasi Simple Queue per siswa hanya mencatat sedikit trafik atau tidak membatasi kecepatan.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 15: Manajemen Bandwidth (QoS): Simple Queue dan Burst MTCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembatasan kecepatan, konsep HTB (Token Bucket), batas limit-at vs max-limit, serta rumus burst yang kerap keluar di soal hitungan MTCNA.</p>

  <details open>
  <summary><h3>A. Parameter Target, Max-Limit, dan Limit-At pada Simple Queue</h3></summary>

  <p><em>Perbedaan batas garansi (CIR) dan batas maksimum (MIR) (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai alokasi bandwidth terjamin (limit-at) dan batas puncak (max-limit) pada hierarki antrean. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target menentukan subnet atau IP yang dibatasi (upload = rx ke router, download = tx dari router)</li>
    <li>Limit-at (CIR): bandwidth minimum yang dijamin saat jaringan padat</li>
    <li>Max-limit (MIR): batas kecepatan maksimum saat masih ada sisa bandwidth induk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain hierarki antrean yang sehat, jumlah limit-at seluruh child harus memenuhi sum(limit-at_i) <= max-limit_parent. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu parent queue sesuai kapasitas langganan ISP nyata. 2. Bagikan limit-at ke child sehingga totalnya tidak melebihi kapasitas parent. 3. Setel max-limit child agar bisa meminjam sisa bandwidth kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kantor berlangganan 100 Mbps (parent max-limit 100M) untuk 5 divisi. Jika tiap divisi diberi limit-at 15M dan max-limit 50M, maka total garansi adalah 5 x 15 = 75 Mbps (<= 100 Mbps, aman!). Sisa 25 Mbps dibagi dinamis oleh HTB kepada divisi yang aktif membutuhkan hingga puncak 50M. Latihan: Periksa apakah alokasi 8 child masing-masing limit-at 10M valid untuk parent berkapasitas 70M, dan hitung selisih oversubscription-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas QoS DSCP/DiffServ tingkat core carrier MPLS.</p>

  <h4>Keterkaitan</h4>
  <p>Berkorelasi langsung dengan pengecualian FastTrack pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jumlah limit-at seluruh child melebihi max-limit parent sehingga jaminan kecepatan menjadi palsu.</p>

  </details>

  <details open>
  <summary><h3>B. Konsep Burst: Burst-Limit, Burst-Threshold, dan Burst-Time</h3></summary>

  <p><em>Perhitungan durasi burst efektif tanpa terjebak salah kaprah burst-time (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan rata-rata pembanding serta lama waktu burst sebenarnya pada soal hitungan khas MTCNA. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Burst aktif ketika rata-rata trafik selama burst-time berada di bawah burst-threshold</li>
    <li>Perbedaan krusial: burst-time adalah jendela waktu perhitungan rata-rata, bukan lama durasi burst penuh</li>
    <li>Rumus durasi burst aktual dari kondisi diam menuju penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari kondisi trafik nol (diam), durasi burst aktual dapat didekati dengan t_burst = (burst-threshold x burst-time) / burst-limit. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan burst-limit >= max-limit dan burst-threshold <= max-limit. 2. Hitung laju rata-rata jendela waktu burst-time. 3. Gunakan rumus durasi aktual untuk memprediksi kapan kecepatan turun kembali ke max-limit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah klien memiliki max-limit = 4 Mbps, burst-limit = 8 Mbps, burst-threshold = 3 Mbps, dan burst-time = 16 detik. Dari kondisi diam, durasi klien dapat menikmati kecepatan penuh 8 Mbps adalah t_burst = (3 x 16) / 8 = 6 detik — bukan 16 detik! Setelah 6 detik, kecepatan otomatis diturunkan ke 4 Mbps. Latihan: Hitung durasi burst penuh untuk max-limit 10M, burst-limit 20M, burst-threshold 8M, dan burst-time 20 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan aproksimasi linear ideal standar soal ujian MTCNA.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan desain paket langganan ISP pada Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira burst-time = 16 detik berarti klien pasti mendapatkan burst-limit selama tepat 16 detik penuh.</p>

  </details>

  <details open>
  <summary><h3>C. Priority Antrean dan Urutan Parent-Child HTB</h3></summary>

  <p><em>Mekanisme prioritas 1 (tertinggi) hingga 8 (terendah) hanya untuk child (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan parameter priority bekerja dalam algoritma Hierarchical Token Bucket (HTB) RouterOS. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai priority 1 tertinggi dan 8 terendah (default 8)</li>
    <li>Priority tidak memiliki efek pada parent tanpa child dan tidak melampaui limit-at</li>
    <li>Semua child memenuhi limit-at dulu sebelum sisa bandwidth diperebutkan berdasarkan priority</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa bandwidth yang diperebutkan berdasar prioritas adalah B_sisa = max-limit_parent - sum(limit-at_aktif). (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu buat parent queue dan tempatkan trafik dalam child queue terpisah. 2. Beri prioritas 1–2 untuk VoIP/DNS dan 7–8 untuk unduhan massal. 3. Pastikan limit-at setiap child terisi secara rasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Parent berkapasitas 50 Mbps memiliki Child A (VoIP: limit-at 5M, max-limit 15M, priority 1) dan Child B (Unduh: limit-at 10M, max-limit 50M, priority 8). Saat keduanya meminta penuh, sistem memenuhi limit-at dulu (5 + 10 = 15M). Sisa 35M ditawarkan ke Child A (priority 1) hingga batas max-limit 15M (tambah 10M), lalu sisa 25M diberikan ke Child B (total Child B = 35M). Latihan: Hitung alokasi akhir Child A (limit-at 10M, max 30M, prio 2) dan Child B (limit-at 20M, max 60M, prio 6) di bawah parent 60M saat keduanya meminta penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan antrean SFQ atau fq-codel tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Terintegrasi dengan arsitektur Simple Queue pada subbab 15.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel priority=1 pada Simple Queue tunggal yang berdiri sendiri lalu mengharapkan trafik tersebut mengalahkan trafik lain.</p>

  </details>

  <details open>
  <summary><h3>D. Konsep PCQ (Per Connection Queue) untuk Pembagian Merata</h3></summary>

  <p><em>Pembagian bandwidth otomatis per klien dengan pcq-rate (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung alokasi bandwidth dinamis per pengguna menggunakan tipe antrean PCQ ketika jumlah klien berubah-ubah. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PCQ mengelompokkan aliran berdasarkan classifier (dst-address untuk download, src-address untuk upload)</li>
    <li>pcq-rate=0 membagi seluruh bandwidth yang tersedia secara merata kepada klien aktif</li>
    <li>Penghematan konfigurasi dibanding membuat ratusan Simple Queue statis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika pcq-rate = 0, bandwidth efektif per klien aktif N pada tautan B_total adalah B_klien = B_total / N. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan src-address sebagai classifier untuk antrean upload dan dst-address untuk download. 2. Setel pcq-rate=0 untuk pembagian elastis murni atau beri batas angka untuk plafon per klien. 3. Verifikasi pcq-total-limit cukup besar untuk seluruh klien aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laboratorium berkapasitas 120 Mbps memakai PCQ dengan pcq-rate=0. Saat 12 siswa aktif mengunduh serentak, masing-masing menerima 120 / 12 = 10 Mbps. Ketika 24 siswa aktif lagi (total 36 siswa), kecepatan otomatis menyesuaikan menjadi 120 / 36 = 3,33 Mbps per siswa tanpa mengubah satu pun aturan antrean. Latihan: Hitung kecepatan per klien jika 40 klien aktif berbagi tautan 200 Mbps dengan pcq-rate dibatasi maksimal 4 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan Queue Tree gabungan mangle per protokol game.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman manajemen bandwidth dinamis bagi peserta MTCNA.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar classifier src-address untuk arah download sehingga seluruh trafik unduhan dari satu server web terhitung sebagai satu klien saja.</p>

  </details>

  <details open>
  <summary><h3>E. Urutan Evaluasi Simple Queue dan Pembacaan Indikator Warna</h3></summary>

  <p><em>Membaca status hijau, kuning, merah pada antrean WinBox (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan arti indikator warna beban antrean serta dampak urutan posisi Simple Queue dari atas ke bawah. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi Simple Queue berurutan dari baris paling atas menuju bawah (first-match)</li>
    <li>Arti warna: hijau (0–50% max-limit), kuning (51–75%), merah (>75%)</li>
    <li>Posisi bypass lokal LAN harus ditaruh di atas queue pembatasan internet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase utilisasi antrean U = (Rate_aktual / Max_Limit) x 100% menentukan kelas indikator warna. (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan queue pengecualian (trafik lokal LAN/server) paling atas. 2. Letakkan queue IP spesifik di atas queue subnet luas. 3. Pantau indikator warna pada jam sibuk untuk mengevaluasi kebutuhan upgrade.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu antrean memiliki max-limit 20 Mbps dan sedang melewatkan trafik 16,4 Mbps. Utilisasinya adalah (16,4 / 20) x 100% = 82%, sehingga ikon pada WinBox menyala merah (di atas ambang 75%). Bila kecepatan turun ke 12 Mbps (60%), warna berubah kuning. Latihan: Tentukan persentase utilisasi dan warna indikator untuk trafik 9 Mbps pada queue berbatas 20 Mbps dan trafik 14 Mbps pada queue 20 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aturan urutan dasar Simple Queue RouterOS.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis troubleshooting kecepatan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh queue target subnet /24 di atas queue khusus manajer /32 sehingga aturan khusus manajer tidak pernah tersentuh.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 16: Wireless, Tunneling MTCNA, serta Otomasi Jaringan CCNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan dua modul spesifik akhir: Wireless/PPPoE/Tunnel pada MTCNA dan Automation & Programmability (10% bobot) pada CCNA 200-301.</p>

  <details open>
  <summary><h3>A. Dasar Wireless 802.11 pada MTCNA: Mode, Kanal, dan Keamanan</h3></summary>

  <p><em>Mode station, ap-bridge, bridge, serta pemilihan kanal 2,4 GHz non-tumpang tindih (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mode kerja interface wireless MikroTik serta menghindari interferensi kanal 2,4 GHz. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode ap-bridge (banyak klien, butuh lisensi L4+), bridge (1 klien PtP, L3+), station/station-bridge</li>
    <li>Tiga kanal non-overlapping 2,4 GHz: kanal 1, 6, dan 11 (lebar 20 MHz)</li>
    <li>Security profile WPA2-PSK dengan enkripsi aes-ccm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pita 2,4 GHz, jarak pusat antar-kanal berurutan hanya 5 MHz sementara lebar satu kanal standar adalah 20 MHz, sehingga kanal yang tidak saling bertindih berjarak minimal 25 MHz (5 kanal). (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih mode sesuai jumlah klien dan level lisensi. 2. Gunakan hanya kanal 1, 6, atau 11 pada 2,4 GHz untuk mengurangi co-channel interference. 3. Kunci kekuatan sinyal (tx-power) dan keamanan WPA2-AES.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah gedung menempatkan 9 Access Point 2,4 GHz dengan lebar 20 MHz menggunakan rencana 3 kanal (1, 6, 11) yang seimbang, setiap kanal hanya digunakan oleh 9 / 3 = 3 AP. Bila seluruhnya memakai kanal default 1, kepadatan interferensi meningkat 3 kali lipat. Latihan: Hitung pemisahan frekuensi tengah (dalam MHz) antara kanal 1 (2.412 MHz) dan kanal 6 (2.437 MHz) serta kanal 11 (2.462 MHz).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol proprietary Nv2/Nstreme lanjutan di tautan jarak jauh WISP.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan level lisensi pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kanal 2, 3, atau 4 pada pita 2,4 GHz sehingga menimbulkan interferensi tumpang tindih dengan kanal 1 sekaligus kanal 6.</p>

  </details>

  <details open>
  <summary><h3>B. Konsep Tunnel: PPPoE, PPTP, L2TP, dan VPN Aman</h3></summary>

  <p><em>Arsitektur PPPoE server-client untuk distribusi pelanggan ISP (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran PPPoE dan tunnel VPN dasar serta menghitung pengaruh overhead enkapsulasi terhadap MTU. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PPPoE menggabungkan autentikasi PPP (PAP/CHAP) di atas frame Ethernet tanpa memerlukan DHCP</li>
    <li>Perbandingan keamanan PPTP (usang) versus L2TP/IPsec dan WireGuard</li>
    <li>Komponen PPP Secrets, PPP Profiles, dan IP Pool untuk klien</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overhead header PPPoE adalah 8 byte (6 byte header PPPoE + 2 byte protocol ID PPP), sehingga MTU standar turun menjadi 1.500 - 8 = 1.492 byte. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan profil PPP berisi local-address dan remote-address (pool). 2. Tambahkan akun username/password pada PPP Secrets. 3. Pastikan TCP MSS clamping aktif untuk mencegah situs tertentu gagal terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah server PPPoE melayani 320 pelanggan rumahan menggunakan blok IP privat pool 10.100.0.0/22 (1.022 host usable). Utilisasi pool pelanggan saat semua aktif adalah (320 / 1.022) x 100% = 31,31%. Sisa kapasitas adalah 702 sesi pelanggan. Latihan: Tentukan blok CIDR minimum untuk menampung 1.500 pelanggan PPPoE serentak beserta 1 IP gateway router.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi kriptografi IPsec IKEv2 site-to-site tingkat ahli.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman MTU/MSS pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan username dan password pelanggan pada konfigurasi PPPoE dengan mode autentikasi plaintext PAP saat klien mendukung CHAP.</p>

  </details>

  <details open>
  <summary><h3>C. Otomasi Jaringan CCNA: Arsitektur Controller-Based (SDN)</h3></summary>

  <p><em>Pemisahan Control Plane, Data Plane, dan Management Plane (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran jaringan tradisional ke arsitektur berbasis controller (Cisco DNA Center / Catalyst Center) beserta Northbound/Southbound API. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Traditional networking: tiap perangkat menjalankan control plane sendiri</li>
    <li>SDN memusatkan control plane pada controller yang berkomunikasi via Southbound API (NETCONF, OpenFlow)</li>
    <li>Northbound API (REST) dipakai aplikasi otomasi untuk mengatur kebijakan seluruh jaringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan titik sentuh konfigurasi manual untuk N perangkat dari satu pusat controller adalah ((N - 1) / N) x 100%. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan contoh fungsi Data Plane (penerusan frame ASIC), Control Plane (OSPF/STP), dan Management Plane (SSH/SNMP). 2. Kenali posisi Southbound API (bawah/perangkat) versus Northbound API (atas/aplikasi). 3. Bandingkan perangkat tradisional vs terkelola terpusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengubah kebijakan VLAN pada 50 switch kampus, metode CLI tradisional memerlukan 50 kali login dan edit manual. Melalui satu controller terpusat via API, cukup 1 pengiriman instruksi kebijakan — memangkas 49 sesi login manual atau 98%. Latihan: Hitung penghematan persentase sesi konfigurasi manual jika armada jaringan terdiri dari 120 switch.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman skrip Python Netmiko secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peserta pada soal konsep JSON dan REST API di subbab 16.D dan 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar fungsi Northbound API (controller ke aplikasi bisnis) dengan Southbound API (controller ke router/switch).</p>

  </details>

  <details open>
  <summary><h3>D. Format Data Terstruktur: JSON, YAML, dan XML</h3></summary>

  <p><em>Membaca sintaks key-value, list, dan nesting untuk soal ujian CCNA (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan mengoreksi kesalahan sintaks dasar JSON, YAML, serta XML yang sering muncul sebagai potongan kode di CCNA. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>JSON: pasangan key-value berbungkus kurung kurawal, array memakai kurung siku, string wajib tanda kutip ganda</li>
    <li>YAML: mengandalkan indentasi spasi tanpa kurung kurawal (populer pada Ansible)</li>
    <li>XML: struktur tag pembuka dan penutup yang berpasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perbandingan ukuran berkas respons API, JSON tipikal memangkas 25–45% byte berlebih dibanding tag berulang XML. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kelengkapan tanda kutip ganda dan koma pemisah elemen JSON. 2. Pastikan indentasi YAML konsisten memakai spasi (bukan tab). 3. Pastikan tiap tag pembuka XML ditutup tag identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu data status interface yang sama berukuran 480 byte dalam format XML, 290 byte dalam JSON, dan 245 byte dalam YAML. Untuk polling 100 perangkat setiap menit selama 1 jam (60 siklus = 6.000 respons), pemakaian data JSON adalah 6.000 x 290 = 1.740.000 byte (1,74 MB), sedangkan XML membutuhkan 2,88 MB (JSON menghemat 39,58%). Latihan: Hitung penghematan byte dalam 1 jam bila 200 perangkat dipolling tiap 30 detik dengan ukuran JSON 260 byte vs XML 440 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi skema JSON Schema atau XSD tingkat pengembangan perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format muatan pada komunikasi REST API di subbab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda kutip tunggal pada key JSON atau menyisakan trailing comma pada elemen terakhir JSON.</p>

  </details>

  <details open>
  <summary><h3>E. REST API (CRUD), Ansible, Puppet, dan Chef</h3></summary>

  <p><em>Pemetaan metode HTTP serta perbandingan arsitektur agent vs agentless (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan operasi CRUD ke metode HTTP REST serta membandingkan tool konfigurasi manajemen Ansible, Puppet, dan Chef. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CRUD: Create (POST), Read (GET), Update (PUT/PATCH), Delete (DELETE)</li>
    <li>Kode status HTTP penting: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found</li>
    <li>Ansible (agentless, push, YAML/SSH) vs Puppet/Chef (agent-based, pull, Ruby DSL)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu eksekusi tugas otomasi paralel untuk N perangkat dengan batch ukuran B dan waktu t per perangkat adalah T = ceil(N / B) x t. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ingat bahwa Ansible tidak membutuhkan instalasi agen di router Cisco. 2. Bedakan PUT (ganti seluruh sumber daya) vs PATCH (ubah sebagian). 3. Kenali format file playbook YAML milik Ansible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan backup konfigurasi ke 40 router membutuhkan 6 detik per router jika berurutan (40 x 6 = 240 detik = 4 menit). Dengan playbook Ansible paralel berukuran batch B = 10, eksekusi selesai dalam ceil(40 / 10) x 6 = 24 detik — 10 kali lebih cepat. Latihan: Hitung waktu selesai untuk 65 router dengan batch paralel 15 dan durasi per router 8 detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pipeline CI/CD GitLab atau Terraform tingkat cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh domain Automation and Programmability pada silabus CCNA 200-301.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut Ansible memakai arsitektur berbasis agen (agent-based) padahal Ansible bersifat agentless melalui SSH/API.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 17: Metodologi Troubleshooting Terstruktur Berbatas Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali peserta dengan kerangka isolasi masalah cepat (Bottom-Up, Top-Down, Divide-and-Conquer) untuk soal lab dan simlet ujian sertifikasi.</p>

  <details open>
  <summary><h3>A. Pendekatan Bottom-Up, Top-Down, dan Divide-and-Conquer</h3></summary>

  <p><em>Pemilihan strategi diagnosa tercepat sesuai gejala gangguan (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode pelacakan gangguan paling hemat waktu dalam skenario lab berbatas waktu ujian CCNA dan MTCNA. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bottom-Up: dimulai dari Layer 1 (kabel/status port) hingga Layer 7</li>
    <li>Divide-and-Conquer: dimulai dari uji ping Layer 3 di tengah untuk membelah ruang masalah</li>
    <li>Top-Down: cocok ketika aplikasi spesifik gagal sementara konektivitas dasar normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pencarian masalah sepanjang K lapisan model OSI, pendekatan Divide-and-Conquer memangkas jumlah langkah rata-rata menjadi sekitar log2(K) iterasi. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Divide-and-Conquer dengan uji ping/gateway sebagai langkah pertama di ujian. 2. Jika gateway gagal, turun ke L2/L1 (VLAN, kabel, port status). 3. Jika gateway sukses, naik ke L4/L7 (ACL, NAT, DNS).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lab ujian 12 menit, kandidat memakai pendekatan acak selama 9 menit tanpa hasil, sedangkan kandidat terstruktur yang mulai dari Layer 3 membelah 7 lapisan menjadi dua dalam 30 detik lalu mengisolasi masalah dalam 3 langkah (sekitar 4 menit) — menghemat 8 menit untuk soal berikutnya. Latihan: Tentukan pendekatan terbaik dan urutan 3 perintah pertama jika pengguna mengeluhkan tidak bisa membuka situs web padahal ping ke 8.8.8.8 lancar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen tiket insiden ITIL perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh konsep Layer 1–7 dari Bab 2 hingga Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah konfigurasi yang tidak relevan tanpa melakukan pengujian awal untuk mempersempit ruang masalah.</p>

  </details>

  <details open>
  <summary><h3>B. Checklist Troubleshooting Cisco Simlet dan Output Show</h3></summary>

  <p><em>Urutan perintah read-only tercepat untuk mengurai gangguan topologi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai kombinasi perintah show paling informatif tanpa membuang waktu mengetik perintah yang tidak perlu. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>show ip interface brief (ringkasan status L1/L2 dan IP)</li>
    <li>show vlan brief dan show interfaces trunk (validasi segmentasi)</li>
    <li>show ip route, show ip ospf neighbor, dan show running-config bagian terkait</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu simlet memuat 3 perangkat dengan 5 menit anggaran, efisiensi waktu analisis adalah 5 / 3 = 1,67 menit (100 detik) per perangkat. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca pertanyaan terlebih dahulu sebelum membuka terminal simulator. 2. Kumpulkan fakta status interface, VLAN, dan rute secara sistematis. 3. Pastikan penyebab akar didukung minimal dua bukti output perintah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebuah simlet 4 pertanyaan dengan batas 8 menit, jika kandidat menggunakan 3 perintah kunci per router (total 9 perintah, rata-rata 15 detik termasuk pembacaan = 135 detik), tersisa 480 - 135 = 345 detik (5 menit 45 detik) untuk menganalisis dan menjawab keempat soal dengan tenang. Latihan: Susun 4 perintah show berurutan untuk memverifikasi kegagalan konektivitas antar-VLAN melalui Router-on-a-Stick.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perintah baca (show) yang selalu diizinkan dalam simulator ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu persiapan simulasi ujian penuh pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca seluruh show running-config dari baris pertama hingga terakhir sehingga kehabisan waktu ujian.</p>

  </details>

  <details open>
  <summary><h3>C. Checklist Troubleshooting MikroTik RouterOS untuk MTCNA</h3></summary>

  <p><em>Urutan pemeriksaan cepat IP, Route, Firewall, NAT, dan Queue (Discher, 2016)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri gangguan konektivitas jaringan MikroTik dari sisi fisik hingga aturan layanan secara berurutan. (Discher, 2016)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa /interface print (flag R running) dan /ip address print</li>
    <li>Periksa /ip route print (flag AS) dan /ip dns print</li>
    <li>Periksa urutan aturan /ip firewall filter, /ip firewall nat, dan /queue simple</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah titik pemeriksaan inti ada 6 subsistem; dengan 25 detik per subsistem, audit menyeluruh satu router selesai dalam 150 detik (2,5 menit). (Discher, 2016)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi interface aktif (R) dan pasangan IP/prefix benar. 2. Uji ping ke gateway, lalu ke IP publik, lalu resolusi domain DNS. 3. Cek apakah ada aturan drop atau FastTrack yang mengganggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah studi kasus MTCNA menyajikan klien tidak bisa browsing namun ping 8.8.8.8 sukses. Langkah diagnostik langsung meloncat ke DNS dan HTTP filter (menghemat 4 langkah L1–L3 = 100 detik), menemukan bahwa DNS allow-remote-requests belum dicentang atau port 53 terblokir. Latihan: Tentukan 3 menu MikroTik pertama yang harus diperiksa bila klien menerima IP DHCP namun gagal ping ke gateway router.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup alat analisis protokol lanjutan seperti Wireshark eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan materi praktis Bab 12 hingga Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh aturan firewall ketika menghadapi gangguan alih-alih melihat counter paket rule mana yang drop.</p>

  </details>

  <details open>
  <summary><h3>D. Analisis Kegagalan Multi-Lapisan: Studi Kasus Terpadu</h3></summary>

  <p><em>Rekonstruksi tiga kesalahan berantai dalam satu topologi lab (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan skenario nyata ujian yang menyembunyikan lebih dari satu kesalahan konfigurasi secara bersamaan. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: port access salah VLAN + interface router shutdown</li>
    <li>Kasus 2: wildcard OSPF terbalik + MTU tidak cocok di tautan serial/GRE</li>
    <li>Kasus 3: NAT masquerade salah out-interface + aturan ACL kurang permit balasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang menyelesaikan seluruh skenario multi-bug (K bug independen) tanpa metode sistematis turun tajam; dengan daftar periksa menyeluruh tingkat akurasi meningkat mendekati 100%. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji setiap segmen satu per satu dari ujung pengirim hingga penerima. 2. Setelah memperbaiki satu bug, selalu uji ulang karena mungkin ada bug kedua di belakangnya. 3. Dokumentasikan perubahan agar tidak memunculkan masalah baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebuah lab dengan 3 bug berantai, teknisi menemukan dan memperbaiki bug pertama (VLAN salah). Setelah uji ping masih gagal, ia melanjutkan pemeriksaan dan menemukan bug kedua (ACL memblokir subnet) serta bug ketiga (tidak ada rute balik). Dengan menganggarkan 4 menit per bug, total durasi pemulihan adalah 3 x 4 = 12 menit. Latihan: Buat daftar uji verifikasi pasca-perbaikan untuk skenario dengan 2 bug (salah IP gateway di DHCP dan salah prefix pada static route).</p>

  <h4>Batas Cakupan</h4>
  <p>Skenario bersifat konseptual latihan ujian tanpa menyalin soal berhak cipta.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ke praktik tryout penuh pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah memperbaiki satu kesalahan pertama tanpa melakukan uji konektivitas ujung-ke-ujung ulang.</p>

  </details>

  <details open>
  <summary><h3>E. Pencatatan Error Log dan Review Kelemahan Pribadi</h3></summary>

  <p><em>Sistem klasifikasi salah hitung, salah konsep, dan salah baca soal (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun catatan evaluasi latihan soal yang mengonversi setiap kesalahan tryout menjadi peningkatan skor terukur. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi 3 kategori error: konseptual, perhitungan subnet/rumus, dan ketidaktelitian membaca soal</li>
    <li>Aturan peninjauan ulang berjarak (spaced repetition) pada hari ke-1, ke-3, dan ke-7</li>
    <li>Prioritas perbaikan dari domain berbobot tinggi dengan akurasi terendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensi kenaikan skor dari memperbaiki domain i dihitung delta_skor = bobot_i x (target_akurasi_i - akurasi_saat_ini_i). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat setiap nomor soal salah beserta alasan keliru dalam lembar evaluasi. 2. Kelompokkan per domain ujian resmi. 3. Latih ulang domain dengan nilai delta_skor terbesar terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tryout CCNA, peserta memperoleh akurasi 52% di IP Connectivity (bobot 25%) dan 70% di IP Services (bobot 10%). Jika keduanya ditingkatkan menjadi 84%, kontribusi kenaikan skor dari IP Connectivity adalah 25 x (0,84 - 0,52) = 8,0 poin persen, sedangkan dari IP Services hanya 10 x (0,84 - 0,70) = 1,4 poin persen. Latihan: Hitung kenaikan poin persen bila akurasi Security Fundamentals (bobot 15%) naik dari 60% menjadi 88%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen evaluasi belajar mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan langsung setelah simulasi penuh pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang ratusan soal baru setiap hari tanpa pernah menelaah alasan mengapa soal sebelumnya dijawab salah.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 18: Simulasi Ujian, Manajemen Waktu, dan Strategi Hari-H</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik manajemen waktu di ruang ujian Pearson VUE maupun sesi MTCNA, mengenali pola soal pengecoh, serta memastikan kesiapan mental.</p>

  <details open>
  <summary><h3>A. Aturan Manajemen Waktu dan Strategi Passing di Ujian CCNA</h3></summary>

  <p><em>Menangani kebijakan larangan kembali (no-back-button) pada ujian Cisco (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola kecepatan menjawab secara disiplin mengingat ujian CCNA tidak mengizinkan peserta kembali ke soal sebelumnya. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan strict forward-only: setiap klik Next bersifat permanen</li>
    <li>Anggaran waktu berbeda: ~50 detik soal pilihan ganda, ~4–6 menit soal simlet</li>
    <li>Strategi eliminasi cepat saat tersisa kurang dari 15 menit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tersisa rata-rata per soal sisa dihitung T_per = (T_total - T_pakai) / (N_total - N_selesai). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek jam ujian setiap kelipatan 20 soal selesai. 2. Jangan habiskan lebih dari 2 menit pada satu soal pilihan ganda biasa. 3. Gunakan papan tulis kecil (whiteboard) untuk tabel subnetting sebelum mulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah mengerjakan 40 dari 100 soal CCNA, peserta baru menghabiskan 42 menit (tersisa 78 menit untuk 60 soal). Anggaran rata-rata sisa soal adalah 78 / 60 = 1,3 menit (78 detik) per soal — lebih lega dari rata-rata awal 72 detik! Latihan: Jika peserta baru menyelesaikan 50 dari 102 soal pada menit ke-70, berapa detik rata-rata yang tersedia untuk masing-masing soal tersisa?</p>

  <h4>Batas Cakupan</h4>
  <p>Berdasarkan format umum sertifikasi Cisco Pearson VUE; cek ketentuan terbaru sebelum mendaftar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan seluruh konsep teknis Bab 1–17 dalam tekanan waktu nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Terpaku 10 menit pada satu soal drag-and-drop yang sulit sehingga memicu kepanikan dan menebak 15 soal terakhir secara acak.</p>

  </details>

  <details open>
  <summary><h3>B. Strategi Menjawab Soal Ujian Daring MTCNA</h3></summary>

  <p><em>Perbedaan navigasi soal fleksibel dan pengecekan ulang sebelum Submit (MikroTik, 2026)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kebebasan meninjau ulang jawaban pada ujian daring MTCNA sambil menjaga efisiensi waktu 60 menit. (MikroTik, 2026)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai soal hitungan panjang (burst/subnetting) untuk dikerjakan pada putaran kedua</li>
    <li>Pastikan tidak ada soal pilihan ganda ganda (checkbox) yang terlewat satu opsi</li>
    <li>Sisakan 8–10 menit terakhir khusus untuk validasi ulang semua jawaban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila putaran pertama mengambil waktu 35 menit dan putaran hitungan 15 menit, waktu verifikasi akhir adalah 60 - 35 - 15 = 10 menit. (MikroTik, 2026)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan seluruh soal hafalan konsep dan definisi di putaran pertama. 2. Kerjakan soal hitungan subnet, firewall chain, dan burst di putaran kedua. 3. Cek ulang apakah ada kata kunci kecuali atau bukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ujian MTCNA 25 soal berdurasi 60 menit, terdapat 17 soal konsep dan 8 soal analisis/hitungan. Dengan alokasi 1 menit/soal konsep (17 menit) dan 4 menit/soal hitungan (32 menit), total pengerjaan adalah 49 menit, menyisakan 11 menit penuh untuk audit ulang sebelum menekan Finish. Latihan: Susun alokasi waktu putaran pertama, kedua, dan verifikasi akhir untuk simulasi 30 soal dalam 60 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan bocoran soal ujian resmi atau braindump ilegal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan lulus minimal 60% atau 75% (target instruktur).</p>

  <h4>Kesalahan umum</h4>
  <p>Tergesa-gesa menekan Finish di menit ke-30 padahal masih ada waktu untuk mengecek kata kunci NOT atau EXCEPT pada soal.</p>

  </details>

  <details open>
  <summary><h3>C. Mengenali Pola Pengecoh (Distractor) pada Soal Pilihan Ganda</h3></summary>

  <p><em>Eliminasi opsi tidak masuk akal dan verifikasi kata kunci soal (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan peluang jawaban benar dengan membedah struktur kata kunci negatif, syarat ganda, dan opsi serupa. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waspadai kata mutlak (always, never) dan kata negasi (NOT, EXCEPT, least)</li>
    <li>Metode pasangan kontradiktif: bila dua opsi saling bertolak belakang, biasanya salah satunya benar</li>
    <li>Cek konsistensi prefix, subnet mask, dan jenis antarmuka pada potongan output</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyingkirkan 2 pengecoh jelas dari 4 opsi pilihan ganda, peluang menebak benar naik dari 1/4 (25%) menjadi 1/2 (50%). (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garis bawahi inti pertanyaan dan syarat teknisnya (mis. IPv4 saja atau IPv6, TCP atau UDP). 2. Coret opsi yang jelas melanggar protokol atau sintaks CLI. 3. Bandingkan dua opsi tersisa secara cermat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 20 soal tersulit peserta dapat mengeliminasi 2 opsi salah pada masing-masing soal sebelum memilih antara 2 opsi terbaik, ekspektasi jawaban benar meningkat dari 20 x 0,25 = 5 soal menjadi 20 x 0,50 = 10 soal (naik 100% dibanding tebakan acak). Latihan: Hitung selisih ekspektasi jumlah soal benar pada 16 soal jika berhasil menyingkirkan 1 pengecoh saja (peluang 1/3) dibanding tanpa eliminasi (1/4).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada teknik literasi ujian etis dan legal.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada kedua jenis ujian sertifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih opsi pertama yang mengandung kata familiar tanpa membaca keseluruhan kalimat sampai titik akhir.</p>

  </details>

  <details open>
  <summary><h3>D. Simulasi Tryout Penuh dan Kalibrasi Kesiapan Ujian</h3></summary>

  <p><em>Standar skor aman latihan sebelum memesan jadwal ujian resmi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang kesiapan objektif berbasis rata-rata skor tiga tryout berurutan sebelum mengeluarkan biaya ujian. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target aman tryout: konsisten minimal 85% pada dua hingga tiga paket simulasi berbeda</li>
    <li>Wajib memakai timer nyata tanpa membuka catatan buku</li>
    <li>Hindari mengulang paket soal yang sama hingga sekadar hafal letak jawaban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks konsistensi kesiapan diukur menggunakan rata-rata skor R_avg dan rentang simpangan S_range = Skor_maks - Skor_min dari 3 tryout terakhir. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan 3 kali tryout penuh dengan kondisi menyerupai ruang ujian. 2. Pastikan rata-rata >= 85% dan rentang simpangan <= 8 poin persen. 3. Jika satu domain masih di bawah 75%, tunda jadwal ujian dan perkuat domain tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang peserta meraih skor tiga tryout berturut-turut: 84%, 88%, dan 86%. Rata-ratanya adalah (84 + 88 + 86) / 3 = 86% dengan rentang simpangan 88 - 84 = 4 poin persen — indikator kuat siap maju ujian! Sebaliknya, skor 92%, 68%, 85% (rata-rata 81,7%, rentang 24%) menandakan kelemahan penguasaan materi yang tidak merata. Latihan: Evaluasi apakah rangkaian skor 79%, 83%, dan 82% sudah memenuhi ambang aman 85%.</p>

  <h4>Batas Cakupan</h4>
  <p>Biaya ujian resmi dapat berubah sewaktu-waktu sesuai kebijakan vendor dan kurs mata uang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang keputusan sebelum mendaftar di pusat ujian resmi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendaftarkan jadwal ujian ketika skor tryout baru menyentuh 65% lalu berharap keberuntungan saat hari-H.</p>

  </details>

  <details open>
  <summary><h3>E. Checklist Logistik Hari-H: Identitas, Perangkat, dan Mental</h3></summary>

  <p><em>Persiapan teknis ujian di pusat uji maupun online proctored (MikroTik, 2026)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kegagalan administratif atau kendala teknis webcam/jaringan saat hari pelaksanaan ujian. (MikroTik, 2026)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujian pusat uji: dua kartu identitas resmi aktif, nama persis sama dengan akun registrasi</li>
    <li>Ujian daring: uji kecepatan internet, ruang steril tanpa layar kedua, webcam stabil</li>
    <li>Istirahat cukup 7–8 jam malam sebelumnya; hindari belajar maraton hingga subuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran tiba atau check-in lebih awal disarankan minimal T_buffer = 30 menit sebelum jadwal mulai ujian. (MikroTik, 2026)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji sistem perangkat 24 jam sebelumnya untuk ujian daring. 2. Siapkan dokumen identitas cadangan (KTP + Paspor/SIM). 3. Beri waktu jeda hening 10 menit sebelum masuk untuk menurunkan stres.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ujian daring berdurasi 120 menit, bila kecepatan unduh minimum yang disyaratkan adalah 6 Mbps, koneksi kabel LAN 50 Mbps memberikan cadangan margin (50 / 6) = 8,33 kali lipat dibanding syarat minimal sehingga sangat aman dari gangguan streaming video pengawas. Latihan: Hitung margin kapasitas jika syarat unggah minimal adalah 3 Mbps dan koneksi Anda memberikan 18 Mbps.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti aturan umum Pearson VUE dan MikroTik Academy; selalu baca panduan resmi email konfirmasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan teknis sebelum memasuki perencanaan karier pasca-sertifikasi pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan koneksi Wi-Fi publik yang tidak stabil saat ujian daring sehingga sesi terputus dan dianggap pelanggaran.</p>

  </details>

</details>

<details open>
<summary><h2>Bab 19: Karier Network Engineer, Resertifikasi, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum pemetaan jalur karier pasca-CCNA/MTCNA, strategi perpanjangan masa berlaku sertifikat, serta menghimpun seluruh referensi primer yang digunakan.</p>

  <details open>
  <summary><h3>A. Peta Karier: NOC Engineer, Field Technician, dan NetAdmin</h3></summary>

  <p><em>Transformasi nilai sertifikat menjadi portofolio teknis yang terbukti (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kelulusan sertifikasi menjadi daya saing nyata pada proses rekrutmen perusahaan dan ISP di Indonesia. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran pemula: NOC Tier 1/2, Teknisi Fiber/Wireless ISP, Helpdesk Jaringan</li>
    <li>Peran menengah: Network Administrator, Systems/Network Engineer, Security Analyst</li>
    <li>Pentingnya portofolio lab di GitHub (topologi, diagram, dokumentasi skrip)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kesiapan lamaran dapat dipetakan dari kombinasi penguasaan sertifikasi (S), jam lab praktis (L), dan dokumentasi portofolio (P). (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun 3 proyek lab end-to-end (mis. multi-VLAN kantor, failover dual-ISP MikroTik, otomasi Ansible dasar). 2. Dokumentasikan diagram topologi dan hasil uji verifikasi. 3. Cantumkan kode verifikasi sertifikat pada CV dan profil profesional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang lulusan baru melamar ke 30 lowongan NOC dengan rasio panggilan wawancara tanpa sertifikat 10% (3 wawancara) lalu meningkat menjadi 30% setelah memiliki CCNA/MTCNA dan portofolio lab, jumlah panggilan wawancara naik menjadi 30 x 0,30 = 9 wawancara (meningkat 200%). Latihan: Hitung tambahan jumlah wawancara jika rasio panggilan naik dari 15% menjadi 35% pada 40 lamaran kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin kepastian pekerjaan atau nominal gaji tertentu karena bergantung kondisi pasar lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti konteks ekosistem SKKNI dan ISP Indonesia pada Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan selembar sertifikat tanpa mampu menjelaskan konfigurasi dasar ketika menghadapi tes praktik wawancara.</p>

  </details>

  <details open>
  <summary><h3>B. Jalur Sertifikasi Lanjutan Pasca-CCNA dan MTCNA</h3></summary>

  <p><em>Memilih spesialisasi Routing, Security, Wireless, atau DevNet (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang peta jalan peningkatan kompetensi jangka panjang menuju tingkat profesional di ekosistem Cisco dan MikroTik. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur Cisco: CCNP Enterprise (ENCOR + ENARSI), CCNP Security, CyberOps, DevNet Associate</li>
    <li>Jalur MikroTik: MTCRE (Routing), MTCSE (Security), MTCTCE (Traffic Control), MTCUME</li>
    <li>Kesesuaian pemilihan spesialisasi dengan kebutuhan operasional tempat kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks pengembalian kompetensi dapat diperkirakan dari jam belajar tambahan terhadap cakupan peran target yang terbuka. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bekerjalah minimal 6–12 bulan dengan sertifikat dasar untuk mengunci konteks nyata. 2. Pilih satu jalur lanjutan yang langsung dipakai proyek kerja. 3. Pertahankan keseimbangan teori vendor dan standar terbuka TCP/IP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk beralih dari MTCNA ke spesialis ISP, jalur terarah adalah MTCRE + MTCTCE (mis. masing-masing 40 jam belajar) dibandingkan mengambil 5 modul acak (200 jam). Penghematan waktu fokus adalah 200 - 80 = 120 jam (hemat 60% waktu menuju spesialisasi). Latihan: Bandingkan total jam belajar 1 tahun jika memilih fokus 1 sertifikat CCNP ENCOR (160 jam) dibanding 3 sertifikat tingkat dasar tambahan masing-masing 45 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi teknis mendalam dari silabus CCNP atau MTCRE.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kompetensi dasar Bab 1–18 dengan pertumbuhan profesional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoleksi terlalu banyak sertifikat dasar berbeda vendor tanpa memperdalam kemampuan analisis inti jaringan.</p>

  </details>

  <details open>
  <summary><h3>C. Strategi Resertifikasi dan Continuing Education (CE Credits)</h3></summary>

  <p><em>Menjaga status aktif sertifikat tanpa harus selalu mengulang ujian dasar (Odom, 2019; MikroTik, 2026)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merencanakan perpanjangan masa berlaku 3 tahun sertifikat Cisco (30 CE credits atau ujian) dan MikroTik. (Odom, 2019; MikroTik, 2026)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masa berlaku Cisco CCNA: 3 tahun, dapat diperpanjang dengan ujian lebih tinggi atau 30 CE credits</li>
    <li>Masa berlaku MikroTik MTCNA: 3 tahun; mengikuti ujian tingkat engineer seperti MTCRE tidak otomatis memperpanjang MTCNA, sehingga perpanjangan wajib melalui re-certification course resmi</li>
    <li>Penjadwalan pengingat perpanjangan pada bulan ke-24 dan ke-30</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyisihkan waktu belajar rata-rata 10 jam per tahun selama 3 tahun, akumulasi belajar mencapai 30 jam untuk pemenuhan kredit berkelanjutan. (Odom, 2019; MikroTik, 2026)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat tanggal kedaluwarsa sertifikat di kalender digital. 2. Kumpulkan kredit pelatihan resmi Cisco secara bertahap sebelum bulan ke-33. 3. Untuk MikroTik MTCNA, daftarkan diri ke sesi re-certification resmi (daring atau luring) sebelum masa 3 tahun berakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang engineer memiliki 36 bulan masa aktif CCNA dan mulai menyusun perpanjangan pada bulan ke-30, tersisa tepat 6 bulan untuk mengumpulkan 30 CE credits — setara rata-rata 30 / 6 = 5 kredit per bulan. Latihan: Jika baru dimulai pada bulan ke-32 (sisa 4 bulan), berapa kredit per bulan yang wajib dipenuhi?</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu verifikasi kebijakan CE credits terbaru di laman resmi Cisco dan MikroTik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan pemeliharaan lisensi profesional Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanggal kedaluwarsa hingga melewati batas 1 hari sehingga kehilangan status aktif dan harus mengulang seluruh ujian dari awal.</p>

  </details>

  <details open>
  <summary><h3>D. Etika Profesional, Kerahasiaan NDA, dan Larangan Braindump</h3></summary>

  <p><em>Menjaga integritas sertifikasi dan keamanan data jaringan klien (Kurose & Ross, 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan kepatuhan terhadap Perjanjian Kerahasiaan Ujian (NDA) dan etika pengelolaan kredensial serta data jaringan. (Kurose & Ross, 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko pencabutan permanen seluruh sertifikat akibat penggunaan braindump atau membocorkan soal</li>
    <li>Kewajiban melindungi topologi, IP publik, dan kredensial perusahaan dalam portofolio pribadi</li>
    <li>Praktik pengungkapan bertanggung jawab saat menemukan celah keamanan jaringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat risiko pelanggaran NDA bersifat biner terhadap karier: satu pelanggaran berat dapat membatalkan 100% masa berlaku seluruh sertifikat vendor. (Kurose & Ross, 2021)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu belajar dari buku resmi, dokumentasi vendor, dan lab mandiri. 2. Ganti alamat IP publik asli menjadi rentang dokumentasi RFC 5737 (192.0.2.0/24, 203.0.113.0/24) saat menulis blog atau portofolio. 3. Jangan pernah menyimpan kata sandi produksi di repositori publik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam mengunggah 20 potongan konfigurasi lab ke portofolio publik, semua alamat asli harus disamarkan ke blok RFC 5737. Jika 18 berkas sudah bersih namun 2 berkas masih memuat IP publik perusahaan, kepatuhan keamanan baru (18 / 20) x 100% = 90% (masih ada 2 titik kebocoran berbahaya). Latihan: Berapa banyak berkas yang boleh menyisakan kata sandi plaintext atau IP produksi pada repositori portofolio publik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat hukum pidana siber.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan prinsip profesionalitas bagi seluruh calon Network Engineer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunggah tangkapan layar konfigurasi router produksi tempat bekerja ke media sosial untuk pamer tanpa menyamarkan kredensial atau IP.</p>

  </details>

  <details open>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>

  <p><em>Himpunan lengkap referensi buku teks utama dan panduan sertifikasi resmi (Odom, 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan daftar rujukan otoritatif yang terhubung satu-ke-satu dengan seluruh sitasi di dalam Buku 32. (Odom, 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurose, J. F., & Ross, K. W. (2021). Computer Networking: A Top-Down Approach (8th Global Ed.). Pearson. ISBN 978-1-292-40546-9.</li>
    <li>Odom, W. (2019). CCNA 200-301 Official Cert Guide, Volume 1. Cisco Press. ISBN 978-0-13-579273-5 (Edisi ke-2 2024: ISBN 978-0-13-822963-4).</li>
    <li>Odom, W. (2019). CCNA 200-301 Official Cert Guide, Volume 2. Cisco Press. ISBN 978-1-58714-713-5 (Edisi ke-2 2024: ISBN 978-0-13-821495-1).</li>
    <li>Lammle, T. (2020). Understanding Cisco Networking Technologies, Volume 1: Exam 200-301. Sybex. ISBN 978-1-119-65902-0.</li>
    <li>Discher, S. R. W. (2016). RouterOS by Example (2nd Ed., Full Color). ISP Services, Inc. ISBN 978-0-692-77790-9 (Edisi B&W: ISBN 978-0-692-77708-4).</li>
    <li>MikroTik SIA. (2026). MikroTik Certified Network Associate (MTCNA) Training Outline & Training FAQ. https://mikrotik.com/training/about dan https://cdn.mikrotik.com/web-assets/training/course_outlines/MTCNA_course_outline.pdf.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterlacakan sitasi berarti setiap pasangan (Penulis, Tahun) pada teks Bab 1–19 berkorespondensi langsung dengan entri bibliografi bernomor ISBN valid. (Odom, 2019)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan setiap sitasi dalam teks dengan empat referensi utama di daftar ini. 2. Gunakan dokumentasi resmi Cisco dan MikroTik Wiki/Help untuk pembaruan fitur versi terbaru. 3. Pastikan tidak ada sumber fiktif atau yatim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 97 subbab dalam 19 bab Buku 32 (17 bab berisi 5 subbab dan 2 bab, yaitu Bab 6 dan Bab 14, berisi 6 subbab) merujuk secara akurat pada 6 sumber primer terverifikasi (rata-rata 16,17 subbab per sumber). Sumber teori protokol dipegang Kurose & Ross (2021), materi Cisco CCNA merujuk Odom (2019) dan Lammle (2020), serta materi khusus MikroTik MTCNA/RouterOS merujuk Discher (2016) dan dokumentasi resmi MikroTik (2026). Latihan: Kelompokkan keenam acuan tersebut ke dalam tiga kategori: teori protokol umum, sertifikasi Cisco CCNA, dan sertifikasi MikroTik MTCNA.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar pustaka khusus materi Buku 32; dokumentasi tambahan RouterOS v7 dan RFC dapat dirujuk langsung melalui situs resmi vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi indeks rujukan bagi seluruh sitasi pada Bab 1 hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan buku atau tautan tidak terverifikasi tanpa memeriksa kecocokan ISBN, tahun terbit, dan cakupan materi.</p>

  </details>

</details>
