<h1>Bahasa Antar-Chip: UART, SPI, dan I2C</h1>
<h2>Daftar Bab Buku 62</h2>
<p><strong>Batas Cakupan:</strong> Buku 62 membahas perancangan, perhitungan pewaktuan, dan pemrograman protokol komunikasi serial pada sistem tertanam: UART (framing, baud rate, error framing/overrun, ring buffer, RS-232 vs RS-485), SPI (topologi 4-kawat, CPOL/CPHA, chip select, kecepatan clock, DMA, full-duplex), I2C (open-drain, pull-up, pengalamatan 7-bit, START/STOP/ACK/NACK, clock stretching, arbitrasi, mode 100/400 kHz/1 MHz, pemulihan bus macet), deteksi kesalahan dasar (paritas, checksum, CRC), serta pengantar diagnostik bus dengan logic analyzer dan USB-to-serial debug. Tidak membahas konfigurasi dasar GPIO/Timer/ADC/DAC (Buku 61), TCP/IP dan Ethernet industri, atau CAN bus otomotif secara mendalam.</p>
<h3>Daftar Rujukan Utama</h3>
<ol>
  <li>White, E. (2024). *Making Embedded Systems: Design Patterns for Great Software* (ed. ke-2). O'Reilly Media. ISBN `978-1-098-15154-6`. https://www.oreilly.com/library/view/making-embedded-systems/9781098151539/</li>
  <li>NXP Semiconductors (2021). *UM10204 Rev. 7.0: I2C-bus specification and user manual* (1 Oktober 2021). https://www.nxp.com/documents/user_manual/UM10204.pdf</li>
  <li>Texas Instruments (2021). *The RS-485 Design Guide (Rev. D)*, Application Report SLLA272D. https://www.ti.com/lit/pdf/slla272</li>
  <li>STMicroelectronics (2026). *RM0090 Rev 23: Reference Manual STM32F405/415, STM32F407/417, STM32F427/437 and STM32F429/439*. https://www.st.com/resource/en/reference_manual/rm0090-stm32f405415-stm32f407417-stm32f427437-and-stm32f429439-advanced-armbased-32bit-mcus-stmicroelectronics.pdf</li>
</ol>
<details><summary><h2>Bab 1: Peta Komunikasi Serial pada Sistem Tertanam</h2></summary>
<details><summary><h3>A. Sinkron vs asinkron dan paralel vs serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sinkron vs asinkron dan paralel vs serial pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jenis bus komunikasi berdasarkan jarak kabel, kecepatan transfer, jumlah pin, dan kekebalan derau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan jalur clock terpisah pada bus sinkron vs asinkron</li>
    <li>Penghematan pin PCB dengan komunikasi serial dibanding paralel</li>
    <li>Pemetaan UART (point-to-point/RS-485), SPI (kecepatan tinggi lokal), dan I2C (multi-sensor 2 kawat)</li>
    <li>Batas fisik kapasitansi kabel terhadap laju bit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komunikasi sinkron (SPI, I2C) membagikan jalur clock eksplisit sehingga penerima tahu tepat kapan membaca bit, sedangkan komunikasi asinkron (UART) mengandalkan kesepakatan baud rate dan bit start/stop tanpa kabel clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi jarak antar chip/modul. 2. Evaluasi laju data minimum (bps) dan jumlah perangkat. 3. Pilih protokol yang memenuhi kedua syarat dengan jumlah pin terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca layar TFT 320x240 16-bit butuh throughput tinggi (pilih SPI 40 MHz); membaca 4 sensor suhu di satu PCB butuh sedikit kabel (pilih I2C 400 kHz); mengirim telemetri 200 m di pabrik butuh kebal derau (pilih UART + RS-485). Latihan: protokol mana yang paling ringkas pinnya untuk menghubungkan 6 sensor pada satu papan? Jawaban: I2C (cukup 2 jalur: SDA dan SCL).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol jaringan nirkabel BLE atau Wi-Fi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan bagi Bab 2 hingga Bab 18. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jalur SPI atau I2C standar langsung melalui kabel sepanjang 10 meter di dekat motor industri.</p>
</details>
<details><summary><h3>B. Topologi bus: point-to-point, multi-drop, dan half/full-duplex</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas topologi bus: point-to-point, multi-drop, dan half/full-duplex pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan arah aliran data simultan (full-duplex) dan bergantian (half-duplex) serta dampaknya terhadap protokol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian simplex, half-duplex, dan full-duplex</li>
    <li>Kelebihan point-to-point dalam keutuhan sinyal tanpa pantulan</li>
    <li>Kebutuhan manajemen giliran bicara pada bus half-duplex (RS-485)</li>
    <li>Perbandingan beban listrik pada topologi daisy-chain vs star</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Full-duplex memungkinkan pengirim dan penerima bertukar data pada saat bersamaan menggunakan dua jalur terpisah (TX/RX atau MOSI/MISO), sedangkan half-duplex berbagi satu jalur sehingga komunikasi harus bergantian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi waktu pada half-duplex RS-485 berkurang oleh jeda arah transceiver: $T_{\text{turnaround}} = t_{\text{DE}} + t_{\text{prop}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: UART ke PC lewat USB-to-serial bersifat full-duplex; jaringan Modbus RTU di atas RS-485 2-kawat bersifat half-duplex. Latihan: mengapa I2C dikategorikan half-duplex? Jawaban: karena hanya memiliki satu jalur data dua arah (SDA).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol token-ring atau jaringan mesh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi RS-485 pada Bab 5. Rujukan: TI SLLA272D (2021), Bagian 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat topologi bintang (star) panjang pada bus RS-485 kecepatan tinggi yang menimbulkan pantulan sinyal.</p>
</details>
<details><summary><h3>C. Big-endian, little-endian, dan urutan bit LSB/MSB-first</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas big-endian, little-endian, dan urutan bit LSB/MSB-first pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga konsistensi penggabungan byte ketika dua perangkat berbeda arsitektur saling bertukar angka 16-bit atau 32-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pengiriman bit di kabel: UART (LSB-first), I2C (MSB-first), SPI (umumnya MSB-first)</li>
    <li>Perbedaan tata letak byte big-endian (network order) dan little-endian (ARM Cortex-M)</li>
    <li>Risiko salah tafsir nilai sensor saat byte atas dan bawah tertukar</li>
    <li>Teknik serialisasi eksplisit dengan bit-shift bukan `memcpy()` struct</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Endianness menentukan urutan penyimpanan atau pengiriman byte dalam tipe data multi-byte. Serialisasi manual via pergeseran bit menjamin kode portabel lintas CPU dan kebal terhadap byte padding struct.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Big-endian ke `uint16_t`: `val = ((uint16_t)buf[0] << 8) | buf[1]`. Little-endian: `val = ((uint16_t)buf[1] << 8) | buf[0]`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua byte `[0x12, 0x34]` dibaca `0x1234` (4660) dalam big-endian dan `0x3412` (13330) dalam little-endian. Latihan: mengapa langsung mengirim `struct` C melalui `memcpy()` berbahaya? Jawaban: karena kompiler dapat menyisipkan padding byte tersembunyi dan urutan endian bisa berbeda dengan perangkat lawan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format serialisasi tingkat atas seperti Protobuf atau JSON.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada parsing data sensor SPI/I2C di Bab 16 dan Bab 17. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim float atau integer 32-bit mentah antar dua MCU tanpa mendokumentasikan endianness pada spesifikasi protokol.</p>
</details>
<details><summary><h3>D. Bit stuffing, overhead framing, dan throughput efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bit stuffing, overhead framing, dan throughput efektif pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju data bersih (payload throughput) yang selalu lebih kecil dari baud rate atau clock bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian overhead bit start, paritas, dan stop pada UART</li>
    <li>Overhead alamat, ACK, dan kondisi START/STOP pada I2C</li>
    <li>Jeda antar transaksi dan chip select pada SPI</li>
    <li>Perhitungan waktu kirim total satu paket pesan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Throughput efektif adalah laju byte data berguna (payload) per detik setelah seluruh bit kendali, alamat, paritas, stop, dan jeda antar frame dikurangkan dari kecepatan mentah kabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput efektif: $R_{\text{eff}} = (N_{\text{payload}} \cdot 8) / T_{\text{total}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada UART 115200 bps format 8N1 (10 bit per byte), laju byte maksimum adalah $115200 / 10 = 11520$ byte/detik (throughput payload bersih jika ada 4 byte header+CRC dalam paket 20 byte adalah $11520 \times 16/20 = 9216$ byte/detik). Latihan: berapa efisiensi bingkai 8N1? Jawaban: $8/10 = 80\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi data payload.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penentuan ukuran buffer dan baud rate pada Bab 2 dan Bab 16. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap UART 9600 bps mampu mengirim 9600 byte per detik.</p>
</details>
<details><summary><h3>E. Kompatibilitas level tegangan dan penerjemah level (level shifter)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kompatibilitas level tegangan dan penerjemah level (level shifter) pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan perangkat 1,8 V, 3,3 V, dan 5 V secara aman tanpa merusak pin maupun mengganggu sinyal dua arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan level shifter searah (UART/SPI) vs dua arah (I2C)</li>
    <li>Level shifter MOSFET tunggal untuk bus open-drain I2C</li>
    <li>Buffer penerjemah cepat untuk SPI di atas 10 MHz</li>
    <li>Bahaya ketiadaan referensi ground bersama (common GND)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Level shifter mengubah amplitudo tegangan sinyal logika agar sesuai dengan ambang $V_{\text{IH}}/V_{\text{IL}}$ masing-masing chip tanpa menyalahi batas tegangan maksimum absolut pin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah tiap jalur (searah atau dua arah). 2. Periksa kecepatan maksimum bus. 3. Pastikan kedua sisi memiliki catu referensi ($V_{\text{CCA}}, V_{\text{CCB}}$) dan ground bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghubungkan sensor I2C 5 V ke MCU 3,3 V memakai modul MOSFET saluran-N (BSS138) dengan pull-up $4,7\,\text{k}\Omega$ di masing-masing sisi menjaga kedua tegangan aman. Latihan: mengapa pembagi resistor sederhana kurang cocok untuk bus SPI 20 MHz? Jawaban: karena kapasitansi parasit pin + resistor pembagi memperlambat tepi naik secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi galvanik optokopler kecepatan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas tegangan pin pada Buku 61 Bab 1.D. Rujukan: NXP UM10204 (2021), Bagian 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan koneksi kabel GND bersama antara papan sensor dan papan mikrokontroler.</p>
</details>
<details><summary><h3>F. Pembacaan protokol serial dengan logic analyzer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembacaan protokol serial dengan logic analyzer pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur laju sampling dan dekoder protokol pada logic analyzer untuk memverifikasi byte aktual di kabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan laju sampling minimal 8-10x kecepatan clock bus</li>
    <li>Penyelarasan pengaturan dekoder (baud rate, 8N1, CPOL/CPHA, alamat 7-bit)</li>
    <li>Pemeriksaan stempel waktu (timing) antar byte dan lebar pulsa ACK</li>
    <li>Pembedaan error fisik (noise) dari error protokol perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logic analyzer menangkap aliran digital berkecepatan tinggi dan menerjemahkannya langsung ke byte, perintah, dan bendera ACK/NACK sehingga debugging protokol menjadi jauh lebih cepat daripada menebak dari kode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju sampling minimum logic analyzer: $f_{\text{LA}} \ge 10 \times f_{\text{bus}}$ untuk menangkap glich dan margin tepi dengan jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memeriksa bus SPI 4 MHz, atur sampling rate logic analyzer minimal 40 MS/s (disarankan 50-100 MS/s). Latihan: mengapa bus I2C 400 kHz kadang terbaca acak jika logic analyzer hanya diset 500 kS/s? Jawaban: karena terlalu dekat dengan laju clock sehingga tepi bit dan glitch tidak tercuplik akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eye diagram pada osiloskop bandwidth gigahertz.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sepanjang Bab 2 hingga Bab 18. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dekoder alamat I2C 8-bit ketika datasheet sensor menuliskan alamat 7-bit.</p>
</details>
</details>
<details><summary><h2>Bab 2: Dasar UART: Framing, Baud Rate, dan Toleransi Clock</h2></summary>
<details><summary><h3>A. Struktur frame UART: start bit, data, paritas, dan stop bit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas struktur frame UART: start bit, data, paritas, dan stop bit pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami format bingkai asinkron seperti 8N1, 8E1, dan 8N2 beserta waktu kirim per karakter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status idle saluran yang selalu HIGH (mark)</li>
    <li>Bit start (LOW) untuk menyinkronkan clock penerima</li>
    <li>Pengiriman data LSB-first sepanjang 7 atau 8 bit</li>
    <li>Bit paritas opsional (even/odd) dan 1-2 bit stop (HIGH)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frame UART membungkus satu karakter dengan bit start di depan dan bit stop di belakang sehingga penerima yang tidak menerima kabel clock tetap dapat menemukan batas tiap byte secara mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu per byte: $T_{\text{byte}} = (1 + N_{\text{data}} + N_{\text{par}} + N_{\text{stop}}) / \text{baud}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 9600 bps format 8N1 (10 bit/byte), satu byte memakan $10/9600 \approx 1,042$ ms; mengirim kalimat 25 byte membutuhkan $26,04$ ms. Latihan: pada format 8E1, berapa total bit per karakter? Jawaban: $1 + 8 + 1 + 1 = 11$ bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol sinkron USART.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan throughput pada Bab 1.D. Rujukan: STMicroelectronics (2026), Bab 30 (USART).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyamakan format 8E1 di pengirim dengan 8N1 di penerima sehingga seluruh byte terbaca rusak.</p>
</details>
<details><summary><h3>B. Perhitungan baud rate divisor dan galat clock osilator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perhitungan baud rate divisor dan galat clock osilator pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai register BRR pada USART dan memverifikasi bahwa galat kumulatif masih dalam batas aman penerima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan sampel oversampling 16x atau 8x di tengah bit</li>
    <li>Perhitungan nilai pembagi `USARTDIV` dari clock bus APB</li>
    <li>Batas galat baud rate total maksimum ($\pm 2\%$ per ujung, $\pm 4\%$ total)</li>
    <li>Keunggulan osilator kristal eksternal dibanding RC internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>UART mencuplik setiap bit tepat di titik tengah durasinya; apabila selisih kecepatan baud rate antara pengirim dan penerima terlalu besar, titik sampel bergeser melampaui batas bit terakhir (bit stop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada oversampling 16x: $\text{USARTDIV} = f_{\text{PCLK}} / (16 \cdot \text{baud})$. Galat relatif: $e = (\text{baud}_{\text{aktual}} - \text{baud}_{\text{target}}) / \text{baud}_{\text{target}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $f_{\text{PCLK}} = 42$ MHz dan target 115200 bps, $\text{USARTDIV} = 42\times 10^6 / (16 \times 115200) = 22,786$. Dibulatkan ke 22,8125 ($22 + 13/16$), menghasilkan baud aktual $115068$ bps (galat hanya $-0,11\%$, sangat aman). Latihan: mengapa kristal RC internal yang meleset $\pm 3\%$ akibat suhu sering gagal di 115200 bps? Jawaban: karena total selisih dua sisi dapat mencapai $6\%$, melewati batas aman frame 10 bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma auto-baud detection.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada konfigurasi USART Bab 16. Rujukan: STMicroelectronics (2026), Bab 30.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan clock RC internal tanpa kalibrasi pada aplikasi suhu ekstrem yang memakai baud rate tinggi.</p>
</details>
<details><summary><h3>C. Deteksi kesalahan perangkat keras: Framing, Noise, Parity, dan Overrun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas deteksi kesalahan perangkat keras: Framing, Noise, Parity, dan Overrun pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali arti bendera error pada register status UART agar kegagalan transmisi dapat ditangani secara anggun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Framing Error (FE): bit stop tidak terbaca HIGH</li>
    <li>Noise Error (NE): sampel tengah bit tidak seragam</li>
    <li>Parity Error (PE): jumlah bit 1 tidak cocok aturan even/odd</li>
    <li>Overrun Error (ORE): data baru datang sebelum CPU membaca data lama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register status USART menyediakan empat bendera error utama agar perangkat lunak dapat membuang byte rusak dan memulihkan sinkronisasi bingkai tanpa menggantung sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek bendera FE/NE/PE/ORE di dalam ISR penerima. 2. Buang byte yang terkena FE atau PE dan catat statistik error. 3. Bersihkan ORE sesuai prosedur datasheet (umumnya baca SR lalu DR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kabel terlepas atau baud rate salah, bit stop terbaca LOW sehingga bendera FE aktif terus-menerus. Latihan: error apa yang muncul jika CPU menonaktifkan interupsi terlalu lama saat aliran data 115200 bps terus masuk? Jawaban: Overrun Error (`ORE`).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme pemulihan error lapisan transport TCP.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong penerapan ring buffer dan DMA pada Bab 3. Rujukan: STMicroelectronics (2026), Bab 30.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bendera `ORE` sehingga periferal USART berhenti membangkitkan interupsi penerimaan selamanya.</p>
</details>
<details><summary><h3>D. Level tegangan UART TTL vs RS-232</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas level tegangan UART TTL vs RS-232 pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan level logika chip (0/3,3 V) dari tegangan bipolar terbalik RS-232 ($\pm 3$ V hingga $\pm 15$ V).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko fatal menghubungkan port RS-232 langsung ke pin mikrokontroler</li>
    <li>Logika terbalik RS-232: tegangan negatif = mark (1), positif = space (0)</li>
    <li>Fungsi IC transceiver seperti MAX232/MAX3232 dengan charge pump</li>
    <li>Batas jarak tipikal RS-232 (~15 m pada 19,2 kbps)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>UART hanya mendefinisikan format bingkai data, bukan level tegangan fisiknya. RS-232 memetakan logika 1 ke tegangan $-3$ hingga $-15$ V dan logika 0 ke $+3$ hingga $+15$ V untuk memperlebar margin noise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Transceiver seperti MAX3232 mengubah logika 3,3 V menjadi sekitar $\pm 5,5$ V memakai empat kapasitor pompa muatan eksternal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal $-12$ V dari port COM PC yang langsung masuk ke pin RX mikrokontroler 3,3 V akan seketika merusak gerbang CMOS input chip. Latihan: kabel mana yang tetap harus disilangkan pada koneksi RS-232 DTE ke DTE? Jawaban: TX disambung ke RX lawan, RX ke TX lawan (null-modem), dan GND ke GND.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinyal handshaking penuh DTR/DSR/DCD.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan RS-485 pada Bab 4. Rujukan: TI SLLA272D (2021), Bagian 1-2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira port DB9 serial komputer lama dapat disambungkan langsung ke pin RX/TX papan Arduino atau STM32.</p>
</details>
<details><summary><h3>E. Pengantar flow control perangkat keras (RTS/CTS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengantar flow control perangkat keras (RTS/CTS) pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hilangnya data ketika penerima sibuk memproses beban berat dengan sinyal kendali aliran fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti sinyal aktif-rendah RTS (Request to Send) dan CTS (Clear to Send)</li>
    <li>Perbandingan flow control perangkat keras vs perangkat lunak (XON/XOFF)</li>
    <li>Keunggulan RTS/CTS saat mengirim data biner mentah</li>
    <li>Penggunaan praktis pada modem seluler dan modul Bluetooth/Wi-Fi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Flow control perangkat keras menggunakan dua jalur tambahan (RTS/CTS) agar penerima dapat meminta pengirim berhenti sementara sebelum buffer penerima penuh dan mengalami overrun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungan silang: `RTS_A -> CTS_B` dan `CTS_A <- RTS_B`. Pengirim hanya mentransmisikan byte selama pin CTS lokalnya ditarik LOW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat buffer penerima terisi di atas $80\%$, penerima menarik RTS menjadi HIGH sehingga pengirim langsung berhenti pada batas karakter berikutnya tanpa membuang satu byte pun. Latihan: mengapa XON/XOFF tidak cocok untuk mengirim file biner? Jawaban: karena byte nilai `0x11`/`0x13` dapat muncul secara alami di dalam data biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkodean escaping byte XON/XOFF.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan overrun pada Bab 3. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan RTS ke RTS (lurus) alih-alih menyilangkannya ke CTS lawan.</p>
</details>
</details>
<details><summary><h2>Bab 3: UART Produksi: Ring Buffer, Interupsi, dan DMA</h2></summary>
<details><summary><h3>A. Masalah polling UART dan desain ring buffer (circular FIFO)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas masalah polling UART dan desain ring buffer (circular FIFO) pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun struktur data ring buffer aman untuk menampung aliran byte asinkron dari ISR tanpa alokasi dinamis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur `head` (tulis), `tail` (baca), dan array ukuran tetap $2^k$</li>
    <li>Operasi modulo cepat memakai bitwise mask (`& (SIZE - 1)`)</li>
    <li>Membedakan kondisi buffer kosong (`head == tail`) dan penuh</li>
    <li>Keamanan single-producer single-consumer (SPSC) antara ISR dan `main()`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ring buffer (FIFO melingkar) memutus keterkaitan waktu antara kedatangan byte di ISR dan waktu pemrosesan pesan di loop utama sehingga tidak ada karakter hilang meski `main()` sesekali sibuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penambahan indeks: `next = (head + 1) & (SIZE - 1)`. Buffer penuh jika `next == tail`; kosong jika `head == tail`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ring buffer 256 byte (`SIZE = 256`, mask `0xFF`) pada 115200 bps (11,52 byte/ms) mampu menampung data selama $255 / 11,52 \approx 22,1$ ms tanpa dibaca oleh `main()`. Latihan: berapa byte kapasitas pakai maksimum jika memakai kondisi `next == tail` pada array 256 byte? Jawaban: 255 byte (1 slot sengaja dikosongkan untuk membedakan penuh dari kosong).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antrean RTOS multi-produsen (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada parser pesan Bab 3.D dan Studi Kasus 1. Rujukan: White (2024), Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menandai indeks `head` dan `tail` dengan kata kunci `volatile`.</p>
</details>
<details><summary><h3>B. Transmisi non-blocking berbasis interupsi TXE dan TC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas transmisi non-blocking berbasis interupsi TXE dan TC pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengirim pesan log panjang di latar belakang tanpa menghentikan alur kendali mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan flag `TXE` (register data kosong) dan `TC` (shift register selesai penuh)</li>
    <li>Pengisian byte berikutnya dari ring buffer di dalam ISR TXE</li>
    <li>Mematikan interupsi TXE ketika buffer sudah kosong agar ISR tidak berulang</li>
    <li>Kewajiban menunggu `TC` sebelum mematikan driver RS-485 DE/RE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interupsi `TXE` aktif saat byte sebelumnya pindah ke shift register sehingga CPU bisa langsung memuat byte berikutnya, sedangkan `TC` baru aktif ketika bit stop terakhir benar-benar keluar dari kaki TX fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan string ke ring buffer TX. 2. Aktifkan bit `TXEIE`. 3. Di ISR, jika buffer kosong, matikan `TXEIE`; jika RS-485 dipakai, tunggu `TC` baru turunkan pin `DE`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengirim log 100 byte pada 9600 bps memakan waktu 104 ms; dengan TXE interrupt, CPU hanya menyisihkan total $<0,2$ ms untuk mengisi byte sementara 103,8 ms sisanya bebas menjalankan kontrol mesin. Latihan: apa yang terjadi pada RS-485 bila pin `DE` diturunkan pada flag `TXE` bukan `TC`? Jawaban: byte terakhir terpotong sebelum bit stop selesai keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas printf semihosting ARM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak kontrol arah RS-485 pada Bab 4.B. Rujukan: STMicroelectronics (2026), Bab 30.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan `TXEIE` tetap aktif setelah seluruh byte selesai terkirim sehingga CPU macet masuk ISR terus-menerus.</p>
</details>
<details><summary><h3>C. Penerimaan UART berkecepatan tinggi dengan DMA dan IDLE line</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penerimaan UART berkecepatan tinggi dengan DMA dan IDLE line pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangkap paket pesan berukuran variabel tanpa satu pun interupsi per byte menggunakan deteksi jalur idle.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi DMA circular buffer dengan interupsi `IDLE` USART</li>
    <li>Pengertian kondisi IDLE (tidak ada byte masuk selama minimal 1 waktu frame)</li>
    <li>Perhitungan jumlah byte baru dari sisa pencacah `DMA->NDTR`</li>
    <li>Keunggulan terhadap byte terminator tetap pada pesan biner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interupsi `IDLE` terpicu tepat ketika aliran byte berhenti sejenak selama 1 periode karakter, memungkinkan DMA menangani ratusan byte berkecepatan megabit dengan hanya 1 interupsi CPU per paket.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indeks tulis DMA saat ini: `pos = BUF_SIZE - DMA->NDTR`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada UART 921600 bps (92 byte/ms), paket 128 byte selesai diterima dalam $1,39$ ms dengan hanya **1 kali** interupsi `IDLE`, menggantikan 128 interupsi `RXNE`. Latihan: apa risiko jika dua paket dikirim rapat tanpa jeda 1 frame? Jawaban: keduanya bergabung menjadi satu event IDLE sehingga parser tetap harus memeriksa header dan panjang paket.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas DMA double buffer mode kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip DMA dari Buku 61 Bab 12.A. Rujukan: STMicroelectronics (2026), Bab 30.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membersihkan flag `IDLE` dengan urutan baca `SR` lalu baca `DR`.</p>
</details>
<details><summary><h3>D. Perancangan protokol frame biner dan state machine parser</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perancangan protokol frame biner dan state machine parser pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan stream byte mentah menjadi paket perintah terstruktur lengkap dengan header, panjang, payload, dan CRC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur frame minimal: `[SYNC][LEN][CMD][PAYLOAD...][CRC]`</li>
    <li>State machine parser (`WAIT_SYNC`, `READ_LEN`, `READ_PAYLOAD`, `CHECK_CRC`)</li>
    <li>Penanganan paket terpotong dengan timeout antar byte</li>
    <li>Menghindari `sscanf()` atau parsing string berat di dalam sistem waktu-nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena UART bersifat aliran byte kontinu tanpa batas paket otomatis, parser berbasis mesin keadaan (FSM) dibutuhkan untuk menemukan awal paket yang sah dan memverifikasi integritasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Abaikan byte hingga menemukan `SYNC` (misal `0xAA`). 2. Baca `LEN` dan pastikan `LEN <= MAX_LEN`. 3. Kumpulkan payload. 4. Hitung CRC dan cocokkan sebelum menjalankan perintah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket dengan `SYNC=0xAA`, `LEN=2`, `CMD=0x01`, `PAYLOAD=[0x00, 0x64]`, `CRC=xx` hanya dijalankan bila byte CRC sesuai; bila tidak, parser segera kembali ke `WAIT_SYNC`. Latihan: mengapa pemeriksaan `LEN <= MAX_LEN` wajib ada sebelum menulis ke buffer payload? Jawaban: untuk mencegah buffer overflow jika noise mengubah byte panjang menjadi `255`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas enkripsi payload TLS/AES.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan perhitungan CRC dari Bab 13. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan satu panggilan baca buffer selalu berisi tepat satu paket lengkap.</p>
</details>
<details><summary><h3>E. Komunikasi UART bebas blokir dengan timeout aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas komunikasi UART bebas blokir dengan timeout aman pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin kegagalan perangkat lawan tidak pernah membekukan mikrokontroler dalam loop tunggu selamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian stempel waktu `millis` pada setiap operasi tunggu respons</li>
    <li>Penanganan retry terbatas (misal 3 kali) dan exponential backoff</li>
    <li>Transisi otomatis ke status aman (fail-safe) bila tautan putus (heartbeat timeout)</li>
    <li>Pencatatan penghitung statistik error untuk diagnosa lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi komunikasi yang menunggu tanpa batas waktu (blocking forever) merupakan penyebab paling sering kemacetan mesin ketika satu kabel sensor atau modul komunikasi terputus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu kirim `t_send = millis()`. 2. Periksa respons tiap iterasi loop tanpa `while` pemblokir. 3. Jika `(uint32_t)(millis() - t_send) >= TIMEOUT_MS`, tandai timeout dan lakukan retry.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengendali mesin mengirim heartbeat ke panel operator setiap 200 ms; jika tidak ada balasan selama 1000 ms (5 siklus), mesin otomatis berhenti aman. Latihan: mengapa retry tanpa batas dengan jeda 0 ms berbahaya pada bus bersama? Jawaban: karena membanjiri bus dan mencegah node lain ikut berkomunikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol MQTT keep-alive.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi watchdog sistem dari Buku 61 Bab 15.C. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai `while(!received)` tanpa timer timeout pada antarmuka dengan perangkat eksternal.</p>
</details>
</details>
<details><summary><h2>Bab 4: RS-485: Sinyal Diferensial, Terminasi, dan Multi-Drop</h2></summary>
<details><summary><h3>A. Prinsip sinyal diferensial dan penolakan common-mode noise</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip sinyal diferensial dan penolakan common-mode noise pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa RS-485 mampu bekerja ratusan meter di lingkungan pabrik yang penuh gangguan elektromagnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transmisi dua kabel berpasangan terpilin (twisted pair A dan B)</li>
    <li>Ambang penerima diferensial ($|V_A - V_B| \ge 200$ mV)</li>
    <li>Penolakan derau common-mode yang mengenai kedua kabel secara bersamaan</li>
    <li>Rentang common-mode bus ($-7$ V hingga $+12$ V) dan batas jarak vs laju data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RS-485 hanya mendefinisikan lapisan fisik listrik diferensial seimbang; gangguan EMI luar menaikkan tegangan kabel A dan B bersamaan sehingga selisih $(V_A - V_B)$ di sisi penerima tetap utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis panjang kabel maksimum: 1200 m (4000 kaki) pada $\le 100$ kbps, atau hingga 10 Mbps pada jarak pendek ~12 m (40 kaki).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: derau $+4$ V masuk merata pada kabel A ($+5,5$ V) dan kabel B ($+4,0$ V); penerima tetap membaca selisih $5,5 - 4,0 = +1,5$ V (logika sah di atas ambang $0,2$ V). Latihan: mengapa kabel RS-485 wajib berupa pasangan terpilin (twisted pair)? Jawaban: agar medan magnet gangguan menginduksi kedua kawat dengan besaran yang sama sehingga saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol lapisan atas Modbus RTU secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan level tegangan dari Bab 2.D. Rujukan: TI SLLA272D (2021), Bagian 2 dan 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kabel A dan B dalam dua jalur kabel terpisah jauh sehingga common-mode rejection hilang.</p>
</details>
<details><summary><h3>B. Topologi half-duplex 2-kawat dan kendali arah DE/RE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas topologi half-duplex 2-kawat dan kendali arah DE/RE pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan puluhan node ke satu pasang kabel trunk serta mengatur giliran transmisi bebas tabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyatuan pin DE (Driver Enable) dan /RE (Receiver Enable) pada transceiver</li>
    <li>Jeda guard-time singkat setelah menerima sebelum mulai membalas</li>
    <li>Kewajiban menunggu flag `TC` UART sebelum menonaktifkan DE</li>
    <li>Bahaya bus contention bila dua node mengaktifkan DE bersamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada RS-485 half-duplex, hanya satu node yang boleh menyalakan driver (`DE = 1`) pada satu waktu; semua node lain wajib berada pada mode dengar (`DE = 0`, impedansi tinggi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik `DE = 1`. 2. Tunggu sebentar ($t_{\text{DE}} \approx 1\,\mu\text{s}$). 3. Kirim seluruh frame UART. 4. Tunggu flag **`TC`**. 5. Tarik `DE = 0`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 1 master dan 8 slave Modbus pada 19200 bps, jeda senyap antar frame 3,5 karakter adalah $3,5 \times 11 / 19200 \approx 2,0$ ms. Latihan: apa akibatnya jika satu slave macet dengan pin `DE` terkunci HIGH? Jawaban: seluruh komunikasi bus lumpuh karena driver tersebut mendominasi saluran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas RS-485 full-duplex 4-kawat.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan interupsi `TC` dari Bab 3.B. Rujukan: TI SLLA272D (2021), Bagian 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan pin DE segera setelah fungsi `UART_Send()` selesai memasukkan byte terakhir ke register TX.</p>
</details>
<details><summary><h3>C. Resistor terminasi 120 Ohm dan batasan panjang stub</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas resistor terminasi 120 Ohm dan batasan panjang stub pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pantulan sinyal di ujung kabel panjang serta menjaga cabang (stub) ke masing-masing node tetap pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan pemilihan resistor terminasi $120\,\Omega$ sesuai impedansi karakteristik kabel</li>
    <li>Pemasangan terminasi **hanya di kedua ujung utama trunk** (bukan di tiap node)</li>
    <li>Bahaya memasang terlalu banyak resistor $120\,\Omega$ secara paralel</li>
    <li>Batas maksimum panjang stub terhadap waktu naik driver</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor terminasi menyerap energi gelombang listrik di ujung saluran transmisi agar tidak memantul kembali dan merusak bentuk bit pada laju tinggi atau kabel panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang stub maksimum (pendekatan TI SLLA272D): $L_{\text{stub}} \le t_r \cdot v \cdot c / 10$, dengan $t_r$ waktu naik driver (10/90) dan $v \approx 0,78$ faktor kecepatan kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua resistor terminasi $120\,\Omega$ di kedua ujung kabel menghasilkan beban ekuivalen $60\,\Omega$; jika dipasang di 10 node sekaligus, bebannya turun menjadi $12\,\Omega$ sehingga driver kepanasan dan tegangan sinyal runtuh. Latihan: pada driver RS-485 dengan rise time 100 ns, berapa kira-kira panjang stub maksimum yang aman? Jawaban: sekitar $100\times 10^{-9} \times 0,78 \times 3\times 10^8 / 10 \approx 2,34$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis saluran transmisi parameter S.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata letak daisy-chain Bab 1.B. Rujukan: TI SLLA272D (2021), Bagian 5 dan 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor terminasi $120\,\Omega$ di setiap node tengah sepanjang jalur daisy-chain.</p>
</details>
<details><summary><h3>D. Fail-safe biasing saat seluruh driver idle (Hi-Z)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fail-safe biasing saat seluruh driver idle (Hi-Z) pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga bus RS-485 berada pada logika idle (HIGH) yang pasti saat tidak ada node yang sedang mentransmisikan data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa bus tanpa bias bernilai diferensial 0 V (zona tidak tentu)</li>
    <li>Pemasangan pull-up pada jalur A dan pull-down pada jalur B di satu titik</li>
    <li>Perhitungan resistor bias untuk menghasilkan margin $\ge 200$ mV</li>
    <li>Transceiver modern dengan fitur internal fail-safe receiver</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika seluruh node dalam mode dengar (Hi-Z), resistor terminasi menarik selisih $V_A - V_B$ ke 0 V yang berada di zona ambigu penerima ($-200$ mV s.d. $+200$ mV); resistor fail-safe bias memaksanya tetap di atas $+200$ mV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan dua terminasi paralel $R_{\text{eq}} = 60\,\Omega$ dan catu $V_{\text{CC}} = 5$ V, tegangan bias: $V_{AB} = V_{\text{CC}} \cdot R_{\text{eq}} / (2 R_{\text{bias}} + R_{\text{eq}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai $R_{\text{bias}} = 560\,\Omega$ (pull-up A ke 5 V, pull-down B ke GND) pada $R_{\text{eq}} = 60\,\Omega$ memberi $V_{AB} = 5 \times 60 / (1120 + 60) \approx 254$ mV (aman di atas $200$ mV). Latihan: mengapa satu set bias saja yang perlu dipasang di seluruh bus (biasanya di master)? Jawaban: agar pembebanan DC pada driver tidak berlebihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biasing aktif berbasis komparator.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah karakter sampah `0x00` atau `0xFF` palsu saat bus idle. Rujukan: TI SLLA272D (2021), Bagian 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jalur bus tanpa bias eksternal pada transceiver lawas sehingga muncul glitch FE saat idle.</p>
</details>
<details><summary><h3>E. Unit load, jumlah node maksimum, dan ground loop</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas unit load, jumlah node maksimum, dan ground loop pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitas jumlah node pada satu jaringan RS-485 serta menghindari arus loop ground antar panel gedung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian 1 Unit Load (UL) setara resistansi masukan $12\,\text{k}\Omega$</li>
    <li>Perbandingan transceiver 1 UL (32 node) vs 1/8 UL (256 node)</li>
    <li>Bahaya perbedaan potensial ground antar gedung yang jauh</li>
    <li>Penggunaan isolator galvanik dan resistor seri ground referensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar RS-485 dasar menjamin driver sanggup menggerakkan 32 unit load; transceiver modern berimpedansi tinggi (1/4 atau 1/8 UL) memperbanyak batas node tanpa repeater.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah node maksimum: $N_{\text{maks}} = 32 / \text{UL}_{\text{node}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai transceiver 1/8 UL memungkinkan hingga $32 / (1/8) = 256$ perangkat terhubung pada satu segmen trunk. Latihan: mengapa menghubungkan ground langsung dengan kabel tebal antar dua panel berjarak 200 m kadang berbahaya? Jawaban: karena perbedaan tegangan tanah dapat mengalirkan arus ground loop besar yang merusak transceiver dan menyuntikkan derau common-mode.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi petir bangunan luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan lapisan fisik UART/RS-485 sebelum masuk ke SPI (Bab 5). Rujukan: TI SLLA272D (2021), Bagian 2 dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur transceiver 1 UL dan mengabaikan batas beban total saat menghubungkan lebih dari 32 node.</p>
</details>
</details>
<details><summary><h2>Bab 5: Dasar SPI: Arsitektur 4-Kawat, Mode CPOL/CPHA, dan Chip Select</h2></summary>
<details><summary><h3>A. Topologi 4-kawat full-duplex (MOSI, MISO, SCK, CS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas topologi 4-kawat full-duplex (MOSI, MISO, SCK, CS) pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pertukaran byte serentak pada bus SPI dan peran masing-masing jalur sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran jalur SCK (clock dari master), MOSI (master ke slave), MISO (slave ke master), dan CS/NSS aktif-rendah</li>
    <li>Sifat full-duplex: setiap pulsa clock menggeser 1 bit keluar dan 1 bit masuk bersamaan</li>
    <li>Kebutuhan mengirim dummy byte (`0xFF` atau `0x00`) untuk membaca data dari slave</li>
    <li>Pelepasan jalur MISO ke kondisi Hi-Z ketika pin CS slave bernilai HIGH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPI (Serial Peripheral Interface) adalah bus sinkron 4-kawat berkecepatan tinggi berbasis shift register melingkar di antara satu master (controller) dan satu atau lebih slave (peripheral).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu kirim $N$ byte pada clock $f_{\text{SCK}}$: $T = (8 \cdot N) / f_{\text{SCK}}$ (belum termasuk jeda CS setup/hold).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca buffer 512 byte dari kartu SD atau Flash SPI pada clock 16 MHz memakan $512 \times 8 / (16\times 10^6) = 256\,\mu\text{s}$. Latihan: mengapa master tetap harus menulis byte kosong saat ingin membaca register sensor SPI? Jawaban: karena hanya master yang membangkitkan sinyal clock `SCK`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian QSPI atau Octo-SPI untuk eksekusi kode XIP.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan sensor dan memori SPI pada Bab 6 dan Bab 17. Rujukan: STMicroelectronics (2026), Bab 28 (SPI).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melepaskan jalur MISO (chip select tetap LOW) sehingga dua slave saling bertabrakan.</p>
</details>
<details><summary><h3>B. Empat mode clock SPI: CPOL dan CPHA (Mode 0 sampai 3)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas empat mode clock SPI: CPOL dan CPHA (Mode 0 sampai 3) pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan polaritas dan fasa clock antara master dan datasheet slave agar bit tidak terbaca geser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti `CPOL = 0` (idle LOW) dan `CPOL = 1` (idle HIGH)</li>
    <li>Arti `CPHA = 0` (cuplik tepi pertama) dan `CPHA = 1` (cuplik tepi kedua)</li>
    <li>Ringkasan Mode 0 (0,0), Mode 1 (0,1), Mode 2 (1,0), dan Mode 3 (1,1)</li>
    <li>Gejala salah mode: seluruh byte terbaca geser 1 bit atau acak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CPOL menentukan tingkat tegangan SCK saat bus idle, sedangkan CPHA menentukan apakah data dicuplik (sample) pada transisi clock pertama atau kedua dalam setiap siklus bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mode 0: idle LOW, sample rising, shift falling. Mode 1: idle LOW, sample falling. Mode 2: idle HIGH, sample falling. Mode 3: idle HIGH, sample rising.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mayoritas sensor gerak dan memori Flash mendukung Mode 0 dan Mode 3; jika master diset Mode 1 saat slave berada di Mode 0, tepi baca jatuh tepat saat data berubah sehingga byte `0xA5` terbaca meleset. Latihan: pada Mode 3, di tepi clock mana data dicuplik oleh penerima? Jawaban: pada tepi naik (rising edge), dengan clock idle HIGH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas timing setup/hold tingkat nanodetik di dalam silikon.</p>
  <h4>Keterkaitan</h4>
  <p>Selalu diverifikasi menggunakan logic analyzer (Bab 1.F). Rujukan: STMicroelectronics (2026), Bab 28.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah baud rate SPI secara acak untuk memperbaiki data rusak padahal masalahnya adalah ketidakcocokan CPOL/CPHA.</p>
</details>
<details><summary><h3>C. Manajemen multi-slave: CS terpisah vs daisy-chain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas manajemen multi-slave: CS terpisah vs daisy-chain pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode pengalamatan perangkat SPI berdasarkan ketersediaan pin GPIO dan dukungan perangkat keras slave.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi paralel SCK/MOSI/MISO dengan 1 pin GPIO CS khusus per slave</li>
    <li>Kebutuhan memastikan tepat satu pin CS bernilai LOW pada satu waktu</li>
    <li>Konfigurasi daisy-chain (MISO slave 1 masuk MOSI slave 2) untuk menghemat pin</li>
    <li>Waktu tunda $t_{\text{CS}}$ sebelum clock pertama dan setelah clock terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPI tidak memiliki alamat perangkat di dalam aliran data; sebagai gantinya, pin aktif-rendah CS (Chip Select) memilih slave yang aktif. Beberapa slave seperti shift register 74HC595 atau LED driver dapat dirangkai daisy-chain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah pin GPIO untuk $K$ slave terpisah: $3 + K$. Pada daisy-chain: cukup 4 pin untuk berapapun jumlah slave.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghubungkan 5 sensor SPI dengan CS independen memakai $3 + 5 = 8$ pin; memakai rantai daisy-chain 5 buah 74HC595 hanya membutuhkan 4 pin tetapi menggeser $5 \times 8 = 40$ bit per pembaruan. Latihan: bolehkah dua pin CS ditarik LOW bersamaan ketika membaca dua sensor? Jawaban: tidak, karena kedua sensor akan mendorong jalur MISO bersamaan (bus contention).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas decoder alamat eksternal 3-to-8 (74HC138).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tabrakan bus saat membangun sistem multi-sensor (Bab 17). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor pull-down pada pin CS sehingga seluruh slave aktif serentak saat mikrokontroler reset.</p>
</details>
<details><summary><h3>D. Kecepatan clock SPI, kapasitansi jalur, dan resistor seri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kecepatan clock SPI, kapasitansi jalur, dan resistor seri pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan frekuensi clock maksimum yang aman berdasarkan panjang jalur PCB dan batas waktu respons slave.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas frekuensi dari datasheet slave ($f_{\text{SCK,maks}}$)</li>
    <li>Pembatasan kecepatan akibat panjang kabel jumper atau breadboard</li>
    <li>Pemasangan resistor seri peredam ($22\text{--}47\,\Omega$) dekat pengirim untuk menekan dering</li>
    <li>Pengaruh slew rate tinggi terhadap crosstalk MOSI-SCK</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun mikrokontroler sanggup membangkitkan clock SPI 42 MHz, kapasitansi parasit kabel dan pantulan pada jalur panjang akan merusak tepi pulsa bila tidak dibatasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas waktu rambat pulang-pergi harus lebih kecil dari setengah periode clock: $t_{\text{pd,roundtrip}} + t_{\text{slave,out}} + t_{\text{setup}} < 1 / (2 f_{\text{SCK}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor memiliki waktu keluaran $t_{\text{slave}} = 40$ ns dan MCU butuh $t_{\text{setup}} = 10$ ns; tanpa kabel panjang pun periode setengah clock harus $> 50$ ns sehingga $f_{\text{SCK,maks}} < 10$ MHz. Latihan: mengapa kabel jumper 20 cm sering gagal di 20 MHz tetapi lancar di 1 MHz? Jawaban: karena induktansi dan kapasitansi jumper memicu pantulan dan keterlambatan tepi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan impedansi microstrip 50 Ohm.</p>
  <h4>Keterkaitan</h4>
  <p>Dipertimbangkan saat menyambung LCD atau SD card (Bab 6). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menguji protokol SPI baru pada clock tertinggi 42 MHz di atas breadboard.</p>
</details>
<details><summary><h3>E. Kendali software NSS vs hardware NSS pada STM32</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kendali software NSS vs hardware NSS pada STM32 pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa kendali pin CS secara perangkat lunak (software NSS) jauh lebih fleksibel untuk transaksi multi-byte.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan hardware NSS otomatis pada transaksi burst multi-byte</li>
    <li>Pengaturan `SSM = 1` dan `SSI = 1` agar mode Master tidak jatuh ke Fault (`MODF`)</li>
    <li>Pengendalian CS atomik memakai register `BSRR` sebelum dan sesudah transfer</li>
    <li>Penambahan jeda singkat sebelum melepas CS saat register TX selesai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengendalikan pin CS secara perangkat lunak memberi kendali penuh bagi driver untuk menahan CS tetap LOW selama rangkaian perintah + alamat + data multi-byte berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik CS LOW via `BSRR`. 2. Lakukan transfer seluruh byte. 3. Tunggu flag `TXE = 1` dan **`BSY = 0`**. 4. Tarik CS HIGH via `BSRR`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca memori Flash `0x03 [A23..A16] [A15..A8] [A7..A0] [DATA...]` wajib menahan CS LOW selama seluruh 4 byte header ditambah seluruh byte data. Latihan: apa yang terjadi jika CS dilepas saat flag `BSY` masih bernilai 1? Jawaban: bit terakhir pada byte penutup terpotong sebelum selesai digeser keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode multi-master SPI.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola baku pada driver Bab 6 dan Bab 17. Rujukan: STMicroelectronics (2026), Bab 28.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyetel `SSI = 1` ketika `SSM = 1` sehingga periferal SPI mendadak berpindah ke mode Slave.</p>
</details>
</details>
<details><summary><h2>Bab 6: SPI Produksi: Transaksi Register, DMA, dan Kasus Nyata</h2></summary>
<details><summary><h3>A. Pola transaksi baca/tulis register sensor (bit R/W dan burst)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pola transaksi baca/tulis register sensor (bit R/W dan burst) pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca banyak sumbu sensor (misal akselerometer X, Y, Z) secara efisien dalam satu penahanan chip select.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi bit MSB pada byte alamat untuk menandai Read (`1`) atau Write (`0`)</li>
    <li>Mode auto-increment alamat saat membaca 6 byte berturut-turut</li>
    <li>Penjaminan konsistensi waktu antar sumbu (simultaneous snapshot)</li>
    <li>Pemakaian nilai return error apabila nilai `WHO_AM_I` tidak sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transaksi burst menahan CS tetap LOW setelah mengirim alamat register awal sehingga sensor otomatis mengirimkan register berurutan (X_L, X_H, Y_L, Y_H, Z_L, Z_H) tanpa jeda perintah berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Byte perintah baca: `cmd = reg_addr | 0x80` (ditambah flag auto-increment sesuai datasheet sensor).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca 6 byte akselerometer pada clock 4 MHz lewat burst hanya mengirim $7 \times 8 = 56$ pulsa clock ($14\,\mu\text{s}$), jauh lebih cepat dibanding 6 transaksi terpisah ($96$ pulsa + 6 jeda CS). Latihan: mengapa membaca register identitas `WHO_AM_I` saat boot sangat disarankan? Jawaban: untuk memastikan kabel fisik, mode CPOL/CPHA, dan catu daya sensor berfungsi sebelum membaca data gerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fusi data sensor IMU (kalman/madgwick).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan burst transfer pada Studi Kasus 2 (Bab 17). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan `WHO_AM_I` sehingga kode membaca deretan `0x00` atau `0xFF` seolah sensor valid.</p>
</details>
<details><summary><h3>B. Transfer SPI berkecepatan tinggi menggunakan DMA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas transfer SPI berkecepatan tinggi menggunakan DMA pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengirim ribuan piksel layar atau blok data Flash tanpa menahan CPU dengan pasangan DMA TX dan RX.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan DMA TX (dan opsional RX) yang tersinkronisasi</li>
    <li>Pengaturan `MINC = 1` untuk buffer memori dan `PINC = 0` untuk register `DR`</li>
    <li>Menguras sisa byte dengan memeriksa flag `BSY = 0` di akhir transfer</li>
    <li>Penggunaan mode TX-only dengan dummy buffer untuk mengisi warna layar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPI dengan DMA memungkinkan pembaruan bingkai layar warna atau penulisan halaman Flash berlangsung di latar belakang sementara CPU memproses algoritma kendali mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu kirim frame layar 320x240 piksel (16-bit/piksel = 153600 byte) pada SPI 21 MHz: $153600 \times 8 / (21\times 10^6) \approx 58,5$ ms ($\approx 17$ fps maksimum).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mengisi blok layar dengan satu warna tunggal, DMA TX dapat mematikan `MINC` (`MINC = 0`) sehingga mengirim satu variabel 16-bit berulang kali tanpa menghabiskan RAM sebesar ukuran frame. Latihan: mengapa DMA RX tetap perlu dijalankan saat membaca memori Flash meski kita tidak peduli byte yang dikirim keluar? Jawaban: karena kita harus mengirim dummy byte lewat jalur TX agar SCK tetap berdetak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akselerator grafis DMA2D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep DMA Buku 61 Bab 12.A. Rujukan: STMicroelectronics (2026), Bab 28.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik pin CS HIGH di dalam ISR DMA TX Transfer Complete padahal byte terakhir masih berada di shift register (`BSY = 1`).</p>
</details>
<details><summary><h3>C. Antarmuka memori eksternal Flash NOR SPI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas antarmuka memori eksternal Flash NOR SPI pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami siklus hapus halaman (sector erase), pemrograman halaman (page program), dan polling bit `WIP`.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat memori Flash: hanya dapat mengubah bit dari `1` ke `0` saat menulis</li>
    <li>Kebutuhan perintah `Write Enable (0x06)` sebelum menulis atau menghapus</li>
    <li>Batas ukuran halaman tulis (umumnya 256 byte) dan efek wrap-around</li>
    <li>Menunggu bit sibuk `WIP` (Write In Progress) lewat register status</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Flash NOR SPI menyimpan data log secara non-volatil, tetapi penulisan harus dilakukan per halaman 256 byte pada sektor yang sudah dihapus (`0xFF`) terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirim `WREN (0x06)`. 2. Kirim `PAGE_PROGRAM (0x02)` + 3 byte alamat + maks 256 byte data. 3. Poll status register `0x05` hingga bit `WIP == 0`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis 260 byte dimulai dari alamat awal halaman `0x000100` tanpa memecah menjadi dua transaksi menyebabkan 4 byte terakhir menimpa kembali alamat `0x000100` (wrap-around). Latihan: berapa lama kira-kira operasi penghapusan sektor 4 KB dibanding penulisan 1 byte? Jawaban: hapus sektor memakan puluhan milidetik, jauh lebih lama daripada penulisan halaman (~1-3 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem file littlefs atau wear-leveling.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penyimpanan log sensor pada Bab 17. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang ke alamat Flash yang sama tanpa menghapus sektor terlebih dahulu.</p>
</details>
<details><summary><h3>D. Berbagi satu bus SPI antara perangkat cepat dan lambat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas berbagi satu bus SPI antara perangkat cepat dan lambat pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengganti baud rate atau mode CPOL/CPHA secara aman ketika layar cepat dan sensor lambat berada di bus yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan bahwa tidak ada transfer aktif (`BSY == 0`) sebelum ubah konfigurasi</li>
    <li>Penyimpanan konfigurasi per perangkat di struct driver</li>
    <li>Risiko kecepatan terlalu tinggi membuat kartu SD atau sensor gagal merespons</li>
    <li>Kapan memisahkan ke periferal SPI2/SPI3 kedua lebih baik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu periferal SPI dapat melayani beberapa perangkat berbeda spesifikasi asalkan driver mengonfigurasi ulang prescaler dan CPOL/CPHA saat bus benar-benar idle dan seluruh CS berstatus HIGH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua pin CS HIGH dan `BSY == 0`. 2. Kunci akses bus (mutex/flag sibuk). 3. Set mode & prescaler perangkat tujuan. 4. Jalankan transaksi. 5. Lepas kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kartu SD wajib diinisialisasi pada clock $\le 400$ kHz lalu dapat dinaikkan ke 20 MHz, sementara sensor suhu maksimal hanya 4 MHz; driver wajib menurunkan prescaler saat memilih CS sensor suhu. Latihan: mengapa berbahaya mengubah `CPOL` saat pin CS perangkat lain masih LOW? Jawaban: karena perubahan level idle SCK terbaca sebagai pulsa clock palsu oleh slave.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen mutex RTOS tingkat lanjut (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kestabilan bus gabungan pada Bab 17. Rujukan: STMicroelectronics (2026), Bab 28.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodifikasi register `CR1` (CPOL/CPHA) ketika pin CS perangkat masih aktif LOW.</p>
</details>
<details><summary><h3>E. Diagnostik kegagalan SPI: MISO mengambang dan salah mode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas diagnostik kegagalan SPI: MISO mengambang dan salah mode pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan gejala klasik kabel terbalik, CS tidak turun, clock terlalu cepat, dan salah CPOL/CPHA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan konstan `0xFF` (MISO tertarik tinggi/mengambang) atau `0x00` (hubung ke GND)</li>
    <li>Pembacaan bergeser 1 bit akibat salah CPHA</li>
    <li>Uji loopback lokal (menghubungkan MOSI langsung ke MISO)</li>
    <li>Pemeriksaan urutan bit MSB-first vs LSB-first</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji loopback (shorting MOSI ke MISO) adalah cara tercepat membuktikan konfigurasi periferal SPI mikrokontroler dan clock internal benar sebelum menyambungkan chip slave.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lepas slave dan hubungkan MOSI ke MISO. 2. Kirim pola `0xA5, 0x5A, 0x3C`. 3. Jika byte yang kembali identik, masalah dipastikan berada di pengkabelan, CS, daya slave, atau mode CPOL/CPHA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat membaca `WHO_AM_I` selalu mendapat `0x00`, pemeriksaan menunjukkan pin MOSI dan MISO tertukar atau catu daya sensor belum menyala. Saat mendapat `0xFF`, umumnya CS tidak turun atau jalur MISO putus. Latihan: apa makna jika loopback internal berhasil tetapi sensor mengembalikan byte yang selalu tergeser setengah? Jawaban: ketidaksesuaian pengaturan `CPHA` antara master dan slave.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian TDR kabel panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan SPI sebelum masuk ke protokol I2C (Bab 7). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC sensor tanpa melakukan uji loopback MOSI-MISO atau memeriksa sinyal CS di logic analyzer.</p>
</details>
</details>
<details><summary><h2>Bab 7: Dasar I2C: Lapisan Fisik Open-Drain dan Resistor Pull-Up</h2></summary>
<details><summary><h3>A. Arsitektur 2-kawat open-drain (SDA dan SCL) serta wired-AND</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur 2-kawat open-drain (SDA dan SCL) serta wired-AND pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa bus I2C mampu menghubungkan banyak master dan slave hanya dengan dua jalur kabel tanpa risiko hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur keluaran open-drain pada kedua jalur SDA dan SCL</li>
    <li>Kemampuan perangkat hanya menarik ke LOW (0) atau melepas ke Hi-Z (1)</li>
    <li>Fungsi logika wired-AND bagi arbitrasi dan clock stretching</li>
    <li>Kebutuhan mutlak resistor pull-up eksternal ke rel $V_{\text{DD}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai spesifikasi resmi NXP UM10204, kedua jalur SDA (data) dan SCL (clock) adalah jalur open-drain yang diikat ke rel catu positif melalui resistor pull-up; jalur hanya bernilai HIGH apabila seluruh perangkat melepaskannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada hubung singkat walau dua perangkat aktif bersamaan: jika perangkat A mengirim `0` dan perangkat B mengirim `1`, hasil fisik di bus adalah `0`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor 1 menarik jalur SDA ke GND untuk mengirim ACK (`0`) saat master melepas SDA ke Hi-Z, tegangan jalur menjadi LOW tanpa konflik arus. Latihan: mengapa resistor pull-up internal MCU (30-50 kOhm) umumnya tidak cukup untuk I2C 400 kHz? Jawaban: karena nilai resistansinya terlalu besar sehingga waktu naik sinyal RC menjadi terlalu lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode Ultra-Fast (UFm) push-pull 5 MHz.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep open-drain dari Buku 61 Bab 2.C. Rujukan: NXP UM10204 (2021), Bagian 3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonfigurasi pin SDA dan SCL dalam mode push-pull yang memicu hubung singkat saat slave mengirim ACK.</p>
</details>
<details><summary><h3>B. Perhitungan nilai resistor pull-up ($R_{p,\text{min}}$ dan $R_{p,\text{maks}}$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perhitungan nilai resistor pull-up ($R_{p,\text{min}}$ dan $R_{p,\text{maks}}$) pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rentang nilai resistor pull-up yang sah berdasarkan kapasitansi bus $C_b$, tegangan $V_{\text{DD}}$, dan mode kecepatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah $R_{p,\text{min}}$ agar arus sink tidak melampaui 3 mA (pada Sm/Fm)</li>
    <li>Batas atas $R_{p,\text{maks}}$ agar waktu naik $t_r$ memenuhi spesifikasi mode</li>
    <li>Batas kapasitansi total bus ($400$ pF untuk Sm/Fm)</li>
    <li>Pemilihan nilai praktis ($4,7\,\text{k}\Omega$ untuk 100 kHz, $2,2\,\text{k}\Omega$ untuk 400 kHz)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor pull-up terlalu kecil membuat transistor sink gagal mencapai tegangan LOW yang sah ($V_{\text{OL}} \le 0,4$ V), sedangkan terlalu besar membuat sudut gelombang sinyal membulat sehingga gagal memenuhi timing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_{p,\text{min}} = (V_{\text{DD}} - V_{\text{OL,maks}}) / I_{\text{OL}}$; $R_{p,\text{maks}} = t_r / (0,8473 \cdot C_b)$. (Untuk Sm: $t_r \le 1000$ ns; Fm: $t_r \le 300$ ns; Fm+: $t_r \le 120$ ns).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bus 3,3 V Fast Mode (400 kHz, $t_r \le 300$ ns) dengan $C_b = 100$ pF, $V_{\text{OL}} = 0,4$ V, dan $I_{\text{OL}} = 3$ mA: $R_{p,\text{min}} = (3,3 - 0,4)/0,003 = 967\,\Omega$ dan $R_{p,\text{maks}} = 300\times 10^{-9} / (0,8473 \times 100\times 10^{-12}) \approx 3,54\,\text{k}\Omega$. Pilihan standar yang aman adalah $2,2\,\text{k}\Omega$. Latihan: apa yang terjadi jika 5 modul breakout I2C masing-masing sudah membawa pull-up $4,7\,\text{k}\Omega$? Jawaban: nilai paralelnya turun menjadi $4,7/5 = 0,94\,\text{k}\Omega$, mendekati atau melanggar batas arus sink 3 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sumber arus aktif (current source pull-up).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat fisik utama sebelum menguji mode 100/400 kHz/1 MHz (Bab 8). Rujukan: NXP UM10204 (2021), Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resistor pull-up bawaan pada modul sensor breakout yang terpasang paralel.</p>
</details>
<details><summary><h3>C. Kondisi START, STOP, Repeated START, dan pengalamatan 7-bit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kondisi START, STOP, Repeated START, dan pengalamatan 7-bit pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan transisi data biasa dari penanda batas transaksi serta memahami pengemasan byte alamat 7-bit + bit R/W.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan keabsahan data: SDA hanya boleh berubah saat SCL LOW</li>
    <li>START (S): SDA turun HIGH ke LOW saat SCL HIGH</li>
    <li>STOP (P): SDA naik LOW ke HIGH saat SCL HIGH</li>
    <li>Repeated START (Sr): memulai transaksi baru tanpa melepas bus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi START dan STOP adalah satu-satunya momen di mana jalur SDA diperbolehkan berubah selagi SCL bernilai HIGH. Alamat 7-bit digeser kiri 1 bit dan digabung dengan bit R/W pada posisi LSB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Byte alamat di bus: `addr_w = (addr7 << 1) | 0` (tulis); `addr_r = (addr7 << 1) | 1` (baca).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor dengan alamat 7-bit `0x68` (misal IMU MPU-6050) dikirim sebagai `0xD0` saat menulis alamat register dan `0xD1` saat membaca data. Latihan: mengapa Repeated START (`Sr`) dipakai saat membaca register sensor? Jawaban: agar master tidak melepas kepemilikan bus kepada master lain di antara perintah tulis alamat register dan baca isinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengalamatan 10-bit yang jarang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan membaca hasil logic analyzer pada Bab 1.F dan Bab 8. Rujukan: NXP UM10204 (2021), Bagian 3.1.4-3.1.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan alamat 8-bit (`0xD0`) ke API pustaka yang mengharapkan alamat 7-bit (`0x68`).</p>
</details>
<details><summary><h3>D. Mekanisme ACK dan NACK pada bit ke-9</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mekanisme ACK dan NACK pada bit ke-9 pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran bit konfirmasi ke-9 pada setiap byte yang dikirim baik oleh master maupun slave.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengirim melepas SDA ke Hi-Z pada pulsa clock ke-9</li>
    <li>ACK: penerima menarik SDA LOW (`0`); NACK: penerima membiarkan SDA HIGH (`1`)</li>
    <li>Penggunaan NACK oleh master untuk mengakhiri pembacaan byte terakhir</li>
    <li>Penyebab NACK tak terduga: alamat salah, sensor mati, atau sedang sibuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap byte I2C terdiri atas 8 bit data MSB-first ditambah 1 bit ACK/NACK dari penerima sehingga total satu transfer byte memerlukan 9 siklus pulsa SCL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu satu byte penuh termasuk ACK pada clock $f_{\text{SCL}}$: $T_{\text{byte}} = 9 / f_{\text{SCL}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca 6 byte data sensor setelah 3 byte overhead alamat/register ($9$ byte total) pada 100 kHz memakan minimal $9 \times 9 / 100000 = 810\,\mu\text{s}$ ditambah waktu START/STOP. Latihan: mengapa master wajib mengirim NACK tepat sebelum STOP pada byte terakhir yang dibacanya? Jawaban: agar slave segera melepaskan jalur SDA sehingga master bisa membuat kondisi STOP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format pesan SMBus PEC.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penanganan error timeout dan retry pada Bab 9. Rujukan: NXP UM10204 (2021), Bagian 3.1.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengirim NACK di akhir pembacaan sehingga slave terus menahan SDA LOW dan mengacaukan kondisi STOP.</p>
</details>
<details><summary><h3>E. Timing setup, hold, dan waktu jatuh sinyal ($t_{\text{HD;DAT}}, t_{\text{SU;DAT}}, t_f$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas timing setup, hold, dan waktu jatuh sinyal ($t_{\text{HD;DAT}}, t_{\text{SU;DAT}}, t_f$) pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada pelanggaran pewaktuan data terhadap tepi clock pada desain PCB cepat atau kabel panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti waktu setup ($t_{\text{SU;DAT}}$) sebelum SCL naik dan waktu hold ($t_{\text{HD;DAT}}$) setelah SCL turun</li>
    <li>Bahaya tepi jatuh terlalu curam atau terlalu lambat terhadap glitch</li>
    <li>Penerapan filter glitch internal pada periferal I2C modern</li>
    <li>Verifikasi margin timing pada osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi timing NXP UM10204 menetapkan jarak waktu minimum agar data SDA sudah stabil sebelum tepi naik SCL dan bertahan stabil sesudah tepi turun SCL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Fast Mode (400 kHz): $t_{\text{LOW}} \ge 1,3\,\mu\text{s}$, $t_{\text{HIGH}} \ge 0,6\,\mu\text{s}$, $t_{\text{SU;DAT}} \ge 100$ ns.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kapasitansi kabel memperpanjang $t_r$ dari 150 ns menjadi 450 ns pada 400 kHz, periode HIGH efektif menyusut di bawah batas $0,6\,\mu\text{s}$ sehingga slave mulai gagal membaca bit. Latihan: mengapa resistor seri kecil ($22\,\Omega$) kadang membantu pada jalur I2C cepat? Jawaban: untuk meredam dering (overshoot/undershoot) tanpa memperlambat waktu naik secara berlebihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi IBIS saluran transmisi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan $R_p$ pada Bab 7.B. Rujukan: NXP UM10204 (2021), Tabel 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji I2C hanya pada satu papan suhu ruang tanpa memastikan margin timing $t_r$ dan $t_{\text{HIGH}}$.</p>
</details>
</details>
<details><summary><h2>Bab 8: I2C Lanjut: Mode Kecepatan, Clock Stretching, dan Arbitrasi</h2></summary>
<details><summary><h3>A. Perbandingan Standard Mode, Fast Mode, dan Fast Mode Plus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perbandingan Standard Mode, Fast Mode, dan Fast Mode Plus pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode kecepatan I2C sesuai kebutuhan laju data, arus sink perangkat, dan panjang jalur PCB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standard Mode (Sm): hingga 100 kbit/s, $t_r \le 1000$ ns, $I_{\text{OL}} = 3$ mA</li>
    <li>Fast Mode (Fm): hingga 400 kbit/s, $t_r \le 300$ ns, $I_{\text{OL}} = 3$ mA</li>
    <li>Fast Mode Plus (Fm+): hingga 1 Mbit/s, $t_r \le 120$ ns, $I_{\text{OL}} = 20$ mA</li>
    <li>Syarat seluruh perangkat di satu bus kompatibel terhadap mode tertinggi yang dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi NXP UM10204 Rev. 7.0 mendefinisikan batas kecepatan dan kekuatan driver yang makin ketat dari Sm ke Fm+, termasuk kemampuan sink 20 mA pada Fm+ untuk kapasitansi hingga 550 pF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju byte mentah (9 bit/byte): Sm $\le 11,1$ kB/s, Fm $\le 44,4$ kB/s, Fm+ $\le 111,1$ kB/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca IMU 6-axis (14 byte per sampel) pada laju 1 kHz memerlukan $14$ kB/s (ditambah overhead ~18 kB/s), sehingga Standard Mode 100 kHz tidak cukup dan bus wajib dinaikkan ke Fast Mode 400 kHz. Latihan: bolehkah memakai kecepatan 1 MHz (Fm+) jika ada satu EEPROM lawas di bus yang hanya mendukung 400 kHz? Jawaban: tidak, kecepatan bus harus mengikuti perangkat terlambat kecuali memakai multiplexer I2C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas High-Speed Mode (3,4 Mbit/s).</p>
  <h4>Keterkaitan</h4>
  <p>Berlandaskan hitungan pull-up pada Bab 7.B. Rujukan: NXP UM10204 (2021), Tabel 1 dan Bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan ke 400 kHz tanpa mengecilkan nilai resistor pull-up dari $10\,\text{k}\Omega$.</p>
</details>
<details><summary><h3>B. Clock stretching oleh slave dan pengaruhnya terhadap timeout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas clock stretching oleh slave dan pengaruhnya terhadap timeout pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana slave lambat menahan jalur SCL LOW untuk meminta jeda pemrosesan serta risiko menggantung bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme slave menarik SCL LOW setelah selesai menerima byte</li>
    <li>Kewajiban master menunggu SCL benar-benar HIGH sebelum menghitung pulsa berikutnya</li>
    <li>Perbedaan antara jeda wajar (milidetik) dan kegagalan bus macet</li>
    <li>Keterbatasan implementasi bit-bang I2C yang mengabaikan clock stretching</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clock stretching adalah mekanisme aliran terkendali bawaan I2C di mana perangkat slave menahan jalur SCL tetap LOW untuk memperlambat laju transfer ketika belum siap mengirim byte berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Master melepas SCL ke Hi-Z. 2. Master membaca balik pin SCL. 3. Selama masih terbaca LOW (dengan batas timeout), master menunggu tanpa melanjutkan clock.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mikrokontroler slave yang perlu mengambil sampel ADC 12-bit menahan SCL LOW selama $20\,\mu\text{s}$ sebelum mengeluarkan byte hasil. Latihan: mengapa bit-bang I2C sederhana yang tidak membaca balik pin SCL gagal saat berbicara dengan sensor yang memakai clock stretching? Jawaban: karena master menganggap sinyal sudah HIGH dan menggeser bit sebelum slave siap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas timeout wajib SMBus 35 ms.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemulihan bus macet di Bab 8.D. Rujukan: NXP UM10204 (2021), Bagian 3.1.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel timeout transaksi terlalu sempit ($50\,\mu\text{s}$) untuk sensor suhu yang membutuhkan clock stretching beberapa milidetik.</p>
</details>
<details><summary><h3>C. Arbitrasi multi-master berbasis wired-AND tanpa kehilangan data</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arbitrasi multi-master berbasis wired-AND tanpa kehilangan data pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui cara dua master yang mulai bicara bersamaan menentukan pemenang tanpa merusak paket pemenang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengiriman bit serentak dan perbandingan nilai tulis vs nilai aktual bus</li>
    <li>Master pertama yang menulis `1` tetapi membaca `0` langsung mundur menjadi slave</li>
    <li>Keunggulan arbitrasi non-destruktif: data master pemenang tetap utuh</li>
    <li>Kebutuhan sinkronisasi clock antar dua master</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arbitrasi I2C memanfaatkan sifat wired-AND: setiap master memantau jalur SDA saat mengirim; begitu satu master mendeteksi `0` padahal ia melepas `1`, ia segera menghentikan transmisi dan menunggu kondisi STOP berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritas alami: alamat atau data dengan nilai biner yang lebih dulu mengandung bit `0` memenangkan arbitrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Master A mengirim alamat `0x50` (`1010000`) dan Master B mengirim `0x52` (`1010010`). Pada bit ke-6, Master A mengirim `0` dan Master B melepas `1`; bus menjadi `0`, sehingga Master B mundur sementara transaksi Master A berjalan utuh. Latihan: apa kelemahan jika salah satu master memakai pin push-pull? Jawaban: arbitrasi gagal dan terjadi hubung singkat listrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol manajemen bus redundan multi-master kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan sifat open-drain pada Bab 7.A. Rujukan: NXP UM10204 (2021), Bagian 3.1.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tabrakan dua master pada I2C merusak kedua paket sehingga keduanya harus mengulang.</p>
</details>
<details><summary><h3>D. Prosedur pemulihan bus I2C macet (bus hang recovery)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prosedur pemulihan bus I2C macet (bus hang recovery) pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membebaskan jalur SDA yang terkunci LOW ketika mikrokontroler reset mendadak di tengah pembacaan byte dari slave.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab SDA terkunci: slave masih menunggu sisa pulsa clock untuk mengirim bit `0`</li>
    <li>Prosedur standar 9 pulsa clock manual pada SCL diikuti kondisi STOP</li>
    <li>Penerapan toggle GPIO sementara sebelum periferal I2C diaktifkan ulang</li>
    <li>Pemanfaatan pin reset perangkat keras slave atau sakelar daya MOSFET</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus macet (stuck bus) terjadi saat master reset tepat ketika slave sedang menarik SDA LOW. Karena slave tidak punya sinyal reset otomatis dari bus, master wajib mengirimkan pulsa clock pemulihan agar slave melepas SDA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekonfigurasi sementara pin SCL sebagai GPIO open-drain. 2. Kirim hingga 9 pulsa clock (sekitar 100 kHz) sampai SDA terbaca HIGH. 3. Buat kondisi STOP manual (SDA naik saat SCL HIGH). 4. Aktifkan kembali periferal I2C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika MCU mengalami watchdog reset pada bit ke-3 dari byte `0x00` yang sedang dikirim EEPROM, EEPROM menahan SDA LOW selamanya hingga master mengirimkan 6 hingga 9 pulsa SCL manual. Latihan: kapan satu-satunya cara pulih adalah mematikan dan menyalakan daya slave (power cycle)? Jawaban: ketika state machine internal slave rusak sehingga SCL atau SDA terkunci permanen meski sudah diberi 9 pulsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas chip I2C bus isolator otomatis dengan timeout.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur wajib inisialisasi driver I2C di Bab 17. Rujukan: NXP UM10204 (2021), Bagian 3.1.16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mereset register periferal I2C internal MCU tanpa membangkitkan pulsa clock pemulihan untuk slave.</p>
</details>
<details><summary><h3>E. Pemindai alamat I2C (bus scanner) dan penanganan konflik alamat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemindai alamat I2C (bus scanner) dan penanganan konflik alamat pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi daftar perangkat terhubung saat boot serta menyelesaikan benturan dua sensor ber-alamat identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindaian alamat 7-bit valid (`0x08` hingga `0x77`) menggunakan frame tulis kosong</li>
    <li>Pengecualian alamat cadangan sesuai spesifikasi NXP</li>
    <li>Solusi konflik alamat: pin strap `ADDR`, varian chip berbeda, atau I2C mux (TCA9548A)</li>
    <li>Pencatatan hasil scan ke konsol UART saat diagnosa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I2C scanner mengirim permintaan alamat ke setiap slot valid lalu mencatat alamat mana yang membalas ACK; sangat efektif memastikan sensor baru tersambung baik secara fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Loop `addr` dari `0x08` sampai `0x77`. 2. Kirim `START + (addr<<1) + STOP`. 3. Jika mendapat ACK, catat `addr` dalam daftar perangkat aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dua sensor tekanan BMP280 sama-sama memakai alamat default `0x76`, sambungkan pin `SDO` sensor kedua ke VDD sehingga alamatnya berpindah ke `0x77`. Latihan: berapa total alamat 7-bit yang tersedia secara teori vs yang tidak dicadangkan untuk pemakaian umum? Jawaban: 128 total (0-127), dengan rentang umum 0x08 hingga 0x77 (112 alamat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Dynamic Address Assignment pada I3C.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada tahap commissioning Bab 17. Rujukan: NXP UM10204 (2021), Bagian 3.1.12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghubungkan pin alamat (`A0/A1/ADDR`) sehingga pin mengambang dan alamat sensor berubah acak.</p>
</details>
</details>
<details><summary><h2>Bab 9: I2C Produksi: Driver Non-Blocking, DMA, dan EEPROM</h2></summary>
<details><summary><h3>A. Pengambilan data sensor I2C berbasis state machine dan DMA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengambilan data sensor I2C berbasis state machine dan DMA pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membebaskan CPU dari loop tunggu saat membaca sensor I2C multi-byte secara berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan pemanggilan `HAL_I2C_Mem_Read()` blocking selama ratusan mikrodetik</li>
    <li>Penggunaan interupsi event/error atau DMA RX untuk transfer payload</li>
    <li>Pemisahan logika permintaan baca dan pengolahan hasil</li>
    <li>Penanganan bendera sibuk (`HAL_BUSY`) secara aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Driver I2C non-blocking memulai transaksi lalu langsung kembali ke loop utama; data diolah begitu interupsi selesai transfer (`RxCplt`) terpicu sehingga siklus kendali mesin tidak tersendat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek status bus `IDLE`. 2. Mulai baca DMA $N$ byte. 3. Set state `I2C_READING`. 4. Di callback selesai, parse data dan kembali ke `I2C_IDLE`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca IMU 14 byte pada 100 kHz secara blocking menahan CPU selama $1,6$ ms; dengan DMA/interupsi, CPU hanya terpakai $<20\,\mu\text{s}$ untuk setup dan callback. Latihan: mengapa memanggil `I2C_Read` baru di dalam main sebelum transaksi lama selesai mengembalikan `BUSY`? Jawaban: karena periferal hanya mampu menangani satu transaksi aktif pada satu waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver berbasis FreeRTOS queue (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan pola non-blocking UART (Bab 3.B) dan SPI (Bab 6.B). Rujukan: STMicroelectronics (2026), Bab 27 (I2C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu selesainya transfer I2C di dalam ISR timer berprioritas tinggi.</p>
</details>
<details><summary><h3>B. Antarmuka EEPROM I2C dan siklus tulis internal ($t_{\text{WR}}$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas antarmuka EEPROM I2C dan siklus tulis internal ($t_{\text{WR}}$) pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan parameter kalibrasi ke EEPROM I2C tanpa kehilangan data akibat melanggar batas halaman atau waktu tulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran halaman tulis (page size, misal 16/32/64 byte) dan risiko wrap-around</li>
    <li>Waktu tulis internal non-volatil ($t_{\text{WR}} \approx 5$ ms)</li>
    <li>Teknik acknowledge polling untuk mengetahui kapan tulis selesai</li>
    <li>Keterbatasan daya tahan hapus/tulis (~1 juta siklus per sel)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah menerima kondisi STOP pada operasi tulis, EEPROM memutus antarmuka I2C internal selama beberapa milidetik untuk memprogram sel memorinya; selama waktu itu EEPROM akan membalas NACK.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemecahan lintas halaman: `chunk = min(sisa, PAGE_SIZE - (addr % PAGE_SIZE))`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis 20 byte ke EEPROM ber-ukuran halaman 16 byte mulai dari alamat `0x0C` wajib dipecah menjadi 4 byte (`0x0C..0x0F`) lalu tunggu selesai, baru 16 byte (`0x10..0x1F`). Latihan: bagaimana cara mengetahui EEPROM sudah selesai menulis tanpa memakai `delay(5)` tetap? Jawaban: kirim ulang frame alamat tulis kosong; selama masih sibuk EEPROM membalas NACK, begitu selesai ia membalas ACK.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penyimpanan wear-leveling untuk EEPROM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penyimpanan non-volatil Flash SPI (Bab 6.C). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis konfigurasi ke EEPROM di dalam loop cepat tiap 10 ms sehingga batas 1 juta siklus habis dalam hitungan jam.</p>
</details>
<details><summary><h3>C. Multiplexer I2C dan buffer penguat kapasitansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas multiplexer I2C dan buffer penguat kapasitansi pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas jumlah sensor identik atau mengatasi batas kapasitansi 400 pF pada papan besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja multiplexer 8-kanal (seperti TCA9548A) untuk memisahkan sensor beralamat sama</li>
    <li>Pemisahan domain tegangan 1,8 V / 3,3 V / 5 V per kanal mux</li>
    <li>Peran repeater/buffer I2C aktif ketika total $C_b > 400$ pF</li>
    <li>Kebutuhan pull-up terpisah pada masing-masing sisi kanal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiplexer I2C memetakan beberapa segmen bus hilir ke satu bus hulu menggunakan perintah 1-byte register kontrol sehingga sensor identik tidak lagi bentrok alamat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bitmask kanal ke alamat mux (misal `0x70`). 2. Lakukan transaksi sensor seperti biasa. 3. Matikan kanal sebelum berpindah ke kanal lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca 4 sensor jarak VL53L0X (semua beralamat default `0x29`) dilakukan dengan memasang satu TCA9548A lalu mengaktifkan kanal `0x01`, `0x02`, `0x04`, dan `0x08` bergantian. Latihan: mengapa tiap kanal keluaran mux wajib memiliki resistor pull-up sendiri? Jawaban: karena mux memutus sambungan listrik kanal yang tidak aktif dari sisi hulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengulang optik jarak jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi solusi konflik alamat pada Bab 8.E. Rujukan: NXP UM10204 (2021), Bagian 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan dua kanal mux yang berisi sensor beralamat sama secara bersamaan.</p>
</details>
<details><summary><h3>D. Pengamanan bus I2C terhadap noise kabel dan EMI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengamanan bus I2C terhadap noise kabel dan EMI pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meningkatkan ketahanan tautan I2C yang terpaksa keluar PCB melewati konektor pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan panjang kabel I2C di bawah 0,3-1 m untuk 100-400 kHz</li>
    <li>Penempatan jalur GND bersebelahan atau twisted pair (SDA-GND, SCL-VCC)</li>
    <li>Penggunaan filter digital noise internal (`ANFOFF`/`DNF` pada STM32)</li>
    <li>Kapan harus beralih ke RS-485 dibanding memaksakan I2C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I2C dirancang untuk komunikasi antar-IC di dalam satu PCB; memperpanjangnya keluar kotak mesin membuka peluang gangguan kapasitif dan derau EMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis kapasitansi kabel: ~50-100 pF/m, sehingga kabel 3 m dapat menghabiskan kuota maksimum 400 pF bus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kabel pita 1 m dekat driver motor, kesalahan NACK turun drastis setelah menurunkan kecepatan dari 400 kHz ke 100 kHz, memasang pull-up $2,2\,\text{k}\Omega$, dan menyisipkan GND di antara SDA dan SCL. Latihan: protokol apa yang lebih tepat bila sensor harus diletakkan 20 m dari mikrokontroler? Jawaban: RS-485 (diferensial) atau sensor dengan antarmuka arus 4-20 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perisai braided EMC tingkat militer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas fisik I2C terhadap keunggulan RS-485 (Bab 4). Rujukan: NXP UM10204 (2021), Bagian 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kabel SDA dan SCL berdampingan langsung tanpa jalur pelindung ground di dekat kabel daya motor.</p>
</details>
<details><summary><h3>E. Strategi timeout, retry, dan logging statistik kegagalan I2C</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas strategi timeout, retry, dan logging statistik kegagalan I2C pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun driver tahan gangguan yang mampu memulihkan diri sendiri dan menyimpan catatan kesehatan bus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan kode error: NACK, arbitration lost, bus error, dan timeout</li>
    <li>Retry terbatas (misal 2-3 kali) dengan jeda singkat sebelum eskalasi</li>
    <li>Pemicuan otomatis `bus_recovery()` 9 pulsa clock bila SDA tertahan LOW</li>
    <li>Pencatatan penghitung `err_nack` dan `err_timeout` untuk diagnosa perawatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Driver I2C kelas produksi memperlakukan setiap kegagalan fisik sebagai kejadian normal yang dapat dipulihkan, bukan alasan untuk menggantung seluruh sistem dalam loop tak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada error NACK/timeout, catat statistik dan coba ulang hingga maks 3 kali. 2. Jika SDA terbaca LOW saat bus idle, jalankan prosedur 9 pulsa clock (Bab 8.D). 3. Jika tetap gagal, tandai sensor offline.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor suhu kehilangan 1 dari 1000 pembacaan akibat lonjakan EMI sesaat, retry otomatis segera memulihkan nilai valid 2 ms kemudian tanpa mematikan mesin. Latihan: mengapa penting memisahkan penghitung `err_nack` dari `err_timeout`? Jawaban: NACK biasanya menandakan alamat salah atau sensor sibuk, sedangkan timeout menandakan bus macet atau clock stretching berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas telemetri awan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan driver I2C sebelum masuk ke deteksi kesalahan data (Bab 10). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutupi seluruh kegagalan baca I2C dengan mengembalikan nilai `0` tanpa tanda error.</p>
</details>
</details>
<details><summary><h2>Bab 10: Deteksi Kesalahan Transmisi: Paritas, Checksum, dan CRC</h2></summary>
<details><summary><h3>A. Bit paritas genap/ganjil dan batas kemampuannya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bit paritas genap/ganjil dan batas kemampuannya pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bit paritas sederhana serta memahami mengapa ia gagal mendeteksi kesalahan dua bit sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan paritas genap (even): total bit `1` termasuk bit paritas harus genap</li>
    <li>Aturan paritas ganjil (odd): total bit `1` termasuk bit paritas harus ganjil</li>
    <li>Kemampuan mendeteksi semua error 1-bit (dan jumlah ganjil)</li>
    <li>Kegagalan fatal mendeteksi error 2-bit (atau jumlah genap) yang saling meniadakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paritas adalah bentuk deteksi kesalahan paling ringan (1 bit tambahan per byte) yang hanya menjumlahkan bit modulo 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bit paritas genap: $p = b_0 \oplus b_1 \oplus \dots \oplus b_7$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: byte `0x41` (`01000001`) memiliki dua bit `1` sehingga paritas genapnya `0` dan paritas ganjilnya `1`. Jika noise membalik dua bit sekaligus, jumlah `1` tetap genap sehingga error lolos. Latihan: mengapa derau impulsif industri (burst noise) sering lolos dari pemeriksaan paritas tunggal? Jawaban: karena burst noise cenderung merusak beberapa bit berdekatan sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode koreksi kesalahan Hamming.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada opsi frame UART 8E1 (Bab 2.A). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan paritas 1-bit saja untuk melindungi perintah aktuator berbahaya.</p>
</details>
<details><summary><h3>B. Checksum penjumlahan dan XOR serta kelemahan urutan byte</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas checksum penjumlahan dan XOR serta kelemahan urutan byte pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja checksum 8-bit/16-bit ringan dan mengapa pertukaran posisi dua byte dapat tidak terdeteksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Checksum penjumlahan modulo 256 (`sum & 0xFF`)</li>
    <li>Checksum komplemen dua (`(~sum + 1) & 0xFF`)</li>
    <li>Checksum XOR berantai (`LRC`)</li>
    <li>Kelemahan klasik: urutan byte tertukar (`[A, B]` vs `[B, A]`) menghasilkan nilai sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checksum sederhana cepat dihitung dan mudah diprogram, namun tidak sensitif terhadap urutan byte maupun kesalahan berpasangan yang saling mengompensasi ($+1$ di satu byte dan $-1$ di byte lain).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checksum XOR: $C = d_0 \oplus d_1 \oplus \dots \oplus d_{n-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket `[0x10, 0x20]` dan paket terbalik `[0x20, 0x10]` sama-sama menghasilkan checksum penjumlahan `0x30` dan XOR `0x30`. Latihan: bila nilai payload bertambah $+1$ pada byte pertama dan berkurang $-1$ pada byte kedua, apakah checksum penjumlahan mendeteksinya? Jawaban: tidak, jumlah totalnya tetap sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hash kriptografi SHA-256.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan CRC pada Bab 10.C. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai checksum XOR sederhana untuk verifikasi pembaruan firmware OTA.</p>
</details>
<details><summary><h3>C. Prinsip CRC (Cyclic Redundancy Check) dan aritmetika modulo-2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip CRC (Cyclic Redundancy Check) dan aritmetika modulo-2 pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kekuatan CRC-8 dan CRC-16 dalam mendeteksi perubahan urutan byte serta burst noise.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian polinomial pembagi (misal CRC-8 `0x07`, CRC-16 Modbus `0xA001`)</li>
    <li>Pembagian bit menggunakan operasi XOR tanpa pinjam/simpan (carry-less)</li>
    <li>Deteksi 100% seluruh error 1-bit, 2-bit, dan burst hingga panjang derajat CRC</li>
    <li>Perbedaan nilai awal (init), refleksi bit, dan XOR akhir antar varian CRC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CRC memperlakukan seluruh aliran byte paket sebagai satu polinomial biner besar lalu mengambil sisa baginya terhadap polinomial pembagi tetap; perubahan urutan byte atau burst error pendek hampir pasti mengubah sisanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Muat nilai awal (`init`, misal `0xFFFF`). 2. Untuk tiap byte, XOR ke register CRC lalu ulangi 8 kali: geser dan bila bit uji 1, XOR dengan polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CRC-16 Modbus memakai polinomial terbalik `0xA001`, init `0xFFFF`, dan tidak memakai XOR akhir; paket uji 1 byte `[0x01]` berbeda hasilnya jika init diganti `0x0000`. Latihan: berapa panjang maksimum burst error yang pasti terdeteksi oleh CRC-16? Jawaban: hingga 16 bit berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CRC-32 perangkat keras Ethernet atau ZIP.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada protokol UART frame Bab 3.D dan Studi Kasus 1. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur dua implementasi CRC-16 berbeda (misal CCITT vs Modbus) lalu bingung mengapa nilainya tidak pernah cocok.</p>
</details>
<details><summary><h3>D. Tabel lookup CRC vs bit-by-bit pada mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas tabel lookup CRC vs bit-by-bit pada mikrokontroler pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan kecepatan komputasi CPU melawan pemakaian memori Flash saat menghitung CRC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CRC bit-by-bit: 0 byte Flash tambahan, ~8-12 operasi per bit</li>
    <li>CRC tabel 256 entri: 256-512 byte Flash, sangat cepat (1 lookup per byte)</li>
    <li>CRC tabel 16 entri (nibble): kompromi hemat Flash (32 byte) dan cepat</li>
    <li>Pemanfaatan unit perangkat keras CRC bawaan chip (bila tersedia)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi bit-by-bit cocok untuk paket pendek yang jarang dikirim, sedangkan tabel lookup Flash menghemat waktu CPU secara drastis saat memeriksa aliran paket berkecepatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran tabel 256 entri: CRC-8 butuh 256 byte, CRC-16 butuh 512 byte Flash (`const`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memverifikasi paket 100 byte memakai CRC-16 bit-by-bit memakan $800$ iterasi loop, sedangkan tabel 256 entri hanya memerlukan $100$ akses array dan operasi shift/XOR. Latihan: kapan periferal CRC hardware MCU paling menguntungkan? Jawaban: saat memverifikasi integritas blok besar seperti citra firmware ratusan kilobyte.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimalisasi SIMD.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti teori CRC pada Bab 10.C. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan tabel lookup CRC di RAM tanpa kata kunci `const`.</p>
</details>
<details><summary><h3>E. Validasi vektor uji CRC dan protokol penanganan paket rusak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas validasi vektor uji CRC dan protokol penanganan paket rusak pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kedua sisi pengirim-penerima memakai varian CRC yang benar menggunakan vektor uji baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan string uji baku ASCII `"123456789"`</li>
    <li>Nilai referensi: CRC-16/MODBUS = `0x4B37`, CRC-16/CCITT-FALSE = `0x29B1`</li>
    <li>Urutan byte CRC di ujung frame (little-endian pada Modbus RTU)</li>
    <li>Tindakan aman penerima saat CRC tidak cocok (buang senyap/kirim NACK)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian menggunakan vektor uji standar menghilangkan kebingungan akibat perbedaan urutan byte atau parameter `init/refin/refout/xorout` antar dua tim pengembang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan fungsi CRC pada byte `"123456789"` (9 byte ASCII). 2. Bandingkan hasil dengan nilai standar katalog. 3. Pastikan kedua sisi sepakat apakah CRC dikirim LSB-first atau MSB-first.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika paket Modbus diuji dengan input `"123456789"` dan mengembalikan `0x4B37`, maka implementasinya sah dan dikirim sebagai byte `[0x37, 0x4B]` di ujung frame. Latihan: apa yang wajib dilakukan penerima jika CRC satu paket perintah motor tidak cocok? Jawaban: abaikan seluruh perintah tersebut (jangan dijalankan setengahnya) dan catat penghitung error CRC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanda tangan digital kriptografi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan integritas data sebelum masuk ke USB debug (Bab 11). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim nilai CRC tanpa mendokumentasikan apakah byte rendah atau byte tinggi yang diletakkan lebih dulu.</p>
</details>
</details>
<details><summary><h2>Bab 11: Pengantar USB Device Class dan Kanal Debug Serial</h2></summary>
<details><summary><h3>A. Arsitektur USB-to-Serial bridge (FTDI, CH340, CP2102)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur USB-to-Serial bridge (FTDI, CH340, CP2102) pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran chip jembatan USB-UART dalam menghubungkan pin TX/RX mikrokontroler ke port USB komputer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan PC modern tidak lagi memiliki port COM RS-232 fisik</li>
    <li>Pengenalan USB Virtual COM Port (VCP) di sisi sistem operasi</li>
    <li>Perbedaan tegangan logika chip bridge (3,3 V vs 5 V)</li>
    <li>Fungsi pin tambahan DTR/RTS untuk auto-reset bootloader</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Chip jembatan USB-to-Serial menangani protokol USB kompleks (enumerasi, paket, CRC) dan menyajikannya sebagai port serial biasa ke komputer serta pin UART TTL biasa ke mikrokontroler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koneksi dasar: `TX_MCU -> RX_Bridge`, `RX_MCU <- TX_Bridge`, `GND <-> GND`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengirim log telemetri 115200 bps dari STM32 ke laptop lewat CP2102, laptop hanya membuka `COM3` atau `/dev/ttyUSB0` tanpa menulis satu baris pun kode driver USB. Latihan: mengapa sinyal VBUS 5 V dari jembatan USB kadang tidak boleh disambungkan jika papan MCU sudah punya catu daya sendiri? Jawaban: untuk mencegah konflik dua regulator 5 V (back-powering).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain PCB diferensial USB 90 Ohm.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi debugging UART Bab 2. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung TX ke TX dan RX ke RX saat memasang modul USB-to-Serial eksternal.</p>
</details>
<details><summary><h3>B. Pengantar USB CDC (Virtual COM Port) bawaan mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengantar USB CDC (Virtual COM Port) bawaan mikrokontroler pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal kelas perangkat USB CDC-ACM sehingga mikrokontroler dengan periferal USB dapat langsung tampil sebagai port COM tanpa IC eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep device class USB: CDC (serial), HID (keyboard/mouse), MSC (penyimpan)</li>
    <li>Keunggulan kecepatan tinggi (USB Full-Speed 12 Mbps) dibanding UART 115200 bps</li>
    <li>Mengapa pengaturan baud rate pada sisi PC sering diabaikan oleh USB CDC</li>
    <li>Perilaku enumerasi ulang (disconnect) saat mikrokontroler reset atau terhenti di breakpoint</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>USB CDC-ACM mengemulasi port serial di atas paket USB sehingga kabel USB tunggal dapat membawa data jauh lebih cepat daripada UART fisik tradisional, tetapi membutuhkan tumpukan (stack) perangkat lunak USB di dalam firmware.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan clock akurat (48 MHz untuk USB Full-Speed). 2. Tangani pembatasan ukuran paket endpoint (64 byte untuk Full-Speed Bulk). 3. Pastikan kode aplikasi tidak macet jika kabel USB belum dicolok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengirim log 10 KB melalui USB CDC Full-Speed selesai dalam beberapa milidetik, sedangkan lewat UART 115200 bps memakan hampir 0,9 detik. Latihan: mengapa log boot awal sering hilang pada USB CDC? Jawaban: karena host PC memerlukan ratusan milidetik hingga beberapa detik untuk menyelesaikan proses enumerasi perangkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan deskriptor USB dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan jembatan eksternal Bab 11.A. Rujukan: STMicroelectronics (2026), Bab 34 (USB OTG).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh `while(!usb_connected)` permanen di fungsi `main()` sehingga produk gagal jalan saat dipakai tanpa PC.</p>
</details>
<details><summary><h3>C. Desain antarmuka baris perintah (CLI) ringan via serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas desain antarmuka baris perintah (CLI) ringan via serial pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun terminal diagnostik sederhana di UART/USB untuk membaca status, mengubah parameter, dan menguji periferal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan token perintah dari argumen memakai jeda spasi</li>
    <li>Implementasi tabel perintah (`cmd`, `handler`, `help`)</li>
    <li>Kelebihan perintah teks singkat untuk pengujian manual oleh teknisi</li>
    <li>Penghematan RAM dengan memproses satu baris statis (tanpa `malloc`)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CLI serial ringan memberi teknisi jendela interaktif ke dalam sistem tertanam untuk membaca metrik, menguji motor, atau mengambil log error tanpa harus memasang debugger JTAG/SWD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan karakter hingga `\n` atau `\r` ke buffer tetap (misal 64 byte). 2. Pisahkan kata pertama sebagai nama perintah. 3. Cari dan panggil fungsi padanannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perintah `status` mencetak JSON/CSV ringkas suhu dan RPM, perintah `pwm 50` mengatur duty cycle ke 50%, dan `i2cscan` memindai alamat aktif di bus. Latihan: mengapa panjang buffer baris perintah wajib dibatasi? Jawaban: agar kiriman string sangat panjang tidak meluapkan buffer dan menimpa variabel RAM lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol konsol VT100 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan ring buffer non-blocking Bab 3.A. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil fungsi blokir `printf()` panjang untuk mencetak ribuan baris teks di dalam ISR.</p>
</details>
<details><summary><h3>D. Logging terstruktur, level verbosity, dan stempel waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas logging terstruktur, level verbosity, dan stempel waktu pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur keluaran log debug agar mudah disaring tanpa membebani waktu-nyata mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian level log: `ERR`, `WARN`, `INFO`, `DEBUG`</li>
    <li>Penggunaan stempel waktu milidetik (`[0012450]`) di awal setiap baris</li>
    <li>Pengurangan beban CPU lewat buffer TX non-blocking</li>
    <li>Opsi mematikan log `DEBUG` pada kompilasi rilis produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logging terstruktur membantu melacak urutan kejadian transien secara kronologis setelah sebuah gangguan terjadi tanpa mengganggu kecepatan kerja sistem utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format ringkas: `[t_ms][LVL][MOD] pesan\n` (contoh: `[0004120][ERR][I2C] NACK addr=0x68`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mematikan level `DEBUG` saat rilis menghemat ruang Flash dan menjaga bus UART tetap lengang untuk telemetri penting. Latihan: mengapa teks log pendek lebih unggul daripada kalimat panjang di mikrokontroler? Jawaban: lebih hemat ruang Flash dan lebih cepat keluar dari ring buffer TX.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syslog jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada diagnostik I2C (Bab 9.E) dan studi kasus (Bab 16-17). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan log verbose di dalam loop 10 kHz sehingga buffer TX penuh dan data kritis terpotong.</p>
</details>
<details><summary><h3>E. Perbandingan UART debug, SWO/ITM, dan debugger SWD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perbandingan UART debug, SWO/ITM, dan debugger SWD pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kanal observasi paling tepat ketika sistem tidak boleh dihentikan dengan breakpoint.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>UART: bekerja di semua MCU, butuh 1-2 pin, latensi sedang</li>
    <li>SWO/ITM (ARM Cortex-M): 1 pin, sangat cepat tanpa overhead besar</li>
    <li>SWD breakpoint: membekukan CPU (berbahaya untuk kontrol motor/switching)</li>
    <li>Kapan menggunakan toggle pin GPIO + osiloskop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Breakpoint debugger sangat berguna untuk memeriksa logika statis, tetapi dapat merusak motor atau memicu watchdog pada sistem daya waktu-nyata; log asinkron dan toggle pin tetap aman selama mesin berjalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan UART/CLI untuk status mesin hidup. 2. Gunakan SWD hanya saat kondisi aman/beban dimatikan. 3. Gunakan logic analyzer untuk memverifikasi timing bit aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghentikan CPU dengan breakpoint saat PWM motor aktif menahan transistor pada kondisi terakhir (misal 100% menyala) yang berisiko merusak beban atau catu daya. Latihan: kanal mana yang hanya butuh satu kabel tambahan pada papan berbasis Cortex-M dengan debugger SWD? Jawaban: pin SWO (Serial Wire Output).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas trace ETM multi-pin.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi periferal pada Buku 61 Bab 1.F. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang breakpoint di tengah rutin pengendali jembatan H aktif ketika motor terhubung penuh ke catu daya.</p>
</details>
</details>
<details><summary><h2>Bab 12: Arsitektur Driver Protokol dan Koeksistensi Multi-Bus</h2></summary>
<details><summary><h3>A. Pemisahan lapisan fisik (HAL bus), framing, dan aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemisahan lapisan fisik (HAL bus), framing, dan aplikasi pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga kode tetap bersih dan mudah diuji dengan memisahkan driver periferal dari logika protokol sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapisan bawah: fungsi baca/tulis byte mentah (`spi_xfer`, `i2c_read`)</li>
    <li>Lapisan tengah: codec frame, CRC, dan driver chip sensor spesifik</li>
    <li>Lapisan atas: logika aplikasi mesin (hanya menerima satuan fisik)</li>
    <li>Portabilitas memindahkan sensor dari I2C ke SPI atau chip berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan abstraksi mencegah perubahan kecil di perangkat keras (seperti berganti sensor atau alamat I2C) merembet ke seluruh program utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan driver sensor hanya menerima pointer fungsi baca/tulis bus. 2. Kembalikan nilai dalam satuan baku SI (m/s^2, °C, Pa). 3. Kembalikan kode error eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor tekanan BMP280 (I2C) diganti ke varian SPI pada revisi PCB berikutnya, hanya fungsi callback bus yang berubah sementara seluruh kode pengolahan ketinggian tetap identik. Latihan: apa manfaat utama passing pointer fungsi bus ke dalam driver sensor? Jawaban: driver dapat diuji unit di komputer memakai data tiruan tanpa perangkat keras asli.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur middleware RTOS kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan pola driver Buku 61 Bab 15.B. Rujukan: White (2024), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pemanggilan register `I2C1->CR1` langsung di tengah rumus fisika pengendali mesin.</p>
</details>
<details><summary><h3>B. Penjadwalan akses bus bersama dan pencegahan starvation</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penjadwalan akses bus bersama dan pencegahan starvation pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur prioritas komunikasi ketika beberapa sensor dan layar berbagi satu jalur bus fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan laju polling berdasarkan dinamika fisik (IMU 200 Hz, suhu 1 Hz)</li>
    <li>Pengaturan batas waktu transaksi maksimum per perangkat</li>
    <li>Pencegahan satu tugas layar lambat menahan akses sensor kritis</li>
    <li>Penggunaan antrean perintah prioritas sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjadwalkan setiap perangkat pada laju yang benar-benar dibutuhkan menjaga utilisasi bus tetap rendah sehingga data kritis selalu tiba tepat waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utilisasi bus: $U_{\text{bus}} = \sum_i (T_{\text{trx},i} / T_{\text{period},i})$. Usahakan $U_{\text{bus}} < 60\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu bus I2C 400 kHz melayani IMU (100 Hz, $0,4$ ms/trx = $4\%$), barometer (10 Hz, $0,5$ ms/trx = $0,5\%$), dan layar OLED (5 Hz, $25$ ms/trx = $12,5\%$) memiliki utilisasi total $17\%$. Namun pembaruan penuh OLED 25 ms menahan bus cukup lama sehingga sebaiknya dipecah per baris atau dipindah ke SPI. Latihan: mengapa memecah update layar OLED menjadi potongan kecil membantu IMU? Jawaban: agar IMU tetap dapat menyela di antara potongan baris tanpa keterlambatan 25 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas priority inheritance pada mutex RTOS (Buku 63).</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada Studi Kasus 2 (Bab 17). Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui seluruh piksel layar I2C setiap 10 ms sementara sensor kendali utama ikut berbagi bus yang sama.</p>
</details>
<details><summary><h3>C. Desain antarmuka kompatibel lintas tegangan dan isolasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas desain antarmuka kompatibel lintas tegangan dan isolasi pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan skema komunikasi yang tahan terhadap perbedaan potensial dan gangguan transien saat modul disambung antar kotak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan cukup memakai level shifter vs kapan wajib memakai isolator galvanik</li>
    <li>Isolator digital untuk SPI/UART kecepatan tinggi</li>
    <li>Penggunaan transceiver RS-485 terisolasi pada jalur panjang</li>
    <li>Perlindungan TVS diode terhadap ESD pada konektor luar kotak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konektor yang terekspos ke luar penutup mesin selalu rentan terhadap ESD dari tangan operator dan selisih ground; menambahkan proteksi tepat di dekat konektor mencegah kerusakan chip utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan dioda TVS sedekat mungkin dengan kaki konektor. 2. Gunakan isolator bila selisih ground mungkin melebihi batas common-mode transceiver. 3. Sediakan catu daya terisolasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: port debug UART eksternal dilindungi resistor seri $100\,\Omega$ dan TVS diode 3,3 V mencegah kerusakan pin saat teknisi menyentuh konektor dengan muatan statis. Latihan: apakah isolator digital tetap membutuhkan dua catu daya terpisah di sisi kiri dan kanan? Jawaban: ya, kedua sisi harus terpisah suplai dan ground agar isolasi galvanik benar-benar berfungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengujian ESD IEC 61000-4-2 lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan RS-485 (Bab 4.E) dan level shifter (Bab 1.E). Rujukan: TI SLLA272D (2021), Bagian 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang IC isolator tetapi menghubungkan pin GND1 dan GND2 ke bidang ground yang sama.</p>
</details>
<details><summary><h3>D. Dokumentasi spesifikasi protokol (ICD) yang dapat diuji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas dokumentasi spesifikasi protokol (ICD) yang dapat diuji pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis dokumen Interface Control Document (ICD) ringkas agar firmware dan perangkat lunak PC selalu selaras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi wajib ICD: parameter fisik (baud/mode/alamat), format frame, endianness, dan skala satuan</li>
    <li>Contoh vektor byte mentah beserta hasil terjemahan benarnya</li>
    <li>Daftar lengkap kode perintah, rentang valid, dan kode error balasan</li>
    <li>Pencatatan versi protokol untuk menjaga kompatibilitas mundur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ICD adalah kontrak tertulis tunggal antara pengembang mikrokontroler dan pengembang komputer/PLC yang mencegah salah tafsir format data, skala, dan urutan byte.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap pesan dalam ICD wajib mencantumkan: ID, panjang byte, tipe data tiap field, endianness, rumus konversi, dan 1 contoh hex lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: entri ICD `SET_SPEED (0x02)`: payload 2 byte unsigned big-endian, satuan RPM, rentang `0..3000`, contoh frame `AA 03 02 01 F4 CRC` berarti 500 RPM. Latihan: mengapa mencantumkan 1 contoh hex lengkap sangat efektif di ICD? Jawaban: memungkinkan kedua tim memvalidasi parser dan CRC secara mandiri sebelum perangkat keras digabungkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar OpenAPI atau gRPC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelancaran integrasi Studi Kasus 1 dan 2. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyampaikan format paket secara lisan sehingga kedua tim salah mengira urutan byte dan skala desimal.</p>
</details>
<details><summary><h3>E. Daftar periksa pemecahan masalah umum komunikasi serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa pemecahan masalah umum komunikasi serial pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan panduan cepat satu halaman untuk mengisolasi gangguan UART, SPI, maupun I2C di meja kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: daya, referensi GND bersama, dan polaritas kabel</li>
    <li>Cek 2: kecocokan parameter (baud/8N1, CPOL/CPHA, alamat 7-bit)</li>
    <li>Cek 3: bentuk gelombang analog di osiloskop (rise time, overshoot, derau)</li>
    <li>Cek 4: dekoder protokol logic analyzer dan uji loopback</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan berlapis mulai dari lapisan fisik listrik menuju protokol mencegah perubahan kode acak yang tidak menyentuh akar masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur VDD dan kontinuitas GND. 2. Amati aktivitas sinyal di osiloskop. 3. Pastikan dekoder logic analyzer membaca bit sesuai harapan. 4. Baru selidiki logika parser aplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor I2C tidak membalas ACK, pemeriksaan cepat berurutan: pastikan tegangan sensor 3,3 V, pastikan pull-up terpasang, periksa hasil I2C scanner, lalu verifikasi apakah SDA tertahan LOW. Latihan: mengapa mengamati osiloskop penting meskipun logic analyzer sudah membaca paket? Jawaban: logic analyzer tidak memperlihatkan tepi naik yang terlalu lambat atau dering tegangan berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reparasi PCB BGA.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan mentalitas debugging sistematis untuk Bab 16-18. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalahkan pustaka HAL saat komunikasi gagal tanpa mengecek keberadaan pull-up atau koneksi GND.</p>
</details>
</details>
<details><summary><h2>Bab 13: Protokol Terpadu: Pengantar Modbus RTU dan Bus Industri Ringkas</h2></summary>
<details><summary><h3>A. Struktur frame Modbus RTU di atas RS-485</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas struktur frame Modbus RTU di atas RS-485 pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal salah satu protokol lapangan industri paling populer yang menyatukan RS-485, framing, dan CRC-16.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur frame: `[Slave Addr][Func Code][Data][CRC-16]`</li>
    <li>Batas hening antar frame (3,5 karakter waktu senyap)</li>
    <li>Kode fungsi utama: baca holding register (`0x03`), tulis tunggal (`0x06`), tulis banyak (`0x10`)</li>
    <li>Perbedaan alamat slave `1..247` dan broadcast `0`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modbus RTU menggunakan UART + RS-485 dengan penanda batas frame berbasis jeda waktu hening (3,5 karakter) serta perlindungan integritas CRC-16 LSB-first.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu jeda hening minimum: $T_{3,5} = 3,5 \cdot 11 / \text{baud}$ (untuk $\text{baud} > 19200$, standar memperbolehkan nilai tetap $1,75$ ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 9600 bps (11 bit/karakter termasuk paritas genap 8E1), jeda hening minimum antar frame adalah $3,5 \times 11 / 9600 \approx 4,01$ ms. Latihan: mengapa frame broadcast (alamat 0) tidak boleh dibalas oleh slave? Jawaban: karena seluruh slave akan membalas serentak dan saling bertabrakan di jalur half-duplex RS-485.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Modbus TCP/IP.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan RS-485 (Bab 4) dan CRC-16 Modbus (Bab 10.C). Rujukan: TI SLLA272D (2021), Bagian 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jeda 3,5 karakter sehingga dua frame tergabung menjadi satu paket panjang yang gagal CRC.</p>
</details>
<details><summary><h3>B. Pemetaan register Modbus dan manajemen waktu respons slave</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemetaan register Modbus dan manajemen waktu respons slave pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tabel register `holding` dan `input` yang rapi serta menetapkan batas timeout respons master.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan coil (1-bit R/W), discrete input (1-bit R), input register (16-bit R), holding register (16-bit R/W)</li>
    <li>Konvensi pemetaan angka 32-bit float/integer ke dua register 16-bit berurutan</li>
    <li>Penanganan kode pengecualian (exception response) untuk alamat ilegal</li>
    <li>Penetapan timeout respons sesuai waktu proses slave</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh data di Modbus RTU disusun sebagai larik register 16-bit; pengembang bebas memetakan sensor, status, dan perintah ke alamat register selama terdokumentasi jelas di ICD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan data baca cepat dalam alamat berurutan agar dapat dibaca dalam 1 permintaan `0x03`. 2. Dokumentasikan urutan word (CDAB/ABCD) untuk data 32-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca 10 register parameter berurutan (`0..9`) dalam 1 frame `0x03` jauh lebih hemat waktu dibandingkan 10 permintaan terpisah. Latihan: apa yang dikirim slave jika master meminta alamat register yang tidak ada? Jawaban: exception response (function code + `0x80`) diikuti kode error `0x02` (Illegal Data Address).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Modbus keamanan terenkripsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ICD Bab 12.D. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan parameter yang selalu dibaca bersama secara acak terpisah puluhan alamat sehingga memaksa banyak transaksi.</p>
</details>
<details><summary><h3>C. Urutan transaksi RS-485 bebas tabrakan pada Modbus master</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas urutan transaksi RS-485 bebas tabrakan pada Modbus master pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan mesin keadaan polling pada master Modbus agar bus tidak pernah macet atau bertabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus: `SEND_REQ -> WAIT_TC -> WAIT_RESP -> GUARD_DELAY -> NEXT_SLAVE`</li>
    <li>Penanganan slave mati tanpa menghentikan polling ke slave lain</li>
    <li>Jeda pendek setelah menerima respons sebelum mengirim ke slave berikutnya</li>
    <li>Prioritas ulang terbatas terhadap perintah tulis darurat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu master Modbus mengatur lalu lintas seluruh jaringan secara berurutan; apabila satu slave tidak merespons hingga batas timeout, master mencatat kegagalan lalu segera melanjutkan ke slave berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi waktu satu siklus polling $N$ slave: $T_{\text{cycle}} = \sum_{i=1}^{N} (T_{\text{req},i} + T_{\text{turn}} + T_{\text{resp},i} + T_{3,5})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 slave pada 19200 bps masing-masing memerlukan ~25 ms per transaksi sukses memberi siklus total ~100 ms (10 Hz); satu slave mati ber-timeout 150 ms sementara waktu hanya memperlambat siklus satu kali. Latihan: mengapa timeout per slave tidak boleh diset 5 detik? Jawaban: karena satu slave rusak akan membuat pembaruan seluruh slave sehat melambat drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan multi-master token passing.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kendali DE/RE Bab 4.B dan timeout Bab 3.E. Rujukan: TI SLLA272D (2021), Bagian 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim permintaan baru sebelum respons permintaan sebelumnya selesai diterima atau timeout.</p>
</details>
<details><summary><h3>D. Validasi silang Modbus RTU dengan adaptor USB-RS485 dan PC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas validasi silang Modbus RTU dengan adaptor USB-RS485 dan PC pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji node mikrokontroler sebagai slave secara mandiri memakai perangkat lunak simulator di komputer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan polaritas kabel A(+) dan B(-) antar vendor yang kadang tertukar label</li>
    <li>Uji pembacaan satu register lalu multi-register</li>
    <li>Uji injeksi CRC salah untuk memastikan slave menolak perintah</li>
    <li>Pengukuran arus diam dan tegangan bias di terminal bus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menguji slave secara terpisah terhadap simulator PC mempermudah pemisahan masalah apakah bug berada pada kode slave atau pada kode master.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirim frame uji valid `01 03 00 00 00 02 C4 0B`. 2. Pastikan slave membalas tepat 9 byte dengan CRC sah. 3. Ubah 1 bit data lalu pastikan slave tidak membalas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kabel A dan B tertukar polaritas, seluruh byte tampak sebagai karakter sampah atau framing error di PC meski baud rate sudah benar. Latihan: langkah paling aman ketika label A/B antar dua vendor membingungkan? Jawaban: cek deskripsi D+/D- pada datasheet transceiver atau tukar sementara kabel A/B dan lihat apakah error langsung hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi kepatuhan Modbus Organization.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi debugging serial Bab 11.A. Rujukan: TI SLLA272D (2021), Bagian 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh vendor menandai kabel positif dengan huruf yang sama (sebagian menandai A = D-, sebagian A = D+).</p>
</details>
<details><summary><h3>E. Ringkasan pemilihan UART, RS-485, SPI, dan I2C</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan pemilihan UART, RS-485, SPI, dan I2C pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan kriteria teknis agar insinyur dapat memilih protokol paling rasional untuk setiap subsistem mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kecepatan, jarak, jumlah pin, topologi, dan kompleksitas</li>
    <li>Kriteria pemisahan antar subsistem di dalam PCB vs antar panel mesin</li>
    <li>Biaya perangkat keras tambahan (transceiver, pull-up, level shifter)</li>
    <li>Pemetaan ke contoh komponen nyata di mekatronika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu protokol serial yang terbaik untuk semua kondisi; pemilihan optimal selalu merupakan kompromi jarak, kecepatan, jumlah kabel, dan kekebalan derau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dalam PCB, cepat/streaming -> SPI. 2. Dalam PCB, banyak sensor lambat/2 kabel -> I2C. 3. Ke PC/modul dekat -> UART. 4. Antar panel/jarak jauh pabrik -> RS-485.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam satu robot bergerak, MCU utama membaca IMU lewat SPI (4 MHz, respons cepat), membaca sensor baterai lewat I2C (400 kHz, 2 kabel), terhubung ke komputer mini lewat UART (921600 bps), dan mengontrol driver motor remote lewat RS-485. Latihan: protokol mana yang paling hemat kabel untuk jarak 50 m? Jawaban: RS-485 (1 pasang twisted pair diferensial).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CAN bus atau Ethernet industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan sebelum dua studi kasus terpadu (Bab 16-17). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih satu protokol favorit (misal I2C) untuk semua koneksi meski jarak kabel mencapai puluhan meter.</p>
</details>
</details>
<details><summary><h2>Bab 14: Topologi Lanjutan: Daisy-Chain, Bit-Banging, dan Timing Margin</h2></summary>
<details><summary><h3>A. Kapan bit-banging GPIO dibenarkan dan batas keandalannya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapan bit-banging GPIO dibenarkan dan batas keandalannya pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kondisi saat emulasi protokol lewat GPIO dapat diterima dibanding kewajiban memakai periferal perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: fleksibilitas penuh pada pin sembarang bila periferal habis</li>
    <li>Kelemahan: beban CPU tinggi dan sangat rentan terhadap jitter interupsi</li>
    <li>Penggunaan bit-banging untuk bus sangat lambat (<20 kHz) atau reset 9 pulsa I2C</li>
    <li>Larangan memakai bit-banging di atas 100 kHz pada sistem multi-interupsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit-banging menggerakkan pin clock dan data melalui instruksi perangkat lunak langsung untuk meniru protokol serial ketika tidak ada blok periferal perangkat keras tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nonaktifkan interupsi hanya pada jendela sangat sempit (bila mutlak diperlukan). 2. Gunakan `BSRR` untuk kecepatan konstan. 3. Periksa kembali lebar pulsa di logic analyzer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengirim 9 pulsa pemulihan I2C pada boot hanya butuh ~100 us dan sangat layak memakai bit-banging. Latihan: mengapa SPI 4 MHz hampir tidak mungkin dijalankan dengan bit-banging pada MCU 48 MHz? Jawaban: setiap setengah periode hanya 6 siklus CPU sehingga loop C saja sudah terlalu lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PIO (Programmable I/O) pada RP2040.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemulihan bus I2C pada Bab 8.D. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan bit-banging I2C di dalam loop utama sambil mengaktifkan interupsi berat yang memanjangkan clock secara acak.</p>
</details>
<details><summary><h3>B. Rantai shift register SPI (74HC595 / 74HC165) untuk ekspansi I/O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas rantai shift register SPI (74HC595 / 74HC165) untuk ekspansi I/O pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambah puluhan pin keluaran atau masukan digital hanya dengan 3-4 jalur SPI murah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi keluaran memakai 74HC595 (SIPO) dan sinyal `LATCH` (`RCLK`)</li>
    <li>Ekspansi masukan memakai 74HC165 (PISO) dan sinyal `LOAD` (`SH/LD`)</li>
    <li>Perhitungan kecepatan pembaruan rantai 8 IC (64 pin I/O)</li>
    <li>Penggunaan resistor pull-up/down agar keadaan awal saat boot tetap aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shift register serial-to-parallel mengubah aliran byte SPI menjadi puluhan keluaran paralel secara murah dan serentak saat pin latch dipicu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu pembaruan $K$ IC (8 bit/IC) pada clock $f_{\text{SCK}}$: $T = (8 K) / f_{\text{SCK}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 IC 74HC595 (32 keluaran LED/relay) pada SPI 8 MHz diperbarui seluruhnya dalam $32 / (8\times 10^6) = 4\,\mu\text{s}$. Latihan: mengapa pin `LATCH` tetap diperlukan selain `MOSI` dan `SCK`? Jawaban: agar keluaran paralel tidak berkedip liar selama bit sedang digeser melewati register internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas expander I/O I2C seperti MCP23017.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan topologi daisy-chain dari Bab 5.C. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira byte pertama yang dikirim tetap berada di IC pertama (padahal terdorong ke IC terjauh pada rantai daisy-chain).</p>
</details>
<details><summary><h3>C. Desain tata letak jalur serial cepat pada PCB 2-lapis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas desain tata letak jalur serial cepat pada PCB 2-lapis pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga integritas sinyal bus SPI dan UART cepat dengan aturan perutean sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga jalur referensi bidang ground (GND plane) utuh di bawah sinyal</li>
    <li>Menjauhkan kabel SDA/SCL/SCK dari jalur switching motor dan induktor daya</li>
    <li>Pemasangan resistor seri peredam dering dekat pin keluaran pengirim</li>
    <li>Menyamakan secara wajar panjang jalur SCK dan MOSI/MISO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kembali arus (return path) sinyal berfrekuensi tinggi selalu mengikuti bidang ground tepat di bawah jalur tembaga; celah pada ground memperbesar induktansi loop dan emisi EMI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan decoupling $100$ nF sedekat mungkin dengan kaki VDD setiap IC. 2. Gunakan resistor seri $22\text{--}33\,\Omega$ pada `SCK` dan `MOSI` di atas 10 MHz. 3. Hindari melintasi jalur daya motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambahkan satu resistor seri $33\,\Omega$ pada jalur `SCK` 20 MHz sepanjang 8 cm meredam overshoot tepi naik dari 4,6 V menjadi 3,4 V sehingga mengurangi glitch pembacaan palsu. Latihan: mengapa sinyal analog ADC sebaiknya tidak berjalan sejajar rapat dengan jalur clock SPI 16 MHz? Jawaban: karena kopling kapasitif menyuntikkan lonjakan tegangan di tiap tepi clock ke jalur analog.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi impedansi terkendali PCB 4-6 lapis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan batas kecepatan SPI pada Bab 5.D. Rujukan: TI SLLA272D (2021), Bagian 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong bidang ground tepat di bawah berkas jalur SPI untuk merutekan kabel daya.</p>
</details>
<details><summary><h3>D. Menjaga margin timing terhadap perubahan suhu dan toleransi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menjaga margin timing terhadap perubahan suhu dan toleransi pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keandalan komunikasi serial pada batas suhu kerja ekstrem industri ($-40^\circ$C hingga $+85^\circ$C).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran frekuensi osilator RC internal terhadap suhu</li>
    <li>Perubahan resistansi pull-up dan $R_{\text{on}}$ MOSFET pada suhu tinggi</li>
    <li>Uji variasi tegangan catu (margin $\pm 5\%$ dari $3,3$ V)</li>
    <li>Penetapan margin keamanan timing minimal 20-30%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rancangan yang nyaris lulus pada suhu kamar $25^\circ$C sering gagal di lapangan saat suhu kabinet naik ke $65^\circ$C akibat melambatnya waktu naik dan bergesernya clock RC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat margin waktu: $t_{\text{setup,aktual}} \ge 1,3 \cdot t_{\text{setup,min}}$ dan galat baud rate total $< 2,5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila datasheet EEPROM mensyaratkan $t_{\text{WR,maks}} = 5$ ms (biasanya selesai 3 ms di $25^\circ$C), selalu gunakan polling ACK atau timeout minimal 10 ms agar tetap aman di suhu tinggi. Latihan: komponen mana yang paling peka pergeseran suhu untuk UART 115200 bps? Jawaban: osilator RC internal tanpa kalibrasi (pilih kristal kuarsa eksternal $\pm 50$ ppm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji HALT/HASS penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti toleransi baud rate Bab 2.B. Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel baud rate atau clock SPI tepat di ambang kegagalan saat uji meja suhu ruang.</p>
</details>
<details><summary><h3>E. Strategi pengujian otomatis loop-back dan injeksi gangguan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas strategi pengujian otomatis loop-back dan injeksi gangguan pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan driver tahan terhadap kabel lepas, byte sampah, dan gangguan noise sebelum dipasang pada mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji loopback fisik TX-RX (UART) dan MOSI-MISO (SPI)</li>
    <li>Uji injeksi noise: membalik bit acak di parser CRC</li>
    <li>Uji kabel lepas sementara saat sistem berjalan (hot-disconnect)</li>
    <li>Pengukuran jumlah recovery sukses tanpa reset manual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian ketahanan (fault injection) membuktikan bahwa driver tidak hanya berfungsi saat kabel sempurna, tetapi juga pulih anggun saat terjadi gangguan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan minimal 10.000 paket loopback berturut-turut dengan 0 error. 2. Suntikkan 100 paket ber-CRC rusak dan pastikan 0 perintah salah dieksekusi. 3. Cabut-pasang kabel sensor dan pastikan sistem pulih otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengujian hot-disconnect pada bus I2C membuktikan fungsi pemulihan 9 pulsa clock (Bab 8.D) berhasil mengembalikan pembacaan sensor dalam waktu kurang dari 5 ms setelah kabel tersambung kembali. Latihan: apa indikator utama parser serial dianggap gagal dalam uji fuzzing? Jawaban: terjadi crash, hang, buffer overflow, atau eksekusi perintah dengan CRC salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian penetrasi keamanan siber.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode verifikasi bagi dua studi kasus (Bab 16-17). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji kode komunikasi saat kondisi ideal tanpa pernah mencabut kabel atau mengirim data acak.</p>
</details>
</details>
<details><summary><h2>Bab 15: Arsitektur Gateway Serial dan Penerjemahan Protokol</h2></summary>
<details><summary><h3>A. Konsep jembatan protokol: dari sensor I2C/SPI ke UART/RS-485</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konsep jembatan protokol: dari sensor I2C/SPI ke UART/RS-485 pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun node akuisisi cerdas yang mengumpulkan data sensor lokal lalu meneruskannya melalui satu tautan RS-485 jarak jauh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan siklus baca sensor lokal (deterministik) dari siklus kirim jaringan</li>
    <li>Penyimpanan nilai terbaru di struct cache bersama yang konsisten</li>
    <li>Pengemasan frame telemetri terkompresi ringkas dilengkapi CRC-16</li>
    <li>Tanda kesegaran data (`data_age_ms`) agar penerima tahu bila sensor basi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Node gateway serial mengisolasi kerumitan kabel pendek I2C/SPI di dalam kotak sensor dan hanya mengekspos satu antarmuka RS-485 kokoh ke panel kendali utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap record data memuat: `[sensor_id][value][status_flags][age_ms]`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak sensor getaran membaca IMU lewat SPI 4 MHz di dalam enclosure lalu hanya mengirim ringkasan RMS setiap 100 ms melalui RS-485 115200 bps sehingga menghemat lebar pita bus hingga 95%. Latihan: mengapa flag `data_age_ms` atau validitas penting dikirim bersama nilai sensor? Jawaban: agar panel utama tidak mengambil keputusan dari angka lama saat sensor lokal sedang putus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gateway MQTT/IoT berbasis Wi-Fi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh bus utama (Bab 4, 6, 9, 10, 13). Rujukan: White (2024), Bab 2 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan transaksi mentah byte-per-byte I2C langsung melalui tautan RS-485 lambat.</p>
</details>
<details><summary><h3>B. Penanganan backpressure dan buffer overflow antar-bus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penanganan backpressure dan buffer overflow antar-bus pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hilangnya data penting ketika bus cepat (SPI 4 MHz) menyalurkan data ke bus lambat (UART 9600 bps).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan rasio laju produksi vs laju konsumsi</li>
    <li>Kebijakan drop data lama (ring overwrite) vs drop data baru</li>
    <li>Decimation/averaging sebelum dikirim ke tautan lambat</li>
    <li>Penggunaan flag overflow statistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Backpressure muncul ketika laju data masuk melebihi kapasitas keluar; tanpa kebijakan yang jelas, buffer segera penuh dan menimpa data secara tak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $R_{\text{masuk}} > R_{\text{keluar}}$, buffer ukuran $B$ penuh dalam waktu $T_{\text{full}} = B / (R_{\text{masuk}} - R_{\text{keluar}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stream sensor menghasilkan 2000 byte/detik menuju UART 9600 bps (maks 960 byte/detik); buffer 1040 byte pasti penuh dalam $1040 / (2000 - 960) = 1,0$ detik. Solusinya: naikkan baud rate ke 115200 bps atau rata-ratakan tiap 4 sampel. Latihan: untuk telemetri real-time operator, lebih baik mempertahankan data terbaru atau data tertua saat penuh? Jawaban: data terbaru (overwrite data lama), kecuali untuk log forensik peristiwa kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas flow control jendela geser TCP.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ring buffer Bab 3.A. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membesarkan ukuran buffer RAM tanpa batas alih-alih menyamakan laju produksi dan konsumsi.</p>
</details>
<details><summary><h3>C. Sinkronisasi waktu dan timestamping paket serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sinkronisasi waktu dan timestamping paket serial pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menandai waktu pengukuran tepat saat sensor selesai dibaca, bukan saat paket akhirnya tiba di penerima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan stempel waktu akuisisi vs stempel waktu terima</li>
    <li>Penghitung milidetik 32-bit lokal (`millis`) di tiap node</li>
    <li>Pengiriman delta waktu atau sinkronisasi berkala dari master</li>
    <li>Pengaruh jitter transmisi bus terhadap akurasi grafik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timestamping di sisi pengirim menghilangkan dampak keterlambatan antrean UART/RS-485 sehingga rekonstruksi urutan kejadian tetap akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan `t_acq = millis()` tepat saat data dibaca dari sensor dan sertakan field 4-byte unsigned tersebut dalam frame telemetri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket 1 tertunda 15 ms di antrean RS-485 sementara paket 2 tiba tepat waktu; berkat stempel waktu akuisisi, grafik di komputer tetap menempatkan keduanya pada jarak interval sejati 10 ms. Latihan: apa akibatnya bila PC memberi stempel waktu hanya saat byte masuk port COM? Jawaban: seluruh jitter antrean OS dan buffer USB tampak seolah fluktuasi waktu sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol sinkronisasi presisi PTP IEEE 1588.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi timebase timer Buku 61 Bab 6.C. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rollover stempel waktu 32-bit saat selisih dihitung tanpa aritmetika unsigned.</p>
</details>
<details><summary><h3>D. Strategi pembaruan parameter konfigurasi secara aman via serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas strategi pembaruan parameter konfigurasi secara aman via serial pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari konfigurasi setengah-jadi apabila daya padam atau kabel putus ketika teknisi mengirim parameter baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi rentang nilai sebelum menerima perintah tulis</li>
    <li>Pola commit dua tahap: simpan ke buffer staging, verifikasi CRC, baru salin</li>
    <li>Penyimpanan cadangan (double copy A/B) di EEPROM/Flash</li>
    <li>Balasan ACK/NACK eksplisit beserta kode alasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembaruan parameter atomik menjamin node tetap memiliki konfigurasi lama yang sah apabila transaksi tulis terhenti di tengah jalan akibat daya mati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terima seluruh struct konfigurasi ke buffer sementara. 2. Validasi CRC dan rentang fisik setiap field. 3. Tulis ke slot cadangan non-volatil. 4. Tukar penunjuk slot aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah batas arus maksimum motor dari 10 A menjadi 100 A secara salah ketik langsung ditolak oleh validasi rentang (`<= 15 A`) dan dibalas `ERR_OUT_OF_RANGE`. Latihan: mengapa dua salinan konfigurasi A/B dengan CRC jauh lebih aman daripada satu salinan? Jawaban: jika daya padam saat menimpa salinan A, salinan B masih utuh saat boot berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembaruan firmware penuh bootloader OTA.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penulisan EEPROM pada Bab 9.B. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menimpa parameter aktif di RAM dan EEPROM satu field demi satu field tanpa verifikasi akhir.</p>
</details>
<details><summary><h3>E. Keamanan dasar perintah serial terhadap perintah salah atau liar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keamanan dasar perintah serial terhadap perintah salah atau liar pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi aktuator mesin dari eksekusi perintah berbahaya akibat noise, kabel korslet, atau teks debug nyasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jalur CLI debug teks dari jalur kontrol biner</li>
    <li>Kewajiban header unik + panjang + CRC-16 pada seluruh perintah aktuator</li>
    <li>Token/kunci sederhana untuk membuka mode kalibrasi atau pabrik</li>
    <li>Batas waktu otomatis (dead-man timeout) yang mematikan aktuator bila koneksi putus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mencegah eksekusi perintah liar pada jalur serial bukan hanya soal peretasan, tetapi terutama melindungi mesin dari karakter sampah akibat noise listrik atau kesalahan operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib terapkan minimal 3 lapis: 1. Validasi CRC-16 penuh. 2. Validasi rentang fisik nilai. 3. Heartbeat timeout (matikan beban jika diam $> T_{\text{hb}}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah motor yang dikendalikan lewat perintah kecepatan serial otomatis kembali ke 0 RPM apabila tidak ada frame perintah valid diterima selama 1000 ms. Latihan: mengapa berbahaya mengirim pesan log debug `printf()` pada jalur UART yang sama dengan perintah biner? Jawaban: karena rangkaian karakter teks kebetulan dapat menyerupai header paket perintah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriptografi TLS/DTLS atau autentikasi sertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup arsitektur gateway sebelum dua studi kasus terpadu (Bab 16-17). Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perintah 1 byte tunggal (`'1'` = hidupkan pemanas) tanpa CRC dan tanpa heartbeat timeout.</p>
</details>
</details>
<details><summary><h2>Bab 16: Studi Kasus 1: Jaringan Telemetri UART dan RS-485 Multi-Node</h2></summary>
<details><summary><h3>A. Spesifikasi jaringan, topologi, dan pembagian alamat node</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas spesifikasi jaringan, topologi, dan pembagian alamat node pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang jaringan RS-485 half-duplex berisi 1 master dan 4 node sensor pada jalur kabel 120 meter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan baud rate 38400 bps (aman untuk 120 m kabel twisted pair 120 Ohm)</li>
    <li>Pengalamatan unik node `0x01` hingga `0x04`</li>
    <li>Pemasangan terminasi $120\,\Omega$ di master (ujung 1) dan node 4 (ujung 2)</li>
    <li>Fail-safe bias $560\,\Omega$ hanya di sisi master</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus pertama menggabungkan UART non-blocking (Bab 3), RS-485 (Bab 4), CRC-16 Modbus (Bab 10), dan protokol polling terstruktur (Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format bingkai: 8E1 (11 bit/karakter). Waktu 1 karakter: $11 / 38400 \approx 286,5\,\mu\text{s}$; jeda hening $T_{3,5} \approx 1,0$ ms (pakai batas aman $1,75$ ms).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang stub maksimum untuk masing-masing node dibatasi $<0,3$ m dari kabel utama daisy-chain agar tidak memicu pantulan. Latihan: berapa total resistor terminasi $120\,\Omega$ yang wajib terpasang di jaringan 5 perangkat ini? Jawaban: tepat 2 buah (di kedua ujung terluar kabel trunk).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas repeater RS-485.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, 3, 4, 10, dan 13. Rujukan: TI SLLA272D (2021), Bagian 3-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor terminasi di kelima node atau membentuk kabel bercabang bintang panjang.</p>
</details>
<details><summary><h3>B. Desain frame pesan biner lengkap dan perhitungan CRC-16</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas desain frame pesan biner lengkap dan perhitungan CRC-16 pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ICD ringkas beserta contoh vektor hex utuh untuk permintaan dan balasan node.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Request 8 byte: `[ADDR][CMD=0x03][REG_HI][REG_LO][QTY_HI][QTY_LO][CRC_LO][CRC_HI]`</li>
    <li>Response 9 byte untuk baca 2 register (suhu dan kelembapan)</li>
    <li>Penggunaan vektor uji baku CRC-16/MODBUS</li>
    <li>Peta skala integer (misal suhu dalam $0,1\,^\circ$C)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan integer berskala (fixed-point) seperti $0,1\,^\circ$C menjaga ukuran paket tetap ringkas dan menghindari perbedaan representasi float antar perangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu $26,5\,^\circ$C dikirim sebagai bilangan bulat bertanda `265` (`0x0109`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permintaan master ke node `0x02` membaca 2 register mulai `0x0000` menghasilkan 6 byte header `[02 03 00 00 00 02]` diikuti 2 byte CRC-16 Modbus LSB-first. Latihan: berapa waktu kirim murni permintaan 8 byte pada 38400 bps (8E1)? Jawaban: $8 \times 286,5\,\mu\text{s} \approx 2,29$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas enkripsi frame.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10.C, 10.E, dan 12.D. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim nilai suhu sebagai teks panjang ASCII ketika lebar pita jaringan terbatas.</p>
</details>
<details><summary><h3>C. Implementasi transceiver DE/RE dengan interupsi TC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas implementasi transceiver DE/RE dengan interupsi TC pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kendali arah half-duplex di firmware bekerja bersih tanpa memotong byte terakhir atau memicu tabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State machine: `IDLE -> TX_ACTIVE -> WAIT_TC -> RX_LISTEN`</li>
    <li>Penerimaan memakai DMA + IDLE line interrupt</li>
    <li>Pemastian jeda turnaround minimal 2 ms sebelum slave menyalakan DE</li>
    <li>Penanganan timeout 50 ms bila slave tidak membalas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memadukan interupsi `TC` saat kirim dan `DMA+IDLE` saat terima menjaga beban CPU sangat rendah sekaligus mencegah kerusakan ujung frame.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Set `DE = 1` via `BSRR`. 2. Mulai kirim TX buffer. 3. Saat ISR `TC` aktif, set `DE = 0`. 4. Aktifkan penerimaan DMA+IDLE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: total durasi transaksi 1 node sukses = $2,3$ ms (kirim) + $2,0$ ms (turnaround) + $2,6$ ms (balasan 9 byte) + $1,8$ ms (jeda) $\approx 8,7$ ms, sehingga keempat node terpantau penuh tiap $\sim 35$ ms ($>28$ Hz). Latihan: mengapa jeda turnaround 2 ms di slave sangat penting? Jawaban: untuk memberi waktu bagi master mematikan pin DE-nya sebelum slave mulai mendorong bus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver RTOS stream buffer.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.B, 3.C, dan 4.B. Rujukan: STMicroelectronics (2026), Bab 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode loopback lokal penerima yang menyebabkan node mendengar dan mengolah gema kirimannya sendiri.</p>
</details>
<details><summary><h3>D. Simulasi gangguan kabel dan pemulihan otomatis master</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas simulasi gangguan kabel dan pemulihan otomatis master pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perilaku sistem ketika satu node dicabut, kabel A/B korslet sesaat, atau terjadi injeksi CRC salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitung `fail_count` per node</li>
    <li>Tanda status `NODE_OFFLINE` setelah 3 kali timeout berturut-turut</li>
    <li>Pengurangan frekuensi polling node offline agar tidak memperlambat node sehat</li>
    <li>Pemulihan status `NODE_ONLINE` otomatis begitu balasan valid masuk lagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menangani node mati dengan elegan menjaga waktu siklus node lain tetap responsif sambil tetap memberi peluang node mati untuk kembali online secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika `node[i].offline == true`, poll node tersebut cukup 1 kali setiap 10 siklus normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika node 3 dimatikan, setelah 3 timeout (150 ms) master menandainya offline dan hanya memeriksanya tiap ~350 ms sementara node 1, 2, dan 4 tetap terpantau mulus di atas 20 Hz. Latihan: mengapa master tidak boleh berhenti mem-poll node yang sudah ditandai offline? Jawaban: agar sistem dapat pulih sendiri tanpa reset manual begitu teknisi menyambungkan kembali node 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alarm SMS atau email.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.E dan Bab 14.E. Rujukan: White (2024), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan seluruh polling jaringan atau memanggil `Error_Handler()` macet saat satu sensor remote tidak membalas.</p>
</details>
<details><summary><h3>E. Verifikasi akhir dengan adaptor USB-RS485 dan logic analyzer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas verifikasi akhir dengan adaptor USB-RS485 dan logic analyzer pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangkap bentuk gelombang diferensial dan dekode frame aktual untuk memastikan seluruh timing sesuai ICD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perekaman bersamaan jalur `TX`, `RX`, dan `DE` pada logic analyzer</li>
    <li>Pengukuran margin waktu antara akhir bit stop terakhir dan turunnya `DE`</li>
    <li>Verifikasi tidak ada karakter sampah saat bus idle</li>
    <li>Pencatatan statistik paket sukses vs error CRC selama uji jalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merekam sinyal `TX` dan `DE` berdampingan langsung menunjukkan apakah ada pemotongan bit stop atau keterlambatan melepas bus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan waktu `DE` turun berada minimal $10\text{--}100\,\mu\text{s}$ setelah bit stop terakhir selesai, dan jauh sebelum slave mulai membalas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangkapan logic analyzer membuktikan seluruh 4 node mencapai 10.000 transaksi berturut-turut dengan 0 error framing dan 0 error CRC. Latihan: apa gejala pada logic analyzer bila `DE` turun terlalu lambat setelah balasan slave sudah mulai? Jawaban: terjadi tumpang tindih sinyal `DE` master dan slave yang merusak byte awal respons.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi laboratorium EMC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1. Rujukan: TI SLLA272D (2021), Bagian 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membaca konsol PC tanpa memverifikasi sinyal `DE` terhadap bit stop aktual di logic analyzer.</p>
</details>
</details>
<details><summary><h2>Bab 17: Studi Kasus 2: Integrasi Multi-Sensor SPI dan I2C pada Satu Board</h2></summary>
<details><summary><h3>A. Arsitektur papan akuisisi: IMU (SPI), Suhu/Tekanan (I2C), Flash (SPI)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arsitektur papan akuisisi: IMU (SPI), Suhu/Tekanan (I2C), Flash (SPI) pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pembagian bus perangkat keras untuk sistem robotika bergerak yang menggabungkan perangkat cepat dan lambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bus `SPI1` (4 MHz) khusus IMU agar latensi gerak rendah</li>
    <li>Bus `SPI2` (8 MHz) atau berbagi dengan CS terpisah untuk Flash log</li>
    <li>Bus `I2C1` (400 kHz) untuk sensor suhu/tekanan (0x76) dan monitor daya baterai (0x40)</li>
    <li>Penyediaan header `UART1` debug CLI untuk diagnosa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus kedua mempraktikkan koeksistensi SPI (Bab 5-6) dan I2C (Bab 7-9) dalam satu mikrokontroler dengan jadwal baca yang tidak saling mengganggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utilisasi `I2C1` (400 kHz): barometer 20 Hz ($0,4$ ms/trx = $0,8\%$) + monitor daya 50 Hz ($0,3$ ms/trx = $1,5\%$), total hanya $2,3\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memisahkan IMU ke SPI memastikan pembacaan 6 sumbu (12 byte) selesai dalam $\sim 26\,\mu\text{s}$ pada 4 MHz sehingga loop kontrol keseimbangan 1 kHz punya sisa waktu melimpah. Latihan: mengapa monitor baterai dan barometer cocok di I2C? Jawaban: karena laju pembaruannya rendah (20-50 Hz) dan menghemat pin GPIO chip select.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Kalman filter orientasi IMU.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5, 6, 7, 8, 9, dan 12. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh perangkat termasuk log Flash berkecepatan tinggi di satu bus I2C.</p>
</details>
<details><summary><h3>B. Prosedur inisialisasi aman: bus recovery, scan, dan WHO_AM_I</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prosedur inisialisasi aman: bus recovery, scan, dan WHO_AM_I pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan urutan verifikasi perangkat keras otomatis setiap kali papan menyala sebelum masuk ke mode kendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan `i2c_bus_recovery()` 9 pulsa sebelum inisialisasi `I2C1`</li>
    <li>Pindai alamat `0x76` dan `0x40` lalu catat status aktif</li>
    <li>Baca register identitas `WHO_AM_I` IMU via `SPI1` dan JEDEC ID Flash via `SPI2`</li>
    <li>Laporkan ringkasan hasil boot ke terminal UART CLI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Self-test saat boot menangkap kesalahan solder, sensor rusak, atau kabel longgar dalam hitungan milidetik sebelum robot mulai bergerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Recovery I2C. 2. Init I2C & SPI. 3. Verifikasi semua ID chip. 4. Jika sensor kritis gagal, kunci status ke `SAFE_HALT`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesan boot `[0000045][INFO][BOOT] IMU=OK BARO=OK INA=OK FLASH=OK` langsung memberi kepastian bahwa seluruh jalur komunikasi sehat. Latihan: apa tindakan terbaik jika IMU gagal menjawab `WHO_AM_I` saat boot? Jawaban: tahan aktuator robot dalam kondisi mati dan tampilkan kode error alarm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian memori RAM penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.A, 8.D, 8.E, dan 11.D. Rujukan: NXP UM10204 (2021), Bagian 3.1.16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan loop kontrol menggunakan angka acak dari sensor yang gagal inisialisasi.</p>
</details>
<details><summary><h3>C. Pembacaan burst IMU (SPI) dan kompensasi endianness</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembacaan burst IMU (SPI) dan kompensasi endianness pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca 6 sumbu akselerometer/giroskop dalam satu transaksi burst dengan penggabungan byte bertanda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan Mode 3 SPI (`CPOL=1, CPHA=1`) sesuai datasheet IMU</li>
    <li>Penahanan CS LOW selama 1 byte perintah baca + 12 byte data</li>
    <li>Konversi dua byte big-endian menjadi `int16_t` bertanda</li>
    <li>Pengukuran durasi burst aktual di logic analyzer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan burst read menjaga seluruh data sumbu X, Y, Z berasal dari satu momen cuplik yang sama (atomic snapshot) di dalam register sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai bertanda 16-bit big-endian: `int16_t raw = (int16_t)(((uint16_t)buf[0] << 8) | buf[1])`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: byte mentah `[0xFF, 0x9C]` (big-endian) dikonversi menjadi `int16_t` bernilai `-100` (bukan `65436`). Latihan: mengapa casting ke `uint16_t` lebih dulu sebelum menggeser `<< 8` penting di bahasa C? Jawaban: untuk menghindari perilaku undefined shift pada bilangan bertanda negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi bias giroskop penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.C, 5.B, dan 6.A. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan `buf[0]` dan `buf[1]` memakai tipe `uint16_t` sehingga angka negatif dibaca melonjak jadi puluhan ribu.</p>
</details>
<details><summary><h3>D. Logging berkala ke Flash SPI tanpa memblokir pembacaan sensor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas logging berkala ke Flash SPI tanpa memblokir pembacaan sensor pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan data ringkasan setiap 10 ms ke buffer RAM lalu menuliskannya ke halaman 256 byte Flash hanya saat buffer penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengemasan record biner 16 byte per sampel</li>
    <li>Penulisan halaman 256 byte (16 record) sekaligus setiap 160 ms</li>
    <li>Pemantauan bit sibuk `WIP` secara non-blocking antar iterasi loop</li>
    <li>Pencegahan wrap-around batas halaman 256 byte</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengumpulkan 16 sampel ke RAM sebelum memprogram 1 halaman Flash mengurangi jumlah perintah `WREN/PAGE_PROGRAM` hingga 16x dan menjaga waktu respons sensor tetap mulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas Flash 4 MB (4.194.304 byte) menyimpan $4194304 / 16 = 262144$ sampel; pada laju 100 Hz cukup untuk $\approx 43,7$ menit log.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis 1 halaman 256 byte memakan waktu internal $t_{\text{PP}} \approx 1,5$ ms di dalam chip Flash; selama waktu tersebut CPU tetap membaca IMU lewat `SPI1` tanpa terhambat. Latihan: mengapa kita tidak boleh memanggil `while(flash_busy())` di dalam loop kendali 1 kHz? Jawaban: karena penantian 1,5 ms akan melewatkan 1 hingga 2 siklus kontrol motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format file FAT32 atau kartu SD.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.C dan Bab 15.B. Rujukan: White (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan operasi `SECTOR_ERASE` 4 KB di dalam siklus kendali real-time.</p>
</details>
<details><summary><h3>E. Diagnostik CLI dan ekspor data terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas diagnostik CLI dan ekspor data terverifikasi pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan perintah terminal serial untuk melihat status seluruh bus dan mengunduh hasil log Flash ke PC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perintah `sensors` menampilkan bacaan terbaru dan umur data</li>
    <li>Perintah `busstat` menampilkan statistik `err_nack`, `err_timeout`, dan `err_crc`</li>
    <li>Perintah `dump` mengalirkan isi Flash dengan CRC per blok</li>
    <li>Verifikasi integritas akhir di skrip Python PC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengintegrasikan CLI diagnostik menjadikan papan prototipe mudah dipantau di lapangan tanpa membongkar casing atau menempelkan debugger SWD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kirim blok 256 byte diikuti 2 byte CRC-16 Modbus sehingga PC dapat memverifikasi setiap halaman log yang diunduh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi mengetik `busstat` dan melihat `I2C_NACK=0 I2C_TIMEOUT=0 SPI_ERR=0`, memastikan seluruh bus berjalan bersih selama uji jalan 30 menit. Latihan: apa keuntungan memverifikasi CRC per blok saat mengunduh log? Jawaban: bila terjadi 1 byte rusak di kabel USB-UART, hanya blok tersebut yang diminta ulang tanpa mengulang seluruh 4 MB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka grafis desktop.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 2 sebelum bank soal evaluasi (Bab 18). Rujukan: White (2024), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim isi Flash 4 MB sekaligus tanpa mekanisme verifikasi blok atau CRC.</p>
</details>
</details>
<details><summary><h2>Bab 18: Bank Soal Evaluasi Terpadu dan Daftar Periksa Desain Serial</h2></summary>
<details><summary><h3>A. Soal evaluasi UART, baud rate, dan ring buffer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi UART, baud rate, dan ring buffer pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan waktu kirim, pembagi BRR, galat baud rate, dan kapasitas ring buffer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Durasi pengiriman 40 byte format 8N1 pada 19200 bps</li>
    <li>Perhitungan `USARTDIV` dan galat pada clock 48 MHz</li>
    <li>Kapasitas waktu tunda ring buffer 128 byte pada 57600 bps</li>
    <li>Evaluasi risiko penurunan `DE` RS-485 pada `TXE`</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi Bab 18.A memakai angka skenario baru untuk memastikan penguasaan hitungan dasar komunikasi asinkron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $T_{\text{byte}} = 10 / \text{baud}$ (8N1) dan $\text{USARTDIV} = f_{\text{PCLK}} / (16 \cdot \text{baud})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: berapa waktu kirim 40 byte format 8N1 pada 19200 bps? Jawaban: $40 \times 10 / 19200 \approx 20,83$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 2 hingga Bab 3. Rujukan: STMicroelectronics (2026), Bab 30.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagi 8 bit per byte untuk format UART 8N1.</p>
</details>
<details><summary><h3>B. Soal evaluasi RS-485, terminasi, dan fail-safe bias</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi RS-485, terminasi, dan fail-safe bias pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji penentuan jumlah terminasi, panjang stub, unit load, dan resistor bias.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan jumlah node maksimum untuk transceiver 1/4 UL</li>
    <li>Perhitungan tegangan bias $V_{AB}$ untuk resistor tertentu</li>
    <li>Evaluasi dampak memasang terminasi ganda paralel</li>
    <li>Jeda hening Modbus RTU $T_{3,5}$ pada 9600 bps</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal menekankan ketepatan lapisan fisik RS-485 di lingkungan pabrik industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $N_{\text{maks}} = 32 / \text{UL}$ dan $V_{AB} = V_{\text{CC}} R_{\text{eq}} / (2 R_{\text{bias}} + R_{\text{eq}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: berapa jumlah node maksimum pada satu segmen RS-485 memakai transceiver 1/4 Unit Load? Jawaban: $32 / (1/4) = 128$ node.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 4 dan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 4 dan Bab 13. Rujukan: TI SLLA272D (2021), Bagian 2 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung beban terminasi hanya dengan satu resistor $120\,\Omega$ padahal ujung kabel terpasang dua buah ($60\,\Omega$).</p>
</details>
<details><summary><h3>C. Soal evaluasi SPI: mode CPOL/CPHA dan waktu transfer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi SPI: mode CPOL/CPHA dan waktu transfer pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji pemilihan mode clock, kebutuhan pin CS, dan durasi baca burst.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi tepi sample untuk Mode 2 (`CPOL=1, CPHA=0`)</li>
    <li>Jumlah pin untuk 6 slave SPI independen vs daisy-chain</li>
    <li>Waktu transfer 1024 byte pada SPI 8 MHz</li>
    <li>Pemahaman fungsi `SSM/SSI` pada STM32</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi menyatukan aspek logika clock, pinout, dan waktu transmisi SPI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $T = (8 \cdot N) / f_{\text{SCK}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: berapa durasi murni membaca 1024 byte dari memori Flash SPI pada clock 8 MHz? Jawaban: $1024 \times 8 / (8\times 10^6) = 1,024$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 5 hingga Bab 6. Rujukan: STMicroelectronics (2026), Bab 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung dummy byte header perintah saat memperkirakan waktu transaksi nyata.</p>
</details>
<details><summary><h3>D. Soal evaluasi I2C: pull-up, alamat 7-bit, dan recovery</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas soal evaluasi I2C: pull-up, alamat 7-bit, dan recovery pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perhitungan $R_{p,\text{min}}/R_{p,\text{maks}}$, pengemasan alamat R/W, dan durasi byte.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang pull-up 3,3 V untuk Standard Mode 100 kHz ($C_b = 150$ pF)</li>
    <li>Konversi alamat 7-bit `0x48` menjadi byte tulis dan baca</li>
    <li>Waktu 1 byte termasuk ACK pada 400 kHz</li>
    <li>Prosedur pulsa pemulihan saat SDA tertahan LOW</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi menguji ketelitian rumus NXP UM10204 agar desain fisik I2C selalu aman dan bekerja stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $R_{p,\text{min}} = (V_{\text{DD}} - V_{\text{OL}})/I_{\text{OL}}$ dan $R_{p,\text{maks}} = t_r / (0,8473 \cdot C_b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sensor I2C memiliki alamat 7-bit `0x48`. Berapa byte alamat untuk menulis dan membaca? Jawaban: tulis `0x90`, baca `0x91`.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 7 hingga Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 7 hingga Bab 9. Rujukan: NXP UM10204 (2021), Bagian 3 dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $t_r = 300$ ns (Fast Mode) untuk perhitungan Standard Mode atau sebaliknya.</p>
</details>
<details><summary><h3>E. Daftar periksa akhir sebelum produksi desain komunikasi serial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa akhir sebelum produksi desain komunikasi serial pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan daftar verifikasi komprehensif untuk seluruh jalur UART, RS-485, SPI, dan I2C sebelum cetak PCB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan resistor pull-up I2C, pull-up CS SPI, dan terminasi/bias RS-485 terpasang benar</li>
    <li>Pastikan kompatibilitas tegangan dan referensi GND bersama atau isolator</li>
    <li>Pastikan seluruh protokol dilengkapi timeout, CRC/validasi, dan pemulihan bus</li>
    <li>Pastikan tersedia header debug dan titik uji pada jalur utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir meminimalkan risiko revisi PCB mahal akibat kesalahan antarmuka serial dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit skematik satu per satu terhadap ICD dan datasheet. 2. Konfirmasi ketersediaan driver transceiver serta polaritas label A/B. 3. Pastikan test point `GND, TX, RX, SCK, SDA, SCL` mudah dijangkau probe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sebuah papan memiliki 1 jalur I2C tanpa pull-up eksternal dan 1 port RS-485 dengan resistor $120\,\Omega$ dipasang pada 4 cabang bintang. Apa perbaikan wajib sebelum produksi? Jawaban: tambahkan pull-up eksternal yang sesuai pada SDA/SCL, ubah RS-485 ke daisy-chain dengan stub pendek, dan pasang terminasi $120\,\Omega$ hanya di kedua ujung utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji sertifikasi FCC/CE penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 62 dan menyiapkan jembatan ke sistem operasi RTOS (Buku 63). Rujukan: White (2024), Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji disconnect/recovery dan label polaritas konektor pada dokumentasi perakitan pabrik.</p>
</details>
</details>
