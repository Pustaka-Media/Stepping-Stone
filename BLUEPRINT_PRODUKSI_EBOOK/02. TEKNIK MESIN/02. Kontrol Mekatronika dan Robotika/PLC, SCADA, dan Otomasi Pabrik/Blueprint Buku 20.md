<h1>Bahasa Antar Mesin: Modbus, PROFINET, EtherNet/IP, dan OPC UA</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika<br>
<strong>Rumpun:</strong> PLC, SCADA, dan Otomasi Pabrik<br>
<strong>Buku:</strong> 20</p>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Komunikasi industri: hierarki jaringan (cell/area, fieldbus, sensorbus); serial versus Ethernet; protokol utama: Modbus RTU/TCP, PROFINET, EtherNet/IP, EtherCAT tingkat pengantar, HART (sebagai lanskap jaringan - gateway/multiplexer; konfigurasi perangkat HART ada di Buku 44 Kontrol Mekatronika dan Robotika), OPC UA; Modbus register mapping dan fungsi (03/06/16); segmentasi jaringan, VLAN dan gateway tingkat pengantar; integrasi alat lapangan pintar (slave address, baud rate); troubleshooting komunikasi dasar (timeout, CRC, node address). <strong>TIDAK</strong> membahas Ethernet fisik mendalam dan keamanan jaringan pabrik (milik Buku 22 Kontrol Mekatronika dan Robotika), tidak membahas kelistrikan RF dan kabel mendalam (di luar cakupan seri ini), dan tidak membahas DCS kelas besar (milik Buku 21 Kontrol Mekatronika dan Robotika).</p>

<p><strong>Rujukan Standar dan Buku Teks Utama:</strong><br>
1. Modbus Organization (2012). <em>MODBUS Application Protocol Specification V1.1b3</em> (TCP port 502; IEC 61158).<br>
2. IEC 62541-1:2025 / EN IEC 62541-1:2026, <em>OPC Unified Architecture - Part 1: Overview and concepts</em>.<br>
3. IEC 61158 &amp; IEC 61784, <em>Industrial communication networks - Fieldbus specifications</em> (PROFINET, EtherNet/IP, EtherCAT, Modbus TCP).<br>
4. Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC (Bab 2, 13 &amp; 14).<br>
5. Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier (Bab 8).<br>
6. John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.</p>

<details>
<summary><h2>Bab 1: Hierarki Jaringan Industri dan Lanskap Komunikasi</h2></summary>
<p><strong>Catatan:</strong> Dasar</p>
  <details>
  <summary><h3>A. Piramida Otomasi dan Tingkatan Jaringan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara sensorbus, fieldbus, cell/area network, dan lapisan MES/ERP.</p>
  <h4>Poin bahasan</h4><p>Karakteristik latensi, ukuran paket, dan determinisme tiap lapisan; perbedaan jaringan OT vs jaringan IT.</p>
  <h4>Definisi &amp; notasi</h4><p>Automation Pyramid: arsitektur bertingkat yang memisahkan komunikasi kontrol real-time di lantai produksi dari trafik pelaporan perusahaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebutuhan waktu respons: sensor/aktuator (1-10 ms), PLC-ke-PLC (10-100 ms), SCADA/HMI (100-1000 ms), MES/ERP (detik-menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor jarak melapor lewat IO-Link ke master, diteruskan via PROFINET ke PLC, lalu data produksi naik via OPC UA ke SCADA. Latihan: klasifikasikan 5 perangkat pabrik ke lapisan piramida.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan DCS kilang skala besar (milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kesiapan integrasi Buku 18 dan Buku 19 ke lapisan jaringan. Sumber: Bolton (2015), ed. ke-6, Bab 8; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Serial vs Industrial Ethernet</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik teknis jalur komunikasi serial RS-485/RS-232 terhadap Ethernet industri.</p>
  <h4>Poin bahasan</h4><p>Kecepatan baud vs Mbps/Gbps; topologi daisy-chain vs star/ring; jarak kabel; kebutuhan switch industri dan diagnosa.</p>
  <h4>Definisi &amp; notasi</h4><p>Industrial Ethernet: adaptasi standar IEEE 802.3 dengan konektor tahan getar, proteksi EMC, dan mekanisme deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Throughput kasar RS-485 (19,2 kbps) ~ 1,9 KB/s vs Ethernet 100 Mbps ~ 12,5 MB/s (lebih dari 6000x lebih cepat).</p>
  <h4>Contoh &amp; latihan</h4><p>Panel baru memakai Ethernet industri untuk menghubungkan 12 VFD, sementara satu meteran daya lama tetap memakai RS-485 Modbus RTU. Latihan: sebutkan 3 alasan pabrik bermigrasi dari serial ke Ethernet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelistrikan RF atau fisika kabel serat optik mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan antara Modbus RTU (Bab 3) dan protokol Ethernet (Bab 4-7). Sumber: Petruzella (2023), ed. ke-6, Bab 14; Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>C. Determinisme dan Kebutuhan Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan jaringan kontrol mesin menuntut kepastian waktu tiba paket dibanding sekadar bandwidth tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan real-time keras (hard RT), lunak (soft RT), dan non-real-time; konsep jitter dan siklus update.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinisme Jaringan: jaminan bahwa pesan kontrol selalu tiba dalam batas waktu maksimum yang diketahui secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jitter = t_tiba_max - t_tiba_min; makin kecil jitter, makin stabil sinkronisasi gerakan atau kontrol tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengunduh file laporan besar pada jaringan non-tersegmentasi tidak boleh menunda paket perintah katup 4 ms. Latihan: bandingkan toleransi jitter pada aplikasi email vs sinkronisasi servo.</p>
  <h4>Batas Cakupan</h4><p>Bukan analisis antrean stokastik teori jaringan komputer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi lahirnya PROFINET RT/IRT dan EtherCAT di Bab 5-6. Sumber: IEC 61158; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Model Klien/Server, Master/Slave, dan Pub/Sub</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola pertukaran pesan yang dipakai Modbus, PROFINET/EtherNet-IP, dan OPC UA.</p>
  <h4>Poin bahasan</h4><p>Polling berurutan (Master/Slave); permintaan-respons (Client/Server); distribusi data berbasis langganan (Pub/Sub).</p>
  <h4>Definisi &amp; notasi</h4><p>Polling Cycle: mekanisme di mana satu master bertanya secara bergiliran ke setiap slave dalam daftar alamat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total waktu poll = sum(t_kirim + t_proses_slave + t_terima) untuk seluruh n slave aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Modbus RTU melakukan polling 10 sensor dengan waktu 50 ms per sensor -&gt; satu putaran penuh butuh 500 ms. Latihan: hitung waktu satu putaran poll untuk 8 VFD jika tiap transaksi butuh 35 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur broker MQTT cloud tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan cara kerja protokol Bab 3 sampai Bab 7. Sumber: Modbus Specification V1.1b3; IEC 62541-1:2025.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 20 dan Peta Protokol</h3></summary>
  <p><strong>Catatan:</strong> Orientasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan peran tiap protokol utama (Modbus, PROFINET, EtherNet/IP, EtherCAT, HART, OPC UA) secara adil.</p>
  <h4>Poin bahasan</h4><p>Peta ekosistem vendor (Siemens/PROFINET, Rockwell/EtherNet-IP, Beckhoff/EtherCAT, multi-vendor/Modbus &amp; OPC UA); batasan keamanan siber (Buku 22).</p>
  <h4>Definisi &amp; notasi</h4><p>Interoperabilitas: kemampuan perangkat dari merek berbeda bertukar data bermakna menggunakan standar terbuka bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan protokol fieldbus real-time di dalam mesin dan OPC UA atau gateway untuk integrasi lintas merek ke SCADA/MES.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel mesin memakai EtherCAT internal lalu mengekspos ringkasan status melalui server OPC UA ke SCADA pabrik. Latihan: pasangkan 4 protokol utama dengan ekosistem utamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keamanan jaringan pabrik mendalam (milik Buku 22) atau DCS kelas besar (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Mengunci ruang lingkup seluruh bab Buku 20. Sumber: IEC 62541-1:2025; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Lapisan Serial RS-485 dan Integrasi Alat Lapangan Pintar</h2></summary>
<p><strong>Catatan:</strong> Serial Fieldbus</p>
  <details>
  <summary><h3>A. Prinsip Sinyal Diferensial RS-485 Half-Duplex</h3></summary>
  <p><strong>Catatan:</strong> Fisika Dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan RS-485 2-kawat jauh lebih tahan gangguan dibanding RS-232 untuk lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Sinyal diferensial (A/B atau D+/D-); komunikasi half-duplex; jarak efektif hingga 1200 m pada baud rendah; batas 32 unit load standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Differential Signaling: informasi biner dibaca dari selisih tegangan antara kabel D+ dan D- sehingga gangguan elektromagnetik terhapus bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang tegangan diferensial valid sekitar +/- 1,5 V hingga +/- 6 V; hindari polaritas terbalik antar perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menarik jalur RS-485 sejauh 300 m dari panel PLC ke deretan meteran energi di gardu listrik tanpa repeater. Latihan: jelaskan perbedaan perilaku half-duplex vs full-duplex.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan PCB transceiver RS-485.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat fisik bagi Modbus RTU di Bab 3. Sumber: Bolton (2015), ed. ke-6, Bab 8; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Daisy-Chain, Terminasi, dan Biasing</h3></summary>
  <p><strong>Catatan:</strong> Instalasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pengkabelan RS-485 yang stabil tanpa pantulan sinyal (reflections).</p>
  <h4>Poin bahasan</h4><p>Aturan daisy-chain (hindari star/stub panjang); resistor terminasi 120 Ohm hanya di dua ujung bus; bias pull-up/pull-down.</p>
  <h4>Definisi &amp; notasi</h4><p>Termination Resistor: resistor 120 Ohm yang dipasang paralel pada dua perangkat paling ujung untuk menyerap energi sinyal dan mencegah pantulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan baku: jumlah resistor terminasi 120 Ohm dalam satu segmen bus RS-485 selalu tepat 2 buah (ujung awal dan ujung akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Mematikan switch terminasi bawaan pada perangkat tengah dan menyalakannya hanya di PLC dan slave terakhir langsung menghentikan error CRC. Latihan: identifikasi 2 kesalahan topologi bus RS-485.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain EMC panel tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Mencegah gangguan fisik yang sering dikira bug perangkat lunak di Bab 15. Sumber: Modbus Specification V1.1b3; Bolton (2015), ed. ke-6, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang terminasi 120 Ohm di setiap perangkat atau membuat percabangan bintang panjang yang menyebabkan sinyal memantul.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Baud Rate, Parity, dan Stop Bit</h3></summary>
  <p><strong>Catatan:</strong> Parameter</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan parameter komunikasi serial di seluruh node dalam satu bus RS-485.</p>
  <h4>Poin bahasan</h4><p>Baud rate umum (9600, 19200, 38400, 115200 bps); format 8N1 vs 8E1 (standar Modbus default 8E1 atau 8N2); konsekuensi satu node salah setting.</p>
  <h4>Definisi &amp; notasi</h4><p>Serial Framing (8E1): 1 start bit, 8 data bit, 1 even parity bit, dan 1 stop bit (total 11 bit per karakter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu kirim 1 byte (11 bit) pada 9600 bps = 11 / 9600 = 1,146 ms; pada 19200 bps = 0,573 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 6 VFD disetel ke 19200 bps, 8E1 agar waktu frame tepat 0,573 ms/byte dan tidak ada error framing. Latihan: hitung waktu kirim pesan 20 byte pada 9600 bps dan 38400 bps.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup parameter konfigurasi level integrasi.</p>
  <h4>Keterkaitan</h4><p>Menentukan perhitungan timeout di Bab 3 dan Bab 15. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>D. Pengalamatan Node (Slave Address / Unit ID)</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola alamat unik setiap alat lapangan pintar dalam satu jaringan serial.</p>
  <h4>Poin bahasan</h4><p>Rentang alamat valid Modbus RTU (1..247); alamat 0 untuk broadcast (tanpa respons); dokumentasi tabel alamat di panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Slave Address: nomor identitas unik 1-byte yang membedakan perangkat tujuan pada bus bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan mutlak: tidak boleh ada dua perangkat aktif memiliki Slave Address yang sama dalam satu segmen RS-485.</p>
  <h4>Contoh &amp; latihan</h4><p>Meteran daya diberi alamat 1..4, sensor suhu RS-485 alamat 10..12, dan VFD alamat 20..23 untuk kemudahan baca teknisi. Latihan: buat peta pengalamatan bus untuk 8 perangkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penugasan alamat dinamis DHCP Ethernet.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada header transaksi Modbus RTU Bab 3A. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Jeda Antar Frame dan Polling Timeout</h3></summary>
  <p><strong>Catatan:</strong> Waktu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur waktu tunggu balasan dan jeda diam bus agar transmisi antar slave tidak bertabrakan.</p>
  <h4>Poin bahasan</h4><p>Jeda diam 3,5 karakter (t3.5) pada Modbus RTU; pemilihan turnaround delay; retry counter untuk node sibuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Inter-Frame Delay (t3.5): selang waktu hening minimum sepanjang 3,5 karakter yang menandai akhir satu frame dan awal frame berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk baud &amp;lt;= 19200 bps, t3.5 = 3,5 x (11 / baud); untuk baud &amp;gt; 19200 bps gunakan nilai tetap 1,75 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 9600 bps, t3.5 sekitar 4,01 ms sehingga master memberi jeda minimal 5 ms sebelum memanggil slave berikutnya. Latihan: hitung t3.5 pada 19200 bps.</p>
  <h4>Batas Cakupan</h4><p>Implementasi mikrodetik tepat ditangani oleh hardware/driver komunikasi PLC.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi serial sebelum masuk detail protokol Modbus Bab 3. Sumber: Modbus Specification V1.1b3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Modbus RTU dan Modbus TCP/IP</h2></summary>
<p><strong>Catatan:</strong> Protokol Modbus</p>
  <details>
  <summary><h3>A. Struktur Frame Modbus RTU vs Modbus TCP (MBAP)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan susunan byte frame serial RTU dan frame Ethernet TCP pada protokol Modbus.</p>
  <h4>Poin bahasan</h4><p>PDU maks 253 byte; RTU ADU maks 256 byte (1 byte Addr + PDU + 2 byte CRC-16); TCP ADU maks 260 byte (7 byte MBAP + PDU); port TCP 502.</p>
  <h4>Definisi &amp; notasi</h4><p>MBAP Header: header 7-byte pada Modbus TCP berisi Transaction ID, Protocol ID, Length, dan Unit ID yang menggantikan alamat serial dan CRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modbus TCP ADU = 7 (MBAP) + 253 (PDU) = 260 byte maksimum; tidak memakai CRC-16 karena integritas dijaga TCP/Ethernet.</p>
  <h4>Contoh &amp; latihan</h4><p>Server Modbus TCP mendengarkan di port 502; saat mem-bridging ke serial RS-485 lewat gateway, byte Unit ID meneruskan alamat slave RTU tujuan. Latihan: identifikasi 4 field di dalam MBAP header.</p>
  <h4>Batas Cakupan</h4><p>Modbus Security (TLS port 802) dibahas ringkas di cakupan keamanan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menerapkan standar resmi Modbus sebagai bagian dari IEC 61158. Sumber: Modbus Application Protocol Specification V1.1b3; Cedalo Modbus TCP Guide.</p>
  </details>
  <details>
  <summary><h3>B. Model Data Empat Tabel dan Pengalamatan Register</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan Coil, Discrete Input, Input Register, dan Holding Register beserta offset alamatnya.</p>
  <h4>Poin bahasan</h4><p>Coils (0xxxx, RW 1-bit); Discrete Inputs (1xxxx, RO 1-bit); Input Registers (3xxxx, RO 16-bit); Holding Registers (4xxxx, RW 16-bit).</p>
  <h4>Definisi &amp; notasi</h4><p>Holding Register: ruang memori 16-bit baca/tulis paling umum untuk setpoint, status, kecepatan VFD, dan hasil pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi 1-based (40001) di manual vendor biasanya setara offset PDU 0-based (0x0000) di paket Modbus.</p>
  <h4>Contoh &amp; latihan</h4><p>Manual VFD mencantumkan referensi frekuensi di Holding Register 40002 -&gt; pada instruksi PLC berbasis offset 0, alamat yang diisi adalah 1 (atau 40002 tergantung IDE). Latihan: konversi 4 alamat 1-based ke offset 0-based.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa apakah driver PLC memakai alamat 0-based atau 1-based.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan off-by-one yang paling sering terjadi saat pemetaan register. Sumber: Modbus Specification V1.1b3.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan alamat 40001 pada driver yang mengharapkan offset 0 sehingga membaca register sebelah atau memicu exception 02.</p>
  </details>
  <details>
  <summary><h3>C. Kode Fungsi Utama: FC03, FC06, dan FC16 (Plus FC01/02/04)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kode fungsi Modbus yang tepat untuk membaca atau menulis bit maupun blok register.</p>
  <h4>Poin bahasan</h4><p>FC03 (Read Holding Registers); FC06 (Write Single Register); FC16 (Write Multiple Registers); FC01/02/04/05 untuk bit dan input register.</p>
  <h4>Definisi &amp; notasi</h4><p>Function Code (FC): 1 byte perintah dalam PDU yang memberitahu server aksi baca/tulis apa yang harus dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4><p>FC03 dapat membaca hingga 125 register 16-bit (250 byte data) dalam satu transaksi; FC16 menulis hingga 123 register sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengirim pasangan 32-bit float (2 register) secara atomik ke VFD, gunakan FC16 (bukan dua kali FC06 terpisah). Latihan: pilih kode fungsi yang tepat untuk 4 skenario baca/tulis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi diagnostik vendor khusus di atas kode 65.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan jumlah transaksi dan konsistensi data multi-register. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>D. Endianness, Tipe Data 32-Bit (INT32/FLOAT), dan Word Swap</h3></summary>
  <p><strong>Catatan:</strong> Format Data</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan nilai 32-bit (REAL/DINT) yang tersebar pada dua register 16-bit tanpa nilai acak.</p>
  <h4>Poin bahasan</h4><p>Big-endian byte order pada Modbus; variasi urutan word (ABCD, CDAB, BADC, DCBA) antar merek sensor; skala bilangan bulat (mis. x10).</p>
  <h4>Definisi &amp; notasi</h4><p>Word Swap (CDAB): pertukaran posisi register tinggi dan register rendah ketika dua perangkat memakai urutan word 32-bit berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika nilai suhu float terbaca 1.2e+32 padahal seharusnya 25,4 C, uji pertukaran word (ABCD ke CDAB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pasangan register CDAB (reg rendah 0x0000, reg tinggi 0x41CC) ditukar menjadi ABCD 0x41CC0000 yang bernilai IEEE-754 float tepat 25,5. Latihan: gabungkan dua register HEX 0x41CB dan 0x3333 menjadi nilai float perkiraan (kunci: ~25,4).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aritmatika floating-point tingkat bit IEEE 754 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci keberhasilan integrasi meteran energi dan sensor pintar. Sumber: Modbus Specification V1.1b3; John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Kode Exception Modbus dan Mekanisme Validasi CRC-16</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca respons error standar Modbus untuk mempercepat pelacakan masalah pemetaan.</p>
  <h4>Poin bahasan</h4><p>Exception flag (FC + 0x80); kode 01 (Illegal Function), 02 (Illegal Data Address), 03 (Illegal Data Value), 04 (Server Failure); peran CRC-16.</p>
  <h4>Definisi &amp; notasi</h4><p>Exception Code: kode balasan khusus ketika frame Modbus diterima utuh tetapi permintaan tidak dapat dipenuhi server.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika balasan FC03 menjadi 0x83 diikuti byte 0x02, artinya permintaan ditolak karena alamat register tidak ada di server.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi jumlah register yang diminta dari 10 menjadi 6 langsung menghilangkan exception `0x02` pada perangkat yang hanya memiliki 6 register berurutan. Latihan: terjemahkan 4 balasan exception ke penyebab praktis.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tabel polinomial CRC-16 ditangani otomatis oleh firmware komunikasi PLC.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar troubleshooting cepat di Bab 15. Sumber: Modbus Specification V1.1b3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Praktik Register Mapping dan Driver Modbus di PLC</h2></summary>
<p><strong>Catatan:</strong> Implementasi</p>
  <details>
  <summary><h3>A. Merancang Tabel Peta Register (Register Map Document)</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dokumen pemetaan register yang jelas sebelum mulai menulis kode komunikasi.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib (Alamat, FC, Tipe Data, Endianness, Skala/Satuan, Arah R/W, Rentang Valid, Deskripsi); pemisahan blok baca dan blok tulis.</p>
  <h4>Definisi &amp; notasi</h4><p>Register Map: kontrak teknis tertulis antara perangkat lapangan (slave/server) dan program PLC (master/client).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan register yang dibaca bersamaan secara berurutan agar dapat diambil dalam satu transaksi FC03.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengelompokkan 12 register status VFD di 40100-40111 memangkas jumlah transaksi serial dari 12 menjadi hanya 1 transaksi. Latihan: susun tabel register map untuk satu flow meter pintar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol manajemen aset FDT/DTM.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin dokumentasi Buku 18 Bab 9 pada antarmuka jaringan. Sumber: Modbus Specification V1.1b3; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan State Machine Polling di PLC</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola banyak permintaan Modbus RTU/TCP berurutan tanpa saling menimpa koneksi.</p>
  <h4>Poin bahasan</h4><p>State machine sekuensial (IDLE -&gt; SEND -&gt; WAIT_DONE -&gt; NEXT_SLAVE -&gt; ERROR_DELAY); flag DONE/BUSY/ERROR; larangan trigger paralel di serial.</p>
  <h4>Definisi &amp; notasi</h4><p>Sequential Polling Engine: pola FSM yang memastikan hanya satu transaksi serial berjalan pada satu waktu hingga selesai atau timeout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pindah state hanya ketika `bDone OR bError`; tambahkan delay kecil sebelum mengulang perangkat yang sedang offline.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Slave 3 sedang mati, polling engine menandainya offline setelah 3 kali gagal lalu tetap melayani Slave 1, 2, dan 4 dengan normal. Latihan: gambar diagram FSM 5 state untuk 4 perangkat.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan protokol siklik otomatis seperti PROFINET IO yang ditangani hardware.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip FSM dan modularitas POU dari Buku 18. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Blok Baca (Grouping) dan Jeda Komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Performa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat waktu pembaruan data tanpa membebani CPU slave atau bandwidth bus.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan register berdekatan; batasan gap kosong yang masih efisien; pemisahan polling cepat (status) vs lambat (parameter/energi).</p>
  <h4>Definisi &amp; notasi</h4><p>Polling Tiering: membagi variabel ke kelas cepat (setiap 200 ms) dan kelas lambat (setiap 5 s) sesuai kebutuhan proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsumsi waktu = jumlah blok x waktu transaksi rata-rata; selalu lebih efisien membaca 1 blok berisi 20 register dibanding 10 blok terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Data arus motor dibaca tiap 500 ms sementara kWh kumulatif cukup dibaca tiap 10 detik. Latihan: hitung penghematan waktu siklus untuk 3 kelas polling.</p>
  <h4>Batas Cakupan</h4><p>Hindari melewati batas 125 register per transaksi FC03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori poll cycle Bab 1D dengan kode nyata. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>D. Menulis Perintah Aman (Write on Change &amp; Heartbeat)</h3></summary>
  <p><strong>Catatan:</strong> Keandalan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah keausan EEPROM perangkat lapangan akibat penulisan register setpoint berulang tiap siklus.</p>
  <h4>Poin bahasan</h4><p>Pola write-on-change (kirim hanya saat nilai berubah); heartbeat watchdog bit; konfirmasi baca balik (read-back verify).</p>
  <h4>Definisi &amp; notasi</h4><p>EEPROM Wear Protection: beberapa perangkat lapangan menyimpan setpoint ke memori non-volatile sehingga menulis terus-menerus tiap detik dapat merusak chip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Trigger tulis hanya jika `|rSP_baru - rSP_terkirim| &amp;gt; epsilon` atau ada perintah eksplisit operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis setpoint frekuensi VFD hanya saat berubah memangkas operasi tulis dari 86.400 kali/hari menjadi hanya belasan kali. Latihan: tulis kondisi pemicu `bWriteReq` dalam ST.</p>
  <h4>Batas Cakupan</h4><p>Catatan: baca datasheet perangkat untuk mengetahui register mana yang disimpan ke EEPROM.</p>
  <h4>Keterkaitan</h4><p>Melindungi keandalan perangkat keras lapangan jangka panjang. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan blok FC06/FC16 langsung ke clock pulse 100 ms tanpa logika write-on-change.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Timeout, Stale Data, dan Bit Kualitas</h3></summary>
  <p><strong>Catatan:</strong> Keandalan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai data komunikasi yang sudah basi agar logika kontrol tidak bereaksi pada angka lama.</p>
  <h4>Poin bahasan</h4><p>Penghitung kegagalan berturut-turut; timer komunikasi putus (stale timer); bit kualitas `bCommOK` per perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Stale Data: nilai lama yang masih tertahan di memori PLC setelah komunikasi dengan sensor atau slave terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika `iFailCount &amp;gt;= 3` maka `bCommOK := FALSE` dan paksa perangkat masuk mode aman atau tahan nilai sesuai spesifikasi proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat kabel RS-485 ke meteran tekanan terlepas, dalam 1,5 s `bCommOK` turun ke FALSE dan HMI menampilkan ikon abu-abu `COMM LOST`. Latihan: hubungkan `bCommOK` ke izin Auto blok PID Buku 19.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan interlock keselamatan keras terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyatukan diagnostik komunikasi dengan fail-safe Buku 19 Bab 12A. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>F. Uji Mandiri dengan Simulator Modbus Sebelum Komisioning</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi logika mapping, word swap, dan exception handling di laptop memakai simulator sebelum ke panel.</p>
  <h4>Poin bahasan</h4><p>Pengujian dengan server Modbus simulasi; injeksi exception 02 dan timeout buatan; pengecekan ulang nilai skala dan tanda negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-FAT Protocol Check: validasi menyeluruh alamat register dan format data di meja kerja untuk memangkas waktu komisioning di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji minimal 4 titik nilai (nol, positif kecil, negatif bila signed, dan nilai maksimum) pada setiap register kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji simulasi mengungkap bahwa format float perangkat menggunakan CDAB sebelum PLC tiba di lapangan. Latihan: buat checklist uji 5 butir untuk driver Modbus TCP baru.</p>
  <h4>Batas Cakupan</h4><p>Simulator tidak menangkap masalah kabel fisik RS-485 atau interferensi EMC.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip uji awal Buku 18 Bab 11 pada komunikasi industri. Sumber: Cedalo Modbus TCP Guide; Modbus Specification V1.1b3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: PROFINET IO pada Otomasi Pabrik</h2></summary>
<p><strong>Catatan:</strong> Ethernet Real-Time</p>
  <details>
  <summary><h3>A. Arsitektur IO-Controller, IO-Device, dan IO-Supervisor</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran tiga aktor utama dalam jaringan PROFINET IO.</p>
  <h4>Poin bahasan</h4><p>IO-Controller (PLC); IO-Device (remote I/O, VFD, valve manifold); IO-Supervisor (laptop engineering/diagnostik); hubungan provider-consumer.</p>
  <h4>Definisi &amp; notasi</h4><p>PROFINET IO: standar Ethernet industri real-time (IEC 61158/61784) untuk pertukaran data I/O siklik antara pengendali dan perangkat lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu IO-Controller dapat mengelola puluhan IO-Device dengan periode update deterministik (mis. 1-4 ms).</p>
  <h4>Contoh &amp; latihan</h4><p>PLC S7-1500 bertindak sebagai IO-Controller yang membaca modul remote ET 200SP dan mengendalikan 4 VFD sebagai IO-Device. Latihan: petakan peran 3 alat pada lini konveyor ke arsitektur PROFINET.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan PROFIsafe detail (keselamatan fungsional terpisah).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekosistem Ethernet real-time setelah Modbus Bab 3-4. Sumber: IEC 61158; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Peran File GSDML, Nama Perangkat, dan Topologi</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan identifikasi perangkat PROFINET agar komunikasi otomatis terbentuk saat perangkat diganti.</p>
  <h4>Poin bahasan</h4><p>File deskripsi XML (GSDML); pentingnya `Device Name` (bukan sekadar IP); topologi ring MRP untuk toleransi putus kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>GSDML (Generic Station Description Markup Language): file XML dari vendor yang menjelaskan modul, slot, parameter, dan diagnostik suatu IO-Device.</p>
  <h4>Rumus &amp; prosedur</h4><p>IO-Controller mengenali perangkat lewat `NameOfStation` (nama logis) lalu secara otomatis menetapkan alamat IP saat startup.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat modul remote I/O rusak diganti baru, switch yang mendukung LLDP/topology otomatis memberi nama dan konfigurasi tanpa perlu laptop. Latihan: jelaskan mengapa dua perangkat tidak boleh berbagi Device Name sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi switch managed tingkat enterprise.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep self-healing dasar di lantai pabrik. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Performa: NRT, RT, dan IRT</h3></summary>
  <p><strong>Catatan:</strong> Performa</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas komunikasi PROFINET sesuai kebutuhan waktu siklus aplikasi.</p>
  <h4>Poin bahasan</h4><p>Non-Real-Time (TCP/IP untuk konfigurasi/web); Real-Time (RT, layer-2 langsung, ~1-10 ms); Isochronous Real-Time (IRT, sinkronisasi gerak &amp;lt; 1 ms).</p>
  <h4>Definisi &amp; notasi</h4><p>RT (Real-Time): melewati tumpukan TCP/IP untuk data I/O siklik sehingga latensi jauh lebih rendah dan deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan RT untuk I/O umum &amp; VFD; gunakan IRT hanya untuk kontrol gerak tersinkronisasi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini pengisian botol memakai RT 4 ms untuk seluruh remote I/O dan katup, sementara sumbu sinkronisasi cam memakai IRT 1 ms. Latihan: pasangkan 4 aplikasi ke NRT, RT, atau IRT.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme TSN dan scheduling switch ASIC berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep determinisme Bab 1C ke implementasi nyata. Sumber: IEC 61158; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Kanal, Alarm Perangkat, dan Modul Error</h3></summary>
  <p><strong>Catatan:</strong> Diagnostik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fitur diagnostik bawaan PROFINET untuk mendeteksi kabel putus atau modul lepas otomatis.</p>
  <h4>Poin bahasan</h4><p>Bit diagnostik per modul/kanal; pembedaan fault komunikasi vs fault sinyal analog; pembacaan status via OB/FB diagnostik.</p>
  <h4>Definisi &amp; notasi</h4><p>Built-in Diagnostics: pelaporan otomatis oleh IO-Device ke IO-Controller saat terjadi putus kabel, short-circuit, atau kegagalan catu daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan status diagnostik hardware terlebih dahulu sebelum menambah timer polling manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat salah satu konektor M12 sensor dicabut, LED `SF/BF` langsung menyala dan PLC menerima alamat modul beserta nomor kanal yang terganggu. Latihan: bandingkan diagnostik PROFINET vs Modbus RTU.</p>
  <h4>Batas Cakupan</h4><p>API spesifik pembacaan record diagnostik bervariasi antar IDE.</p>
  <h4>Keterkaitan</h4><p>Memudahkan troubleshooting jaringan industri di Bab 15. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Baik Konfigurasi PROFINET</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan disiplin dasar penamaan, update time, dan watchdog time pada proyek baru.</p>
  <h4>Poin bahasan</h4><p>Konvensi nama perangkat berbasis lokasi panel (mis. `p01-rio-01`); penyesuaian watchdog time 3x update time; larangan duplikat nama.</p>
  <h4>Definisi &amp; notasi</h4><p>Watchdog Time: batas waktu maksimum tanpa paket siklik valid sebelum IO-Controller menyatakan perangkat terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel `Update Time` sesuai dinamika proses (mis. 4-8 ms untuk I/O umum) agar tidak membuang beban CPU pada 1 ms yang tak perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan update time sensor suhu lambat dari 1 ms ke 16 ms mengurangi utilisasi bandwidth segmen I/O secara drastis. Latihan: buat checklist 5 butir sebelum download konfigurasi PROFINET.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup keamanan siber PROFINET mendalam (milik Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung sebelum membahas EtherNet/IP Bab 6. Sumber: IEC 61158; PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: EtherNet/IP dan Pengantar EtherCAT</h2></summary>
<p><strong>Catatan:</strong> Ethernet Real-Time</p>
  <details>
  <summary><h3>A. Arsitektur EtherNet/IP dan Protokol CIP</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja EtherNet/IP yang menjalankan Common Industrial Protocol (CIP) di atas Ethernet standar.</p>
  <h4>Poin bahasan</h4><p>Hubungan TCP/IP + UDP/IP; Explicit Messaging (TCP port 44818) vs Implicit/Cyclic I/O Messaging (UDP port 2222); file EDS.</p>
  <h4>Definisi &amp; notasi</h4><p>CIP (Common Industrial Protocol): model objek bersama yang dipakai EtherNet/IP, DeviceNet, dan ControlNet untuk data, konfigurasi, dan kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Explicit (TCP 44818) = permintaan konfigurasi/diagnostik sesekali; Implicit (UDP 2222) = data I/O siklik berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>PLC mengendalikan VFD lewat koneksi UDP 2222 dengan RPI (Requested Packet Interval) 10 ms sekaligus membaca kode error via TCP 44818. Latihan: bedakan fungsi TCP 44818 dan UDP 2222.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas CIP Safety atau CIP Security mendalam (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekosistem Ethernet utama bersama PROFINET Bab 5. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. RPI, File EDS, dan Manajemen Trafik Multicast</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur interval paket RPI dan memahami peran file deskripsi EDS pada EtherNet/IP.</p>
  <h4>Poin bahasan</h4><p>Pemilihan RPI sesuai jenis perangkat; file EDS (Electronic Data Sheet); perbedaan Unicast vs Multicast (IGMP Snooping).</p>
  <h4>Definisi &amp; notasi</h4><p>RPI (Requested Packet Interval): periode waktu yang diminta pengendali agar perangkat mengirimkan pembaruan data I/O secara berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mode Unicast bila tersedia atau aktifkan IGMP Snooping pada switch managed agar trafik multicast tidak membanjiri seluruh port.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada RPI = 10 ms untuk 1 koneksi I/O, laju paket adalah 1 / 0,01 s = 100 paket/detik (atau 200 paket/detik dua arah; untuk 10 perangkat = 2.000 paket/detik). Latihan: hitung laju paket per detik jika RPI = 5 ms (kunci: 200 paket/detik per arah).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi switch tingkat lanjut berada di luar cakupan Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke pembahasan switch dan segmentasi Bab 9. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja EtherCAT (Processing on the Fly)</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan EtherCAT mencapai waktu siklus mikrodetik untuk kontrol gerak dan mesin cepat.</p>
  <h4>Poin bahasan</h4><p>Satu frame Ethernet melintasi seluruh slave secara berantai; tiap slave membaca/menulis data saat frame lewat; file ESI XML.</p>
  <h4>Definisi &amp; notasi</h4><p>Processing on the Fly: teknik di mana setiap node EtherCAT mengekstrak perintah dan menyisipkan data masukannya tepat ketika frame Ethernet mengalir melewati ASIC-nya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tidak menunggu store-and-forward per switch, overhead frame sangat rendah dan waktu siklus bisa di bawah 1 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin cetak dan robot multi-sumbu memanfaatkan EtherCAT untuk menjaga sinkronisasi posisi belasan motor servo. Latihan: bandingkan cara frame melewati node pada Ethernet bintang biasa vs EtherCAT.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; tidak membahas tuning Distributed Clocks mendalam.</p>
  <h4>Keterkaitan</h4><p>Memberi wawasan lengkap atas tiga protokol Ethernet real-time terbesar di industri. Sumber: IEC 61158; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Ringkas: Modbus TCP vs PROFINET vs EtherNet/IP vs EtherCAT</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih protokol yang tepat berdasarkan kebutuhan kecepatan, keterbukaan, dan ekosistem perangkat.</p>
  <h4>Poin bahasan</h4><p>Aspek port/lapisan, file deskripsi (Register Map vs GSDML vs EDS vs ESI), waktu siklus tipikal, kemudahan integrasi multi-vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Selection Matrix: panduan objektif memilih protokol berdasarkan kasus penggunaan nyata di pabrik, bukan sekadar tren.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Modbus TCP untuk integrasi sederhana/meteran; PROFINET/EtherNet-IP untuk kontrol pabrik umum; EtherCAT untuk mesin sinkronisasi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pabrik dapat memiliki EtherCAT di dalam mesin presisi, PROFINET antar panel lini, dan Modbus TCP ke panel genset. Latihan: pilih protokol terbaik untuk 4 skenario mesin baru.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan biaya lisensi spesifik proyek harus dicek per vendor.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh fieldbus Ethernet Bab 3-6 sebelum masuk HART &amp; OPC UA. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Gateway Lintas Protokol</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perangkat lama atau berbeda ekosistem melalui gateway protokol terstandar.</p>
  <h4>Poin bahasan</h4><p>Contoh gateway Modbus RTU ke TCP, Modbus TCP ke PROFINET, EtherCAT ke OPC UA; risiko latensi tambahan dan titik tunggal kegagalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Protocol Gateway: perangkat penerjemah yang memetakan register/data dari satu protokol lapangan ke protokol lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu dokumentasikan peta pemetaan (mapping table) di kedua sisi gateway agar teknisi mudah melacak nilai jika terjadi anomali.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gateway PROFINET-to-Modbus-TCP memungkinkan PLC utama membaca 6 meteran daya energi tanpa merubah panel gardu. Latihan: sebutkan 2 risiko utama jika memakai terlalu banyak gateway berlapis.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi edge compute berbasis kontainer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju lanskap gateway HART Bab 7 dan segmentasi Bab 9. Sumber: Modbus Specification V1.1b3; IEC 61158.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: HART dalam Lanskap Jaringan (Gateway dan Multiplexer)</h2></summary>
<p><strong>Catatan:</strong> Field Instrument</p>
  <details>
  <summary><h3>A. Konsep Tumpang Tindih Sinyal Digital pada 4-20 mA</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami posisi HART sebagai jembatan antara instrumen analog 4-20 mA dan data diagnostik digital.</p>
  <h4>Poin bahasan</h4><p>Modulasi FSK Bell 202 (1200 Hz dan 2200 Hz) di atas loop 4-20 mA; kompatibilitas mundur dengan kartu AI standar.</p>
  <h4>Definisi &amp; notasi</h4><p>HART (Highway Addressable Remote Transducer): protokol hibrida analog-digital untuk membaca variabel sekunder dan status kesehatan transmitter tanpa kabel tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal digital FSK bernilai rata-rata nol sehingga tidak mengganggu pembacaan arus analog 4-20 mA yang masuk ke PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter tekanan HART tetap mengirim nilai utama lewat 4-20 mA ke PLC sekaligus mengirim suhu sel sensor lewat jalur digital ke multiplexer. Latihan: sebutkan 2 manfaat membaca data HART selain nilai PV.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi perangkat HART secara mendalam ada di Buku 44.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan materi 4-20 mA Buku 19 ke ekosistem jaringan Buku 20. Sumber: Petruzella (2023), ed. ke-6, Bab 2; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Peran HART Multiplexer dan Gateway</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan multiplexer/gateway HART untuk mengumpulkan diagnostik dari puluhan transmitter lapangan.</p>
  <h4>Poin bahasan</h4><p>Jalur paralel ke sistem manajemen aset (AMS); gateway HART-to-Modbus TCP atau HART-to-PROFINET; isolasi beban loop.</p>
  <h4>Definisi &amp; notasi</h4><p>HART Multiplexer: perangkat pemindai bergilir yang menumpang pada banyak loop 4-20 mA untuk menyalurkan data diagnostik ke workstation pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total resistansi loop HART wajib memenuhi minimum ~250 Ohm agar sinyal FSK dapat terbaca dengan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Multiplexer 16-kanal membaca status 16 transmitter tangki lalu meneruskannya ke gateway Ethernet tanpa mengubah program kontrol PLC utama. Latihan: jelaskan perbedaan tugas multiplexer vs kartu AI HART langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup panduan konfigurasi parameter perangkat HART (Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan arsitektur integrasi instrumen cerdas ke jaringan pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. WirelessHART sebagai Opsi Perluasan Pemantauan</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran WirelessHART dalam jaringan pemantauan aset yang sulit dijangkau kabel.</p>
  <h4>Poin bahasan</h4><p>Topologi mesh 2,4 GHz; penggunaan untuk pemantauan non-kritis (suhu bearing, level tangki jauh); gateway ke Modbus TCP/OPC UA.</p>
  <h4>Definisi &amp; notasi</h4><p>WirelessHART Gateway: titik pengumpul data jaringan mesh nirkabel yang menerjemahkan pembacaan sensor ke protokol Ethernet pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan kabel untuk loop kontrol kritis/keselamatan; pakai nirkabel terutama untuk pemantauan kondisi dan tren lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor getaran nirkabel pada pompa area utilitas mengirim status ke gateway yang dibaca SCADA melalui Modbus TCP. Latihan: sebutkan 2 alasan tidak menempatkan interlock darurat di jaringan nirkabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan RF atau analisis redaman antena.</p>
  <h4>Keterkaitan</h4><p>Melengkapi lanskap perangkat lapangan pintar pada piramida otomasi. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Batas Tanggung Jawab PLC vs Asset Management</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan lalu lintas data kontrol real-time dari data pemeliharaan instrumen.</p>
  <h4>Poin bahasan</h4><p>PLC membaca PV kritis lewat 4-20 mA; sistem manajemen aset membaca diagnostik HART melalui jalur terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Separation of Concerns: menjaga waktu siklus PLC tetap bersih dan cepat tanpa dibebani pembacaan string diagnostik panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Data yang dibutuhkan kontrol cepat masuk ke I/O siklik; data pemeliharaan berkala masuk lewat gateway/multiplexer.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan kecil pada PC manajemen aset tidak boleh menghentikan pembacaan 4-20 mA pada PLC produksi. Latihan: klasifikasikan 4 jenis data instrumen ke jalur kontrol atau jalur pemeliharaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur penuh DCS kilang (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prinsip pemisahan jalur menuju OPC UA Bab 8. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari Data Mentah Fieldbus ke Model Semantik</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterbatasan register angka mentah (Modbus/HART) yang memotivasi penggunaan OPC UA.</p>
  <h4>Poin bahasan</h4><p>Tidak adanya nama/satuan bawaan pada Modbus register; perlunya pemetaan manual; manfaat model informasi terstruktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Semantic Gap: kesenjangan antara angka mentah seperti `40001 = 254` dan makna penuhnya seperti `Boiler2.OutletTemp = 25.4 degC`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin banyak lapisan SCADA/MES yang mengonsumsi data, semakin besar nilai model informasi semantik seperti OPC UA.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu server OPC UA di PLC menghilangkan kebutuhan menebak arti ratusan alamat register di sisi SCADA. Latihan: beri 2 contoh biaya pemeliharaan akibat semantic gap.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual sebelum Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pembahasan OPC UA (IEC 62541) di Bab 8. Sumber: IEC 62541-1:2025; Atorcom OPC UA Guide.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: OPC UA untuk Interoperabilitas Industri</h2></summary>
<p><strong>Catatan:</strong> OPC UA</p>
  <details>
  <summary><h3>A. Evolusi dari OPC Classic ke OPC UA (IEC 62541)</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan industri bermigrasi dari OPC DA berbasis Windows/DCOM ke OPC UA lintas platform.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan DCOM lama; sifat lintas OS (Linux/Windows/PLC embedded); independensi vendor; kesiapan Industri 4.0.</p>
  <h4>Definisi &amp; notasi</h4><p>OPC UA (IEC 62541): standar terbuka untuk pertukaran data industri yang aman, andal, independen platform, dan bermodel semantik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu standar yang menyatukan PLC, SCADA, MES, dan aplikasi analitik tanpa bergantung pada teknologi DCOM Windows.</p>
  <h4>Contoh &amp; latihan</h4><p>PLC modern dari berbagai merek dapat menjalankan server OPC UA bawaan yang langsung dibaca SCADA Linux maupun Windows. Latihan: sebutkan 3 kelemahan OPC Classic dibanding OPC UA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail spesifikasi lengkap seluruh bagian IEC 62541-1..24.</p>
  <h4>Keterkaitan</h4><p>Menjawab kebutuhan interoperabilitas dari Bab 7E. Sumber: IEC 62541-1:2025; Omron OPC UA Outline.</p>
  </details>
  <details>
  <summary><h3>B. AddressSpace, Node, dan Model Informasi Semantik</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara OPC UA menyusun data sebagai pohon objek lengkap dengan nama, tipe, dan satuan.</p>
  <h4>Poin bahasan</h4><p>Objek, Variabel, Metode; BrowseName dan NodeId; hierarchical references; companion specifications (mis. PackML/UMATI).</p>
  <h4>Definisi &amp; notasi</h4><p>AddressSpace: struktur pohon logis di dalam server OPC UA tempat setiap sensor, mesin, dan alarm direpresentasikan sebagai Node bermakna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap Node menyimpan metadata lengkap (Value, DataType, EngineeringUnits, StatusCode, Timestamp).</p>
  <h4>Contoh &amp; latihan</h4><p>Klien menelusuri pohon `Line01 -&gt; Tank02 -&gt; Level_PV` dan langsung melihat nilai `2.45`, satuan `m`, dan status `Good`. Latihan: rancang hierarki AddressSpace 3 level untuk stasiun pengisian botol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan companion specification XML tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan UDT terstruktur dari Buku 18 Bab 5 agar AddressSpace rapi. Sumber: IEC 62541-1:2025; Atorcom OPC UA Guide.</p>
  </details>
  <details>
  <summary><h3>C. Pola Client/Server (Subscription) vs PubSub</h3></summary>
  <p><strong>Catatan:</strong> Komunikasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pola komunikasi OPC UA sesuai kebutuhan polling HMI, historian, atau distribusi massal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Read/Write permintaan tunggal vs Subscription (kirim saat berubah); konsep PubSub (IEC 62541-14) untuk banyak pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Subscription (Report by Exception): klien mendaftarkan Node yang diminati lalu server hanya mengirimkan pembaruan ketika nilainya berubah melewati deadband.</p>
  <h4>Rumus &amp; prosedur</h4><p>Subscription menghemat bandwidth jaringan drastis dibanding klien yang melakukan polling agresif setiap 100 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>SCADA berlangganan 500 tag suhu lambat dengan sampling interval 500 ms dan publishing interval 1000 ms. Latihan: bandingkan efisiensi polling vs subscription pada proses stabil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi PubSub over TSN tingkat riset.</p>
  <h4>Keterkaitan</h4><p>Memperluas pola komunikasi Bab 1D ke standar modern. Sumber: IEC 62541-1:2025; IEC 62541-14.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran Umum Keamanan Bawaan OPC UA</h3></summary>
  <p><strong>Catatan:</strong> Keamanan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep sertifikat X.509, enkripsi, dan autentikasi pengguna secara fungsional.</p>
  <h4>Poin bahasan</h4><p>Kriptografi asimetris X.509 untuk jabat tangan; kebijakan keamanan (Basic256Sha256); peran username/password atau sertifikat; hindari mode `None` di produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Trust List: daftar sertifikat klien/server yang secara eksplisit disetujui administrator untuk saling bertukar data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: selalu gunakan enkripsi dan penandatanganan (`SignAndEncrypt`) untuk koneksi antar zona jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Koneksi OPC UA antara PLC dan SCADA ditolak sampai sertifikat SCADA dipindahkan ke folder trusted pada PLC. Latihan: jelaskan risiko meninggalkan Security Policy pada mode `None`.</p>
  <h4>Batas Cakupan</h4><p>Detail manajemen PKI dan keamanan jaringan pabrik menyeluruh ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keamanan aplikasi tanpa menggantikan cakupan Buku 22. Sumber: IEC 62541-2; Atorcom OPC UA Guide.</p>
  </details>
  <details>
  <summary><h3>E. Merancang Integrasi PLC ke SCADA via OPC UA</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun batasan tag yang diekspos server OPC UA agar beban CPU PLC tetap terkendali.</p>
  <h4>Poin bahasan</h4><p>Membuat interface server khusus (Server Interface); jangan mengekspos seluruh tag internal; pantau jumlah sesi dan node aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Curated Exposure: hanya menerbitkan UDT ringkasan (status, PV, alarm, command yang diizinkan) agar sistem luar tidak merusak memori internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan data Read-Only (PV, Status, Alarm) dari Read-Write (Setpoint, Perintah) dengan hak akses berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>PLC mengekspos `UDT_LineSummary` dari Buku 18 sebagai satu objek OPC UA terstruktur sehingga integrator SCADA tinggal menyeret satu node. Latihan: daftarkan 8 tag wajib yang diekspos untuk satu stasiun pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan layar grafis SCADA.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan OPC UA sebelum masuk segmentasi jaringan Bab 9. Sumber: IEC 62541-1:2025; Omron OPC UA Outline.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Segmentasi Jaringan, VLAN, dan Switch Industri</h2></summary>
<p><strong>Catatan:</strong> Infrastruktur</p>
  <details>
  <summary><h3>A. Pengalamatan IP, Subnet Mask, dan Gateway Default</h3></summary>
  <p><strong>Catatan:</strong> Dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja pengalamatan IPv4 pada jaringan mesin OT.</p>
  <h4>Poin bahasan</h4><p>Konsep alamat IP unik, subnet mask (`/24` = `255.255.255.0`), dan default gateway untuk lintas subnet; larangan DHCP liar untuk perangkat I/O.</p>
  <h4>Definisi &amp; notasi</h4><p>Static IP Addressing: penetapan alamat IP tetap pada PLC, HMI, VFD, dan gateway agar komunikasi selalu stabil setelah listrik padam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Subnet `192.168.10.0/24` memiliki 254 alamat host valid (`192.168.10.1` hingga `192.168.10.254`).</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh perangkat kontrol lini 1 berada di `192.168.10.x/24`, sedangkan lini 2 berada di `192.168.20.x/24`. Latihan: tentukan apakah `192.168.10.15` dan `192.168.11.15` satu subnet pada `/24`.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas subnetting VLSM kompleks atau IPv6 korporat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan zona di subbab 9B dan troubleshooting Bab 15. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Jaringan Kontrol Wajib Dipisahkan dari Jaringan Kantor</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami risiko menggabungkan trafik produksi real-time dengan lalu lintas IT biasa (broadcast storm, virus, update OS).</p>
  <h4>Poin bahasan</h4><p>Dampak broadcast storm pada PLC; stabilitas komunikasi mesin; pengurangan permukaan serangan siber secara dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Network Segmentation: pemisahan logis atau fisik jaringan pabrik ke dalam zona-zona fungsional (I/O mesin, SCADA/HMI, kantor IT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mencolokkan kabel LAN kantor langsung ke switch fieldbus I/O tanpa firewall atau gateway terkontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat satu laptop kantor mengalami loop kabel dan memicu broadcast storm, jaringan mesin produksi tetap beroperasi tanpa terputus. Latihan: sebutkan 3 keuntungan segmentasi jaringan OT.</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan firewall zona/conduit IEC 62443 dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip dasar isolasi sebelum konsep VLAN 9C. Sumber: NIST SP 800-82 (ringkasan); Cedalo Modbus TCP Guide.</p>
  </details>
  <details>
  <summary><h3>C. Konsep VLAN Tingkat Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana VLAN membagi satu switch managed menjadi beberapa jaringan logis terpisah.</p>
  <h4>Poin bahasan</h4><p>ID VLAN (mis. VLAN 10 Kontrol, VLAN 20 HMI/SCADA, VLAN 30 Kamera); port Access vs Trunk (802.1Q).</p>
  <h4>Definisi &amp; notasi</h4><p>VLAN (Virtual Local Area Network): pengelompokan port switch secara logis sehingga trafik broadcast satu VLAN tidak merembes ke VLAN lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perangkat di VLAN berbeda hanya dapat berkomunikasi melalui router/firewall dengan aturan izin eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Kamera inspeksi ber-bandwidth besar ditempatkan pada VLAN 30 agar tidak memperlambat paket kontrol PROFINET di VLAN 10. Latihan: rancang pembagian 3 VLAN untuk satu gedung produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi CLI switch vendor spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengatur lalu lintas multicast/broadcast dari Bab 6B secara rapi. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Unmanaged vs Managed Switch di Panel Industri</h3></summary>
  <p><strong>Catatan:</strong> Perangkat Keras</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih switch yang tepat sesuai tingkat kebutuhan diagnostik, redundansi, dan filter multicast.</p>
  <h4>Poin bahasan</h4><p>Kelebihan/keterbatasan unmanaged switch; fitur wajib managed switch (IGMP Snooping, QoS, SNMP, redundansi ring RSTP/MRP, mirror port).</p>
  <h4>Definisi &amp; notasi</h4><p>Managed Industrial Switch: switch yang dapat dikonfigurasi untuk memantau status port, memisahkan VLAN, dan memprioritaskan paket kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pilih switch berdaya 24 VDC dengan rating suhu industri (-10..60 C) dan pemasangan DIN-rail untuk panel kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Switch managed memungkinkan teknisi melakukan `port mirroring` ke Wireshark saat mendiagnosis paket Modbus TCP yang hilang. Latihan: sebutkan 3 fitur managed switch yang tidak dimiliki unmanaged switch.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain switch core data center.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan topologi Ethernet Bab 5-6. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Peran Gateway dan DMZ Ringkas antara OT dan IT</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara aman mengalirkan data produksi dari PLC ke server MES/cloud melalui lapisan perantara.</p>
  <h4>Poin bahasan</h4><p>Posisi gateway OPC UA/MQTT di zona perantara; prinsip satu arah/terbatas; penghindaran port forwarding langsung ke PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>OT/IT Boundary: titik pertemuan terkendali di mana hanya data tertentu yang diizinkan keluar dari jaringan kontrol menuju sistem bisnis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biarkan gateway membaca data PLC secara lokal lalu meneruskannya ke IT; jangan izinkan banyak aplikasi IT melakukan polling langsung ke PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Gateway Edge mengumpulkan data dari 4 PLC melalui OPC UA dan meneruskannya ke server historian perusahaan. Latihan: gambar diagram sederhana alur PLC -&gt; Gateway -&gt; Historian.</p>
  <h4>Batas Cakupan</h4><p>Perancangan arsitektur keamanan DMZ IEC 62443 mendalam ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum studi kasus arsitektur jaringan pabrik Bab 10-14. Sumber: Cedalo Modbus TCP Guide; IEC 62541-1:2025.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Studi Kasus 1: Jaringan Meteran Energi Modbus RTU ke TCP</h2></summary>
<p><strong>Catatan:</strong> Studi Kasus</p>
  <details>
  <summary><h3>A. Arsitektur Sistem dan Daftar Alamat Meteran</h3></summary>
  <p><strong>Catatan:</strong> Desain</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang integrasi 8 power meter RS-485 ke PLC utama melalui gateway Modbus RTU-to-TCP.</p>
  <h4>Poin bahasan</h4><p>Topologi daisy-chain RS-485 (19200 bps, 8E1); Slave ID 1..8; terminasi 120 Ohm di ujung; IP statis gateway `192.168.10.50` port 502.</p>
  <h4>Definisi &amp; notasi</h4><p>RTU-to-TCP Bridging: menerjemahkan frame Modbus TCP (menggunakan Unit ID) menjadi permintaan Modbus RTU serial pada jalur RS-485.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu polling satu meteran ~ 45 ms; 8 meteran x 45 ms = 360 ms per putaran (aman untuk pembaruan 1 detik).</p>
  <h4>Contoh &amp; latihan</h4><p>PLC memanggil gateway `192.168.10.50:502` secara berurutan dengan Unit ID 1 sampai 8 untuk membaca tegangan, arus, dan kW. Latihan: hitung waktu putaran bila jumlah meteran ditambah menjadi 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup instalasi CT/PT tegangan menengah gardu listrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori RS-485 Bab 2 dan Modbus Bab 3-4 secara utuh. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Register Daya, Arus, dan Tegangan (FLOAT32)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pemetaan register blok berurutan beserta verifikasi word swap CDAB.</p>
  <h4>Poin bahasan</h4><p>Pembacaan FC03 mulai alamat 40001 sebanyak 24 register (12 float); penanganan konversi skala kW/kWh.</p>
  <h4>Definisi &amp; notasi</h4><p>Block Read Efficiency: mengambil seluruh parameter satu meteran dalam satu panggilan FC03 alih-alih 12 panggilan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>24 register = 48 byte data (jauh di bawah batas PDU 253 byte).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pengujian byte-swap CDAB, nilai tegangan fasa terbaca tepat 220,4 V cocok dengan layar meteran fisik. Latihan: tulis baris register map untuk Tegangan, Arus, Faktor Daya, dan Energi Total.</p>
  <h4>Batas Cakupan</h4><p>Alamat register aktual wajib dicek terhadap manual merek meteran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 3D dan 4A. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>C. Logika Polling Engine dan Deteksi Meteran Offline</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola urutan Unit ID 1..8 dengan deteksi timeout agar satu meteran mati tidak menghentikan sisanya.</p>
  <h4>Poin bahasan</h4><p>State machine sekuensial; timeout 500 ms; 3 kali retry; penandaan `bMeterCommOK[1..8]` dan nilai fallback.</p>
  <h4>Definisi &amp; notasi</h4><p>Graceful Degradation: tetap menyajikan data meteran yang sehat meskipun satu unit sedang dimatikan untuk perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika `bMeterCommOK[i] = FALSE`, tahan nilai energi terakhir dan kirim status kualitas `Bad` ke SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika panel sub-distribusi nomor 5 dimatikan, meteran 1-4 dan 6-8 tetap terbarui normal setiap detik. Latihan: buat logika jeda tunggu 10 s untuk meteran yang sudah dinyatakan offline.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyeimbangan beban otomatis gardu listrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan FSM polling Bab 4B dan stale-data guard Bab 4E. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kabel Fisik dan Uji Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan Polaritas D+/D-, terminasi, dan checksum CRC-16 bersih tanpa packet loss.</p>
  <h4>Poin bahasan</h4><p>Pengukuran resistansi bus mati (~60 Ohm dengan dua terminasi 120 Ohm paralel); pemantauan rasio error CRC (&amp;lt; 0,1%).</p>
  <h4>Definisi &amp; notasi</h4><p>Termination Check: pada bus RS-485 yang tidak bertegangan, hambatan terukur antara D+ dan D- harus sekitar 60 Ohm (dua resistor 120 Ohm paralel).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_eq = (120 x 120) / (120 + 120) = 60 Ohm (indikasi tepat dua terminasi terpasang).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika multimeter membaca 40 Ohm, itu petunjuk kuat terdapat 3 resistor terminasi aktif yang salah posisi. Latihan: hitung hambatan terukur jika hanya 1 terminasi aktif.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran hambatan wajib dilakukan saat catu daya seluruh node mati.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan instalasi Bab 2B ke verifikasi lapangan Bab 15. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Serah Terima Jaringan Energi</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membundel peta alamat, foto posisi switch terminasi, register map, dan log uji ke dokumen rilis.</p>
  <h4>Poin bahasan</h4><p>Tabel IP/Unit ID; skema topologi satu halaman; bukti tangkapan layar nilai meteran vs nilai HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>As-Built Network Sheet: catatan akurat kondisi akhir jaringan terpasang sebagai acuan cepat teknisi masa depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan alamat IP atau penggantian meteran wajib langsung diperbarui pada lembar as-built.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar satu halaman ditempel di bagian dalam pintu panel gardu listrik. Latihan: sebutkan 5 elemen wajib lembar as-built jaringan RS-485.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem audit ISO 50001 manajemen energi lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pertama sebelum integrasi sel produksi Bab 11. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Studi Kasus 2: Integrasi Sel Produksi Multi-Protokol</h2></summary>
<p><strong>Catatan:</strong> Studi Kasus</p>
  <details>
  <summary><h3>A. Topologi Sel: PROFINET Internal + OPC UA ke SCADA</h3></summary>
  <p><strong>Catatan:</strong> Desain</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang komunikasi satu sel produksi yang menggabungkan remote I/O, VFD, dan pelaporan SCADA.</p>
  <h4>Poin bahasan</h4><p>VLAN 10 (PROFINET IO 4 ms untuk I/O &amp; VFD); server OPC UA PLC pada port 4840; gateway terpisah ke historian.</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid Plant Network: memakai protokol real-time deterministik untuk kontrol sel dan protokol semantik OPC UA untuk integrasi vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan interface Ethernet X1 (I/O lapangan) dan X2 (SCADA/OPC UA) pada CPU PLC bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Port X1 melayani 6 perangkat PROFINET RT tanpa gangguan saat SCADA mengunduh data tren melalui port X2. Latihan: gambar diagram blok dual-port PLC untuk satu sel pengemasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redundansi server SCADA cluster penuh.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5, Bab 8, dan Bab 9 dalam satu desain utuh. Sumber: IEC 61158; IEC 62541-1:2025.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Perangkat, GSDML, dan Pemetaan Tag</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan Device Name, alamat IP, dan pemetaan UDT status/perintah ke SCADA.</p>
  <h4>Poin bahasan</h4><p>Penamaan berbasis kode panel (`sel01-rio01`, `sel01-vfd01`); impor GSDML versi tepat; mapping UDT ke node OPC UA.</p>
  <h4>Definisi &amp; notasi</h4><p>Consistent Naming Chain: satu kode peralatan yang konsisten dari label fisik panel, Device Name PROFINET, hingga Node OPC UA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan huruf kecil dan tanda hubung untuk `NameOfStation` sesuai batasan standar DNS/PROFINET.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat alarm muncul pada `sel01-vfd02`, teknisi langsung tahu lokasi panel dan unit VFD mana yang harus diperiksa. Latihan: buat konvensi nama untuk 5 perangkat sel produksi.</p>
  <h4>Batas Cakupan</h4><p>Hindari karakter khusus dan spasi pada Device Name.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin penamaan Buku 18 dan Bab 5B. Sumber: IEC 61158; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Keamanan Dasar dan Hak Akses OPC UA</h3></summary>
  <p><strong>Catatan:</strong> Keamanan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan autentikasi dan enkripsi dasar antara PLC dan SCADA sesuai batas cakupan pengantar.</p>
  <h4>Poin bahasan</h4><p>Mode `SignAndEncrypt` (Basic256Sha256); pertukaran sertifikat X.509; akun Read-Only untuk historian vs Operator untuk HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Least Privilege Access: historian hanya diberi izin baca (Read) agar tidak bisa mengubah setpoint mesin secara tidak sengaja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tanggal/jam (NTP) pada PLC dan SCADA karena sertifikat X.509 peka terhadap masa berlaku waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sertifikat SCADA yang masa berlakunya habis atau jam PLC yang mundur ke tahun 1970 menyebabkan jabat tangan TLS gagal. Latihan: sebutkan 2 penyebab paling umum kegagalan sertifikat OPC UA.</p>
  <h4>Batas Cakupan</h4><p>Strategi pertahanan mendalam IEC 62443 dibahas tuntas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8D ke komisioning nyata. Sumber: IEC 62541-2; Atorcom OPC UA Guide.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Tambahan: Perangkat Lama via Gateway</h3></summary>
  <p><strong>Catatan:</strong> Integrasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyambungkan satu unit timbangan serial RS-485 lama ke sel produksi PROFINET tanpa mengganti mesin.</p>
  <h4>Poin bahasan</h4><p>Gateway Modbus RTU ke PROFINET IO; verifikasi mapping byte berat dan flag stabilitas; timeout monitoring.</p>
  <h4>Definisi &amp; notasi</h4><p>Brownfield Modernization: mempertahankan mesin lama yang masih akurat secara mekanik dengan jembatan gateway modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan bit `bGatewayOK` dan counter hidup (watchdog integer) agar PLC mendeteksi bila gateway membeku.</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan lama mengirim berat bersih setiap 200 ms ke PLC sehingga pencatatan kualitas batch berjalan otomatis. Latihan: rancang daftar 4 sinyal minimum dari gateway timbangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup retrofit keselamatan mekanik mesin lama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi Bab 6E dengan arsitektur hibrida. Sumber: IEC 61158; Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>E. Uji Beban dan Verifikasi Pemulihan Kabel Putus</h3></summary>
  <p><strong>Catatan:</strong> Pengujian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan jaringan saat satu kabel dicabut atau switch di-restart.</p>
  <h4>Poin bahasan</h4><p>Simulasi cabut kabel remote I/O; pengamatan waktu deteksi alarm dan safe-state; waktu pemulihan otomatis saat kabel dipasang kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Recovery Verification: memastikan seluruh koneksi PROFINET dan langganan OPC UA kembali normal otomatis tanpa perlu restart CPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: perangkat yang terputus memicu safe-state &amp;lt; watchdog time dan pulih otomatis &amp;lt; 10 s setelah kabel terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian cabut-pasang kabel pada port X2 membuktikan SCADA otomatis melanjutkan subscription sementara kontrol PROFINET di X1 sama sekali tidak terganggu. Latihan: tulis checklist 5 skenario uji kegagalan jaringan.</p>
  <h4>Batas Cakupan</h4><p>Bukan uji penetrasi keamanan siber.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemeliharaan dan troubleshooting Bab 12-15. Sumber: IEC 61158; IEC 62541-1:2025.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Pengujian dan Pemantauan Kesehatan Jaringan</h2></summary>
<p><strong>Catatan:</strong> Pemantauan</p>
  <details>
  <summary><h3>A. Parameter Kualitas Komunikasi yang Wajib Dipantau</h3></summary>
  <p><strong>Catatan:</strong> Metrik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali metrik inti kesehatan jaringan serial dan Ethernet di lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Rasio timeout/retry; jumlah error CRC/FCS; packet drop rate; waktu round-trip (RTT); utilisasi bandwidth port switch.</p>
  <h4>Definisi &amp; notasi</h4><p>Link Health Baseline: catatan nilai normal metrik jaringan saat kondisi produksi lancar sebagai pembanding ketika masalah muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio error CRC/FCS sehat sebaiknya jauh di bawah 0,01%; lonjakan tiba-tiba menandakan masalah fisik atau EMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Memantau kenaikan bertahap `iCrcErrors` selama seminggu membantu teknisi menemukan konektor RS-485 longgar sebelum mesin benar-benar berhenti. Latihan: daftarkan 4 metrik wajib untuk dipantau di HMI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas platform SIEM/SOC enterprise (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik per protokol Bab 3-8. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Heartbeat, Watchdog, dan Deteksi Koneksi Mati Antar PLC</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat mekanisme deteksi putus komunikasi aktif antara dua PLC yang saling bertukar sinyal interlock.</p>
  <h4>Poin bahasan</h4><p>Toggle bit 1 Hz atau incrementing counter (`0..65535`); timer timeout 3-5 detik; aksi aman jika counter berhenti berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Communication Watchdog: sinyal hidup yang terus berubah; jika nilainya diam melampaui batas waktu, penerima menyatakan pengirim offline.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika `iHeartbeatIn == iHeartbeatPrev` selama `T#3S` maka `bPeerAlive := FALSE`.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua PLC lini konveyor saling bertukar heartbeat agar konveyor masuk langsung berhenti jika PLC pengemas mati mendadak. Latihan: tulis 5 baris logika ST pendeteksi heartbeat macet.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti sinyal darurat hardwired E-Stop.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik watchdog Buku 18 Bab 16B pada lintas mesin. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Alat Bantu Uji Ringan (Ping, Telnet/Port Check, Modbus Poll)</h3></summary>
  <p><strong>Catatan:</strong> Alat Bantu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat diagnostik sederhana di laptop teknisi untuk mengisolasi masalah konektivitas.</p>
  <h4>Poin bahasan</h4><p>Ping (cek jangkauan IP/VLAN); uji port TCP (502, 4840, 44818); klien Modbus/OPC UA uji; pemindai jaringan lokal aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Layer-by-Layer Testing: menguji konektivitas dari bawah ke atas (Lampu LED Link -&gt; IP/Ping -&gt; Port TCP -&gt; Pesan Aplikasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menjalankan pemindai port agresif pada jaringan I/O real-time saat produksi berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ping ke `192.168.10.50` berhasil namun uji port TCP 502 gagal -&gt; mengarah ke firewall lokal atau layanan Modbus TCP yang belum aktif. Latihan: urutkan 4 langkah uji saat SCADA gagal membaca PLC.</p>
  <h4>Batas Cakupan</h4><p>Alat analisis paket mendalam diulas ringkas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mempercepat troubleshooting lapangan sebelum membuka Wireshark. Sumber: Cedalo Modbus TCP Guide.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi IP Plan dan Topologi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memelihara catatan sentral seluruh alamat IP, VLAN, port switch, dan nama perangkat di pabrik.</p>
  <h4>Poin bahasan</h4><p>Spreadsheet IP Plan (IP, Subnet, VLAN, MAC, Device Name, Lokasi Panel, Fungsi); label fisik pada kedua ujung kabel Ethernet.</p>
  <h4>Definisi &amp; notasi</h4><p>Single Source of Truth (IP Plan): dokumen rujukan tunggal yang mencegah bentrok alamat IP saat perangkat baru ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: selalu periksa IP Plan sebelum menyambungkan perangkat baru ke switch pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Label `P01-SW1:P4 -&gt; P01-VFD2` di kedua ujung kabel menghemat waktu pencarian berjam-jam saat gangguan. Latihan: buat kerangka kolom tabel IP Plan 8 kolom.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak IPAM korporat otomatis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tata kelola rapi sejajar standar dokumentasi Buku 18. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Pemeliharaan Preventif Jaringan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rutinitas pemeriksaan sederhana untuk mencegah kegagalan jaringan tak terduga.</p>
  <h4>Poin bahasan</h4><p>Cek LED error switch/modul; inspeksi konektor RJ45/M12 dari debu/getaran; verifikasi backup konfigurasi switch; tinjau masa berlaku sertifikat OPC UA.</p>
  <h4>Definisi &amp; notasi</h4><p>Preventive Network Audit: pemeriksaan ringan triwulanan/tahunan guna menangkap degradasi kabel dan masa kedaluwarsa sertifikat lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pengingat 60 hari sebelum tanggal kedaluwarsa sertifikat OPC UA atau TLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Backup konfigurasi switch managed disimpan bersama arsip proyek PLC di repositori Git/NAS 3-2-1. Latihan: susun daftar periksa pemeliharaan jaringan 6 butir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keamanan siber penetration test.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prosedur backup Buku 18 Bab 12C ke infrastruktur jaringan. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Integrasi Alat Lapangan Pintar</h2></summary>
<p><strong>Catatan:</strong> Integrasi Perangkat</p>
  <details>
  <summary><h3>A. Integrasi VFD melalui Fieldbus vs Kabel Analog/Diskret</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keuntungan mengendalikan VFD lewat PROFINET/Modbus TCP vs sinyal keras 4-20 mA.</p>
  <h4>Poin bahasan</h4><p>Data tambahan via fieldbus (arus, torsi, kode error, suhu heatsink); pengurangan kabel panel; catatan hardwired E-Stop/STO.</p>
  <h4>Definisi &amp; notasi</h4><p>STO (Safe Torque Off): input keselamatan keras pada VFD yang tetap wajib dipasang terpisah dari kabel jaringan komunikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelebihan fieldbus: 1 kabel membawa perintah start, referensi kecepatan, dan puluhan parameter diagnostik sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat VFD trip akibat overload, PLC langsung menampilkan teks kode error asli di HMI alih-alih sekadar bit alarm umum. Latihan: sebutkan 3 parameter diagnostik VFD yang sulit didapat lewat kabel analog biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem pengereman regeneratif VFD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kendali analog Buku 19 dengan integrasi digital modern. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi IO-Link pada Lapisan Sensorbus</h3></summary>
  <p><strong>Catatan:</strong> Konsep</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran IO-Link sebagai penghubung pintar antara sensor/aktuator terakhir dan master Ethernet.</p>
  <h4>Poin bahasan</h4><p>Komunikasi titik-ke-titik 3-kawat standar; file IODD; pertukaran parameter otomatis saat sensor rusak diganti; integrasi ke PROFINET/EtherNet-IP.</p>
  <h4>Definisi &amp; notasi</h4><p>IO-Link: standar komunikasi digital jarak pendek (IEC 61131-9) yang mengubah sensor biner sederhana menjadi perangkat cerdas berdiagnostik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu master IO-Link 8-port terhubung ke PLC lewat 1 kabel Ethernet (PROFINET/EtherNet-IP/Modbus TCP).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sensor jarak diganti baru oleh teknisi malam, master IO-Link otomatis mengunduh ulang nilai ambang deteksi ke sensor tersebut. Latihan: jelaskan perbedaan IO-Link vs RS-485 multipoint.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ASIC transceiver sensor.</p>
  <h4>Keterkaitan</h4><p>Mengisi lapisan terbawah piramida otomasi dari Bab 1A. Sumber: IEC 61131-9; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Data Meteran Energi dan Sensor Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Praktik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan skala, tipe data, dan jeda polling seragam untuk perangkat utilitas pabrik.</p>
  <h4>Poin bahasan</h4><p>Meteran listrik 3-fasa, sensor kualitas udara, flow meter pintar; penanganan overflow akumulator energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Utility Telemetry: pengumpulan berkala besaran energi/air/udara tekan tanpa mengganggu waktu siklus kontrol mesin utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Polling data utilitas pada interval 2-10 detik sudah sangat memadai untuk tren efisiensi energi pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Integrasi 12 meteran daya melalui Modbus TCP memberikan rincian konsumsi kWh per lini produksi di dashboard SCADA. Latihan: buat daftar 6 parameter standar meteran energi untuk dilaporkan ke MES.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen beban daya otomatis utilitas.</p>
  <h4>Keterkaitan</h4><p>Memperluas studi kasus Bab 10 ke berbagai sensor utilitas. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Keserasian Versi File Deskripsi (GSDML/EDS/ESI/IODD)</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari error kompilasi proyek ketika perangkat keras datang dengan revisi firmware baru.</p>
  <h4>Poin bahasan</h4><p>Pengarsipan file deskripsi bersama proyek di Git; pencocokan versi firmware fisik vs katalog IDE; aturan pembaruan.</p>
  <h4>Definisi &amp; notasi</h4><p>Device Description Archive: menyimpan salinan GSDML, EDS, ESI, atau IODD tepat di dalam folder repositori proyek mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memesan suku cadang pengganti, pastikan nomor katalog dan revisi firmware kompatibel dengan file deskripsi yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengarsipkan file GSDML V2.35 bersama proyek PLC mencegah gagal buka proyek 5 tahun kemudian saat laptop baru digunakan. Latihan: daftarkan jenis file deskripsi untuk PROFINET, EtherNet/IP, EtherCAT, dan IO-Link.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen konfigurasi perangkat lunak IT skala korporat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan tata kelola pustaka Buku 18 Bab 12-13 dengan perangkat jaringan. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pemasangan Alat Lapangan Pintar Baru</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan verifikasi ringkas sebelum menyalakan komunikasi alat baru di lini produksi.</p>
  <h4>Poin bahasan</h4><p>Cek catu daya; atur node address/IP/Device Name unik; verifikasi baud/parity atau GSDML; uji baca nilai nyata; simpan backup.</p>
  <h4>Definisi &amp; notasi</h4><p>Device Onboarding Checklist: daftar periksa standar yang memangkas waktu komisioning perangkat jaringan baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan 100% nilai pembacaan di HMI cocok dengan layar lokal perangkat (termasuk tanda negatif dan satuan).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengikuti checklist 7 butir mencegah error klasik seperti duplikat IP dan tertukarnya byte-swap float. Latihan: sesuaikan checklist untuk penambahan 1 VFD baru di panel Anda.</p>
  <h4>Batas Cakupan</h4><p>Bukan prosedur lock-out tag-out keselamatan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian integrasi perangkat sebelum bahasan praktik migrasi Bab 14. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Praktik Baik Desain, Dokumentasi, dan Migrasi Jaringan</h2></summary>
<p><strong>Catatan:</strong> Arsitektur</p>
  <details>
  <summary><h3>A. Merancang Anggaran Bandwidth dan Beban Koneksi</h3></summary>
  <p><strong>Catatan:</strong> Perencanaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara sederhana jumlah perangkat dan kecepatan update agar CPU PLC tidak kewalahan.</p>
  <h4>Poin bahasan</h4><p>Batas maksimum koneksi TCP/OPC UA CPU; total beban polling Modbus TCP; pemisahan laju update cepat vs lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Connection Budget: batas atas jumlah sesi komunikasi bersamaan (HMI, SCADA, OPC UA, Modbus TCP) yang mampu ditangani oleh satu CPU PLC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisakan minimal 25-30% cadangan kapasitas koneksi untuk laptop engineering dan pengembangan masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari batas 16 koneksi TCP, jika terpakai 12 koneksi maka sisa cadangan = 16 - 12 = 4 koneksi (25% cadangan), sedangkan 20 klien melampaui kapasitas sehingga wajib gateway agregator. Latihan: hitung sisa cadangan koneksi pada proyek 10 klien dari batas 16 (kunci: 6 koneksi atau 37,5%).</p>
  <h4>Batas Cakupan</h4><p>Angka batas koneksi spesifik wajib dicek pada datasheet CPU target.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan beban CPU Buku 18-19 ke ranah jaringan. Sumber: IEC 61158; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Redundansi Ring Sederhana (MRP / RSTP)</h3></summary>
  <p><strong>Catatan:</strong> Keandalan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja topologi cincin untuk mencegah mesin mati saat satu kabel Ethernet putus.</p>
  <h4>Poin bahasan</h4><p>Konsep Media Redundancy Protocol (MRP) pada PROFINET dan RSTP pada switch umum; peran Ring Manager; waktu pemulihan singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ring Redundancy: penyusunan switch dalam lintasan tertutup yang memblokir satu jalur secara logis dan langsung membukanya jika kabel lain terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan mutlak: jangan pernah menutup loop fisik Ethernet tanpa mengaktifkan protokol anti-loop (MRP/RSTP), jika tidak jaringan akan langsung lumpuh akibat broadcast storm.</p>
  <h4>Contoh &amp; latihan</h4><p>Ring MRP industri memulihkan jalur komunikasi dalam kurang dari 200 ms saat satu kabel antar panel tidak sengaja tertarik forklift. Latihan: sebutkan risiko fatal jika dua port unmanaged switch dihubungkan melingkar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur redundansi HSR/PRP gardu listrik tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan topologi Ethernet Bab 5 dan Bab 9. Sumber: IEC 61158; Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Tag Lintas Protokol yang Bersih (Abstraction Layer)</h3></summary>
  <p><strong>Catatan:</strong> Implementasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan struktur data protokol mentah dari logika kontrol inti menggunakan lapisan pemetaan.</p>
  <h4>Poin bahasan</h4><p>POU khusus `PRG_CommMapping` untuk Modbus/PROFINET/OPC UA; menerjemahkan array register/word ke UDT bermakna.</p>
  <h4>Definisi &amp; notasi</h4><p>Communication Abstraction: isolasi logika kontrol sehingga pergantian VFD merek A ke merek B cukup mengubah satu blok mapping.</p>
  <h4>Rumus &amp; prosedur</h4><p>Logika kontrol mesin hanya membaca/menulis `UDT_DriveCmd/Sts`, tidak pernah menyentuh register `%IW`/buffer Modbus langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pabrik mengganti VFD Modbus RTU lama dengan VFD PROFINET baru, hanya `PRG_CommMapping` yang diperbarui sementara logika konveyor tetap utuh. Latihan: rancang struktur input/output blok adapter VFD.</p>
  <h4>Batas Cakupan</h4><p>Menerapkan pola I/O abstraction yang telah diperkenalkan di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjaga keberlanjutan kode PLC jangka panjang. Sumber: John &amp; Tiegelkamp (2010), ed. ke-2, Bab 3; PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Migrasi Bertahap dari Serial Lama ke Ethernet</h3></summary>
  <p><strong>Catatan:</strong> Transformasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana migrasi aman tanpa menghentikan produksi seluruh pabrik sekaligus.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: pasang gateway jembatan; Tahap 2: verifikasi data paralel; Tahap 3: ganti perangkat kritis bertahap saat jadwal shutdown.</p>
  <h4>Definisi &amp; notasi</h4><p>Phased Network Migration: mengganti infrastruktur komunikasi lama per segmen kecil agar risiko downtime tetap minimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sediakan rencana rollback cepat (simpan kabel lama terlabel) selama jendela migrasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan gateway RS-485 ke TCP terlebih dahulu memungkinkan tim langsung mengumpulkan data energi sembari merencanakan penggantian meteran Ethernet bertahap. Latihan: susun jadwal migrasi 3 tahap untuk 1 lini tua.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengadaan perangkat atau analisis biaya finansial proyek.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip refaktor bertahap Buku 18 Bab 17B ke jaringan. Sumber: Modbus Specification V1.1b3; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Standar Dokumentasi Topologi dan Peta Koneksi</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu paket dokumen jaringan yang mudah dibaca oleh insinyur baru maupun teknisi shift.</p>
  <h4>Poin bahasan</h4><p>Diagram topologi logis &amp; fisik; IP Plan; daftar VLAN; tabel port TCP/UDP yang digunakan; salinan file deskripsi dan register map.</p>
  <h4>Definisi &amp; notasi</h4><p>Network Documentation Pack: bundel dokumen referensi tunggal yang selalu disinkronkan dengan repositori kontrol versi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan simbol dan warna konsisten untuk membedakan kabel serial RS-485, Ethernet I/O, dan Ethernet SCADA/IT.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket dokumentasi jaringan membantu teknisi baru memahami rute komunikasi 4 panel dalam waktu kurang dari 10 menit. Latihan: buat daftar isi 6 dokumen wajib paket jaringan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Bukan standar ISO/IEC dokumentasi TI enterprise penuh.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan dokumentasi siap audit sebelum troubleshooting Bab 15. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>F. Catatan Kesiapan Menuju Keamanan Jaringan (Transisi Buku 22)</h3></summary>
  <p><strong>Catatan:</strong> Keamanan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi langkah kebersihan keamanan paling dasar yang tidak melampaui batas cakupan Buku 20.</p>
  <h4>Poin bahasan</h4><p>Ubah password default perangkat; nonaktifkan port/layanan tak terpakai (HTTP/Telnet); catat daftar port terbuka (502, 4840, 44818, 2222).</p>
  <h4>Definisi &amp; notasi</h4><p>Basic Cyber Hygiene: praktik pengamanan minimum pada perangkat lapangan sebelum merancang arsitektur pertahanan siber penuh di Buku 22.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar inventaris aset: setiap perangkat yang terhubung ke Ethernet wajib tercatat nama, IP, MAC, dan pemiliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menonaktifkan server web HTTP bawaan pada VFD yang tidak dipakai menutup celah akses tak diinginkan dengan usaha minimal. Latihan: susun daftar port TCP/UDP standar dari 4 protokol Buku 20.</p>
  <h4>Batas Cakupan</h4><p>Keamanan siber mendalam IEC 62443 dan firewall industri dibahas penuh pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjaga transisi rapi antara Buku 20 dan Buku 22. Sumber: NIST SP 800-82 (ringkasan); IEC 62541-2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Troubleshooting Komunikasi Dasar</h2></summary>
<p><strong>Catatan:</strong> Pemeliharaan</p>
  <details>
  <summary><h3>A. Pendekatan Berlapis untuk Melacak Gangguan Komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Metodologi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan akar masalah komunikasi dengan cepat memakai urutan pemeriksaan lapisan fisik hingga aplikasi.</p>
  <h4>Poin bahasan</h4><p>Cek daya &amp; LED Link/Activity; cek kabel/konektor; cek alamat IP/Subnet/VLAN; cek Node Address/Device Name; cek port &amp; register/endianness.</p>
  <h4>Definisi &amp; notasi</h4><p>Bottom-Up Troubleshooting: menyelesaikan pemeriksaan lapisan fisik terlebih dahulu sebelum menghabiskan waktu mengutak-atik kode program.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebih dari separuh gangguan komunikasi lapangan berasal dari kabel longgar, polaritas terbalik, atau kesalahan konfigurasi alamat dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan cek sistematis menemukan kabel RJ45 berkarat di switch panel dalam 3 menit tanpa menyentuh program PLC. Latihan: susun diagram alur 5 langkah diagnosis saat status `NO RESPONSE` muncul.</p>
  <h4>Batas Cakupan</h4><p>Wajib mematuhi prosedur keselamatan kerja di dekat panel listrik.</p>
  <h4>Keterkaitan</h4><p>Merangkum pengalaman Bab 2-12 menjadi metode diagnosis praktis. Sumber: Petruzella (2023), ed. ke-6, Bab 13 &amp; 14.</p>
  </details>
  <details>
  <summary><h3>B. Mengatasi Error Timeout dan Tidak Ada Balasan</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab umum mengapa master/client tidak menerima jawaban dari perangkat tujuan.</p>
  <h4>Poin bahasan</h4><p>Serial (polaritas D+/D- terbalik, baud/parity beda, slave ID salah, bus mati); Ethernet (salah subnet/VLAN, firewall blokir port 502/4840, perangkat sibuk).</p>
  <h4>Definisi &amp; notasi</h4><p>Timeout Diagnosis: membedakan apakah pesan request tidak pernah sampai atau balasan dari server hilang/terlambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika indikator TX berkedip tetapi RX diam total pada RS-485, curigai polaritas D+/D-, baud rate tidak cocok, atau alamat slave salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar pasangan kabel A/B pada terminal RS-485 langsung menyalakan lampu RX dan menormalkan pembacaan power meter. Latihan: sebutkan 3 penyebab timeout pada Modbus TCP.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penelusuran serat optik menggunakan OTDR.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pengetahuan Bab 2 dan Bab 3A ke penyelesaian masalah nyata. Sumber: Modbus Specification V1.1b3; Cedalo Modbus TCP Guide.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Error CRC, Framing, dan Interferensi EMC</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kerusakan paket data di jalur serial RS-485 atau kabel Ethernet industri.</p>
  <h4>Poin bahasan</h4><p>Cek terminasi 120 Ohm (uji 60 Ohm bus mati); cek grounding shield satu sisi; pisahkan jalur kabel dari VFD/kontaktor; cek kualitas konektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Corrupted Frame: paket data sampai di penerima namun gagal validasi CRC-16 karena distorsi listrik atau pantulan sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika komunikasi berjalan mulus saat motor mati tetapi penuh error CRC saat VFD menyala, akar masalah hampir pasti EMC/grounding.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan jalur RS-485 menjauh 30 cm dari kabel keluaran inverter menghilangkan 100% error CRC saat motor berbeban penuh. Latihan: jelaskan arti pembacaan ohmmeter 120 Ohm vs 60 Ohm vs 40 Ohm pada bus RS-485.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis spektrum RF profesional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan instalasi Bab 2B dan pengujian Bab 10D. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi Bentrok Node Address, Duplikat IP, dan Salah Nama</h3></summary>
  <p><strong>Catatan:</strong> Troubleshooting</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan menyelesaikan konflik identitas perangkat di jaringan serial maupun Ethernet.</p>
  <h4>Poin bahasan</h4><p>Gejala duplikat Slave ID (balasan acak/CRC rusak); gejala duplikat IP (koneksi putus-nyambung); gejala salah `Device Name` PROFINET.</p>
  <h4>Definisi &amp; notasi</h4><p>Identity Conflict: kondisi dua perangkat aktif berbagi alamat sama sehingga keduanya saling menimpa balasan atau menolak paket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: cabut satu perangkat yang dicurigai; bila perangkat lain langsung stabil atau IP masih membalas Ping, berarti ada duplikat alamat.</p>
  <h4>Contoh &amp; latihan</h4><p>Laptop teknisi yang disetel statis sama dengan IP HMI menyebabkan layar operator putus-nyambung setiap beberapa detik. Latihan: buat langkah verifikasi bebas konflik sebelum memasang perangkat baru.</p>
  <h4>Batas Cakupan</h4><p>Gunakan selalu IP Plan Bab 12D sebagai acuan utama.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan masalah paling sering saat perluasan lini produksi. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Analisis Paket Sederhana (Capture &amp; Filter)</h3></summary>
  <p><strong>Catatan:</strong> Alat Bantu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali cara membaca bukti pertukaran pesan menggunakan filter protokol sederhana (Wireshark).</p>
  <h4>Poin bahasan</h4><p>Filter `modbus` (port 502), `opcua` (port 4840), `enip` (port 44818); membaca arah paket request/response, exception code, dan RST/retransmission.</p>
  <h4>Definisi &amp; notasi</h4><p>Packet Capture Analysis: merekam jejak lalu lintas jaringan melalui port mirror switch untuk membuktikan secara objektif siapa yang mengirim error.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup fokus pada 3 hal: apakah SYN/ACK terbentuk, apakah Request terkirim benar, dan apa isi balasan (data atau exception).</p>
  <h4>Contoh &amp; latihan</h4><p>Tangkapan Wireshark membuktikan PLC mengirim FC03 ke alamat yang benar namun server langsung membalas `Exception 0x02`, mengakhiri perdebatan antar vendor. Latihan: tulis filter Wireshark untuk memeriksa Modbus TCP ke IP `192.168.10.50`.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas forensik paket keamanan siber mendalam (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian troubleshooting lapangan dengan bukti teknis terukur. Sumber: Cedalo Modbus TCP Guide; Modbus Specification V1.1b3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Pola Kesalahan Umum dan Antipattern Jaringan</h2></summary>
<p><strong>Catatan:</strong> Audit Kualitas</p>
  <details>
  <summary><h3>A. Audit Kegagalan Jaringan Datar pada Real-Time Loop</h3></summary>
  <p><strong>Catatan:</strong> Antipattern</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya jaringan datar (flat network) tanpa segmentasi VLAN maupun pemisahan OT/IT.</p>
  <h4>Poin bahasan</h4><p>Risiko broadcast storm; kesulitan melacak sumber error; dampak luas satu perangkat bermasalah; risiko keamanan dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Flat Network Risk: kondisi di mana kamera, printer kantor, PLC, dan remote I/O berada pada satu subnet besar yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan minimal menjadi zona I/O Kontrol, zona SCADA/HMI, dan zona IT kantor.</p>
  <h4>Contoh &amp; latihan</h4><p>Studi audit: saat lalu lintas cetak/kamera melonjak 80 Mbps di jaringan datar tanpa VLAN, jitter paket PROFINET RT 4 ms melonjak hingga 14 ms dan memicu watchdog trip 3 kali/jam. Latihan: analisis mengapa kamera inspeksi wajib dipisah dari kontrol real-time.</p>
  <h4>Batas Cakupan</h4><p>Solusi firewall detail berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali manfaat segmentasi Bab 9B. Sumber: NIST SP 800-82 (ringkasan); Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Konflik Multi-Penulis dan Beban Antrean Write Flooding</h3></summary>
  <p><strong>Catatan:</strong> Antipattern</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pemborosan bandwidth dan kerusakan memori perangkat lapangan akibat spam tulis.</p>
  <h4>Poin bahasan</h4><p>Menulis setpoint tiap scan CPU; banjir trafik jaringan; potensi keausan EEPROM; konflik dengan perubahan lokal HMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Write Flooding: mengirim perintah tulis FC06/FC16 berulang kali padahal nilai setpoint tidak pernah berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu terapkan pola `write-on-change` atau pemicu tombol perintah dari operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit kasus: PLC dan HMI lokal menulis register setpoint VFD yang sama tanpa prioritas sehingga terjadi race condition dan antrean serial melonjak dari 12% menjadi 95% utilisasi bus. Latihan: rancang aturan pemilik tulis tunggal (single writer) antara PLC dan HMI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol khusus yang memang menuntut refresh periodik.</p>
  <h4>Keterkaitan</h4><p>Mempertegas praktik aman dari Bab 4D. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Silent Freeze pada Interlock dan Totalisator Produksi</h3></summary>
  <p><strong>Catatan:</strong> Antipattern</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahaya logika kontrol yang terus memproses angka terakhir meski komunikasi sudah mati.</p>
  <h4>Poin bahasan</h4><p>Alarm palsu/terlambat; pompa tetap berputar dengan angka level basi; operator salah mengambil keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Silent Freeze: kegagalan tersembunyi ketika angka HMI tampak normal padahal tidak pernah diperbarui sejak sejam lalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib sertakan `bCommOK` dan timestamp atau heartbeat di setiap blok komunikasi lintas perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit dampak: kegagalan diam (silent freeze) pada flow meter jaringan menahan angka 12,0 L/s selama 15 menit saat pipa kosong sehingga totalisator batch salah mencatat kelebihan 10.800 L produk. Latihan: jelaskan mengapa bit kualitas wajib memutus totalisator saat komunikasi beku.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti perangkat proteksi keselamatan keras.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keandalan integrasi dari Bab 4E dan Bab 12B. Sumber: NAMUR NE 43; Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Cepat Gejala Salah Peta Register di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Antipattern</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah bug pembacaan register yang selalu meleset satu alamat atau menghasilkan nilai float tak masuk akal.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan cepat 0-based PDU vs 1-based register; urutan word ABCD vs CDAB; uji titik referensi wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Offset Confusion: kebingungan antara nomor tabel manusia (`40001`) dan offset paket aktual (`0`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu catat kedua kolom (Nomor Manual Vendor dan Offset Driver PLC) pada tabel Register Map.</p>
  <h4>Contoh &amp; latihan</h4><p>Panduan gejala-ke-penyebab: nilai terbaca selalu 0 atau Exception 0x02 mengarah ke off-by-one alamat; nilai float melonjak 1e+32 mengarah ke mismatch urutan word (CDAB vs ABCD); bit status VFD bergeser 1 posisi mengarah ke beda endianness byte. Latihan: hubungkan 3 gejala angka aneh ke dugaan penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Periksa selalu manual produk terkait.</p>
  <h4>Keterkaitan</h4><p>Mengulas kembali pelajaran kunci Bab 3B dan 3D. Sumber: Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Audit Diff Konfigurasi Switch dan PLC terhadap Arsip Git</h3></summary>
  <p><strong>Catatan:</strong> Antipattern</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kondisi di mana IP, Slave ID, atau port switch aktual berbeda dari gambar desain.</p>
  <h4>Poin bahasan</h4><p>Bahaya saat penggantian darurat shift malam; keharusan memperbarui IP Plan dan lembar as-built segera setelah perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Network Drift: selisih antara topologi/alamat yang berjalan di lantai produksi dan dokumen yang tersimpan di arsip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan verifikasi silang dokumen jaringan minimal setiap kali ada penambahan mesin baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit berkala: setiap kuartal tim mengekspor konfigurasi switch managed dan daftar tag PLC lalu menjalankan perbandingan diff terhadap arsip Git sehingga 2 perubahan port sementara langsung terdeteksi. Latihan: jadwalkan langkah rekonsiliasi diff konfigurasi triwulanan.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem manajemen aset IT otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi kesalahan umum sebelum rangkuman Bab 17-18. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Referensi Cepat Perbandingan Protokol dan Port</h2></summary>
<p><strong>Catatan:</strong> Referensi</p>
  <details>
  <summary><h3>A. Tabel Ringkas Port TCP/UDP Standar Industri</h3></summary>
  <p><strong>Catatan:</strong> Referensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar contekan cepat nomor port jaringan untuk konfigurasi firewall dasar dan troubleshooting.</p>
  <h4>Poin bahasan</h4><p>Modbus TCP (TCP 502; TLS 802); OPC UA (TCP 4840); EtherNet/IP Explicit (TCP 44818) &amp; Implicit I/O (UDP 2222); PROFINET (Layer-2 RT/IRT + UDP 34964).</p>
  <h4>Definisi &amp; notasi</h4><p>Well-Known OT Ports: nomor port baku yang digunakan oleh layanan protokol otomasi untuk bertukar data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar port ini saat menguji konektivitas lapisan transport atau menyusun aturan izin lintas VLAN.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat firewall antar VLAN memblokir akses SCADA ke PLC, teknisi langsung mengecek izin TCP 4840 (OPC UA) atau TCP 502 (Modbus TCP). Latihan: hafalkan 4 port utama protokol Buku 20.</p>
  <h4>Batas Cakupan</h4><p>Daftar keamanan aturan firewall lengkap berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Merangkum informasi port dari Bab 3, 5, 6, dan 8. Sumber: Modbus Specification V1.1b3; IEC 62541-1:2025; IEC 61158.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Memilih Protokol untuk Proyek Baru</h3></summary>
  <p><strong>Catatan:</strong> Keputusan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon keputusan sederhana berdasarkan jenis perangkat, kecepatan, dan ekosistem.</p>
  <h4>Poin bahasan</h4><p>Integrasi meteran/perangkat sederhana -&gt; Modbus RTU/TCP; sel kontrol Siemens -&gt; PROFINET; sel kontrol Rockwell -&gt; EtherNet/IP; motion cepat -&gt; EtherCAT; PLC-ke-SCADA/MES -&gt; OPC UA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pragmatic Selection: memilih protokol yang didukung secara native oleh perangkat yang dibeli agar menghindari tumpukan gateway tidak perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan 3 hal: (1) Apa ekosistem PLC utama? (2) Berapa waktu siklus minimum? (3) Siapa konsumen data di atasnya (SCADA/MES)?</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik makanan dengan lini multi-merek memilih PROFINET di sel lokal dan OPC UA sebagai bahasa tunggal ke sistem MES pusat. Latihan: pilih arsitektur protokol untuk 2 kasus pabrik fiktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup negosiasi lisensi komersial vendor.</p>
  <h4>Keterkaitan</h4><p>Membantu pengambilan keputusan arsitektur dari Bab 1-11. Sumber: IEC 61158; IEC 62541-1:2025.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Perbandingan Overhead &amp; Peran File Deskripsi Lintas Protokol</h3></summary>
  <p><strong>Catatan:</strong> Referensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan peran dan format file deskripsi perangkat antar ekosistem protokol.</p>
  <h4>Poin bahasan</h4><p>Modbus (Register Map PDF/CSV); PROFINET (GSDML XML); EtherNet/IP (EDS); EtherCAT (ESI XML); IO-Link (IODD).</p>
  <h4>Definisi &amp; notasi</h4><p>Device Profile File: dokumen elektronik terstandar yang memberitahu IDE PLC cara berkomunikasi dengan suatu perangkat lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan semua file deskripsi proyek dalam satu folder terversi `docs/device_profiles/`.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tim menerima valve manifold baru, insinyur segera meminta file GSDML/EDS resmi sebelum jadwal pemasangan tiba. Latihan: pasangkan 5 protokol dengan nama file deskripsinya.</p>
  <h4>Batas Cakupan</h4><p>Format internal XML spesifik dikelola otomatis oleh IDE.</p>
  <h4>Keterkaitan</h4><p>Merangkum disiplin arsip dari Bab 4-6 dan 13D. Sumber: IEC 61158; IEC 61131-9.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Perbandingan Overhead Frame dan Batas Kapasitas Protokol</h3></summary>
  <p><strong>Catatan:</strong> Referensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat batasan angka praktis pada transmisi pesan Modbus dan serial RS-485.</p>
  <h4>Poin bahasan</h4><p>Modbus PDU maks 253 byte; RTU ADU maks 256 byte; TCP ADU maks 260 byte; FC03 maks 125 register; FC16 maks 123 register; RS-485 maks 1200 m (baud rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Protocol Ceiling: batas teknis keras dalam spesifikasi standar yang tidak boleh dilampaui saat merancang blok baca/tulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bagi permintaan baca besar menjadi beberapa blok &amp;lt;= 120 register agar aman di seluruh implementasi server.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: frame balasan FC03 Modbus RTU untuk 5 register = 1 (Addr) + 1 (FC) + 1 (ByteCount) + 2x5 (data) + 2 (CRC) = 15 byte; sedangkan membaca 140 register wajib dipecah menjadi dua panggilan FC03 (70 + 70 register). Latihan: hitung total byte balasan FC03 RTU untuk 10 register holding (kunci: 25 byte).</p>
  <h4>Batas Cakupan</h4><p>Batas aktual perangkat murah terkadang lebih kecil dari batas maksimum standar.</p>
  <h4>Keterkaitan</h4><p>Merangkum spesifikasi resmi Bab 2-3. Sumber: Modbus Application Protocol Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Cepat Desain Jaringan Sebelum Pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh keputusan komunikasi sudah matang sebelum membeli switch, kabel, dan gateway.</p>
  <h4>Poin bahasan</h4><p>Verifikasi jumlah port switch + cadangan 25%; kesesuaian catu daya 24 VDC; rating industri/EMC; kompatibilitas protokol semua alat; kebutuhan IP Plan.</p>
  <h4>Definisi &amp; notasi</h4><p>Procurement Readiness Check: verifikasi teknis sederhana yang mencegah kekurangan port switch atau salah pesan gateway saat perakitan panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target cadangan port switch minimal 20-25% per panel untuk kemudahan ekspansi dan port diagnostik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan 2 port cadangan pada tiap switch panel memudahkan teknisi menyambungkan laptop saat komisioning tanpa mencabut perangkat produksi. Latihan: audit daftar belanja jaringan 1 panel sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi harga atau pengadaan komersial.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju penutup Buku 20 di Bab 18. Sumber: Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Penutup, Checklist Komisioning, dan Transisi ke Buku 21</h2></summary>
<p><strong>Catatan:</strong> Penutup</p>
  <details>
  <summary><h3>A. Sintesis Ekosistem Bahasa Antar Mesin</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan pemahaman serial RS-485, Modbus, Ethernet real-time, HART gateway, dan OPC UA dalam satu gambaran utuh.</p>
  <h4>Poin bahasan</h4><p>Peran komplementer tiap lapisan (sensorbus, fieldbus, integrasi vertikal semantik); disiplin pemisahan jaringan dan pemantauan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cohesive OT Networking: arsitektur komunikasi yang sederhana, deterministik, terdokumentasi, dan siap dihubungkan ke sistem bisnis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kematangan Jaringan = Pemilihan Protokol Tepat + Topologi &amp; Segmentasi Bersih + Diagnostik Watchdog + Dokumentasi Mutakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh tim otomasi memahami mengapa pabrik memakai protokol berbeda di lapisan mesin vs lapisan SCADA/MES. Latihan: jelaskan peta komunikasi pabrik Anda dalam satu paragraf singkat.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa menambah standar baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 17 Buku 20. Sumber: IEC 61158; IEC 62541-1:2025; Modbus Specification V1.1b3.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Komisioning Komunikasi Jaringan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Tata Kelola</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa biner final sebelum jaringan dinyatakan siap mendukung produksi penuh.</p>
  <h4>Poin bahasan</h4><p>Cek fisik kabel &amp; label; cek terminasi RS-485 (~60 Ohm) atau ring MRP; cek IP Plan bebas konflik; cek heartbeat/stale data; uji cabut kabel; arsip konfigurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Network Acceptance Gate: daftar verifikasi wajib sebelum serah terima proyek otomasi dari kontraktor ke tim pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>100% butir kritis (penamaan/IP unik, terminasi, timeout/safe-state, backup switch/gateway) wajib LULUS.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist 12 butir ditandatangani pada hari SAT lini pengisian untuk memastikan seluruh koneksi bersih dan teruji. Latihan: adaptasikan checklist untuk satu proyek Modbus TCP di pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi keamanan siber pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan standar kualitas seluruh bab Buku 20. Sumber: Petruzella (2023), ed. ke-6, Bab 13 &amp; 14.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Ringkas Serah Terima ke Teknisi Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Operasional</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memudahkan teknisi lapangan mendiagnosis masalah jaringan umum dengan tenang dan terstruktur.</p>
  <h4>Poin bahasan</h4><p>Lokasi IP Plan dan register map di panel; arti LED status switch/modul; prosedur penggantian cepat perangkat rusak; kontak eskalasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Quick-Response Card: lembar ringkas tahan air di pintu panel untuk memangkas waktu henti produksi saat gangguan komunikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: Cek LED -&gt; Cek Daya -&gt; Cek Kabel/Port -&gt; Cek Nama/IP -&gt; Catat Error Code sebelum restart.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu panduan satu halaman memandu teknisi mengganti modul remote I/O tanpa menebak alamat IP atau kabel mana yang harus dipasang. Latihan: buat draf 5 langkah kartu respons cepat panel Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan administrasi jaringan IT lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjaga manfaat jangka panjang dokumentasi Bab 12D dan 14E. Sumber: PLCopen Coding Guidelines v1.0.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Latihan Laboratorium Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Pengembangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan ide eksperimen aman menggunakan simulator Modbus dan OPC UA gratis di PC.</p>
  <h4>Poin bahasan</h4><p>Latihan membaca float CDAB antar dua simulator Modbus TCP; latihan browsing node dan subscription di klien OPC UA; latihan membaca exception 02 dengan Wireshark.</p>
  <h4>Definisi &amp; notasi</h4><p>Hands-on Protocol Lab: membangun intuisi praktis struktur frame dan error code langsung dari layar komputer tanpa risiko merusak mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coba ubah satu alamat register di server simulasi untuk mengamati kemunculan `Exception 0x02` secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen 1 jam memakai simulator Modbus TCP + Wireshark membuat konsep MBAP header dan byte order jauh lebih mudah dipahami. Latihan: selesaikan 3 eksperimen simulasi dasar.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti pelatihan keselamatan kelistrikan panel nyata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan semangat uji awal dari Bab 4F dan Bab 15E. Sumber: Modbus Specification V1.1b3; Cedalo Modbus TCP Guide.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi Menuju Buku 21 (DCS) dan Buku 22 (Keamanan OT)</h3></summary>
  <p><strong>Catatan:</strong> Transisi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke buku berikutnya dalam rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Poin bahasan</h4><p>Kaitan ke Buku 21 (DCS dan arsitektur sistem kontrol terdistribusi skala besar) serta Buku 22 (Ethernet fisik mendalam dan keamanan jaringan pabrik IEC 62443).</p>
  <h4>Definisi &amp; notasi</h4><p>Curriculum Continuity: transisi mulus dari bahasa komunikasi dasar mesin menuju sistem kontrol pabrik besar dan pengamanannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai fondasi komunikasi dan segmentasi dasar di Buku 20 sebelum mendalami arsitektur pertahanan siber penuh di Buku 22.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang ingin mengelola ribuan loop proses kilang diarahkan ke Buku 21; yang ingin merancang firewall zona/conduit dan keamanan OT diarahkan ke Buku 22. Latihan: tentukan topik lanjutan prioritas Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci Buku 21 maupun Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 20 dan membuka jalan menuju Buku 21 dan Buku 22. Sumber: IEC 62541-1:2025; Petruzella (2023), ed. ke-6, Bab 14.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Atorcom. <em>What is OPC UA? The industrial communication standard explained</em>. https://atorcom.fi/en/artikkelit/what-is-opc-ua</li>
<li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier.</li>
<li>Cedalo. <em>Modbus TCP: How It Works in Industrial Networks</em>. https://www.cedalo.com/blog/modbus-tcp</li>
<li>IEC 61158 / IEC 61784. <em>Industrial communication networks - Fieldbus specifications</em>.</li>
<li>IEC 62541-1:2025 / EN IEC 62541-1:2026. <em>OPC Unified Architecture - Overview and Concepts</em>. https://standards.iteh.ai/catalog/standards/clc/91745b4d-ccb0-4bd9-8974-a375116c3675/en-iec-62541-1-2026</li>
<li>John, K.-H., &amp; Tiegelkamp, M. (2010). <em>IEC 61131-3: Programming Industrial Automation Systems</em> (ed. ke-2). Springer.</li>
<li>Modbus Organization (2012). <em>MODBUS Application Protocol Specification V1.1b3</em>. https://www.modbus.org/file/secure/modbusprotocolspecification.pdf</li>
<li>Omron. <em>Outline of OPC UA: The Industrial Interoperability Standard</em>. https://www.ia.omron.com/product/special/sysmac/nx1/opcua.html</li>
<li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC.</li>
<li>IEC 61131-9. <em>Programmable controllers - Part 9: Single-drop digital communication interface for small sensors and actuators (SDCI / IO-Link)</em>.</li>
<li>IEC 62541-2. <em>OPC Unified Architecture - Part 2: Security Model</em>.</li>
<li>IEC 62541-14. <em>OPC Unified Architecture - Part 14: PubSub</em>.</li>
<li>NAMUR NE 43. <em>Standardization of the Signal Level for the Failure Information of Digital Transmitters</em>.</li>
<li>NIST SP 800-82. <em>Guide to Operational Technology (OT) Security</em>. National Institute of Standards and Technology.</li>
<li>PLCopen. <em>PLCopen Logic / IEC 61131-3 &amp; Coding Guidelines v1.0</em>. https://www.plcopen.org/standards/logic/</li>
</ul>
