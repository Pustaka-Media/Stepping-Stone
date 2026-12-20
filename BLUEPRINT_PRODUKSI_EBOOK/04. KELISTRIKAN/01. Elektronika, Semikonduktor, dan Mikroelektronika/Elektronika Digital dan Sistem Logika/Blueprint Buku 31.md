<h1>Memori: RAM, ROM, dan Flash</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> SRAM vs DRAM; ROM/PROM/EPROM/EEPROM; Flash NAND/NOR; memory hierarchy (cache › RAM › storage). TIDAK membahas SSD controller (dibahas di bidang 08 ILMU KOMPUTER, rumpun Sistem Operasi)</p>

<details>
<summary><h2>Bab 1: Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor</h2></summary>

<p><strong>Catatan:</strong> Fondasi organisasi larik sel biner, pengalamatan baris-kolom, kapasitas bit-byte, serta metrik kinerja utama pada sistem memori digital. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <details>
  <summary><h3>A. Konsep sel memori satu bit dan pengalamatan larik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah jalur alamat, kapasitas kata, dan lebar bus data suatu IC memori berdasarkan spesifikasi larik biner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konsep sel memori satu bit dan pengalamatan larik pada Bab 1 (Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konsep sel memori satu bit dan pengalamatan larik</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konsep sel memori satu bit dan pengalamatan larik (acuan numerik: 15 pin, 8 pin, 8 bit, 262.144 bit, 32 KiB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konsep sel memori satu bit dan pengalamatan larik</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kata memori berlebar m bit menempati satu alamat unik dari 2^n lokasi; kapasitas total C = 2^n × m bit. Notasi: n lebar bus alamat, m lebar kata (bit/word), C kapasitas (bit atau byte). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C = 2^n × m bit; untuk byte: C_B = (2^n × m) / 8; jumlah pin alamat n = log2(jumlah_kata).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah chip memori memiliki 15 pin alamat (A0–A14) dan 8 pin data (I/O0–I/O7). Jumlah lokasi = 2^15 = 32.768 kata; kapasitas = 32.768 × 8 bit = 262.144 bit = 32 KiB. Latihan: (1) Hitung pin alamat untuk memori 64K × 16 bit. (2) Hitung kapasitas dalam KiB untuk 17 pin alamat × 8 bit data.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada organisasi logika larik dan pemetaan alamat; belum membahas struktur transistor internal SRAM/DRAM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat pembacaan peta alamat pada bab SRAM, DRAM, ROM, dan Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Dekoder baris, dekoder kolom, dan struktur matriks 2D".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kapasitas dalam kilobit (Kb) dengan kilobita (KB) atau memakai basis 1000 alih-alih 1024 pada ruang alamat biner.</p>

  </details>

  <details>
  <summary><h3>B. Dekoder baris, dekoder kolom, dan struktur matriks 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengurangan jumlah gerbang dekoder dan rasio aspek larik pada organisasi matriks 2D dibandingkan dekoder linier 1D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Dekoder baris, dekoder kolom, dan struktur matriks 2D pada Bab 1 (Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada dekoder baris, dekoder kolom, dan struktur matriks 2d</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada dekoder baris, dekoder kolom, dan struktur matriks 2d (acuan numerik: 10 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait dekoder baris, dekoder kolom, dan struktur matriks 2d</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Larik 2D membagi n bit alamat menjadi k bit baris (row decoder) dan n−k bit kolom (column mux). Rasio aspek persegi tercapai bila k = n/2. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah jalur pilih 1D = 2^n; pada matriks 2D: jalur baris = 2^k dan jalur kolom = 2^(n−k); total jalur = 2^k + 2^(n−k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Larik 256K × 1 (n = 18) disusun persegi 512 × 512 (k = 9). Jalur pilih 2D = 512 + 512 = 1.024, jauh lebih hemat dibanding 262.144 jalur pada 1D. Penghematan rasio = 256 kali lipat. Latihan: (1) Tentukan dimensi baris-kolom optimal untuk 1M × 1. (2) Hitung total jalur pilih bila n = 16 dibagi menjadi k = 6 dan kolom 10 bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau topologi dekoder logis tanpa merinci tata letak silikon (floorplan) manufaktur.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep row/column multiplexing (RAS/CAS) pada bab DRAM. Setelah menguasai bagian ini, pembaca berlanjut ke "Klasifikasi volatil dan non-volatil serta sifat akses acak".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh alamat selalu di-decode dalam satu tahap tanpa mempertimbangkan kapasitansi jalur kata (wordline) panjang.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi volatil dan non-volatil serta sifat akses acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilah jenis memori berdasarkan retensi daya, akses acak terhadap sekuensial, serta kemampuan tulis ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Klasifikasi volatil dan non-volatil serta sifat akses acak pada Bab 1 (Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor) (melibatkan SRAM, DRAM, EPROM, EEPROM, NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada klasifikasi volatil dan non-volatil serta sifat akses acak</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada klasifikasi volatil dan non-volatil serta sifat akses acak (acuan numerik: 4 KB, 16 KB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait klasifikasi volatil dan non-volatil serta sifat akses acak</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memori volatil kehilangan data saat suplai daya VCC terputus (SRAM, DRAM); non-volatil mempertahankan isi tanpa daya (Mask ROM, PROM, EPROM, EEPROM, Flash). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi klasifikasi memakai tiga sumbu: volatilitas (ya/tidak), mekanisme baca-tulis (RO/OTP/RW), dan granularitas hapus (bit/byte/page/block).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah datalogger memerlukan penyimpanan konfigurasi 4 KB yang tetap ada saat baterai dilepas serta buffer baca-tulis cepat 16 KB. Konfigurasi memakai non-volatil (EEPROM), sedangkan buffer memakai volatil (SRAM). Latihan: (1) Kelompokkan NOR Flash, DDR4, dan EPROM pada matriks 3 sumbu. (2) Jelaskan alasan ROM masih relevan untuk bootloader immutable.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membandingkan daya tahan siklus tulis (endurance) atau arus bocor secara kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peta klasifikasi sebelum masuk ke masing-masing keluarga IC memori. Setelah menguasai bagian ini, pembaca berlanjut ke "Metrik waktu akses, waktu siklus, latensi, dan bandwidth".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua memori semikonduktor sebagai RAM hanya karena waktu akses bacanya seragam.</p>

  </details>

  <details>
  <summary><h3>D. Metrik waktu akses, waktu siklus, latensi, dan bandwidth</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan t_AA, t_RC, latensi CAS, serta menghitung bandwidth puncak teoretis antarmuka paralel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Metrik waktu akses, waktu siklus, latensi, dan bandwidth pada Bab 1 (Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor) (melibatkan SRAM, DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada metrik waktu akses, waktu siklus, latensi, dan bandwidth</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada metrik waktu akses, waktu siklus, latensi, dan bandwidth (acuan numerik: 55 ns, 36,36 MB/s, 45 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait metrik waktu akses, waktu siklus, latensi, dan bandwidth</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_AA adalah waktu dari alamat valid hingga data valid; t_RC adalah interval minimum antar dua siklus baca berturutan; Bandwidth (BW) = frekuensi transfer × lebar bus (byte). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>BW = (f_transfer × lebar_bit) / 8 [B/s]; siklus baca maksimum per detik = 1 / t_RC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip SRAM paralel 16-bit memiliki t_RC = 55 ns tanpa wait-state. Laju transfer = 1 / 55 ns = 18,18 Mword/s; BW = 18,18 × 2 byte = 36,36 MB/s. Latihan: (1) Hitung BW maksimum SRAM 8-bit dengan t_RC = 45 ns. (2) Mengapa t_RC bisa lebih besar dari t_AA pada DRAM?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup waktu akses di sisi perangkat; penundaan jalur PCB dan controller dibahas di bab antarmuka.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan utama untuk membandingkan kinerja SRAM, DRAM, EEPROM, dan Flash SPI. Setelah menguasai bagian ini, pembaca berlanjut ke "Diagram pewaktuan baca-tulis dan margin setup/hold".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap t_AA sama dengan frekuensi clock bus tanpa menghitung margin setup dan hold.</p>

  </details>

  <details>
  <summary><h3>E. Diagram pewaktuan baca-tulis dan margin setup/hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca parameter t_SU, t_H, t_WP, dan sinyal kendali aktif-rendah (/CS, /OE, /WE) dari diagram pewaktuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Diagram pewaktuan baca-tulis dan margin setup/hold pada Bab 1 (Arsitektur Dasar, Organisasi Larik, dan Parameter Memori Semikonduktor)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada diagram pewaktuan baca-tulis dan margin setup/hold</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada diagram pewaktuan baca-tulis dan margin setup/hold (acuan numerik: 25 MHz, 40 ns, 12 ns, 5 ns, 23 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait diagram pewaktuan baca-tulis dan margin setup/hold</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_SU (setup time): durasi data/alamat harus stabil sebelum tepi aktif; t_H (hold time): durasi harus bertahan setelah tepi; simbol garis miring menunjukkan logika aktif-rendah. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat validitas tulis: T_clock &gt;= t_CO + t_prop + t_SU; t_H &lt;= t_CO_min + t_prop_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem bus 25 MHz (T = 40 ns) memiliki t_CO = 12 ns dan t_prop = 5 ns. Agar aman, t_SU memori maksimal 40 − 12 − 5 = 23 ns. Bila memori meminta t_SU = 25 ns, muncul pelanggaran setup 2 ns. Latihan: (1) Hitung frekuensi maksimum jika t_CO = 10 ns, t_prop = 4 ns, t_SU = 6 ns. (2) Apa akibat pelanggaran t_H saat menulis?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis waktu berfokus pada antarmuka asinkron dan sinkron dasar, tanpa DDR source-synchronous DQS.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat merancang siklus baca-tulis CY62256N dan AT28C256. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi aktif-rendah sehingga /WE dan /OE sama-sama aktif secara tidak sengaja (bus contention).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas</h2></summary>

<p><strong>Catatan:</strong> Integrasi fisik beberapa IC memori pada bus data, alamat, dan kendali agar menghasilkan kapasitas kata lebih besar atau lebar bit lebih luas. Rujukan utama: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <details>
  <summary><h3>A. Keluaran tri-state dan pencegahan bus contention</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus hubung-singkat sementara serta mengatur sinyal /OE dan /CS agar dua IC tidak mengemudikan bus bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keluaran tri-state dan pencegahan bus contention pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keluaran tri-state dan pencegahan bus contention</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keluaran tri-state dan pencegahan bus contention (acuan numerik: 18 ns, 5 ns, 0 ns, 13 ns, 15 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keluaran tri-state dan pencegahan bus contention</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tri-state memiliki tiga keadaan: logika 1 (H), logika 0 (L), dan impedansi tinggi (Hi-Z). Bus contention terjadi bila satu pin menarik ke VDD sementara pin lain ke GND. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu bebas contention mensyaratkan t_HZ(/CS) perangkat lama lebih kecil daripada t_LZ(/CS) perangkat baru ditambah jeda dekoder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua SRAM berbagi bus data 8-bit: chip A melepas bus t_HZ = 18 ns, chip B mulai mengemudi t_LZ = 5 ns. Jika perpindahan /CS instan (0 ns), terjadi tumpang tindih 13 ns yang memicu lonjakan arus. Solusi: sisipkan dead-time minimal 15 ns atau gunakan sinyal /OE terpisah. Latihan: (1) Hitung jeda minimal bila t_HZ = 20 ns dan t_LZ = 8 ns. (2) Mengapa pin /OE diberi prioritas atas dekoder alamat?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka open-drain I2C yang dibahas pada bab EEPROM serial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar aman sebelum menumpuk banyak chip pada ekspansi kapasitas. Setelah menguasai bagian ini, pembaca berlanjut ke "Ekspansi lebar kata (paralel bit-slicing)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan /OE langsung ke GND secara permanen pada sistem multi-perangkat.</p>

  </details>

  <details>
  <summary><h3>B. Ekspansi lebar kata (paralel bit-slicing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang susunan beberapa IC memori untuk memperlebar bus data sambil mempertahankan jumlah alamat yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ekspansi lebar kata (paralel bit-slicing) pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan CY62256N)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ekspansi lebar kata (paralel bit-slicing)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ekspansi lebar kata (paralel bit-slicing) (acuan numerik: 6 pF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ekspansi lebar kata (paralel bit-slicing)</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspansi lebar kata, seluruh pin alamat dan kendali (/CS, /OE, /WE) diparalelkan; pin data masing-masing IC dipetakan ke irisan bit berbeda. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah chip N = lebar_kata_target / lebar_kata_chip; total alamat tetap 2^n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membangun memori 32K × 32 dari chip CY62256N (32K × 8), dibutuhkan N = 32 / 8 = 4 chip. A0–A14 terhubung bersama, sedangkan D0–D7 ke chip 0, D8–D15 ke chip 1, D16–D23 ke chip 2, dan D24–D31 ke chip 3. Latihan: (1) Rancang memori 64K × 16 dari chip 64K × 4. (2) Hitung beban kapasitansi pin alamat bila tiap chip CY62256N memiliki C_IN = 6 pF.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan propagasi delay ekstra akibat fan-out kapasitif tinggi di jalur PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan ekspansi kedalaman alamat pada subbab berikutnya. Setelah menguasai bagian ini, pembaca berlanjut ke "Ekspansi kedalaman alamat (address banking)".</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi jalur alamat ke empat chip secara terpisah sehingga kehilangan sebagian ruang alamat.</p>

  </details>

  <details>
  <summary><h3>C. Ekspansi kedalaman alamat (address banking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dekoder alamat untuk memetakan beberapa IC memori pada rentang alamat yang berurutan tanpa tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ekspansi kedalaman alamat (address banking) pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ekspansi kedalaman alamat (address banking)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ekspansi kedalaman alamat (address banking) (acuan numerik: 17 pin, 0x00000, 0x07FFF, 0x08000, 0x0FFFF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ekspansi kedalaman alamat (address banking)</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bit alamat teratas (MSB) diumpankan ke dekoder (misal 74HC138) untuk mengaktifkan tepat satu pin /CS chip pada satu waktu. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah bank M = kapasitas_kata_target / kapasitas_kata_chip; bit pilih bank k = log2(M).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyusun 128K × 8 memakai empat chip AS6C62256 (32K × 8) membutuhkan 17 pin alamat (A0–A16). A0–A14 ke semua chip; A15–A16 masuk ke dekoder 2-ke-4. Rentang bank 0: 0x00000–0x07FFF; bank 1: 0x08000–0x0FFFF; bank 2: 0x10000–0x17FFF; bank 3: 0x18000–0x1FFFF. Latihan: (1) Tentukan peta alamat heksadesimal untuk 8 bank 32K × 8. (2) Apa yang terjadi jika A15 tidak dihubungkan (address aliasing)?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup bank switching perangkat lunak (overlay) pada mikrokontroler 8-bit.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik decoding chip-select pada sistem gabungan ROM dan RAM. Setelah menguasai bagian ini, pembaca berlanjut ke "Kombinasi ekspansi lebar kata dan kedalaman alamat".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jalur alamat atas mengambang (floating) sehingga dua rentang alamat memetakan sel fisik yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi ekspansi lebar kata dan kedalaman alamat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan total IC, beban kapasitansi C_IN/C_OUT, dan konfigurasi matriks chip untuk sistem hibrida.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kombinasi ekspansi lebar kata dan kedalaman alamat pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan CY62256N)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kombinasi ekspansi lebar kata dan kedalaman alamat</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kombinasi ekspansi lebar kata dan kedalaman alamat (acuan numerik: 6 pF, 8 pF, 24 pF, 16 pF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kombinasi ekspansi lebar kata dan kedalaman alamat</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem target M_total × W_total menggunakan matriks (M_total/M_chip) baris bank × (W_total/W_chip) kolom irisan bit. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N_total = (M_total / M_chip) × (W_total / W_chip); beban bus data per jalur = (M_total / M_chip) × C_OUT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target 64K × 16 dari CY62256N (32K × 8, C_IN = 6 pF, C_OUT = 8 pF). Diperlukan 2 bank × 2 kolom = 4 chip. Beban tiap jalur alamat = 4 × 6 pF = 24 pF; beban tiap jalur data = 2 × 8 pF = 16 pF. Latihan: (1) Hitung jumlah chip dan beban C_IN/C_OUT untuk 128K × 32 dari CY62256N. (2) Kapan buffer bus 74HC245 wajib dipasang?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengestimasi beban kapasitansi statis tanpa impedansi karakteristik microstrip.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perancangan larik paralel sebelum membahas beban listrik DC dan kapasitansi dinamis. Setelah menguasai bagian ini, pembaca berlanjut ke "Kapasitansi pin, margin tegangan CMOS/TTL, dan decoupling".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan C_OUT dengan jumlah total seluruh chip padahal hanya satu bank per irisan bit yang berbagi jalur data.</p>

  </details>

  <details>
  <summary><h3>E. Kapasitansi pin, margin tegangan CMOS/TTL, dan decoupling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi kompatibilitas level logika V_IH/V_IL dan menghitung kapasitor bypass untuk lonjakan arus transien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kapasitansi pin, margin tegangan CMOS/TTL, dan decoupling pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan CMOS, TTL, CY62256N)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kapasitansi pin, margin tegangan cmos/ttl, dan decoupling</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kapasitansi pin, margin tegangan cmos/ttl, dan decoupling (acuan numerik: 6 pF, 8 pF, 24 pF, 10 pF, 34 pF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kapasitansi pin, margin tegangan cmos/ttl, dan decoupling</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CY62256N mencatat C_IN max 6 pF dan C_OUT max 8 pF. Margin noise rendah NM_L = V_IL_max − V_OL_max; tinggi NM_H = V_OH_min − V_IH_min. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_bypass &gt;= (I_transien × Δt) / ΔV_ripple_max; waktu naik sinyal t_r ≈ 2,2 × R_drive × C_total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Driver berresistansi keluaran 50 Ω menggerakkan 4 chip CY62256N (C_total = 24 pF + 10 pF PCB = 34 pF). Perkiraan t_r = 2,2 × 50 × 34e-12 = 3,74 ns. Untuk lonjakan 40 mA selama 10 ns dan batas ripple 50 mV, C_bypass = (0,04 × 10e-9) / 0,05 = 8 nF (dipilih 100 nF keramik X7R dekat VCC). Latihan: (1) Hitung t_r jika C_PCB naik ke 30 pF. (2) Cek kompatibilitas driver CMOS 3,3 V ke input TTL 5 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup terminasi impedansi DDR berkecepatan tinggi (dibahas pada bab DDR4/DDR5).</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan fisik sebelum masuk ke konsumsi daya sel SRAM dan DRAM. Setelah menguasai bagian ini, pembaca berlanjut ke "Pemetaan alamat memori (memory map) dan perangkat I/O".</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan satu kapasitor elektrolitik besar jauh dari chip sebagai pengganti kapasitor keramik decoupling lokal.</p>

  </details>

  <details>
  <summary><h3>F. Pemetaan alamat memori (memory map) dan perangkat I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi ruang alamat prosesor antara Flash/ROM boot, SRAM kerja, dan register periferal tanpa konflik dekoder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pemetaan alamat memori (memory map) dan perangkat I/O pada Bab 2 (Antarmuka Kelistrikan, Bus Sistem, dan Ekspansi Kapasitas) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pemetaan alamat memori (memory map) dan perangkat i/o</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pemetaan alamat memori (memory map) dan perangkat i/o (acuan numerik: 64 KiB, 0x0000, 0xFFFF, 32 KiB, 0x7FFF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pemetaan alamat memori (memory map) dan perangkat i/o</li>
    <li>Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memory-mapped I/O menyisihkan sebagian ruang alamat linier untuk register perangkat sehingga instruksi baca-tulis bus yang sama dipakai untuk memori dan periferal. Sumber: Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017); Alliance Memory AS6C62256 Rev. 1.2 (2016).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas segmen = Alamat_Awal + Ukuran_Segmen − 1 (dalam heksadesimal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler 16-bit (ruang 64 KiB: 0x0000–0xFFFF) mengalokasikan ROM 32 KiB di 0x0000–0x7FFF, SRAM 16 KiB di 0x8000–0xBFFF, I/O 4 KiB di 0xC000–0xCFFF, sisanya cadangan. Dekoder cukup memeriksa A15 (ROM = 0) dan A15·A14' (SRAM). Latihan: (1) Susun persamaan logika /CS untuk rentang 0xC000–0xCFFF. (2) Hitung ukuran ruang cadangan dalam byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menyentuh virtual memory atau paging MMU sistem operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan antarmuka fisik bus dengan bab hierarki memori. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas akhir 0x8000 untuk blok 32 KiB yang mulai di 0x0000 sehingga bertumpang tindih 1 byte.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Fisika dan Struktur Sel SRAM (6T CMOS)</h2></summary>

<p><strong>Catatan:</strong> Prinsip pengait bistabil enam transistor CMOS pada SRAM, margin noise statis (SNM), dan analisis waktu tunda jalur baca-tulis. Rujukan utama: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <details>
  <summary><h3>A. Topologi sel 6T SRAM: sepasang inverter dan access transistor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran pull-up PMOS, pull-down NMOS, serta dua transistor akses NMOS yang dikendalikan wordline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Topologi sel 6T SRAM: sepasang inverter dan access transistor pada Bab 3 (Fisika dan Struktur Sel SRAM (6T CMOS)) (melibatkan SRAM, CMOS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada topologi sel 6t sram: sepasang inverter dan access transistor</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada topologi sel 6t sram: sepasang inverter dan access transistor</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait topologi sel 6t sram: sepasang inverter dan access transistor</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel 6T terdiri atas 2 inverter CMOS silang (4 transistor penyimpan Q dan /Q) serta 2 transistor akses AX1–AX2 yang terhubung ke bitline BL dan /BL. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio sel (cell ratio) CR = (W_PD / L_PD) / (W_AX / L_AX); rasio pull-up PR = (W_PU / L_PU) / (W_AX / L_AX).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk stabilitas baca, tegangan simpul Q yang menyimpan logika 0 tidak boleh melampaui V_TH NMOS (~0,4 V). Jika V_DD = 1,2 V dan CR = 1,8, tegangan naik simpul nol sekitar 0,21 V sehingga data tetap aman. Latihan: (1) Apa yang terjadi jika CR diturunkan menjadi 0,8 saat operasi baca? (2) Mengapa PMOS dipakai sebagai pull-up alih-alih resistor pasif?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada 6T CMOS standar; varian 8T/10T dibahas singkat pada bab aplikasi tegangan ultra-rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan margin noise statis (SNM) dan siklus baca-tulis. Setelah menguasai bagian ini, pembaca berlanjut ke "Static Noise Margin (SNM): hold, read, dan write".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transistor akses selalu aktif selama mode standby sehingga memicu kebocoran arus ke bitline.</p>

  </details>

  <details>
  <summary><h3>B. Static Noise Margin (SNM): hold, read, dan write</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketahanan sel 6T terhadap derau tegangan pada kondisi standby, baca, dan tulis memakai kurva kupu-kupu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Static Noise Margin (SNM): hold, read, dan write pada Bab 3 (Fisika dan Struktur Sel SRAM (6T CMOS)) (melibatkan AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada static noise margin (snm): hold, read, dan write</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada static noise margin (snm): hold, read, dan write</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait static noise margin (snm): hold, read, dan write</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SNM adalah sisi kotak terbesar yang dapat masuk ke dalam dua mata kurva transfer tegangan (VTC) inverter silang. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara kualitatif: SNM_hold &gt; SNM_read; untuk dapat menulis, kekuatan access transistor terhadap PMOS pull-up (PR) harus rendah agar simpul tinggi ditarik ke 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sel 6T diuji pada 3,0 V: SNM_hold = 1,05 V, SNM_read = 0,68 V. Ketika suplai diturunkan ke mode retensi data AS6C62256 (V_DR min = 1,5 V), SNM_hold menyusut menjadi ~0,42 V namun tetap mencukupi untuk menahan bit tanpa clock. Latihan: (1) Jelaskan trade-off antara menaikkan CR dan memperbesar luas silikon sel. (2) Mengapa write assist dibutuhkan pada node nanometer lanjut?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi Monte Carlo untuk variasi ambang V_TH acak (mismatch).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa AS6C62256 menetapkan batas minimum V_DR = 1,5 V. Setelah menguasai bagian ini, pembaca berlanjut ke "Operasi baca diferensial dan precharge bitline".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa SNM tinggi saat baca otomatis mempermudah proses penulisan.</p>

  </details>

  <details>
  <summary><h3>C. Operasi baca diferensial dan precharge bitline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan langkah precharge BL dan /BL, pengaktifan wordline, serta penguatan diferensial oleh sense amplifier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Operasi baca diferensial dan precharge bitline pada Bab 3 (Fisika dan Struktur Sel SRAM (6T CMOS)) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada operasi baca diferensial dan precharge bitline</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada operasi baca diferensial dan precharge bitline (acuan numerik: 200 mV, 200 fF, 20 µA, 150 mV, 1,5 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait operasi baca diferensial dan precharge bitline</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum membaca, BL dan /BL diisi (precharge) ke VDD. Saat WL aktif, sisi yang menyimpan 0 menarik sedikit muatan dari bitline-nya (ΔV ≈ 100–200 mV) lalu sense amp memperkuat perbedaan. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_discharge ≈ (C_BL × ΔV_sense) / I_cell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan kapasitansi bitline C_BL = 200 fF, arus sel I_cell = 20 µA, dan sense amp hanya butuh ΔV_sense = 150 mV. Waktu pembentukan selisih = (200e-15 × 0,15) / 20e-6 = 1,5 ns. Latihan: (1) Hitung t_discharge bila panjang bitline digandakan menjadi 400 fF. (2) Mengapa pembacaan SRAM bersifat non-destruktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan offset tegangan input pada sense amplifier latch.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap pembacaan destruktif pada sel 1T1C DRAM. Setelah menguasai bagian ini, pembaca berlanjut ke "Operasi tulis dan syarat penulisan ulang (writeability)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bitline harus turun penuh dari VDD ke GND sebelum data dapat terbaca.</p>

  </details>

  <details>
  <summary><h3>D. Operasi tulis dan syarat penulisan ulang (writeability)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kondisi saat driver bitline memaksa pembalikan status latch Q dan /Q melalui transistor akses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Operasi tulis dan syarat penulisan ulang (writeability) pada Bab 3 (Fisika dan Struktur Sel SRAM (6T CMOS))</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada operasi tulis dan syarat penulisan ulang (writeability)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada operasi tulis dan syarat penulisan ulang (writeability) (acuan numerik: 12 kΩ, 4 kΩ, 14 kΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait operasi tulis dan syarat penulisan ulang (writeability)</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Driver tulis menarik satu bitline (misal BL) ke GND dan menahan /BL di VDD. Transistor akses harus mampu mengalahkan transistor pull-up PMOS yang sedang mempertahankan nilai 1. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat rasio tulis: V_Q_turun &lt; V_M (titik balik inverter pasangan) sebelum pulsa WL berakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila resistansi kanal pull-up PMOS R_PU = 12 kΩ dan transistor akses R_AX = 4 kΩ pada VDD = 3,0 V, tegangan pembagi di simpul Q adalah 3,0 × 4 / (12 + 4) = 0,75 V, di bawah titik balik inverter ~1,4 V sehingga sel langsung berganti keadaan. Latihan: (1) Apa risikonya jika R_AX naik menjadi 14 kΩ? (2) Hitung tegangan simpul bila driver menarik BL ke 0,2 V bukan 0 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi driver tulis ideal dengan resistansi on sangat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan durasi minimum pulsa tulis t_WP pada spesifikasi datasheet. Setelah menguasai bagian ini, pembaca berlanjut ke "Arus operasi, standby, dan mode retensi data AS6C62256".</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan konflik tarik-menarik antara PMOS dan driver NMOS saat menilai keberhasilan tulis.</p>

  </details>

  <details>
  <summary><h3>E. Arus operasi, standby, dan mode retensi data AS6C62256</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung masa pakai baterai cadangan berdasarkan parameter I_CC, I_SB1, dan I_DR datasheet AS6C62256.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arus operasi, standby, dan mode retensi data AS6C62256 pada Bab 3 (Fisika dan Struktur Sel SRAM (6T CMOS)) (melibatkan AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arus operasi, standby, dan mode retensi data as6c62256</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arus operasi, standby, dan mode retensi data as6c62256 (acuan numerik: 55 ns, 15 mA, 1 µA, 15 µA, 30 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arus operasi, standby, dan mode retensi data as6c62256</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data AS6C62256 Rev. 1.2 (32K × 8, 55 ns, 2,7–5,5 V): I_CC tipikal 15 mA @ 3,0 V; I_SB1 tipikal 1 µA @ 3,0 V (maks 15 µA komersial / 30 µA industrial); I_DR maks 20 µA pada V_DR min 1,5 V. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya aktif P_act = VCC × I_CC; umur baterai t_bat = Kapasitas_Ah / I_rata_rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baterai koin litium 3,0 V berkapasitas 220 mAh mencatu AS6C62256 dalam mode retensi data pada arus tipikal 1 µA (abaikan self-discharge): t_bat = 0,220 Ah / 1e-6 A = 220.000 jam (~25,1 tahun). Pada skenario arus maksimum komersial 15 µA: 0,220 / 15e-6 = 14.666 jam (~1,67 tahun). Latihan: (1) Hitung umur baterai pada kasus industrial I_SB1 maks 30 µA. (2) Berapa konsumsi daya aktif chip pada 3,0 V dan 15 mA?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kebocoran kapasitor atau self-discharge baterai seiring suhu.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan praktis SRAM daya rendah untuk memori cadangan RTC/logger. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tipikal 1 µA untuk menjamin desain industrial pada suhu 85 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron</h2></summary>

<p><strong>Catatan:</strong> Perbandingan SRAM asinkron standar (seperti AS6C62256 dan CY62256N) terhadap SRAM sinkron (pipeline dan flow-through) untuk cache dan sistem tertanam. Rujukan utama: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <details>
  <summary><h3>A. Siklus baca terkendali alamat vs terkendali /CS pada SRAM asinkron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan waktu akses t_AA, t_ACS, dan t_OE saat membaca data tanpa clock eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Siklus baca terkendali alamat vs terkendali /CS pada SRAM asinkron pada Bab 4 (Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron) (melibatkan SRAM, AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada siklus baca terkendali alamat vs terkendali /cs pada sram asinkron</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada siklus baca terkendali alamat vs terkendali /cs pada sram asinkron (acuan numerik: 55 ns, 30 ns, 0 ns, 10 ns, 65 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait siklus baca terkendali alamat vs terkendali /cs pada sram asinkron</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_AA dihitung dari alamat berubah saat /CS aktif; t_ACS dari tepi turun /CS saat alamat sudah stabil; t_OE dari tepi turun /OE. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data valid pada max(t_alamat + t_AA, t_CS + t_ACS, t_OE_aktif + t_OE).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada AS6C62256-55 (t_AA = 55 ns, t_ACS = 55 ns, t_OE = 30 ns), bila alamat stabil di t = 0 ns, /CS turun di t = 10 ns, dan /OE turun di t = 30 ns, data valid pada max(55, 65, 60) = 65 ns. Latihan: (1) Kapan /OE harus turun agar tidak menunda keluaran data? (2) Hitung t_valid bila /CS turun di t = 0 ns dan /OE turun di t = 40 ns.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kasus baca siklus tunggal tanpa peralihan tulis-ke-baca.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spesifikasi datasheet langsung dengan state machine antarmuka mikrokontroler. Setelah menguasai bagian ini, pembaca berlanjut ke "Siklus tulis terkendali /WE vs terkendali /CS".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap t_OE yang lebih pendek membuat chip dapat merespons perubahan alamat dalam 30 ns.</p>

  </details>

  <details>
  <summary><h3>B. Siklus tulis terkendali /WE vs terkendali /CS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan syarat waktu t_AW, t_WP, dan t_DS terpenuhi pada dua mode pengendalian tulis SRAM asinkron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Siklus tulis terkendali /WE vs terkendali /CS pada Bab 4 (Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada siklus tulis terkendali /we vs terkendali /cs</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada siklus tulis terkendali /we vs terkendali /cs (acuan numerik: 50 ns, 45 ns, 40 ns, 55 ns, 85 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait siklus tulis terkendali /we vs terkendali /cs</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode /WE-controlled memulai dan mengakhiri tulis dengan pulsa /WE sementara /CS aktif; mode /CS-controlled memakai pulsa /CS dengan /WE stabil rendah. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi efektif tulis = min(durasi_/WE, durasi_/CS) &gt;= t_WP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika /WE aktif rendah selama 50 ns dan /CS aktif selama 45 ns dengan tumpang tindih 40 ns, maka durasi tulis efektif 40 ns. Untuk varian 55 ns (t_WP min = 40 ns), desain berada tepat di batas tanpa margin suhu. Latihan: (1) Berapa margin tambahan yang disarankan untuk operasi 85 °C? (2) Mengapa data harus stabil sebelum tepi naik /WE?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup SRAM dengan kontrol tulis byte atas/bawah (/UB, /LB).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus baca sehingga seluruh operasi dasar SRAM paralel tuntas. Setelah menguasai bagian ini, pembaca berlanjut ke "Arsitektur SRAM sinkron: flow-through vs pipelined".</p>

  <h4>Kesalahan umum</h4>
  <p>Melepaskan data bersamaan dengan tepi naik /WE sehingga melanggar hold time data t_DH.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur SRAM sinkron: flow-through vs pipelined</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara latensi rendah (flow-through) dan frekuensi clock tinggi (pipelined) pada desain cache dan FPGA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arsitektur SRAM sinkron: flow-through vs pipelined pada Bab 4 (Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arsitektur sram sinkron: flow-through vs pipelined</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arsitektur sram sinkron: flow-through vs pipelined (acuan numerik: 100 MHz, 10 ns, 200 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arsitektur sram sinkron: flow-through vs pipelined</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flow-through hanya meregister input (alamat/kontrol); pipelined menambahkan register keluaran data sehingga menambah 1 siklus latensi namun memperpendek jalur kritis clock. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput = lebar_data × f_clock; latensi_pipelined = latensi_flow_through + 1 siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SRAM flow-through bekerja di 100 MHz (latensi 1 siklus = 10 ns). Versi pipelined memutus jalur kritis sehingga mampu berjalan di 200 MHz (latensi 2 siklus = 10 ns), menggandakan bandwidth dua kali lipat untuk akses burst. Latihan: (1) Kapan flow-through tetap unggul atas pipelined? (2) Hitung waktu akses total untuk 4 kata berurutan pada kedua arsitektur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci protokol burst interleave/linear ZBT (Zero Bus Turnaround).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep SRAM diskrit menuju cache L1/L2 prosesor modern. Setelah menguasai bagian ini, pembaca berlanjut ke "SRAM multi-port dan antarmuka FIFO perangkat keras".</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja SRAM pipelined hanya dari angka latensi siklus tanpa menghitung periode clock yang lebih pendek.</p>

  </details>

  <details>
  <summary><h3>D. SRAM multi-port dan antarmuka FIFO perangkat keras</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme arbitrase ketika dua domain clock atau dua master membaca-menulis memori yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: SRAM multi-port dan antarmuka FIFO perangkat keras pada Bab 4 (Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sram multi-port dan antarmuka fifo perangkat keras</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sram multi-port dan antarmuka fifo perangkat keras (acuan numerik: 10 MB/s, 5 µs, 6 MB/s, 20 MB/s, 15 MB/s)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sram multi-port dan antarmuka fifo perangkat keras</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual-port SRAM memiliki dua set alamat, data, dan kendali independen; konflik terjadi bila kedua port menulis alamat identik di waktu bersamaan. Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman FIFO minimum D &gt;= ((R_tulis − R_baca) × t_burst).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Domain ADC menulis 10 MSPS (10 MB/s) dalam burst 5 µs sementara prosesor membaca rata-rata 6 MB/s. Kelebihan data per burst = (10 − 6) × 5 = 20 byte. Kedalaman FIFO minimal 20 byte (dipilih 32 atau 64 byte dengan margin 2×). Latihan: (1) Hitung kedalaman FIFO jika laju tulis 20 MB/s, laju baca 15 MB/s, durasi burst 8 µs. (2) Bagaimana mencegah metastabilitas pada pointer FIFO?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas sinkronizer Gray-code lintas domain clock secara matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis SRAM pada buffer komunikasi dan pemrosesan sinyal digital. Setelah menguasai bagian ini, pembaca berlanjut ke "Konsumsi daya dinamis vs statis dan pemilihan SRAM industri".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai memori single-port tanpa multiplexer atau arbitrase untuk dua prosesor independen.</p>

  </details>

  <details>
  <summary><h3>E. Konsumsi daya dinamis vs statis dan pemilihan SRAM industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya total SRAM dalam beban kerja campuran aktif-standby untuk menentukan kebutuhan termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konsumsi daya dinamis vs statis dan pemilihan SRAM industri pada Bab 4 (Karakteristik Operasional dan Desain SRAM Asinkron &amp; Sinkron) (melibatkan SRAM, AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konsumsi daya dinamis vs statis dan pemilihan sram industri</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konsumsi daya dinamis vs statis dan pemilihan sram industri (acuan numerik: 20%, 15 mA, 80%, 15 µA, 2%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konsumsi daya dinamis vs statis dan pemilihan sram industri</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya rata-rata P_avg = D × P_aktif + (1 − D) × P_standby, dengan D adalah duty cycle aktif (0 ≤ D ≤ 1). Sumber: Alliance Memory AS6C62256 Rev. 1.2 (2016); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>P_aktif = VCC × I_CC(f); P_standby = VCC × I_SB1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memakai AS6C62256 pada 3,0 V dengan D = 20% (I_CC = 15 mA) dan 80% standby (I_SB1 = 15 µA maks). P_avg = 0,20 × 45 mW + 0,80 × 0,045 mW = 9,036 mW. Latihan: (1) Hitung P_avg bila D turun menjadi 2%. (2) Pada duty cycle berapa daya aktif dan standby bernilai sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan arus charge/discharge kapasitansi eksternal pada pin I/O.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan SRAM dan menjadi pembanding daya sebelum beralih ke DRAM. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kenaikan eksponensial arus bocor CMOS saat suhu lingkungan naik dari 25 °C ke 85 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh</h2></summary>

<p><strong>Catatan:</strong> Kepadatan tinggi sel satu transistor satu kapasitor (1T1C), mekanisme pembacaan destruktif, kebocoran muatan, dan perhitungan beban waktu refresh. Rujukan utama: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <details>
  <summary><h3>A. Topologi sel 1T1C dan keunggulan kepadatan atas 6T SRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan luas silikon, jumlah transistor, serta konsekuensi penyimpanan muatan kapasitif pada DRAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Topologi sel 1T1C dan keunggulan kepadatan atas 6T SRAM pada Bab 5 (Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh) (melibatkan SRAM, DRAM, DDR5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada topologi sel 1t1c dan keunggulan kepadatan atas 6t sram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada topologi sel 1t1c dan keunggulan kepadatan atas 6t sram (acuan numerik: 1 bit, 30 fF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait topologi sel 1t1c dan keunggulan kepadatan atas 6t sram</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel DRAM menyimpan 1 bit sebagai muatan listrik Q = C_s × V pada kapasitor puluhan femtofarad yang diakses lewat satu transistor NMOS. Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio luas teoretis ~1:6 hingga 1:8 terhadap sel 6T SRAM; muatan tersimpan Q_stored = C_s × V_s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitor sel C_s = 30 fF diisi hingga 1,2 V, muatan total Q = 30e-15 × 1,2 = 36 fC (sekitar 224.700 elektron). Bandingkan dengan arus bocor 1 fA yang mengosongkan separuh muatan dalam ~18 detik teoretis sebelum batas suhu tinggi memangkasnya jauh di bawah 1 detik. Latihan: (1) Hitung jumlah elektron jika V_s turun ke 1,1 V (DDR5). (2) Mengapa kapasitor DRAM dibuat berbentuk trench atau stacked 3D?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci proses litografi EUV atau material dielektrik high-k secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa DRAM mampu mencapai kapasitas gigabyte ekonomis. Setelah menguasai bagian ini, pembaca berlanjut ke "Pembagi muatan (charge sharing) dan pembacaan destruktif".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitor DRAM bekerja seperti baterai kimia yang menjaga tegangan tetap datar.</p>

  </details>

  <details>
  <summary><h3>B. Pembagi muatan (charge sharing) dan pembacaan destruktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan tegangan bitline ΔV akibat pembacaan sel 1T1C dan menjelaskan perlunya write-back otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pembagi muatan (charge sharing) dan pembacaan destruktif pada Bab 5 (Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pembagi muatan (charge sharing) dan pembacaan destruktif</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pembagi muatan (charge sharing) dan pembacaan destruktif (acuan numerik: 30 fF, 270 fF, 60 mV, 370 fF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pembagi muatan (charge sharing) dan pembacaan destruktif</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bitline diprecharge ke V_DD/2. Saat wordline aktif, muatan sel dibagi ke kapasitansi bitline C_BL yang jauh lebih besar (biasanya 5–10× C_s). Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔV = ((V_s − V_DD/2) × C_s) / (C_s + C_BL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan V_DD = 1,2 V (precharge 0,6 V), V_s = 1,2 V (bit 1), C_s = 30 fF, dan C_BL = 270 fF: ΔV = (0,6 × 30) / (30 + 270) = 0,06 V = 60 mV. Setelah sense amplifier menguatkan selisih 60 mV tersebut menjadi rel penuh 1,2 V/0 V, nilai itu otomatis ditulis kembali ke kapasitor sel. Latihan: (1) Hitung ΔV jika C_BL membengkak menjadi 370 fF. (2) Mengapa sel harus ditulis balik setelah dibaca?</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan kapasitansi parasitik kontak dan derau thermal kT/C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul parameter t_RCD, t_RAS, dan t_RP pada controller DRAM. Setelah menguasai bagian ini, pembaca berlanjut ke "Mekanisme kebocoran arus dan kebutuhan refresh periodik".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pembacaan DRAM tidak merusak muatan kapasitor asalnya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme kebocoran arus dan kebutuhan refresh periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung interval refresh rata-rata t_REFI dan menjelaskan dampak suhu operasi tinggi (85 °C vs 95 °C).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme kebocoran arus dan kebutuhan refresh periodik pada Bab 5 (Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh) (melibatkan DDR4, JESD79-4)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme kebocoran arus dan kebutuhan refresh periodik</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme kebocoran arus dan kebutuhan refresh periodik (acuan numerik: 64 ms, 85 °C, 32 ms, 95 °C, 7,8125 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme kebocoran arus dan kebutuhan refresh periodik</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muatan kapasitor bocor lewat junction p-n dan arus sub-ambang transistor akses. Standar DDR4 (JESD79-4) mensyaratkan refresh seluruh baris setiap t_REFW = 64 ms pada 0–85 °C, dan 32 ms (2× laju refresh) pada suhu ekstensi 85–95 °C. Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_REFI = t_REFW / jumlah_siklus_refresh (standar 8.192 siklus per jendela).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada DDR4 rentang normal (0–85 °C): t_REFI = 64 ms / 8.192 = 7,8125 µs (dibulatkan 7,8 µs). Pada suhu ekstensi 95 °C: t_REFI = 32 ms / 8.192 = 3,9 µs. Latihan: (1) Hitung t_REFI bila chip mensyaratkan 16.384 siklus dalam 64 ms. (2) Mengapa suhu lebih tinggi mempercepat kehilangan muatan secara eksponensial?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mengulas fine-granularity refresh (FGR) DDR4 atau same-bank refresh DDR5.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk menghitung overhead waktu refresh di subbab berikutnya. Setelah menguasai bagian ini, pembaca berlanjut ke "Overhead refresh terhadap ketersediaan bus memori".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan t_REFI = 7,8 µs tetap dipakai ketika DIMM beroperasi di atas 85 °C.</p>

  </details>

  <details>
  <summary><h3>D. Overhead refresh terhadap ketersediaan bus memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase kehilangan bandwidth akibat waktu tunda refresh (t_RFC) dibandingkan t_REFI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Overhead refresh terhadap ketersediaan bus memori pada Bab 5 (Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada overhead refresh terhadap ketersediaan bus memori</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada overhead refresh terhadap ketersediaan bus memori (acuan numerik: 350 ns, 7,8 µs, 7.800 ns, 100%, 4,49%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait overhead refresh terhadap ketersediaan bus memori</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama durasi t_RFC, bank yang di-refresh tidak dapat menerima perintah baca atau tulis baru. Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Overhead_% = (t_RFC / t_REFI) × 100%; efisiensi_waktu = 1 − (t_RFC / t_REFI).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip DRAM berkapasitas besar memiliki t_RFC = 350 ns dengan t_REFI = 7,8 µs (7.800 ns). Overhead refresh = (350 / 7.800) × 100% = 4,49%. Jika suhu naik &gt;85 °C (t_REFI = 3,9 µs), overhead melonjak menjadi 8,97%. Latihan: (1) Hitung efisiensi waktu jika t_RFC = 260 ns dan t_REFI = 7,8 µs. (2) Mengapa kapasitas chip yang lebih besar cenderung memperpanjang t_RFC?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi semua refresh bersifat all-bank (stalls seluruh rank).</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas trade-off antara suhu lingkungan, kapasitas chip, dan throughput nyata. Setelah menguasai bagian ini, pembaca berlanjut ke "Mode refresh: auto-refresh, self-refresh, dan hidden refresh".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap refresh berjalan nol-biaya tanpa mengganggu latensi ekor (tail latency) permintaan CPU.</p>

  </details>

  <details>
  <summary><h3>E. Mode refresh: auto-refresh, self-refresh, dan hidden refresh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih mode refresh yang sesuai untuk status aktif sistem dan mode tidur daya rendah (suspend-to-RAM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mode refresh: auto-refresh, self-refresh, dan hidden refresh pada Bab 5 (Fisika dan Struktur Sel DRAM (1T1C) serta Siklus Refresh) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mode refresh: auto-refresh, self-refresh, dan hidden refresh</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mode refresh: auto-refresh, self-refresh, dan hidden refresh (acuan numerik: 30 mA, 4 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mode refresh: auto-refresh, self-refresh, dan hidden refresh</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Auto-refresh dikendalikan oleh perintah berkala memory controller (REF); self-refresh memakai timer internal chip saat sistem menghemat daya (CKE rendah). Sumber: JEDEC JESD79-4 (DDR4, 2012); Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya rata-rata self-refresh P_SR = I_DD6 × VDD + I_PP6 × VPP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat laptop masuk mode Sleep, DRAM masuk self-refresh. Jika modul menggunakan I_DD6 = 30 mA @ 1,2 V dan I_PP6 = 4 mA @ 2,5 V, daya retensi = (0,030 × 1,2) + (0,004 × 2,5) = 36 + 10 = 46 mW per chip. Latihan: (1) Hitung total daya self-refresh untuk 8 chip. (2) Apa konsekuensi kegagalan mengirim perintah refresh pada waktunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menyentuh manajemen suhu internal Temperature Controlled Refresh (TCR).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman arsitektur DRAM sinkron dan DDR di bab berikutnya. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutus suplai clock tanpa terlebih dahulu mengalihkan DRAM ke mode self-refresh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR</h2></summary>

<p><strong>Catatan:</strong> Perjalanan arsitektur dari pengalamatan baris-kolom ter-multiplex (RAS/CAS), sinkronisasi clock, hingga transfer dua tepi (Double Data Rate). Rujukan utama: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <details>
  <summary><h3>A. Pengalamatan ter-multiplex RAS/CAS pada DRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan jumlah pin alamat chip DRAM serta menguraikan tahapan ACTIVATE, READ/WRITE, dan PRECHARGE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengalamatan ter-multiplex RAS/CAS pada DRAM pada Bab 6 (Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengalamatan ter-multiplex ras/cas pada dram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengalamatan ter-multiplex ras/cas pada dram (acuan numerik: 30 bit, 15 bit, 15 pin, 50%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengalamatan ter-multiplex ras/cas pada dram</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DRAM mengirim separuh alamat (baris) saat /RAS aktif, diikuti alamat kolom saat /CAS aktif menggunakan pin fisik yang sama. Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pin alamat fisik = ceil(n / 2) dibandingkan n pin pada SRAM non-multiplex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip DRAM berkapasitas 1 Gbit × 1 memerlukan 30 bit alamat. Dengan multiplexing 15 bit baris dan 15 bit kolom, pin alamat berkurang dari 30 menjadi 15 pin (hemat 50% pin). Latihan: (1) Berapa pin alamat DRAM jika ruang kata 2^28? (2) Apa isi row buffer setelah perintah ACTIVATE selesai?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata letak paket TSOP atau FBGA kuno.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep row hit, row miss, dan row conflict pada bab optimasi memori. Setelah menguasai bagian ini, pembaca berlanjut ke "Arsitektur bank paralel dan penyembunyian latensi".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira akses ke dua alamat di baris berbeda secepat akses dalam satu baris terbuka.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur bank paralel dan penyembunyian latensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan pemanfaatan bus dengan membuka beberapa bank secara bergantian (interleaving).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arsitektur bank paralel dan penyembunyian latensi pada Bab 6 (Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arsitektur bank paralel dan penyembunyian latensi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arsitektur bank paralel dan penyembunyian latensi (acuan numerik: 50 ns, 10 ns, 20%, 80%, 48 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arsitektur bank paralel dan penyembunyian latensi</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Multi-bank DRAM memungkinkan bank B melakukan precharge atau activate ketika bank A sedang menyalurkan burst data di bus. Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah siklus idle tersembunyi bila t_data_burst × (N_bank − 1) &gt;= t_RC − t_data_burst.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah DRAM memiliki siklus baca acak t_RC = 50 ns dan waktu burst 10 ns. Dengan 1 bank, pemanfaatan bus = 10/50 = 20%. Dengan 4 bank interleaved ideal, transfer naik mendekati 40/50 = 80%. Latihan: (1) Berapa bank minimal untuk menyembunyikan t_RC = 48 ns jika burst = 8 ns? (2) Apa batas praktis jumlah bank sebelum area sense amp terlalu besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan batasan daya empat aktivasi (t_FAW) pada subbab pewaktuan DDR.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembahasan bank group DDR4 dan DDR5. Setelah menguasai bagian ini, pembaca berlanjut ke "Parameter pewaktuan utama: t_CL, t_RCD, t_RP, dan t_RAS".</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh array berurutan di satu bank sehingga tidak ada paralelisme aktivasi.</p>

  </details>

  <details>
  <summary><h3>C. Parameter pewaktuan utama: t_CL, t_RCD, t_RP, dan t_RAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi angka rating CL-tRCD-tRP dari satuan siklus clock ke nanodetik nyata untuk membandingkan dua generasi memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Parameter pewaktuan utama: t_CL, t_RCD, t_RP, dan t_RAS pada Bab 6 (Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR) (melibatkan DDR4, DDR5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada parameter pewaktuan utama: t_cl, t_rcd, t_rp, dan t_ras</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada parameter pewaktuan utama: t_cl, t_rcd, t_rp, dan t_ras (acuan numerik: 10,0 ns, 16,67 ns, 10 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait parameter pewaktuan utama: t_cl, t_rcd, t_rp, dan t_ras</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_RCD: jeda ACT ke READ/WRITE; t_CL (CAS Latency): jeda READ ke data pertama muncul; t_RP: jeda PRECHARGE untuk menutup baris; t_RAS: durasi minimum baris terbuka. Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Latensi nyata [ns] = (CL × 2000) / MT_per_s = CL / f_clock_GHz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan DDR4-3200 CL16 vs DDR5-4800 CL40. DDR4-3200: (16 × 2000) / 3200 = 10,0 ns. DDR5-4800: (40 × 2000) / 4800 = 16,67 ns. Meski MT/s DDR5 jauh lebih tinggi, latensi CAS pertamanya dalam nanodetik justru lebih besar. Latihan: (1) Hitung latensi nyata DDR4-2400 CL17. (2) Berapa rating CL agar DDR5-6400 mencapai latensi 10 ns?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tambahan t_AA atau delay controller SoC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan pemasaran angka CL mentah saat membandingkan DDR4 dan DDR5. Setelah menguasai bagian ini, pembaca berlanjut ke "Prinsip Double Data Rate (DDR) dan arsitektur prefetch".</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka siklus CL16 vs CL40 secara langsung tanpa membagi dengan frekuensi transfernya.</p>

  </details>

  <details>
  <summary><h3>D. Prinsip Double Data Rate (DDR) dan arsitektur prefetch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan antara clock inti larik (f_core), clock I/O (f_CK), dan laju transfer MT/s menggunakan prefetch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Prinsip Double Data Rate (DDR) dan arsitektur prefetch pada Bab 6 (Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR) (melibatkan DRAM, DDR3, DDR4, DDR5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada prinsip double data rate (ddr) dan arsitektur prefetch</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada prinsip double data rate (ddr) dan arsitektur prefetch (acuan numerik: 2 bit, 1.600 MHz, 400 MHz)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait prinsip double data rate (ddr) dan arsitektur prefetch</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DDR mentransfer data pada tepi naik maupun turun clock (2 bit per siklus CK). Karena inti DRAM lambat, digunakan prefetch 2n (DDR), 4n (DDR2), 8n (DDR3/DDR4), dan 16n (DDR5). Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju transfer [MT/s] = 2 × f_CK [MHz] = prefetch × f_core [MHz].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DDR4-3200 memiliki laju 3200 MT/s sehingga clock bus I/O f_CK = 1.600 MHz. Dengan prefetch 8n, frekuensi inti array DRAM hanya 3200 / 8 = 400 MHz. Latihan: (1) Hitung f_CK dan f_core untuk DDR5-6400 (prefetch 16n). (2) Mengapa panjang burst minimum (BL) mengikuti faktor prefetch?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode burst chop BC4 atau OTF (On-The-Fly).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pemahaman tentang lompatan bandwidth antar generasi DDR. Setelah menguasai bagian ini, pembaca berlanjut ke "Row buffer hit, row miss, dan row conflict".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira DDR4-3200 memiliki frekuensi clock fisik 3.200 MHz (padahal 1.600 MHz).</p>

  </details>

  <details>
  <summary><h3>E. Row buffer hit, row miss, dan row conflict</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total latensi rata-rata berdasarkan proporsi akses row hit, empty, dan conflict.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Row buffer hit, row miss, dan row conflict pada Bab 6 (Evolusi DRAM: Asinkron, SDRAM, hingga Protokol DDR) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada row buffer hit, row miss, dan row conflict</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada row buffer hit, row miss, dan row conflict (acuan numerik: 10 ns, 50%, 20%, 30%, 18 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait row buffer hit, row miss, dan row conflict</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Row hit langsung membaca buffer terbuka (CL saja); row empty (miss) butuh t_RCD + CL; row conflict wajib menutup baris lama dulu (t_RP + t_RCD + CL). Sumber: JEDEC JESD79-4 (DDR4, 2012); JEDEC JESD79-5 (DDR5, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_avg = p_hit × CL + p_miss × (t_RCD + CL) + p_conf × (t_RP + t_RCD + CL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal t_CL = 10 ns, t_RCD = 10 ns, t_RP = 10 ns, dengan beban kerja p_hit = 50%, p_miss = 20%, p_conf = 30%. Maka t_avg = 0,5(10) + 0,2(20) + 0,3(30) = 5 + 4 + 9 = 18 ns. Latihan: (1) Hitung t_avg jika p_hit ditingkatkan ke 80% dan p_conf turun ke 10%. (2) Mengapa pola akses acak sangat merusak kinerja DRAM?</p>

  <h4>Batas Cakupan</h4>
  <p>Model menyederhanakan bus data tanpa antrean perintah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan manfaat lokalitas spasial bagi efisiensi DRAM maupun cache. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan latensi efektif DRAM selalu sama dengan CL padahal sebagian besar akses mengalami miss atau conflict.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC</h2></summary>

<p><strong>Catatan:</strong> Perbandingan teknis generasi DDR4 dan DDR5 mencakup tegangan daya, arsitektur kanal, sub-kanal, bandwidth puncak, PMIC, serta proteksi galat ECC. Rujukan utama: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <details>
  <summary><h3>A. Spesifikasi kelistrikan dan bandwidth DDR4 (JESD79-4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bandwidth puncak satu kanal DDR4 serta memetakan rel tegangan VDD, VDDQ, dan VPP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Spesifikasi kelistrikan dan bandwidth DDR4 (JESD79-4) pada Bab 7 (Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC) (melibatkan DDR4, JESD79-4, ECC)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada spesifikasi kelistrikan dan bandwidth ddr4 (jesd79-4)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada spesifikasi kelistrikan dan bandwidth ddr4 (jesd79-4) (acuan numerik: 25.600 MB/s, 25,6 GB/s, 51,2 GB/s)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait spesifikasi kelistrikan dan bandwidth ddr4 (jesd79-4)</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>JEDEC JESD79-4 menetapkan laju 1600–3200 MT/s, VDD/VDDQ = 1,2 V, dan VPP = 2,5 V (untuk penggerak wordline), lebar kanal tunggal 64-bit (72-bit untuk ECC). Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>BW_DDR4 = (laju_MT/s × 8 byte) = MB/s per kanal (non-ECC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu keping DIMM DDR4-3200 memiliki BW puncak = 3200 × 8 = 25.600 MB/s = 25,6 GB/s. Pada konfigurasi dual-channel (2 kanal), total BW mencapai 51,2 GB/s. Latihan: (1) Hitung BW satu kanal DDR4-2400. (2) Mengapa rel VPP 2,5 V dipisahkan dari VDD 1,2 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modul LRDIMM atau 3DS stacked server.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan dasar perbandingan langsung dengan lompatan arsitektur DDR5. Setelah menguasai bagian ini, pembaca berlanjut ke "Arsitektur DDR5 (JESD79-5): sub-kanal ganda dan PMIC on-DIMM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keping DIMM DDR4 bekerja di tegangan 1,5 V seperti DDR3.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur DDR5 (JESD79-5): sub-kanal ganda dan PMIC on-DIMM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pembagian satu DIMM DDR5 menjadi dua sub-kanal 32-bit independen serta pemindahan regulasi daya ke PMIC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Arsitektur DDR5 (JESD79-5): sub-kanal ganda dan PMIC on-DIMM pada Bab 7 (Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC) (melibatkan DDR5, JESD79-5, ECC, DDR4)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada arsitektur ddr5 (jesd79-5): sub-kanal ganda dan pmic on-dimm</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada arsitektur ddr5 (jesd79-5): sub-kanal ganda dan pmic on-dimm (acuan numerik: 51.200 MB/s, 51,2 GB/s)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait arsitektur ddr5 (jesd79-5): sub-kanal ganda dan pmic on-dimm</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>JEDEC JESD79-5 (Juli 2020) menetapkan 4800–8800 MT/s, VDD/VDDQ = 1,1 V, VPP = 1,8 V, serta dua sub-kanal 32-bit independen per DIMM (40-bit per sub-kanal pada ECC, total 80-bit). Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>BW_DDR5 = laju_MT/s × (2 × 4 byte) = laju_MT/s × 8 byte/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu keping DDR5-6400 mencapai BW puncak 6400 × 8 = 51.200 MB/s = 51,2 GB/s (dua kali lipat DDR4-3200) sambil memanfaatkan dua sub-kanal 32-bit agar dua permintaan 64-byte (BL16 × 4 byte) dilayani secara paralel. Latihan: (1) Hitung BW DDR5-4800 dan DDR5-8800 per DIMM. (2) Apa keuntungan menempatkan PMIC langsung di modul DIMM dibandingkan di motherboard?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci protokol SMBus/I3C manajemen PMIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan evolusi efisiensi daya dan paralelisme antarmuka DRAM modern. Setelah menguasai bagian ini, pembaca berlanjut ke "Mekanisme On-Die ECC pada DDR5 vs Side-Band ECC sistem".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kanal ganda dalam satu DIMM DDR5 dengan dual-channel penuh dua keping (128-bit data).</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme On-Die ECC pada DDR5 vs Side-Band ECC sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan koreksi galat internal chip (On-Die ECC) DDR5 dari ECC ujung-ke-ujung (side-band) yang terdeteksi CPU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme On-Die ECC pada DDR5 vs Side-Band ECC sistem pada Bab 7 (Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC) (melibatkan ECC, DDR5, DDR4)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme on-die ecc pada ddr5 vs side-band ecc sistem</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme on-die ecc pada ddr5 vs side-band ecc sistem (acuan numerik: 128 bit, 8 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme on-die ecc pada ddr5 vs side-band ecc sistem</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>On-Die ECC DDR5 menggunakan kode Hamming internal (misal 128 bit data + 8 bit paritas) untuk memperbaiki 1-bit error di dalam larik sebelum data keluar chip. Side-band ECC menambah jalur fisik (72-bit pada DDR4 atau 80-bit pada DDR5) untuk melindungi transfer di saluran PCB. Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Overhead bit paritas On-Die ECC = 8 / 128 = 6,25%; side-band DDR4 = 8 / 64 = 12,5%; side-band DDR5 = 16 / 64 = 25%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada DDR5 ECC DIMM, setiap sub-kanal 32-bit ditambah 8 bit ECC menjadi 40-bit (total 80-bit per DIMM). Namun modul DDR5 non-ECC konsumen tetap membawa On-Die ECC sehingga melindungi stabilitas internal sel, meski CPU tidak mendapat laporan koreksi galat maupun proteksi derau saluran PCB. Latihan: (1) Bandingkan persentase pin data tambahan DDR4 ECC vs DDR5 ECC. (2) Apakah DDR5 non-ECC aman untuk server kritis misi tanpa side-band ECC?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menurunkan matriks paritas kode Hamming (SEC-DED) secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk spesifikasi server, workstation, dan aplikasi industri. Setelah menguasai bagian ini, pembaca berlanjut ke "Manajemen daya dinamis, thermal throttling, dan rentang suhu".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim seluruh RAM DDR5 konsumen adalah ECC penuh setara RDIMM server.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen daya dinamis, thermal throttling, dan rentang suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyesuaian daya aktif ketika tegangan turun dari 1,2 V ke 1,1 V dan dampak suhu terhadap refresh rate.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Manajemen daya dinamis, thermal throttling, dan rentang suhu pada Bab 7 (Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC) (melibatkan DDR4, DDR5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada manajemen daya dinamis, thermal throttling, dan rentang suhu</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada manajemen daya dinamis, thermal throttling, dan rentang suhu (acuan numerik: 16%, 48%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait manajemen daya dinamis, thermal throttling, dan rentang suhu</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya switching dinamis sebanding dengan kuadrat tegangan (C·V²·f). Penurunan VDD dari 1,2 V ke 1,1 V menurunkan faktor V² sebesar (1,1/1,2)² = 0,840 (−16%). Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio daya dinamis = (V2 / V1)² pada beban C dan frekuensi f yang setara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua chip berkapasitansi dan frekuensi sama ditenagai 1,2 V (DDR4) vs 1,1 V (DDR5). Penurunan tegangan memangkas daya kapasitif sekitar 16%, sedangkan VPP turun dari 2,5 V ke 1,8 V memangkas faktor daya wordline sebesar (1,8/2,5)² = 0,518 (−48%). Latihan: (1) Hitung penghematan daya jika tegangan kelak turun ke 1,0 V. (2) Kapan mekanisme 2× refresh aktif pada DDR4?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan efisiensi konversi DC-DC PMIC (umumnya 90–94%).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tren tegangan rendah DRAM dengan target efisiensi pusat data. Setelah menguasai bagian ini, pembaca berlanjut ke "Ringkasan komparatif arsitektur SRAM vs DDR4 vs DDR5".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan laju transfer dari 3200 ke 6400 MT/s tidak menambah daya total meski VDD turun 0,1 V.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan komparatif arsitektur SRAM vs DDR4 vs DDR5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks keputusan pemilihan memori kerja untuk sistem tertanam, PC desktop, dan server.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ringkasan komparatif arsitektur SRAM vs DDR4 vs DDR5 pada Bab 7 (Standar DDR4 (JESD79-4) dan DDR5 (JESD79-5) serta ECC) (melibatkan SRAM, DDR4, DDR5, DRAM, AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ringkasan komparatif arsitektur sram vs ddr4 vs ddr5</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ringkasan komparatif arsitektur sram vs ddr4 vs ddr5 (acuan numerik: 80 MHz, 128 KB, 1 µA, 256 GB, 64 MB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ringkasan komparatif arsitektur sram vs ddr4 vs ddr5</li>
    <li>Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan mempertimbangkan lima kriteria: latensi akses acak, kepadatan kapasitas, bandwidth puncak, daya standby, serta kerumitan PCB dan controller. Sumber: JEDEC JESD79-4 (DDR4, Sept 2012); JEDEC JESD79-5 (DDR5, July 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya per byte vs bandwidth per watt menjadi fungsi objektif utama desain sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler sensor 80 MHz membutuhkan 128 KB RAM hemat daya tanpa controller DRAM → pilih SRAM AS6C62256 (3,0 V, standby 1 µA). Server basis data membutuhkan 256 GB dengan throughput tinggi dan proteksi error penuh → pilih DDR5 ECC (2 × 40-bit sub-kanal, 4800–6400 MT/s). Latihan: (1) Tentukan pilihan memori untuk router jaringan dengan buffer paket 64 MB. (2) Sebutkan dua alasan DDR5 belum menggantikan SRAM untuk cache L1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas LPDDR5X atau HBM3E yang lebih berfokus pada GPU dan ponsel flagship.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian memori volatil dan menyiapkan transisi ke keluarga ROM dan Flash. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan SRAM 128 MB sebagai RAM utama PC desktop karena tergiur latensi rendahnya tanpa menghitung harga dan luas silikon.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: ROM Klasik: Mask ROM dan PROM (One-Time Programmable)</h2></summary>

<p><strong>Catatan:</strong> Prinsip penyimpanan permanen non-volatil generasi pertama melalui pola topeng litografi pabrik (Mask ROM) dan pemutusan sekering mikro (PROM). Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <details>
  <summary><h3>A. Struktur matriks dioda dan transistor pada Mask ROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan tabel kebenaran biner menjadi pola koneksi baris-kolom pada larik Mask ROM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur matriks dioda dan transistor pada Mask ROM pada Bab 8 (ROM Klasik: Mask ROM dan PROM (One-Time Programmable))</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur matriks dioda dan transistor pada mask rom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur matriks dioda dan transistor pada mask rom (acuan numerik: 2.048 bit, 8 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur matriks dioda dan transistor pada mask rom</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mask ROM menanamkan keberadaan atau ketiadaan transistor/dioda di persimpangan wordline dan bitline saat fabrikasi wafer. Bit bernilai 1 atau 0 ditentukan secara permanen oleh topeng logam (mask). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas = jumlah_wordline × lebar_kolom bit; fungsi Boolean m-keluaran n-masukan membutuhkan ukuran 2^n × m bit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tabel sinus 8-bit dengan 256 sampel sudut disimpan dalam Mask ROM. Diperlukan 256 × 8 = 2.048 bit (256 byte) dengan 8 pin alamat dan 8 pin keluaran. Latihan: (1) Hitung kapasitas ROM untuk mengimplementasikan pengali biner 4-bit × 4-bit. (2) Mengapa biaya awal (NRE) Mask ROM tinggi namun biaya per chip massal sangat rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata letak difusi mask CMOS khusus atau ROM berbasis FPGA BRAM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar historis dan logis bagi PROM, EPROM, EEPROM, dan Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Mekanisme pemrograman OTP pada PROM (fusible-link dan antifuse)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Mask ROM masih dapat diprogram ulang oleh pengguna akhir dengan tegangan tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pemrograman OTP pada PROM (fusible-link dan antifuse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pemutusan sekering (fuse) dan pembentukkan hubung-singkat dielektrik (antifuse) pada PROM sekali program.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme pemrograman OTP pada PROM (fusible-link dan antifuse) pada Bab 8 (ROM Klasik: Mask ROM dan PROM (One-Time Programmable)) (melibatkan OTP)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme pemrograman otp pada prom (fusible-link dan antifuse)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme pemrograman otp pada prom (fusible-link dan antifuse) (acuan numerik: 40 mA, 20 µs, 50 mA, 10 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme pemrograman otp pada prom (fusible-link dan antifuse)</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PROM (Programmable ROM) dikirim dengan seluruh bit bernilai sama (misal logika 1 untuk fuse). Saat pemrograman, pulsa arus besar melelehkan sekering NiCr/polysilicon secara permanen; antifuse sebaliknya menembus oksida tipis menjadi jalur konduktif. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi pelelehan fuse E ≈ I_prog² × R_fuse × t_pulse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekering polysilicon beresistansi 25 Ω diprogram dengan arus pulsa 40 mA selama 20 µs. Energi yang diserap = (0,04)² × 25 × 20e-6 = 0,8 µJ, cukup memutus filamen tanpa merusak silikon di sekitarnya. Latihan: (1) Hitung energi jika I_prog naik ke 50 mA dan t_pulse = 10 µs. (2) Mengapa PROM antifuse unggul terhadap radiasi ruang angkasa dibanding memori muatan?</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas sirkuit verifikasi margin tegangan pasca-pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju teknologi memori non-volatil yang dapat dihapus ulang (EPROM). Setelah menguasai bagian ini, pembaca berlanjut ke "Implementasi fungsi logika kombinasional dengan ROM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memprogram ulang bit PROM dari 0 kembali menjadi 1 dengan membalik polaritas tegangan.</p>

  </details>

  <details>
  <summary><h3>C. Implementasi fungsi logika kombinasional dengan ROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ROM sebagai Look-Up Table (LUT) untuk mewujudkan fungsi Boolean majemuk tanpa mereduksi peta Karnaugh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Implementasi fungsi logika kombinasional dengan ROM pada Bab 8 (ROM Klasik: Mask ROM dan PROM (One-Time Programmable))</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada implementasi fungsi logika kombinasional dengan rom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada implementasi fungsi logika kombinasional dengan rom (acuan numerik: 2 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait implementasi fungsi logika kombinasional dengan rom</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris alamat ROM merepresentasikan satu minterm lengkap; kolom keluaran langsung menampung nilai 0/1 setiap fungsi target. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran LUT = 2^n × k bit untuk n variabel masukan dan k fungsi keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu rangkaian menerima 3 masukan (A, B, C) dan menghasilkan dua fungsi: F1 = Σm(0, 2, 5, 7) dan F2 = Σm(1, 3, 4, 6). ROM 8 × 2 bit diprogram: alamat 0→10, 1→01, 2→10, 3→01, 4→01, 5→10, 6→01, 7→10. Latihan: (1) Tentukan ukuran ROM untuk mengimplementasikan dekoder BCD ke 7-segmen. (2) Kapan gerbang logika diskrit lebih efisien daripada ROM?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada logika kombinasional murni tanpa umpan balik register.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan hubungan erat antara bab memori dan sistem digital kombinasional. Setelah menguasai bagian ini, pembaca berlanjut ke "Waktu akses, daya standby, dan keandalan OTP ROM".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ROM berukuran besar untuk fungsi paritas 16-bit padahal cukup memakai pohon gerbang XOR.</p>

  </details>

  <details>
  <summary><h3>D. Waktu akses, daya standby, dan keandalan OTP ROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan bebas refresh dan retensi permanen puluhan tahun pada PROM/Mask ROM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Waktu akses, daya standby, dan keandalan OTP ROM pada Bab 8 (ROM Klasik: Mask ROM dan PROM (One-Time Programmable)) (melibatkan OTP, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada waktu akses, daya standby, dan keandalan otp rom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada waktu akses, daya standby, dan keandalan otp rom (acuan numerik: 256 Kb)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait waktu akses, daya standby, dan keandalan otp rom</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena data dikodekan sebagai struktur fisik (metal atau fuse terputus), Mask ROM dan antifuse PROM kebal terhadap soft-error akibat partikel alfa. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Retensi data fisik umumnya &gt; 20–100 tahun tanpa daya; arus standby mendekati arus bocor dekoder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satelit komunikasi memilih PROM antifuse 256 Kb untuk menyimpan kode boot kritis agar tidak mengalami bit-flip akibat radiasi sinar kosmik yang kerap menyerang sel berbasis muatan terapung. Latihan: (1) Bandingkan risiko soft-error antara Mask ROM dan SRAM. (2) Mengapa chip boot immutable (Root of Trust) masih menggunakan Mask ROM pada SoC modern?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju FIT (Failures in Time) akibat elektromigrasi pada suhu &gt;125 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan mengapa teknologi ROM klasik tetap hidup di sektor dirgantara dan keamanan perangkat keras. Setelah menguasai bagian ini, pembaca berlanjut ke "Keterbatasan ROM klasik dan motivasi lahirnya UV-EPROM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh kode ROM pada komputer modern diganti penuh tanpa sisa Mask ROM di dalam chip CPU.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan ROM klasik dan motivasi lahirnya UV-EPROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi biaya pengembangan dan limbah perangkat keras saat terjadi revisi firmware pada PROM/Mask ROM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keterbatasan ROM klasik dan motivasi lahirnya UV-EPROM pada Bab 8 (ROM Klasik: Mask ROM dan PROM (One-Time Programmable)) (melibatkan EPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keterbatasan rom klasik dan motivasi lahirnya uv-eprom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keterbatasan rom klasik dan motivasi lahirnya uv-eprom</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keterbatasan rom klasik dan motivasi lahirnya uv-eprom</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kesalahan satu bit pada firmware memaksa pembuangan seluruh chip PROM atau pembuatan ulang topeng litografi baru bernilai puluhan ribu dolar. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Harris &amp; Harris (2007), Digital Design and Computer Architecture.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya total N unit: T_mask = NRE + N × c_unit_mask; T_prom = N × c_unit_prom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Mask ROM membutuhkan NRE Rp 450 juta dan c_unit = Rp 1.500, sedangkan PROM Rp 0 NRE dan c_unit = Rp 10.500, titik impas N = 450.000.000 / (10.500 − 1.500) = 50.000 unit. Di bawah 50.000 unit, PROM jauh lebih ekonomis. Latihan: (1) Hitung titik impas bila NRE Rp 180 juta. (2) Mengapa fase prototipe membutuhkan memori yang dapat dihapus ulang?</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi biaya hanya sebagai model ilustratif keputusan produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan sel Floating-Gate MOSFET pada bab EPROM. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan Mask ROM pabrik sebelum firmware lulus verifikasi menyeluruh pada tahap prototipe.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: EPROM: Sel Floating-Gate dan Penghapusan Sinar UV</h2></summary>

<p><strong>Catatan:</strong> Lompatan ke transistor gerbang terapung (Floating-Gate MOSFET), injeksi elektron panas (CHE), serta prosedur penghapusan sinar ultraviolet. Rujukan utama: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <details>
  <summary><h3>A. Struktur transistor Floating-Gate MOSFET (FAMOS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi gerbang kendali (control gate), lapisan oksida isolasi, dan gerbang terapung (floating gate) penyimpan elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Struktur transistor Floating-Gate MOSFET (FAMOS) pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada struktur transistor floating-gate mosfet (famos)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada struktur transistor floating-gate mosfet (famos) (acuan numerik: 2 fF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait struktur transistor floating-gate mosfet (famos)</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Floating gate dikelilingi sepenuhnya oleh isolator SiO2 berkualitas tinggi sehingga elektron yang terperangkap di dalamnya tidak memiliki jalur bocor DC selama puluhan tahun. Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran tegangan ambang: ΔV_TH = −Q_FG / C_CG (dengan Q_FG negatif ketika elektron terjebak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sel belum terprogram (tanpa elektron ekstra) memiliki V_TH = 1,5 V sehingga menyala (logika 1) saat control gate diberi tegangan baca 4,5 V. Setelah diisi elektron, V_TH bergeser naik menjadi 6,5 V sehingga tetap mati (logika 0) saat dibaca di 4,5 V. Latihan: (1) Hitung ΔV_TH jika kapasitansi kopling C_CG = 2 fF dan muatan elektron Q_FG = −10 fC. (2) Mengapa tegangan baca harus berada tepat di antara V_TH terhapus dan V_TH terprogram?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur single-level cell (SLC) 1 bit per transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Fisika inti yang dipakai ulang di seluruh bab EEPROM dan Flash NAND/NOR. Setelah menguasai bagian ini, pembaca berlanjut ke "Mekanisme pemrograman Channel Hot Electron (CHE)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gerbang terapung dihubungkan ke pin VCC saat daya utama mati.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pemrograman Channel Hot Electron (CHE)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana tegangan drain-source dan control gate tinggi melontarkan elektron melintasi penghalang oksida.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Mekanisme pemrograman Channel Hot Electron (CHE) pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV) (melibatkan EPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada mekanisme pemrograman channel hot electron (che)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada mekanisme pemrograman channel hot electron (che) (acuan numerik: 3,2 eV, 100 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait mekanisme pemrograman channel hot electron (che)</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CHE terjadi ketika medan listrik lateral tinggi di kanal mempercepat elektron hingga memiliki energi kinetik &gt;3,2 eV untuk melompati penghalang energi Si/SiO2 menuju floating gate. Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus pemrograman tipikal per sel besar (~ratusan µA), sehingga pemrograman dibatasi dalam kelompok kecil (byte/word).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menulis satu byte EPROM (misal seri 27C256), tegangan V_PP ~12,5 V diberikan ke control gate sementara V_DD ~6,25 V menaikkan medan kanal sehingga pulsa singkat 100 µs menyuntikkan elektron ke sel target. Latihan: (1) Mengapa CHE memakan daya jauh lebih tinggi dibandingkan tunneling FN? (2) Mengapa pemrograman dilakukan berulang sambil diverifikasi (intelligent algorithm)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model probabilitas lucky-electron secara kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul arus program tinggi pada EPROM dan NOR Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Penghapusan massal dengan sinar Ultraviolet (UV-C)".</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan tegangan 12,5 V V_PP pada pin biasa chip 5 V tanpa membaca datasheet sehingga merusak oksida gerbang.</p>

  </details>

  <details>
  <summary><h3>C. Penghapusan massal dengan sinar Ultraviolet (UV-C)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan efek fotolistrik internal saat cahaya UV-C (253,7 nm) membuang seluruh elektron dari floating gate secara serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Penghapusan massal dengan sinar Ultraviolet (UV-C) pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV) (melibatkan EPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada penghapusan massal dengan sinar ultraviolet (uv-c)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada penghapusan massal dengan sinar ultraviolet (uv-c) (acuan numerik: 4,89 eV, 3,2 eV, 256 Kb, 0xFF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait penghapusan massal dengan sinar ultraviolet (uv-c)</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foton UV berenergi E = h·c / λ ≈ 4,89 eV melebihi tinggi penghalang SiO2 (~3,2 eV), memberi energi elektron di floating gate agar keluar menuju substrat dan control gate. Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E [eV] = 1240 / λ [nm]; untuk λ = 253,7 nm diperoleh E = 4,89 eV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lampu UV-C 253,7 nm berintensitas 12.000 µW/cm² menyinari jendela kuarsa EPROM selama 20 menit untuk mengosongkan seluruh larik 256 Kb kembali ke logika 1 (0xFF). Total dosis = 12 mW/cm² × 1.200 s = 14,4 J/cm². Latihan: (1) Hitung energi foton cahaya tampak hijau 550 nm dan jelaskan mengapa tidak cukup menghapus EPROM. (2) Mengapa jendela paket harus memakai kaca kuarsa, bukan kaca biasa?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian keselamatan radiasi UV-C untuk mata dan kulit secara medis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa seluruh chip harus dicabut dari PCB untuk dihapus sebelum era EEPROM. Setelah menguasai bagian ini, pembaca berlanjut ke "Over-erase, margin verifikasi, dan keausan oksida".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jendela kuarsa terbuka tanpa stiker buram setelah diprogram sehingga data terhapus perlahan oleh sinar matahari.</p>

  </details>

  <details>
  <summary><h3>D. Over-erase, margin verifikasi, dan keausan oksida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis efek paparan UV berlebihan atau siklus program-hapus berulang yang menurunkan kualitas isolator SiO2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Over-erase, margin verifikasi, dan keausan oksida pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV) (melibatkan EPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada over-erase, margin verifikasi, dan keausan oksida</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada over-erase, margin verifikasi, dan keausan oksida</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait over-erase, margin verifikasi, dan keausan oksida</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan berulang memerangkap cacat muatan di dalam oksida (oxide trapping) yang mempersempit jendela ΔV_TH dan mengurangi retensi muatan. Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jendela margin = V_TH_program_min − V_TH_hapus_max &gt;= margin_aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>EPROM baru memiliki V_TH_hapus = 1,2 V dan V_TH_prog = 6,5 V (jendela 5,3 V). Setelah 100 siklus program/hapus, degradasi menggeser V_TH_hapus menjadi 2,4 V dan V_TH_prog menjadi 5,6 V (jendela menyempit ke 3,2 V). Latihan: (1) Berapa penurunan persentase lebar jendela margin? (2) Apa akibat jika tegangan baca berada di 5,0 V saat V_TH_prog turun ke 4,8 V?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi statistik pergeseran ambang pada array gigabit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep degradasi oksida yang kelak membatasi endurance EEPROM dan Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Keterbatasan paket jendela keramik dan biaya EPROM".</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan EPROM di bawah lampu UV selama berjam-jam tanpa batas waktu dengan anggapan semakin lama semakin bersih.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan paket jendela keramik dan biaya EPROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan paket CERDIP berjendela kuarsa (mahal) terhadap paket plastik OTP EPROM (murah).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Keterbatasan paket jendela keramik dan biaya EPROM pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV) (melibatkan EPROM, OTP, EEPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada keterbatasan paket jendela keramik dan biaya eprom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada keterbatasan paket jendela keramik dan biaya eprom</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait keterbatasan paket jendela keramik dan biaya eprom</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela kuarsa dan rangka keramik menyumbang sebagian besar biaya produksi EPROM. Untuk produksi massal, chip yang sama dikemas dalam plastik buram tanpa jendela (OTP EPROM). Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan biaya komponen = Harga_CERDIP − Harga_Plastik_OTP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila versi keramik berjendela seharga Rp 65.000/unit untuk pengembangan, produksi 10.000 unit beralih ke paket plastik OTP Rp 12.000/unit, menghemat Rp 530 juta. Latihan: (1) Mengapa EPROM tidak mendukung pembaruan firmware jarak jauh (OTA)? (2) Sebutkan dua keunggulan EEPROM dibandingkan UV-EPROM.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka harga bersifat ilustratif perbandingan paket.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alasan teknis kuat mengapa industri beralih ke EEPROM dan Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Pembacaan data EPROM dan kompatibilitas pin keluarga 27C".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghapus EPROM paket plastik menggunakan lampu UV dengan harapan foton menembus epoksi.</p>

  </details>

  <details>
  <summary><h3>F. Pembacaan data EPROM dan kompatibilitas pin keluarga 27C</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau tata letak pin standar EPROM seri 27C serta mode baca 5 V normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pembacaan data EPROM dan kompatibilitas pin keluarga 27C pada Bab 9 (EPROM: Sel Floating-Gate dan Penghapusan Sinar UV) (melibatkan EPROM, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pembacaan data eprom dan kompatibilitas pin keluarga 27c</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pembacaan data eprom dan kompatibilitas pin keluarga 27c (acuan numerik: 150 ns, 12 MHz, 83,3 ns, 166,7 ns, 16,7 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pembacaan data eprom dan kompatibilitas pin keluarga 27c</li>
    <li>Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mode baca, pin /CE dan /OE aktif rendah, sementara V_PP ditahan di VCC (5 V). Akses baca acak serupa SRAM asinkron. Sumber: Microchip AT28C256 DS20006386 (latar evolusi non-volatil); Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu akses tipikal berkisar 100–250 ns tergantung grade kecepatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip 27C256-150 memiliki t_ACC = 150 ns. Bila CPU berjalan pada 12 MHz (siklus 83,3 ns) dengan jendela baca 166,7 ns (2 siklus), chip terbaca tanpa wait-state ekstra dengan margin 16,7 ns. Latihan: (1) Hitung kebutuhan wait-state jika CPU dinaikkan ke 20 MHz. (2) Apa risiko mengaktifkan mode program saat chip terpasang di soket baca normal?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup seri berkapasitas besar 27C040/080.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan transisi kompatibilitas pin menuju parallel EEPROM AT28C256. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin V_PP mengambang (floating) selama operasi baca normal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)</h2></summary>

<p><strong>Catatan:</strong> Mekanisme Fowler-Nordheim tunneling dua arah untuk menghapus/menulis per byte tanpa sinar UV, dengan studi kasus datasheet AT28C256 dan 24LC256. Rujukan utama: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <details>
  <summary><h3>A. Fowler-Nordheim (FN) Tunneling dan sel 2T EEPROM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana medan listrik tinggi (&gt;10 MV/cm) melalui oksida tipis (~8–10 nm) memungkinkan elektron menembus penghalang secara kuantum dua arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Fowler-Nordheim (FN) Tunneling dan sel 2T EEPROM pada Bab 10 (EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)) (melibatkan EEPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada fowler-nordheim (fn) tunneling dan sel 2t eeprom</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada fowler-nordheim (fn) tunneling dan sel 2t eeprom</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait fowler-nordheim (fn) tunneling dan sel 2t eeprom</li>
    <li>Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel EEPROM memakai 2 transistor (2T): 1 transistor akses selektor per byte/bit agar hanya sel terpilih yang terpapar tegangan hapus tinggi, dan 1 transistor penyimpan FLOTOX. Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Medan listrik E = V_prog / t_ox.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pompa muatan internal menghasilkan V_prog = 12 V di atas oksida terowongan setebal t_ox = 10 nm, medan listrik mencapai E = 12 / 10e-9 = 1,2e9 V/m = 12 MV/cm, memicu tunneling FN efisien untuk mengisi maupun mengosongkan elektron. Latihan: (1) Hitung medan listrik bila t_ox dipertipis menjadi 8 nm dengan V_prog = 10 V. (2) Mengapa arsitektur 2T membatasi kepadatan maksimum EEPROM?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan kerapatan arus FN J = A·E²·exp(−B/E) secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa EEPROM dapat dihapus per byte namun kalah padat dibanding Flash 1T. Setelah menguasai bagian ini, pembaca berlanjut ke "Spesifikasi dan mode tulis halaman (page write) AT28C256".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penghapusan EEPROM membutuhkan tegangan 12 V eksternal (chip modern memakai charge pump internal dari 5 V atau 3,3 V).</p>

  </details>

  <details>
  <summary><h3>B. Spesifikasi dan mode tulis halaman (page write) AT28C256</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu penulisan seluruh chip AT28C256 dengan mode byte-write dibandingkan page-write 64 byte.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Spesifikasi dan mode tulis halaman (page write) AT28C256 pada Bab 10 (EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)) (melibatkan AT28C256, EEPROM, CMOS)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada spesifikasi dan mode tulis halaman (page write) at28c256</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada spesifikasi dan mode tulis halaman (page write) at28c256 (acuan numerik: 250 ns, 10 ms, 3 ms, 40 mA, 200 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait spesifikasi dan mode tulis halaman (page write) at28c256</li>
    <li>Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Microchip AT28C256 (DS20006386): 256-Kbit (32.768 × 8) Paged Parallel EEPROM, VCC 4,5–5,5 V, t_ACC 150/200/250 ns, halaman 64 byte, siklus tulis mandiri (self-timed) 10 ms maks (3 ms pada AT28C256F), endurance 10.000 siklus (100.000 pada AT28C256E), retensi &gt;10 tahun, I_CC 40 mA maks, I_SB CMOS 200 µA maks. Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_total = (Kapasitas_byte / ukuran_tulis) × t_WC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menulis penuh 32.768 byte pada AT28C256 (t_WC = 10 ms): secara byte-write memakan 32.768 × 10 ms = 327,68 detik (~5,46 menit). Dengan page-write 64 byte (512 halaman): 512 × 10 ms = 5,12 detik (64× lebih cepat). Pada varian cepat AT28C256F (3 ms): 1,54 detik. Latihan: (1) Hitung waktu tulis penuh 32 KB jika hanya 16 byte per halaman yang dipakai. (2) Apa akibat jika byte ke-65 melintasi batas halaman tanpa jeda 10 ms?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Software Data Protection (SDP) 3-byte command sequence secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh nyata desain halaman yang kelak muncul kembali pada Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "Deteksi selesai tulis: DATA polling dan toggle bit".</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penulisan melintasi batas halaman (page wrap-around) sehingga menimpa byte awal halaman yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi selesai tulis: DATA polling dan toggle bit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengimplementasikan mekanisme perangkat lunak efisien untuk menunggu akhir siklus tulis internal tanpa delay statis boros waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Deteksi selesai tulis: DATA polling dan toggle bit pada Bab 10 (EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)) (melibatkan AT28C256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada deteksi selesai tulis: data polling dan toggle bit</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada deteksi selesai tulis: data polling dan toggle bit (acuan numerik: 10 ms, 4 ms, 6 ms, 15 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait deteksi selesai tulis: data polling dan toggle bit</li>
    <li>Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama siklus tulis 3–10 ms berlangsung, pembacaan alamat terakhir pada AT28C256 mengeluarkan komplemen bit D7 (/DATA polling) atau membalik bit D6 pada tiap pembacaan berurutan (toggle bit). Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi waktu = t_tulis_aktual / t_WC_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu tulis tipikal AT28C256 hanya 4 ms dibandingkan batas maksimum datasheet 10 ms, penggunaan /DATA polling memungkinkan CPU melanjutkan kerja 6 ms lebih cepat per halaman. Pada 512 halaman, ini menghemat 512 × 6 ms = 3,07 detik. Latihan: (1) Buat diagram alur polling bit D7 hingga stabil. (2) Mengapa tetap wajib memberi timeout perangkat lunak 15 ms?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas polling ACK pada EEPROM serial I2C.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik standar driver firmware untuk EEPROM paralel maupun NOR Flash. Setelah menguasai bagian ini, pembaca berlanjut ke "EEPROM serial I2C (24LC256): pengkabelan dan efisiensi pin".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membaca data valid dari EEPROM 1 ms setelah /WE naik tanpa polling.</p>

  </details>

  <details>
  <summary><h3>D. EEPROM serial I2C (24LC256): pengkabelan dan efisiensi pin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu transfer halaman 64 byte melalui bus I2C 400 kHz dan menentukan kapasitas maksimum di satu bus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: EEPROM serial I2C (24LC256): pengkabelan dan efisiensi pin pada Bab 10 (EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)) (melibatkan EEPROM, I2C, 24LC256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada eeprom serial i2c (24lc256): pengkabelan dan efisiensi pin</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada eeprom serial i2c (24lc256): pengkabelan dan efisiensi pin (acuan numerik: 32 KB, 400 kHz, 5 ms, 603 bit, 1,51 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait eeprom serial i2c (24lc256): pengkabelan dan efisiensi pin</li>
    <li>Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Microchip 24LC256: 256-Kbit (32 KB) serial EEPROM, VCC 2,5–5,5 V, halaman 64 byte, clock I2C hingga 400 kHz (Fast Mode), t_WC = 5 ms, endurance 1.000.000 siklus. Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_kirim_bit = (jumlah_byte_overhead + jumlah_data) × 9 bit / f_SCL (1 bit ACK per byte).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menulis 1 halaman (64 byte) ke 24LC256 @ 400 kHz membutuhkan 1 byte device address + 2 byte memory address + 64 byte data = 67 byte = 603 bit (+ start/stop ≈ 605 siklus). Waktu bus = 605 / 400.000 = 1,51 ms. Ditambah siklus tulis internal 5 ms = 6,51 ms per halaman. Untuk 512 halaman: 3,33 detik. Latihan: (1) Hitung waktu bila frekuensi diturunkan ke 100 kHz. (2) Berapa chip 24LC256 yang dapat berbagi satu bus I2C dengan 3 pin alamat (A0–A2)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi resistor pull-up R_P berdasarkan kapasitansi bus I2C.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan mengapa EEPROM serial jauh lebih populer di PCB modern daripada 28-pin paralel. Setelah menguasai bagian ini, pembaca berlanjut ke "Perhitungan daya tahan (endurance) dan wear-leveling sederhana".</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan 1 siklus bit ACK per byte saat menghitung waktu transfer serial I2C.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan daya tahan (endurance) dan wear-leveling sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung umur operasional EEPROM ketika mencatat parameter log setiap beberapa detik dan merancang rotasi slot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perhitungan daya tahan (endurance) dan wear-leveling sederhana pada Bab 10 (EEPROM: Penghapusan Elektrik per Byte (Paralel &amp; Serial)) (melibatkan AT28C256, 24LC256, EEPROM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perhitungan daya tahan (endurance) dan wear-leveling sederhana</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perhitungan daya tahan (endurance) dan wear-leveling sederhana</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perhitungan daya tahan (endurance) dan wear-leveling sederhana</li>
    <li>Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Endurance adalah jumlah maksimum siklus tulis/hapus sebelum oksida sel mengalami kegagalan retensi (AT28C256 = 10.000; 24LC256 = 1.000.000). Sumber: Microchip AT28C256 DS20006386; Microchip 24LC256 Datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Umur [tahun] = (Endurance × N_slot) / (jumlah_tulis_per_hari × 365).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Datalogger menulis counter 4 byte ke 1 alamat tetap 24LC256 (1.000.000 siklus) setiap 10 detik (8.640 tulis/hari). Umur = 1.000.000 / (8.640 × 365) = 0,317 tahun (~116 hari!). Dengan merotasi penulisan melintasi 32 slot (128 byte), umur melonjak menjadi 32 × 116 hari ≈ 10,2 tahun. Latihan: (1) Hitung umur jika memakai AT28C256 (10.000 siklus) tanpa rotasi pada 10 tulis/hari. (2) Kapan EEPROM harus dihindari untuk logging kontinu?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CRC untuk mendeteksi tulis terpotong saat mati listrik (power-fail).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batasan fisik tunneling FN dengan teknik wear-leveling pada Flash. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan variabel detak detik atau counter suhu setiap 1 detik di alamat tunggal EEPROM tanpa wear-leveling.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI</h2></summary>

<p><strong>Catatan:</strong> Kepadatan 1T Flash NOR dengan penghapusan per sektor/blok, kemampuan Execute-in-Place (XiP), serta studi kasus Winbond W25Q128JV. Rujukan utama: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <details>
  <summary><h3>A. Topologi paralel sel NOR dan kemampuan akses acak cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa koneksi paralel tiap sel ke bitline menghasilkan waktu baca acak cepat dan mendukung Execute-in-Place (XiP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Topologi paralel sel NOR dan kemampuan akses acak cepat pada Bab 11 (Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI) (melibatkan NOR, SRAM, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada topologi paralel sel nor dan kemampuan akses acak cepat</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada topologi paralel sel nor dan kemampuan akses acak cepat (acuan numerik: 2 MB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait topologi paralel sel nor dan kemampuan akses acak cepat</li>
    <li>Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada NOR Flash, setiap transistor sel terhubung paralel antara bitline dan jalur ground bersama seperti gerbang NOR. CPU dapat mengambil instruksi langsung tanpa menyalin seluruh firmware ke RAM (XiP). Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Granularitas tulis: byte/page (256 byte); granularitas hapus: sektor (4 KB) atau blok (32 KB/64 KB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler 32-bit mengeksekusi firmware 2 MB langsung dari NOR Flash internal (XiP). Waktu akses baca stabil rendah memungkinkan eksekusi kode tanpa menghabiskan SRAM berharga. Latihan: (1) Mengapa ukuran fisik sel NOR (~10F²) lebih besar daripada sel NAND (~4F²)? (2) Kapan menyalin bagian kode kritis dari Flash ke SRAM masih diperlukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Flash paralel CFI 16-bit secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung arsitektur seri pada bab Flash NAND. Setelah menguasai bagian ini, pembaca berlanjut ke "Studi kasus Winbond W25Q128JV: organisasi 128-Mbit Serial NOR".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh Flash NOR dapat ditimpa dari bit 0 kembali ke 1 tanpa menghapus satu sektor 4 KB terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus Winbond W25Q128JV: organisasi 128-Mbit Serial NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan struktur halaman 256 byte, sektor 4 KB, blok 32 KB/64 KB pada Winbond W25Q128JV Rev. F.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi kasus Winbond W25Q128JV: organisasi 128-Mbit Serial NOR pada Bab 11 (Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI) (melibatkan W25Q128JV, NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus winbond w25q128jv: organisasi 128-mbit serial nor</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus winbond w25q128jv: organisasi 128-mbit serial nor (acuan numerik: 16 MiB, 4 KB, 32 KB, 64 KB, 0x001234)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus winbond w25q128jv: organisasi 128-mbit serial nor</li>
    <li>Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W25Q128JV berkapasitas 128 Mbit = 16 MiB (16.777.216 byte). Terdiri dari 65.536 halaman (256 byte), dikelompokkan dalam 4.096 sektor (4 KB), 512 blok (32 KB), atau 256 blok (64 KB). Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah unit = Total_byte / Ukuran_unit; bit alamat 16 MiB = 24 bit (0x000000–0xFFFFFF).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memperbarui 1 byte konfigurasi di alamat 0x001234, firmware wajib membaca seluruh sektor 4 KB (0x001000–0x001FFF) ke buffer RAM, mengubah byte 0x234 di RAM, menghapus sektor 4 KB tersebut, lalu memprogram ulang 16 halaman × 256 byte. Latihan: (1) Tentukan rentang alamat sektor 4 KB yang memuat 0x0A5678. (2) Berapa jumlah perintah Page Program untuk menulis penuh satu blok 64 KB?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci register status SR1/SR2/SR3 dan proteksi blok OTP.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh praktis paling umum pada router, BIOS motherboard, dan papan ESP32/STM32. Setelah menguasai bagian ini, pembaca berlanjut ke "Antarmuka Standard, Dual, dan Quad SPI hingga 133 MHz".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim perintah tulis baru untuk mengubah 0x55 menjadi 0xAA tanpa melakukan Sector Erase terlebih dahulu (hasil logika AND: 0x55 &amp; 0xAA = 0x00).</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka Standard, Dual, dan Quad SPI hingga 133 MHz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bandwidth baca puncak teoretis W25Q128JV pada mode 1-bit, 2-bit (Dual), dan 4-bit (Quad) SPI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Antarmuka Standard, Dual, dan Quad SPI hingga 133 MHz pada Bab 11 (Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI) (melibatkan SPI, W25Q128JV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada antarmuka standard, dual, dan quad spi hingga 133 mhz</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada antarmuka standard, dual, dan quad spi hingga 133 mhz (acuan numerik: 133 MHz, 16,625 MB/s, 33,25 MB/s, 66,5 MB/s, 4 MB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait antarmuka standard, dual, dan quad spi hingga 133 mhz</li>
    <li>Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W25Q128JV Rev. F mendukung Standard SPI (1 jalur data), Dual SPI (2 jalur IO0–IO1), dan Quad SPI (4 jalur IO0–IO3) dengan clock maksimum hingga 133 MHz (ekuivalen 532 Mbit/s pada Quad). Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>BW [MB/s] = (f_clock [MHz] × jumlah_jalur_data) / 8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f_clock = 133 MHz: Standard SPI = (133 × 1) / 8 = 16,625 MB/s; Dual SPI = 33,25 MB/s; Quad SPI = (133 × 4) / 8 = 66,5 MB/s (mengabaikan overhead perintah/dummy cycle). Latihan: (1) Hitung waktu menyalin image firmware 4 MB pada mode Quad SPI 104 MHz ideal. (2) Berapa persen penurunan bandwidth efektif jika terdapat 20% overhead protokol?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup mode Octal SPI (xSPI) DDR 8-jalur.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana antarmuka serial modern menyamai kecepatan baca paralel lama dengan jumlah pin jauh lebih sedikit. Setelah menguasai bagian ini, pembaca berlanjut ke "Operasi Program (CHE/tunneling), Sector Erase, dan bit 1→0".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan clock 133 MHz dengan instruksi Read Data standar (0x03) yang dibatasi frekuensi lebih rendah (50 MHz) alih-alih Fast Read (0x0B/0xEB).</p>

  </details>

  <details>
  <summary><h3>D. Operasi Program (CHE/tunneling), Sector Erase, dan bit 1→0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami aturan asimetri pemrograman bit Flash: tulis hanya mengubah 1→0, sedangkan hapus mereset seluruh sektor ke 1 (0xFF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Operasi Program (CHE/tunneling), Sector Erase, dan bit 1→0 pada Bab 11 (Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI) (melibatkan NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada operasi program (che/tunneling), sector erase, dan bit 1→0</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada operasi program (che/tunneling), sector erase, dan bit 1→0 (acuan numerik: 0xFF, 0x000100, 0xF0, 0x3C, 0x30)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait operasi program (che/tunneling), sector erase, dan bit 1→0</li>
    <li>Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan terhapus (erased) pada Flash NOR berisi seluruh bit 1 (0xFF). Operasi Page Program hanya menyuntikkan elektron sehingga mampu mengubah bit 1 menjadi 0, tidak sebaliknya. Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil tulis tanpa erase: Data_baru_tersimpan = Data_lama AND Data_tulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan lokasi 0x000100 bernilai 0xF0 (11110000). Jika kita menulis 0x3C (00111100) tanpa menghapus sektor, nilai yang tersimpan adalah 0xF0 &amp; 0x3C = 0x30 (00110000). Bit 2–3 tetap 0! Latihan: (1) Hitung hasil AND jika byte 0xA5 ditimpa 0x5A tanpa erase. (2) Manfaatkan sifat 1→0 untuk merancang penanda log (commit flag) tanpa hapus sektor.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan level logika bit, tanpa merinci kurva arus pompa muatan erase.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep fundamental di balik append-only log pada sistem berkas tertanam (LittleFS/SPIFFS). Setelah menguasai bagian ini, pembaca berlanjut ke "Pemanfaatan Dual-Flash dan caching pada sistem XiP".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka memori Flash kosong yang baru dihapus berisi 0x00 seperti SRAM nol.</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan Dual-Flash dan caching pada sistem XiP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh cache instruksi CPU terhadap performa eksekusi langsung dari Quad SPI NOR Flash.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pemanfaatan Dual-Flash dan caching pada sistem XiP pada Bab 11 (Flash NOR: Arsitektur, Execute-in-Place, dan Antarmuka SPI) (melibatkan SPI, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pemanfaatan dual-flash dan caching pada sistem xip</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pemanfaatan dual-flash dan caching pada sistem xip (acuan numerik: 200 MHz, 100 MHz, 50 MB/s, 120 ns, 640 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pemanfaatan dual-flash dan caching pada sistem xip</li>
    <li>Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat CPU mengalami cache miss, satu baris cache (misal 32 byte) diisi lewat burst Quad SPI. Cache hit meniadakan latensi SPI sehingga performa mendekati SRAM internal. Sumber: Winbond W25Q128JV Rev. F (27 Maret 2018).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>CPI_eff = CPI_base + miss_rate × penalti_miss_siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU 200 MHz (5 ns/siklus) mengambil baris 32 byte dari QSPI 100 MHz (50 MB/s). Overhead perintah + alamat + dummy ≈ 120 ns; transfer 32 byte ≈ 640 ns; total = 760 ns (152 siklus). Jika miss rate instruksi hanya 1%, rata-rata penalti = 0,01 × 152 = 1,52 siklus/instruksi. Latihan: (1) Hitung penalti rata-rata bila miss rate turun ke 0,2%. (2) Mengapa ukuran burst QSPI sebaiknya disamakan dengan panjang cache line?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kontensi bus DMA ketika mengambil grafis dan instruksi dari Flash yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani bab Flash NOR menuju bab hierarki memori (cache). Setelah menguasai bagian ini, pembaca berlanjut ke Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan loop komputasi intensif langsung dari Flash SPI tanpa mengaktifkan instruction cache (I-Cache).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok</h2></summary>

<p><strong>Catatan:</strong> Susunan seri string transistor NAND untuk penyimpanan massal gigabyte-terabyte, evolusi SLC/MLC/TLC/QLC, serta penanganan bad block dan halaman. Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <details>
  <summary><h3>A. Topologi seri string NAND vs paralel NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan area sel (~4F² vs ~10F²), latensi baca acak, dan throughput sekuensial antara NAND dan NOR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Topologi seri string NAND vs paralel NOR pada Bab 12 (Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok) (melibatkan NAND, NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada topologi seri string nand vs paralel nor</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada topologi seri string nand vs paralel nor (acuan numerik: 1 MB, 64 KB, 16 KB, 100 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait topologi seri string nand vs paralel nor</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada NAND Flash, 32–128 sel disusun seri dalam satu string sehingga hanya membutuhkan satu kontak bitline bersama. Ini memangkas ukuran silikon drastis namun menaikkan resistansi baca seri. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran blok tipikal NAND jauh lebih besar (misal 128 KB–4 MB) dengan halaman (page) 4 KB–16 KB + area cadangan (spare/OOB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus 1 MB data pada NOR (sektor 64 KB) membutuhkan 16 perintah hapus, sedangkan pada NAND (blok 1 MB) cukup 1 perintah hapus terparalelisasi. Sebaliknya, membaca 1 byte acak pada NOR hanya puluhan nanodetik, sementara NAND wajib membaca satu halaman penuh (4–16 KB) ke buffer dalam 25–100 µs. Latihan: (1) Sebutkan dua aplikasi ideal untuk NAND dan dua untuk NOR. (2) Mengapa NAND tidak cocok untuk XiP langsung?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip string transistor; pengendali SSD (SSD controller) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa USB drive dan penyimpanan massal memakai NAND. Setelah menguasai bagian ini, pembaca berlanjut ke "Evolusi bit per sel: SLC, MLC, TLC, dan QLC".</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga per GB NAND mentah terhadap NOR tanpa melihat perbedaan fungsi akses acak.</p>

  </details>

  <details>
  <summary><h3>B. Evolusi bit per sel: SLC, MLC, TLC, dan QLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah tingkat ambang tegangan (2^k) dan mengaitkannya dengan ketahanan siklus tulis serta margin derau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Evolusi bit per sel: SLC, MLC, TLC, dan QLC pada Bab 12 (Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok) (melibatkan ECC)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada evolusi bit per sel: slc, mlc, tlc, dan qlc</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada evolusi bit per sel: slc, mlc, tlc, dan qlc (acuan numerik: 1 bit, 2 bit, 3 bit, 4 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait evolusi bit per sel: slc, mlc, tlc, dan qlc</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan k bit per sel membagi jendela tegangan V_TH menjadi 2^k level terpisah: SLC (1 bit = 2 level), MLC (2 bit = 4), TLC (3 bit = 8), QLC (4 bit = 16 level). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah level L = 2^k; lebar celah tegangan rata-rata ≈ V_window / (2^k − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jendela tegangan efektif floating gate adalah 3,0 V: pada SLC (2 level) jarak antar level 3,0 V; pada MLC (4 level) 1,0 V; pada TLC (8 level) 0,43 V; pada QLC (16 level) hanya 0,20 V! Celah yang sempit membuat QLC lebih rentan derau, lambat saat tulis, dan memiliki endurance jauh lebih rendah. Latihan: (1) Hitung jarak level teoretis untuk PLC (5 bit/sel) pada jendela 3,0 V. (2) Mengapa TLC membutuhkan koreksi error (ECC) lebih kuat daripada SLC?</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan pembagian level linier ideal (praktiknya adaptif).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika V_TH bab EPROM dengan ekonomi penyimpanan massal modern. Setelah menguasai bagian ini, pembaca berlanjut ke "Operasi baca-tulis berbasis page dan hapus berbasis block".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan tulis dan daya tahan siklus TLC/QLC setara SLC karena sama-sama disebut Flash NAND.</p>

  </details>

  <details>
  <summary><h3>C. Operasi baca-tulis berbasis page dan hapus berbasis block</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung waktu efektif serta risiko write amplification pada skala sistem akibat ketidakcocokan ukuran tulis dan hapus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Operasi baca-tulis berbasis page dan hapus berbasis block pada Bab 12 (Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok) (melibatkan NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada operasi baca-tulis berbasis page dan hapus berbasis block</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada operasi baca-tulis berbasis page dan hapus berbasis block (acuan numerik: 16 KB, 4 KB, 512 KB, 508 KB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait operasi baca-tulis berbasis page dan hapus berbasis block</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NAND membaca dan menulis dalam satuan page (misal 4 KB/8 KB/16 KB), namun hanya dapat menghapus dalam satuan block (kumpulan 64–512 page). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Write Amplification Factor (WAF) = Total_byte_ditulis_ke_media / Total_byte_diminta_host.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Host meminta memperbarui 4 KB data pada halaman yang sudah berisi data lain di blok 512 KB (128 halaman). Jika seluruh blok penuh data valid, sistem harus menyalin 508 KB + 4 KB baru = 512 KB ke blok kosong baru lalu menghapus blok lama. WAF lokal = 512 / 4 = 128×! Latihan: (1) Hitung WAF jika 64 halaman valid harus dipindahkan saat menulis 16 halaman baru. (2) Apa hubungan antara WAF tinggi dan umur Flash NAND?</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan WAF pada level sel/blok fisik, TIDAK membahas algoritma FTL/garbage collection SSD controller.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas transisi yang tegas sesuai Batas Cakupan buku. Setelah menguasai bagian ini, pembaca berlanjut ke "Area Out-of-Band (OOB/spare), bad block, dan bit-flip".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penghapusan satu berkas kecil di NAND langsung menghapus blok fisiknya saat itu juga.</p>

  </details>

  <details>
  <summary><h3>D. Area Out-of-Band (OOB/spare), bad block, dan bit-flip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas area cadangan OOB untuk menyimpan metadata ECC dan penanda blok rusak pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Area Out-of-Band (OOB/spare), bad block, dan bit-flip pada Bab 12 (Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok) (melibatkan NAND, ECC)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada area out-of-band (oob/spare), bad block, dan bit-flip</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada area out-of-band (oob/spare), bad block, dan bit-flip (acuan numerik: 10%, 100%, 5,47%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait area out-of-band (oob/spare), bad block, dan bit-flip</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap page NAND memiliki area ekstra OOB (umumnya ~3–10% kapasitas) untuk paritas ECC dan flag bad block. Blok yang gagal uji pabrik ditandai sejak awal di byte tertentu OOB. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas fisik total per page = Data_main + Spare_OOB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Halaman NAND berukuran 4.096 byte data + 224 byte OOB = 4.320 byte total. Persentase overhead OOB = (224 / 4.096) × 100% = 5,47%. Satu blok berisi 64 halaman memiliki 262.144 byte data dan 14.336 byte OOB. Latihan: (1) Hitung overhead OOB untuk halaman 8.192 byte + 448 byte spare. (2) Mengapa firmware dilarang menghapus blok sebelum memeriksa penanda bad block pabrik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skema pengkodean LDPC kompleks di dalam SSD controller.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan keandalan mentah NAND dibandingkan NOR. Setelah menguasai bagian ini, pembaca berlanjut ke "Perbandingan teknis komprehensif: NOR Flash vs NAND Flash".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh chip NAND secara membabi buta sehingga menghilangkan tanda bad block bawaan pabrik.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan teknis komprehensif: NOR Flash vs NAND Flash</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel keputusan pemilihan NOR atau NAND berdasarkan kepadatan, kecepatan baca acak, tulis, hapus, dan keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbandingan teknis komprehensif: NOR Flash vs NAND Flash pada Bab 12 (Flash NAND: Kepadatan Tinggi, Sel Multi-Level, dan Blok) (melibatkan NOR, NAND, W25Q128JV, SPI)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbandingan teknis komprehensif: nor flash vs nand flash</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbandingan teknis komprehensif: nor flash vs nand flash (acuan numerik: 16 MB, 128 GB, 1 MB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbandingan teknis komprehensif: nor flash vs nand flash</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NOR unggul untuk kode boot, XiP, baca acak cepat, dan keandalan tinggi (kapasitas MB–Gb). NAND unggul untuk penyimpanan data massal berbiaya per GB rendah (kapasitas GB–TB). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Winbond W25Q128JV Rev. F (sebagai pembanding NOR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter pembanding utama: kecepatan baca acak, throughput tulis, ukuran blok hapus, ketahanan bad block, dan biaya/GB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perangkat IoT industri membutuhkan 16 MB untuk bootloader dan kode aplikasi bebas bad block → pilih Winbond W25Q128JV (NOR Flash). Kamera aksi merekam video 4K kontinu 128 GB → pilih memori berbasis NAND. Latihan: (1) Jelaskan alasan mengapa BIOS/UEFI motherboard PC masih memakai chip NOR Flash kecil alih-alih partisi NAND. (2) Bandingkan waktu tulis 1 MB pada NOR SPI vs NAND paralel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas controller NVMe/PCIe (cakupan bidang 08 Ilmu Komputer).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keluarga memori non-volatil semikonduktor sebelum masuk ke bab 3D NAND dan keandalan. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Flash NOR berkapasitas besar untuk menyimpan rekaman video kontinu ber-throughput tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: 3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik</h2></summary>

<p><strong>Catatan:</strong> Mengatasi batas penskalaan planar 2D melalui tumpukan vertikal 3D NAND, teknologi charge trap SiN, read disturb, dan retensi data. Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <details>
  <summary><h3>A. Batas penskalaan 2D planar dan prinsip tumpukan vertikal 3D NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pengecilan node planar (&lt;15 nm) memicu interferensi sel dan bagaimana 3D NAND menambah kepadatan via lapisan vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Batas penskalaan 2D planar dan prinsip tumpukan vertikal 3D NAND pada Bab 13 (3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik) (melibatkan NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada batas penskalaan 2d planar dan prinsip tumpukan vertikal 3d nand</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada batas penskalaan 2d planar dan prinsip tumpukan vertikal 3d nand</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait batas penskalaan 2d planar dan prinsip tumpukan vertikal 3d nand</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada planar 2D, jarak antar floating gate terlalu dekat sehingga kapasitansi kopling menyebabkan sel tetangga mengganggu tegangan ambang (cell-to-cell interference). 3D NAND menumpuk string memori secara vertikal dalam puluhan hingga ratusan lapisan (layer). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kepadatan areal 3D ≈ Kepadatan_dasar × jumlah_layer × bit_per_sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan jumlah lapisan naik dari 64 layer ke 128 layer pada ukuran die yang sama, kapasitas chip berlipat 2× tanpa harus memperkecil ukuran transistor individual yang rentan kebocoran. Latihan: (1) Hitung kenaikan kepadatan bila beralih dari 96 layer MLC ke 128 layer TLC. (2) Apa tantangan manufaktur utama saat mengebor kanal vertikal menembus &gt;200 lapisan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia etsa plasma kriogenik pabrik semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan bagaimana biaya per GB terus turun tanpa bergantung pada shrinking planar. Setelah menguasai bagian ini, pembaca berlanjut ke "Charge Trap Flash (CTF) vs Floating-Gate konvensional".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 3D NAND menggunakan transistor lebih kecil dibanding planar 15 nm.</p>

  </details>

  <details>
  <summary><h3>B. Charge Trap Flash (CTF) vs Floating-Gate konvensional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penyimpanan muatan terlokalisasi pada isolator silikon nitrida (Si3N4) dengan konduktor polysilicon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Charge Trap Flash (CTF) vs Floating-Gate konvensional pada Bab 13 (3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik) (melibatkan NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada charge trap flash (ctf) vs floating-gate konvensional</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada charge trap flash (ctf) vs floating-gate konvensional</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait charge trap flash (ctf) vs floating-gate konvensional</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Floating-Gate konduktif kehilangan seluruh muatan bila ada satu cacat bocor (pinhole) di oksida. Charge Trap Flash (CTF) mengikat elektron di perangkap isolator SiN sehingga cacat lokal hanya memengaruhi sedikit muatan. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Stabilitas lokal CTF memungkinkan pengurangan tebal dielektrik efektif dan interferensi kapasitif lebih rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada struktur SONOS/CTF, elektron terperangkap tepat di atas kanal yang ditembak tegangan. Jika terjadi satu kebocoran mikro pada oksida terowongan bawah, sisa lapisan SiN tetap menahan muatan sehingga bit tidak langsung gagal total. Latihan: (1) Sebutkan dua keunggulan CTF dalam arsitektur 3D NAND. (2) Mengapa polysilicon sulit dibuat seragam di dalam lubang vertikal yang sangat sempit?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi tegangan kerja antar pabrikan (BiCS, V-NAND, Xtacking).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas model transistor memori dari bab EPROM/NOR ke era modern. Setelah menguasai bagian ini, pembaca berlanjut ke "Fenomena read disturb dan program disturb".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Charge Trap Flash bersifat volatil seperti kapasitor DRAM.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena read disturb dan program disturb</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana pembacaan berulang pada satu halaman dapat menggeser V_TH sel lain di dalam blok yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Fenomena read disturb dan program disturb pada Bab 13 (3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik) (melibatkan NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada fenomena read disturb dan program disturb</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada fenomena read disturb dan program disturb</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait fenomena read disturb dan program disturb</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat membaca 1 halaman dalam string NAND, sel lain yang tidak dibaca harus diberi tegangan pass (V_PASS ~6–8 V) agar menghantar. Pengulangan ratusan ribu kali menciptakan efek pemrograman lemah tak disengaja (read disturb). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total stres disturb sebanding dengan (jumlah_baca_blok × durasi_pulsa_baca).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu blok data statis (jarang ditulis) dibaca 1.000.000 kali, sel yang tadinya terhapus (1) berisiko bergeser menjadi terlalu positif dan terbaca sebagai 0. Mitigasinya: penyegaran blok (pindahkan ke blok baru bila ambang hitung baca tercapai). Latihan: (1) Mengapa efek read disturb paling terasa pada sel TLC/QLC? (2) Apa perbedaan mekanisme antara read disturb dan program disturb?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail sirkuit kompensasi V_PASS adaptif di controller.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan salah satu mekanisme keandalan non-volatil paling kritis di lapangan. Setelah menguasai bagian ini, pembaca berlanjut ke "Retensi data terhadap suhu (hukum Arrhenius)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap operasi baca pada Flash NAND sama sekali tidak menimbulkan keausan atau risiko gangguan bit.</p>

  </details>

  <details>
  <summary><h3>D. Retensi data terhadap suhu (hukum Arrhenius)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung percepatan kehilangan muatan pada suhu penyimpanan tinggi memakai faktor akselerasi Arrhenius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Retensi data terhadap suhu (hukum Arrhenius) pada Bab 13 (3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada retensi data terhadap suhu (hukum arrhenius)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada retensi data terhadap suhu (hukum arrhenius) (acuan numerik: 1,1 eV, 25 °C, 85 °C, 40 °C, 70 °C)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait retensi data terhadap suhu (hukum arrhenius)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan pelepasan elektron dari floating gate atau charge trap meningkat secara eksponensial terhadap suhu menurut persamaan Arrhenius. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AF = exp[(E_a / k_B) × (1/T_use − 1/T_stress)], dengan k_B = 8,617e-5 eV/K dan suhu dalam Kelvin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk energi aktivasi tipikal E_a = 1,1 eV, bandingkan penyimpanan suhu ruang 25 °C (298,15 K) vs 85 °C (358,15 K): AF = exp[(1,1 / 8,617e-5) × (1/298,15 − 1/358,15)] = exp[12.765 × 0,00056189] = exp(7,17) ≈ 1.300×. Artinya 1 hari di 85 °C setara ~3,5 tahun di 25 °C! Latihan: (1) Hitung faktor AF antara 40 °C dan 70 °C untuk E_a = 1,0 eV. (2) Mengapa penyimpanan dingin tanpa daya jangka panjang lebih berbahaya jika chip sudah mendekati batas endurance?</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum Arrhenius di sini dipakai sebagai model akselerasi fisik tingkat sel, bukan pengujian sertifikasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa datasheet mencantumkan syarat suhu pada angka retensi &gt;10 tahun. Setelah menguasai bagian ini, pembaca berlanjut ke "Deteksi galat dasar (Paritas &amp; Hamming) pada jalur memori".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih suhu dengan satuan Celsius langsung dalam persamaan eksponensial tanpa konversi ke Kelvin.</p>

  </details>

  <details>
  <summary><h3>E. Deteksi galat dasar (Paritas &amp; Hamming) pada jalur memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah bit paritas minimum kode Hamming SEC-DED untuk melindungi kata data dari 1-bit flip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Deteksi galat dasar (Paritas &amp; Hamming) pada jalur memori pada Bab 13 (3D NAND, Charge Trap Flash, dan Efek Degradasi Fisik) (melibatkan ECC, DDR4, DDR5, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada deteksi galat dasar (paritas &amp; hamming) pada jalur memori</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada deteksi galat dasar (paritas &amp; hamming) pada jalur memori (acuan numerik: 1 bit, 8 bit, 72 bit, 7 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait deteksi galat dasar (paritas &amp; hamming) pada jalur memori</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Hamming (Single Error Correct, Double Error Detect) membutuhkan r bit paritas untuk melindungi m bit data sedemikian sehingga 2^r &gt;= m + r + 1, ditambah 1 bit paritas keseluruhan untuk deteksi 2-bit error. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; JEDEC JESD218 (Solid-State Drive Requirements and Endurance Test Method) &amp; JESD22-A117 (Electrically Erasable Programmable ROM Program/Erase Endurance and Data Retention).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat koreksi 1-bit (SEC): 2^r &gt;= m + r + 1; SEC-DED = r + 1 bit paritas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk melindungi kata 64-bit data (m = 64): uji r = 7 → 2^7 = 128 &gt;= 64 + 7 + 1 = 72 (valid). Tambah 1 bit untuk DED menjadi 8 bit ECC (total 72 bit, persis standar DDR4 ECC!). Untuk 32-bit data (m = 32): r = 6 → 64 &gt;= 39, plus 1 bit DED = 7 bit (standar 8 bit di DDR5 sub-kanal). Latihan: (1) Hitung bit paritas SEC-DED untuk kata 16-bit. (2) Mengapa kode Hamming tidak cukup untuk memperbaiki burst error besar pada QLC NAND?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kode BCH atau LDPC tingkat lanjut yang dipakai di SSD controller.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perlindungan galat ECC DDR4/DDR5 (bab 7) dan OOB NAND (bab 12). Setelah menguasai bagian ini, pembaca berlanjut ke Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1 bit paritas biasa (odd/even) mampu mengoreksi posisi bit yang salah (hanya mampu mendeteksi jumlah error ganjil).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hierarki Memori: Prinsip Lokalitas dan Struktur Cache</h2></summary>

<p><strong>Catatan:</strong> Fondasi piramida hierarki memori (register → cache → RAM → storage), prinsip lokalitas temporal/spasial, dan perhitungan Average Memory Access Time (AMAT). Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <details>
  <summary><h3>A. Kesenjangan kecepatan CPU–memori dan piramida hierarki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan trade-off kapasitas, latensi, bandwidth, dan biaya per bit dari register CPU hingga penyimpanan non-volatil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kesenjangan kecepatan CPU–memori dan piramida hierarki pada Bab 14 (Hierarki Memori: Prinsip Lokalitas dan Struktur Cache) (melibatkan SRAM, DRAM, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kesenjangan kecepatan cpu–memori dan piramida hierarki</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kesenjangan kecepatan cpu–memori dan piramida hierarki (acuan numerik: 3 GHz, 60 ns, 1 ns, 95%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kesenjangan kecepatan cpu–memori dan piramida hierarki</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu teknologi memori yang sekaligus tercepat, terbesar, non-volatil, dan termurah. Hierarki menggabungkan memori kecil cepat (SRAM cache) dekat CPU dengan memori besar ekonomis (DRAM RAM) dan penyimpanan permanen (Flash/storage). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan latensi tipikal: Register (&lt;1 ns) → L1 Cache (~1 ns) → L2 (~3–4 ns) → L3 (~10–20 ns) → DRAM (~50–100 ns) → Flash NOR/NAND (µs–ms).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CPU 3 GHz (0,33 ns/siklus) yang mengakses DRAM langsung (60 ns) harus menunggu ~180 siklus per instruksi! Dengan cache L1 berlatensi 1 ns (3 siklus) dan hit rate 95%, hampir seluruh akses selesai cepat tanpa membekukan pipeline. Latihan: (1) Bandingkan rasio latensi antara L1 Cache dan DRAM serta antara DRAM dan NAND Flash. (2) Mengapa SRAM dipakai di cache L1–L3 sementara DRAM dipakai di RAM utama?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada arsitektur perangkat keras; manajemen paging OS dibahas ringkas pada bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung konseptual bagi tiga bab berikutnya (cache, pemetaan, dan integrasi sistem). Setelah menguasai bagian ini, pembaca berlanjut ke "Lokalitas temporal dan lokalitas spasial".</p>

  <h4>Kesalahan umum</h4>
  <p>Berpendapat hierarki memori menjadi tidak perlu jika kapasitas RAM utama diperbesar sangat besar.</p>

  </details>

  <details>
  <summary><h3>B. Lokalitas temporal dan lokalitas spasial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola akses memori program yang membuat cache berkapasitas kecil tetap mencapai hit rate tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Lokalitas temporal dan lokalitas spasial pada Bab 14 (Hierarki Memori: Prinsip Lokalitas dan Struktur Cache)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada lokalitas temporal dan lokalitas spasial</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada lokalitas temporal dan lokalitas spasial (acuan numerik: 93,75%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait lokalitas temporal dan lokalitas spasial</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lokalitas temporal: data/instruksi yang baru diakses cenderung segera diakses lagi (misal variabel loop). Lokalitas spasial: alamat yang berdekatan dengan alamat yang baru diakses cenderung segera diakses berikutnya (misal elemen array). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran blok/cache line memanfaatkan lokalitas spasial; kapasitas cache memanfaatkan lokalitas temporal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perulangan for (i=0; i&lt;1024; i++) sum += arr[i]; variabel sum dan kode loop menunjukkan lokalitas temporal tinggi, sementara pembacaan arr[i] berurutan memanfaatkan lokalitas spasial. Dengan cache line 64 byte dan elemen 4 byte (int), satu miss mengambil 16 elemen sekaligus sehingga 15 akses berikutnya pasti hit (hit rate array = 93,75%!). Latihan: (1) Hitung hit rate ideal untuk elemen struct 16 byte pada cache line 64 byte. (2) Apa akibat menelusuri matriks 2D secara column-major di bahasa C (row-major)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan Markov atau trace simulasi benchmark SPEC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa ukuran cache line biasanya 64 byte pada prosesor modern. Setelah menguasai bagian ini, pembaca berlanjut ke "Average Memory Access Time (AMAT) satu level".</p>

  <h4>Kesalahan umum</h4>
  <p>Menukarkan dimensi iterasi array multidimensi sehingga menghancurkan lokalitas spasial dan memicu cache thrashing.</p>

  </details>

  <details>
  <summary><h3>C. Average Memory Access Time (AMAT) satu level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung AMAT berdasarkan Hit Time, Miss Rate, dan Miss Penalty, serta menganalisis sensitivitas perubahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Average Memory Access Time (AMAT) satu level pada Bab 14 (Hierarki Memori: Prinsip Lokalitas dan Struktur Cache) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada average memory access time (amat) satu level</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada average memory access time (amat) satu level (acuan numerik: 1 ns, 5%, 60 ns, 4 ns, 2%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait average memory access time (amat) satu level</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AMAT adalah waktu akses memori rata-rata yang dirasakan prosesor pada suatu level cache. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AMAT = Hit_Time + (Miss_Rate × Miss_Penalty).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cache L1 memiliki Hit Time = 1 ns, Miss Rate = 5%, dan Miss Penalty (ke DRAM) = 60 ns. Maka AMAT = 1 + (0,05 × 60) = 1 + 3 = 4 ns. Jika optimasi perangkat lunak menekan Miss Rate menjadi 2%, AMAT turun menjadi 1 + (0,02 × 60) = 2,2 ns (percepatan 1,82×!). Latihan: (1) Hitung AMAT jika Hit Time = 1,2 ns, Miss Rate = 4%, Miss Penalty = 80 ns. (2) Mana yang lebih berdampak: memangkas Miss Rate dari 5% ke 3% atau Hit Time dari 1,0 ns ke 0,8 ns?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu level cache; perluasan multi-level ada di subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik kuantitatif utama untuk mengevaluasi efektivitas perubahan ukuran atau asosiasi cache. Setelah menguasai bagian ini, pembaca berlanjut ke "AMAT hierarki cache multi-level (L1, L2, L3)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan Hit Rate dengan Hit Time alih-alih selalu membayar Hit Time untuk setiap akses terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>D. AMAT hierarki cache multi-level (L1, L2, L3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung AMAT secara rekursif untuk arsitektur tiga level cache L1, L2, dan L3 hingga DRAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: AMAT hierarki cache multi-level (L1, L2, L3) pada Bab 14 (Hierarki Memori: Prinsip Lokalitas dan Struktur Cache) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada amat hierarki cache multi-level (l1, l2, l3)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada amat hierarki cache multi-level (l1, l2, l3) (acuan numerik: 1 ns, 5%, 4 ns, 20%, 12 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait amat hierarki cache multi-level (l1, l2, l3)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Local miss rate L2 dihitung hanya dari akses yang gagal di L1; global miss rate L2 = MissRate_L1 × MissRate_L2. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AMAT = HT_L1 + MR_L1 × (HT_L2 + MR_L2 × (HT_L3 + MR_L3 × MP_DRAM)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan L1: HT=1 ns, MR=5%; L2: HT=4 ns, MR_lokal=20%; L3: HT=12 ns, MR_lokal=40%; DRAM MP=60 ns. Hitung dari dalam: penalti L3 = 12 + 0,40×60 = 36 ns; penalti L2 = 4 + 0,20×36 = 11,2 ns; AMAT total = 1 + 0,05×11,2 = 1,56 ns (bandingkan 4,0 ns tanpa L2/L3!). Latihan: (1) Hitung global miss rate sistem menuju DRAM pada contoh di atas. (2) Mengapa L1 dibuat lebih kecil namun sangat cepat dibandingkan L3?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan tumpang tindih akses out-of-order CPU (MLP).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan mengapa penambahan L2 dan L3 memangkas beban DRAM secara drastis. Setelah menguasai bagian ini, pembaca berlanjut ke "Jenis-jenis miss: Compulsory, Capacity, dan Conflict (3C)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan Miss Rate global langsung dengan penalti lokal tanpa menjaga konsistensi rekursi rumus AMAT.</p>

  </details>

  <details>
  <summary><h3>E. Jenis-jenis miss: Compulsory, Capacity, dan Conflict (3C)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis penyebab kegagalan cache dan menentukan tindakan mitigasi perangkat keras maupun algoritma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Jenis-jenis miss: Compulsory, Capacity, dan Conflict (3C) pada Bab 14 (Hierarki Memori: Prinsip Lokalitas dan Struktur Cache)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada jenis-jenis miss: compulsory, capacity, dan conflict (3c)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada jenis-jenis miss: compulsory, capacity, dan conflict (3c) (acuan numerik: 32 KB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait jenis-jenis miss: compulsory, capacity, dan conflict (3c)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compulsory (cold) miss terjadi saat blok pertama kali diakses; Capacity miss karena ukuran cache lebih kecil dari working set program; Conflict miss akibat dua alamat berebut set yang sama pada cache asosiatif terbatas. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total Miss = Compulsory + Capacity + Conflict.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah array berukuran 32 KB dibaca berulang pada cache direct-mapped 32 KB (harusnya muat semua). Namun bila ada dua variabel lain berjarak kelipatan 32 KB yang dipanggil bergantian di dalam loop, keduanya memetakan ke indeks sama dan saling menggusur terus-menerus → Conflict miss melonjak! Solusi: ubah asosiasi menjadi 2-way atau geser padding memori. Latihan: (1) Klasifikasikan miss saat program baru saja mulai berjalan. (2) Mana dari 3C yang dapat dikurangi dengan prefetching perangkat keras?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup coherence miss (kategori ke-4 pada sistem multi-core).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke pembahasan arsitektur direct-mapped dan set-associative di bab 15. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbesar ukuran total cache untuk memperbaiki conflict miss padahal cukup menaikkan associativity.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis</h2></summary>

<p><strong>Catatan:</strong> Detail teknis pemecahan alamat memori menjadi Tag-Index-Offset, perhitungan overhead SRAM tag/valid/dirty, serta kebijakan penggantian dan penulisan. Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <details>
  <summary><h3>A. Direct-mapped cache dan pemecahan alamat (Tag, Index, Offset)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan lebar bit Offset, Index, dan Tag dari alamat 32-bit untuk cache direct-mapped berkapasitas tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Direct-mapped cache dan pemecahan alamat (Tag, Index, Offset) pada Bab 15 (Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada direct-mapped cache dan pemecahan alamat (tag, index, offset)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada direct-mapped cache dan pemecahan alamat (tag, index, offset) (acuan numerik: 32 KiB, 6 bit, 9 bit, 17 bit, 0x00401284)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait direct-mapped cache dan pemecahan alamat (tag, index, offset)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap blok memori utama memetakan ke tepat satu baris cache: Index = (Alamat_blok) mod (Jumlah_baris). Offset memilih byte di dalam blok; Tag membedakan blok berbeda yang berbagi Index. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>b_offset = log2(ukuran_blok); b_index = log2(kapasitas_data / ukuran_blok); b_tag = lebar_alamat − b_index − b_offset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cache direct-mapped 32 KiB, blok 64 B, alamat 32-bit: jumlah baris = 32.768 / 64 = 512. b_offset = log2(64) = 6 bit; b_index = log2(512) = 9 bit; b_tag = 32 − 9 − 6 = 17 bit. Alamat 0x00401284 (0x1284 = 0001 0010 1000 0100 biner) memiliki offset 0x04 (6 bit LSB), index 0x4A (74 desimal, bit 14..6), dan tag 0x00080 (bit 31..15). Latihan: (1) Hitung b_offset, b_index, b_tag untuk cache 64 KiB, blok 32 B, alamat 32-bit. (2) Mengapa bit offset berada di posisi LSB?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau alamat fisik tunggal tanpa virtually indexed physically tagged (VIPT).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan overhead SRAM tag dan perluasan ke set-associative. Setelah menguasai bagian ini, pembaca berlanjut ke "Set-associative dan fully-associative cache".</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar jumlah bit index dengan jumlah baris dalam satuan byte alih-alih jumlah blok.</p>

  </details>

  <details>
  <summary><h3>B. Set-associative dan fully-associative cache</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan lebar bit Tag dan Index ketika asosiasi dinaikkan dari 1-way menjadi N-way set-associative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Set-associative dan fully-associative cache pada Bab 15 (Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada set-associative dan fully-associative cache</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada set-associative dan fully-associative cache (acuan numerik: 32 KiB, 6 bit, 7 bit, 19 bit, 2 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait set-associative dan fully-associative cache</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada N-way set-associative, cache dibagi menjadi S = jumlah_baris / N set. Satu blok dapat menempati salah satu dari N slot (way) dalam set tujuannya; diperlukan N komparator tag paralel. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah set S = Kapasitas_data / (ukuran_blok × N); b_index = log2(S); b_tag = lebar_alamat − b_index − b_offset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cache 32 KiB blok 64 B diubah menjadi 4-way set-associative. Jumlah baris tetap 512, namun jumlah set S = 512 / 4 = 128. Maka b_offset = 6 bit, b_index = log2(128) = 7 bit, b_tag = 32 − 7 − 6 = 19 bit (bertambah 2 bit dibandingkan direct-mapped!). Latihan: (1) Hitung lebar bit Tag/Index untuk 8-way 64 KiB blok 64 B. (2) Apa konsekuensi daya dari penambahan komparator tag paralel?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skewed-associative atau victim cache.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi perangkat keras utama untuk menekan conflict miss. Setelah menguasai bagian ini, pembaca berlanjut ke "Perhitungan ukuran total SRAM metadata (Valid, Dirty, Tag)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan asosiasi menjadi 4-way tidak menambah bit Tag pada masing-masing baris.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan ukuran total SRAM metadata (Valid, Dirty, Tag)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total bit fisik yang sebenarnya dibutuhkan untuk membangun sebuah cache lengkap termasuk metadata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perhitungan ukuran total SRAM metadata (Valid, Dirty, Tag) pada Bab 15 (Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perhitungan ukuran total sram metadata (valid, dirty, tag)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perhitungan ukuran total sram metadata (valid, dirty, tag) (acuan numerik: 1 bit, 32 KiB, 512 bit, 19 bit, 21 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perhitungan ukuran total sram metadata (valid, dirty, tag)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris cache membutuhkan bit data + bit Tag + 1 bit Valid (+ 1 bit Dirty jika memakai write-back). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total_bit = Jumlah_baris × (ukuran_blok_bit + b_tag + 1_valid + b_dirty).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cache 4-way write-back 32 KiB, blok 64 B (512 bit data), alamat 32-bit (512 baris, Tag = 19 bit). Metadata per baris = 19 + 1 + 1 = 21 bit. Total metadata = 512 × 21 = 10.752 bit (1.344 byte). Total SRAM fisik = 32.768 + 1.344 = 34.112 byte (overhead 4,1%). Latihan: (1) Hitung persentase overhead jika ukuran blok diperkecil menjadi 16 B. (2) Mengapa ukuran blok yang terlalu kecil boros SRAM metadata?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan bit pengganti LRU per set.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan biaya silikon nyata cache SRAM di dalam die prosesor. Setelah menguasai bagian ini, pembaca berlanjut ke "Kebijakan tulis: Write-Through vs Write-Back".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut cache 32 KiB hanya membutuhkan tepat 32.768 byte SRAM fisik.</p>

  </details>

  <details>
  <summary><h3>D. Kebijakan tulis: Write-Through vs Write-Back</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan lalu lintas bus memori utama dan risiko kehilangan data antara kebijakan write-through dan write-back.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kebijakan tulis: Write-Through vs Write-Back pada Bab 15 (Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kebijakan tulis: write-through vs write-back</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kebijakan tulis: write-through vs write-back (acuan numerik: 99%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kebijakan tulis: write-through vs write-back</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Write-through memperbarui cache sekaligus memori utama pada setiap tulis (konsisten, namun membebani bus). Write-back hanya memperbarui cache dan menandai bit Dirty = 1; memori utama ditulis saat baris digusur. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lalu lintas tulis write-back jauh lebih rendah bila blok yang sama ditulis k kali berturut-turut (rasio 1/k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Loop memperbarui akumulator array sebanyak 100 kali pada satu cache line 64 B. Write-through mengirim 100 transaksi tulis ke DRAM; write-back cukup mengirim 1 kali tulis saat baris di-evict (penghematan bandwidth bus 99%). Latihan: (1) Kapan write-through dengan write buffer masih disukai? (2) Mengapa write-back wajib dilengkapi bit Dirty?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kebijakan write-allocate vs no-write-allocate secara detail di sistem koherensi multi-core.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penting untuk merancang DMA coherency pada mikrokontroler. Setelah menguasai bagian ini, pembaca berlanjut ke "Kebijakan penggantian blok: LRU, FIFO, dan Random".</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan operasi DMA dari memori utama saat buffer yang dimodifikasi CPU masih tertahan di cache write-back (tanpa flush).</p>

  </details>

  <details>
  <summary><h3>E. Kebijakan penggantian blok: LRU, FIFO, dan Random</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri hit/miss sequence suatu rangkaian alamat pada cache 2-way atau 4-way dengan LRU vs FIFO.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kebijakan penggantian blok: LRU, FIFO, dan Random pada Bab 15 (Organisasi Cache: Pemetaan, Tag, dan Kebijakan Tulis)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kebijakan penggantian blok: lru, fifo, dan random</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kebijakan penggantian blok: lru, fifo, dan random</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kebijakan penggantian blok: lru, fifo, dan random</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LRU (Least Recently Used) menggusur blok yang paling lama tidak diakses; FIFO menggusur yang paling awal masuk; Random memilih acak dengan perangkat keras paling sederhana. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk N-way, LRU eksak memerlukan log2(N!) bit urutan per set (1 bit untuk 2-way, 3 bit untuk 3-way, ~5–8 bit atau Pseudo-LRU untuk 4/8-way).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Akses set yang sama pada cache 2-way (awal kosong): A, B, A, C. Saat C masuk: FIFO menggusur A (karena A paling awal masuk), sedangkan LRU menggusur B (karena A baru saja diakses pada langkah ke-3!). Bila akses ke-5 adalah A, LRU menghasilkan HIT sedangkan FIFO mengalami MISS. Latihan: (1) Telusuri hit/miss urutan A, B, C, A, B, D pada cache 2-way LRU vs FIFO. (2) Mengapa Pseudo-LRU pohon biner dipakai pada cache 8-way?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma prediksi penggantian RRIP/BIP modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perancangan detail cache internal sebelum mengintegrasikannya ke hierarki penuh sistem. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira FIFO selalu menghasilkan hit rate lebih baik daripada LRU karena mudah dibangun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual</h2></summary>

<p><strong>Catatan:</strong> Integrasi lintas lapisan dari register CPU, SRAM cache, DRAM utama, hingga media penyimpanan non-volatil serta pengenalan TLB dan page fault. Rujukan utama: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <details>
  <summary><h3>A. Alur lengkap permintaan data CPU dari L1 hingga Storage</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri jalur resolusi alamat mulai dari L1 cache miss, L2/L3, pengisian dari DRAM, hingga page fault ke media non-volatil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Alur lengkap permintaan data CPU dari L1 hingga Storage pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada alur lengkap permintaan data cpu dari l1 hingga storage</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada alur lengkap permintaan data cpu dari l1 hingga storage (acuan numerik: 1 ns, 5 ns, 17 ns, 77 ns, 100 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait alur lengkap permintaan data cpu dari l1 hingga storage</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap level hierarki berfungsi sebagai cache inklusif/eksklusif bagi level yang lebih lambat di bawahnya. Penalti kegagalan membesar ~10× hingga 100.000× tiap turun lapisan. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total latensi akses = penjumlahan latensi pengecekan seluruh level yang dilewati sebelum data ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan skenario: hit di L1 = 1 ns; miss L1 &amp; hit L2 = 5 ns; miss L2 &amp; hit L3 = 17 ns; miss L3 &amp; hit DRAM = 77 ns; miss DRAM (page fault ke Flash/storage) = ~100 µs hingga 5 ms. Satu page fault bernilai setara ~1.300 hingga 65.000 kali akses DRAM! Latihan: (1) Mengapa menjaga working set tetap muat di RAM menjadi prioritas utama kinerja server? (2) Bedakan inclusive vs exclusive cache.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan I/O sistem operasi atau SSD controller (bidang 08 Ilmu Komputer).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh teknologi memori (SRAM, DRAM, Flash) dalam satu pandangan arsitektural utuh. Setelah menguasai bagian ini, pembaca berlanjut ke "Konsep dasar memori virtual, halaman (page), dan page table".</p>

  <h4>Kesalahan umum</h4>
  <p>Menangani page fault sebagai penalti ringan yang dapat ditutup dengan menaikkan frekuensi clock CPU.</p>

  </details>

  <details>
  <summary><h3>B. Konsep dasar memori virtual, halaman (page), dan page table</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan alamat virtual ke alamat fisik menggunakan ukuran halaman 4 KiB dan menghitung ukuran page table satu tingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Konsep dasar memori virtual, halaman (page), dan page table pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada konsep dasar memori virtual, halaman (page), dan page table</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada konsep dasar memori virtual, halaman (page), dan page table (acuan numerik: 12 bit, 4 KiB, 4 MiB, 64 KiB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait konsep dasar memori virtual, halaman (page), dan page table</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap proses melihat ruang alamat virtual terisolasi. MMU (Memory Management Unit) membagi alamat menjadi Virtual Page Number (VPN) dan Page Offset (12 bit untuk halaman 4 KiB). Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah entri page table = 2^(lebar_alamat_virtual − log2(ukuran_halaman)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem 32-bit dengan halaman 4 KiB (2^12 byte) memiliki 2^(32−12) = 2^20 = 1.048.576 entri. Jika tiap entri berukuran 4 byte, satu page table datar per proses membutuhkan tepat 4 MiB memori DRAM! Latihan: (1) Hitung ukuran page table datar jika ukuran halaman diperbesar menjadi 64 KiB. (2) Mengapa sistem 64-bit wajib memakai page table bertingkat?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau sisi perangkat keras translasi alamat; algoritma penggantian halaman OS berada di bidang 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana DRAM dikelola lintas banyak program tanpa saling menimpa. Setelah menguasai bagian ini, pembaca berlanjut ke "Translation Lookaside Buffer (TLB) dan dampaknya pada AMAT".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh page table 64-bit dialokasikan sekaligus sebagai array datar raksasa di RAM.</p>

  </details>

  <details>
  <summary><h3>C. Translation Lookaside Buffer (TLB) dan dampaknya pada AMAT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung AMAT gabungan ketika menyertakan TLB hit/miss sebelum akses cache fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Translation Lookaside Buffer (TLB) dan dampaknya pada AMAT pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan SRAM, DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada translation lookaside buffer (tlb) dan dampaknya pada amat</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada translation lookaside buffer (tlb) dan dampaknya pada amat (acuan numerik: 0,5 ns, 1%, 60 ns, 1 ns, 3%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait translation lookaside buffer (tlb) dan dampaknya pada amat</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TLB adalah cache SRAM asosiatif kecil khusus untuk menyimpan pasangan translasi VPN → PPN (Physical Page Number) agar MMU tidak perlu membaca page table di DRAM pada setiap instruksi. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AMAT_TLB = t_TLB + MR_TLB × t_DRAM + HT_cache + MR_cache × MP_cache (model sekuensial sederhana).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika t_TLB = 0,5 ns, MR_TLB = 1%, akses DRAM page table = 60 ns, HT_L1 = 1 ns, MR_L1 = 3%, MP_L1 = 60 ns: AMAT = 0,5 + (0,01×60) + 1 + (0,03×60) = 0,5 + 0,6 + 1 + 1,8 = 3,9 ns. Tanpa TLB (MR_TLB = 100%), setiap akses harus membaca DRAM dua kali (~63,5 ns!). Latihan: (1) Hitung penghematan waktu bila MR_TLB ditekan ke 0,2%. (2) Apa fungsi ASID pada TLB?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup multi-level page walk 4/5-level (x86-64/ARMv8).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh penerapan SRAM asosiatif berkecepatan tinggi di luar cache data/instruksi. Setelah menguasai bagian ini, pembaca berlanjut ke "Pengalamatan memori fisik dan ruang penyimpanan (storage)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira TLB menyimpan isi data halaman, padahal hanya menyimpan peta alamat translasi.</p>

  </details>

  <details>
  <summary><h3>D. Pengalamatan memori fisik dan ruang penyimpanan (storage)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat akses byte-addressable (SRAM, DRAM, NOR Flash) dengan block-addressable (NAND Flash/storage).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengalamatan memori fisik dan ruang penyimpanan (storage) pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan SRAM, DRAM, NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengalamatan memori fisik dan ruang penyimpanan (storage)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengalamatan memori fisik dan ruang penyimpanan (storage) (acuan numerik: 4 KiB, 40 MB, 400 MB/s, 100 ms, 25,6 GB/s)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengalamatan memori fisik dan ruang penyimpanan (storage)</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CPU dapat memuat 1 byte langsung lewat instruksi LOAD/STORE dari SRAM/DRAM. Sebaliknya, media penyimpanan massal diakses dalam satuan sektor/blok (512 B atau 4 KiB) lewat buffer DMA di DRAM. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesenjangan throughput acak: akses DRAM ~50–100 ns vs akses blok storage ~50–5.000 µs.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah program memuat berkas tekstur 40 MB dari media non-volatil (throughput baca 400 MB/s) ke DRAM: waktu muat = 40 / 400 = 0,10 detik (100 ms). Setelah berada di DRAM (25,6 GB/s), CPU membaca ulang tekstur tersebut hanya dalam 40 / 25.600 = 1,56 ms (64× lebih cepat). Latihan: (1) Hitung waktu muat berkas 128 MB pada laju 250 MB/s. (2) Mengapa NOR Flash masih dapat dipetakan byte-addressable (XiP)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka NVMe, SATA, atau manajemen berkas OS.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas peran kelistrikan memori utama dan penyimpanan sekunder. Setelah menguasai bagian ini, pembaca berlanjut ke "Pengaruh daya dan biaya per bit lintas lapisan hierarki".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan struktur data pointer acak langsung di media blok non-volatil tanpa lapisan buffering di DRAM.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh daya dan biaya per bit lintas lapisan hierarki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung anggaran daya dan biaya sistem gabungan untuk kapasitas target memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pengaruh daya dan biaya per bit lintas lapisan hierarki pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan SRAM, DRAM, DDR5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pengaruh daya dan biaya per bit lintas lapisan hierarki</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pengaruh daya dan biaya per bit lintas lapisan hierarki (acuan numerik: 16 MiB, 16 GiB, 512 GiB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pengaruh daya dan biaya per bit lintas lapisan hierarki</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi hierarki (dekat CPU), biaya per bit dan daya per bit meningkat tajam; semakin rendah hierarki, kepadatan tinggi membuat biaya/bit jauh lebih rendah. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total biaya = Σ (Kapasitas_i × Biaya_per_unit_i); total daya = Σ P_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model ilustratif PC: 16 MiB cache SRAM die CPU + 16 GiB DRAM DDR5 + 512 GiB storage non-volatil. Walaupun kapasitas storage 32× lebih besar daripada RAM, daya aktif DRAM dan cache mendominasi anggaran listrik saat beban komputasi memori intensif. Latihan: (1) Bandingkan persentase kapasitas tiap level dalam hierarki di atas. (2) Mengapa perancang sistem memilih memperbesar L3 sebelum menambah lebar kanal DRAM?</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan biaya bersifat proporsional ilustratif, bukan daftar harga ritel.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum alasan ekonomi dan fisika di balik seluruh piramida memori. Setelah menguasai bagian ini, pembaca berlanjut ke "Sinkronisasi DMA dan koherensi cache pada sistem tertanam".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran gigabyte RAM dengan gigabyte storage sebagai satu jenis kapasitas yang dapat saling menggantikan.</p>

  </details>

  <details>
  <summary><h3>F. Sinkronisasi DMA dan koherensi cache pada sistem tertanam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan operasi clean (flush) dan invalidate cache agar periferal DMA dan CPU membaca data yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Sinkronisasi DMA dan koherensi cache pada sistem tertanam pada Bab 16 (Hierarki Lengkap: Cache › RAM › Storage dan Memori Virtual) (melibatkan DRAM, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada sinkronisasi dma dan koherensi cache pada sistem tertanam</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada sinkronisasi dma dan koherensi cache pada sistem tertanam (acuan numerik: 1 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait sinkronisasi dma dan koherensi cache pada sistem tertanam</li>
    <li>Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DMA menulis langsung ke DRAM/SRAM melewati cache CPU. Jika CPU masih menyimpan salinan lama di cache, terjadi stale data. Clean/flush memaksa data cache ditulis ke RAM; invalidate membuang baris cache agar dibaca ulang dari RAM. Sumber: Harris &amp; Harris (2007), Digital Design and Computer Architecture; Mano &amp; Ciletti (2018), Digital Design, ed. 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: clean sebelum DMA TX (CPU→periferal); invalidate sebelum membaca hasil DMA RX (periferal→CPU).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ADC mengisi buffer 256 byte di SRAM lewat DMA setiap 1 ms. Jika D-Cache diaktifkan dan firmware lupa memanggil DCache_Invalidate pada alamat buffer (sejajar 32-byte cache line), CPU terus membaca data sampel lama yang tersimpan di cache! Latihan: (1) Mengapa alamat buffer DMA harus disejajarkan (aligned) dengan ukuran cache line? (2) Apa akibat jika hanya melakukan invalidate pada sebagian cache line yang berbagi variabel lain?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup protokol koherensi snooping MESI/MOESI antar-core CPU.</p>

  <h4>Keterkaitan</h4>
  <p>Jebakan nyata yang paling sering ditemui insinyur kelistrikan dan firmware. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan cache secara global karena malas mengelola alignment dan invalidate buffer DMA.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Antarmuka Memori pada Mikrokontroler dan FPGA</h2></summary>

<p><strong>Catatan:</strong> Implementasi praktis penghubungan SRAM paralel, EEPROM I2C, dan Quad SPI NOR Flash ke pin mikrokontroler serta blok memori internal FPGA. Rujukan utama: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <details>
  <summary><h3>A. External Memory Controller (EMC/FSMC) pada mikrokontroler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konfigurasi jumlah wait-state berdasarkan frekuensi HCLK CPU dan t_AA memori eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: External Memory Controller (EMC/FSMC) pada mikrokontroler pada Bab 17 (Antarmuka Memori pada Mikrokontroler dan FPGA) (melibatkan SRAM, NOR, AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada external memory controller (emc/fsmc) pada mikrokontroler</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada external memory controller (emc/fsmc) pada mikrokontroler (acuan numerik: 168 MHz, 5,95 ns, 55 ns, 5 ns, 60 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait external memory controller (emc/fsmc) pada mikrokontroler</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FSMC memungkinkan mikrokontroler memetakan SRAM atau NOR Flash paralel ke ruang alamat fisik CPU dengan menambahkan siklus tunggu (wait-state) agar sesuai waktu akses IC. Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N_wait = ceil(t_AA_target × f_HCLK) − 1 (dengan margin propagasi jalur PCB).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mikrokontroler 168 MHz (T_HCLK = 5,95 ns) mengakses AS6C62256-55 (t_AA = 55 ns) dengan delay jalur total 5 ns (total butuh 60 ns). Jumlah siklus = ceil(60 / 5,95) = 11 siklus → perlu 10 wait-state (durasi baca = 65,45 ns, margin +5,45 ns). Latihan: (1) Hitung wait-state jika f_HCLK = 100 MHz. (2) Apa yang terjadi jika wait-state disetel terlalu rendah (misal 4)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian fase register khusus seri STM32H7 atau ESP32-S3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani datasheet AS6C62256 (bab 3–4) ke konfigurasi register perangkat keras nyata. Setelah menguasai bagian ini, pembaca berlanjut ke "Desain antarmuka Quad SPI untuk W25Q128JV di PCB".</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai wait-state default 0 siklus saat menghubungkan SRAM 55 ns ke CPU 168 MHz.</p>

  </details>

  <details>
  <summary><h3>B. Desain antarmuka Quad SPI untuk W25Q128JV di PCB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kendala panjang jalur (length matching), resistansi seri, dan pin /WP /HOLD pada konfigurasi QSPI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Desain antarmuka Quad SPI untuk W25Q128JV di PCB pada Bab 17 (Antarmuka Memori pada Mikrokontroler dan FPGA) (melibatkan SPI, W25Q128JV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada desain antarmuka quad spi untuk w25q128jv di pcb</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada desain antarmuka quad spi untuk w25q128jv di pcb (acuan numerik: 133 MHz, 104 MHz, 9,6 ns, 32,5 ps, 0,4%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait desain antarmuka quad spi untuk w25q128jv di pcb</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Quad SPI hingga 133 MHz, perbedaan panjang jalur CLK dan IO0–IO3 memicu skew pewaktuan. Pin /WP dan /HOLD berubah fungsi menjadi IO2 dan IO3 saat bit Quad Enable (QE) diaktifkan. Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skew [ps] ≈ (ΔL [mm]) × 6,5 ps/mm (pada FR-4 tipikal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika selisih panjang jalur terpanjang dan terpendek pada bus QSPI 104 MHz (T = 9,6 ns) dijaga ΔL ≤ 5 mm, skew hanya ~32,5 ps (&lt;0,4% periode clock) sehingga aman. Resistor seri 22–33 Ω dekat sumber mengurangi pantulan sinyal (ringing). Latihan: (1) Hitung skew untuk ΔL = 50 mm. (2) Mengapa pin QE pada register status W25Q128JV harus di-set sebelum perintah 0xEB?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan impedansi diferensial karena QSPI bersifat single-ended.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan layout praktis dari datasheet W25Q128JV. Setelah menguasai bagian ini, pembaca berlanjut ke "Integrasi I2C EEPROM 24LC256 dan kalkulasi resistor pull-up".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin /HOLD atau /WP langsung ke GND/VCC permanen lalu mencoba mengaktifkan mode Quad SPI.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi I2C EEPROM 24LC256 dan kalkulasi resistor pull-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rentang nilai resistor pull-up R_p bus I2C berdasarkan batas arus sink I_OL dan kapasitansi bus C_b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Integrasi I2C EEPROM 24LC256 dan kalkulasi resistor pull-up pada Bab 17 (Antarmuka Memori pada Mikrokontroler dan FPGA) (melibatkan I2C, EEPROM, 24LC256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada integrasi i2c eeprom 24lc256 dan kalkulasi resistor pull-up</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada integrasi i2c eeprom 24lc256 dan kalkulasi resistor pull-up (acuan numerik: 3 mA, 300 ns, 400 kHz, 100 pF, 2,2 kΩ)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait integrasi i2c eeprom 24lc256 dan kalkulasi resistor pull-up</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur SDA dan SCL bersifat open-drain. Nilai R_p minimum dibatasi oleh arus sink driver (3 mA untuk V_OL ≤ 0,4 V); nilai maksimum dibatasi oleh batas waktu naik t_r (300 ns pada Fast Mode 400 kHz). Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_min = (VCC − V_OL_max) / I_OL; R_max = t_r_max / (0,8473 × C_b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bus 3,3 V dengan 24LC256 (C_b total = 100 pF) pada Fast Mode 400 kHz (t_r_max = 300 ns): R_min = (3,3 − 0,4) / 0,003 = 967 Ω; R_max = 300e-9 / (0,8473 × 100e-12) = 3.541 Ω. Nilai standar optimal: 2,2 kΩ atau 3,3 kΩ. Latihan: (1) Hitung R_max jika kapasitansi bus naik menjadi 200 pF. (2) Mengapa resistor 10 kΩ membuat komunikasi 400 kHz gagal?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan mode Fast-Mode Plus (1 MHz).</p>

  <h4>Keterkaitan</h4>
  <p>Solusi langsung atas kendala fisik paling umum saat menggunakan EEPROM serial. Setelah menguasai bagian ini, pembaca berlanjut ke "Block RAM (BRAM) vs Distributed LUT RAM pada FPGA".</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor pull-up terlalu besar (10–47 kΩ) pada bus I2C panjang berkecepatan 400 kHz.</p>

  </details>

  <details>
  <summary><h3>D. Block RAM (BRAM) vs Distributed LUT RAM pada FPGA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara blok SRAM dedikasi (BRAM) dan memori berbasis LUT untuk buffer serta tabel kecil di FPGA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Block RAM (BRAM) vs Distributed LUT RAM pada FPGA pada Bab 17 (Antarmuka Memori pada Mikrokontroler dan FPGA) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada block ram (bram) vs distributed lut ram pada fpga</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada block ram (bram) vs distributed lut ram pada fpga (acuan numerik: 18 Kb, 36 Kb, 1 Kb, 8 bit, 128 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait block ram (bram) vs distributed lut ram pada fpga</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPGA modern menyediakan BRAM (blok SRAM sinkron tetap, misal 18 Kb atau 36 Kb) serta Distributed RAM (dibentuk dari LUT logika untuk memori kecil &lt;1 Kb tanpa membuang satu blok BRAM utuh). Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi BRAM = ukuran_data_bit / kapasitas_satu_blok_BRAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancangan memerlukan 4 buah FIFO kecil masing-masing 16 × 8 bit (128 bit). Jika memakai BRAM 18 Kb, 4 blok terbuang dengan efisiensi hanya 0,7%. Jika memakai Distributed LUT RAM, hanya terpakai sedikit slice logika dan seluruh BRAM tetap utuh untuk frame buffer. Latihan: (1) Kapan BRAM wajib dipilih daripada Distributed RAM? (2) Hitung jumlah blok BRAM 36 Kb untuk buffer 128 KiB.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sintesis HDL Verilog/VHDL secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penerapan SRAM sinkron (bab 4) ke ranah logika terprogram. Setelah menguasai bagian ini, pembaca berlanjut ke "Antarmuka PSRAM (Pseudo-SRAM) untuk ekspansi murah RAM tertanam".</p>

  <h4>Kesalahan umum</h4>
  <p>Menginferensikan RAM asinkron besar di FPGA sehingga alat sintesis gagal memetakannya ke Block RAM.</p>

  </details>

  <details>
  <summary><h3>E. Antarmuka PSRAM (Pseudo-SRAM) untuk ekspansi murah RAM tertanam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana PSRAM memadukan sel DRAM 1T1C dengan sirkuit refresh internal tersembunyi di balik antarmuka SRAM/QSPI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Antarmuka PSRAM (Pseudo-SRAM) untuk ekspansi murah RAM tertanam pada Bab 17 (Antarmuka Memori pada Mikrokontroler dan FPGA) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada antarmuka psram (pseudo-sram) untuk ekspansi murah ram tertanam</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada antarmuka psram (pseudo-sram) untuk ekspansi murah ram tertanam (acuan numerik: 8 MB, 2 MB, 6 pin)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait antarmuka psram (pseudo-sram) untuk ekspansi murah ram tertanam</li>
    <li>Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PSRAM menyediakan kapasitas megabyte (misal 4–8 MB) pada paket kecil 8-pin QSPI berharga rendah dengan menjalankan refresh secara otomatis di balik layar. Sumber: Alliance Memory AS6C62256 Rev. 1.2; Microchip 24LC256; Winbond W25Q128JV Rev. F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trade-off: lebih padat dan murah per MB dibanding SRAM, tetapi latensi akses acak sedikit lebih tinggi dan arus standby lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem kamera mikrokontroler Wi-Fi membutuhkan frame buffer 2 MB tanpa pin FSMC paralel 40-jalur. Chip PSRAM QSPI 8 MB menyelesaikan kebutuhan ruang RAM dengan hanya 6 pin IO. Latihan: (1) Bandingkan kelebihan PSRAM QSPI vs SRAM paralel untuk buffer kamera IoT. (2) Mengapa akses burst panjang lebih cocok pada PSRAM dibanding akses acak 1-byte?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka HyperRAM secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan titik temu hibrida antara teknologi SRAM dan DRAM di dunia tertanam. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh akses acak PSRAM bebas jeda refresh internal (refresh dapat memicu variansi latensi minor).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integritas Sinyal, Layout PCB, dan Catu Daya Memori</h2></summary>

<p><strong>Catatan:</strong> Teknik perancangan PCB yang menjaga keutuhan sinyal baca-tulis, terminasi pantulan, pencegahan crosstalk, dan kestabilan suplai tegangan VDD/VPP. Rujukan utama: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <details>
  <summary><h3>A. Kapan jalur PCB harus diperlakukan sebagai saluran transmisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang kritis jalur PCB dari waktu naik sinyal (t_r) untuk menentukan perlunya kontrol impedansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Kapan jalur PCB harus diperlakukan sebagai saluran transmisi pada Bab 18 (Integritas Sinyal, Layout PCB, dan Catu Daya Memori)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada kapan jalur pcb harus diperlakukan sebagai saluran transmisi</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada kapan jalur pcb harus diperlakukan sebagai saluran transmisi (acuan numerik: 1,5 ns, 0,2 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait kapan jalur pcb harus diperlakukan sebagai saluran transmisi</li>
    <li>Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur PCB menjadi saluran transmisi bila waktu tunda propagasinya sebanding dengan waktu naik tepi sinyal (aturan praktis t_prop &gt;= t_r / 6). Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L_kritis [mm] ≈ (t_r [ns] / 6) × v_prop; dengan v_prop FR-4 ≈ 150 mm/ns (≈ 6,7 ps/mm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal bus dengan waktu naik t_r = 1,5 ns pada FR-4 memiliki L_kritis = (1,5 / 6) × 150 = 37,5 mm. Setiap jalur di atas 3,75 cm wajib memperhatikan impedansi karakteristik (misal 50 Ω) dan terminasi agar tidak memicu ringing. Latihan: (1) Hitung L_kritis untuk sinyal DDR berkecepatan tinggi dengan t_r = 0,2 ns. (2) Mengapa waktu naik (t_r) lebih menentukan daripada frekuensi dasar clock?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan telegraf secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kebutuhan kontrol impedansi pada QSPI dan DDR4/DDR5. Setelah menguasai bagian ini, pembaca berlanjut ke "Pantulan sinyal (refleksi) dan skema terminasi seri/paralel".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bus 20 MHz dengan driver CMOS modern ultra-cepat (t_r &lt; 1 ns) selalu bebas dari masalah refleksi.</p>

  </details>

  <details>
  <summary><h3>B. Pantulan sinyal (refleksi) dan skema terminasi seri/paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien refleksi Γ dan menentukan nilai resistor terminasi seri (source termination) yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pantulan sinyal (refleksi) dan skema terminasi seri/paralel pada Bab 18 (Integritas Sinyal, Layout PCB, dan Catu Daya Memori) (melibatkan SPI, W25Q128JV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pantulan sinyal (refleksi) dan skema terminasi seri/paralel</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pantulan sinyal (refleksi) dan skema terminasi seri/paralel</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pantulan sinyal (refleksi) dan skema terminasi seri/paralel</li>
    <li>Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantulan terjadi akibat ketidaksesuaian impedansi sumber (Z_S), jalur (Z_0), dan beban (Z_L). Terminasi seri menambah R_S sehingga Z_out + R_S = Z_0. Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Γ = (Z_L − Z_0) / (Z_L + Z_0); syarat terminasi seri: R_S = Z_0 − Z_out_driver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Driver SPI berimpedansi keluaran Z_out = 18 Ω dihubungkan ke jalur microstrip Z_0 = 50 Ω menuju input W25Q128JV (Z_L ≈ ∞, Γ_L = +1). Dengan memasang resistor seri R_S = 50 − 18 = 32 Ω (dipilih 33 Ω) tepat di dekat pin driver, pantulan dari ujung beban langsung diserap habis tanpa ringing berulang. Latihan: (1) Hitung Γ pada beban 100 Ω jika Z_0 = 50 Ω. (2) Di mana posisi fisik ideal resistor terminasi seri?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci terminasi On-Die Termination (ODT) dinamis pada DDR4/DDR5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis nilai resistor 22–33 Ω pada subbab QSPI. Setelah menguasai bagian ini, pembaca berlanjut ke "Crosstalk (NEXT &amp; FEXT) dan aturan spasi jalur 3W".</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor terminasi seri di ujung penerima (dekat Flash) alih-alih di ujung pengirim (dekat MCU).</p>

  </details>

  <details>
  <summary><h3>C. Crosstalk (NEXT &amp; FEXT) dan aturan spasi jalur 3W</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi kopling elektromagnetik antar jalur alamat/data yang sejajar di PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Crosstalk (NEXT &amp; FEXT) dan aturan spasi jalur 3W pada Bab 18 (Integritas Sinyal, Layout PCB, dan Catu Daya Memori)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada crosstalk (next &amp; fext) dan aturan spasi jalur 3w</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada crosstalk (next &amp; fext) dan aturan spasi jalur 3w</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait crosstalk (next &amp; fext) dan aturan spasi jalur 3w</li>
    <li>Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik dan magnetik dari jalur agresor menginduksi derau ke jalur korban sejajar: Near-End Crosstalk (NEXT) dan Far-End Crosstalk (FEXT). Aturan 3W mensyaratkan jarak pusat-ke-pusat jalur ≥ 3× lebar jalur. Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan tepi-ke-tepi minimal 2W mengurangi kopling kapasitif dan induktif secara signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada PCB 4-lapis dengan lebar jalur Z_0 = 50 Ω sebesar W = 0,20 mm, jarak tepi-ke-tepi antar jalur data D0–D7 minimal 0,40 mm (pusat-ke-pusat 0,60 mm) dengan bidang ground (GND plane) utuh tepat di bawahnya. Latihan: (1) Hitung jarak pusat-ke-pusat aturan 3W jika W = 0,15 mm. (2) Mengapa memutus ground plane di bawah bus memori melipatgandakan crosstalk?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan simulasi medan 2D/3D (HyperLynx/HFSS).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pedoman layout praktis memori berkecepatan tinggi. Setelah menguasai bagian ini, pembaca berlanjut ke "Jaringan distribusi daya (PDN), decoupling, dan ground bounce".</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik jalur clock QSPI berdampingan rapat sepanjang 10 cm tepat di sebelah jalur data tanpa bidang referensi utuh.</p>

  </details>

  <details>
  <summary><h3>D. Jaringan distribusi daya (PDN), decoupling, dan ground bounce</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tegangan ground bounce akibat induktansi parasitik pin saat banyak bit data berubah serentak (SSO).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Jaringan distribusi daya (PDN), decoupling, dan ground bounce pada Bab 18 (Integritas Sinyal, Layout PCB, dan Catu Daya Memori)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada jaringan distribusi daya (pdn), decoupling, dan ground bounce</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada jaringan distribusi daya (pdn), decoupling, dan ground bounce (acuan numerik: 2 ns, 192 mV, 480 mV, 16 bit)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait jaringan distribusi daya (pdn), decoupling, dan ground bounce</li>
    <li>Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simultaneously Switching Outputs (SSO) menarik pulsa arus cepat di melalui induktansi parasitik L sehingga memicu lonjakan tegangan transien V_bounce = L × (dI/dt). Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>V_bounce = N_bit × L_eff × (ΔI_per_bit / t_r).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bus data 8-bit beralih serentak dengan arus 12 mA/bit dalam t_r = 2 ns melalui induktansi jalur/pin L = 4 nH. Lonjakan ground bounce = 8 × 4e-9 × (0,012 / 2e-9) = 0,192 V = 192 mV! Bila L meningkat menjadi 10 nH (tanpa ground plane), lonjakan mencapai 480 mV dan dapat memicu false switching. Latihan: (1) Hitung V_bounce jika 16 bit beralih bersamaan. (2) Mengapa via paralel ke bidang ground mengurangi L_eff?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis impedansi target PDN berbasis spektrum frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan mengapa decoupling lokal dan ground plane utuh wajib pada IC memori. Setelah menguasai bagian ini, pembaca berlanjut ke "Urutan suplai daya (power sequencing) dan proteksi brown-out".</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin GND chip memori memakai jalur tipis berputar jauh alih-alih langsung ke bidang ground.</p>

  </details>

  <details>
  <summary><h3>E. Urutan suplai daya (power sequencing) dan proteksi brown-out</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pemantauan tegangan brown-out (BOD) agar siklus tulis EEPROM/Flash tidak korup saat daya padam mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Urutan suplai daya (power sequencing) dan proteksi brown-out pada Bab 18 (Integritas Sinyal, Layout PCB, dan Catu Daya Memori) (melibatkan AT28C256, W25Q128JV, EEPROM, 24LC256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada urutan suplai daya (power sequencing) dan proteksi brown-out</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada urutan suplai daya (power sequencing) dan proteksi brown-out (acuan numerik: 5 ms, 3 mA, 9,375 µF, 47 µF, 40 mA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait urutan suplai daya (power sequencing) dan proteksi brown-out</li>
    <li>Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika VCC jatuh di bawah batas minimum (misal &lt;4,5 V pada AT28C256 atau &lt;2,7 V pada W25Q128JV) di tengah siklus tulis/hapus, data dapat rusak permanen. Sinyal /RESET atau pin /WP harus segera ditarik aktif. Sumber: JEDEC JESD79-4 (2012); JEDEC JESD79-5 (2020); Infineon/Cypress CY62256N Doc. No. 001-06511 Rev. *J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi kapasitor penahan: E = 0,5 × C_hold × (V_start² − V_min²) &gt;= P_chip × t_write_max.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>EEPROM 24LC256 menulis halaman (t_WC = 5 ms) menarik 3 mA @ 5 V (15 mW). Bila suplai jatuh dari 5,0 V ke batas aman 3,0 V, energi yang dibutuhkan = 0,015 × 0,005 = 75 µJ. Kapasitor penahan minimum: C_hold = (2 × 75e-6) / (25 − 9) = 9,375 µF (dipilih 47 µF untuk margin penuh bersama MCU). Latihan: (1) Hitung C_hold untuk AT28C256 (40 mA, 10 ms, 5,0 V ke 4,5 V). (2) Mengapa supervisor tegangan eksternal lebih aman daripada delay perangkat lunak?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit superkapasitor holdup untuk enterprise cache.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik penting menjaga integritas data non-volatil di lapangan industri. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan mikrokontroler memulai tulis halaman EEPROM ketika tegangan baterai sudah menyentuh ambang cut-off.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pengujian, Diagnostik, dan Pola Kegagalan Memori</h2></summary>

<p><strong>Catatan:</strong> Metodologi pengujian otomatis RAM (March test, checkerboard), verifikasi checksum CRC memori non-volatil, serta pemecahan masalah lapangan. Rujukan utama: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <details>
  <summary><h3>A. Model kesalahan memori: Stuck-At, Transition, dan Coupling Fault</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan gejala kegagalan bit macet (SAF), kegagalan transisi (TF), dan gangguan antar sel tetangga (CF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Model kesalahan memori: Stuck-At, Transition, dan Coupling Fault pada Bab 19 (Pengujian, Diagnostik, dan Pola Kegagalan Memori) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada model kesalahan memori: stuck-at, transition, dan coupling fault</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada model kesalahan memori: stuck-at, transition, dan coupling fault (acuan numerik: 0x00, 32 KB, 0x55)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait model kesalahan memori: stuck-at, transition, dan coupling fault</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SAF terjadi bila bit selalu terbaca 0 atau 1. TF jika sel gagal berubah 0→1 atau 1→0. CF bila penulisan ke satu sel membalik status sel tetangga. Address Decoder Fault (AF) memetakan dua alamat ke sel fisik sama. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas pengujian menyeluruh semua pasangan sel O(N²) tidak praktis, sehingga dipakai pola linier O(N).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji sederhana menulis 0x00 ke seluruh 32 KB SRAM tidak dapat mendeteksi AF (dua alamat berbagi satu sel fisik) maupun CF. Uji berurutan yang menulis pola unik berbasis alamat (misal alamat XOR 0x55) langsung membongkar kabel alamat terputus atau terhubung singkat. Latihan: (1) Buat contoh pola uji untuk mendeteksi dua jalur alamat A3 dan A4 yang terhubung singkat. (2) Fault mana yang paling mudah terlewat oleh uji tulis-baca tunggal?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian wafer pabrik berbasis BIST (Built-In Self-Test) redundansi baris cadangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan algoritma uji pada subbab berikutnya. Setelah menguasai bagian ini, pembaca berlanjut ke "Algoritma March C− untuk pengujian cepat SRAM/DRAM".</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji chip RAM hanya dengan menulis 0xAA dan 0x55 ke satu alamat tunggal lalu menyimpulkan seluruh chip sehat.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma March C− untuk pengujian cepat SRAM/DRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri langkah demi langkah algoritma March C− serta menghitung waktu pengujian chip memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Algoritma March C− untuk pengujian cepat SRAM/DRAM pada Bab 19 (Pengujian, Diagnostik, dan Pola Kegagalan Memori) (melibatkan SRAM, DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada algoritma march c− untuk pengujian cepat sram/dram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada algoritma march c− untuk pengujian cepat sram/dram (acuan numerik: 1 µs, 1 MiB, 100 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait algoritma march c− untuk pengujian cepat sram/dram</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>March C− menjalankan enam elemen sapuan naik (↑) dan turun (↓) dari alamat 0 hingga N−1 dengan kompleksitas waktu linier O(10N) yang mampu mendeteksi SAF, TF, AF, dan CF. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan elemen: {⇕(w0); ↑(r0,w1); ↑(r1,w0); ↓(r0,w1); ↓(r1,w0); ⇕(r0)}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji SRAM 32K × 8 (N = 32.768 byte) dengan total 10 operasi baca/tulis per alamat (327.680 operasi) pada kecepatan siklus bus 1 µs: waktu uji total = 327.680 × 1 µs = 0,328 detik. Cukup cepat untuk Power-On Self-Test (POST)! Latihan: (1) Hitung waktu uji March C− untuk SRAM 1 MiB jika siklus bus 100 ns. (2) Mengapa March C− harus melakukan sapuan naik maupun turun?</p>

  <h4>Batas Cakupan</h4>
  <p>Model menyederhanakan pengujian pada lebar kata 1-bit atau data background standar.</p>

  <h4>Keterkaitan</h4>
  <p>Standar praktis POST pada firmware otomotif, medis, dan industri. Setelah menguasai bagian ini, pembaca berlanjut ke "Verifikasi integritas Flash/ROM dengan checksum dan CRC-32".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti urutan sapuan turun menjadi naik semua sehingga beberapa address fault tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi integritas Flash/ROM dengan checksum dan CRC-32</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kemampuan deteksi error penjumlahan checksum sederhana dengan polinomial CRC-32 pada firmware.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Verifikasi integritas Flash/ROM dengan checksum dan CRC-32 pada Bab 19 (Pengujian, Diagnostik, dan Pola Kegagalan Memori) (melibatkan W25Q128JV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada verifikasi integritas flash/rom dengan checksum dan crc-32</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada verifikasi integritas flash/rom dengan checksum dan crc-32 (acuan numerik: 32 bit, 99,9999999%, 1 MiB, 256 KB)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait verifikasi integritas flash/rom dengan checksum dan crc-32</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checksum penjumlahan rentan tidak mendeteksi error yang saling meniadakan (+1 dan −1). CRC-32 menggunakan pembagian polinomial biner modulo-2 untuk mendeteksi burst error hingga 32 bit dengan keandalan &gt;99,9999999%. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Probabilitas tabrakan acak CRC-32 = 1 / 2^32 ≈ 2,33 × 10^-10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Firmware 1 MiB pada W25Q128JV disimpan bersama nilai CRC-32 sepanjang 4 byte di akhir sektor. Saat boot, bootloader menghitung ulang CRC-32; bahkan perubahan satu bit tunggal (misal akibat read disturb) langsung terdeteksi dan memicu fallback ke image cadangan. Latihan: (1) Bandingkan overhead ruang CRC-32 pada image 256 KB. (2) Mengapa CRC tidak dapat menggantikan tanda tangan kriptografi (SHA-256/ECDSA) untuk keamanan anti-modifikasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan implementasi tabel lookup CRC-32 langkah per bit.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik standar validasi memori non-volatil sebelum eksekusi kode. Setelah menguasai bagian ini, pembaca berlanjut ke "Pola kegagalan umum di lapangan dan isolasi perangkat keras".</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai checksum jumlah byte 8-bit sederhana untuk melindungi firmware keselamatan kritis.</p>

  </details>

  <details>
  <summary><h3>D. Pola kegagalan umum di lapangan dan isolasi perangkat keras</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis gejala kerusakan memori dari sinyal osiloskop dan pembacaan logic analyzer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Pola kegagalan umum di lapangan dan isolasi perangkat keras pada Bab 19 (Pengujian, Diagnostik, dan Pola Kegagalan Memori) (melibatkan SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada pola kegagalan umum di lapangan dan isolasi perangkat keras</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada pola kegagalan umum di lapangan dan isolasi perangkat keras (acuan numerik: 0xFF, 0x00, 0x0000, 0x0400, 0x0080)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait pola kegagalan umum di lapangan dan isolasi perangkat keras</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gejala klasik: data terbaca 0xFF terus (jalur MISO putus / /CS tidak aktif), data terbaca 0x00 (bus short ke GND), byte acak berulang tiap kelipatan 2^k (jalur alamat putus/aliasing). Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek berurutan: tegangan VCC → clock/timing → sinyal kontrol (/CS,/OE,/WE) → jalur alamat → jalur data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada papan SRAM 32K × 8, penulisan ke alamat 0x0000 selalu ikut mengubah isi alamat 0x0400 (selisih 1.024 = 2^10). Pola ini langsung mengisolasi kerusakan pada jalur alamat A10 (putus atau cold solder joint). Latihan: (1) Jika penulisan ke 0x0000 mengubah 0x0080, jalur alamat mana yang bermasalah? (2) Apa indikasi jika pembacaan pertama benar tetapi pembacaan berurutan rusak?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik hardware tingkat papan PCB, bukan dekapulasi silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Membekali insinyur kemampuan troubleshooting nyata. Setelah menguasai bagian ini, pembaca berlanjut ke "Strategi pemulihan memori non-volatil: Dual-Bank &amp; Journaling".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC memori baru sebelum memeriksa tegangan decoupling, /CS, dan solder pin alamat.</p>

  </details>

  <details>
  <summary><h3>E. Strategi pemulihan memori non-volatil: Dual-Bank &amp; Journaling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tata letak dua bank firmware (A/B) dan commit flag agar pembaruan gagal tidak menyebabkan brick.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Strategi pemulihan memori non-volatil: Dual-Bank &amp; Journaling pada Bab 19 (Pengujian, Diagnostik, dan Pola Kegagalan Memori) (melibatkan W25Q128JV)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada strategi pemulihan memori non-volatil: dual-bank &amp; journaling</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada strategi pemulihan memori non-volatil: dual-bank &amp; journaling (acuan numerik: 16 MiB, 64 KiB, 4 MiB, 7,9 MiB, 73%)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait strategi pemulihan memori non-volatil: dual-bank &amp; journaling</li>
    <li>Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual-bank menyimpan image aktif di Bank A dan mengunduh pembaruan di Bank B. Hanya setelah verifikasi CRC-32 Bank B sukses, flag boot diubah secara atomik. Sumber: Mano &amp; Ciletti (2018), Digital Design, ed. 6; Microchip AT28C256 DS20006386.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penggunaan Flash total = 2 × ukuran_firmware + area metadata bootloader.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>W25Q128JV (16 MiB) dibagi: Bootloader 64 KiB, Bank A 4 MiB, Bank B 4 MiB, Log/Config 7,9 MiB. Jika listrik padam saat mengunduh ke Bank B di 73%, bootloader mendeteksi CRC Bank B tidak sah dan tetap menjalankan Bank A tanpa downtime. Latihan: (1) Hitung pembagian peta memori untuk Flash 8 MiB dengan firmware 2 MiB. (2) Bagaimana sifat tulis 1→0 pada Flash dimanfaatkan untuk penanda status transaksi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembaruan firmware delta compression.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat fisik Flash NOR dengan ketahanan operasional produk. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa langsung area kode aktif saat mengunduh pembaruan tanpa cadangan rollback.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Teknologi Memori Generasi Baru (Sekilas Pembanding)</h2></summary>

<p><strong>Catatan:</strong> Gambaran singkat memori non-volatil berkecepatan tinggi generasi baru (FRAM, MRAM, ReRAM) sebagai pembanding posisi SRAM, DRAM, EEPROM, dan Flash. Rujukan utama: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <details>
  <summary><h3>A. Ferroelectric RAM (FRAM): kepadatan tinggi, tulis instan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan tulis dan daya tahan siklus FRAM terhadap EEPROM serial dan Flash NOR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ferroelectric RAM (FRAM): kepadatan tinggi, tulis instan pada Bab 20 (Teknologi Memori Generasi Baru (Sekilas Pembanding)) (melibatkan FRAM, EEPROM, 24LC256, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ferroelectric ram (fram): kepadatan tinggi, tulis instan</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ferroelectric ram (fram): kepadatan tinggi, tulis instan (acuan numerik: 10 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ferroelectric ram (fram): kepadatan tinggi, tulis instan</li>
    <li>Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FRAM menyimpan bit sebagai polarisasi kristal feroelektrik (PZT), bukan muatan elektron terjebak. Tidak memerlukan charge pump tegangan tinggi atau jeda siklus tulis 5–10 ms. Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Endurance tipikal FRAM mencapai 10^12 hingga 10^14 siklus dengan waktu tulis secepat baca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Datalogger medis mencatat sampel tekanan setiap 10 ms (8.640.000 tulis/hari). Pada EEPROM 24LC256 (1.000.000 siklus), satu slot mati dalam 2,8 jam! Pada FRAM (10^14 siklus), slot yang sama bertahan puluhan ribu tahun tanpa wear-leveling. Latihan: (1) Mengapa FRAM tetap kalah dalam harga per bit dibanding Flash NAND? (2) Sebutkan dua aplikasi yang paling cocok memakai FRAM.</p>

  <h4>Batas Cakupan</h4>
  <p>Sekilas pembanding konseptual; fisika polarisasi kristal domain tidak diturunkan secara kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan alternatif nyata bila batasan endurance EEPROM/Flash tidak dapat diatasi secara perangkat lunak. Setelah menguasai bagian ini, pembaca berlanjut ke "Magnetoresistive RAM (MRAM) dan STT-MRAM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira FRAM bersifat volatil karena mampu menulis secepat SRAM.</p>

  </details>

  <details>
  <summary><h3>B. Magnetoresistive RAM (MRAM) dan STT-MRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penyimpanan bit berbasis orientasi magnetik (MTJ) dan ketahanannya terhadap radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Magnetoresistive RAM (MRAM) dan STT-MRAM pada Bab 20 (Teknologi Memori Generasi Baru (Sekilas Pembanding)) (melibatkan MRAM, DRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada magnetoresistive ram (mram) dan stt-mram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada magnetoresistive ram (mram) dan stt-mram</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait magnetoresistive ram (mram) dan stt-mram</li>
    <li>Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnetic Tunnel Junction (MTJ) terdiri dari dua lapisan feromagnetik dipisahkan isolator tipis: sejajar (resistansi rendah = 0) dan berlawanan (resistansi tinggi = 1). Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>STT-MRAM membalik orientasi magnet memakai arus terpolarisasi spin, menjanjikan retensi non-volatil dengan kecepatan mendekati SRAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mikrokontroler tertanam modern, eMRAM mulai menggantikan eFlash pada node proses &lt;28 nm karena biaya topeng integrasi Flash tertanam melonjak tajam di node lanjut. Latihan: (1) Bandingkan mekanisme fisik penyimpanan bit antara DRAM, Flash, dan MRAM. (2) Mengapa medan magnet eksternal kuat menjadi perhatian desain kemasan MRAM?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sirkuit sense amplifier MTJ.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum memori masa depan dekat untuk sistem tertanam dan ruang angkasa. Setelah menguasai bagian ini, pembaca berlanjut ke "Resistive RAM (ReRAM) dan Phase Change Memory (PCM)".</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka MRAM menggunakan piringan berputar mekanik seperti hard disk drive lama.</p>

  </details>

  <details>
  <summary><h3>C. Resistive RAM (ReRAM) dan Phase Change Memory (PCM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami prinsip perubahan resistansi filamen (ReRAM) dan fase kristalin-amorf (PCM) sebagai memori Storage Class Memory.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Resistive RAM (ReRAM) dan Phase Change Memory (PCM) pada Bab 20 (Teknologi Memori Generasi Baru (Sekilas Pembanding)) (melibatkan DRAM, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada resistive ram (reram) dan phase change memory (pcm)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada resistive ram (reram) dan phase change memory (pcm) (acuan numerik: 60 ns, 100 µs)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait resistive ram (reram) dan phase change memory (pcm)</li>
    <li>Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ReRAM membentuk/memutus filamen konduktif di dalam oksida logam; PCM memanfaatkan pemanasan Joule untuk mengubah bahan kalkogenida antara fase amorf (resistansi tinggi) dan kristalin (resistansi rendah). Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keduanya menawarkan akses byte-addressable non-volatil dengan latensi di antara DRAM dan Flash NAND.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di hierarki memori masa depan, kelas Storage Class Memory (SCM) bertujuan menjembatani jurang latensi 1.000× antara DRAM (~60 ns) dan Flash NAND (~100 µs). Latihan: (1) Sebutkan hambatan utama yang masih membatasi PCM/ReRAM menggantikan DRAM utama. (2) Mengapa kepadatan crossbar 3D cocok untuk ReRAM?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya gambaran arsitektural pembanding tanpa rincian kimia material.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi perspektif evolusi jangka panjang atas hierarki memori bab 14–16. Setelah menguasai bagian ini, pembaca berlanjut ke "Perbandingan kuantitatif SRAM, DRAM, EEPROM, Flash, FRAM, MRAM".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh teknologi SCM telah sepenuhnya menggantikan DRAM dan NAND di pasar massal.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kuantitatif SRAM, DRAM, EEPROM, Flash, FRAM, MRAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan enam teknologi memori pada satu matriks penilaian kecepatan, volatilitas, endurance, dan kepadatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Perbandingan kuantitatif SRAM, DRAM, EEPROM, Flash, FRAM, MRAM pada Bab 20 (Teknologi Memori Generasi Baru (Sekilas Pembanding)) (melibatkan SRAM, DRAM, EEPROM, FRAM, MRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada perbandingan kuantitatif sram, dram, eeprom, flash, fram, mram</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada perbandingan kuantitatif sram, dram, eeprom, flash, fram, mram</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait perbandingan kuantitatif sram, dram, eeprom, flash, fram, mram</li>
    <li>Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap teknologi memiliki ceruk optimal berdasarkan kompromi latensi, daya tahan tulis, retensi non-volatil, dan biaya silikon per gigabyte. Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria evaluasi enam dimensi: volatilitas, kecepatan baca/tulis, endurance, granularitas hapus, kepadatan, dan biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemilihan: cache CPU → SRAM (tercepat, volatil, 10^15+ siklus); RAM utama → DRAM (padat, murah, 10^15+ siklus, perlu refresh); log frekuensi tinggi non-volatil → FRAM/MRAM (cepat, non-volatil, 10^12+); kode boot → NOR Flash (XiP, ekonomis); data massal → NAND Flash (terpadat, termurah per GB). Latihan: (1) Susun urutan ke-6 teknologi dari endurance terendah ke tertinggi. (2) Pilih teknologi optimal untuk smartwatch berdaya ultra-rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka endurance dan latensi merupakan rentang karakteristik tipikal industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis lintas teknologi sebelum studi kasus terpadu di bab penutup. Setelah menguasai bagian ini, pembaca berlanjut ke "Menghindari mitos pemasaran dan membaca datasheet secara kritis".</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari satu chip memori tunggal yang sempurna di seluruh keenam dimensi.</p>

  </details>

  <details>
  <summary><h3>E. Menghindari mitos pemasaran dan membaca datasheet secara kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan angka tipikal, minimum, maksimum, dan syarat pengujian suhu/tegangan pada datasheet memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Menghindari mitos pemasaran dan membaca datasheet secara kritis pada Bab 20 (Teknologi Memori Generasi Baru (Sekilas Pembanding)) (melibatkan AS6C62256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada menghindari mitos pemasaran dan membaca datasheet secara kritis</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada menghindari mitos pemasaran dan membaca datasheet secara kritis (acuan numerik: 25 °C, 1 µA, 40 °C, 85 °C, 30 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait menghindari mitos pemasaran dan membaca datasheet secara kritis</li>
    <li>Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produsen sering menonjolkan angka tipikal pada 25 °C (misal I_SB1 = 1 µA) atau bandwidth puncak bus teoritis. Desain rekayasa wajib memakai batas terburuk (min/max) pada seluruh rentang suhu kerja. Sumber: Infineon/Cypress FM24CL64B (64-Kbit Serial FRAM Datasheet); Everspin MR25H256 (256-Kb Serial MRAM Datasheet); JEDEC JESD218.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa kondisi uji: VCC, suhu lingkungan, beban kapasitif C_L, dan panjang siklus burst.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah desain industrial −40 °C hingga +85 °C memakai AS6C62256. Nilai I_SB1 tipikal hanya 1 µA @ 25 °C, tetapi batas maksimum datasheet industrial adalah 30 µA (30× lebih besar!). Anggaran baterai harus dihitung dengan 30 µA agar tidak gagal di lapangan. Latihan: (1) Mengapa laju transfer 66,5 MB/s pada QSPI 133 MHz tidak pernah tercapai untuk pembacaan acak 4 byte? (2) Sebutkan 3 catatan kaki datasheet yang paling sering terlewat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembacaan datasheet IC memori semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan disiplin rekayasa sebelum masuk ke studi kasus sistem penuh. Setelah menguasai bagian ini, pembaca berlanjut ke Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka terbaik/tipikal dari halaman depan brosur pemasaran sebagai batas desain produksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus Perancangan Subsistem Memori Terpadu</h2></summary>

<p><strong>Catatan:</strong> Integrasi menyeluruh seluruh konsep buku dalam tiga studi kasus nyata: datalogger industri, sistem tertanam XiP, dan arsitektur server DDR5. Rujukan utama: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Datalogger lingkungan ultra-hemat daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang subsistem memori gabungan SRAM + EEPROM + NOR Flash untuk pencatat data bertenaga baterai selama 5 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi Kasus 1: Datalogger lingkungan ultra-hemat daya pada Bab 21 (Studi Kasus Perancangan Subsistem Memori Terpadu) (melibatkan AS6C62256, 24LC256, W25Q128JV, SRAM, NOR)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus 1: datalogger lingkungan ultra-hemat daya</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus 1: datalogger lingkungan ultra-hemat daya (acuan numerik: 32 KB, 16 MiB, 0,05%, 50 µA)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus 1: datalogger lingkungan ultra-hemat daya</li>
    <li>Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan: buffer sampel cepat 32 KB (AS6C62256), parameter kalibrasi &amp; counter 32 KB (24LC256), arsip log harian 16 MiB (W25Q128JV). Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran arus rata-rata = Σ (D_i × I_aktif_i + (1−D_i) × I_standby_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel dikumpulkan di SRAM selama 1 jam, lalu ditulis dalam satu burst halaman 256 B ke NOR Flash (meminimalkan waktu bangun). Dengan duty cycle Flash aktif 0,05%, konsumsi daya rata-rata seluruh subsistem memori tetap di bawah 50 µA @ 3,0 V. Latihan: (1) Hitung kapasitas baterai minimum untuk operasi 5 tahun (43.800 jam) pada arus 50 µA. (2) Mengapa log tidak ditulis satu byte demi satu byte langsung ke Flash?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain catu panel surya atau konverter buck-boost.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi bab 3, 10, dan 11 dalam satu desain nyata. Setelah menguasai bagian ini, pembaca berlanjut ke "Studi Kasus 2: Pengendali industri Execute-in-Place (XiP)".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan seluruh chip memori terus-menerus tanpa memanfaatkan mode deep power-down pada W25Q128JV.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Pengendali industri Execute-in-Place (XiP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung anggaran waktu boot, kapasitas Flash dual-bank, serta SRAM kerja untuk sistem kendali real-time.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi Kasus 2: Pengendali industri Execute-in-Place (XiP) pada Bab 21 (Studi Kasus Perancangan Subsistem Memori Terpadu) (melibatkan CY62256N, W25Q128JV, SRAM)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus 2: pengendali industri execute-in-place (xip)</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus 2: pengendali industri execute-in-place (xip) (acuan numerik: 2 MB, 64 KB, 80 MHz, 32 MB/s, 62,5 ms)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus 2: pengendali industri execute-in-place (xip)</li>
    <li>Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan: firmware 2 MB (dual-bank A/B + CRC-32), tabel lookup kalibrasi 64 KB, RAM kerja eksternal 32K × 8 (CY62256N) dengan margin wait-state. Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu boot total = waktu inisialisasi bus + waktu validasi CRC-32 + waktu salin vektor interupsi ke RAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan QSPI W25Q128JV pada 80 MHz (eff. ~32 MB/s), memvalidasi CRC-32 image firmware 2 MB hanya memakan 2 / 32 = 62,5 ms. Pengambilan vektor interupsi dan fungsi kontrol kritis disalin ke SRAM internal berlatensi nol sehingga respons interupsi tetap deterministik. Latihan: (1) Hitung waktu validasi CRC jika image bertambah menjadi 6 MB. (2) Mengapa penempatan ISR kritis di SRAM menjamin jitter waktu lebih rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi keselamatan fungsional IEC 61508.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep bab 2, 4, 11, 17, dan 19. Setelah menguasai bagian ini, pembaca berlanjut ke "Studi Kasus 3: Analisis bandwidth dan latensi server DDR4 vs DDR5".</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh rutin kendali PID kritis tereksekusi dari Flash SPI yang dapat terblokir saat operasi hapus sektor.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Analisis bandwidth dan latensi server DDR4 vs DDR5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peningkatan throughput, latensi nyata, konsumsi daya, dan keandalan ECC pada upgrade platform server.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Studi Kasus 3: Analisis bandwidth dan latensi server DDR4 vs DDR5 pada Bab 21 (Studi Kasus Perancangan Subsistem Memori Terpadu) (melibatkan DDR4, DDR5, ECC, JESD79-4, JESD79-5)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada studi kasus 3: analisis bandwidth dan latensi server ddr4 vs ddr5</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada studi kasus 3: analisis bandwidth dan latensi server ddr4 vs ddr5 (acuan numerik: 204,8 GB/s, 13,75 ns, 307,2 GB/s, 50%, 16,67 ns)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait studi kasus 3: analisis bandwidth dan latensi server ddr4 vs ddr5</li>
    <li>Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan 8 kanal DDR4-3200 CL22 ECC (72-bit) vs 8 kanal DDR5-4800 CL40 ECC (2 × 40-bit sub-kanal) berdasarkan spesifikasi JESD79-4 dan JESD79-5. Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>BW_sistem = jumlah_kanal × BW_per_kanal; latensi_CAS_ns = (CL × 2000) / MT_per_s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DDR4-3200 8-kanal: BW puncak = 8 × 25,6 = 204,8 GB/s; latensi CAS = (22×2000)/3200 = 13,75 ns; VDD 1,2 V. DDR5-4800 8-kanal: BW puncak = 8 × 38,4 = 307,2 GB/s (+50%!); latensi CAS = (40×2000)/4800 = 16,67 ns; VDD 1,1 V + On-Die ECC + PMIC on-DIMM. Latihan: (1) Hitung BW puncak bila server naik ke DDR5-6400 12-kanal. (2) Beban kerja mana yang lebih diuntungkan oleh kenaikan BW 50% dibanding sedikit kenaikan latensi CAS?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan overhead refresh dan antrean controller memori nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan spesifikasi JEDEC bab 5–7 ke keputusan arsitektur skala penuh. Setelah menguasai bagian ini, pembaca berlanjut ke "Daftar periksa verifikasi desain memori sebelum fabrikasi PCB".</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penurunan latensi akses acak tunggal saat beralih dari DDR4-3200 CL22 ke DDR5-4800 CL40.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa verifikasi desain memori sebelum fabrikasi PCB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit rekayasa sistematis terhadap peta alamat, pewaktuan, daya, integritas sinyal, dan batas cakupan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Daftar periksa verifikasi desain memori sebelum fabrikasi PCB pada Bab 21 (Studi Kasus Perancangan Subsistem Memori Terpadu) (melibatkan ECC, CY62256N, W25Q128JV, EEPROM, 24LC256)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada daftar periksa verifikasi desain memori sebelum fabrikasi pcb</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada daftar periksa verifikasi desain memori sebelum fabrikasi pcb (acuan numerik: 6 pF, 10 pF, 10 kΩ, 100 nF)</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait daftar periksa verifikasi desain memori sebelum fabrikasi pcb</li>
    <li>Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa mencakup 6 gerbang: (1) Kompatibilitas level logika &amp; pin, (2) Perhitungan margin t_SU/t_H/wait-state, (3) Kapasitas decoupling &amp; brown-out, (4) Aturan spasi/panjang jalur, (5) Strategi ECC/CRC/wear-leveling, (6) Konfirmasi tidak ada bus contention. Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap butir diverifikasi dengan angka batas min/max datasheet, bukan nilai tipikal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum mengirim berkas Gerber papan pengontrol berbasis CY62256N + W25Q128JV, insinyur mengonfirmasi: C_IN total = 6 pF + 10 pF PCB (t_r aman), resistor seri 33 Ω ada di pin CLK QSPI, pin /HOLD dan /WP ditarik ke VCC via 10 kΩ hingga QE aktif, dan decoupling 100 nF berada &lt;3 mm dari tiap pin VCC. Latihan: (1) Tambahkan 2 butir periksa khusus bila desain menambahkan EEPROM 24LC256 I2C. (2) Mengapa audit peta alamat wajib memverifikasi rentang batas bawah dan atas dalam heksadesimal?</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa tingkat papan elektronika, tidak mencakup verifikasi manufaktur semikonduktor wafer.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup operasional yang dapat langsung dipakai di meja kerja insinyur. Setelah menguasai bagian ini, pembaca berlanjut ke "Ringkasan lintas buku dan jembatan ke bidang Ilmu Komputer".</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencetak PCB tanpa menghitung margin waktu suhu maksimum dan kompatibilitas pin dual-fungsi QSPI.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan lintas buku dan jembatan ke bidang Ilmu Komputer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah fisika-ke-sistem buku ini serta mempertegas batas menuju pembahasan SSD controller di Bidang 08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bahasan utama: Ringkasan lintas buku dan jembatan ke bidang Ilmu Komputer pada Bab 21 (Studi Kasus Perancangan Subsistem Memori Terpadu) (melibatkan SRAM, DRAM, NAND)</li>
    <li>Cakupan konsep inti, notasi teknis, serta perumusan dan langkah kerja yang digunakan pada ringkasan lintas buku dan jembatan ke bidang ilmu komputer</li>
    <li>Pembahasan contoh terhitung dan latihan mandiri pada ringkasan lintas buku dan jembatan ke bidang ilmu komputer</li>
    <li>Penegasan batas cakupan praktis serta identifikasi kesalahan umum terkait ringkasan lintas buku dan jembatan ke bidang ilmu komputer</li>
    <li>Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari latch 6T SRAM, kapasitor 1T1C DRAM, hingga sel charge-trap 3D NAND, seluruh arsitektur memori bertumpu pada keseimbangan antara kecepatan, retensi, kepadatan, dan keandalan kelistrikan. Sumber: Alliance Memory AS6C62256; Microchip AT28C256 &amp; 24LC256; Winbond W25Q128JV; JEDEC JESD79-4 &amp; JESD79-5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta akhir: perangkat keras fisik (bidang 04 Kelistrikan) berhenti di antarmuka sel, blok, ECC dasar, dan hierarki bus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat merancang sistem penyimpanan penuh (SSD), insinyur Bidang 04 menyediakan pemahaman blok NAND, bit-flip, OOB, dan WAF fisik. Selanjutnya, algoritma Flash Translation Layer (FTL), wear-leveling adaptif kompleks, garbage collection, dan penjadwalan NVMe pada SSD controller dilanjutkan di Bidang 08 ILMU KOMPUTER, rumpun Sistem Operasi. Latihan: (1) Identifikasi tiga konsep dalam buku ini yang paling dibutuhkan saat kelak mempelajari FTL di Bidang 08. (2) Jelaskan mengapa pemisahan batas cakupan antar buku menjaga kedalaman bahasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan kembali Batas Cakupan buku: TIDAK membahas SSD controller (bidang 08 Ilmu Komputer, rumpun Sistem Operasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 21 bab secara kohesif dan terarah ke kelanjutan seri buku. Setelah menguasai bagian ini, pembaca berlanjut ke penutup evaluasi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaburkan batas cakupan dengan memasukkan kode algoritma FTL lengkap yang seharusnya menjadi materi buku Sistem Operasi.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ul>
  <li>Infineon Technologies / Cypress Semiconductor (2017). CY62256N 256-Kbit (32 K × 8) Static RAM Datasheet, Doc. No. 001-06511 Rev. *J, Revised April 28, 2017. https://www.infineon.com/assets/row/public/documents/10/49/infineon-cy62256n-256-kbit-32-k-8-static-ram-datasheet-en.pdf</li>
  <li>Alliance Memory (2016). AS6C62256 32K × 8 Low Power CMOS SRAM Datasheet, Rev. 1.2, March 23, 2016. https://www.alliancememory.com/wp-content/uploads/AS6C62256-23-March-2016-rev1.2.pdf</li>
  <li>Microchip Technology (2020). AT28C256 Industrial Grade 256-Kbit (32,768 × 8) Paged Parallel EEPROM Datasheet, DS20006386. https://www.microchip.com/en-us/product/at28c256</li>
  <li>Microchip Technology. 24LC256 256K I2C CMOS Serial EEPROM Datasheet. https://www.microchip.com/en-us/product/24lc256</li>
  <li>Winbond Electronics (2018). W25Q128JV 128M-bit Serial Flash Memory with Dual/Quad SPI Datasheet, Rev. F, March 27, 2018. https://www.winbond.com/resource-files/w25q128jv%20revf%2003272018%20plus.pdf</li>
  <li>JEDEC Solid State Technology Association (2012). JESD79-4 DDR4 SDRAM Standard, September 2012.</li>
  <li>JEDEC Solid State Technology Association (2020). JESD79-5 DDR5 SDRAM Standard, July 2020.</li>
  <li>Mano, M. M., &amp; Ciletti, M. D. (2018). Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog (6th ed.). Pearson.</li>
  <li>Harris, D. M., &amp; Harris, S. L. (2007). Digital Design and Computer Architecture. Morgan Kaufmann.</li>
  <li>JEDEC Solid State Technology Association. JESD218 (SSD Requirements and Endurance Test Method) &amp; JESD22-A117 (EEPROM/Flash Program/Erase Endurance and Data Retention).</li>
  <li>Infineon Technologies / Cypress. FM24CL64B 64-Kbit (8K × 8) Serial (I2C) F-RAM Datasheet.</li>
  <li>Everspin Technologies. MR25H256 256-Kb Serial SPI MRAM Datasheet.</li>
</ul>
</details>
