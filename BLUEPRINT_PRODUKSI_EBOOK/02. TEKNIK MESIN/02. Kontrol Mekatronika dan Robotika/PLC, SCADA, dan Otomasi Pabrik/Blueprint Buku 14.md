<h1>Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</h1>
<h2>Daftar Bab Buku 14</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas arsitektur perangkat keras internal PLC: CPU dan peta memori (sistem, program, data, retentif vs non-retentif), catu daya (PSU) dan anggaran daya, rak/backplane, modul komunikasi dan remote I/O, unit input/output digital (DI/DO: sinking/sourcing, relai/transistor/triac, proteksi beban induktif), unit input/output analog (AI/AO: resolusi bit, penskalaan, mitigasi derau), siklus pemindaian (scan cycle) dan waktu respons terburuk, sistem pengalamatan I/O dan pencegahan overlap memori, perbandingan PLC kompak vs modular, kriteria seleksi PLC, instalasi panel dan pengawatan dasar, keamanan fisik/OT dasar (NIST SP 800-82 Rev. 3), serta pemeliharaan dan diagnosis gangguan perangkat keras. TIDAK membahas hierarki ISA-95/MES/ERP secara menyeluruh (milik Buku 13), tidak membahas pemrograman Ladder, FBD, SFC, atau ST (milik Buku 15 dst.), tidak membahas fisika sensor dan aktuator secara detail (milik rumpun Sensor dan Aktuator), dan tidak membahas desain panel listrik tegangan menengah lengkap.</p>
<h2>Daftar Rujukan Utama</h2>
<ol>
  <li><strong>Bolton (2015):</strong> Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier. ISBN 978-0-12-802929-9. <a href="https://shop.elsevier.com/books/programmable-logic-controllers/bolton/978-0-12-802929-9">Elsevier</a>.</li>
  <li><strong>Groover (2019):</strong> Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (ed. ke-5). Pearson Education. ISBN 978-0-13-460546-3. <a href="https://books.google.co.id/books?id=utzSswEACAAJ">Google Books</a>.</li>
  <li><strong>IEC 61131-3:2025:</strong> International Electrotechnical Commission. (2025). <em>IEC 61131-3:2025 - Programmable controllers - Part 3: Programming languages</em> (ed. ke-4). IEC. <a href="https://webstore.iec.ch/en/publication/68533">IEC Webstore</a>.</li>
  <li><strong>ANSI/ISA-95.00.01-2025:</strong> International Society of Automation. (2025). <em>ANSI/ISA-95.00.01-2025 (IEC 62264-1 Mod): Enterprise-Control System Integration - Part 1: Models and Terminology</em>. ISA. <a href="https://blog.ansi.org/ansi/ansi-isa-95-00-01-2025-enterprise-control-system/">Ringkasan ANSI</a>.</li>
  <li><strong>NIST SP 800-82 Rev. 3 (2023):</strong> Stouffer, K., Pease, M., Tang, C., Zimmerman, T., Pillitteri, V., Lightman, S., Hahn, A., Saravia, S., Sherule, A., &amp; Thompson, M. (2023). <em>Guide to Operational Technology (OT) Security</em> (NIST SP 800-82 Rev. 3). National Institute of Standards and Technology. <a href="https://doi.org/10.6028/NIST.SP.800-82r3">DOI</a>.</li>
</ol>
<h2>Ikhtisar Bab</h2>
<ul>
  <li>Bab 1: Anatomi Umum PLC dan Kedudukan Buku 14 (6 subbab)</li>
  <li>Bab 2: CPU, Arsitektur Memori, dan Siklus Daya (5 subbab)</li>
  <li>Bab 3: Catu Daya, Rak, Backplane, dan Modul Komunikasi (5 subbab)</li>
  <li>Bab 4: Modul Input Digital (DI): Sinking, Sourcing, dan Isolasi (5 subbab)</li>
  <li>Bab 5: Modul Output Digital (DO): Relai, Transistor, dan Triac (5 subbab)</li>
  <li>Bab 6: Modul Input dan Output Analog (AI/AO): Resolusi dan Penskalaan (5 subbab)</li>
  <li>Bab 7: Siklus Pemindaian (Scan Cycle) PLC Secara Mendalam (5 subbab)</li>
  <li>Bab 8: Waktu Respons Total, Batas Pulsa, dan Kinerja Real-Time (5 subbab)</li>
  <li>Bab 9: Sistem Pengalamatan I/O dan Organisasi Data (5 subbab)</li>
  <li>Bab 10: PLC Kompak versus Modular dan Arsitektur Terdistribusi (5 subbab)</li>
  <li>Bab 11: Kriteria dan Prosedur Sistematis Pemilihan PLC (5 subbab)</li>
  <li>Bab 12: Instalasi Panel dan Pengawatan (Wiring) Dasar PLC (5 subbab)</li>
  <li>Bab 13: Proteksi Sirkuit, Keamanan Fisik, dan Pengantar Keamanan OT PLC (5 subbab)</li>
  <li>Bab 14: Pemeliharaan Perangkat Keras dan Cadangan Sistem PLC (5 subbab)</li>
  <li>Bab 15: Diagnosis Gangguan (Troubleshooting) Perangkat Keras PLC (5 subbab)</li>
  <li>Bab 16: Katalog Kesalahan Umum Perangkat Keras dan Keselamatan (5 subbab)</li>
  <li>Bab 17: Studi Kasus Terpadu: Desain Perangkat Keras PLC (5 subbab)</li>
  <li>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 15 (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Anatomi Umum PLC dan Kedudukan Buku 14</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini membuka isi perangkat keras PLC sebagai pengontrol mikroprosesor industri, membedakannya dari komputer kantor dan relai, serta menetapkan batas terhadap Buku 13 dan Buku 15.</p>

  <details>
  <summary><h3>A. Arsitektur blok dasar sebuah PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada arsitektur blok dasar sebuah plc dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi lima blok perangkat keras utama penyusun sebuah PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit pemroses pusat (CPU) dan memori</li>
    <li>Catu daya (power supply) teregulasi</li>
    <li>Modul input/output (DI/DO/AI/AO) dan rak/backplane</li>
    <li>Antarmuka komunikasi dan perangkat pemrogram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PLC adalah pengontrol berbasis mikroprosesor industri dengan memori terprogram untuk menjalankan logika, urutan, pewaktuan, pencacahan, dan aritmetika di lingkungan pabrik (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri jalur sinyal dari terminal input -> pengondisian/isolasi opto -> tabel citra input -> CPU -> tabel citra output -> driver output -> aktuator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stasiun pengemasan kecil menggunakan 1 PSU 24 VDC, 1 CPU, 1 modul 16 DI, 1 modul 16 DO, dan 1 port Ethernet. Latihan: sebutkan dua fungsi utama blok PSU pada PLC. Jawaban: menurunkan/menyearahkan tegangan AC ke DC teregulasi dan menyuplai daya backplane.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahasa pemrograman Ladder atau ST secara rinci (milik Buku 15 dst.).</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung dari Buku 13; membuka rincian CPU pada Bab 2. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan PLC dengan PC kantor biasa padahal PLC dirancang tahan derau EMI, suhu tinggi, dan eksekusi deterministik.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan PLC dengan mikrokontroler dan PC industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan plc dengan mikrokontroler dan pc industri dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih platform berdasarkan ketahanan lingkungan, kemudahan servis, dan dukungan siklus hidup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perlindungan isolasi optik dan catu daya pada PLC</li>
    <li>Kesiapan lingkungan pabrik (getaran, debu, rentang suhu)</li>
    <li>Kemudahan penggantian modul tanpa menyolder ulang</li>
    <li>Dukungan suku cadang 10-20 tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari papan mikrokontroler telanjang, PLC dikemas dengan casing industri, filter EMI, isolasi galvanis I/O, dan watchdog timer terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan empat parameter perbandingan: MTBF/lingkungan, kemudahan perawatan teknisi lapangan, sertifikasi keselamatan, dan biaya rekayasa total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prototipe laboratorium cukup memakai papan mikrokontroler, tetapi lini produksi 24/7 wajib memakai PLC agar dapat diservis cepat oleh teknisi shift. Latihan: sebutkan satu keunggulan PLC dibanding PC umum saat daya mendadak hilang. Jawaban: penyimpanan retentif cepat dan startup deterministik tanpa booting OS panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman Arduino atau Raspberry Pi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan pemilihan perangkat keras di Bab 11. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang papan elektronik hobi di panel pabrik untuk menggerakkan beban motor industri.</p>
  </details>

  <details>
  <summary><h3>C. Posisi PLC dalam hierarki ISA-95</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada posisi plc dalam hierarki isa-95 dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan perangkat keras PLC pada lapisan kontrol waktu-nyata Level 1/2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan PLC dengan sensor/aktuator Level 0</li>
    <li>Koneksi PLC ke HMI/SCADA Level 2</li>
    <li>Isolasi dari ERP Level 4</li>
    <li>Kewajiban otonomi lokal perangkat keras</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ANSI/ISA-95.00.01-2025, PLC bekerja pada lapisan kontrol yang menjamin respons deterministik langsung terhadap proses fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai batas kabel fisik (Level 0 ke terminal I/O) dan batas jaringan digital (port komunikasi CPU ke switch OT).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal limit switch masuk ke terminal `DI 0.0` (Level 0 -> Level 1), sementara status penghitung produksi dibaca HMI melalui Ethernet industri (Level 1 -> Level 2). Latihan: sebutkan buku yang membahas piramida ISA-95 secara penuh. Jawaban: Buku 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan panjang MES dan ERP (milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan konteks Buku 13 ke fokus perangkat keras Buku 14. Rujukan: ISA (2025), ANSI/ISA-95.00.01-2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan port pemrograman CPU PLC langsung ke jaringan Wi-Fi umum.</p>
  </details>

  <details>
  <summary><h3>D. Batas cakupan Buku 14 terhadap seri pemrograman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada batas cakupan buku 14 terhadap seri pemrograman dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan kajian perangkat keras PLC (Buku 14) dari pemrograman logika (Buku 15+).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 14: CPU, memori, DI/DO/AI/AO, scan cycle, addressing, seleksi, wiring dasar</li>
    <li>Buku 15 dst.: Ladder, FBD, SFC, ST sesuai IEC 61131-3</li>
    <li>Rumpun Sensor &amp; Aktuator: fisika transduser</li>
    <li>Tidak membahas desain panel listrik tegangan menengah lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman perangkat keras internal adalah prasyarat wajib agar pemrogram tidak menulis logika yang gagal akibat keterbatasan scan cycle atau salah wiring sinking/sourcing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar cek: bila persoalan terkait terminal, voltase, waktu respons, atau alamat memori, jawabannya ada di Buku 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kasus pulsa encoder terlewat karena lebih cepat dari scan cycle CPU adalah topik Buku 14, sedangkan menulis rumus hitung PID adalah topik Buku 15+ atau Teori Sistem Kendali. Latihan: ke buku mana kajian menulis Timer TON/TOF dirujuk? Jawaban: Buku 15 dan seterusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cara menulis rutin program kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin batas cakupan bagi seluruh Bab 2-18. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung belajar instruksi Ladder tanpa mengenal perbedaan memori retentif vs non-retentif.</p>
  </details>

  <details>
  <summary><h3>E. Ragam bentuk fisik: kompak, modular, dan berbasis rak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ragam bentuk fisik: kompak, modular, dan berbasis rak dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali variasi konstruksi mekanis PLC yang tersedia di pasar industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PLC kompak (all-in-one dalam satu bodi)</li>
    <li>PLC modular (CPU terpisah dengan modul ekspansi samping)</li>
    <li>PLC berbasis rak/backplane (kapasitas tinggi dan hot-swap)</li>
    <li>PLC keselamatan (Safety PLC) sebagai varian khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PLC kompak menyatukan CPU, PSU, dan I/O tetap; PLC modular memungkinkan pemilihan jumlah dan jenis modul I/O sesuai kebutuhan proyek (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir batas ekspansi: bila titik I/O kurang dari 40 dan tidak berubah, kompak memadai; bila di atas 64 atau butuh banyak modul analog/khusus, pilih modular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin pengemas mandiri 12 DI/8 DO ideal memakai PLC kompak; lini perakitan mobil 320 I/O memakai PLC modular berbasis rak. Latihan: satu keunggulan PLC berbasis rak saat satu modul AI rusak? Jawaban: penggantian modul tunggal tanpa melepas CPU atau modul lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan pemilihan mendalam diuraikan di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar bagi bedah blok rak dan backplane di Bab 3. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli PLC kompak ber-I/O pas-pasan untuk pabrik yang direncanakan berekspansi tahun depan.</p>
  </details>

  <details>
  <summary><h3>F. Indikator diagnostik LED dan sakelar mode CPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada indikator diagnostik led dan sakelar mode cpu dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca kondisi dasar perangkat keras melalui lampu indikator depan CPU sebelum menyambungkan laptop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti umum LED RUN, STOP, ERROR/SF, dan BF (bus fault)</li>
    <li>Sakelar fisik RUN / TERM / STOP</li>
    <li>LED status per kanal I/O digital</li>
    <li>Pemeriksaan cepat saat mesin tiba-tiba berhenti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LED diagnostik menyediakan pembacaan status instan tanpa mengganggu eksekusi CPU atau membutuhkan perangkat lunak rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan baca saat gangguan: daya (PWR) -> status operasi (RUN/STOP) -> kesalahan CPU (SF/ERROR) -> komunikasi (BF/LINK) -> LED kanal I/O terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LED PWR hijau, RUN padam, STOP kuning berarti CPU sehat tetapi program dihentikan (mode STOP). Jika LED SF merah menyala, terdapat kesalahan perangkat keras atau logika sistem. Latihan: apa indikasi paling mungkin bila LED BF berkedip merah? Jawaban: gangguan komunikasi jaringan fieldbus/remote I/O.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode diagnostik spesifik satu merek vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi diagnosis gangguan perangkat keras pada Bab 15. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan reset daya berkali-kali saat LED ERROR menyala tanpa mencatat pola kedip LED.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: CPU, Arsitektur Memori, dan Siklus Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah otak PLC: prosesor, sistem memori (RAM/ROM/Flash/EEPROM), penyimpanan retentif, serta perilaku saat listrik padam dan menyala kembali.</p>

  <details>
  <summary><h3>A. Unit pemroses pusat (CPU) dan bus internal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada unit pemroses pusat (cpu) dan bus internal dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara CPU mengoordinasi ALU, unit kontrol, register, dan bus internal PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ALU (logika bit dan aritmetika kata)</li>
    <li>Unit kontrol dan penghitung program</li>
    <li>Register internal dan accumulator</li>
    <li>Watchdog timer untuk mencegah program hang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Watchdog timer adalah penghitung perangkat keras yang me-reset atau menghentikan CPU ke kondisi aman bila satu siklus pemindaian melebihi batas waktu maksimum (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan waktu scan puncak $T_{\text{scan,maks}} < 0,8 \times T_{\text{watchdog}}$ agar tidak terjadi trip palsu saat beban komunikasi memuncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika batas watchdog 150 ms, waktu scan maksimum harus dijaga di bawah 120 ms. Latihan: mengapa PLC wajib memiliki watchdog timer? Jawaban: mencegah CPU terjebak dalam loop tak hingga sehingga output tidak terkendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur transistor mikroprosesor tingkat semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan peta umum Bab 1.A menuju organisasi memori di Bab 2.B. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas watchdog terlalu tinggi hanya untuk menutupi program yang macet.</p>
  </details>

  <details>
  <summary><h3>B. Peta memori PLC: sistem, program, dan data</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada peta memori plc: sistem, program, dan data dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fungsi memori sistem (firmware), memori program pengguna, dan memori data operasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memori sistem (OS/firmware pabrik, tidak diubah pengguna)</li>
    <li>Memori program (kode logika, FB/FC)</li>
    <li>Memori data (nilai tag, timer, counter, register analog)</li>
    <li>Tabel citra input (PII) dan tabel citra output (PIQ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memori program menyimpan instruksi logika, sedangkan memori data menyimpan nilai variabel kerja serta salinan status I/O selama satu siklus scan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi kebutuhan memori kerja dengan menjumlahkan ukuran blok logika ditambah buffer data log dan margin cadangan minimal 30%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: program memakan 420 KB dan data/DB 180 KB (total 600 KB). Dengan cadangan 30% ($600 \times 1,3 = 780$ KB), pilih CPU dengan memori kerja minimal 1 MB. Latihan: berapa memori minimum untuk total 1.000 KB plus cadangan 30%? Jawaban: 1.300 KB (pilih 1,5 MB atau 2 MB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi pointer tingkat lanjut dalam bahasa C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat untuk memahami pengalamatan memori di Bab 9. Rujukan: Bolton (2015), Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih CPU dengan memori hampir penuh sehingga tidak bisa menambahkan blok diagnostik atau HMI di kemudian hari.</p>
  </details>

  <details>
  <summary><h3>C. Memori volatil vs non-volatil dan data retentif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada memori volatil vs non-volatil dan data retentif dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan variabel proses mana yang harus bertahan saat listrik padam dan mana yang wajib di-reset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RAM (volatil, butuh baterai/superkapasitor untuk bertahan)</li>
    <li>Flash/EEPROM (non-volatil, tanpa baterai)</li>
    <li>Perbedaan data retentif vs non-retentif</li>
    <li>Umur pakai siklus tulis Flash (write endurance)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data retentif tetap menyimpan nilai terakhir (mis. total produksi batch atau nilai kalibrasi) setelah CPU dimatikan dan dinyalakan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai hanya variabel penting (counter total, setpoint resep, jam kerja motor) sebagai retentif; reset perintah gerak (Start/Run) ke `0` saat startup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: total produksi `Batch_Count = 450` harus retentif agar tidak kembali nol saat listrik berkedip, sedangkan bit `Motor_Run` harus non-retentif agar motor tidak menyala mendadak saat listrik pulih. Latihan: risiko apa jika `Motor_Start` bersifat retentif? Jawaban: mesin dapat bergerak tak terduga saat daya kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur file sistem kartu memori eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan aspek keselamatan start ulang Bab 16. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis log ke memori Flash setiap siklus scan (10 ms) sehingga memori cepat aus.</p>
  </details>

  <details>
  <summary><h3>D. Jenis restart: cold, warm, dan hot restart</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada jenis restart: cold, warm, dan hot restart dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami dampak perbedaan metode pemulihan CPU setelah pemadaman listrik atau transisi STOP ke RUN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cold restart (seluruh data diinisialisasi ulang ke nilai awal)</li>
    <li>Warm restart (data retentif dipertahankan, non-retentif di-reset)</li>
    <li>Hot restart (melanjutkan kondisi tepat sebelum berhenti pada sistem khusus)</li>
    <li>Penggunaan bit pulsa first-scan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit first-scan adalah penanda internal yang bernilai `1` hanya pada siklus pemindaian pertama setelah CPU berpindah dari STOP ke RUN untuk menginisialisasi variabel kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan perilaku startup tiap mesin di dokumen fungsional: nyatakan apakah pemulihan setelah blackout mengosongkan langkah aktif atau menunggu konfirmasi operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah listrik padam, warm restart mempertahankan jumlah botol yang sudah terisi, tetapi menempatkan status mesin pada `PAUSE - Konfirmasi Start` hingga operator menekan tombol. Latihan: kapan bit first-scan aktif? Jawaban: tepat satu siklus pemindaian pertama saat transisi STOP ke RUN.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail konfigurasi OB100 vendor tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keamanan startup pada Bab 16. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan siklus mesin langsung melanjutkan langkah pemotongan berbahaya tepat ketika listrik menyala.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan baterai cadangan dan jam waktu-nyata (RTC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemeliharaan baterai cadangan dan jam waktu-nyata (rtc) dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola komponen pendukung retensi data dan stempel waktu di dalam CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan baterai lithium primer dan superkapasitor modern</li>
    <li>Indikator tegangan baterai rendah (low-battery warning)</li>
    <li>Fungsi Real-Time Clock (RTC) untuk log alarm</li>
    <li>Prosedur penggantian baterai tanpa kehilangan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika CPU memakai baterai lithium untuk menjaga RAM, penggantian harus dilakukan saat PLC masih berdaya atau sesuai panduan pabrikan agar isi memori tidak terhapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tanggal pasang baterai di dalam pintu panel dan jadwalkan penggantian preventif sebelum umur pakai habis (umumnya 3-5 tahun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baterai 3,6 V turun ke 2,9 V memicu bit peringatan `Bat_Low` di HMI 30 hari sebelum habis total sehingga tim pemeliharaan sempat menggantinya saat jadwal istirahat. Latihan: akibatnya jika RTC kehilangan daya tanpa NTP? Jawaban: stempel waktu alarm kembali ke tanggal bawaan pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengiriman baterai lithium sebagai barang berbahaya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan CPU dan membuka arsitektur catu daya serta backplane di Bab 3. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti baterai RAM dalam kondisi daya listrik PLC mati total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Catu Daya, Rak, Backplane, dan Modul Komunikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen infrastruktur mekanis-elektrik yang memberi energi, menghubungkan pertukaran data internal, serta menjembatani PLC dengan perangkat luar.</p>

  <details>
  <summary><h3>A. Anggaran daya (power budget) catu daya PLC dan 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada anggaran daya (power budget) catu daya plc dan 24 vdc dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan arus total backplane dan beban eksternal agar catu daya tidak kelebihan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan PSU internal backplane (5 VDC/24 VDC logika) vs PSU eksternal lapangan</li>
    <li>Penjumlahan arus konsumsi tiap modul I/O</li>
    <li>Faktor margin keamanan catu daya (umumnya 25-30%)</li>
    <li>Perlindungan terhadap hubung singkat dan lonjakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas PSU minimum: $I_{\text{PSU}} \ge (1 + m) \sum I_k$, dengan $I_k$ arus tiap modul/sensor/katup dan $m$ margin cadangan (0,25-0,30).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel terpisah untuk anggaran arus backplane (dalam mA pada 5 VDC/24 VDC) dan anggaran beban lapangan 24 VDC (sensor, koil relai, HMI).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 CPU (0,8 A) + 4 modul DI/DO (masing-masing 0,4 A) + 1 HMI (0,6 A) + 20 sensor (total 0,5 A) = 3,5 A. Dengan margin 30%, butuh PSU minimal $3,5 \times 1,3 = 4,55$ A (pilih PSU 5 A atau 10 A untuk ruang ekspansi). Latihan: hitung arus PSU dengan margin 25% untuk beban total 4,0 A. Jawaban: 5,0 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain trafo tegangan menengah atau UPS gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan struktur blok PSU Bab 1.A menuju rak/backplane Bab 3.B. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan suplai sensor presisi 4-20 mA dengan beban koil solenoida besar pada satu PSU tanpa proteksi terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Rak (rack) dan bus backplane</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada rak (rack) dan bus backplane dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran backplane dalam menyalurkan daya dan data berkecepatan tinggi antar-modul PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi slot rak: slot PSU, slot CPU, slot ekspansi I/O</li>
    <li>Keterbatasan jumlah modul maksimum per rak lokal</li>
    <li>Koneksi rak ekspansi (expansion cable) vs remote I/O</li>
    <li>Perlindungan mekanis pengunci modul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backplane adalah papan sirkuit terpadu di belakang rak yang membawa jalur daya teregulasi dan bus komunikasi internal berlatensi sangat rendah antar-slot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa aturan urutan slot pabrikan: beberapa platform mewajibkan PSU di slot 0 dan CPU di slot 1 serta membatasi arus total yang melewati konektor backplane.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rak 7 slot terisi 1 PSU, 1 CPU, 3 DI, 1 DO, dan 1 AI (penuh); penambahan modul ke-8 memerlukan rak ekspansi atau stasiun remote I/O melalui Ethernet. Latihan: mengapa backplane lebih cepat daripada jaringan remote? Jawaban: jalur bus paralel/serial lokal berjarak sentimeter tanpa protokol paket jaringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar fisik VMEbus atau PCIe server.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pemilihan kompak vs modular pada Bab 10. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang atau mencabut modul non-hot-swap saat daya rak masih menyala.</p>
  </details>

  <details>
  <summary><h3>C. Modul komunikasi serial dan Ethernet industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada modul komunikasi serial dan ethernet industri dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan antarmuka komunikasi terintegrasi dan modul ekspansi untuk menghubungkan VFD, HMI, atau remote I/O.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Port serial RS-232 (titik-ke-titik) vs RS-485 (multi-drop hingga 1.200 m)</li>
    <li>Port Ethernet industri dual-port (switch internal) untuk daisy-chain/ring</li>
    <li>Konsep modul komunikasi khusus (PROFINET, EtherNet/IP, Modbus)</li>
    <li>Dampak beban komunikasi terhadap siklus scan CPU</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modul komunikasi bertugas menangani protokol jaringan sehingga beban pemrosesan paket tidak menghabiskan seluruh waktu CPU untuk logika mesin (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat alamat IP, subnet mask, gateway (jika diperlukan), dan nama perangkat pada tabel jaringan sebelum komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RS-485 menggunakan dua kabel terpilin (A/B) dengan resistor terminasi 120 Ω di kedua ujung bus untuk mencegah pantulan sinyal. Latihan: berapa panjang kabel maksimum standar RS-485 pada laju rendah? Jawaban: sekitar 1.200 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis protokol paket Wireshark lengkap (milik Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani perangkat keras Level 1 ke sistem supervisori SCADA. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor terminasi 120 Ω pada ujung jalur RS-485 panjang sehingga data korup.</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur remote I/O dan I/O terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada arsitektur remote i/o dan i/o terdistribusi dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurangi panjang kabel lapangan dan biaya panel dengan menempatkan stasiun I/O dekat mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan central I/O (semua kabel tarik ke panel utama) vs remote I/O</li>
    <li>Penghematan panjang kabel dan kemudahan pelacakan gangguan</li>
    <li>Pertimbangan latensi jaringan pada remote I/O</li>
    <li>Penanganan mode gagal saat kabel komunikasi remote putus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Remote I/O memindahkan modul DI/DO/AI/AO ke kotak lapangan (field box) dan menghubungkannya ke CPU utama melalui satu kabel fieldbus atau Ethernet industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya kabel tembaga banyak inti (multi-core) untuk central I/O terhadap biaya satu coupler remote I/O plus satu kabel Ethernet industri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin berjarak 45 m dari panel utama memiliki 32 titik sinyal; memakai 1 remote I/O memangkas 32 jalur kabel sepanjang 45 m (1.440 m kabel) menjadi 1 kabel Ethernet + 1 kabel daya. Latihan: apa yang wajib dikonfigurasi pada output DO remote I/O jika komunikasi CPU putus? Jawaban: perilaku fail-safe (hold last state atau force OFF).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jaringan serat optik jarak kilometer.</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi dengan perhitungan waktu respons Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan katup kritis keselamatan di stasiun remote I/O biasa tanpa kabel fail-safe atau jaringan keselamatan.</p>
  </details>

  <details>
  <summary><h3>E. Pendinginan pasif dan disipasi panas dalam rak PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pendinginan pasif dan disipasi panas dalam rak plc dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan suhu kerja internal panel tetap di bawah batas maksimum spesifikasi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panas dari PSU, CPU, dan modul output relay/triac</li>
    <li>Konveksi alami dan ruang bebas (clearance) atas-bawah rak</li>
    <li>Pemasangan kipas berfilter atau AC panel pada ruang panas</li>
    <li>Korelasi suhu ambient dengan umur komponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar PLC industri memiliki batas suhu ambient operasi sekitar 0-55 °C atau 0-60 °C; jarak bebas ventilasi atas-bawah umumnya 50-100 mm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beban panas internal total $P_{\text{panas}} = P_{\text{PSU,loss}} + \sum P_{\text{modul}} + P_{\text{komponen lain}}$ (dalam Watt) sebelum memilih metode pendinginan panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PSU 120 W dengan efisiensi 85% membuang panas $120 \times 0,15 = 18$ W; ditambah 6 modul masing-masing 4 W menghasilkan total 42 W dari blok PLC saja. Latihan: berapa panas terbuang dari PSU 200 W ber-efisiensi 90%? Jawaban: 20 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan termodinamika pendingin kabinet lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung instalasi panel dasar pada Bab 12. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk kanal kabel (duct) tepat menyentuh kisi ventilasi atas rak PLC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Modul Input Digital (DI): Sinking, Sourcing, dan Isolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara kerja modul input diskrit, perbedaan tegangan 24 VDC dan 120/230 VAC, konsep sinking/sourcing, serta mitigasi derau sakelar lapangan.</p>

  <details>
  <summary><h3>A. Prinsip kerja internal kanal input digital</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada prinsip kerja internal kanal input digital dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi pembatas arus, penyearah jembatan, filter RC, dan optokopler pada terminal DI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan tegangan menuju level logika internal (3,3 V / 5 V)</li>
    <li>Peran optokopler sebagai isolasi galvanis pelindung CPU</li>
    <li>Ambang tegangan logika `0` (OFF) dan `1` (ON) menurut IEC 61131-2</li>
    <li>Status LED input di sisi lapangan vs sisi logika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optokopler memindahkan sinyal memakai cahaya LED ke fototransistor sehingga tegangan tinggi atau lonjakan listrik lapangan tidak merusak sirkuit mikroprosesor CPU (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ambang tegangan DI 24 VDC standar: umumnya $<5$ VDC terbaca `0`, $>15$ VDC terbaca `1`, dan rentang 5-15 VDC adalah daerah tak tentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tegangan terbaca 11 VDC pada terminal DI akibat kabel teroksidasi membuat input berkedip tak stabil antara `0` dan `1`. Latihan: fungsi utama optokopler pada modul DI? Jawaban: memberikan isolasi listrik antara sirkuit lapangan dan logika internal CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian fotodioda internal.</p>
  <h4>Keterkaitan</h4>
  <p>Memasuki detail modul I/O setelah infrastruktur rak Bab 3. Rujukan: Bolton (2015), Bab 2 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lampu LED input menyala pasti berarti bit `1` sudah diproses logika (padahal bisa ada masalah filter/wiring).</p>
  </details>

  <details>
  <summary><h3>B. Konsep sinking (NPN) dan sourcing (PNP) pada 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konsep sinking (npn) dan sourcing (pnp) pada 24 vdc dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasangkan sensor 3-kabel NPN/PNP dengan modul input PLC sinking/sourcing tanpa salah kutub.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi arah arus: sinking menarik ke 0 V (COM -), sourcing mendorong dari +24 V (COM +)</li>
    <li>Pasangan benar: sensor PNP (sourcing) -> modul DI sinking (COM ke 0 V)</li>
    <li>Pasangan benar: sensor NPN (sinking) -> modul DI sourcing (COM ke +24 V)</li>
    <li>Bahaya menghubungkan sensor PNP ke modul sourcing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci kecocokan rangkaian DC adalah satu pihak harus bertindak sebagai penyedia arus (source) dan pihak lainnya sebagai penerima arus (sink) agar arus mengalir melalui optokopler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terminal `COM` modul DI: bila terhubung ke 0 VDC (-), modul adalah sinking (menerima sensor PNP); bila terhubung ke +24 VDC (+), modul adalah sourcing (menerima sensor NPN).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor proximity PNP mengeluarkan +24 V saat mendeteksi logam; dihubungkan ke terminal `I0.0` dengan `COM` terikat ke 0 V sehingga arus mengalir melewati LED optokopler dan menyalakan bit `I0.0`. Latihan: sensor apa yang cocok untuk modul DI dengan terminal `COM` terhubung ke +24 VDC? Jawaban: sensor NPN (sinking).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika sambungan P-N transistor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk pengawatan lapangan Bab 12. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur sensor PNP dan NPN pada satu grup terminal `COM` bersama.</p>
  </details>

  <details>
  <summary><h3>C. Input AC versus input DC dan pertimbangan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada input ac versus input dc dan pertimbangan kecepatan dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara modul DI 24 VDC dan 120/230 VAC berdasarkan jarak, keselamatan, dan laju pulsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan 24 VDC: lebih aman disentuh, respons cepat, standar sensor modern</li>
    <li>Penggunaan 120/230 VAC: jarak jauh pabrik lama, minim jatuh tegangan</li>
    <li>Keterbatasan waktu respons input AC karena penyearahan siklus 50/60 Hz</li>
    <li>Bahaya tegangan induksi kapasitif (phantom voltage) pada kabel AC panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Input AC memerlukan waktu tunda lebih panjang (lazim 10-20 ms) untuk menyaring gelombang sinus 50/60 Hz, sedangkan input DC dapat secepat 0,1-3 ms.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 24 VDC untuk sistem baru dan sensor cepat; gunakan AC hanya jika harus terhubung langsung ke tombol/limit switch tegangan AC eksisting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung pulsa encoder 100 Hz (periode 10 ms) gagal di modul AC karena waktu responsnya melebihi 10 ms. Latihan: mengapa kabel AC paralel panjang bisa menyalakan DI AC tanpa tombol ditekan? Jawaban: kopling kapasitif (tegangan bayangan/phantom voltage).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem tenaga listrik 3 fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait waktu tunda input terhadap waktu respons total Bab 8. Rujukan: Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan tegangan 230 VAC langsung ke terminal modul DI 24 VDC hingga modul terbakar.</p>
  </details>

  <details>
  <summary><h3>D. Filter debounce input dan deteksi pulsa cepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada filter debounce input dan deteksi pulsa cepat dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konstanta filter input untuk membuang pantulan kontak (bounce) tanpa memotong pulsa nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena contact bounce pada sakelar mekanis (5-15 ms)</li>
    <li>Filter input perangkat keras/lunak yang dapat diatur (0,1 ms s.d. 20 ms)</li>
    <li>Aturan lebar pulsa minimum terhadap filter</li>
    <li>Kapan wajib beralih ke modul High-Speed Counter (HSC)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar pulsa selalu terbaca stabil, lebar pulsa aktif $t_p$ harus lebih besar daripada waktu filter $t_f$ ditambah satu siklus pemindaian ($t_p > T_{\text{scan}} + t_f$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan filter input ke 10-15 ms untuk sakelar mekanis lambat; turunkan ke <0,2 ms (atau gunakan HSC) untuk encoder/sensor putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor roda gigi menghasilkan pulsa selebar 4 ms; bila filter input dibiarkan pada default 10 ms, seluruh pulsa akan tersaring hilang. Latihan: sebutkan modul khusus bila pulsa encoder mencapai 20 kHz. Jawaban: High-Speed Counter (HSC).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman interupsi HSC vendor tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman batas scan cycle pada Bab 7 dan Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan filter ke 0,05 ms pada tombol tekan mekanis sehingga satu tekanan terbaca sebagai 5 kali klik.</p>
  </details>

  <details>
  <summary><h3>E. Grup terisolasi (common group) dan proteksi sekering</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada grup terisolasi (common group) dan proteksi sekering dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pembagian grup terminal `COM` untuk mencegah satu gangguan mematikan seluruh modul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan modul 16 DI dengan 1 COM bersama vs 2 grup (8 DI per COM)</li>
    <li>Pemisahan suplai kontrol antara area mesin berbeda</li>
    <li>Pemakaian sekering atau MCB kecil per grup</li>
    <li>Penandaan warna kabel standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modul berisolasi grup memungkinkan pencampuran kelompok sirkuit independen (mis. 2 grup @ 8 kanal) sehingga hubung singkat di satu zona tidak memutus zona lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan input darurat/area A pada grup berbeda dari input utilitas/area B, dan proteksi tiap jalur suplai 24 VDC dengan sekering yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu sensor di konveyor keluar mengalami hubung singkat; karena disuplai melalui MCB cabang 2 A terpisah, hanya grup 2 yang mati sementara grup 1 tetap aman terkendali. Latihan: manfaat teknis pemisahan grup COM? Jawaban: isolasi gangguan dan fleksibilitas polaritas antar-grup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi selektivitas breaker tegangan rendah penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan input digital sebelum output digital pada Bab 5. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan seluruh sensor satu pabrik ke satu sekering 10 A tanpa pemisahan cabang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Modul Output Digital (DO): Relai, Transistor, dan Triac</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tiga teknologi sakelar output digital PLC beserta batas arus, kecepatan switching, proteksi beban induktif, dan pertimbangan fail-safe.</p>

  <details>
  <summary><h3>A. Tiga jenis output digital: Relai, Transistor, dan Triac</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada tiga jenis output digital: relai, transistor, dan triac dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tipe output sesuai jenis beban (AC/DC), frekuensi switching, dan umur mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Output Relai: cocok AC/DC, arus cukup besar (2 A), lambat, umur kontak terbatas</li>
    <li>Output Transistor (DC): sangat cepat, tanpa kontak mekanis aus, khusus beban DC</li>
    <li>Output Triac (AC): tanpa kontak aus, khusus beban AC, rentan arus bocor kecil</li>
    <li>Penggunaan relai perantara (interposing relay) untuk beban besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Output transistor ideal untuk operasi berfrekuensi tinggi (PWM/pulsa/switching jutaan kali) pada 24 VDC, sedangkan output relai cocok untuk beban AC/DC berfrekuensi rendah (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiga data beban: tegangan (AC/DC), arus puncak &amp; kontinu (A), dan jumlah operasi per hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katup solenoida 24 VDC yang aktif 20 kali/menit (28.800 kali/hari) akan cepat menghabiskan umur kontak relai mekanis (100.000-500.000 siklus), sehingga wajib memakai output transistor. Latihan: tipe output mana yang tidak boleh dipakai untuk beban DC? Jawaban: Triac.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian IGBT inverter.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung dari Bab 4 (modul DI). Rujukan: Bolton (2015), Bab 2 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban motor 380 VAC langsung ke terminal output DO PLC tanpa kontaktor.</p>
  </details>

  <details>
  <summary><h3>B. Batas arus per kanal vs arus total per grup (common)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada batas arus per kanal vs arus total per grup (common) dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan total arus serentak semua output dalam satu grup tidak membakar jalur PCB modul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi arus per kanal (mis. 0,5 A DC)</li>
    <li>Spesifikasi arus maksimum per grup/common (mis. 4 A untuk 8 kanal)</li>
    <li>Arus inrush (tarikan awal) beban kumparan dan lampu filamen</li>
    <li>Penggunaan faktor keamanan beban kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak modul 8 kanal DO bernilai 0,5 A per kanal tetapi membatasi total grup hanya 2 A atau 3 A; menyalakan seluruh kanal di arus maksimum sekaligus akan merusak modul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sum I_{\text{beban aktif serentak}}$ pada setiap grup `COM` dan pastikan berada di bawah 80% batas grup modul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modul DO 8 kanal memiliki batas 0,5 A/kanal dan 2,5 A/grup. Menyalakan 8 katup masing-masing 0,4 A secara bersamaan menghasilkan 3,2 A (>2,5 A, overload!). Solusi: sebar ke dua grup atau gunakan relai perantara. Latihan: berapa arus total 6 katup @ 0,3 A? Jawaban: 1,8 A (aman di bawah 2,5 A).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel ampacity kabel daya besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi anggaran daya Bab 3.A. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek batas arus per kanal sambil melupakan batas arus gabungan terminal `COM`.</p>
  </details>

  <details>
  <summary><h3>C. Proteksi beban induktif: dioda flyback dan snubber RC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada proteksi beban induktif: dioda flyback dan snubber rc dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi transistor/kontak output dari lonjakan tegangan balik (inductive kickback) saat beban dimatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal tegangan balik $V = -L \frac{di}{dt}$ pada koil relai/solenoida</li>
    <li>Pemasangan dioda flyback paralel terbalik untuk beban DC</li>
    <li>Pemasangan RC snubber atau MOV/varistor untuk beban AC</li>
    <li>Efek lonjakan terhadap restart CPU PLC dan derau EMI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika arus ke kumparan DC diputus mendadak, energi magnetik menimbulkan paku tegangan ratusan volt yang dapat menembus transistor output PLC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang penekan lonjakan (surge suppressor) sedekat mungkin dengan terminal koil beban (katup/kontaktor) dan perhatikan polaritas dioda DC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koil kontaktor 24 VDC tanpa dioda flyback memicu reset acak pada PLC setiap kali kontaktor dilepas; pemasangan dioda 1N4007 paralel terbalik menghilangkan gangguan seketika. Latihan: bolehkah memakai dioda biasa pada koil AC 230 V? Jawaban: tidak boleh (terjadi hubung singkat setengah siklus); gunakan RC snubber/MOV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan transient elektromagnetik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko gangguan intermiten pada Bab 15. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback terbalik polaritas sehingga langsung menghanguskan output transistor saat aktif.</p>
  </details>

  <details>
  <summary><h3>D. Interposing relay dan isolasi beban besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada interposing relay dan isolasi beban besar dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai relai perantara tipis (interface relay) untuk melindungi modul DO mahal dan memudahkan penggantian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan wajib memakai interposing relay</li>
    <li>Penghematan biaya saat kontak aus (ganti relai murah, bukan modul PLC)</li>
    <li>Pemisahan tegangan 24 VDC PLC dari kontrol 230 VAC eksternal</li>
    <li>Indikator LED dan tuas uji pada soket relai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interposing relay memisahkan sinyal kontrol berarus rendah PLC dari beban lapangan berarus tinggi, tegangan berbeda, atau berisiko hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang interposing relay untuk setiap beban di atas 0,5 A, koil kontaktor besar, atau perangkat yang berada di luar panel utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katup solenoida eksternal mengalami hubung singkat; sekering dan interposing relay senilai Rp50.000 mengisolasi gangguan sehingga modul DO senilai Rp4.000.000 tetap selamat. Latihan: sebutkan dua keuntungan teknis relai perantara. Jawaban: proteksi modul DO mahal dan kemudahan konversi tegangan/isolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sizing kontaktor motor IEC 60947-4-1 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemeliharaan cepat Bab 14. Rujukan: Bolton (2015), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung beban eksternal tanpa pelindung langsung ke modul DO terintegrasi CPU PLC kompak.</p>
  </details>

  <details>
  <summary><h3>E. Perilaku output saat CPU STOP atau kehilangan komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perilaku output saat cpu stop atau kehilangan komunikasi dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi kondisi output aman (substitute value) agar aktuator tidak berhenti pada keadaan berbahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode standar: paksa seluruh DO ke `0` (OFF) saat CPU STOP</li>
    <li>Mode hold last state (tahan kondisi terakhir) dan risikonya</li>
    <li>Mode substitute value (tetapkan bit aman tertentu)</li>
    <li>Kombinasi fail-safe perangkat keras (katup spring-return)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengaturan output fail-safe memastikan bahwa ketika CPU berhenti mendadak atau watchdog trip, seluruh aktuator kembali ke posisi energi paling aman (de-energized safe state).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan secara eksplisit untuk tiap DO di tabel I/O apakah kondisi amannya adalah `OFF` (katup pengisi menutup) atau posisi khusus via pegas mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katup pasokan bahan bakar menggunakan tipe Normally Closed (NC) berpegas balik sehingga saat DO dipaksa `0`, bahan bakar otomatis tertutup rapat. Latihan: apa bahaya opsi hold last state pada pemanas tangki? Jawaban: pemanas terus menyala tanpa kontrol suhu jika CPU berhenti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi SIL3 output modul keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup modul digital dan membuka modul analog Bab 6. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai default pabrikan tanpa memverifikasi perilaku katup nyata saat uji cabut daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Modul Input dan Output Analog (AI/AO): Resolusi dan Penskalaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara PLC mengubah besaran kontinu (4-20 mA, 0-10 V, RTD/termokopel) menjadi angka digital di memori CPU dan sebaliknya, lengkap dengan perhitungan resolusi serta penskalaan.</p>

  <details>
  <summary><h3>A. Jenis sinyal analog industri dan wiring 2/3/4-kabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada jenis sinyal analog industri dan wiring 2/3/4-kabel dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konfigurasi pemancar arus 2-kabel (loop-powered) vs 4-kabel (self-powered) pada modul AI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang baku: 4-20 mA, 0-10 VDC, ±10 VDC</li>
    <li>Input suhu langsung: RTD (Pt100/Pt1000) dan termokopel (Tipe J/K)</li>
    <li>Wiring 2-kabel (catu daya dan sinyal di satu loop)</li>
    <li>Wiring 4-kabel (daya terpisah, sinyal aktif)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop arus 4-20 mA tahan terhadap jatuh tegangan kabel panjang dan mempermudah deteksi putus kabel pada arus 0 mA (live-zero) (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa manual modul apakah terminal AI menyediakan catu 24 VDC internal (aktif) atau membutuhkan catu eksternal (pasif) untuk sensor 2-kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan 2-kabel dipasang seri dengan PSU +24 VDC dan terminal `AI+`/`AI-`. Bila jatuh tegangan kabel dan beban modul 250 Ω melebihi batas loop, arus tidak dapat mencapai 20 mA penuh. Latihan: berapa volt yang jatuh melintasi resistor beban 250 Ω pada arus 20 mA? Jawaban: $V = I \cdot R = 0,02 \times 250 = 5,0$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika efek Seebeck termokopel (milik rumpun Sensor).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pengenalan sinyal Buku 13 ke perangkat keras modul AI. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung dua catu daya berbeda secara seri dalam satu loop 4-kabel aktif sehingga merusak kanal AI.</p>
  </details>

  <details>
  <summary><h3>B. Konversi A/D, resolusi bit, dan kesalahan kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konversi a/d, resolusi bit, dan kesalahan kuantisasi dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung langkah terkecil yang mampu dibedakan oleh modul AI/AO berdasarkan jumlah bit (12, 15, atau 16 bit).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan resolusi $N$ bit dengan jumlah tingkat $2^N$</li>
    <li>Pengaruh bit tanda (signed) pada rentang bipolar</li>
    <li>Menghitung resolusi dalam satuan teknik (LSB)</li>
    <li>Perbedaan resolusi (step terkecil) dan akurasi (selisih terhadap nilai nyata)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modul unipolar $N$-bit pada rentang teknik $[y_{\min}, y_{\max}]$, langkah terkecil (1 LSB) adalah $\Delta y = (y_{\max} - y_{\min}) / (2^N - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jumlah bit modul berdasarkan kebutuhan kontrol: 12-bit (4.095 langkah) untuk pemantauan umum, 15/16-bit untuk presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor tekanan 0-10 bar dibaca modul 12-bit unipolar (0-4.095). Resolusi adalah $10 / 4.095 \approx 0,00244$ bar per hitungan. Jika memakai 16-bit (65.535), resolusinya sekitar $0,000153$ bar. Latihan: hitung resolusi 12-bit untuk rentang suhu 0-200 °C. Jawaban: $200 / 4.095 \approx 0,0488$ °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur internal ADC sigma-delta.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar rumus penskalaan di Bab 6.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira modul 16-bit pasti akurat 16-bit padahal derau listrik dan galat sensor jauh lebih besar daripada 1 LSB.</p>
  </details>

  <details>
  <summary><h3>C. Penskalaan linier (scaling) nilai mentah ke satuan teknik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada penskalaan linier (scaling) nilai mentah ke satuan teknik dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi nilai hitungan integer mentah (raw count) modul AI menjadi nilai riil (REAL/FLOAT) dan sebaliknya untuk AO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep raw count berbeda antar-merek (mis. 0-27.648, 0-32.767, 0-4.095)</li>
    <li>Rumus normalisasi dan penskalaan (NORM_X / SCALE_X)</li>
    <li>Batas under-range dan over-range</li>
    <li>Penanganan nilai invalid / wire-break</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan linier: $y = y_{\min} + \frac{R - R_{\min}}{R_{\max} - R_{\min}} (y_{\max} - y_{\min})$, dengan $R$ adalah nilai hitungan mentah dari modul AI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu normalkan nilai mentah terhadap rentang nominal (mis. 4-20 mA -> `0` sampai `27.648`), lalu petakan ke rentang teknik sensor dan batasi (clamp) nilai abnormal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modul memiliki skala `0-27.648` untuk `4-20 mA` pada sensor level 0-4,0 m. Jika terbaca $R = 13.824$, maka level adalah $0 + (13.824/27.648) \times 4,0 = 2,0$ m. Latihan: hitung level untuk $R = 6.912$. Jawaban: 1,0 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode fungsi penskalaan spesifik IDE vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang langsung pada latihan penskalaan Bab 18. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagian integer sehingga hasil desimal terpotong menjadi nol.</p>
  </details>

  <details>
  <summary><h3>D. Modul Output Analog (AO) dan pengendalian aktuator kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada modul output analog (ao) dan pengendalian aktuator kontinu dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengirim perintah kontinu (kecepatan VFD, bukaan katup) dengan proteksi batas keluaran aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi nilai perintah (0-100%) menjadi arus 4-20 mA atau tegangan 0-10 V</li>
    <li>Batas beban maksimum (ohm) pada output arus AO</li>
    <li>Laju perubahan (ramp limit) untuk mencegah kejut mekanis</li>
    <li>Posisi aman AO saat CPU STOP (0% atau 4 mA)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Output analog mengubah nilai digital di memori output (`PIQ`) melalui DAC menjadi sinyal kontinu bagi penggerak seperti inverter motor (VFD) atau katup proporsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa impedansi masukan (input impedance) aktuator: untuk AO arus, resistansi total harus lebih kecil dari batas maksimum modul (lazim <= 500-600 Ω).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perintah kecepatan VFD 30 Hz pada rentang 0-50 Hz (60%) dikonversi ke arus 4-20 mA sebesar $4 + 0,60 \times 16 = 13,6$ mA. Latihan: berapa mA untuk bukaan katup 25%? Jawaban: $4 + 0,25 \times 16 = 8,0$ mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning PID (milik rumpun Teori Sistem Kendali).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pembahasan aktuator Buku 13 Bab 2.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas bawah/atas nilai sehingga perintah -10% atau 120% dikirim ke register AO.</p>
  </details>

  <details>
  <summary><h3>E. Isolasi kanal, penyaringan derau, dan perisai kabel analog</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada isolasi kanal, penyaringan derau, dan perisai kabel analog dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pembacaan analog berfluktuasi akibat interferensi elektromagnetik dan ground loop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentanahan perisai (shield) di satu ujung saja (sisi panel)</li>
    <li>Penggunaan filter moving average sederhana di PLC</li>
    <li>Isolasi kanal-ke-kanal (channel-to-channel isolation)</li>
    <li>Pemisahan saluran kabel sinyal analog dari VFD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ground loop terjadi saat kedua ujung perisai kabel analog terhubung ke titik tanah dengan beda potensial, memicu arus sirkulasi yang menumpang sebagai derau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang kabel twisted-pair berpelindung, ikat shield ke busbar ground hanya di panel PLC (ujung sensor dibiarkan terbuka dan diisolasi), lalu jaga jarak dari kabel daya motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal suhu dari termokopel melompat ±8 °C setiap kali motor inverter menyala; memisahkan kabel sejauh 30 cm dan membenahi grounding shield satu ujung meredam fluktuasi menjadi ±0,2 °C. Latihan: di sisi mana shield kabel analog ditanahkan? Jawaban: di satu ujung saja (umumnya sisi panel kontrol).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter digital Butterworth orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan modul I/O dan membuka mekanisme siklus pemindaian di Bab 7. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kabel sinyal 4-20 mA sejajar menempel dengan kabel keluaran VFD menuju motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Siklus Pemindaian (Scan Cycle) PLC Secara Mendalam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan jantung operasi deterministik PLC: empat tahap siklus scan, mekanisme tabel citra I/O (process image), pemindaian sinkron vs asinkron, dan efek urutan instruksi.</p>

  <details>
  <summary><h3>A. Empat tahap utama siklus pemindaian PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada empat tahap utama siklus pemindaian plc dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan urutan kerja berulang CPU dari pembacaan input fisik hingga pemeliharaan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Baca seluruh input fisik ke Process Image Input (PII)</li>
    <li>Tahap 2: Eksekusi program pengguna baris demi baris (atas-bawah, kiri-kanan)</li>
    <li>Tahap 3: Tulis Process Image Output (PIQ) ke modul output fisik</li>
    <li>Tahap 4: Housekeeping (diagnostik internal, komunikasi, watchdog)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus pemindaian (scan cycle) dijalankan terus-menerus tanpa henti; durasi satu putaran penuh disebut waktu pemindaian ($T_{\text{scan}}$) (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan waktu tiap tahap: $T_{\text{scan}} = t_{\text{in}} + t_{\text{prog}} + t_{\text{out}} + t_{\text{comm/hk}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_{\text{in}} = 0,8$ ms, $t_{\text{prog}} = 4,2$ ms, $t_{\text{out}} = 0,7$ ms, dan $t_{\text{comm}} = 1,3$ ms menghasilkan $T_{\text{scan}} = 7,0$ ms (sekitar 143 siklus per detik). Latihan: hitung $T_{\text{scan}}$ jika waktu program naik menjadi 8,2 ms. Jawaban: 11,0 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik optimasi kode ST tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar wajib bagi perhitungan waktu respons Bab 8. Rujukan: Bolton (2015), Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan input fisik di tengah eksekusi program langsung mengubah logika pada baris berikutnya (padahal PII sudah dikunci).</p>
  </details>

  <details>
  <summary><h3>B. Manfaat tabel citra I/O (PII dan PIQ)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada manfaat tabel citra i/o (pii dan piq) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa PLC menyalin kondisi lapangan ke memori citra sebelum menjalankan logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjamin konsistensi status satu sensor sepanjang satu siklus scan</li>
    <li>Mencegah glitch fisik pada output saat bit berubah berkali-kali di logika</li>
    <li>Akses memori RAM internal jauh lebih cepat daripada baca bus I/O berulang</li>
    <li>Perbedaan akses citra vs akses I/O langsung (immediate I/O)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Process Image menjamin bahwa satu input bernilai sama di baris 1 maupun baris 500 selama satu scan berlangsung, dan output fisik hanya berubah sekali per scan (akhir siklus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembacaan citra (PII/PIQ) untuk seluruh logika normal; pakai immediate I/O atau interupsi hanya untuk tugas berkecepatan sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila baris 10 menyetel `Q0.0 = 1` dan baris 40 menimpanya `Q0.0 = 0`, katup fisik tetap diam (`0`) karena hanya nilai akhir PIQ (`0`) yang dikirim ke terminal pada Tahap 3. Latihan: fenomena jika dua baris berbeda mengendalikan koil output yang sama? Jawaban: double coil syndrome (hanya baris terakhir yang menang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan penulisan Ladder lengkap (milik Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pencegahan bug double coil di Buku 15. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ke alamat output fisik yang sama di dua tempat berbeda dalam satu program.</p>
  </details>

  <details>
  <summary><h3>C. Pemindaian sinkron vs pembaruan I/O asinkron</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemindaian sinkron vs pembaruan i/o asinkron dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan arsitektur PLC klasik (sinkron) dan sebagian PLC modern multi-core (asinkron).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PLC klasik: baca I/O -> eksekusi -> tulis I/O dalam satu utas sinkron</li>
    <li>PLC asinkron: tugas I/O memperbarui buffer bersamaan dengan tugas program</li>
    <li>Risiko race condition saat nilai berubah di tengah scan pada sistem asinkron</li>
    <li>Solusi: penyalinan ke tag buffer internal di awal program</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PLC asinkron, nilai input di memori dapat berubah di antara baris awal dan akhir program bila pemrogram tidak menyalinnya ke variabel buffer lokal lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada platform asinkron, biasakan membuat rutin pemetaan input (input mapping) di baris paling atas program ke tag internal yang dibaca sisa logika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris 5 melihat `Sensor_A = 1`, lalu I/O update asinkron menyela dan mengubahnya menjadi `0` sebelum baris 80 membacanya. Dengan input mapping di awal, kedua baris konsisten melihat `1`. Latihan: apa keunggulan utama buffer input mapping? Jawaban: meniru konsistensi sinkron dan memudahkan ganti alamat fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan preemptive RTOS kernel.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis waktu respons Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua merek PLC modern selalu menyinkronkan pembaruan I/O persis di akhir scan.</p>
  </details>

  <details>
  <summary><h3>D. Interupsi perangkat keras dan tugas siklik berprioritas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada interupsi perangkat keras dan tugas siklik berprioritas dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan meninggalkan siklus scan utama untuk menangkap kejadian sangat cepat atau kontrol presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep hardware interrupt (eksekusi segera saat pin input berubah)</li>
    <li>Konsep cyclic/timed interrupt (mis. eksekusi tepat tiap 10 ms untuk loop PID)</li>
    <li>Batas waktu eksekusi rutin interupsi agar tidak mengganggu scan utama</li>
    <li>Pemisahan tugas cepat vs lambat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cyclic interrupt menjamin periode sampling $\Delta t$ tetap konstan bagi kontrol PID meskipun waktu scan program utama berfluktuasi akibat beban HMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga isi rutin interupsi seminimal mungkin (hanya baca, hitung, setel bendera) dan jangan menaruh operasi komunikasi atau loop tunggu di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: program utama bervariasi antara 8-18 ms, sehingga pengendali suhu PID diletakkan pada tugas siklik tepat setiap 100 ms. Latihan: mengapa PID tidak ideal diletakkan di scan utama yang fluktuatif? Jawaban: suku integral dan derivatif bergantung pada selang waktu $\Delta t$ konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan konstanta PID Kp/Ki/Kd.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.D mengenai deteksi pulsa cepat. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan ratusan baris kode tidak mendesak ke dalam blok interupsi berprioritas tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Faktor penyebab lonjakan waktu scan dan cara memantaunya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada faktor penyebab lonjakan waktu scan dan cara memantaunya dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi beban yang memperpanjang waktu pemindaian serta menjaga margin sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan jumlah instruksi, loop FOR/WHILE, dan kalkulasi floating-point</li>
    <li>Beban komunikasi HMI/SCADA yang meminta polling berlebihan</li>
    <li>Online monitoring dari banyak laptop sekaligus</li>
    <li>Pemantauan nilai scan current, min, dan max</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan waktu scan (scan time spike) yang tiba-tiba melampaui target dapat menyebabkan terlewatnya sinyal sensor cepat atau trip watchdog timer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau tiga nilai di diagnostik CPU: $T_{\text{scan,min}}$, $T_{\text{scan,avg}}$, dan $T_{\text{scan,max}}$ selama operasi puncak penuh (SCADA + HMI aktif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: program berjalan 6 ms saat kosong, tetapi melonjak ke 24 ms saat HMI meminta tren historis dan laptop engineer online. Solusi: batasi porsi waktu komunikasi CPU per scan dan kurangi polling tag tak penting. Latihan: nilai mana yang harus dipakai saat menghitung batas respons terburuk? Jawaban: $T_{\text{scan,max}}$ (bukan rata-rata).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profiling kode compiler.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung menuju perhitungan waktu respons di Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kecepatan PLC hanya dari nilai scan saat pengujian tanpa beban komunikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Waktu Respons Total, Batas Pulsa, dan Kinerja Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan perhitungan matematis waktu respons terbaik dan terburuk dari sistem PLC agar tidak ada kejadian lapangan berkecepatan tinggi yang terlewat.</p>

  <details>
  <summary><h3>A. Waktu respons terbaik vs terburuk (best-case &amp; worst-case)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada waktu respons terbaik vs terburuk (best-case &amp; worst-case) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selang waktu minimum dan maksimum dari perubahan fisik di sensor hingga aktuator merespons.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen jeda: filter input ($t_{\text{in}}$), waktu scan ($T_{\text{scan}}$), filter/switching output ($t_{\text{out}}$)</li>
    <li>Kasus terbaik: sinyal tiba tepat sebelum Tahap 1 ($1 \times T_{\text{scan}}$)</li>
    <li>Kasus terburuk: sinyal tiba tepat sesudah Tahap 1 terlewat ($2 \times T_{\text{scan}}$)</li>
    <li>Rumus $T_{\text{worst}}$ sebagai dasar rekayasa aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku batas waktu respons PLC sinkron: $T_{\text{best}} = t_{\text{in}} + T_{\text{scan}} + t_{\text{out}}$ dan $T_{\text{worst}} = t_{\text{in}} + 2 T_{\text{scan}} + t_{\text{out}}$ (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan $T_{\text{worst}}$ dengan $T_{\text{scan,max}}$ ketika memverifikasi apakah sistem sanggup memenuhi target waktu siklus atau jarak pengereman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_{\text{in}} = 3$ ms, $T_{\text{scan,max}} = 10$ ms, dan $t_{\text{out}} = 2$ ms menghasilkan $T_{\text{best}} = 15$ ms dan $T_{\text{worst}} = 25$ ms. Latihan: hitung $T_{\text{worst}}$ bila $t_{\text{in}} = 5$ ms, $T_{\text{scan}} = 8$ ms, dan $t_{\text{out}} = 10$ ms (relai). Jawaban: $5 + 16 + 10 = 31$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanika gerak servo berpresisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.A dan 7.E. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu scan rata-rata tunggal ($1 \times T_{\text{scan,avg}}$) untuk merancang pengaman jarak berhenti.</p>
  </details>

  <details>
  <summary><h3>B. Syarat lebar pulsa minimum agar tidak terlewat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada syarat lebar pulsa minimum agar tidak terlewat dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung durasi minimal sinyal aktif (ON) dan non-aktif (OFF) dari objek bergerak di konveyor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kecepatan konveyor, ukuran objek, dan lebar pulsa</li>
    <li>Syarat Nyquist/PLC: durasi ON dan OFF harus melebihi $T_{\text{scan,max}} + t_{\text{in}}$</li>
    <li>Menghitung kecepatan konveyor maksimum bagi PLC tertentu</li>
    <li>Solusi saat objek terlalu cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memastikan sebuah pulsa selalu tertangkap pada setiap kondisi fase scan: $t_{\text{ON}} > T_{\text{scan,max}} + t_{\text{in}}$ (dan hal sama berlaku untuk jeda $t_{\text{OFF}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu lintasan objek $t_{\text{obj}} = L_{\text{obj}} / v$ lalu bandingkan terhadap ambang batas scan ditambah filter input.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak sepanjang 60 mm bergerak 2,0 m/s menghasilkan $t_{\text{obj}} = 0,06 / 2,0 = 30$ ms. Jika $T_{\text{scan,max}} = 12$ ms dan $t_{\text{in}} = 4$ ms (jumlah 16 ms), maka aman (30 ms > 16 ms). Latihan: apakah kotak 20 mm pada 2,0 m/s (10 ms) aman terbaca pada batas 16 ms? Jawaban: tidak aman, berisiko terlewat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain optik sensor fotolistrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan contoh Buku 13 Bab 3.A dengan rumus lengkap. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor kecil di sisi tajam benda tanpa menghitung waktu lintasan pada kecepatan penuh lini.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh remote I/O dan jaringan terhadap latensi total</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengaruh remote i/o dan jaringan terhadap latensi total dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan waktu tunda pembaruan fieldbus pada perhitungan waktu respons terburuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan waktu siklus jaringan $T_{\text{net}}$ (asinkron terhadap scan CPU)</li>
    <li>Pengaruh switch berantai (hop latency)</li>
    <li>Total $T_{\text{worst,remote}}$ termasuk dua arah komunikasi</li>
    <li>Batas aman untuk aplikasi sinkronisasi gerak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk I/O jarak jauh, waktu tunda bertambah kira-kira dua kali waktu pembaruan jaringan ($T_{\text{net,in}} + T_{\text{net,out}}$) di luar siklus scan CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_{\text{worst,remote}} = t_{\text{in}} + 2 T_{\text{net,in}} + 2 T_{\text{scan}} + 2 T_{\text{net,out}} + t_{\text{out}}$ untuk estimasi konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $T_{\text{net}} = 4$ ms pada input dan output serta $T_{\text{worst}}$ lokal 20 ms, maka batas konservatif remote adalah $20 + 8 + 8 = 36$ ms. Latihan: mengapa I/O kritis milidetik lebih baik di rak lokal? Jawaban: menghindari tambahan jeda dan jitter jaringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan PROFINET IRT atau TSN rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3.D mengenai remote I/O. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan sensor penanda posisi pemotong cepat pada remote I/O berkecepatan pembaruan 50 ms.</p>
  </details>

  <details>
  <summary><h3>D. Jarak pergeseran mekanis selama keterlambatan kontrol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada jarak pergeseran mekanis selama keterlambatan kontrol dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah latensi milidetik menjadi jarak fisik (milimeter) agar toleransi posisi mesin terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi kecepatan linear ke mm/ms</li>
    <li>Menghitung kesalahan posisi akibat variasi $T_{\text{best}}$ vs $T_{\text{worst}}$ (jitter)</li>
    <li>Dampak jitter pada presisi potong atau dorong (rejector)</li>
    <li>Menentukan batas maksimum jitter yang diterima produk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pergeseran ekstra akibat jitter kontrol: $\Delta x_{\text{jitter}} = v \times (T_{\text{worst}} - T_{\text{best}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah toleransi produk lebih besar daripada $\Delta x_{\text{jitter}}$; bila tidak, gunakan interupsi perangkat keras atau modul kontrol gerak khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konveyor 1,5 m/s (1,5 mm/ms) dengan $T_{\text{best}} = 15$ ms dan $T_{\text{worst}} = 25$ ms memiliki jitter 10 ms -> variasi posisi $\Delta x = 1,5 \times 10 = 15$ mm. Latihan: hitung $\Delta x$ pada kecepatan 0,5 m/s dan jitter 10 ms. Jawaban: 5 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inersia pengereman motor atau elastisitas sabuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterkaitan kuat bidang Teknik Mesin dengan waktu scan PLC. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan akurasi potong ±1 mm menggunakan PLC biasa ber-jitter 15 ms pada kecepatan 2 m/s.</p>
  </details>

  <details>
  <summary><h3>E. Strategi mempercepat respons tanpa mengganti seluruh CPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada strategi mempercepat respons tanpa mengganti seluruh cpu dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teknik rekayasa praktis untuk menurunkan waktu respons ketika budget perangkat keras terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memindahkan fungsi cepat ke interupsi perangkat keras</li>
    <li>Menurunkan filter input hanya pada kanal yang membutuhkan</li>
    <li>Mengganti output relai dengan transistor untuk mengurangi $t_{\text{out}}$</li>
    <li>Mengoptimasi polling komunikasi HMI/SCADA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sering kali hambatan terbesar bukanlah waktu eksekusi CPU, melainkan filter input default 10 ms dan jeda mekanis relai 10-15 ms.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit ketiga komponen ($t_{\text{in}}$, $T_{\text{scan}}$, $t_{\text{out}}$) dan perbaiki penyumbang terbesar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti filter input dari 10 ms ke 0,5 ms dan output relai (12 ms) ke transistor (0,5 ms) memangkas 21 ms tanpa menyentuh CPU. Latihan: mana yang memberi penghematan lebih besar, menurunkan scan dari 4 ke 2 ms atau filter input dari 10 ke 1 ms? Jawaban: filter input (hemat 9 ms vs 2-4 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembelian CPU baru sebelum audit tuntas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan waktu respons dan membuka sistem pengalamatan Bab 9. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti CPU ke seri termahal saat masalah sebenarnya ada pada pengaturan filter input default.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Pengalamatan I/O dan Organisasi Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara PLC memetakan terminal fisik ke alamat memori bit/byte/word/dword serta perbedaan pengalamatan klasik berbasis rak-slot vs tag simbolis modern.</p>

  <details>
  <summary><h3>A. Hierarki ukuran data: bit, byte, word, dan double word</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada hierarki ukuran data: bit, byte, word, dan double word dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali satuan penyimpanan biner dan rentang nilai yang ditampung tiap tipe data standar IEC 61131-3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>BOOL (1 bit: 0/1)</li>
    <li>BYTE (8 bit), WORD/INT (16 bit), DWORD/DINT/REAL (32 bit)</li>
    <li>Perbedaan signed integer vs unsigned integer</li>
    <li>Pengenalan IEEE 754 floating-point (REAL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1 WORD = 2 BYTE = 16 bit. Tipe `INT` (signed 16-bit) menampung -32.768 hingga +32.767; `DINT` (signed 32-bit) menampung ±2,14 miliar (IEC 61131-3:2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih tipe data yang sesuai agar tidak terjadi overflow: pakai `DINT` atau `UDINT` untuk penghitung total produksi tahunan yang bisa melewati 32.767.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penghitung botol 40.000 unit dalam 1 shift akan meluap (overflow menjadi angka negatif) bila disimpan di `INT` 16-bit. Latihan: berapa nilai maksimum positif tipe `UINT` (unsigned 16-bit)? Jawaban: $2^{16} - 1 = 65.535$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi pergeseran bit tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemahaman seluruh pengalamatan di Bab 9.B-E. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan akumulasi jumlah produksi bulanan ke variabel `INT` 16-bit.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi pengalamatan fisik lintas ekosistem PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada konvensi pengalamatan fisik lintas ekosistem plc dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca notasi alamat input/output/memori pada dua tradisi besar (IEC/Siemens dan Rockwell/Allen-Bradley).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tradisi IEC: `%IX0.0`, `%QX0.0`, `%IW64`, `%MW10`</li>
    <li>Tradisi rak-slot-bit: `I:1/0`, `O:2/3`, atau `Local:1:I.Data.0`</li>
    <li>Pemahaman indeks berbasis nol (0-based) vs delapan/oktal</li>
    <li>Perbedaan alamat fisik vs alamat memori internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku IEC 61131-3 memakai awalan lokasi (`I`=input, `Q`=output, `M`=memori) diikuti ukuran (`X`=bit, `B`=byte, `W`=word, `D`=dword) (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan setiap alamat menjadi pasangan: [Jenis sinyal] - [Byte/Slot] - [Nomor bit/kanal].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `%IW64` berarti Input Word dimulai dari byte 64 (menempati byte 64 dan 65); `%QX1.3` berarti Output bit ke-3 pada byte 1. Latihan: jika satu modul analog mengisi 4 word (8 byte) mulai `%IW64`, di mana alamat kanal pertama dan kedua? Jawaban: `%IW64` dan `%IW66`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan konfigurasi spesifik satu merek IDE.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari tumpang tindih alamat (memory overlap) Bab 9.C. Rujukan: Bolton (2015), Bab 4 &amp; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira `%IW64` dan `%IW65` terpisah penuh padahal byte 65 bertumpang tindih di antara keduanya.</p>
  </details>

  <details>
  <summary><h3>C. Pencegahan tumpang tindih alamat memori (memory overlap)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pencegahan tumpang tindih alamat memori (memory overlap) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta alokasi memori teratur agar dua variabel tidak berbagi byte yang sama secara tak sengaja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep byte-alignment pada word (genap: 0, 2, 4...) dan dword (kelipatan 4)</li>
    <li>Contoh bencana ketika `%MW10` dan `%MW11` ditimpa oleh `%MD10`</li>
    <li>Penggunaan tabel reservasi memori sebelum pemrograman</li>
    <li>Beralih ke pengalamatan berbasis simbol/tag</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memory overlap terjadi saat satu variabel berukuran besar (mis. `MD10` = 4 byte: MB10-MB13) menimpa sebagian byte variabel lain (mis. `MW12` = MB12-MB13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat aturan jarak alamat: bit (`M0.0-M0.7`), word pada alamat genap kelipatan 2 (`MW10, MW12`), dan dword/REAL pada kelipatan 4 (`MD20, MD24`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpan suhu di `%MD20` (memakai byte 20, 21, 22, 23) lalu menyimpan counter di `%MW22` (byte 22, 23) akan merusak kedua nilai. Latihan: alamat word berikutnya yang aman setelah `%MD20`? Jawaban: `%MW24`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pointer aritmetika dalam bahasa tingkat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemrograman di Buku 15. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan variabel secara acak tanpa mencatat byte yang sudah terpakai.</p>
  </details>

  <details>
  <summary><h3>D. Pengalamatan simbolis (tag-based) dan tabel I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengalamatan simbolis (tag-based) dan tabel i/o dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan nama tag bermakna yang dipetakan ke alamat fisik agar program mudah dibaca dan dipindahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keuntungan tag-based dibanding alamat absolut kaku</li>
    <li>Kesesuaian nama tag dengan tag instrumen lapangan (Buku 13 Bab 2.D)</li>
    <li>Pemetaan ulang mudah bila satu kanal modul fisik rusak</li>
    <li>Komentar dan satuan pada setiap definisi tag</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pengalamatan simbolis, kode logika memanggil `L1_Pump1_Run`, bukan `%Q0.3`; bila terminal `%Q0.3` rusak, cukup ubah satu baris tabel pemetaan ke `%Q0.7`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan konvensi penamaan baku di seluruh proyek: `[Area]_[Alat]_[Fungsi]`, misalnya `C1_Conv_StartPB`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti label `I0.4` dengan `Tank1_HighLevel_SW` mempercepat diagnosis teknisi baru tanpa bolak-balik membuka gambar kertas. Latihan: sebutkan manfaat tag-based saat satu pin input modul mati? Jawaban: cukup pindah kabel dan ubah alamat fisik di tabel tag tanpa mengedit puluhan baris logika.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar OOP tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemeliharaan jangka panjang Bab 14. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis program dengan nama tag asal-asalan seperti `Bit_1`, `Temp_A`, atau `Tes`.</p>
  </details>

  <details>
  <summary><h3>E. Pengalamatan modul analog dan struktur data terkelompok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengalamatan modul analog dan struktur data terkelompok dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan beberapa kanal analog dalam blok data atau array agar mudah dikelola untuk skala besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi 1 word (16-bit) per kanal analog standar</li>
    <li>Alamat status diagnostik atau bit overflow per modul</li>
    <li>Penggunaan struktur data (UDT/STRUCT) untuk satu perangkat identik</li>
    <li>Konsistensi pemetaan ke layar HMI/SCADA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur data pengguna (UDT/STRUCT) membungkus seluruh sinyal terkait satu mesin (mis. `Motor1.Start`, `Motor1.RunFB`, `Motor1.Fault`, `Motor1.Current`) menjadi satu objek rapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang satu template struktur untuk tiap jenis alat standar (Motor, Katup, Pemancar Analog) lalu gandakan untuk seluruh unit pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik dengan 20 pompa memakai 1 UDT `Pump_Obj` berisi 8 field; menambah 1 pompa baru cukup membuat 1 instance baru tanpa menyalin puluhan tag lepas. Latihan: berapa byte dipakai 4 kanal analog 16-bit? Jawaban: $4 \times 2 = 8$ byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks deklarasi STRUCT di ST (milik Buku 15+).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan memori dan membuka perbandingan PLC kompak vs modular Bab 10. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bit status kualitas/overflow yang disediakan modul analog.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: PLC Kompak versus Modular dan Arsitektur Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur memutuskan konstruksi fisik PLC terbaik berdasarkan ukuran aplikasi, kebutuhan ekspansi, kemudahan pemeliharaan, dan biaya total kepemilikan.</p>

  <details>
  <summary><h3>A. Karakteristik dan batas ideal PLC kompak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada karakteristik dan batas ideal plc kompak dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi aplikasi di mana PLC kompak memberi nilai ekonomi dan kepraktisan terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPU, PSU, dan I/O tetap menyatu dalam satu casing hemat ruang</li>
    <li>Keterbatasan jumlah modul ekspansi (lazim 2-8 modul tambahan)</li>
    <li>Jika satu kanal output relai mati permanen, seluruh unit sering diganti</li>
    <li>Harga awal rendah dan waktu perakitan singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PLC kompak (brick/micro PLC) unggul pada mesin berdiri sendiri (standalone) dengan jumlah I/O kecil-menengah (<40-60 titik) dan desain yang stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga syarat: I/O termasuk cadangan 20% muat dalam unit + ekspansi kecil, tidak butuh redundansi CPU, dan lokasi ruang panel sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem pompa booster 8 DI/6 DO/1 AI cocok memakai PLC kompak seharga Rp4 juta dibanding PLC modular Rp18 juta. Latihan: kelemahan perawatan terbesar PLC kompak? Jawaban: kerusakan internal PSU atau blok I/O menuntut penggantian seluruh unit CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan merek dagang tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pengenalan Bab 1.E. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai PLC kompak tanpa menyisakan satu pun kanal cadangan untuk pengembangan.</p>
  </details>

  <details>
  <summary><h3>B. Keunggulan PLC modular dan berbasis rak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keunggulan plc modular dan berbasis rak dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fleksibilitas konfigurasi, kapasitas tinggi, dan kemudahan penggantian parsial pada PLC modular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebebasan mencampur jenis modul DI/DO/AI/AO/komunikasi sesuai kebutuhan</li>
    <li>Penggantian per modul saat rusak tanpa melepas CPU</li>
    <li>Kapasitas ratusan hingga ribuan I/O dan multi-rak</li>
    <li>Mendukung fitur lanjut: redundansi CPU, hot-swap, kartu gerak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PLC modular memungkinkan insinyur merakit sistem tepat guna dari blok-blok terpisah (PSU, CPU, modul I/O, modul komunikasi) di atas DIN-rail atau rak backplane (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total slot dibutuhkan termasuk 20% slot kosong cadangan untuk ekspansi di masa depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 120 titik I/O pada pabrik makanan dengan campuran suhu RTD, arus 4-20 mA, dan output transistor disusun rapi di 1 rak modular 10 slot (2 slot tersisa untuk cadangan). Latihan: sebutkan manfaat slot kosong cadangan di rak? Jawaban: memungkinkan penambahan modul baru tanpa mengganti rak atau panel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur DCS skala kilang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.B mengenai backplane. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli modul I/O tepat pas jumlah slot rak sehingga tidak ada ruang kosong cadangan.</p>
  </details>

  <details>
  <summary><h3>C. Pertimbangan biaya: harga unit vs biaya panel &amp; TCO</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pertimbangan biaya: harga unit vs biaya panel &amp; tco dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan biaya investasi dan pemeliharaan jangka panjang antara satu PLC besar dan beberapa PLC kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya unit PLC, rak, modul, dan lisensi perangkat lunak</li>
    <li>Biaya pengawatan lapangan dan ukuran boks panel</li>
    <li>Biaya stok suku cadang (kesamaan platform mengurangi variasi)</li>
    <li>Biaya downtime saat satu unit utama rusak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya tidak berhenti di harga beli CPU; penghematan kabel dan keseragaman suku cadang sering kali jauh lebih besar daripada selisih harga perangkat keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tiga pos biaya: perangkat keras + rak, tenaga &amp; kabel lapangan, serta suku cadang kritis selama 5 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 PLC modular besar di satu titik butuh 2 km kabel menuju 4 mesin, sedangkan 4 unit kompak/remote I/O di tiap mesin memangkas kabel menjadi 200 m dan menghemat biaya instalasi. Latihan: mengapa menyeragamkan 1 keluarga PLC dalam satu pabrik menekan OPEX? Jawaban: stok suku cadang lebih sedikit dan teknisi hanya perlu menguasai 1 perangkat lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak impor atau kontrak distributor.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep TCO di Buku 13 Bab 16.A. Rujukan: Groover (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 4 merek PLC berbeda di satu lini pabrik hanya karena mengejar selisih harga 5%.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan topologi terpusat, terdistribusi, dan modular-hibrida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada perbedaan topologi terpusat, terdistribusi, dan modular-hibrida dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih penempatan kecerdasan kontrol sesuai geografi lini produksi dan risiko kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terpusat: satu CPU besar mengontrol seluruh lini</li>
    <li>Terdistribusi: tiap sub-mesin memiliki PLC sendiri dan saling berkomunikasi</li>
    <li>Isolasi kegagalan: satu PLC mati tidak menghentikan seluruh pabrik</li>
    <li>Koordinasi antar-PLC via jaringan industri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada arsitektur terdistribusi, tiap stasiun dapat diuji (FAT) dan dihidupkan secara mandiri sebelum digabung menjadi satu lini produksi utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan segmentasi: bila dua mesin dapat berjalan independen saat salah satunya diperbaiki, pertimbangkan PLC terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini 4 mesin (cuci, isi, tutup, label) memakai 4 PLC terhubung Ethernet sehingga saat mesin label diperbaiki, mesin cuci-isi-tutup tetap bisa disiapkan secara lokal. Latihan: kekurangan utama topologi terpusat murni pada pabrik sangat luas? Jawaban: satu gangguan CPU dapat melumpuhkan seluruh lini dan panjang kabel sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinkronisasi kamera gerak antar-PLC.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan analisis titik gagal tunggal di Buku 13 Bab 3.C. Rujukan: Groover (2019), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh pabrik dalam satu CPU tunggal tanpa cadangan hanya demi menyederhanakan pembelian.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan kompak vs modular vs remote I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada matriks keputusan kompak vs modular vs remote i/o dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rubrik objektif 5 kriteria untuk menetapkan arsitektur perangkat keras akhir sebelum pengadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah dan keragaman titik I/O (termasuk cadangan 20%)</li>
    <li>Sebaran jarak fisik antar-area mesin</li>
    <li>Kebutuhan ekspansi dalam 5 tahun mendatang</li>
    <li>Target waktu pemulihan (MTTR) dan suku cadang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan arsitektur harus dapat dipertanggungjawabkan secara teknis terhadap kapasitas, jarak kabel, dan kemampuan tim pemeliharaan setempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri bobot tiap kriteria (jumlah 100%) dan nilai opsi kompak, modular terpusat, atau modular + remote I/O pada skala 1-5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin pengemas tunggal dengan 28 I/O, jarak <5 m, tanpa rencana ekspansi mendapat skor tertinggi pada PLC kompak. Pabrik multi-area dengan 240 I/O dan jarak 60 m unggul pada modular + remote I/O. Latihan: sebutkan faktor paling menentukan untuk beralih ke remote I/O. Jawaban: jumlah I/O cukup besar pada jarak jauh dari panel utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan merek dagang spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur seleksi praktis di Bab 11. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arsitektur hanya berdasarkan kebiasaan proyek sebelumnya tanpa mengevaluasi jarak dan ekspansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kriteria dan Prosedur Sistematis Pemilihan PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan langkah demi langkah untuk menerjemahkan daftar I/O dan persyaratan mesin menjadi spesifikasi pembelian PLC yang lengkap dan bebas kekurangan.</p>

  <details>
  <summary><h3>A. Menghitung jumlah I/O beserta margin cadangan 20%</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menghitung jumlah i/o beserta margin cadangan 20% dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat rekapitulasi akurat titik DI, DO, AI, AO, dan kanal khusus berikut cadangan ekspansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan per jenis sinyal dan per level tegangan (24 VDC vs AC)</li>
    <li>Identifikasi modul khusus (RTD, termokopel, HSC, motion)</li>
    <li>Rumus $N_{\text{pasang}} = \lceil N_{\text{aktif}} \times 1,20 \rceil$</li>
    <li>Pembulatan ke ukuran standar modul (8, 16, atau 32 kanal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan cadangan dilakukan terpisah per jenis modul agar tidak terjadi kelebihan DI sementara AI justru habis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekap dari master I/O list -> kalikan tiap kategori dengan 1,20 (atau 1,25) -> bagi ukuran modul -> bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: butuh 42 DI, 28 DO, 10 AI, 4 AO. Setelah +20%: 50,4 DI (4 modul 16 = 64), 33,6 DO (3 modul 16 = 48), 12 AI (2 modul 8 = 16), 4,8 AO (2 modul 4 = 8). Latihan: butuh berapa modul 8 kanal AI untuk 18 pemancar aktif + cadangan 20%? Jawaban: $18 \times 1,2 = 21,6$, butuh 3 modul (24 kanal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harga satuan tiap ukuran modul.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan cadangan di Buku 13 Bab 9.B. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan DI dan DO menjadi satu angka total sehingga kekurangan modul analog terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan kapasitas memori, kecepatan CPU, dan bahasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada menentukan kapasitas memori, kecepatan cpu, dan bahasa dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan spesifikasi kinerja pemrosesan berdasarkan kompleksitas logika dan kebutuhan waktu scan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan instruksi bit dan kalkulasi floating-point</li>
    <li>Estimasi memori program, data, dan retentif plus margin 30%</li>
    <li>Dukungan bahasa IEC 61131-3:2025 (LD, FBD, SFC, ST)</li>
    <li>Kebutuhan interupsi siklik/perangkat keras</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan CPU dinyatakan dari waktu eksekusi per 1.000 instruksi bit atau waktu scan tipikal, bukan sekadar frekuensi clock GHz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kebutuhan terberat (mis. 500 baris ST + 8 loop PID + komunikasi HMI) dengan lembar data (datasheet) CPU dan sisakan minimal 30% ruang memori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin sortir cepat yang menuntut $T_{\text{scan}} < 5$ ms tidak boleh memakai CPU mikro ekonomis yang waktu eksekusinya 15 ms pada beban menengah. Latihan: standar bahasa apa yang disarankan diminta pada spesifikasi tender PLC? Jawaban: IEC 61131-3:2025.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas benchmark sintetis vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 2.B dan Bab 8. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih CPU semata-mata karena memiliki memori terbesar tanpa memeriksa waktu respons I/O.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan protokol komunikasi dan kompatibilitas ekosistem</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemilihan protokol komunikasi dan kompatibilitas ekosistem dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan PLC baru dapat berbicara dengan HMI, VFD, sensor cerdas, dan SCADA yang sudah ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Protokol wajib: Ethernet industri (PROFINET / EtherNet/IP / Modbus TCP)</li>
    <li>Kebutuhan port serial RS-485 (Modbus RTU) untuk instrumen lama</li>
    <li>Dukungan OPC UA server terintegrasi bila diperlukan Level 3</li>
    <li>Ketersediaan file deskripsi perangkat (GSD/EDS)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompatibilitas protokol menghemat biaya gateway tambahan dan menjaga kualitas diagnostik perangkat lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel kompatibilitas: daftar semua perangkat yang akan dihubungkan (HMI, VFD, meter daya, SCADA) dan centang protokol bawaan yang cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pabrik sudah memiliki 15 inverter EtherNet/IP, memilih PLC berdukungan EtherNet/IP asli jauh lebih sederhana daripada menambah converter Modbus-ke-EtherNet/IP. Latihan: apa peran file GSD/EDS dalam integrasi jaringan? Jawaban: mendeskripsikan parameter dan struktur I/O perangkat ke perangkat lunak rekayasa PLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi cloud MQTT (milik Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada Bab 3.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli PLC tanpa memeriksa apakah protokol HMI lama masih didukung.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria lingkungan, sertifikasi, dan ketersediaan jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kriteria lingkungan, sertifikasi, dan ketersediaan jangka panjang dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kesiapan fisik perangkat serta dukungan teknis lokal untuk masa pakai 10-20 tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas suhu kerja, kelembapan, getaran, dan ketinggian operasi</li>
    <li>Sertifikasi industri relevan (CE, UL, atau area berbahaya bila perlu)</li>
    <li>Status siklus hidup produk (wajib Active, hindari fase EOL)</li>
    <li>Ketersediaan layanan purna jual, lisensi, dan pelatihan lokal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat kelas Active dengan dukungan distributor lokal kuat menekan risiko downtime berkepanjangan dibanding produk murah tanpa stok suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lembar data lingkungan dan konfirmasi tertulis dari pemasok mengenai proyeksi masa dukungan produk minimal 10 tahun ke depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel luar ruangan tropis bersuhu dalam kabinet mencapai 52 °C tidak aman memakai PLC ber-rating maksimum 45 °C tanpa pendingin tambahan. Latihan: mengapa perangkat berstatus Mature/EOL harus dihindari untuk proyek baru? Jawaban: sulit mencari suku cadang baru dalam beberapa tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur sertifikasi produk pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan manajemen keusangan di Buku 13 Bab 12.E. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli seri PLC lama yang murah karena sedang dihentikan produksinya.</p>
  </details>

  <details>
  <summary><h3>E. Contoh lengkap lembar seleksi PLC satu kasus nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada contoh lengkap lembar seleksi plc satu kasus nyata dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh langkah Bab 11.A-D ke dalam satu lembar kerja pemilihan PLC yang siap ditenderkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil kasus: stasiun pencampuran dan pemompaan otomatis</li>
    <li>Rekapitulasi I/O + 20% dan daftar modul khusus</li>
    <li>Spesifikasi minimum CPU, PSU, protokol, dan lingkungan</li>
    <li>Ringkasan justifikasi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar seleksi resmi (specification sheet) mencegah perbedaan penawaran antar-vendor karena setiap pemasok menawar pada dasar teknis yang setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis enam blok: Identitas Aplikasi, Tabel I/O+20%, Anggaran PSU+30%, Spesifikasi CPU/Memori, Protokol Jaringan, dan Persyaratan Lingkungan/Dukungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stasiun pompa membutuhkan 24 DI, 16 DO transistor, 6 AI (4-20 mA), 2 AO (4-20 mA), 1 PSU 24 VDC 10 A, protokol Modbus TCP + EtherNet/IP, dan suhu kerja 0-55 °C. Latihan: sebutkan dua keuntungan membuat specification sheet netral merek sebelum tender. Jawaban: perbandingan harga adil dan terhindar dari ketergantungan satu vendor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi penawaran harga hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap pemilihan dan membuka instalasi panel dasar Bab 12. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan permintaan penawaran hanya berupa kalimat 'mohon kirim harga PLC untuk mesin pencampur'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Instalasi Panel dan Pengawatan (Wiring) Dasar PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip tata letak fisik panel PLC, pemisahan jalur kabel, pentanahan, pelabelan terminal, serta praktik pengawatan 24 VDC yang aman dan mudah dirawat.</p>

  <details>
  <summary><h3>A. Tata letak dalam panel dan zona bersih/kotor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada tata letak dalam panel dan zona bersih/kotor dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan komponen berdaya tinggi terpisah dari perangkat elektronik sensitif PLC dalam satu panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona panas/kotor (VFD, kontaktor besar, trafo) dan zona bersih (PLC, PSU, switch)</li>
    <li>Pemasangan PSU dan rak PLC dengan jarak bebas ventilasi atas-bawah</li>
    <li>Posisi terminal strip lapangan di bagian bawah/samping dekat jalur masuk kabel</li>
    <li>Jarak aman ruang bukaan pintu dan kerja teknisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan rak PLC di atas atau samping jauh dari sumber panas utama dan induksi magnet VFD memperpanjang umur komponen dan meredam derau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun diagram tata letak skala nyata: PSU/breaker utama -> rak PLC &amp; switch -> barisan relai perantara -> terminal strip kabel lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meletakkan inverter motor 15 kW tepat di bawah rak PLC tanpa pelat pemisah membuat panas naik langsung memanaskan CPU. Solusi: pindah inverter ke sisi berlawanan atau kompartemen terpisah. Latihan: di mana lokasi paling rapi untuk terminal strip tempat kabel lapangan masuk? Jawaban: di bagian bawah/samping dekat cable gland.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar desain panel switchgear tegangan menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pertimbangan panas Bab 3.E. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjejalkan perangkat terlalu rapat sehingga jari atau obeng teknisi sulit melepas terminal.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan saluran kabel (wiring duct) dan pengurangan EMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pemisahan saluran kabel (wiring duct) dan pengurangan emi dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah induksi tegangan dari kabel daya ke kabel sinyal analog dan komunikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kanal kabel daya (230/380 VAC, output VFD) dari kabel sinyal (24 VDC, 4-20 mA, Ethernet)</li>
    <li>Prinsip persilangan tegak lurus (90°) saat terpaksa melintas</li>
    <li>Penggunaan pelat sekat logam (metallic divider) pada kanal berdekatan</li>
    <li>Aturan radius tekuk minimum kabel Ethernet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan elektromagnetik dari kabel daya AC berarus tinggi atau keluaran PWM VFD menginduksi tegangan derau ke kabel sinyal paralel yang tidak berjarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga jarak pisah minimum 15-30 cm antara jalur kabel sinyal analog/data dan jalur daya besar; bila harus bersilangan, silangkan tepat 90°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyilangkan kabel Ethernet dan kabel motor 380 VAC tegak lurus 90° menurunkan kopling induktif secara drastis dibanding menariknya sejajar sejauh 2 meter. Latihan: akibatnya jika kabel Ethernet ditekuk tajam melebihi batas radiusnya? Jawaban: kerusakan pasangan terpilin dan meningkatnya error paket data.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kepatuhan emisi EMC laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kebersihan sinyal analog Bab 6.E. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh kabel panel ke satu kanal kabel besar tanpa sekat agar terlihat ringkas.</p>
  </details>

  <details>
  <summary><h3>C. Pentanahan (grounding) dan penyamaan potensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pentanahan (grounding) dan penyamaan potensial dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan sistem grounding panel yang benar agar pelindung kabel dan proteksi surja bekerja efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan busbar protective earth (PE) dan titik referensi 0 VDC</li>
    <li>Koneksi kabel pendek dan berpenampang lebar dari pintu panel ke bodi</li>
    <li>Penghubungan pelat dasar (mounting plate) ke titik PE tunggal (star ground)</li>
    <li>Bahaya loop tanah (ground loop)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem grounding titik bintang (star grounding) menyatukan semua jalur proteksi ke satu busbar PE induk agar tidak timbul beda potensial antar-titik logam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dengan ohmmeter saat daya mati bahwa tahanan antara rel DIN PLC, rangka panel, dan busbar PE mendekati 0 Ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat belakang panel yang dicat tebal membuat baut grounding rak PLC tidak terhubung baik; mengikis cat di titik kontak atau memakai washer bergigi memastikan koneksi logam langsung. Latihan: mengapa pintu panel logam yang memasang HMI harus diberi kabel bonding PE fleksibel? Jawaban: menjamin jalur aman jika terjadi kontak tegangan dan menyamakan potensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran tahanan tanah elektroda halaman gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi grounding shield analog Bab 6.E. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan engsel pintu panel sebagai satu-satunya jalur pentanahan.</p>
  </details>

  <details>
  <summary><h3>D. Pengawatan 24 VDC, ferrule, dan pelabelan dua ujung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengawatan 24 vdc, ferrule, dan pelabelan dua ujung dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga kerapian, kekencangan kontak mekanis, dan kemudahan pelacakan setiap kabel dalam panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan ferrule (bootlace ferrule) pada kabel serabut di terminal sekrup/spring</li>
    <li>Konsistensi kode warna kabel (mis. biru tua = +24 VDC, biru tua-putih = 0 VDC, merah = AC kontrol, kuning-hijau = PE)</li>
    <li>Pelabelan kabel di kedua ujung (kode tujuan atau nomor kawat sesuai skema)</li>
    <li>Uji tarik ringan (tug test) setiap kabel setelah dikencangkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ferrule mencegah helai tembaga serabut terlepas dan menimbulkan hubung singkat dengan terminal di sebelahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label identik atau label asal-tujuan pada jarak 2-3 cm dari ujung ferrule dan cocokkan 100% dengan skema listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel sinyal `I0.3` diberi label `103` di terminal PLC dan `103` di terminal strip lapangan sehingga teknisi tidak perlu menarik-narik kabel untuk melacaknya. Latihan: bahaya terbesar kabel serabut tanpa ferrule pada terminal sekrup? Jawaban: serabut keluar menyentuh terminal tetangga atau patah terjepit sekrup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode warna kabel lokal semua negara secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kemudahan diagnosis Bab 14 dan 15. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan sekrup terminal menjepit isolasi plastik kabel, bukan bagian tembaganya.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pemeriksaan fisik sebelum penyalaan pertama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada daftar periksa pemeriksaan fisik sebelum penyalaan pertama dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan verifikasi aman tanpa tegangan (cold check) sebelum menaikkan MCB suplai panel PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji visual benda asing (potongan kabel, serbuk bor logam di atas rak PLC)</li>
    <li>Uji kontinuitas antar-jalur daya untuk memastikan tidak ada hubung singkat</li>
    <li>Verifikasi polaritas terminal `+24 V` dan `0 V` pada seluruh modul</li>
    <li>Verifikasi kekencangan baut terminal dan pemasangan sekering sesuai rating</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Serbuk bor logam (gram besi) yang jatuh ke dalam kisi ventilasi modul PLC saat perakitan panel adalah penyebab umum hubung singkat saat daya pertama kali dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan seluruh panel dengan penyedot debu industri (bukan udara tiup bertekanan ke arah celah modul) lalu centang semua butir cold check sebelum menyalakan daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan ohmmeter menemukan resistansi 0,2 Ω antara `+24 V` dan `0 V` akibat satu label kawat menjepit serabut tembaga; diperbaiki sebelum PSU diaktifkan. Latihan: mengapa dilarang meniup serbuk logam dengan semprotan udara ke arah rak PLC? Jawaban: meniup partikel konduktif masuk lebih dalam ke PCB modul.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji dielektrik tegangan tinggi (hi-pot test).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap instalasi dasar sebelum keamanan dan proteksi Bab 13. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan panel sesaat setelah baut terakhir dikencangkan tanpa membersihkan sisa potongan kabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Sirkuit, Keamanan Fisik, dan Pengantar Keamanan OT PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lapisan perlindungan elektrik (MCB/sekering/SPD) serta pengamanan akses fisik dan siber dasar pada perangkat keras PLC menurut NIST SP 800-82 Rev. 3 (2023).</p>

  <details>
  <summary><h3>A. Proteksi arus lebih dan surja (SPD) pada suplai PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada proteksi arus lebih dan surja (spd) pada suplai plc dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi PSU dan modul I/O terhadap hubung singkat serta lonjakan tegangan transien dari jaringan listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan MCB/sekering cepat sesuai arus nominal suplai</li>
    <li>Pemisahan MCB suplai PLC dari MCB beban solenoida dan pemanas</li>
    <li>Peran Surge Protective Device (SPD) pada masukan AC 230 V</li>
    <li>Koordinasi proteksi agar gangguan kecil tidak memadamkan CPU</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan MCB untuk PSU logika PLC dan MCB untuk beban eksternal memastikan satu katup korslet hanya memutus cabang katup sementara CPU tetap hidup melaporkan alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang SPD tipe 2/3 di panel kontrol jika sumber daya rentan sambaran petir tidak langsung atau transien penyalaan motor besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hubung singkat pada sensor luar ruangan memutus MCB cabang 2 A sensor, sedangkan CPU dan HMI tetap aktif menampilkan alarm `24V Field Fault`. Latihan: mengapa tidak disarankan menyatukan motor kipas panel dan PSU PLC dalam satu MCB? Jawaban: gangguan motor kipas ikut mematikan kontrol utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan arus hubung singkat kA instalasi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata letak pengawatan Bab 12. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sekering 16 A untuk melindungi kabel tipis 0,5 mm² di sirkuit kontrol.</p>
  </details>

  <details>
  <summary><h3>B. Proteksi tombol darurat (E-Stop) berbasis perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada proteksi tombol darurat (e-stop) berbasis perangkat keras dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip pemutusan energi aman yang independen dari logika CPU PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak Normally Closed (NC) pada tombol E-Stop (fail-safe saat kabel putus)</li>
    <li>Pemanfaatan Safety Relay eksternal untuk memutus suplai output/kontaktor</li>
    <li>Umpan balik status E-Stop menuju satu terminal DI PLC hanya untuk indikasi HMI</li>
    <li>Prosedur reset terkonfirmasi manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tombol E-Stop hanya dihubungkan ke terminal DI PLC biasa tanpa memutus daya kontaktor lewat relai keselamatan, hang pada CPU dapat menggagalkan penghentian darurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pakai prinsip pemutusan perangkat keras (hardwired safety stop) pada beban berbahaya dan gunakan sinyal bantu ke PLC hanya untuk laporan alarm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel dari tombol E-Stop NC terputus; karena sirkuit mengandalkan kontak tertutup, relai keselamatan langsung jatuh dan mematikan motor meskipun tidak ada yang menekan tombol. Latihan: mengapa tombol E-Stop wajib memakai kontak NC? Jawaban: agar kondisi kabel putus langsung terbaca sebagai perintah berhenti aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan desain kategori keselamatan ISO 13849-1 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemisahan interlock di Buku 13 Bab 9.C dan Bab 15.B. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan tombol E-Stop menggunakan kontak NO ke PLC biasa tanpa relai keselamatan.</p>
  </details>

  <details>
  <summary><h3>C. Keamanan fisik panel dan sakelar mode CPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada keamanan fisik panel dan sakelar mode cpu dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah perubahan program atau penghentian mesin tanpa izin langsung dari lantai pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci fisik pintu panel PLC</li>
    <li>Penguncian sakelar kunci (key switch) CPU di posisi RUN</li>
    <li>Penutup fisik port Ethernet dan slot kartu memori tak terpakai</li>
    <li>Pencatatan akses masuk ruang panel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keamanan fisik adalah lapisan pertahanan pertama: siapa pun yang bisa mencolok kabel langsung ke port pemrogram CPU dapat menghentikan mesin atau mengunggah logika berbahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lepas kunci sakelar mode RUN dari CPU setelah komisioning selesai dan simpan di lemari terkunci pengawas pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: port Ethernet kosong pada switch di dalam panel ditutup dengan port blocker fisik sehingga kabel laptop tak dikenal tidak dapat ditancapkan dengan mudah. Latihan: mengapa slot kartu SD pada CPU PLC perlu dilindungi? Jawaban: mencegah penyalinan atau penggantian program tanpa otorisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pengawasan kamera CCTV gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada prinsip NIST SP 800-82 Rev. 3 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pintu panel kontrol terbuka terus-menerus demi alasan 'kipas dingin'.</p>
  </details>

  <details>
  <summary><h3>D. Kata sandi CPU, proteksi proyek, dan akses jaringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kata sandi cpu, proteksi proyek, dan akses jaringan dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengamankan akses logis ke perangkat lunak PLC tanpa menghambat pemulihan saat darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti kata sandi bawaan pabrik pada CPU dan switch industri</li>
    <li>Tingkatan akses baca (read-only/HMI) vs tulis/unduh program</li>
    <li>Penyimpanan aman kata sandi di pengelola sandi pabrik (bukan hanya di kepala 1 orang)</li>
    <li>Menonaktifkan layanan protokol lama tak terpakai (mis. Telnet/FTP)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>NIST SP 800-82 Rev. 3 (2023) menekankan penonaktifan layanan yang tidak dibutuhkan serta penggantian kredensial bawaan untuk memperkecil permukaan serangan perangkat OT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan pemisahan hak akses: perangkat HMI hanya boleh membaca/menulis daftar tag operasi yang diizinkan, bukan mengunduh ulang logika CPU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menutup akses tulis bebas pada PLC mencegah komputer tak dikenal di jaringan pabrik mengubah isi DB atau memaksa CPU ke mode STOP. Latihan: risiko jika kata sandi PLC hanya diketahui satu teknisi? Jawaban: pemulihan pabrik lumpuh bila teknisi tersebut tidak tersedia saat darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi firewall perimeter kompleks (lihat Buku 13 Bab 13 &amp; Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola RBAC Buku 13 Bab 11.D. Rujukan: NIST SP 800-82 Rev. 3 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata sandi default pabrikan atau menuliskan kata sandi admin di label depan CPU.</p>
  </details>

  <details>
  <summary><h3>E. Pengelolaan pembaruan firmware PLC secara aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengelolaan pembaruan firmware plc secara aman dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan siklus verifikasi ketat sebelum memperbarui firmware CPU atau modul komunikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca catatan rilis (release notes) dan alasan keamanan/bug fix</li>
    <li>Cadangan penuh proyek dan firmware versi lama sebelum mulai</li>
    <li>Menjaga suplai daya stabil (UPS) selama proses pembaruan</li>
    <li>Uji pasca-update pada waktu henti terencana (shutdown)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan listrik atau file rusak saat memperbarui firmware dapat melumpuhkan CPU PLC sementara atau permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memperbarui firmware hanya karena ada versi lebih baru jika sistem berjalan stabil tanpa kerentanan kritis; selalu uji dulu di unit cadangan bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaruan firmware untuk menutup celah keamanan kritis pada modul Ethernet dijadwalkan saat shutdown tahunan dengan UPS terpasang pada CPU. Latihan: apa akibat paling berbahaya bila listrik padam di tengah proses flashing firmware? Jawaban: korupsi memori sistem CPU hingga modul tidak bisa booting.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pembaruan OTA perangkat IoT konsumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab proteksi dan membuka bab pemeliharaan perangkat keras Bab 14. Rujukan: NIST SP 800-82 Rev. 3 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan update firmware jarak jauh saat lini produksi sedang beroperasi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemeliharaan Perangkat Keras dan Cadangan Sistem PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tindakan perawatan rutin untuk menjaga keandalan CPU, modul I/O, dan catu daya serta prosedur penggantian modul yang aman.</p>

  <details>
  <summary><h3>A. Jadwal pemeriksaan preventif perangkat keras PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada jadwal pemeriksaan preventif perangkat keras plc dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rutinitas inspeksi bulanan hingga tahunan sesuai risiko lingkungan pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kebersihan filter kipas dan suhu internal kabinet</li>
    <li>Pengecekan LED status daya, RUN, ERROR, dan indikator baterai</li>
    <li>Inspeksi visual perubahan warna/hangus pada terminal dan relai</li>
    <li>Pencatatan riwayat alarm diagnostik buffer CPU</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan visual dan suhu teratur mendeteksi penuaan komponen (seperti terminal longgar atau kipas seret) jauh sebelum menyebabkan shutdown tak terencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan formulir PM sederhana 1 halaman yang membandingkan suhu panel saat ini terhadap batas maksimum desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kipas filter panel macet menyebabkan suhu naik dari 34 °C ke 53 °C; penggantian kipas seharga Rp250.000 menyelamatkan PSU dan CPU dari kegagalan dini. Latihan: mengapa buffer diagnostik CPU sebaiknya diperiksa rutin? Jawaban: mengungkap gangguan sesaat berulang yang belum sampai mematikan lini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pelumasan mesin mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin pemeliharaan Buku 13 Bab 12.A ke tingkat modul. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka panel hanya ketika mesin sudah terlanjur berhenti total.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur penggantian modul I/O dan PSU yang rusak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada prosedur penggantian modul i/o dan psu yang rusak dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengganti modul rusak dengan aman tanpa memperluas kerusakan atau salah sambung kabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil foto dan verifikasi label tiap kabel sebelum melepas terminal</li>
    <li>Matikan daya (LOTO) bila modul bukan tipe hot-swap</li>
    <li>Cocokkan nomor katalog persis dan revisi firmware modul pengganti</li>
    <li>Uji fungsi tiap kanal pada modul baru sebelum menyerahkan kembali ke produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan terminal blok yang dapat dilepas (removable terminal block) pada PLC modular mempercepat penggantian modul menjadi hitungan menit tanpa membongkar satu per satu kabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman: LOTO -> verifikasi ketiadaan tegangan -> lepas blok terminal -> tukar modul -> pasang kembali -> nyalakan -> cek LED &amp; loop check singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modul DO 16 kanal mengalami kerusakan pada 3 kanal; teknisi melepas blok terminal berlabel, mengganti modul dengan nomor katalog sama, dan menguji ulang 16 kanal dalam 15 menit. Latihan: mengapa mencocokkan revisi firmware penting saat mengganti CPU? Jawaban: memastikan file cadangan proyek dapat diunduh ulang tanpa error kompatibilitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan komponen papan PCB internal modul.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong efisiensi suku cadang kritis Buku 13 Bab 12.C. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel ke modul pengganti berdasarkan ingatan tanpa foto atau label.</p>
  </details>

  <details>
  <summary><h3>C. Pencadangan proyek, konfigurasi perangkat keras, dan firmware</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pencadangan proyek, konfigurasi perangkat keras, dan firmware dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin seluruh berkas penting tersedia untuk membangun ulang PLC yang rusak total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek sumber lengkap (program, tabel tag, komentar, konfigurasi I/O)</li>
    <li>Nilai aktual variabel retentif/resep saat berjalan (data snapshot)</li>
    <li>File konfigurasi jaringan (GSD/EDS) dan versi software pemrogram</li>
    <li>Penyimpanan terpisah sesuai prinsip 3-2-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Salinan program tanpa data snapshot nilai kalibrasi dan setpoint aktual mengharuskan operator melakukan penyesuaian ulang dari nol setelah CPU diganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan paket arsip bertanggal (`[Mesin]_[YYYY-MM-DD]_[Rev].zip`) lengkap dengan daftar versi perangkat lunak yang dipakai membukanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sesudah kalibrasi parameter PID dan offset sensor selesai saat komisioning, engineer mengunggah dan menyimpan data snapshot bersama arsip proyek. Latihan: mengapa salinan program hasil upload langsung dari CPU saja kadang kurang lengkap? Jawaban: pada beberapa PLC klasik, komentar dan nama simbol tidak tersimpan di dalam CPU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem manajemen versi otomatis berbayar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Buku 13 Bab 12.B ke detail PLC. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu laptop pemeliharaan tunggal tanpa salinan di server cadangan.</p>
  </details>

  <details>
  <summary><h3>D. Pengujian ulang (restore drill) pada unit cadangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pengujian ulang (restore drill) pada unit cadangan dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan file cadangan dan laptop pemeliharaan benar-benar berfungsi saat dibutuhkan darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji kabel pemrogram dan antarmuka Ethernet pada CPU cadangan</li>
    <li>Memverifikasi ketersediaan lisensi software offline</li>
    <li>Mengukur waktu pemulihan nyata (RTO)</li>
    <li>Memeriksa apakah file proyek terbuka tanpa pesan plugin hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemulihan (restore drill) membongkar masalah tersembunyi seperti lisensi software kedaluwarsa, kabel rusak, atau file korup saat lini masih berjalan santai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji unduh (download) minimal setahun sekali ke perangkat uji/cadangan di bengkel pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat latihan tahunan ditemukan bahwa laptop baru tidak memiliki driver adaptor serial lama; masalah diselesaikan jauh sebelum keadaan darurat terjadi. Latihan: apa yang diukur oleh RTO? Jawaban: waktu maksimum untuk mengembalikan PLC ke kondisi operasional penuh dari cadangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji bencana penuh skala TI perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelemahan dokumentasi pada Buku 13 Bab 14.D. Rujukan: NIST SP 800-82 Rev. 3 (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Baru memeriksa kompatibilitas kabel pemrogram ketika mesin produksi sudah mati tengah malam.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan suku cadang perangkat keras PLC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada daftar periksa kesiapan suku cadang perangkat keras plc dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah minimum PSU, CPU, dan modul I/O kritis yang harus disimpan dengan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi A (menghentikan seluruh lini, lead time > 2 minggu)</li>
    <li>Penyimpanan dalam kantong anti-statis (ESD) pada ruang kering</li>
    <li>Pemberian label nomor katalog dan kompatibilitas mesin</li>
    <li>Rotasi uji agar baterai/kapasitor cadangan tidak rusak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen elektronik semikonduktor PLC sangat peka terhadap pelepasan muatan statis (ESD) sehingga harus selalu disimpan dan ditangani sesuai prosedur anti-statis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimal simpan 1 unit untuk setiap tipe PSU, CPU, dan modul I/O unik yang berstatus titik gagal tunggal di lini kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik memiliki 5 lini yang memakai tipe modul DI yang sama; menyimpan 2 unit cadangan di rak ESD sudah melindungi kelima lini. Latihan: mengapa papan modul PLC tidak boleh diletakkan langsung di atas meja plastik biasa? Jawaban: berpotensi menyimpan muatan listrik statis yang merusak chip IC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen inventaris akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan perawatan dan membuka diagnosis gangguan sistematis Bab 15. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan modul PLC cadangan tanpa bungkus di laci bersama perkakas besi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Diagnosis Gangguan (Troubleshooting) Perangkat Keras PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnostik terstruktur dari gejala LED dan pembacaan multimeter untuk melokalisasi gangguan pada daya, sensor, modul DI/DO/AI/AO, atau CPU.</p>

  <details>
  <summary><h3>A. Alur diagnostik lima langkah dari catu daya hingga logika</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada alur diagnostik lima langkah dari catu daya hingga logika dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan sumber gangguan perangkat keras secara cepat tanpa menebak atau mengganti modul sembarangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Cek daya (AC masuk, output 24 VDC, sekering)</li>
    <li>Langkah 2: Cek LED status CPU (RUN, STOP, SF, BF)</li>
    <li>Langkah 3: Cek LED kanal I/O dan ukur tegangan langsung di terminal</li>
    <li>Langkah 4-5: Cek buffer diagnostik CPU dan bandingkan logika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data lapangan menunjukkan sebagian besar gangguan sistem PLC berasal dari perangkat luar (sensor, kabel, aktuator, catu daya) dan bukan kerusakan internal CPU (Bolton, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ukur tegangan dengan multimeter terhadap titik referensi `0 VDC` yang benar sebelum memutuskan suatu modul rusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder tidak bergerak. Langkah 3 menunjukkan LED output `Q0.4` menyala dan terminal mengeluarkan 24 VDC, tetapi koil solenoida mati -> kerusakan ada pada kabel ke katup atau koil terbakar, bukan modul DO. Latihan: bila LED `Q0.4` menyala tapi tegangan terminal 0 V, apa penyebab yang mungkin? Jawaban: sekering grup putus, suplai COM hilang, atau kontak relai internal rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan rangkaian elektronik mikroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis seluruh Bab 1-6. Rujukan: Bolton (2015), Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti CPU PLC senilai puluhan juta rupiah sebelum mengukur tegangan 24 VDC.</p>
  </details>

  <details>
  <summary><h3>B. Troubleshooting modul DI dan sensor lapangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada troubleshooting modul di dan sensor lapangan dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis input yang selalu `0`, selalu `1`, atau berkedip tak menentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji loop: hubungkan sementara jumper terkendali dari +24 V (untuk PNP) ke terminal DI</li>
    <li>Bila LED DI menyala saat uji jumper -> modul sehat, masalah di sensor/kabel</li>
    <li>Memeriksa ketidaksesuaian NPN vs PNP</li>
    <li>Mengukur jatuh tegangan akibat kontak oksidasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji substitusi sederhana pada terminal input memisahkan secara tegas antara kesalahan perangkat lapangan (Level 0) dan kesalahan modul input (Level 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan: ukur tegangan di terminal DI -> cek polaritas COM -> isolasi kabel lapangan -> uji manual terminal DI sesuai skema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor proximity tidak mengaktifkan `I0.2`. Saat sensor dilepas dan `+24 V` dihubungkan singkat ke `I0.2`, LED menyala -> terbukti modul sehat dan kabel atau sensor rusak. Latihan: mengapa sinyal DI bisa terus membaca `1` padahal sensor mati? Jawaban: hubung singkat ke +24 V pada kabel, arus bocor sensor 2-kabel, atau bit sedang di-force.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas servis internal sensor laser.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pengetahuan Bab 4.B. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira modul input rusak saat penyebab sebenarnya adalah bit tersebut masih berstatus forced di program.</p>
  </details>

  <details>
  <summary><h3>C. Troubleshooting modul DO dan beban aktuator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada troubleshooting modul do dan beban aktuator dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melokalisasi output yang tidak menggerakkan beban atau tetap menyala saat perintah `0`.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah bit logika = `1`, LED kanal = ON, dan tegangan terminal = 24 V/230 V</li>
    <li>Uji beban langsung dengan suplai terpisah (bila aman)</li>
    <li>Periksa kontak relai lengket (welded contact) yang membuat output selalu ON</li>
    <li>Periksa kondisi sekering cabang dan dioda flyback</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontak relai output yang melengkung/lengket akibat lonjakan arus membuat beban tetap menyala meskipun LED indikator output dan bit logika PLC sudah bernilai `0`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan multimeter pada mode tegangan (bukan resistansi saat berdaya) di antara terminal DO dan `0 V` / Netral beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor konveyor gagal berhenti walaupun bit `Q0.1 = 0`; pemeriksaan menunjukkan kontak interposing relay lengket sehingga harus diganti. Latihan: jika arus output terlalu kecil untuk menyalakan solenoida tapi multimeter menunjukkan 24 V saat dilepas, curigai apa? Jawaban: resistansi tinggi pada sambungan kendor atau batas PSU tercapai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan kumparan motor listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pengetahuan Bab 5. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut kabel beban saat arus besar mengalir sehingga menimbulkan busur api pada terminal.</p>
  </details>

  <details>
  <summary><h3>D. Troubleshooting modul AI/AO dan gangguan derau</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada troubleshooting modul ai/ao dan gangguan derau dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi penyebab pembacaan analog mentok minimum, maksimum, bernilai nol, atau melompat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus 0 mA -> kabel putus, PSU loop mati, atau sekering loop putus</li>
    <li>Arus >20 mA (overflow) -> sensor rusak atau hubung singkat</li>
    <li>Nilai melompat acak -> ground loop, shield buruk, atau induksi VFD</li>
    <li>Penggunaan alat kalibrator injeksi 4-20 mA untuk mengisolasi modul AI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Injeksi arus terkalibrasi (4, 12, 20 mA) langsung ke terminal modul AI memastikan apakah modul membaca akurat atau mengalami kerusakan konverter A/D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur arus loop secara seri (atau ukur tegangan melintasi resistor shunt presisi 250 Ω: 4 mA = 1,0 V; 12 mA = 3,0 V; 20 mA = 5,0 V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemancar suhu menampilkan `-32768` atau `0 mA`; pengukuran loop membuktikan kabel di kotak sambung terputus. Latihan: berapa tegangan melintasi resistor beban 250 Ω jika arus sinyal 12 mA? Jawaban: $0,012 \times 250 = 3,0$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur perbaikan termokopel rusak.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 6.A dan 6.E. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur arus 4-20 mA secara paralel seperti mengukur tegangan sehingga berisiko membakar sekering multimeter.</p>
  </details>

  <details>
  <summary><h3>E. Membaca buffer diagnostik CPU dan gangguan intermiten</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada membaca buffer diagnostik cpu dan gangguan intermiten dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan pemicu trip acak, bus fault sesaat, dan error pemrograman melalui catatan sistem internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Informasi inti di diagnostic buffer: stempel waktu, kode kejadian, slot/alamat terdampak</li>
    <li>Membedakan kejadian pertama (root cause) dari rentetan akibat</li>
    <li>Mengatasi gangguan intermiten dengan tren tegangan suplai/memori</li>
    <li>Pencatatan hasil temuan dalam logbook pemeliharaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buffer diagnostik merekam kejadian perangkat keras dan sistem secara berurutan sehingga dapat diperiksa meski mesin sudah sempat dinyalakan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspor isi buffer diagnostik ke file teks segera setelah insiden sebelum melakukan reset atau matikan daya berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin berhenti seminggu sekali tanpa alasan jelas; buffer diagnostik mengungkap `I/O access error on slot 4` setiap jam 14.00 saat suhu panel memuncak, mengarah pada modul AI yang tidak stabil saat panas. Latihan: manfaat utama mengekspor diagnostic buffer? Jawaban: menyimpan bukti kronologis sebelum tertimpa kejadian baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penafsiran kode hex seluruh vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan troubleshooting perangkat keras sebelum studi kesalahan &amp; keselamatan Bab 16. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus isi diagnostic buffer sebelum membaca kejadian paling awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Katalog Kesalahan Umum Perangkat Keras dan Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan teknis paling sering memicu kerusakan modul, pembacaan salah, atau bahaya keselamatan saat merancang dan mengoperasikan perangkat keras PLC.</p>

  <details>
  <summary><h3>A. Salah tegangan dan polaritas pada terminal I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada salah tegangan dan polaritas pada terminal i/o dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kerusakan permanen akibat memasukkan tegangan AC ke modul DC atau membalik polaritas sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan 230 VAC ke input 24 VDC</li>
    <li>Menukar sensor NPN dan PNP pada satu grup COM</li>
    <li>Lupa mengecek tegangan koil relai perantara (24 VDC vs 24 VAC)</li>
    <li>Konsekuensi biaya dan waktu henti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar modul DC memiliki toleransi tegangan maksimum di sekitar 30 VDC; paparan singkat ke 230 VAC langsung merusak dioda, resistor, dan optokopler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tempel label jelas tegangan kerja pada tiap baris terminal strip dan gunakan tipe/warna blok berbeda antara AC dan DC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti koil solenoida 24 VDC dengan stok 24 VAC menyebabkan solenoida berdengung keras dan tidak bekerja normal (atau sebaliknya koil AC di DC cepat panas terbakar). Latihan: apa yang terjadi bila sensor PNP dihubungkan ke modul DI sourcing? Jawaban: input tidak pernah aktif karena kedua sisi sama-sama menyediakan +24 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema penomoran kabel listrik lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah ulang kesalahan Bab 4.B dan 4.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil koil relai pengganti hanya melihat angka '24' tanpa mengecek tulisan AC atau DC.</p>
  </details>

  <details>
  <summary><h3>B. Overload grup output dan lupa proteksi beban induktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada overload grup output dan lupa proteksi beban induktif dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kegagalan dini transistor output dan reset CPU acak akibat lonjakan tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyalakan seluruh kanal DO melampaui batas arus grup COM</li>
    <li>Menghilangkan dioda flyback pada solenoida DC</li>
    <li>Lupa RC snubber pada kontaktor AC dekat PLC</li>
    <li>Pemasangan relai perantara sebagai solusi standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus balik beban induktif tanpa penekan dapat menembus tegangan balik transistor output maupun menumpang pada rel daya 24 VDC hingga me-reset CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit akhir seluruh output: cek arus total per grup <= 80% rating dan pastikan setiap koil memiliki proteksi lonjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah 4 katup baru pada grup DO lama yang sudah mendekati batas membuat sekering grup putus tiap kali seluruh katup aktif bersamaan. Latihan: mengapa gangguan CPU restart sering muncul tepat saat kontaktor besar mati? Jawaban: lonjakan induktif (back-EMF) menyebar ke catu daya atau kabel sinyal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlindungan petir gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk ulang pada Bab 5.B dan 5.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti sekering 2 A yang putus terus dengan sekering 10 A tanpa mencari penyebab beban berlebih.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan batas scan cycle dan filter input</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada mengabaikan batas scan cycle dan filter input dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kegagalan sistem akibat salah menaksir kecepatan sinyal lapangan terhadap waktu respons PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaruh sensor putaran tinggi di modul DI standar berfilter 10 ms</li>
    <li>Memilih relai mekanis lambat untuk kendali presisi milidetik</li>
    <li>Menghitung waktu respons hanya memakai $T_{\text{scan,avg}}$</li>
    <li>Lupa menambahkan jeda jaringan remote I/O</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan akibat salah hitung scan cycle bersifat acak dan sulit dilihat teknisi karena mesin tampak bekerja normal pada kecepatan rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji mesin pada kecepatan produksi maksimum +10% (over-speed test) saat komisioning untuk membuktikan tidak ada pulsa yang hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin pengemas lolos uji pada 30 kotak/menit tetapi melewatkan 1 dari 10 kotak saat dinaikkan ke 80 kotak/menit karena filter input masih 10 ms. Latihan: kondisi terburuk apa yang harus selalu dipakai? Jawaban: $T_{\text{worst}}$ menggunakan $T_{\text{scan,max}}$ dan kecepatan lini maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi waktu lewat algoritma prediktif.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7 dan Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem aman hanya karena uji lambat berjalan mulus.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan pentanahan dan kopling derau pada kabel analog</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada kesalahan pentanahan dan kopling derau pada kabel analog dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatasi angka pembacaan suhu/tekanan/level yang bergoyang tanpa mengganti instrumen sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan shield di kedua ujung (memicu ground loop)</li>
    <li>Mengikat kabel 4-20 mA bersama kabel daya inverter motor</li>
    <li>Menyatukan ground sinyal dengan ground beban berat pada baut berkarat</li>
    <li>Tidak mengisolasi bagian logam sensor bila perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan analog yang bergoyang tidak stabil saat motor menyala adalah tanda khas gangguan elektromagnetik (EMI) atau ground loop, bukan kerusakan sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji cepat: matikan sementara inverter motor di dekatnya; bila angka langsung tenang, masalah pasti interferensi pengawatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melepas salah satu ujung shield di sisi kotak sambung lapangan langsung menghentikan fluktuasi tekanan ±0,8 bar menjadi stabil ±0,02 bar. Latihan: warna kabel umum bagi jalur PE (protective earth)? Jawaban: kuning-hijau.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter frekuensi tinggi RF.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk ulang pada Bab 6.E dan 12.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah rata-rata perangkat lunak sangat besar untuk menyembunyikan derau kabel alih-alih memperbaiki grounding.</p>
  </details>

  <details>
  <summary><h3>E. Pelanggaran keselamatan start ulang dan bypass permanen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada pelanggaran keselamatan start ulang dan bypass permanen dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan larangan perangkat keras yang dapat membahayakan nyawa operator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan E-Stop hanya pada layar sentuh HMI</li>
    <li>Membuat bit Start motor bersifat retentif saat blackout</li>
    <li>Meninggalkan jumper fisik atau force bit aktif pasca-perbaikan</li>
    <li>Melakukan pekerjaan wiring panel tanpa LOTO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keselamatan fisik pekerja tidak boleh bergantung sepenuhnya pada perangkat lunak PLC standar yang bisa hang atau tertimpa perubahan logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit setiap panel saat serah terima dan berkala tiap shift: pastikan tidak ada jumper liar, tidak ada force aktif, dan tombol E-Stop memutus daya secara keras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah perbaikan limit switch selesai, teknisi lupa melepas kawat jumper di terminal sehingga pintu mesin tetap dianggap tertutup padahal terbuka. Latihan: apa tindakan wajib sebelum melepas atau mengencangkan terminal kabel berdaya? Jawaban: terapkan LOTO dan verifikasi nol tegangan dengan alat ukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan peraturan K3 ketenagakerjaan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan prinsip keselamatan Bab 2.C, 13.B, dan Buku 13 Bab 15.A. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penggunaan sarung tangan biasa cukup menggantikan prosedur LOTO.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Desain Perangkat Keras PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh materi Buku 14 pada lima skenario perancangan perangkat keras dan pemilihan modul PLC di industri nyata.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Stasiun sortir kotak berkecepatan sedang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada studi kasus 1: stasiun sortir kotak berkecepatan sedang dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang modul DI/DO, filter input, dan verifikasi waktu respons pada konveyor 1,8 m/s.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: 6 sensor fotolistrik (PNP, 24 VDC), 4 tombol operasi, 2 limit switch</li>
    <li>Output: 3 solenoida dorong (24 VDC, switching tinggi), 2 lampu indikator, 1 sinyal motor</li>
    <li>Cek lebar pulsa kotak 50 mm pada 1,8 m/s (27,8 ms)</li>
    <li>Pemilihan output transistor + proteksi dioda flyback</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kecepatan 1,8 m/s, kotak 50 mm melewati sensor selama $0,05 / 1,8 = 27,8$ ms sehingga membutuhkan filter cepat dan output transistor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan PLC kompak cepat (DI filter 0,5 ms, DO transistor, $T_{\text{scan,max}} = 5$ ms). Hitung $T_{\text{worst}} = 0,5 + 10 + 0,5 = 11$ ms (jauh di bawah 27,8 ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil: total 12 DI + 20% = 15 (pilih 16 DI) dan 6 DO + 20% = 8 (pilih 8 DO transistor). Anggaran PSU 24 VDC: 2,8 A + 30% = 3,64 A (pilih 5 A). Latihan: mengapa output relai dihindari pada solenoida dorong ini? Jawaban: frekuensi switching tinggi cepat menghabiskan umur kontak dan responsnya lebih lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika pelacakan antrean kotak di Ladder (Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4, 5, 8, dan 11. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai filter input default 10 ms hingga margin terhadap 27,8 ms menyempit.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Tangki pencampur dengan sinyal analog campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada studi kasus 2: tangki pencampur dengan sinyal analog campuran dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung modul AI/AO, penskalaan, dan pemisahan grounding pada proses batch kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal: 2 pemancar level (4-20 mA), 2 RTD Pt100, 1 flowmeter pulsa, 1 katup kontrol (AO 4-20 mA), 1 VFD (AO 0-10 V)</li>
    <li>Pemilihan modul AI 12/15-bit dan modul RTD khusus</li>
    <li>Pemetaan alamat memori analog tanpa tumpang tindih</li>
    <li>Ground loop mitigation</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan sinyal 4-20 mA, sinyal suhu RTD, dan kabel VFD mencegah gangguan pembacaan yang bisa merusak kualitas resep.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekap: 2 AI (arus) + 2 RTD + 2 AO + 1 HSC. Dengan cadangan 20%+: pilih 1 modul 4 AI, 1 modul 4 RTD, 1 modul 4 AO, dan CPU berfitur HSC bawaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh skala: pemancar level 0-3,0 m menggunakan `0-27.648` -> pada `13.824` tampil 1,50 m. Katup kontrol dibuka 40% mengirim arus $4 + 0,4 \times 16 = 10,4$ mA. Latihan: berapa tegangan output VFD pada kecepatan 70% untuk rentang 0-10 V? Jawaban: 7,0 VDC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus tuning PID suhu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 6 dan Bab 9. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sensor RTD Pt100 langsung ke terminal AI arus 4-20 mA tanpa modul/konverter RTD.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Migrasi panel relai menuju PLC modular</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada studi kasus 3: migrasi panel relai menuju plc modular dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pemetaan pengawatan, pemisahan daya/kontrol, dan pemilihan PSU pada proyek retrofit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inventarisasi 38 kontak input dan 24 beban relai lama</li>
    <li>Penambahan cadangan 20%: 46 DI (3 modul 16 = 48), 29 DO (2 modul 16 = 32)</li>
    <li>Mempertahankan tombol E-Stop hardwired terpisah dari PLC</li>
    <li>Tata letak duct terpisah AC/DC dan penandaan ferrule</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti logika kawat relai ke PLC tetap mewajibkan relai keselamatan keras untuk E-Stop dan proteksi motor termal di luar CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemetaan 1-ke-1: setiap kawat panel lama dicatat pada Master I/O List sebelum dilepas, lalu diakhiri ferrule berlabel baru di terminal blok modular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penghematan ruang fisik dari 2 lemari relai besar menjadi 1 panel PLC modular rapi dengan sisa 2 slot kosong untuk ekspansi masa depan. Latihan: langkah pertama yang wajib dilakukan sebelum melepas kabel lama? Jawaban: dokumentasi/foto dan pelabelan lengkap kedua ujung kawat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ekonomi proyek (milik Buku 13 Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 10, 12, dan 13.B. Rujukan: Bolton (2015), Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang relai keselamatan keras karena mengira PLC sudah menggantikan semua relai.</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Arsitektur remote I/O untuk 3 area konveyor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada studi kasus 4: arsitektur remote i/o untuk 3 area konveyor dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekan biaya kabel dan menjaga waktu respons pada lintasan sepanjang 90 meter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Area A (panel utama), Area B (45 m), Area C (90 m)</li>
    <li>Tiap area jarak jauh memiliki 16 DI dan 12 DO</li>
    <li>Menghubungkan 2 stasiun remote I/O melalui Ethernet industri ring</li>
    <li>Konfigurasi fail-safe output saat kabel putus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memakai topologi ring terkelola memastikan bahwa bila satu kabel Ethernet di antara Area B dan C terputus, komunikasi tetap mengalir lewat jalur balik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya kabel: central I/O butuh sekitar 3.780 m total kawat (28 × 45 + 28 × 90), sedangkan remote I/O hanya butuh 3 segmen kabel Ethernet + daya lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tautan komunikasi ke stasiun Area C hilang lebih dari 100 ms, seluruh DO penggerak konveyor di Area C diatur ke `OFF` aman dan alarm muncul di HMI utama. Latihan: keuntungan utama topologi ring dibanding daisy-chain biasa? Jawaban: tahan terhadap satu titik kabel putus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan daya optik serat.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3.D, 5.E, dan 8.C. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menentukan status output aman (fail-safe) pada coupler remote I/O.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi akar masalah CPU stop dan gangguan analog</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada studi kasus 5: evaluasi akar masalah cpu stop dan gangguan analog dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan diagnosis terpadu pada insiden lapangan yang menggabungkan gangguan PSU, grounding, dan diagnostik CPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: suhu terbaca melonjak acak dan PLC sesekali restart saat motor besar start</li>
    <li>Temuan 1: kabel 4-20 mA digabung satu duct dengan kabel daya motor 380 VAC</li>
    <li>Temuan 2: PSU 24 VDC berkapasitas 3 A terbebani 3,4 A (overload) tanpa margin</li>
    <li>Solusi: pisahkan kanal kabel, perbaiki single-point ground, naikkan PSU ke 10 A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gejala berbeda (analog bergoyang dan CPU restart) sering bersumber dari kelemahan infrastruktur panel yang sama: catu daya kurang kapasitas dan pemisahan kabel buruk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan masalah fisik/daya terlebih dahulu sebelum mengubah satu baris pun kode program PLC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sesudah PSU diganti dari 3 A ke 10 A (terpisah dari koil solenoida) dan kabel analog dipindah ke duct sendiri, pembacaan suhu stabil dan restart acak berhenti 100%. Latihan: berapa beban PSU 10 A jika arus sistem 3,4 A? Jawaban: 34% kapasitas (margin cadangan sangat sehat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan lilitan motor listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3.A, 6.E, 12.B, dan 15.A. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah program PLC berkali-kali untuk menutupi masalah tegangan catu daya yang anjlok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Bank Soal Terbimbing dan Transisi ke Buku 15</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguji penguasaan kuantitatif dan diagnostik perangkat keras PLC sebelum pembaca beralih ke pemrograman bahasa IEC 61131-3 pada Buku 15.</p>

  <details>
  <summary><h3>A. Latihan anggaran daya PSU dan kapasitas modul I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan anggaran daya psu dan kapasitas modul i/o dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketepatan menghitung arus catu daya plus margin 30% dan jumlah modul I/O plus cadangan 20%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap beban CPU, modul, sensor, dan HMI</li>
    <li>Pembulatan ukuran modul ke atas</li>
    <li>Pemisahan grup tegangan AC/DC</li>
    <li>Verifikasi kunci jawaban lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kesalahan spesifikasi paling mahal saat pengadaan adalah kekurangan daya 24 VDC dan kekurangan kanal analog cadangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung per kategori secara terpisah lalu bulatkan ke atas ke kapasitas standar pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beban total 24 VDC adalah 5,2 A; dengan margin 30% ($5,2 \times 1,3 = 6,76$ A) maka dipilih PSU 10 A. Kebutuhan 21 DI + 20% = 25,2 kanal memakai modul 16 kanal membutuhkan 2 modul (32 kanal). Latihan: hitung modul 8 kanal DO untuk 15 beban + cadangan 20%. Jawaban: $15 \times 1,2 = 18$, butuh 3 modul (24 kanal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang soal yang sama dari Bab 3.A atau Bab 11.A.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 3 dan Bab 11. Rujukan: Bolton (2015), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan beban sensor dan HMI saat menghitung arus total PSU.</p>
  </details>

  <details>
  <summary><h3>B. Latihan perhitungan resolusi bit dan penskalaan analog</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan perhitungan resolusi bit dan penskalaan analog dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji penguasaan konversi sinyal 4-20 mA, resolusi ADC, dan raw count ke satuan teknik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan LSB 12-bit dan 16-bit</li>
    <li>Konversi raw count ke besaran proses</li>
    <li>Konversi persentase AO ke arus mA</li>
    <li>Verifikasi tegangan resistor shunt 250 Ω</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan penskalaan memastikan angka yang terlihat operator di HMI persis mewakili kondisi fisik di tangki atau pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rentang input/output berdampingan, hitung fraksi posisi, lalu kalikan dengan rentang teknik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemancar tekanan 0-16 bar dengan skala raw `0-27.648` membaca $R = 6.912$ (25%), maka tekanan adalah $0,25 \times 16 = 4,0$ bar. Arus AO untuk bukaan 80% adalah $4 + 0,80 \times 16 = 16,8$ mA. Latihan: berapa tegangan pada resistor shunt 250 Ω saat arus 16 mA? Jawaban: $0,016 \times 250 = 4,0$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus polinomial linearisasi termokopel.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 6. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung arus AO tanpa menambahkan offset live-zero 4 mA.</p>
  </details>

  <details>
  <summary><h3>C. Latihan waktu respons terburuk, lebar pulsa, dan jitter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan waktu respons terburuk, lebar pulsa, dan jitter dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan menghitung $T_{\text{worst}}$ dan batas kecepatan konveyor untuk aplikasi nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $T_{\text{best}}$ dan $T_{\text{worst}}$</li>
    <li>Cek apakah lebar pulsa melampaui batas aman</li>
    <li>Hitung $\Delta x_{\text{jitter}}$ dalam milimeter</li>
    <li>Tentukan perbaikan bila meleset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu rancang batas mekanis mesin berdasarkan keterlambatan terburuk agar tidak muncul cacat acak saat lini dipercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $T_{\text{worst}} = t_{\text{in}} + 2 T_{\text{scan,max}} + t_{\text{out}}$ dan samakan satuan waktu ke milidetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_{\text{in}} = 2$ ms, $T_{\text{scan,max}} = 7$ ms, $t_{\text{out}} = 2$ ms -> $T_{\text{best}} = 11$ ms, $T_{\text{worst}} = 18$ ms (jitter 7 ms). Pada konveyor 1,0 m/s (1 mm/ms), variasi posisi adalah 7 mm. Latihan: apakah objek 15 mm pada 1,0 m/s (15 ms) aman terhadap $T_{\text{scan,max}} + t_{\text{in}} = 9$ ms? Jawaban: aman (15 ms > 9 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan torsi motor servo.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 7 dan Bab 8. Rujukan: Bolton (2015), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan detik dan milidetik dalam satu persamaan tanpa konversi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan pengalamatan memori dan diagnosis gangguan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada latihan pengalamatan memori dan diagnosis gangguan dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketelitian mencegah overlap alamat serta memilih langkah awal troubleshooting fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi alamat byte/word/dword yang tumpang tindih</li>
    <li>Memilih tipe data untuk penghitung besar</li>
    <li>Menentukan langkah diagnosis saat LED DO menyala tapi beban mati</li>
    <li>Memilih pasangan NPN/PNP yang benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian alamat memori dan disiplin urutan diagnosis adalah ciri pembeda teknisi PLC handal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap byte awal dan akhir pada tabel memori; selalu uji tegangan sebelum memvonis modul rusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika `Tag_A` di `%MD10` (byte 10-13), maka `Tag_B` di `%MW12` (byte 12-13) mengalami overlap; pindahkan `Tag_B` ke `%MW14`. Latihan: bila LED `Q0.2` menyala namun solenoida tetap diam dan tegangan di terminal 0 V, sebutkan dua dugaan pertama. Jawaban: sekering grup putus atau suplai terminal COM hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas debugging kode ST kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 4, 5, 9, dan 15. Rujukan: IEC (2025), IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan alamat `%MW11` tepat di tengah `%MD10`.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan anatomi PLC dan jembatan menuju Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini berfokus pada ringkasan anatomi plc dan jembatan menuju buku 15 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kompetensi inti Buku 14 dan mengarahkan pembaca masuk ke dunia pemrograman PLC di Buku 15.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima blok perangkat keras PLC telah dipahami menyeluruh</li>
    <li>Pola kerja scan cycle, Process Image, dan batas waktu respons</li>
    <li>Keterampilan pengalamatan, seleksi, wiring, dan diagnosis dasar</li>
    <li>Prasyarat menuju Buku 15: pemrograman IEC 61131-3 (Ladder, FBD, SFC, ST)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memahami perangkat keras, memori, dan siklus pemindaian di dalam kotak abu-abu, pembaca siap menulis logika mesin yang bersih, aman, dan deterministik pada Buku 15.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesiapan akhir: pastikan pembaca mampu menggambar ulang aliran sinyal dari sensor 24 VDC -> optokopler -> PII -> CPU -> PIQ -> transistor DO -> dioda flyback -> katup solenoida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh peta lanjut: Buku 13 (hirarki ISA-95) -> Buku 14 (perangkat keras &amp; scan cycle PLC) -> Buku 15 dst. (bahasa pemrograman IEC 61131-3, timer, counter, sekuens, interlock). Latihan: sebutkan empat tahap siklus scan PLC secara berurutan. Jawaban: baca input (PII), eksekusi program, tulis output (PIQ), dan housekeeping/komunikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai mengajarkan instruksi kontak/koil Ladder di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 14; jembatan langsung menuju Buku 15. Rujukan: Bolton (2015), Bab 1 &amp; IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis logika timer dan counter tanpa memahami bahwa eksekusinya bergantung pada siklus pemindaian CPU.</p>
  </details>
</details>
