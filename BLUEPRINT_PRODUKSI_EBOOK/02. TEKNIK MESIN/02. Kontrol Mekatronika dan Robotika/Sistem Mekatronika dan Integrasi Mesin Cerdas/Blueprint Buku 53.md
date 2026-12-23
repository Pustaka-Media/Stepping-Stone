<h1>CAN, LIN, dan Bus Internal Mesin</h1>

<h2>Daftar Bab Buku 53</h2>

<p><strong>Batas Cakupan:</strong> Komunikasi internal mesin mencakup bus CAN klasik (ISO 11898-1:2015 dan ISO 11898-2:2016 — arsitektur, arbitrasi, message ID, bit timing, dan manajemen kesalahan), pengantar CAN FD, sub-bus LIN (ISO 17987-1:2016), topologi linear dan resistor terminasi 120 Ω, protokol pesan serta waktu nyata tingkat pengantar, pengantar CANopen (CiA 301 v4.2.0 — Object Dictionary, PDO, SDO, NMT, EMCY, dan berkas EDS), arsitektur gateway antar-bus (CAN ↔ LIN dan CAN ↔ Ethernet), serta diagnostik dan praktik pemasangan panel. Tidak membahas PROFINET/EtherNet-IP/Modbus (milik Buku 20 di rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas desain rangkaian elektronik transceiver CAN (milik bidang 04 KELISTRIKAN), dan tidak membahas sertifikasi bus otomotif tingkat OEM.</p>

<details>
<summary><h2>Bab 1: Arsitektur Bus Internal Mesin dan Peran Jaringan Serial</h2></summary>
<p><strong>Catatan:</strong> Memetakan alasan peralihan dari pengkabelan titik-ke-titik ke bus internal terdistribusi (CAN dan LIN) pada mesin modern.</p>

  <details>
  <summary><h3>A. Beban pengkabelan titik-ke-titik pada mesin multi-aktuator</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A menguraikan pertumbuhan kabel kuadratik terhadap jumlah modul pengontrol mesin (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menghitung penghematan jalur kabel ketika beralih dari sambungan paralel ke bus serial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan kabel kuadratik terhadap jumlah modul pengontrol mesin</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menyamakan bus internal mesin dengan bus SCADA level pabrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah simpul n, jumlah kabel paralel l_p, dan pasangan diferensial can_h/can_l.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi N simpul sensor-aktuator di dalam mesin. 2. Bandingkan jalur sinyal titik-ke-titik dengan satu backbone bus serial. 3. Hitung rasio pengurangan berat kabel dan titik sambungan. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin cetak memiliki 12 modul dengan 4 sinyal biner masing-masing (48 kabel paralel). Pada bus CAN cukup 2 kabel diferensial ditambah jalur daya/ground. Latihan: hitung selisih jumlah konduktor sinyal untuk 16 modul dengan 3 sinyal per modul. Jawab: 48 − 2 = 46 konduktor.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A terbatas pada analisis kebutuhan kabel internal mesin tanpa membahas jaringan pabrik PROFINET atau EtherNet/IP (Buku 20)..</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat dari buku 52 (embedded intelligence) menuju subbab 1b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1A adalah menyamakan bus internal mesin dengan bus SCADA level pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan peran CAN, LIN, dan CAN FD dalam satu mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B menguraikan hirarki kecepatan dan anggaran biaya antara CAN klasik, CAN FD, dan LIN (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 1B: memilah fungsi sub-jaringan berdasarkan laju data, biaya simpul, dan kekritisan waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hirarki kecepatan dan anggaran biaya antara can klasik, can fd, dan lin</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memaksa seluruh sensor lambat memakai CAN FD berbiaya tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju bit maksimum b_max (kbps atau mbps), ukuran muatan payload (byte), dan biaya per simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan sinyal mesin berdasarkan frekuensi pembaruan. 2. Tempatkan aktuator kritis pada CAN/CAN FD dan subsistem lambat pada LIN. 3. Verifikasi kecukupan margin bandwidth pada masing-masing segmen. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Servo sumbu (1 Mbps, kritis) masuk CAN FD; katup pengumpan (250–500 kbps) masuk CAN klasik; lampu indikator panel dan kipas (19,2 kbps) masuk LIN. Latihan: simpul mana yang cocok untuk sensor suhu ruang kabinet 1 Hz? Jawab: sub-bus LIN.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B berhenti pada klasifikasi arsitektur bus internal pada tingkat sistem..</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1a dan menjadi acuan bagi 1c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 1B: memaksa seluruh sensor lambat memakai CAN FD berbiaya tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan lapisan OSI yang dicakup oleh standar bus mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C menguraikan pembagian tanggung jawab OSI lapis 1, 2, dan 7 pada ekosistem CAN dan CANopen (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat memetakan ruang lingkup standar lapisan fisik, data link, dan lapisan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian tanggung jawab osi lapis 1, 2, dan 7 pada ekosistem can dan canopen</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mencampuradukkan kegagalan terminasi fisik dengan kesalahan protokol aplikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Physical layer (phy), data link layer (dll), dan application layer (al).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi lapisan OSI yang diatur ISO 11898-1 (DLL) dan ISO 11898-2 (HS-PMA). 2. Hubungkan profil objek ke CiA 301 di lapis aplikasi. 3. Pisahkan masalah kabel fisik dari bug struktur pesan. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tegangan diferensial 2 V berada di lapis 1 (ISO 11898-2), frame ID 11-bit di lapis 2 (ISO 11898-1), dan Object Dictionary di lapis 7 (CiA 301). Latihan: di lapisan mana terjadinya arbitrasi bitwise? Jawab: Data Link Layer (lapis 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 1C khusus membedah pemetaan konseptual lapisan OSI untuk diagnosis awal..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 1b ke 1d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 1C berupa mencampuradukkan kegagalan terminasi fisik dengan kesalahan protokol aplikasi.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan determinisme dan komunikasi siaran berbasis pesan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D menguraikan perbedaan pengalamatan berbasis isi pesan terhadap pengalamatan berbasis alamat simpul (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 1D adalah menjelaskan model produsen-konsumen berbasis pengenal pesan (message-oriented).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pengalamatan berbasis isi pesan terhadap pengalamatan berbasis alamat simpul</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menganggap CAN memakai alamat tujuan IP seperti Ethernet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Message id (identifier), siaran broadcast, dan filter penerimaan perangkat keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan arti fungsional setiap Message ID (misalnya kecepatan poros). 2. Konfigurasi mask dan filter pada simpul penerima. 3. Pastikan semua konsumen menerima pembaruan secara serentak tanpa duplikasi frame. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu frame ID 0x180 berisi kecepatan spindle dibaca sekaligus oleh HMI mini, modul rem, dan pencatat data. Latihan: berapa frame yang dibutuhkan agar 3 simpul memperoleh data kecepatan yang sama? Jawab: cukup 1 frame siaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 1D: model komunikasi siaran CAN pada tingkat arsitektur..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1c menuju 1e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 1D yaitu menganggap CAN memakai alamat tujuan IP seperti Ethernet.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan bus internal untuk lingkungan bising industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E menguraikan ketahanan interferensi elektromagnetik (EMC) saluran twisted-pair diferensial (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 1E: mengevaluasi kekebalan derau mode umum sinyal diferensial terhadap gangguan motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketahanan interferensi elektromagnetik (emc) saluran twisted-pair diferensial</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengira kabel lebih tebal otomatis menghilangkan derau mode umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan diferensial v_diff = v_canh − v_canl dan tegangan mode umum v_cm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sumber gangguan induktif (inverter VFD, kontaktor). 2. Terapkan kabel twisted-pair agar derau terinduksi merata pada kedua kawat. 3. Verifikasi selisih tegangan tetap terbaca bersih oleh penerima. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika derau +0,8 V mengimbas kedua kawat sekaligus (CAN_H: 3,5→4,3 V; CAN_L: 1,5→2,3 V), V_diff tetap 4,3 − 2,3 = 2,0 V. Latihan: berapa V_diff bila derau −1,2 V masuk sama besar pada kedua jalur? Jawab: tetap 2,0 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 1E tidak melampaui prinsip kekebalan derau pada tingkat sistem tanpa desain rangkaian transceiver (Bidang 04)..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 1 dan mengantar ke bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 1E berupa mengira kabel lebih tebal otomatis menghilangkan derau mode umum.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan istilah kunci dan glosarium arsitektur bus mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1F menguraikan glosarium operasional istilah inti CAN, CAN FD, dan LIN di bengkel perakitan (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menyamakan istilah teknis node, frame, arbitration, dan gateway lintas tim mekanik-elektrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Glosarium operasional istilah inti can, can fd, dan lin di bengkel perakitan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memakai istilah Ethernet seperti paket IP atau switch pada dokumentasi bus CAN</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah node, frame, payload, ack, baudrate, termination, dan bus-off.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan tiap istilah ke contoh komponen fisik pada mesin. 2. Gunakan satu penamaan konsisten pada diagram pengkabelan dan program PLC. 3. Perbarui daftar singkatan bila menambah sub-jaringan baru. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyebut kabel sinyal sebagai CAN_H/CAN_L alih-alih 'kabel data A/B' mempercepat teknisi lapangan saat membaca gambar panel. Latihan: apa arti istilah 'arbitration' pada bus CAN? Jawab: mekanisme penentuan pengirim pemenang secara non-destruktif berbasis prioritas ID.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 1F terbatas pada penyeragaman istilah pengantar bus internal mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 1 dan mengantar ke bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 1F adalah memakai istilah Ethernet seperti paket IP atau switch pada dokumentasi bus CAN.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Lapisan Data Link CAN (ISO 11898-1:2015) dan Struktur Frame</h2></summary>
<p><strong>Catatan:</strong> Membedah empat jenis frame CAN klasik, format standar 11-bit versus diperluas 29-bit, serta perhitungan overhead bit.</p>

  <details>
  <summary><h3>A. Empat jenis frame CAN: Data, Remote, Error, dan Overload</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A menguraikan peran Data Frame, Remote Frame (RTR), Error Frame, dan Overload Frame (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membedakan fungsi dan kapan masing-masing tipe frame muncul di jalur bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran data frame, remote frame (rtr), error frame, dan overload frame</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menganggap Remote Frame wajib dipakai pada setiap pembacaan sensor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit rtr (remote transmission request), sof (start of frame), dan eof (end of frame).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bit SOF dominan sebagai awal transaksi. 2. Baca bit RTR (0 = Data, 1 = Remote). 3. Catat kemunculan Error atau Overload Frame pada penganalisis logika. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul sensor mengirim kecepatan dengan RTR=0 (Data Frame). Pengendali jarang memakai Remote Frame pada desain modern karena model siklik lebih deterministik. Latihan: tipe frame apa yang menandai adanya gangguan bit di bus? Jawab: Error Frame.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A terbatas pada pengantar klasifikasi frame sesuai ISO 11898-1:2015..</p>
  <h4>Keterkaitan</h4>
  <p>Bertumpu pada bab 1 dan menuju 2b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 2A adalah menganggap Remote Frame wajib dipakai pada setiap pembacaan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Data Frame standar 11-bit (Base Frame Format)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B menguraikan urutan SOF, Arbitration, Control, Data (0–8 byte), CRC, ACK, dan EOF (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 2B: mengurai seluruh bidang bit dari SOF sampai IFS pada format standar CAN 2.0A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan sof, arbitration, control, data (0–8 byte), crc, ack, dan eof</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: lupa menyertakan field EOF dan IFS saat menghitung waktu frame</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dlc (data length code, 4 bit), crc-15, dan slot ack (2 bit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan panjang tiap bidang bit tetap (1+11+1+6+16+2+7+3 = 47 bit sebelum data). 2. Tambahkan 8 × DLC bit muatan data. 3. Perhitungkan worst-case bit stuffing sebesar 20% bila menghitung waktu transmisi. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Frame 8 byte (64 bit data) memiliki 47 + 64 = 111 bit tanpa stuffing. Pada 500 kbps (2 µs/bit), waktu nominalnya 111 × 2 µs = 222 µs. Latihan: berapa bit nominal untuk frame 4 byte? Jawab: 47 + 32 = 79 bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B berhenti pada perhitungan panjang frame format dasar 11-bit..</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2a ke 2c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 2B: lupa menyertakan field EOF dan IFS saat menghitung waktu frame.</p>
  </details>
  <details>
  <summary><h3>C. Format diperluas 29-bit (Extended Frame Format) dan koeksistensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C menguraikan peran bit SRR dan IDE dalam menjaga kompatibilitas campuran pada satu bus (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat membandingkan struktur ID 29-bit (11-bit Base + 18-bit Extended) dengan format 11-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bit srr dan ide dalam menjaga kompatibilitas campuran pada satu bus</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira ID 29-bit selalu memiliki prioritas lebih tinggi dari ID 11-bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit srr (substitute remote request) dan bit ide (identifier extension).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati nilai bit IDE (0 = 11-bit, 1 = 29-bit). 2. Pastikan kedua format dapat berada di bus yang sama saat arbitrasi. 3. Hitung tambahan overhead 20 bit untuk setiap Extended Frame. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua frame berbagi 11 bit pertama yang sama, frame standar (IDE=0, dominan) selalu menang arbitrasi atas frame diperluas (IDE=1, resesif). Latihan: berapa panjang minimal bit nominal Extended Frame 8 byte? Jawab: 111 + 20 = 131 bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 2C khusus membedah koeksistensi format frame standar dan diperluas tanpa sertifikasi J1939 OEM..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2b ke 2d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 2C berupa mengira ID 29-bit selalu memiliki prioritas lebih tinggi dari ID 11-bit.</p>
  </details>
  <details>
  <summary><h3>D. Kode Panjang Data (DLC) dan pengemasan sinyal 0–8 byte</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D menguraikan efisiensi pengemasan sinyal integer bertanda, tak bertanda, dan bendera bit (endianness) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 2D adalah mengemas beberapa variabel mesin (rpm, torsi, status biner) ke dalam muatan 8 byte.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi pengemasan sinyal integer bertanda, tak bertanda, dan bendera bit (endianness)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mencampur urutan byte little-endian dan big-endian antar simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dlc (0–8), skala resolusi, offset nilai, dan urutan byte intel/motorola.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang dan resolusi tiap variabel fisik. 2. Hitung jumlah bit minimum yang diperlukan. 3. Dokumentasikan posisi byte dan faktor skala pada matriks komunikasi bus. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suhu 0–255 °C cukup 1 byte (resolusi 1 °C); kecepatan 0–6000 rpm cukup 16 bit (0,1 rpm/bit = 0–6553,5 rpm). Latihan: berapa byte tersisa dari frame 8 byte setelah 16-bit rpm, 16-bit arus, dan 8-bit status? Jawab: 8 − (2+2+1) = 3 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 2D: praktik pengemasan payload pada tingkat protokol data link..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 2c ke 2e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 2D yaitu mencampur urutan byte little-endian dan big-endian antar simpul.</p>
  </details>
  <details>
  <summary><h3>E. Peran CRC-15 dan mekanisme konfirmasi ACK slot</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E menguraikan polinomial CRC 15-bit serta bit ACK dominan dari minimal satu simpul lain (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 2E: memahami cara penerima mendeteksi galat bit dan mengonfirmasi penerimaan frame.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial crc 15-bit serta bit ack dominan dari minimal satu simpul lain</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira bit ACK berarti seluruh aplikasi penerima telah mengeksekusi perintah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Crc-15, crc delimiter, ack slot, dan ack delimiter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pengirim menghitung CRC dari SOF sampai akhir Data Field. 2. Penerima yang lulus cek CRC menuliskan bit dominan (0) pada ACK Slot. 3. Jika ACK tetap resesif, pengirim mencatat galat ACK dan mengulang transmisi. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah node tunggal yang tidak memiliki pasangan lain di bus akan selalu mengalami galat ACK karena tidak ada penerima yang menarik ACK Slot menjadi dominan. Latihan: apakah ACK membuktikan data sudah diproses CPU aplikasi? Jawab: tidak, hanya membuktikan frame diterima bebas galat CRC.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 2E tidak melampaui verifikasi integritas frame pada lapis data link..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 2 menuju bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 2E berupa mengira bit ACK berarti seluruh aplikasi penerima telah mengeksekusi perintah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Lapisan Fisik High-Speed CAN (ISO 11898-2:2016) dan Tegangan Diferensial</h2></summary>
<p><strong>Catatan:</strong> Membahas level tegangan dominan/resesif, arus penggerak, dan batasan karakteristik fisik jaringan High-Speed CAN tanpa masuk ke desain IC transistor.</p>

  <details>
  <summary><h3>A. Level tegangan resesif dan dominan pada CAN_H dan CAN_L</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A menguraikan skema sinyal diferensial 2,5 V/2,5 V (resesif) dan 3,5 V/1,5 V (dominan) (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membedakan nilai tegangan nominal keadaan diam (resesif, logika 1) dan aktif (dominan, logika 0).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema sinyal diferensial 2,5 v/2,5 v (resesif) dan 3,5 v/1,5 v (dominan)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengira level tegangan tinggi (dominan) mewakili logika biner 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_canh, v_canl, v_diff = v_canh − v_canl, dan logika wired-and.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tegangan diam bus terhadap ground lokal (nominal ~2,5 V keduanya). 2. Ukur saat aktif dominan (CAN_H naik ~3,5 V, CAN_L turun ~1,5 V). 3. Bandingkan V_diff terhadap ambang batas penerima (0,5 V hingga 0,9 V). (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada keadaan dominan ideal V_diff = 3,5 − 1,5 = 2,0 V (logika 0); pada resesif V_diff = 2,5 − 2,5 = 0,0 V (logika 1). Latihan: jika penerima membaca V_diff = 0,2 V, logika apa yang terdeteksi? Jawab: resesif (logika 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A terbatas pada interpretasi level tegangan sistem sesuai ISO 11898-2:2016..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 2 dan menuju 3b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 3A adalah mengira level tegangan tinggi (dominan) mewakili logika biner 1.</p>
  </details>
  <details>
  <summary><h3>B. Batas arus keluaran, resistansi beban, dan tegangan mode umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B menguraikan karakteristik beban efektif 60 Ω dari dua resistor 120 Ω paralel serta rentang mode umum (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 3B: mengecek kesesuaian beban bus terhadap spesifikasi High-Speed PMA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik beban efektif 60 ω dari dua resistor 120 ω paralel serta rentang mode umum</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang resistor terminasi pada setiap simpul sepanjang kabel bus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi paralel r_l ≈ 60 ω, arus minimum driver > 30 ma, dan batas mode umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan dua resistor terminasi 120 Ω terpasang di kedua ujung bus. 2. Hitung beban paralel (120×120)/(120+120) = 60 Ω. 3. Pastikan arus dominan memenuhi I = V_diff / R_L ≈ 2 V / 60 Ω ≈ 33 mA. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beban 60 Ω menghasilkan arus sekitar 33 mA pada tegangan diferensial 2 V. Jika hanya terpasang satu resistor 120 Ω, arus turun menjadi ~17 mA dan pantulan sinyal merusak bit. Latihan: berapa R_L bila tidak sengaja terpasang 3 resistor 120 Ω? Jawab: 120/3 = 40 Ω (beban berlebih).</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B berhenti pada batasan beban fisik tingkat integrasi panel tanpa rancangan silikon transceiver..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3a ke 3c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 3B: memasang resistor terminasi pada setiap simpul sepanjang kabel bus.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi TXD dominant timeout terhadap simpul macet</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C menguraikan fitur opsional pengaman durasi dominan berlebih pada ISO 11898-2:2016 (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat memahami peran timeout TXD untuk mencegah satu modul rusak mengunci seluruh bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fitur opsional pengaman durasi dominan berlebih pada iso 11898-2:2016</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: menyamakan gangguan TXD macet dengan putusnya kabel CAN_H</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dominant timeout t_dom_txd dan status babbling-idiot node.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati gejala bus macet terus di V_diff ≈ 2 V tanpa transisi resesif. 2. Verifikasi apakah transceiver memiliki proteksi TXD dominant timeout. 3. Isolasi simpul satu per satu sampai sinyal kembali berdenyut. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika mikrokontroler satu modul hang dengan pin TXD rendah terus, bus lumpuh total kecuali transceiver memutus driver setelah batas timeout (sekitar ratusan mikrodetik hingga beberapa milidetik). Latihan: berapa tegangan diferensial saat satu node mengunci bus dominan? Jawab: sekitar 2,0 V konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 3C khusus membedah mekanisme proteksi bus pada tingkat sistem dan pemeliharaan..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 3b ke 3d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 3C berupa menyamakan gangguan TXD macet dengan putusnya kabel CAN_H.</p>
  </details>
  <details>
  <summary><h3>D. Simetri driver, mode hemat daya, dan selective wake-up</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D menguraikan integrasi fitur low-power dan selective wake-up dari standar seri ISO 11898-2:2016 (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 3D adalah mengenali konsep simetri sinyal untuk menekan emisi RF serta mode bangun selektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi fitur low-power dan selective wake-up dari standar seri iso 11898-2:2016</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengaktifkan sleep mode tanpa memperhatikan waktu bangun terhadap deadline kontrol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Emisi frekuensi radio (rf), sleep/standby mode, dan wake-up frame (wuf).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi subsistem mesin yang boleh tidur saat idle. 2. Aktifkan mode standby hanya bila catu daya dan jadwal komunikasi mendukung. 3. Uji transisi bangun dari pesan khusus tanpa memicu simpul lain. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modul penimbang tambahan tidur saat konveyor berhenti dan bangun hanya ketika menerima frame wake-up khusus sebelum pengisian dimulai. Latihan: mengapa simetri naik-turun CAN_H/CAN_L penting? Jawab: menekan emisi elektromagnetik RF.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 3D: konsep mode daya rendah sesuai ISO 11898-2:2016..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3c ke 3e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 3D yaitu mengaktifkan sleep mode tanpa memperhatikan waktu bangun terhadap deadline kontrol.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan grounding dan toleransi pergeseran tanah antar-panel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E menguraikan penambahan jalur referensi ground (CAN_GND) untuk menjaga titik nol mode umum (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 3E: menghitung batas aman beda potensial tanah antara dua rangka mesin yang terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan jalur referensi ground (can_gnd) untuk menjaga titik nol mode umum</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengandalkan rangka baja berkarat sebagai jalur balik ground bus CAN</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda potensial tanah δv_gnd dan konduktor referensi sinyal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur beda potensial antara sasis panel A dan panel B saat motor aktif. 2. Sediakan jalur CAN_GND terikat di satu titik acuan atau gunakan isolasi galvanik bila ΔV_GND besar. 3. Dokumentasikan batas keamanan tegangan mode umum. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengemasan dengan dua kabinet terpisah dapat mengalami lonjakan ΔV_GND beberapa volt saat start motor besar; isolasi galvanik menjaga antarmuka CAN tetap aman. Latihan: apakah bus CAN boleh dipakai tanpa referensi ground sama sekali? Jawab: tidak disarankan karena potensi melebihi batas mode umum penerima.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 3E tidak melampaui manajemen potensial tanah pada pemasangan panel mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 3 menuju bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 3E berupa mengandalkan rangka baja berkarat sebagai jalur balik ground bus CAN.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mekanisme Arbitrasi Non-Destruktif dan Pengkodean Message ID</h2></summary>
<p><strong>Catatan:</strong> Membedah prinsip wired-AND yang membuat frame berprioritas tertinggi menang tanpa kehilangan satu bit pun.</p>

  <details>
  <summary><h3>A. Prinsip logika wired-AND dalam perebutan jalur bus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A menguraikan arbitrasi bit demi bit dari MSB ke LSB tanpa merusak frame pemenang (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menjelaskan mengapa nilai biner 0 (dominan) selalu mengalahkan 1 (resesif) saat tabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arbitrasi bit demi bit dari msb ke lsb tanpa merusak frame pemenang</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira CAN menghancurkan kedua frame saat tabrakan seperti CSMA/CD lama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit dominan (0), bit resesif (1), dan pemantauan bus read-back.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dua simpul mulai mengirim serentak setelah SOF. 2. Setiap simpul membaca kembali level bus saat mengirim tiap bit ID. 3. Simpul yang mengirim 1 tetapi membaca 0 langsung mundur ke mode dengar. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Node A mengirim ID 0x100 (001 0000 0000₂) dan Node B mengirim ID 0x110 (001 0001 0000₂). Di bit ke-7 (hitung dari MSB), A mengirim 0 (dominan) dan B mengirim 1 (resesif), sehingga B mundur dan A lanjut utuh. Latihan: pemenang antara 0x080 dan 0x100? Jawab: 0x080 (nilai numerik lebih kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A terbatas pada mekanisme arbitrasi non-destruktif CAN..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 3 menuju 4b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 4A adalah mengira CAN menghancurkan kedua frame saat tabrakan seperti CSMA/CD lama.</p>
  </details>
  <details>
  <summary><h3>B. Skema alokasi prioritas ID untuk sinyal keselamatan versus telemetri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B menguraikan stratifikasi blok ID berdasarkan tenggat waktu kendali mesin (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 4B: merancang rentang ID yang memprioritaskan pesan rem/darurat di atas log suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stratifikasi blok id berdasarkan tenggat waktu kendali mesin</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: membagi ID secara berurutan berdasarkan nomor rak tanpa melihat prioritas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang id prioritas tinggi (0x000–0x0ff), sedang (0x100–0x3ff), dan rendah (>0x400).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh pesan mesin dari tenggat terketat hingga paling longgar. 2. Berikan nilai ID heksadesimal paling kecil untuk alarm darurat dan komando gerak. 3. Sisakan celah antar ID untuk ekspansi revisi mendatang. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alarm darurat diberi 0x020, perintah servo 0x120, dan suhu lemari 0x620. Saat ketiganya siap bersama, 0x020 selalu dikirim pertama. Latihan: apakah log diagnostik cocok diberi ID 0x010? Jawab: tidak, akan memblokir pesan kendali kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B berhenti pada strategi alokasi ID 11-bit pada bus internal mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4a ke 4c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 4B: membagi ID secara berurutan berdasarkan nomor rak tanpa melihat prioritas.</p>
  </details>
  <details>
  <summary><h3>C. Larangan duplikasi Message ID pada dua pengirim berbeda</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C menguraikan konflik bit di area Data Field yang memicu Error Frame beruntun (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat memahami kerusakan yang timbul bila dua simpul aktif mengirim ID yang identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konflik bit di area data field yang memicu error frame beruntun</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menganggap dua simpul identik otomatis memakai ID yang sama tanpa konfigurasi unik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan pengirim id (single producer rule) dan bit error saat tabrakan data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa matriks komunikasi agar setiap ID tepat memiliki satu simpul produsen. 2. Aktifkan pemeriksaan duplikasi sebelum komisioning. 3. Tangani konflik dengan mengganti ID atau menonaktifkan salah satu modul duplikat. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua sensor tekanan sama-sama mengirim ID 0x200 dengan nilai berbeda; keduanya lulus arbitrasi lalu bertabrakan di Data Field dan memicu banjir Error Frame hingga Bus-Off. Latihan: mengapa arbitrasi gagal memisahkan dua ID kembar? Jawab: seluruh 11 bit ID sama sehingga keduanya merasa menang.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 4C khusus membedah aturan keunikan pengirim pesan pada jaringan CAN..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 4b ke 4d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 4C berupa menganggap dua simpul identik otomatis memakai ID yang sama tanpa konfigurasi unik.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan latensi kasus terburuk untuk pesan berprioritas tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D menguraikan efek non-preemptive (menunggu satu frame maksimum yang sedang berjalan) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 4D adalah menghitung waktu tunggu maksimum pesan kritis saat bus sedang sibuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek non-preemptive (menunggu satu frame maksimum yang sedang berjalan)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menganggap pesan darurat langsung memotong frame lain yang sedang di tengah jalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunggu blocking t_block, waktu transmisi t_tx, dan deadline d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung durasi frame terpanjang di bus (135 bit stuffing pada 500 kbps ≈ 270 µs). 2. Tambahkan waktu transmisi pesan darurat itu sendiri. 3. Pastikan T_block + T_tx selalu lebih kecil dari tenggat waktu mekanis. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 500 kbps, pesan darurat (8 byte) maksimal menunggu 1 frame yang telanjur berjalan (~270 µs) lalu terkirim (~270 µs), total ≤ 540 µs. Latihan: berapa total latensi terburuk jika kecepatan diturunkan ke 250 kbps? Jawab: sekitar 2 × 540 µs = 1.080 µs (1,08 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 4D: estimasi waktu tunggu dasar untuk pesan prioritas tertinggi..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4c ke 4e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 4D yaitu menganggap pesan darurat langsung memotong frame lain yang sedang di tengah jalan.</p>
  </details>
  <details>
  <summary><h3>E. Dampak beban bus tinggi terhadap kelaparan pesan prioritas rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E menguraikan hubungan antara beban jaringan (bus load) dan lonjakan jitter pesan bawah (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 4E: mengidentifikasi risiko starvation ketika utilisasi bus melampaui 70–80%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara beban jaringan (bus load) dan lonjakan jitter pesan bawah</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memenuhi beban bus hingga 95% hanya karena perhitungan rata-rata masih di bawah 100%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus load η (%), jitter waktu tunda, dan margin keamanan 30–50%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan laju bit per detik seluruh pesan siklik dibagi kapasitas baudrate. 2. Jaga beban normal rata-rata di bawah 50–60% agar ada ruang lonjakan alarm. 3. Perpanjang periode kirim pesan lambat bila bus terlalu padat. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 250 kbps, total trafik 100 kbps menghasilkan bus load 40% (sehat). Jika ditambah stream cepat hingga 230 kbps (92%), pesan suhu ber-ID besar dapat tertunda berkali-kali. Latihan: berapa bps beban sehat maksimal 50% pada bus 500 kbps? Jawab: 250.000 bps.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 4E tidak melampaui aturan praktis kapasitas dan stabilitas waktu nyata bus..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 4 menuju bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 4E berupa memenuhi beban bus hingga 95% hanya karena perhitungan rata-rata masih di bawah 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bit Timing, Sinkronisasi, dan Bit Stuffing pada Bus CAN</h2></summary>
<p><strong>Catatan:</strong> Membahas pembagian Time Quantum, posisi sample point ideal, dan pengaruh bit stuffing terhadap lebar frame.</p>

  <details>
  <summary><h3>A. Pembagian segmen satu bit waktu: Sync, Prop, Phase1, dan Phase2</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A menguraikan struktur nominal bit time dari empat segmen berurutan (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menghitung jumlah Time Quantum (TQ) untuk mencapai baudrate target dengan presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur nominal bit time dari empat segmen berurutan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menyetel baudrate sama namun titik sampling melenceng antar perangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sync_seg (1 tq), prop_seg, phase_seg1, phase_seg2, dan prescaler brp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan frekuensi clock pengontrol CAN dan prescaler BRP untuk memperoleh TQ. 2. Hitung total TQ = f_clk / (BRP × Baudrate). 3. Bagi sisa TQ (di luar Sync_Seg = 1) ke Prop, Phase1, dan Phase2. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Clock 40 MHz, BRP = 4 menghasilkan 10 MHz (TQ = 100 ns). Untuk 500 kbps (bit = 2.000 ns), dibutuhkan tepat 20 TQ per bit (misalnya 1 + 5 + 10 + 4). Latihan: berapa TQ per bit pada 250 kbps dengan TQ yang sama? Jawab: 40 TQ.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A terbatas pada perhitungan parameter bit timing pada tingkat integrasi..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 4 menuju 5b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 5A adalah menyetel baudrate sama namun titik sampling melenceng antar perangkat.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Sample Point ideal (75%–87,5%) dan toleransi pergeseran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B menguraikan rekomendasi CiA untuk menempatkan titik baca di akhir kuartal bit (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 5B: menentukan persentase sample point agar bebas pantulan transien kabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi cia untuk menempatkan titik baca di akhir kuartal bit</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menempatkan sample point terlalu awal di 50% pada kabel panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sample point sp = (1 + prop + phase1) / total_tq.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan Sync_Seg + Prop_Seg + Phase_Seg1 lalu bagi total TQ. 2. Targetkan SP sekitar 75–87,5% (umumnya 80–87,5% pada CANopen). 3. Pastikan semua simpul pada satu bus menggunakan SP yang serupa. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 20 TQ (1 + 5 + 10 + 4), SP = 16 / 20 = 80%. Titik ini memberi waktu cukup bagi tegangan kabel stabil sebelum dibaca penerima. Latihan: hitung SP untuk pembagian 1 + 6 + 10 + 3 TQ. Jawab: 17 / 20 = 85%.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B berhenti pada penentuan sample point untuk kestabilan pembacaan bit..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5a ke 5c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 5B: menempatkan sample point terlalu awal di 50% pada kabel panjang.</p>
  </details>
  <details>
  <summary><h3>C. Resinkronisasi tepi dan Jump Width (SJW)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C menguraikan peran SJW untuk memperpanjang Phase_Seg1 atau memperpendek Phase_Seg2 (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat menjelaskan cara penerima mengoreksi perbedaan kecil frekuensi kristal antar modul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran sjw untuk memperpanjang phase_seg1 atau memperpendek phase_seg2</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memakai osilator RC internal murah pada bus 500 kbps atau 1 Mbps</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Synchronization jump width (sjw), toleransi kristal δf/f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan nilai SJW ≤ min(Phase_Seg1, Phase_Seg2, 4 TQ). 2. Gunakan osilator kristal keramik/kuarsa agar drift rendah di baudrate tinggi. 3. Hitung batas deviasi maksimum sebelum bit slip terjadi. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baudrate 1 Mbps mensyaratkan kristal akurat karena margin pergeseran fase sangat sempit dibanding 125 kbps. Latihan: berapa SJW maksimum bila Phase_Seg2 = 3 TQ? Jawab: 3 TQ.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 5C khusus membedah konsep sinkronisasi keras dan ulang tanpa analisis rangkaian PLL..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 5b ke 5d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 5C berupa memakai osilator RC internal murah pada bus 500 kbps atau 1 Mbps.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Bit Stuffing untuk menjaga sinkronisasi tepi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D menguraikan aturan stuffing dari SOF sampai akhir CRC Field (tidak berlaku di CRC Delim/ACK/EOF) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 5D adalah mengidentifikasi penyisipan otomatis bit berlawanan setelah 5 bit berurutan yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan stuffing dari sof sampai akhir crc field (tidak berlaku di crc delim/ack/eof)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira bit stuffing juga berlaku di dalam field EOF (7 bit resesif)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stuff bit, batas deret 5 bit identik, dan stuff error (6 bit identik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pengirim memantau deret bit identik berturut-turut. 2. Setelah 5 bit sama (misal 00000), pengirim menyisipkan 1 bit lawan (1). 3. Penerima membuang stuff bit secara otomatis; jika terlihat 6 bit sama, muncul Stuff Error. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pola 00000011 dikirim sebagai 00000[1]011 sehingga transisi tepi selalu hadir untuk resinkronisasi. Latihan: apa yang terjadi bila derau mengubah bit sehingga muncul 6 bit dominan beruntun di area data? Jawab: penerima membangkitkan Stuff Error.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 5D: aturan bit stuffing sesuai ISO 11898-1:2015..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5c ke 5e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 5D yaitu mengira bit stuffing juga berlaku di dalam field EOF (7 bit resesif).</p>
  </details>
  <details>
  <summary><h3>E. Dampak panjang bit stuffing terhadap perhitungan deadline</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E menguraikan penambahan sekitar 20% panjang bit pada urutan data berulang (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 5E: memperkirakan ukuran frame terburuk akibat penambahan stuff bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan sekitar 20% panjang bit pada urutan data berulang</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menghitung bandwidth penuh hanya memakai bit nominal tanpa cadangan stuffing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah bit nominal n_nom dan estimasi kasus terburuk n_max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil bagian frame yang terkena aturan stuffing (SOF hingga CRC). 2. Tambahkan floor((N_stuffed − 1) / 4) untuk batas teoritis maksimum. 3. Gunakan N_max saat melakukan verifikasi deadline sistem waktu nyata. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada frame 11-bit dengan 8 byte data, panjang nominal 111 bit dapat membengkak hingga 135 bit pada kondisi terburuk stuffing (+24 bit). Latihan: berapa durasi 135 bit pada 1 Mbps? Jawab: 135 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 5E tidak melampaui estimasi konservatif waktu kirim frame untuk analisis waktu nyata..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 5 menuju bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 5E berupa menghitung bandwidth penuh hanya memakai bit nominal tanpa cadangan stuffing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Topologi Linear, Terminating Resistor 120 Ω, dan Batas Panjang Kabel</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan tata letak fisik bus yang benar, dampak stub yang terlalu panjang, serta hubungan laju bit terhadap jarak tempuh.</p>

  <details>
  <summary><h3>A. Topologi daisy-chain linear versus larangan topologi bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A menguraikan mengapa pantulan sinyal merusak data pada percabangan bintang (star) (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merancang jalur backbone linear tunggal agar impedansi saluran seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pantulan sinyal merusak data pada percabangan bintang (star)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: merangkai bus CAN layaknya kabel bintang Ethernet ke switch tengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backbone linear, impedansi karakteristik z_0 = 120 ω, dan refleksi sinyal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik satu jalur utama beruntun melewati setiap modul. 2. Hindari membagi jalur di tengah kabinet menjadi banyak cabang panjang. 3. Pastikan kedua ujung fisik terpanjang diberi terminasi. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panel mesin dengan cabang 3 jalur masing-masing 10 m dari satu terminal tengah akan menghasilkan refleksi ganda dan lonjakan error saat motor aktif. Latihan: topologi apa yang direkomendasikan ISO 11898-2? Jawab: bus linear (daisy-chain).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A terbatas pada praktik topologi fisik High-Speed CAN pada mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 5 menuju 6b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 6A adalah merangkai bus CAN layaknya kabel bintang Ethernet ke switch tengah.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan tepat dua resistor terminasi 120 Ω di ujung bus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B menguraikan penyesuaian impedansi R_term = Z_0 = 120 Ω untuk menyerap energi gelombang balik (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 6B: memverifikasi jumlah dan lokasi terminating resistor melalui pengukuran ohmmeter saat mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian impedansi r_term = z_0 = 120 ω untuk menyerap energi gelombang balik</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengukur resistansi bus ketika catu daya masih hidup (merusak atau pembacaan salah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor terminasi 120 ω (±1%, ¼ w) dan nilai ukur gabungan ≈ 60 ω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan catu daya seluruh simpul bus. 2. Ukur resistansi antara CAN_H dan CAN_L di konektor tengah. 3. Nilai ~60 Ω menandakan 2 resistor; ~120 Ω menandakan 1 resistor; ~40 Ω menandakan 3 resistor. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat komisioning, teknisi mengukur 120 Ω lalu menemukan resistor ujung kedua belum dinyalakan (dip-switch OFF). Setelah diaktifkan, bacaan turun ke 60,2 Ω dan komunikasi stabil. Latihan: berapa daya disipasi resistor 120 Ω saat V_diff = 2 V? Jawab: V²/R = 4/120 ≈ 33 mW (jauh di bawah rating 250 mW).</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B berhenti pada prosedur verifikasi terminasi bus saat instalasi dan servis..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6a ke 6c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 6B: mengukur resistansi bus ketika catu daya masih hidup (merusak atau pembacaan salah).</p>
  </details>
  <details>
  <summary><h3>C. Batas panjang cabang (stub length) dari jalur utama ke simpul</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C menguraikan ambang praktis stub ≤ 0,3 m pada 1 Mbps dan relaksasi pada laju lebih rendah (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat menjaga agar panjang drop-line tetap pendek sesuai laju bit yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang praktis stub ≤ 0,3 m pada 1 mbps dan relaksasi pada laju lebih rendah</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang konektor T dengan kabel cabang 3 m pada bus berkecepatan tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang stub l_stub dan waktu naik tepi sinyal t_rise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak fisik kabel dari konektor-T backbone ke papan modul. 2. Jaga L_stub ≤ 0,3 m untuk 1 Mbps agar pantulan selesai sebelum sample point. 3. Gunakan daisy-chain langsung jika modul berada jauh dari jalur utama. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bus 1 Mbps, kabel cabang 1,5 m menuju sensor eksternal menyebabkan dering tegangan pada sinyal dominan. Memindahkan jalur backbone melewati sensor tersebut menghilangkan ringing. Latihan: apa alternatif terbaik bila satu modul berjarak 2 m dari backbone 1 Mbps? Jawab: memanjangkan backbone melewatinya (daisy-chain).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 6C khusus membedah pedoman panjang stub sesuai laju komunikasi..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 6b ke 6d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 6C berupa memasang konektor T dengan kabel cabang 3 m pada bus berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan jarak maksimum kabel terhadap kecepatan (baudrate)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D menguraikan trade-off propagasi sinyal (~5 ns/m) terhadap kewajiban arbitrasi dalam 1 bit waktu (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 6D adalah memilih baudrate realistis berdasarkan jarak fisik total dan tunda propagasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off propagasi sinyal (~5 ns/m) terhadap kewajiban arbitrasi dalam 1 bit waktu</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: menganggap jarak 200 m tetap aman dijalankan pada 1 Mbps</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang bus l_max, tunda propagasi τ ≈ 5 ns/m, dan waktu bit t_bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur panjang total kabel dari ujung ke ujung. 2. Gunakan patokan praktis: 1 Mbps ≈ 40 m, 500 kbps ≈ 100 m, 250 kbps ≈ 250 m, 125 kbps ≈ 500 m. 3. Turunkan baudrate atau pasang repeater jika jarak melampaui batas. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor panjang 80 m pada lini perakitan stabil dijalankan di 500 kbps (batas ~100 m), tetapi rawan galat arbitrasi bila dipaksa ke 1 Mbps (~40 m). Latihan: berapa estimasi batas panjang bus untuk laju 250 kbps? Jawab: sekitar 250 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 6D: panduan dimensi jarak-kecepatan CAN klasik..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6c ke 6e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 6D yaitu menganggap jarak 200 m tetap aman dijalankan pada 1 Mbps.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan konektor, pelindung (shield), dan pengkodean pin standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E menguraikan konsistensi warna dan nomor pin CAN_L, CAN_H, serta GND untuk mencegah pemasangan terbalik (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 6E: mengaplikasikan pemetaan pin baku (misal DB9 CiA 303-1 atau M12) saat merakit kabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi warna dan nomor pin can_l, can_h, serta gnd untuk mencegah pemasangan terbalik</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: menggunakan kabel serabut tak berpilin untuk jalur CAN panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Db9 pin 2 (can_l), pin 3 (can_gnd), pin 7 (can_h), dan kabel twisted-pair shielded.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rujuk standar konektor CiA (mis. DB9 pin 2/7/3). 2. Lakukan uji kontinuitas dan polaritas sebelum menghubungkan ke modul aktif. 3. Beri label jalur dan ujung terminasi pada gambar pengkabelan panel. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian konektor lapangan dengan pin 2 dan pin 7 tertukar menyebabkan tidak ada satu pun frame terbaca dan bus segera masuk kondisi Error Passive. Latihan: pin DB9 nomor berapa yang membawa CAN_H menurut standar CiA? Jawab: pin 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 6E tidak melampaui praktik konektor dan pengkabelan bus internal..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 6 menuju bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 6E berupa menggunakan kabel serabut tak berpilin untuk jalur CAN panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Manajemen Kesalahan CAN: Error Frame, TEC/REC, dan Status Bus-Off</h2></summary>
<p><strong>Catatan:</strong> Membahas lima mekanisme deteksi galat otomatis, pencacah TEC/REC, dan prosedur pemulihan bus tanpa mengganggu modul sehat.</p>

  <details>
  <summary><h3>A. Lima jenis deteksi kesalahan pada protokol CAN</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A menguraikan deteksi kesalahan berlapis oleh pengirim maupun penerima pada tiap frame (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengenali perbedaan Bit, Stuff, CRC, Form, dan Acknowledgment Error.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kesalahan berlapis oleh pengirim maupun penerima pada tiap frame</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menyamakan seluruh error frame sebagai kerusakan IC pengontrol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit error, stuff error, crc error, form error, dan ack error.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau kode error pada CAN analyzer. 2. Kelompokkan error dari sisi pengirim (Bit, ACK) dan penerima (Stuff, CRC, Form). 3. Petakan akar masalah fisik sesuai pola jenis error yang dominan. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan ACK Error biasanya berarti hanya 1 node aktif atau baudrate node lain salah; sedangkan CRC/Stuff Error sering dipicu derau motor atau resistor terminasi hilang. Latihan: kesalahan mana yang terjadi saat ACK Slot tetap resesif? Jawab: Acknowledgment Error.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A terbatas pada klasifikasi deteksi error sesuai ISO 11898-1:2015..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 6 menuju 7b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 7A adalah menyamakan seluruh error frame sebagai kerusakan IC pengontrol.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Error Active, Error Passive, dan Bus-Off</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B menguraikan mesin status fault confinement agar simpul rusak mengisolasi diri sendiri (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 7B: melacak transisi status kesalahan berdasarkan nilai Transmit dan Receive Error Counter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesin status fault confinement agar simpul rusak mengisolasi diri sendiri</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira status Error Passive sudah memutus total modul dari bus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tec (transmit error counter), rec (receive error counter), ambang 96, 128, dan 255.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau nilai TEC dan REC melalui register diagnostik. 2. Error Active (TEC/REC < 128): mengirim Active Error Flag. 3. Error Passive (128–255): hanya Passive Flag; jika TEC > 255 masuk Bus-Off. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul dengan kabel CAN_H putus mengalami ACK Error terus-menerus: tiap gagal menambah TEC +8, sehingga setelah 32 percobaan gagal (32 × 8 = 256 > 255) simpul langsung Bus-Off. Latihan: berapa status simpul bila TEC = 150? Jawab: Error Passive.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B berhenti pada logika kurungan kesalahan (fault confinement) CAN..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7a ke 7c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 7B: mengira status Error Passive sudah memutus total modul dari bus.</p>
  </details>
  <details>
  <summary><h3>C. Kenaikan (+8) dan penurunan (−1) pencacah kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C menguraikan prinsip kehati-hatian agar simpul intermiten cepat terdeteksi (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat menjelaskan mengapa kenaikan TEC/REC lebih cepat daripada penurunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kehati-hatian agar simpul intermiten cepat terdeteksi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengabaikan peringatan TEC = 96 hanya karena komunikasi masih terlihat jalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan bobot +8 (gagal kirim), +1 (gagal terima), dan −1 (sukses kirim/terima).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jumlah error saat mesin berjalan normal. 2. Verifikasi bahwa gangguan sesekali turun kembali dengan −1 per frame sukses. 3. Selidiki segera bila nilai TEC/REC menanjak mendekati peringatan 96. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika terjadi 1 frame gagal terima akibat lonjakan kontaktor (+1) lalu 1 frame sukses (−1), REC kembali ke 0. Namun bila gagal kirim terjadi 12 kali beruntun, TEC mencapai 96 (Error Warning). Latihan: berapa frame kirim sukses beruntun untuk menurunkan TEC dari 96 ke 0? Jawab: 96 frame.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 7C khusus membedah perilaku aritmetika pencacah kesalahan CAN..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 7b ke 7d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 7C berupa mengabaikan peringatan TEC = 96 hanya karena komunikasi masih terlihat jalan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pemulihan otomatis dan manual dari kondisi Bus-Off</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D menguraikan kewajiban menunggu 128 kemunculan 11 bit resesif berurutan sebelum kembali aktif (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 7D adalah merancang prosedur pemulihan aman tanpa menciptakan badai reset di bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban menunggu 128 kemunculan 11 bit resesif berurutan sebelum kembali aktif</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: melakukan auto-recovery instan tanpa pencatatan alarm dan batas percobaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus-off recovery sequence (128 × 11 bit resesif) dan backoff timer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi status Bus-Off pada firmware. 2. Terapkan jeda backoff (mis. 100 ms–1 s) agar bus tidak langsung dibanjiri percobaan ulang. 3. Catat hitungan kejadian Bus-Off ke log pemeliharaan sebelum mengizinkan pemulihan otomatis. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modul yang pulih instan tanpa jeda saat kabel korslet akan memicu gangguan berulang setiap beberapa milidetik. Jeda 500 ms ditambah batas maksimal 5 kali reset beruntun menjaga keandalan sistem. Latihan: berapa kali urutan 11 bit resesif dibutuhkan standar untuk pemulihan? Jawab: 128 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 7D: praktik pemulihan Bus-Off pada kontroler mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7c ke 7e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 7D yaitu melakukan auto-recovery instan tanpa pencatatan alarm dan batas percobaan.</p>
  </details>
  <details>
  <summary><h3>E. Isolasi simpul bermasalah tanpa menghentikan seluruh lini</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E menguraikan analisis cepat apakah satu node atau seluruh bus yang kehilangan sinkronisasi (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 7E: memisahkan kegagalan perangkat lunak/lokal dari kerusakan fisik bersama di backbone.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis cepat apakah satu node atau seluruh bus yang kehilangan sinkronisasi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: langsung mengganti PLC utama sebelum memeriksa konektor cabang node yang hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heartbeat timeout, counter error global, dan strategi fallback aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah semua node lain masih saling bertukar pesan normal. 2. Jika hanya satu node hilang, alihkan mesin ke safe state untuk subsistem tersebut. 3. Lakukan pengecekan konektor cabang dan catu daya node yang terisolasi. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin pengisi botol, kegagalan komunikasi modul penutup hanya memicu penghentian terencana unit penutup sambil membiarkan modul konveyor berhenti terkendali. Latihan: indikator pertama bahwa sebuah simpul hilang dari jaringan? Jawab: timeout heartbeat/NMT atau ACK Error bila hanya 2 node di bus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 7E tidak melampaui prosedur pemeliharaan dasar saat terjadi fault bus..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 7 menuju bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 7E berupa langsung mengganti PLC utama sebelum memeriksa konektor cabang node yang hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengantar CAN FD: Dual Bit Rate dan Payload hingga 64 Byte</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan peningkatan CAN FD atas CAN klasik sesuai ISO 11898-1:2015 dan ISO 11898-2:2016.</p>

  <details>
  <summary><h3>A. Motivasi CAN FD dan batasan muatan 8 byte pada CAN klasik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A menguraikan peningkatan ukuran payload dari 8 byte menjadi hingga 64 byte per frame (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menjelaskan kebutuhan kapasitas data lebih besar untuk pembaruan firmware dan sensor cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan ukuran payload dari 8 byte menjadi hingga 64 byte per frame</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengira frame CAN FD dapat dibaca oleh pengontrol CAN klasik lama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payload 64 byte, efisiensi frame, dan kompatibilitas bus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi aliran data yang sebelumnya terpaksa dipecah menjadi banyak frame 8 byte. 2. Evaluasi apakah perangkat keras mendukung ISO 11898-1:2015 FD. 3. Bandingkan pengurangan overhead frame. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengiriman paket 64 byte butuh 8 frame terpisah pada CAN klasik (~888 bit overhead+data), tetapi cukup 1 frame CAN FD sehingga latensi pembaruan parameter jauh lebih ringkas. Latihan: berapa kali lipat kapasitas payload maksimum CAN FD dibanding klasik? Jawab: 64 / 8 = 8 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A terbatas pada pengantar CAN FD tanpa rincian CAN XL masa depan..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 7 menuju 8b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 8A adalah mengira frame CAN FD dapat dibaca oleh pengontrol CAN klasik lama.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Bit Rate Switching (BRS) dan dua fase kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B menguraikan peran bit FDF, BRS, dan ESI pada struktur header baru (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 8B: membedakan fase arbitrasi lambat dari fase data cepat pada satu frame CAN FD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran bit fdf, brs, dan esi pada struktur header baru</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memilih baudrate data 5 Mbps pada kabel panjang dengan banyak stub</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arbitration phase (≤1 mbps), data phase (2–5 mbps), bit brs.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fase arbitrasi tetap memakai laju stabil (mis. 500 kbps) agar jarak kabel tetap terjamin. 2. Setelah pemenang ditentukan, bit BRS=1 menaikkan laju (mis. 2 Mbps) khusus area data & CRC. 3. Kembalikan ke laju arbitrasi saat ACK/EOF. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 500 kbps/2 Mbps, fase data berjalan 4× lebih cepat sehingga muatan 64 byte (512 bit) dikirim dalam ~256 µs alih-alih 1.024 µs. Latihan: mengapa arbitrasi tidak dinaikkan ke 5 Mbps? Jawab: batas tunda propagasi fisik kabel membatasi laju saat arbitrasi antar ujung bus.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B berhenti pada prinsip dual bit rate CAN FD sesuai ISO 11898-2:2016..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8a ke 8c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 8B: memilih baudrate data 5 Mbps pada kabel panjang dengan banyak stub.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan kode DLC non-linear untuk 12 sampai 64 byte</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C menguraikan loncatan panjang data (12, 16, 20, 24, 32, 48, 64 byte) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat membaca tabel DLC 4-bit pada CAN FD dari nilai 9 hingga 15.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Loncatan panjang data (12, 16, 20, 24, 32, 48, 64 byte)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menganggap DLC=15 masih berarti 8 byte seperti pada CAN klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dlc 0–8 (linear), dlc 9–15 (non-linear: 12, 16, 20, 24, 32, 48, 64).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan DLC 0–8 sama persis dengan CAN klasik. 2. Bulatkan ke ukuran terdekat di atas untuk data > 8 byte (mis. 18 byte masuk DLC=11 yaitu 20 byte). 3. Isi byte sisa dengan padding nol yang terdefinisi. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paket sensor getaran sepanjang 30 byte harus dikemas pada DLC=13 (32 byte) dengan 2 byte padding. Latihan: berapa byte payload untuk DLC=15 di CAN FD? Jawab: 64 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 8C khusus membedah pengkodean DLC pada format CAN FD..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 8b ke 8d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 8C berupa menganggap DLC=15 masih berarti 8 byte seperti pada CAN klasik.</p>
  </details>
  <details>
  <summary><h3>D. CRC adaptif (CRC-17 dan CRC-21) serta fixed stuff bits</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D menguraikan pemilihan CRC-17 (≤16 byte) dan CRC-21 (>16 byte) beserta stuff bit tetap (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 8D adalah memahami peningkatan keandalan deteksi error pada muatan data yang lebih panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan crc-17 (≤16 byte) dan crc-21 (>16 byte) beserta stuff bit tetap</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memakai analyzer lama yang salah mengartikan CRC-21 sebagai deretan Form Error</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Crc-17, crc-21, dan stuff bit count.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pengirim memilih CRC-17 untuk payload ≤16 byte atau CRC-21 untuk payload >16 byte. 2. Hitung dan sisipkan informasi jumlah stuff bit agar kebal error berpasangan. 3. Pastikan alat ukur mendukung dekoding CAN FD. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data sepanjang 48 byte otomatis dilindungi CRC-21, sehingga peluang lolosnya kombinasi bit error ganda jauh lebih rendah daripada CRC-15. Latihan: CRC mana yang dipakai untuk frame 12 byte? Jawab: CRC-17.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 8D: gambaran umum integritas CRC CAN FD..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8c ke 8e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 8D yaitu memakai analyzer lama yang salah mengartikan CRC-21 sebagai deretan Form Error.</p>
  </details>
  <details>
  <summary><h3>E. Strategi migrasi bertahap dari CAN klasik ke CAN FD</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E menguraikan pilihan implementasi ISO: toleransi FD versus segmen gateway terisolasi (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 8E: merancang koeksistensi melalui segmen terpisah atau gateway tanpa mengganggu modul lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan implementasi iso: toleransi fd versus segmen gateway terisolasi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengaktifkan bit FDF=1 pada satu modul di bus yang masih bercampur node klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen can klasik, segmen can fd, dan isolasi gateway.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit seluruh modul mesin untuk memastikan kompatibilitas transceiver dan controller. 2. Jangan mencampur frame FD langsung ke bus yang berisi node klasik tanpa dukungan toleran. 3. Gunakan gateway bila perlu menggabungkan keduanya. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin retro-fit mempertahankan 6 drive lama (CAN klasik 500 kbps) dan menambahkan modul kamera-edge baru (CAN FD 2 Mbps) melalui satu PLC gateway. Latihan: apa yang terjadi jika frame FD dikirim ke node klasik non-toleran? Jawab: node klasik akan membangkitkan Error Frame.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 8E tidak melampaui praktik migrasi arsitektur di level mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 8 menuju bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 8E berupa mengaktifkan bit FDF=1 pada satu modul di bus yang masih bercampur node klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Arsitektur Sub-Bus LIN (ISO 17987) sebagai Jaringan Berbiaya Rendah</h2></summary>
<p><strong>Catatan:</strong> Mempelajari penggunaan LIN sebagai sub-bus kawat tunggal untuk sensor-aktuator lambat yang melengkapi CAN.</p>

  <details>
  <summary><h3>A. Karakteristik dasar LIN: kawat tunggal, 12 V/24 V, hingga 20 kbps</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A menguraikan keunggulan biaya sangat rendah dibanding CAN untuk aktuator non-kritis (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengenali spesifikasi inti lapisan fisik LIN sesuai seri ISO 17987.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan biaya sangat rendah dibanding can untuk aktuator non-kritis</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang LIN untuk kontrol loop servo cepat atau interlock keselamatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur tunggal v_bat (12 v atau 24 v), laju maks 20 kbps, maks 16 simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah tugas tidak membutuhkan arbitrasi cepat atau laju >20 kbps. 2. Gunakan satu kabel sinyal LIN ditambah daya dan ground. 3. Batasi jumlah simpul per klaster maksimum 16 perangkat. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor pengatur kisi udara, lampu tombol panel, dan sensor suhu ruang sangat efisien memakai LIN 19,2 kbps alih-alih CAN. Latihan: berapa batas praktis kecepatan komunikasi LIN? Jawab: sekitar 20 kbps (lazimnya 9,6 atau 19,2 kbps).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A terbatas pada ikhtisar spesifikasi LIN sesuai ISO 17987-1:2016..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 8 menuju 9b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 9A adalah memasang LIN untuk kontrol loop servo cepat atau interlock keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Master-Slave dan ketiadaan kebutuhan arbitrasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B menguraikan jadwal komunikasi deterministik tanpa tabrakan antar simpul Slave (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 9B: memahami bagaimana satu Master mengendalikan penuh seluruh lalu lintas bus LIN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal komunikasi deterministik tanpa tabrakan antar simpul slave</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menambahkan dua Master sekaligus pada satu segmen kabel LIN</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Master task, slave task, dan satu simpul pengendali jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu simpul (sering kali gateway CAN-LIN) sebagai Master. 2. Seluruh simpul Slave hanya berbicara saat diminta oleh header Master. 3. Tidak diperlukan mekanisme arbitrasi bitwise. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena Master yang membuka setiap slot pesan secara bergiliran, dua simpul Slave tidak pernah berebut bus pada waktu bersamaan. Latihan: berapa jumlah simpul Master dalam satu klaster LIN? Jawab: tepat satu Master.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B berhenti pada model peran Master-Slave pada sub-bus LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9a ke 9c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 9B: menambahkan dua Master sekaligus pada satu segmen kabel LIN.</p>
  </details>
  <details>
  <summary><h3>C. Keuntungan sinkronisasi otomatis pada Slave tanpa kristal mahal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C menguraikan penghematan biaya perangkat keras berkat auto-baud dari Master (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat menjelaskan peran Sync Field (0x55) untuk menyesuaikan clock RC internal Slave.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghematan biaya perangkat keras berkat auto-baud dari master</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menggunakan osilator RC tak akurat pada simpul Master LIN</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sync field 0x55 (pola 01010101), osilator rc lokal, toleransi clock ±14%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Master selalu memiliki clock akurat (kristal). 2. Setiap header dimulai dengan Break dan byte 0x55 (5 tepi turun teratur). 3. Slave mengukur interval tepi untuk menyetel laju penerimaannya sendiri. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modul lampu dan sakelar panel dapat memakai mikrokontroler murah tanpa kristal kuarsa eksternal sehingga biaya BOM per simpul turun signifikan. Latihan: byte heksadesimal berapa yang menjadi Sync Field LIN? Jawab: 0x55.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 9C khusus membedah prinsip sinkronisasi otomatis LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 9b ke 9d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 9C berupa menggunakan osilator RC tak akurat pada simpul Master LIN.</p>
  </details>
  <details>
  <summary><h3>D. Struktur fisik pull-up dan batas panjang kabel 40 meter</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D menguraikan pengecekan level tegangan dominan (~0 V) dan resesif (~V_BAT) di bus kawat tunggal (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 9D adalah memeriksa syarat resistor pull-up (1 kΩ di Master, ~30 kΩ di Slave) dan panjang kabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan level tegangan dominan (~0 v) dan resesif (~v_bat) di bus kawat tunggal</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang resistor terminasi 120 Ω ala CAN pada saluran LIN</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor pull-up r_master = 1 kω, kapasitansi saluran, panjang maks 40 m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tepat satu pull-up kuat 1 kΩ berada pada simpul Master. 2. Batasi total panjang kabel klaster ≤ 40 m untuk menjaga tepi sinyal tetap tajam. 3. Verifikasi level resesif mendekati V_BAT (12 V atau 24 V). (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dengan CAN yang simetris 2,5 V, bus LIN idle berada di 12 V (atau 24 V) dan ditarik ke dekat 0 V saat bit dominan. Latihan: berapa batas panjang kabel standar satu jaringan LIN? Jawab: sekitar 40 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 9D: spesifikasi dasar instalasi fisik LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9c ke 9e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 9D yaitu memasang resistor terminasi 120 Ω ala CAN pada saluran LIN.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemisahan beban antara CAN dan LIN di dalam mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E menguraikan evaluasi biaya, siklus pembaruan, toleransi derau, dan kebutuhan redundansi (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 9E: menyusun batas keputusan teknis kapan sebuah subsistem cukup menggunakan LIN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi biaya, siklus pembaruan, toleransi derau, dan kebutuhan redundansi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memilih LIN hanya demi menekan biaya pada sinyal yang butuh latensi sub-milidetik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan latensi, biaya/simpul, panjang kabel, dan kekritisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah siklus pembaruan ≥ 10 ms dan tidak kritis keselamatan. 2. Cek apakah kabel berada di zona kabinet dengan derau rendah/menengah. 3. Bila semua terpenuhi, delegasikan ke sub-bus LIN di bawah gateway CAN. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin kemasan memakai CAN untuk 4 servo & 2 encoder, serta mendelegasikan 8 indikator stacklight mini dan 4 kipas pendingin ke sub-bus LIN. Latihan: mana yang harus tetap di CAN: sensor posisi pengumpan cepat atau pemanas anti-embun kaca panel? Jawab: sensor posisi pengumpan cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 9E tidak melampaui kriteria pemilihan arsitektur sub-bus internal..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 9 menuju bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 9E berupa memilih LIN hanya demi menekan biaya pada sinyal yang butuh latensi sub-milidetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penjadwalan Master-Slave, Frame LIN, dan Proteksi Checksum</h2></summary>
<p><strong>Catatan:</strong> Membedah anatomi frame LIN, perhitungan Protected ID (PID), tabel jadwal deterministik, serta verifikasi checksum.</p>

  <details>
  <summary><h3>A. Anatomi Header (Break, Sync, PID) dan Response (Data, Checksum)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A menguraikan pemisahan bagian yang dikirim Master (Header) dan bagian yang diisi Slave/Master (Response) (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengurai komponen lengkap satu frame LIN dari sinyal Break hingga byte checksum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan bagian yang dikirim master (header) dan bagian yang diisi slave/master (response)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menganggap seluruh isi Response selalu dikirim oleh Master</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Break field (≥13 bit dominan), sync (0x55), pid, data (1–8 byte), checksum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Master memancarkan Break minimal 13 bit dominan sebagai tanda awal. 2. Lanjutkan dengan Sync 0x55 dan Protected ID (PID). 3. Simpul pemilik data merespons dengan 1–8 byte data diikuti 1 byte checksum. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembacaan sensor suhu, Master mengirim Header (Break+0x55+PID 0x24) lalu berhenti; sensor suhu langsung mengisi Response 2 byte + 1 byte checksum. Latihan: bagian mana yang selalu dikirim oleh Master? Jawab: Header (Break, Sync, PID).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A terbatas pada struktur frame LIN sesuai protokol ISO 17987..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 9 menuju 10b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 10A adalah menganggap seluruh isi Response selalu dikirim oleh Master.</p>
  </details>
  <details>
  <summary><h3>B. Protected Identifier (PID): 6-bit ID dan 2-bit paritas P0/P1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B menguraikan rentang ID 0–63 dengan 2 bit cek paritas otomatis pada bit ke-6 dan ke-7 (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 10B: memahami cara pengaman paritas ganda melindungi 6-bit identifier di dalam PID.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang id 0–63 dengan 2 bit cek paritas otomatis pada bit ke-6 dan ke-7</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: memakai ID 8-bit mentah tanpa menambahkan bit paritas P0 dan P1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Id (bit 0–5), paritas genap p0 (bit 6), paritas ganjil p1 (bit 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan 6 bit ID dasar (0x00 hingga 0x3F). 2. Hitung P0 = ID0 ⊕ ID1 ⊕ ID2 ⊕ ID4 dan P1 = ¬(ID1 ⊕ ID3 ⊕ ID4 ⊕ ID5). 3. Gabungkan menjadi 8-bit PID sebelum dikirim ke bus. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>ID 0x01 (000001₂) menghasilkan P0=1 dan P1=1 sehingga PID = 0xC1. Saat menerima 0xC1, Slave memvalidasi paritas sebelum merespons. Latihan: berapa jumlah maksimum ID unik yang didukung 6-bit LIN? Jawab: 64 ID (0–63).</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B berhenti pada aturan pengkodean Protected ID LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10a ke 10c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 10B: memakai ID 8-bit mentah tanpa menambahkan bit paritas P0 dan P1.</p>
  </details>
  <details>
  <summary><h3>C. Jenis frame: Unconditional, Event-triggered, Sporadic, dan Diagnostic</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C menguraikan perbedaan alokasi slot tetap (Unconditional) dan respons bersyarat (Event-triggered) (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat memilih tipe frame LIN sesuai pola data periodik atau kejadian jarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan alokasi slot tetap (unconditional) dan respons bersyarat (event-triggered)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menggunakan ID sembarang untuk diagnostik alih-alih 0x3C dan 0x3D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unconditional frame, event-triggered frame, sporadic frame, diagnostic (0x3c/0x3d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Unconditional untuk data rutin (mis. suhu tiap 50 ms). 2. Gunakan Event-triggered untuk memantau banyak sakelar jarang aktif. 3. Cadangkan ID 0x3C/0x3D khusus komunikasi konfigurasi dan diagnostik. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Empat pintu panel menggunakan satu Event-triggered Frame; selama tidak ada pintu dibuka, tidak ada balasan sehingga menghemat slot waktu bus. Latihan: ID khusus mana yang dipakai untuk frame diagnostik Master? Jawab: 0x3C.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 10C khusus membedah pemilihan jenis frame LIN dalam desain jadwal..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 10b ke 10d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 10C berupa menggunakan ID sembarang untuk diagnostik alih-alih 0x3C dan 0x3D.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan Schedule Table deterministik untuk satu siklus kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D menguraikan menghitung durasi maksimum frame agar tidak menabrak slot berikutnya (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 10D adalah menyusun tabel jadwal periodik dengan slot waktu tetap dan cadangan margin 40%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung durasi maksimum frame agar tidak menabrak slot berikutnya</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: menetapkan slot waktu sama dengan durasi nominal tanpa margin toleransi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Time slot t_slot, frame nominal + margin 40%, dan total cycle time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah bit satu frame termasuk start/stop bit UART (10 bit/byte). 2. Kalikan durasi nominal dengan 1,4 (margin spesifikasi). 3. Susun urutan slot berulang pada Schedule Table di Master. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 19,2 kbps (52 µs/bit), frame 8 byte (~124 bit) butuh nominal 6,45 ms; dengan margin 40% alokasi slot dibulatkan menjadi 10 ms. Latihan: berapa durasi 10 slot masing-masing 10 ms dalam satu siklus penuh? Jawab: 100 ms (10 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 10D: perhitungan jadwal dasar Master LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10c ke 10e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 10D yaitu menetapkan slot waktu sama dengan durasi nominal tanpa margin toleransi.</p>
  </details>
  <details>
  <summary><h3>E. Classic Checksum versus Enhanced Checksum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E menguraikan carry-inverted sum atas byte Data saja (Classic) atau PID + Data (Enhanced) (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 10E: membedakan cakupan penjumlahan bit checksum pada frame data dan frame diagnostik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Carry-inverted sum atas byte data saja (classic) atau pid + data (enhanced)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: tidak mengecek kecocokan tipe checksum saat menggabungkan modul LIN versi berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Classic checksum (lin 1.3 & 0x3c/0x3d) dan enhanced checksum (lin 2.x/iso).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa versi protokol Slave yang terhubung. 2. Classic menjumlahkan byte Data dengan carry lalu di-invert (~). 3. Enhanced menambahkan PID ke dalam perhitungan sebelum di-invert. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Master mengirim checksum tipe Enhanced tetapi modul Slave lama mengharapkan Classic, setiap frame akan ditolak diam-diam tanpa respons. Latihan: tipe checksum apa yang wajib dipakai untuk frame diagnostik 0x3C/0x3D? Jawab: Classic Checksum.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 10E tidak melampaui verifikasi integritas checksum pada sub-bus LIN..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 10 menuju bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 10E berupa tidak mengecek kecocokan tipe checksum saat menggabungkan modul LIN versi berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Protokol Pesan dan Konsep Waktu Nyata pada Bus Internal Mesin</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori penjadwalan pesan dengan kebutuhan sinkronisasi, latensi, dan jitter mekanis.</p>

  <details>
  <summary><h3>A. Pengertian hard real-time versus soft real-time pada mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A menguraikan perbedaan keterlambatan fatal (posisi servo) dan keterlambatan toleran (suhu log) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengklasifikasikan sinyal mesin berdasarkan konsekuensi ketika melewati tenggat waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keterlambatan fatal (posisi servo) dan keterlambatan toleran (suhu log)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memperlakukan seluruh data telemetri sebagai hard real-time sehingga menghabiskan bandwidth</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deadline d, response time r, dan margin keamanan s = d − r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh fungsi komunikasi mesin. 2. Tandai mana yang menyebabkan cacat produk/bahaya bila telat (hard real-time). 3. Prioritaskan kanal dan jadwal khusus bagi sinyal hard real-time. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perintah sinkronisasi pisau potong dengan encoder konveyor wajib tiba dalam ≤ 1 ms (hard real-time), sedangkan grafik suhu panel aman pada jeda 500 ms (soft real-time). Latihan: jika D = 2 ms dan R = 1,4 ms, berapa margin keamanan S? Jawab: 0,6 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A terbatas pada klasifikasi waktu nyata tingkat pengantar..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 10 menuju 11b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 11A adalah memperlakukan seluruh data telemetri sebagai hard real-time sehingga menghabiskan bandwidth.</p>
  </details>
  <details>
  <summary><h3>B. Model pemicu Event-Triggered versus Time-Triggered</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B menguraikan keunggulan efisiensi event-triggered melawan prediktabilitas time-triggered (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 11B: membandingkan pesan berbasis perubahan kejadian dengan pengiriman siklik terjadwal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan efisiensi event-triggered melawan prediktabilitas time-triggered</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mengirim alarm event tanpa batas jeda minimum (inhibit time)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode t, debounce/inhibit time, dan beban puncak saat badai kejadian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai time-triggered untuk variabel kontinu (kecepatan, posisi). 2. Pakai event-triggered untuk tombol/alarm namun beri batas inhibit time agar tidak membanjiri bus. 3. Uji perilaku sistem saat banyak kejadian terjadi bersamaan. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tombol operator yang memantul mekanis dapat memicu puluhan frame event dalam milidetik bila tidak diberi debounce atau inhibit time 20 ms. Latihan: model mana yang menjamin beban bus selalu konstan? Jawab: Time-Triggered.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B berhenti pada pola pemicu pesan pada bus mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11a ke 11c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 11B: mengirim alarm event tanpa batas jeda minimum (inhibit time).</p>
  </details>
  <details>
  <summary><h3>C. Mengukur jitter dan meredam penyimpangan antar-siklus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C menguraikan sumber jitter dari arbitrasi bus dan antrean perangkat lunak (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat menghitung selisih waktu tiba antar-frame siklik berturut-turut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber jitter dari arbitrasi bus dan antrean perangkat lunak</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: hanya memeriksa nilai rata-rata periode tanpa melihat nilai maksimum terburuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jitter j = t_max − t_min pada periode target t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam timestamp 100 frame berurutan dari penganalisis bus. 2. Hitung selisih interval terpanjang dikurangi terpendek. 3. Naikkan prioritas ID atau rapikan jadwal SYNC jika jitter melampaui toleransi gerak. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan posisi dengan periode target 10,0 ms datang antara 9,9 ms hingga 10,4 ms menghasilkan jitter 0,5 ms. Latihan: jika periode target 5,0 ms dengan sebaran 4,8–5,6 ms, berapa jitter-nya? Jawab: 0,8 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 11C khusus membedah pengukuran dasar jitter pada tingkat sistem..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 11b ke 11d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 11C berupa hanya memeriksa nilai rata-rata periode tanpa melihat nilai maksimum terburuk.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme sinkronisasi antar-sumbu memakai pesan SYNC</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D menguraikan pembacaan serentak beberapa penggerak agar gerak interpolasi konsisten (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 11D adalah menggunakan satu frame broadcast SYNC (tanpa data) untuk menyamakan waktu sampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan serentak beberapa penggerak agar gerak interpolasi konsisten</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: mengandalkan timer lokal masing-masing drive yang lama-kelamaan bergeser fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cob-id sync (0x080), latching input/output, dan periode siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Master menyiarkan satu frame SYNC tanpa payload secara periodik. 2. Seluruh drive menangkap posisi encoder tepat saat SYNC tiba. 3. Data yang dikirim kembali mencerminkan waktu cuplik yang seragam. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua sumbu XY mesin potong mengambil posisi secara serentak pada setiap detak SYNC 2 ms sehingga error kontur akibat beda waktu sampel hilang. Latihan: berapa byte payload standar pada frame SYNC? Jawab: 0 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 11D: konsep sinkronisasi dasar berbasis pesan SYNC..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11c ke 11e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 11D yaitu mengandalkan timer lokal masing-masing drive yang lama-kelamaan bergeser fase.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi bandwidth anggaran komunikasi sebelum pengkodean</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E menguraikan verifikasi bahwa total utilisasi pesan siklik + cadangan event berada ≤ 60% (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 11E: menyusun spreadsheet anggaran bandwidth sederhana untuk seluruh pesan bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi bahwa total utilisasi pesan siklik + cadangan event berada ≤ 60%</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: langsung menulis firmware tanpa menghitung total konsumsi bandwidth seluruh node</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pesan m, bit worst-case n_i, periode t_i, dan utilisasi u = σ(n_i/t_i)/baud.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel berisi ID, panjang data, bit worst-case, dan periode kirim. 2. Hitung konsumsi bps tiap pesan lalu jumlahkan. 3. Pastikan total utilisasi menyisakan ruang untuk SDO, alarm, dan pemulihan. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>10 pesan 8-byte (135 bit worst-case) pada 10 ms mengonsumsi 135.000 bps (27% dari bus 500 kbps), menyisakan 73% ruang aman. Latihan: berapa persen utilisasi bila periode dipercepat menjadi 5 ms? Jawab: 54%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 11E tidak melampaui metode anggaran kapasitas bus pada tahap desain..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 11 menuju bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 11E berupa langsung menulis firmware tanpa menghitung total konsumsi bandwidth seluruh node.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar CANopen (CiA 301): Model Perangkat dan Object Dictionary</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan standar lapisan aplikasi CANopen secara ringkas: struktur perangkat, Object Dictionary, dan pengalamatan indeks.</p>

  <details>
  <summary><h3>A. Tiga pilar model perangkat CANopen: Communication, OD, Application</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A menguraikan peran Object Dictionary (OD) sebagai jembatan standar antar vendor (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu memetakan hubungan antara antarmuka komunikasi bus, kamus objek, dan logika mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran object dictionary (od) sebagai jembatan standar antar vendor</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: menganggap CANopen mengubah lapisan fisik kabel CAN klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Object dictionary (od), node-id (1–127), dan profil perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan parameter komunikasi dari parameter aplikasi mekanis. 2. Simpan seluruh variabel penting di dalam Object Dictionary. 3. Berikan Node-ID unik antara 1 sampai 127 pada setiap simpul. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan model CiA 301, PLC merek A dapat membaca torsi motor merek B melalui indeks standar yang sama tanpa menulis protokol khusus. Latihan: berapa rentang Node-ID yang sah pada CANopen? Jawab: 1 hingga 127 (0 dicadangkan untuk broadcast).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A terbatas pada pengantar model perangkat CiA 301 v4.2.0..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 11 menuju 12b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 12A adalah menganggap CANopen mengubah lapisan fisik kabel CAN klasik.</p>
  </details>
  <details>
  <summary><h3>B. Struktur alamat indeks 16-bit dan sub-indeks 8-bit</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B menguraikan pengelompokan area parameter komunikasi, khusus pabrikan, dan profil standar (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 12B: menavigasi pembagian area indeks 0x1000–0x9FFF pada Object Dictionary.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan area parameter komunikasi, khusus pabrikan, dan profil standar</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: mengubah parameter komunikasi langsung di rentang 0x6000 tanpa memeriksa profil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks 16-bit (mis. 0x1000), sub-indeks 8-bit (0x00–0xff), dan tipe data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali blok 0x1000–0x1FFF (parameter komunikasi umum). 2. Kenali blok 0x2000–0x5FFF (khusus pabrikan). 3. Kenali blok 0x6000–0x9FFF (profil perangkat standar, mis. CiA 401/402). (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Indeks 0x1000 menyimpan jenis perangkat, 0x1001 menyimpan register error, sedangkan 0x6000 berisi input digital standar modul I/O. Latihan: di rentang indeks mana parameter khusus vendor disimpan? Jawab: 0x2000 sampai 0x5FFF.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B berhenti pada peta alamat dasar Object Dictionary..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12a ke 12c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 12B: mengubah parameter komunikasi langsung di rentang 0x6000 tanpa memeriksa profil.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan COB-ID dari 4-bit Function Code dan 7-bit Node-ID</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C menguraikan pembagian 11-bit CAN ID menjadi kode fungsi + alamat simpul (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat menghitung COB-ID bawaan (Pre-Defined Connection Set) untuk setiap layanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian 11-bit can id menjadi kode fungsi + alamat simpul</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: lupa mengonversi Node-ID desimal ke heksadesimal saat menghitung COB-ID</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cob-id = (function_code << 7) + node_id.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil 4-bit kode fungsi (mis. TPDO1 = 0x180, RPDO1 = 0x200, SDOtx = 0x580). 2. Tambahkan Node-ID perangkat (1–127). 3. Pastikan hasilnya cocok dengan yang terbaca di penganalisis bus. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk drive ber-Node-ID = 5: TPDO1 memakai COB-ID 0x180 + 5 = 0x185, sedangkan Emergency memakai 0x080 + 5 = 0x085. Latihan: berapa COB-ID TPDO1 untuk modul dengan Node-ID = 12 (0x0C)? Jawab: 0x18C.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 12C khusus membedah perhitungan COB-ID standar Pre-Defined Connection Set..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 12b ke 12d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 12C berupa lupa mengonversi Node-ID desimal ke heksadesimal saat menghitung COB-ID.</p>
  </details>
  <details>
  <summary><h3>D. Tipe data standar dan pengkodean little-endian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D menguraikan pengkodean INTEGER16, UNSIGNED32, BOOLEAN, dan urutan byte little-endian (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 12D adalah menguraikan nilai byte dari payload CANopen ke nilai fisik sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkodean integer16, unsigned32, boolean, dan urutan byte little-endian</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: membaca nilai byte secara big-endian sehingga angka kecepatan menjadi meleset jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Little-endian (lsb terlebih dahulu), unsigned16, integer32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tipe data objek dari dokumentasi EDS. 2. Susun byte dari posisi paling rendah ke paling tinggi (little-endian). 3. Konversi heksadesimal ke desimal lalu terapkan skala fisik. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai 16-bit 0x03E8 (1000 desimal) dikirim dalam urutan byte E8 03 (LSB lebih dulu). Latihan: bagaimana urutan dua byte little-endian untuk 0x1234? Jawab: 34 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 12D: aturan representasi data dasar CiA 301..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12c ke 12e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 12D yaitu membaca nilai byte secara big-endian sehingga angka kecepatan menjadi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan layanan dasar yang didukung setiap simpul</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E menguraikan keberadaan minimal 1 SDO, NMT, EMCY, serta hingga 4 TPDO/RPDO bawaan (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 12E: mengidentifikasi objek wajib yang hadir pada tiap perangkat CANopen standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan minimal 1 sdo, nmt, emcy, serta hingga 4 tpdo/rpdo bawaan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: memakai SDO terus-menerus di dalam loop kendali cepat menggantikan PDO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sdo, pdo, nmt, emcy, sync, dan heartbeat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi daftar layanan wajib pada lembar data perangkat. 2. Bedakan saluran konfigurasi (SDO) dari saluran proses cepat (PDO). 3. Aktifkan Heartbeat untuk pemantauan status hidup perangkat. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modul I/O sederhana minimal menyediakan indeks 0x1000, 0x1001, 0x1017 (Heartbeat), 1 server SDO, dan pasangan PDO. Latihan: layanan mana yang dipakai untuk transfer data proses cepat real-time? Jawab: PDO.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 12E tidak melampaui ringkasan layanan komunikasi inti CiA 301..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 12 menuju bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 12E berupa memakai SDO terus-menerus di dalam loop kendali cepat menggantikan PDO.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Objek Komunikasi CANopen: PDO, SDO, NMT, SYNC, dan Emergency</h2></summary>
<p><strong>Catatan:</strong> Membahas cara kerja masing-masing objek komunikasi CANopen dan kapan penggunaannya paling tepat pada mesin.</p>

  <details>
  <summary><h3>A. PDO (Process Data Object) untuk data proses cepat tanpa overhead</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A menguraikan komunikasi langsung produsen-konsumen tanpa konfirmasi protokol tambahan (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu mengonfigurasi pemetaan data variabel proses ke dalam payload 8 byte TPDO/RPDO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komunikasi langsung produsen-konsumen tanpa konfirmasi protokol tambahan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: memetakan total lebih dari 64 bit variabel ke dalam satu PDO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tpdo (transmit pdo), rpdo (receive pdo), dan pdo mapping parameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih variabel proses yang sering berubah (mis. kecepatan & posisi). 2. Daftarkan indeks/sub-indeksnya ke tabel mapping TPDO/RPDO. 3. Pilih tipe transmisi (siklik, SYNC, atau perubahan nilai). (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Drive servo mengirim Statusword (2 byte) + Actual Position (4 byte) dalam satu TPDO1 berukuran 6 byte setiap 2 ms tanpa balasan ACK aplikasi. Latihan: berapa byte maksimum yang dapat dipetakan ke satu PDO? Jawab: 8 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 13A terbatas pada penggunaan PDO pada CANopen klasik..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 12 menuju 13b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 13A adalah memetakan total lebih dari 64 bit variabel ke dalam satu PDO.</p>
  </details>
  <details>
  <summary><h3>B. SDO (Service Data Object) untuk konfigurasi dan pembacaan parameter</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B menguraikan transfer expedited (≤4 byte) dan segmented/block (>4 byte) saat inisialisasi (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 13B: membaca atau menulis parameter tunggal di Object Dictionary memakai jabat tangan client-server.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transfer expedited (≤4 byte) dan segmented/block (>4 byte) saat inisialisasi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: mengabaikan kode error SDO Abort Code saat penulisan parameter gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Csdo (client), ssdo (server), cob-id 0x600+id / 0x580+id, dan abort code.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Client mengirim perintah baca/tulis dengan indeks dan sub-indeks tujuan. 2. Server membalas konfirmasi data atau SDO Abort Code bila gagal. 3. Gunakan SDO saat startup atau pemeliharaan, bukan di loop cepat. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLC menulis waktu akselerasi motor (indeks 0x6083, 4 byte) saat mesin menyala memakai satu transaksi Expedited SDO. Latihan: ukuran data maksimum untuk sekali kirim Expedited SDO? Jawab: 4 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B berhenti pada transaksi konfigurasi SDO dasar..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13a ke 13c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 13B: mengabaikan kode error SDO Abort Code saat penulisan parameter gagal.</p>
  </details>
  <details>
  <summary><h3>C. Mesin status NMT (Network Management) dan pemantauan Heartbeat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C menguraikan empat status utama: Initialization, Pre-Operational, Operational, dan Stopped (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat mengendalikan peralihan status perangkat dari Pre-Operational menuju Operational.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat status utama: initialization, pre-operational, operational, dan stopped</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: langsung menunggu data PDO setelah daya menyala tanpa mengirim perintah NMT Start</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cob-id nmt (0x000), heartbeat (0x700+id), dan status 0x05 (operational).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saat boot-up, simpul masuk Pre-Operational (hanya SDO/NMT aktif). 2. Master mengirim perintah Start Remote Node (0x01) agar simpul masuk Operational (PDO aktif). 3. Pantau status hidup periodik lewat Heartbeat. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor belum pindah ke status Operational (byte 0x05), pengiriman SDO tetap berhasil namun data TPDO tidak pernah keluar ke bus. Latihan: mengapa PDO tidak muncul saat simpul masih di Pre-Operational? Jawab: karena PDO hanya aktif pada status Operational.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 13C khusus membedah manajemen siklus hidup simpul CANopen..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 13b ke 13d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 13C berupa langsung menunggu data PDO setelah daya menyala tanpa mengirim perintah NMT Start.</p>
  </details>
  <details>
  <summary><h3>D. Pesan Emergency (EMCY) untuk pelaporan kesalahan asinkron</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D menguraikan prioritas tinggi (0x080+ID) agar alarm cepat tiba di pengendali utama (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 13D adalah membaca kode error darurat 8 byte ketika simpul mengalami trip internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas tinggi (0x080+id) agar alarm cepat tiba di pengendali utama</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: hanya menampilkan teks 'Fault' generik tanpa mencatat 2 byte Error Code</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Emcy error code (2 byte), error register (1 byte), dan manufacturer code (5 byte).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terima frame 0x080 + Node-ID dari bus. 2. Dekode 2 byte pertama (Error Code standar, mis. 0x2310 arus lebih). 3. Simpan kode ke log HMI dan jalankan respons penghentian aman. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Drive motor melaporkan tegangan DC bus lebih dengan frame 0x085 berisi kode error 0x3210, memungkinkan teknisi langsung mendiagnosis masalah tanpa membuka kabinet. Latihan: berapa byte panjang standar pesan EMCY? Jawab: 8 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 13D: struktur laporan gangguan EMCY pada CANopen..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13c ke 13e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 13D yaitu hanya menampilkan teks 'Fault' generik tanpa mencatat 2 byte Error Code.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan praktis waktu pakai PDO, SDO, NMT, dan EMCY</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E menguraikan matriks perbandingan sifat determinisme, arah, ukuran data, dan prioritas (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 13E: memilih layanan CANopen paling tepat untuk setiap kasus penggunaan di mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks perbandingan sifat determinisme, arah, ukuran data, dan prioritas</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: memakai satu jenis layanan saja untuk seluruh kebutuhan mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas cob-id (emcy > tpdo > sdo) dan status nmt aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah informasi berupa proses rutin (PDO), parameter jarang (SDO), status kontrol (NMT), atau gangguan mendadak (EMCY). 2. Periksa urutan prioritas COB-ID bawaan. 3. Pastikan perangkat berada pada status NMT yang sesuai. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perintah kecepatan 5 ms pakai RPDO; ubah batas arus saat pergantian produk pakai SDO; peringatan panas berlebih pakai EMCY. Latihan: layanan mana yang wajib aktif paling awal untuk menghidupkan seluruh jaringan? Jawab: NMT.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 13E tidak melampaui sintesis penggunaan layanan komunikasi CANopen..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 13 menuju bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 13E berupa memakai satu jenis layanan saja untuk seluruh kebutuhan mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Berkas Deskripsi Perangkat (EDS) dan Profil Aplikasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Mengenali peran berkas EDS (CiA 306) dan profil perangkat standar untuk mempercepat integrasi multi-vendor.</p>

  <details>
  <summary><h3>A. Fungsi berkas Electronic Data Sheet (EDS) dalam integrasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A menguraikan standarisasi deskripsi Object Dictionary tanpa menulis definisi indeks secara manual (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu membaca isi dasar berkas teks EDS untuk mengimpor kemampuan perangkat ke PLC/master.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standarisasi deskripsi object dictionary tanpa menulis definisi indeks secara manual</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: memakai berkas EDS generik dari seri perangkat lama yang berbeda revisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format ini berkas .eds, bagian [deviceinfo], dan daftar objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Unduh berkas .eds resmi sesuai versi firmware perangkat. 2. Impor ke perangkat lunak konfigurasi CANopen master. 3. Cocokkan Vendor ID dan Product Code dengan perangkat fisik. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengimpor EDS, integrator langsung melihat nama variabel, tipe data, nilai min/max, dan opsi pemetaan PDO di layar konfigurasi. Latihan: mengapa versi firmware harus cocok dengan berkas EDS? Jawab: agar tidak ada ketidaksesuaian indeks baru atau yang dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 14A terbatas pada pengantar berkas konfigurasi EDS tingkat pengguna..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 13 menuju 14b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 14A adalah memakai berkas EDS generik dari seri perangkat lama yang berbeda revisi.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi parameter PDO Mapping dari berkas EDS</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B menguraikan validasi hak akses (RO, RW) dan tanda PDO-mappable di dalam EDS (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 14B: menentukan variabel mana yang masuk ke TPDO1–TPDO4 sesuai kebutuhan kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi hak akses (ro, rw) dan tanda pdo-mappable di dalam eds</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: mencoba memetakan parameter yang berstatus hanya baca via SDO ke PDO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut accesstype, pdomapping=1, dan entri mapping 32-bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek atribut PDOMapping=1 pada variabel target di EDS. 2. Susun urutan byte mapping (indeks+sub-indeks+panjang bit). 3. Uji pembacaan hasil mapping saat simpul masuk Operational. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah variabel string nama produk tidak memiliki izin PDOMapping=1 karena terlalu panjang sehingga hanya dapat dibaca lewat SDO. Latihan: informasi apa di entri mapping 32-bit selain indeks dan sub-indeks? Jawab: panjang data dalam bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B berhenti pada praktik mapping PDO memakai panduan EDS..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14a ke 14c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 14B: mencoba memetakan parameter yang berstatus hanya baca via SDO ke PDO.</p>
  </details>
  <details>
  <summary><h3>C. Gambaran ringkas profil I/O generik (CiA 401)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C menguraikan interoperabilitas modul I/O terdistribusi lintas pabrikan (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat memetakan modul input/output digital dan analog standar di rentang indeks 0x6000.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interoperabilitas modul i/o terdistribusi lintas pabrikan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: menganggap semua vendor memetakan kanal analog tanpa memeriksa skala bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>0x6000 (digital input), 0x6200 (digital output), 0x6401 (analog input).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan blok I/O sesuai profil CiA 401. 2. Akses masukan sensor biner di 0x6000 dan keluaran katup di 0x6200. 3. Manfaatkan polaritas dan filter bawaan profil jika tersedia. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua modul I/O dari vendor berbeda tetap memakai indeks 0x6000 sub-indeks 0x01 untuk membaca 8 bit input pertama. Latihan: indeks berapa untuk menulis keluaran digital standar CiA 401? Jawab: 0x6200.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 14C khusus membedah pengantar singkat profil I/O CiA 401..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 14b ke 14d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 14C berupa menganggap semua vendor memetakan kanal analog tanpa memeriksa skala bit.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran ringkas profil penggerak gerak (CiA 402)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D menguraikan urutan aman menyalakan drive motor: Shutdown → Switch On → Enable Operation (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 14D adalah mengenal fungsi dasar Controlword (0x6040), Statusword (0x6041), dan mode operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan aman menyalakan drive motor: shutdown → switch on → enable operation</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: mengabaikan state machine drive dan mengira satu bit start langsung memutar motor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Controlword 0x6040, statusword 0x6041, dan mode of operation 0x6060.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bit fault di Statusword 0x6041. 2. Tulis urutan bit Controlword 0x6040 (0x06 → 0x07 → 0x0F). 3. Baca posisi/kecepatan aktual sesuai mode yang dipilih di 0x6060. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengirim 0x0F langsung dari kondisi awal tanpa melewati transisi 0x06 dan 0x07 tidak akan mengaktifkan motor sesuai state machine CiA 402. Latihan: indeks mana yang menyimpan nilai Controlword? Jawab: 0x6040.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 14D: ikhtisar profil penggerak CiA 402 tanpa tuning servo PID..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14c ke 14e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 14D yaitu mengabaikan state machine drive dan mengira satu bit start langsung memutar motor.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi matriks komunikasi dan pengendalian versi konfigurasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E menguraikan ketertelusuran perubahan parameter saat pergantian komponen di lapangan (rujukan CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 14E: menyimpan berkas DCF/EDS, tabel Node-ID, dan peta ID agar mudah dirawat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketertelusuran perubahan parameter saat pergantian komponen di lapangan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai CAN in Automation, 2011 — CiA 301 v4.2.0</li>
    <li>Pencegahan kesalahan lapangan: tidak menyimpan salinan parameter drive sebelum penggantian unit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Device configuration file (.dcf), tabel node-id, dan log revisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arsipkan file EDS asli bersama file konfigurasi aktif (.dcf). 2. Cantumkan Node-ID, baudrate, dan posisi resistor terminasi pada diagram panel. 3. Perbarui arsip setiap kali ada perubahan mapping PDO. (CAN in Automation, 2011 — CiA 301 v4.2.0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat teknisi mengganti drive rusak 2 tahun kemudian, arsip .dcf memungkinkan pengaturan ulang parameter lengkap dalam hitungan menit. Latihan: apa perbedaan utama berkas EDS dan DCF? Jawab: EDS adalah templat kemampuan perangkat, DCF berisi nilai konfigurasi aktual untuk instalasi tertentu.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 14E tidak melampaui praktik dokumentasi sistem bus internal..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 14 menuju bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 14E berupa tidak menyimpan salinan parameter drive sebelum penggantian unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Arsitektur Gateway Antar-Bus: Jembatan CAN ke Ethernet dan LIN</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur penghubung antar-segmen bus berbeda kecepatan dan protokol di batas mesin.</p>

  <details>
  <summary><h3>A. Peran gateway CAN ↔ LIN sebagai pengendali sub-bus lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A menguraikan fungsi penyangga (buffer) dan penerjemahan kecepatan 19,2 kbps ke 500 kbps (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merancang pemetaan sinyal antara pesan siklik LIN dan frame event/PDO CAN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi penyangga (buffer) dan penerjemahan kecepatan 19,2 kbps ke 500 kbps</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: lupa mengirimkan tanda data basi (stale flag) saat satu simpul LIN putus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pemetaan sinyal, frekuensi polling, dan status kualitas data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan gateway sebagai simpul CAN di satu sisi dan Master LIN di sisi lain. 2. Salin data sensor LIN ke memori lokal gateway lalu kirim ke CAN bila berubah atau periodik. 3. Laporkan status timeout Slave LIN sebagai bendera error di CAN. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Status 4 lampu indikator panel dan 2 sensor suhu dibaca gateway lewat LIN setiap 100 ms lalu diringkas dalam 1 frame CAN berukuran 4 byte. Latihan: mengapa gateway tidak meneruskan frame LIN mentah langsung ke bus CAN? Jawab: struktur frame, kecepatan, dan mekanisme error keduanya berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A terbatas pada arsitektur dasar jembatan CAN–LIN pada mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 14 menuju 15b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 15A adalah lupa mengirimkan tanda data basi (stale flag) saat satu simpul LIN putus.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur gateway CAN ↔ Ethernet tanpa membahas detail PROFINET/Modbus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B menguraikan isolasi domain trafik agar beban jaringan luar tidak mengganggu determinisme CAN (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 15B: memahami pemetaan frame internal mesin ke antarmuka data luar (HMI/MES/logging).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi domain trafik agar beban jaringan luar tidak mengganggu determinisme can</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: membuka akses tulis mentah ke ID darurat CAN langsung dari jaringan luar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona internal ot (can), buffer memori gateway, dan batas laju publikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan antarmuka fisik CAN dan Ethernet melalui CPU gateway. 2. Hanya teruskan data ringkas yang dibutuhkan sistem atas (mis. laju produksi, alarm). 3. Jaga arah perintah luar agar selalu divalidasi logika keselamatan lokal. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gateway merangkum 200 frame/detik dari bus CAN internal menjadi pembaruan telemetri 1 kali/detik menuju server pencatatan pabrik. Latihan: mengapa antarmuka Ethernet pabrik tidak dihubungkan tanpa penyaringan ke data kontrol cepat CAN? Jawab: mencegah lonjakan latensi dan risiko gangguan keamanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B berhenti pada konsep arsitektur gateway batas mesin tanpa protokol PROFINET/EtherNet-IP (Buku 20)..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15a ke 15c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 15B: membuka akses tulis mentah ke ID darurat CAN langsung dari jaringan luar.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan tabel translasi, pembesaran skala, dan pembatasan laju</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C menguraikan pencegahan banjir trafik dari bus cepat ke bus lambat (rate limiting) (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat menyusun tabel pemetaan sinyal antar-bus beserta satuan SI dan batas validitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan banjir trafik dari bus cepat ke bus lambat (rate limiting)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: meneruskan nilai mentah tanpa satuan atau dokumentasi offset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala, offset, nilai default aman, dan batas laju (hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan sumber ID/byte, target tag, tipe data, dan satuan. 2. Terapkan decimation atau rate-limiting bila meneruskan sinyal cepat ke kanal lambat. 3. Definisikan nilai aman ketika komunikasi salah satu sisi terputus. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data torsi yang hadir setiap 2 ms di CAN dirata-ratakan tiap 100 ms sebelum diteruskan ke pencatat log HMI. Latihan: apa tujuan menerapkan decimation pada gateway? Jawab: mencegah kejenuhan bandwidth di sisi tujuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 15C khusus membedah desain tabel translasi data pada gateway..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 15b ke 15d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 15C berupa meneruskan nilai mentah tanpa satuan atau dokumentasi offset.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen kegagalan komunikasi dan sinyal watchdog lintas-bus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D menguraikan penghentian terkendali (fail-safe) ketika jembatan data berhenti berdenyut (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 15D adalah merancang mekanisme deteksi putus tautan di kedua sisi gateway menggunakan watchdog.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghentian terkendali (fail-safe) ketika jembatan data berhenti berdenyut</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: membiarkan aktuator tetap memegang perintah terakhir saat gateway mati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rolling counter (0–15), watchdog timeout, dan status fallback.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisipkan penghitung berputar (rolling counter) pada pesan penting lintas-bus. 2. Penerima memastikan counter terus bertambah dalam jendela timeout. 3. Bila counter beku, nyatakan tautan gagal dan aktifkan kondisi aman. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski kabel Ethernet terhubung secara fisik, aplikasi logging yang hang terdeteksi cepat karena nilai rolling counter berhenti berubah selama >1 detik. Latihan: apa keunggulan rolling counter dibanding sekadar memeriksa status link LED? Jawab: mendeteksi macetnya perangkat lunak meski kabel fisik tersambung.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 15D: mekanisme pengawasan keandalan lintas-bus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15c ke 15e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 15D yaitu membiarkan aktuator tetap memegang perintah terakhir saat gateway mati.</p>
  </details>
  <details>
  <summary><h3>E. Latensi end-to-end melalui penyangga gateway</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E menguraikan estimasi tunda akuisisi, pemrosesan buffer, antrean kirim, dan propagasi (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 15E: menjumlahkan seluruh komponen tunda dari pengirim asal hingga penerima akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi tunda akuisisi, pemrosesan buffer, antrean kirim, dan propagasi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: memasang jalur tombol darurat fisik (E-stop) melewati gateway jaringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_total = t_bus1 + t_gw_proc + t_queue + t_bus2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur atau perkirakan waktu tunggu tiap segmen (bus 1, proses gateway, bus 2). 2. Tambahkan margin jitter worst-case. 3. Pastikan fungsi yang melewati gateway bukan interlock keselamatan ultra-cepat. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal dari sensor LIN (siklus 50 ms) → proses gateway (5 ms) → tunggu slot CAN (1 ms) menghasilkan latensi terburuk sekitar 56 ms. Latihan: di komponen mana latensi terbesar berada pada contoh tersebut? Jawab: siklus jadwal sub-bus LIN (50 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 15E tidak melampaui perhitungan anggaran latensi lintas-bus..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 15 menuju bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 15E berupa memasang jalur tombol darurat fisik (E-stop) melewati gateway jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnostik Bus Lapangan: Osiloskop, CAN Analyzer, dan Beban Bus</h2></summary>
<p><strong>Catatan:</strong> Memberikan alur kerja praktis mendiagnosis kerusakan bus menggunakan multimeter, osiloskop diferensial, dan perangkat lunak pemantau.</p>

  <details>
  <summary><h3>A. Pemeriksaan awal pasif: resistansi, kontinuitas, dan tegangan diam</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A menguraikan deteksi dini kabel putus, hubung singkat ke daya/ground, dan salah terminasi (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menjalankan checklist 3 langkah cepat sebelum menghubungkan alat ukur canggih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi dini kabel putus, hubung singkat ke daya/ground, dan salah terminasi</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: menghabiskan waktu membaca log protokol padahal kabel fisik terputus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_diff (60 ω), v_canh/v_canl diam (~2,5 v), dan cek hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan daya, ukur R antara CAN_H dan CAN_L (normal 58–62 Ω). 2. Nyalakan daya, ukur V_CANH dan V_CANL ke GND (normal ~2,5 V). 3. Catat penyimpangan drastis seperti 0 V atau mendekati V_BAT. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bacaan 120 Ω saat daya mati langsung menunjuk satu resistor terminasi hilang atau kabel utama terputus di tengah jalur. Latihan: berapa resistansi normal CAN_H ke CAN_L pada bus berujung dua resistor 120 Ω? Jawab: sekitar 60 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A terbatas pada pemeriksaan pasif lapangan tingkat teknisi..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 15 menuju 16b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 16A adalah menghabiskan waktu membaca log protokol padahal kabel fisik terputus.</p>
  </details>
  <details>
  <summary><h3>B. Membaca bentuk gelombang diferensial dengan osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B menguraikan pengamatan kanal A (CAN_H), kanal B (CAN_L), dan fungsi math (A − B) (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 16B: mengidentifikasi cacat sinyal fisik seperti ringing, tepi lambat, dan ketimpangan tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan kanal a (can_h), kanal b (can_l), dan fungsi math (a − b)</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: menggunakan klip ground probe terlalu panjang yang menambah derau palsu pada layar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overshoot/ringing, waktu naik t_r, dan amplitudo v_diff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan probe di titik paling jauh dari ujung maupun di simpul bermasalah. 2. Aktifkan mode math V_CANH − V_CANL untuk membuang derau mode umum. 3. Bandingkan kejernihan bit dengan pola ideal kotak bersih. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pantulan sinyal tajam pada tepi naik menandakan stub terlalu panjang atau resistor terminasi kurang; tepi miring lambat menandakan kapasitansi kabel berlebih. Latihan: apa fungsi menampilkan saluran matematis CAN_H − CAN_L? Jawab: melihat sinyal diferensial murni seperti yang dibaca transceiver.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B berhenti pada interpretasi gelombang dasar tanpa pengujian sertifikasi EMC laboratorium..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16a ke 16c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 16B: menggunakan klip ground probe terlalu panjang yang menambah derau palsu pada layar.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan CAN Analyzer untuk memantau ID, periode, dan error frame</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C menguraikan pengukuran frekuensi aktual frame, deteksi ID duplikat, dan penghitung Error Frame (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat merekam lalu lintas bus (trace) dan menyaring pesan bermasalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran frekuensi aktual frame, deteksi id duplikat, dan penghitung error frame</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menghubungkan analyzer dengan baudrate salah dalam mode aktif hingga memicu error frame</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus trace (.asc/.blf), delta time δt, dan laju error frame/detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan analyzer dalam mode Listen-Only saat menyelidiki bus aktif. 2. Rekam log selama kondisi normal maupun saat gejala gangguan muncul. 3. Urutkan filter berdasarkan error frame dan ID dengan Δt tidak stabil. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mode Listen-Only mencegah analyzer memengaruhi ACK atau ikut menyuntikkan error ke bus yang sedang diinspeksi. Latihan: mengapa mode Listen-Only dianjurkan untuk pemantauan awal? Jawab: agar alat ukur tidak mengubah perilaku fisik maupun logika bus aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 16C khusus membedah penggunaan perangkat pemantau logika CAN lapangan..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 16b ke 16d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 16C berupa menghubungkan analyzer dengan baudrate salah dalam mode aktif hingga memicu error frame.</p>
  </details>
  <details>
  <summary><h3>D. Analisis pola beban bus (bus load) dan lonjakan trafik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D menguraikan identifikasi kontributor utama trafik serta celah bebas untuk alarm (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 16D adalah mengevaluasi grafik utilisasi bus sepanjang siklus kerja penuh mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kontributor utama trafik serta celah bebas untuk alarm</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menilai bus sehat hanya dari pembacaan beban ketika mesin berhenti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus load rata-rata, bus load puncak, dan daftar top-talker id.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau bus load saat mesin diam, mulai jalan, dan beban puncak. 2. Identifikasi 3 ID pengirim paling sering. 3. Kurangi frekuensi kirim pesan tidak kritis bila puncak melampaui 70%. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin bekerja stabil saat diam (30%), namun melonjak ke 85% saat mode kalibrasi karena satu modul memancarkan log diagnostik terus-menerus. Latihan: langkah paling cepat menurunkan bus load tanpa menaikkan baudrate? Jawab: memperpanjang periode pesan non-kritis atau mematikan log berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 16D: optimasi pemakaian kapasitas bus berdasarkan data lapangan..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16c ke 16e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 16D yaitu menilai bus sehat hanya dari pembacaan beban ketika mesin berhenti.</p>
  </details>
  <details>
  <summary><h3>E. Alur sistematis troubleshooting dari gejala menuju akar masalah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E menguraikan isolasi bertahap dengan teknik bagi-dua (split-half) pada bus panjang (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 16E: menggabungkan hasil multimeter, osiloskop, dan trace analyzer dalam satu pohon keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi bertahap dengan teknik bagi-dua (split-half) pada bus panjang</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengganti beberapa komponen sekaligus sehingga akar masalah asli tidak pernah diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon diagnosis, pemisahan segmen, dan catatan hasil uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi daya dan terminasi 60 Ω. 2. Jika sinyal buruk, lepas separuh segmen untuk melokalisasi modul atau kabel rusak. 3. Rekam ulang log sesudah perbaikan untuk membuktikan nol error frame selama uji jalan. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan teknik split-half pada 16 modul, teknisi cukup melakukan sekitar 4 kali pemisahan (log₂16) untuk menemukan tepat satu modul yang merusak bus. Latihan: apa bukti penutup bahwa perbaikan bus berhasil? Jawab: gelombang bersih, resistansi ~60 Ω, dan nol error frame selama siklus penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 16E tidak melampaui prosedur sistematis troubleshooting bus internal..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 16 menuju bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 16E berupa mengganti beberapa komponen sekaligus sehingga akar masalah asli tidak pernah diketahui.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keandalan Kabel, Proteksi EMC, dan Praktik Pemasangan di Panel Mesin</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik perutean kabel di lingkungan mesin bergetar, pemisahan dari jalur daya motor, dan pemeliharaan jangka panjang.</p>

  <details>
  <summary><h3>A. Pemisahan jalur kabel bus dari kabel daya motor dan inverter VFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A menguraikan pencegahan kopling kapasitif dan induktif dari saluran tegangan tinggi/berfrekuensi PWM (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu menentukan jarak pisah minimum dan aturan perlintasan tegak lurus 90°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencegahan kopling kapasitif dan induktif dari saluran tegangan tinggi/berfrekuensi pwm</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: mengikat kabel bus CAN sejajar erat bersama kabel output VFD dengan cable tie</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pisah ≥ 15–20 cm, persilangan 90°, dan ducting terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan kabel CAN/LIN pada saluran kabel sinyal tersendiri. 2. Jaga jarak sejajar minimal 15–20 cm dari kabel motor VFD. 3. Jika terpaksa bersilangan, buat sudut tegak lurus 90°. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan kabel CAN keluar dari trunking daya 3-fasa inverter langsung menghilangkan lonjakan CRC Error yang sebelumnya muncul tiap motor berakselerasi. Latihan: sudut persilangan berapa yang paling meminimalkan induksi antar kabel? Jawab: 90° (tegak lurus).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A terbatas pada praktik pemasangan fisik di kabinet dan rangka mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 16 menuju 17b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 17A adalah mengikat kabel bus CAN sejajar erat bersama kabel output VFD dengan cable tie.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan shield (anyaman pelindung) dan pencegahan ground loop</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B menguraikan kapan shield ditanahkan satu titik atau melalui sambungan koaksial 360° (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 17B: menerapkan terminasi shield secara benar agar efektif meredam gangguan RF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan shield ditanahkan satu titik atau melalui sambungan koaksial 360°</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: membiarkan kedua ujung shield mengambang tanpa terhubung sama sekali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anyaman pelindung (braid shield), ground loop, dan klem 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kabel twisted-pair dengan pelindung foil/anyaman untuk jalur bising. 2. Hindari kawat kuncir (pigtail) panjang saat menghubungkan shield ke pelat bumi. 3. Pastikan kesinambungan shield tidak menciptakan loop arus tanah besar. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemakaian klem EMC 360° pada dinding panel memberikan jalur impedansi rendah bagi derau frekuensi tinggi tanpa mengorbankan integritas sinyal. Latihan: mengapa kawat pigtail panjang pada shield kurang efektif untuk derau frekuensi tinggi? Jawab: induktansi kawat pigtail menghalangi pembuangan derau RF.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B berhenti pada praktik grounding shield bus internal mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17a ke 17c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 17B: membiarkan kedua ujung shield mengambang tanpa terhubung sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan mekanis kabel bergerak (drag chain) dan radius tekuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C menguraikan batas radius tekuk minimum guna mencegah putusnya helai tembaga mikro (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat memilih kabel fleksibel khusus rantai kabel untuk sumbu mesin yang terus bergerak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas radius tekuk minimum guna mencegah putusnya helai tembaga mikro</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: memasang kabel PVC statis di dalam rantai kabel berkecepatan tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Continuous flex rating, minimum bend radius, dan strain relief.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kabel standar fleksibel kontinu di dalam drag chain. 2. Patuhi radius tekuk minimum (umumnya ≥ 7,5–10× diameter kabel). 3. Pasang penjepit beban (strain relief) di kedua ujung jalur gerak. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kabel kaku instalasi diam yang dipasang pada lengan penarik cepat patah serabut setelah beberapa puluh ribu siklus dan memicu error intermiten. Latihan: apa fungsi strain relief pada ujung konektor gerak? Jawab: mencegah gaya tarik langsung membebani sambungan pin konektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 17C khusus membedah keandalan mekanis pengkabelan bus pada mesin dinamis..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 17b ke 17d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 17C berupa memasang kabel PVC statis di dalam rantai kabel berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi lingkungan panel: debu, minyak, getaran, dan kelas IP</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D menguraikan penggunaan konektor M12 berulir (IP67) dibanding terminal jepit longgar (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 17D adalah menyesuaikan jenis konektor dan penguncian terhadap lingkungan kerja pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan konektor m12 berulir (ip67) dibanding terminal jepit longgar</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: membiarkan konektor DB9 tanpa sekrup pengunci pada panel yang bergetar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks proteksi ip65/ip67, kunci ulir/sekrup, dan pelapisan tahan minyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi paparan cairan pendingin, debu konduktif, dan getaran mesin. 2. Pilih konektor terkunci (ulir M12 atau DB9 bersekrup) pada area gerak. 3. Periksa kekencangan terminasi pada jadwal pemeliharaan berkala. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terminal jepit biasa di dekat mesin bubut rentan melonggar akibat getaran; menggantinya dengan konektor M12 tahan minyak menekan gangguan kontak hingga nol. Latihan: mengapa konektor sekrup/ulir wajib pada mesin bergetar? Jawab: mencegah kontak intermiten akibat lepasnya penguncian mekanis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 17D: keamanan mekanis-lingkungan instalasi bus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17c ke 17e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 17D yaitu membiarkan konektor DB9 tanpa sekrup pengunci pada panel yang bergetar.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal pemeriksaan preventif dan catatan baseline bus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E menguraikan dokumentasi nilai R_diff, tangkapan osiloskop, bus load, dan error counter tahunan (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 17E: mencatat parameter baseline bus sehat untuk mempercepat deteksi dini degradasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumentasi nilai r_diff, tangkapan osiloskop, bus load, dan error counter tahunan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: baru memeriksa kondisi fisik kabel setelah mesin mengalami downtime produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline report, jadwal pm, dan perbandingan tren error.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan data kondisi awal saat komisioning selesai (FAT/SAT). 2. Lakukan pemeriksaan ulang tahunan pada kabel bergerak dan nilai error counter. 3. Bandingkan tren kenaikan error untuk mengganti kabel sebelum benar-benar putus. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pencatatan baseline menunjukkan bus load awal 38% dan TEC = 0; kenaikan perlahan REC pada satu sumbu mengindikasikan mulai rusaknya kabel drag chain. Latihan: waktu terbaik membuat data baseline jaringan mesin? Jawab: saat komisioning awal (FAT/SAT) ketika seluruh modul sehat.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 17E tidak melampaui pemeliharaan preventif dasar bus internal mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab 17 menuju bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 17E berupa baru memeriksa kondisi fisik kabel setelah mesin mengalami downtime produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Integrasi CAN, LIN, dan Gateway pada Mesin Pengemas Otomatis</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh konsep Buku 53 ke dalam rancangan nyata satu mesin pengemas dengan pembagian segmen CAN, LIN, gateway, dan prosedur uji.</p>

  <details>
  <summary><h3>A. Pemetaan kebutuhan simpul dan pembagian zona bus mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A menguraikan alokasi 6 simpul cepat ke CAN 500 kbps dan 8 simpul lambat ke LIN 19,2 kbps (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembelajar mampu merancang arsitektur hibrida CAN klasik + sub-bus LIN untuk 14 simpul mesin pengemas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi 6 simpul cepat ke can 500 kbps dan 8 simpul lambat ke lin 19,2 kbps</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: mencampur semua 14 modul ke satu segmen tanpa memisahkan fungsi kritis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Node-id can (1–6), id lin (0x01–0x08), dan satu gateway sentral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan 2 servo pengumpan, 2 pengontrol suhu seal, 1 encoder, dan 1 PLC gateway di CAN 500 kbps. 2. Kelompokkan 4 indikator stacklight/tombol dan 4 kipas/sensor pintu ke LIN 19,2 kbps. 3. Gambar skema topologi linear beserta lokasi dua resistor 120 Ω. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembagian dua tingkat mengurangi kepadatan kabel di pintu panel sekaligus memangkas biaya perangkat keras hingga ratusan dolar dibanding memasang CAN pada seluruh 14 simpul. Latihan: di mana posisi terbaik resistor terminasi 120 Ω pada segmen CAN ini? Jawab: satu di PLC gateway dan satu di modul ujung paling jauh.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A terbatas pada rancangan arsitektur studi kasus tingkat mesin pengemas..</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti bab 17 menuju 18b.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan umum di 18A adalah mencampur semua 14 modul ke satu segmen tanpa memisahkan fungsi kritis.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan matriks pesan CAN, jadwal LIN, dan anggaran bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B menguraikan alokasi prioritas COB-ID, periode TPDO/RPDO, dan slot waktu LIN (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Target 18B: memverifikasi total beban bus CAN ≤ 50% dan siklus lengkap jadwal LIN = 100 ms.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi prioritas cob-id, periode tpdo/rpdo, dan slot waktu lin</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: melupakan perhitungan cadangan alarm saat menyusun anggaran bandwidth</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran bps can, slot lin 10 ms, dan cadangan margin 40%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun prioritas ID: EMCY (0x080+ID), SYNC (0x080), servo PDO (0x180–0x200+ID), suhu (0x280+ID). 2. Hitung beban total CAN worst-case dengan faktor stuffing. 3. Buat Schedule Table LIN 10 slot × 10 ms untuk seluruh sensor/indikator pintu. (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 6 node CAN pada 500 kbps, total lalu lintas siklik (135 bit/frame) mencapai ~195 kbps (39% beban), menyisakan 61% cadangan aman untuk SDO dan alarm. Latihan: berapa slot waktu tersedia dalam satu siklus 100 ms LIN jika tiap slot 10 ms? Jawab: 10 slot.</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B berhenti pada perhitungan matriks dan anggaran kapasitas studi kasus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18a ke 18c.</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah langkah pada 18B: melupakan perhitungan cadangan alarm saat menyusun anggaran bandwidth.</p>
  </details>
  <details>
  <summary><h3>C. Desain pemetaan sinyal gateway dan status fail-safe</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C menguraikan pembungkusan status 8 simpul LIN ke satu frame ringkasan CAN ditambah bit timeout (rujukan ISO 17987-1:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca dapat mendefinisikan translasi data LIN → CAN beserta penanda kesehatan komunikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembungkusan status 8 simpul lin ke satu frame ringkasan can ditambah bit timeout</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 17987-1:2016</li>
    <li>Pencegahan kesalahan lapangan: mengirim setiap status biner 1-bit sebagai satu frame CAN terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frame ringkasan 0x301, bitmask status pintu, dan rolling counter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan 4 status pintu dan 4 alarm kipas menjadi 2 byte bitmask pada frame CAN 0x301. 2. Tambahkan 1 byte rolling counter untuk pengawasan hidup gateway. 3. Tetapkan perilaku aman (berhenti terkendali) bila pintu terbuka atau LIN timeout. (ISO 17987-1:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengendali utama hanya menerima 1 frame 0x301 tiap 100 ms untuk memantau seluruh subsistem pintu dan pendingin secara efisien. Latihan: mengapa bitmask 1 byte cocok untuk 4 status biner pintu dan 4 status kipas? Jawab: tiap status hanya butuh 1 bit sehingga hemat ruang payload.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian 18C khusus membedah integrasi gateway internal studi kasus mesin..</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 18b ke 18d.</p>
  <h4>Kesalahan umum</h4>
  <p>Titik rawan 18C berupa mengirim setiap status biner 1-bit sebagai satu frame CAN terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur uji terima pabrik (FAT) komunikasi internal mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D menguraikan checklist komprehensif: ohmmeter 60 Ω, osiloskop, beban bus, cabut kabel, dan pemulihan (rujukan ISO 11898-2:2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Capaian inti 18D adalah menjalankan uji fungsional, pengukuran fisik, dan injeksi kesalahan sebelum pengiriman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist komprehensif: ohmmeter 60 ω, osiloskop, beban bus, cabut kabel, dan pemulihan</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-2:2016</li>
    <li>Pencegahan kesalahan lapangan: menyatakan FAT lulus hanya karena mesin dapat menyala tanpa uji gangguan kabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria lulus fat, log trace 1 jam, dan bukti nol error frame.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur resistansi terminasi (~60 Ω) dan tegangan diam (~2,5 V). 2. Uji beban bus penuh selama minimal 1 jam dengan target nol error frame. 3. Lakukan uji cabut satu konektor untuk membuktikan sistem masuk safe state sesuai rancangan. (ISO 11898-2:2016).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama uji FAT 1 jam pada mesin pengemas, osiloskop menunjukkan V_diff ≈ 2,0 V bersih, beban bus 39%, dan simulasi cabut sensor pintu memicu alarm dalam <150 ms. Latihan: mengapa uji injeksi error (cabut kabel) wajib saat FAT? Jawab: membuktikan logika fail-safe benar-benar bekerja sebelum dipakai produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bahasan 18D: verifikasi lapangan dan penerimaan akhir studi kasus..</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18c ke 18e.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesilapan khas 18D yaitu menyatakan FAT lulus hanya karena mesin dapat menyala tanpa uji gangguan kabel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas cakupan dan transisi ke Buku 54 (HMI Mesin)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E menguraikan pengiriman ringkasan status, alarm, dan performa bus internal ke layar HMI mesin (rujukan ISO 11898-1:2015).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Fokus kompetensi 18E: menegaskan batas selesai integrasi bus internal dan menyambungkan data ke antarmuka operator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengiriman ringkasan status, alarm, dan performa bus internal ke layar hmi mesin</li>
    <li>Prosedur kerja berurutan dan parameter praktis sesuai ISO 11898-1:2015</li>
    <li>Pencegahan kesalahan lapangan: menumpuk rancangan tata letak layar HMI dan alarm ISA-18.2 ke dalam spesifikasi bus internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tautan ke buku 54 (hmi & panel operator) dan buku 20 (jaringan pabrik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi seluruh dokumentasi EDS/DCF, matriks ID, dan laporan FAT telah diarsipkan. 2. Ekspos tag status utama (OK, Warning, Bus-Off, pintu terbuka) ke antarmuka HMI mesin (Buku 54). 3. Serahkan koneksi level plant/Ethernet ke rumpun PLC & SCADA (Buku 20). (ISO 11898-1:2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Buku 54, bit status error CAN dan LIN yang disusun di sini divisualisasikan pada stacklight dan layar HMI mini 7 inci agar operator langsung mengetahui lokasi gangguan. Latihan: buku mana yang membahas antarmuka operator, tombol, dan alarm mesin? Jawab: Buku 54.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus 18E tidak melampaui penutup sintesis Buku 53 menuju Buku 54 (HMI Mesin) dan pembeda terhadap Buku 20..</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh buku 53.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari jebakan pada 18E berupa menumpuk rancangan tata letak layar HMI dan alarm ISA-18.2 ke dalam spesifikasi bus internal.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>ISO. (2015). <em>ISO 11898-1:2015 — Road vehicles: Controller area network (CAN) — Part 1: Data link layer and physical signalling</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/63648/9b3b0d6d75704faa9f9ea8db99aa9c91/ISO-11898-1-2015.pdf">https://cdn.standards.iteh.ai/samples/63648/9b3b0d6d75704faa9f9ea8db99aa9c91/ISO-11898-1-2015.pdf</a></li>
  <li>ISO. (2016). <em>ISO 11898-2:2016 — Road vehicles: Controller area network (CAN) — Part 2: High-speed medium access unit</em>. International Organization for Standardization. <a href="https://www.scribd.com/document/751432815/ISO-11898-2-2016">https://www.scribd.com/document/751432815/ISO-11898-2-2016</a></li>
  <li>ISO. (2016). <em>ISO 17987-1:2016 — Road vehicles: Local Interconnect Network (LIN) — Part 1: General information and use case definition</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/61222/3d7b3cb42e9e4a0e9f295dbf75bddc69/ISO-17987-1-2016.pdf">https://cdn.standards.iteh.ai/samples/61222/3d7b3cb42e9e4a0e9f295dbf75bddc69/ISO-17987-1-2016.pdf</a></li>
  <li>CAN in Automation (CiA). (2011). <em>CiA 301 Version 4.2.0: CANopen application layer and communication profile</em>. CAN in Automation e.V. <a href="https://www.can-cia.org/cia-groups/technical-documents">https://www.can-cia.org/cia-groups/technical-documents</a></li>
</ul>
