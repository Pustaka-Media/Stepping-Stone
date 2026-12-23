<h1>Di Dalam Mikrokontroler: Arsitektur CPU, Memori, dan Periferal</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Sistem Tertanam dan Mikrokontroler | Blueprint Buku 59 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Mikrokontroler (MCU) versus mikroprosesor; arsitektur populer (8051, AVR, PIC, ARM Cortex-M); inti CPU (register, ALU, stack pointer); memori (Flash, SRAM, EEPROM); GPIO, timer/counter, watchdog, dan ADC internal; bus internal dan memory-mapped I/O; interrupt controller; boot process dan reset vector; kriteria pemilihan MCU (kecepatan, memori, package, daya). TIDAK membahas organisasi komputer tingkat mikroprosesor penuh (milik bidang 08 ILMU KOMPUTER), tidak membahas arsitektur elektronik digital dan desain chip (milik bidang 04 KELISTRIKAN), dan tidak membahas mikroprosesor aplikasi (milik bidang 04 dan 08).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Arm. (2021). <em>ARMv7-M Architecture Reference Manual</em> (DDI 0403E.e). Cambridge: Arm Limited.</li>
<li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (Ed. 3). Oxford: Newnes/Elsevier.</li>
<li>Mazidi, M. A., Naimi, S., &amp; Naimi, S. (2017). <em>AVR Microcontroller and Embedded Systems: Using Assembly and C</em> (Ed. 2). MicroDigitalEd.</li>
<li>Valvano, J. W. (2016). <em>Embedded Systems: Introduction to ARM Cortex-M Microcontrollers</em> (Vol. 1, Ed. 5). Austin: Jonathan W. Valvano.</li>
<li>Barr, M., &amp; Massa, A. (2006). <em>Programming Embedded Systems: With C and GNU Development Tools</em> (Ed. 2). Sebastopol: O'Reilly Media.</li>
<li>Waterman, A., &amp; Asanović, K. (2019). <em>The RISC-V Instruction Set Manual, Volume I: Unprivileged ISA</em>. RISC-V Foundation.</li>
<li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (Ed. 5). New York: McGraw-Hill.</li>
<li>Alciatore, D. G., &amp; Histand, M. B. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (Ed. 5). New York: McGraw-Hill.</li>
<li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (Ed. 5). Cham: Springer.</li>
</ul>

<h2>Daftar Bab Buku 59</h2>

<details>
<summary><h2>Bab 1: Kedudukan Mikrokontroler dalam Sistem Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan mikrokontroler (MCU) terhadap mikroprosesor (MPU) serta memetakan perannya pada mesin cerdas.</p>
  <details>
  <summary><h3>A. Perbedaan Fundamental MCU dan Mikroprosesor (MPU)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan arsitektur <em>single-chip</em> mikrokontroler dengan mikroprosesor berbasis memori eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arsitektur <em>single-chip</em> mikrokontroler dengan mikroprosesor berbasis memori eksternal.</p>
  <h4>Poin bahasan</h4><p><strong>Mikrokontroler (MCU)</strong> menyatukan inti CPU, Flash, SRAM, clock, dan periferal (GPIO, timer, ADC) dalam satu chip tunggal untuk kendali deterministik berdaya rendah. <strong>Mikroprosesor (MPU)</strong> mengandalkan DRAM/Flash eksternal untuk menjalankan OS penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks integrasi MCU mengurangi ukuran PCB, biaya BOM, dan latensi interupsi dibandingkan sistem MPU multi-chip (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kebutuhan kendali: waktu nyata ketat vs antarmuka grafis berat. 2. Pilih MCU jika RAM kurang dari 1 MB tanpa OS desktop. 3. Pilih MPU jika perlu Linux penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengendali motor pompa 20 kHz cukup memakai ARM Cortex-M4 (<code>168 MHz</code>, daya <code>~100 mW</code>), bukan prosesor aplikasi 1,5 GHz. Latihan: sebutkan dua alasan MCU lebih cepat merespons interupsi darurat dibanding MPU ber-OS penuh.</p>
  <h4>Batas Cakupan</h4><p>Fondasi sebelum membahas inti CPU Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mendasari matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih MPU berdaya besar hanya untuk menyalakan katup solenoid dan membaca dua sensor suhu.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga Arsitektur Populer: 8051, AVR, PIC, dan ARM Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan posisi historis dan industri antara MCU 8-bit klasik dan 32-bit modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi historis dan industri antara MCU 8-bit klasik dan 32-bit modern.</p>
  <h4>Poin bahasan</h4><p>Arsitektur <strong>8051</strong> populer untuk kendali biaya sangat rendah; <strong>AVR</strong> (ATmega) dikenal lewat eksekusi 1 siklus dan ekosistem edukasi; <strong>PIC</strong> unggul dalam periferal analog/kontrol industri; <strong>ARM Cortex-M</strong> mendominasi pasar 32-bit modern lintas vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar jalur data menentukan efisiensi aritmetika: 8-bit memproses rentang <code>0–255</code> per instruksi, sedangkan 32-bit memproses hingga <code>4,29×10⁹</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung penjumlahan 32-bit: MCU 8-bit butuh ≥ 4 instruksi berantai. 2. MCU 32-bit (Cortex-M) selesai dalam 1 siklus ALU.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk filter PID <em>floating-point</em> kecepatan tinggi, Cortex-M4F (dengan FPU) jauh melampaui AVR 8-bit 16 MHz. Latihan: kapan MCU 8-bit masih menjadi pilihan paling masuk akal secara biaya?</p>
  <h4>Batas Cakupan</h4><p>Peta perbandingan arsitektur Bab 12–13.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh MCU 8-bit sudah usang dan tidak lagi dipakai di peralatan rumah tangga.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Harvard versus Von Neumann</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan dampak pemisahan bus instruksi dan data terhadap kecepatan eksekusi program.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak pemisahan bus instruksi dan data terhadap kecepatan eksekusi program.</p>
  <h4>Poin bahasan</h4><p><strong>Von Neumann</strong> memakai satu bus bersama untuk kode program dan data (hemat jalur, rawan antrean <em>bottleneck</em>). <strong>Harvard</strong> memisahkan bus instruksi (Flash) dan bus data (SRAM) sehingga pengambilan instruksi dan data berjalan paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju keluaran paralel meningkat mendekati 1 instruksi per siklus clock pada model <em>Modified Harvard</em> (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bus I-Code mengambil instruksi <code>LDR</code> dari Flash. 2. Bersamaan di siklus sama, bus D-Code/System membaca data dari SRAM.</p>
  <h4>Contoh &amp; latihan</h4><p>ARM Cortex-M mengadopsi struktur <em>Modified Harvard</em> dengan ruang alamat tunggal terpadu 4 GB agar pointer C tetap mudah dipakai. Latihan: mengapa arsitektur Harvard murni menyulitkan akses konstanta di Flash?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan dasar bus internal Bab 6.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan memori Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu bus tunggal tidak memengaruhi kecepatan eksekusi loop ketat.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Determinisme Waktu Nyata (Real-Time)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan kecepatan rata-rata dengan jaminan batas atas waktu respons (<em>worst-case latency</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kecepatan rata-rata dengan jaminan batas atas waktu respons (<em>worst-case latency</em>).</p>
  <h4>Poin bahasan</h4><p>Sistem <strong>real-time</strong> tidak selalu berarti sangat cepat, melainkan <strong>pasti tepat waktu</strong>. Eksekusi tanpa <em>cache miss</em> besar atau OS non-preemptif memastikan batas keterlambatan terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas waktu nyata <code>t_respons ≤ t_deadline</code>; pada kontrol PWM 20 kHz, periode total <code>T = 1 / 20.000 = 50 µs</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi kontrol <code>f_c = 10 kHz</code> → <code>T = 100 µs</code>. 2. Waktu ISR wajib di bawah <code>100 µs</code> (margin aman <code>≤ 50 µs</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PLC atau MCU 48 MHz deterministik jauh lebih aman mengendalikan aktuator rem daripada CPU desktop 3 GHz yang sesekali tertunda garbage collection. Latihan: hitung anggaran waktu satu siklus pada loop kontrol <code>25 kHz</code>.</p>
  <h4>Batas Cakupan</h4><p>Menjiwai pembahasan interupsi Bab 7.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada desain sistem kendali Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kinerja kendali hanya dari clock MHz tanpa memperhitungkan latensi interupsi terburuk.</p>
  </details>
  <details>
  <summary><h3>E. Ekosistem Pengembangan: CMSIS, HAL, dan Bare-Metal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali lapisan abstraksi perangkat lunak yang menghubungkan kode C dengan register perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali lapisan abstraksi perangkat lunak yang menghubungkan kode C dengan register perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Pemrograman <strong>bare-metal</strong> menulis langsung ke register alamat memori (cepat, ukuran kode kecil). <strong>HAL/LL</strong> menyediakan fungsi siap pakai lintas chip. <strong>CMSIS</strong> menstandarkan akses inti prosesor pada seluruh ARM Cortex-M.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan CMSIS menyatukan nama register inti (NVIC, SysTick, SCB) lintas vendor seperti ST, NXP, dan Infineon (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lapisan bawah: Register HW / CMSIS. 2. Lapisan tengah: Driver HAL/LL. 3. Lapisan atas: Logika aplikasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Memulai dari abstraksi HAL mempercepat prototipe, namun driver waktu-kritis tetap sering dioptimalkan dengan register langsung. Latihan: sebutkan satu risiko bila terlalu bergantung pada pustaka HAL berat di MCU ber-Flash 16 KB.</p>
  <h4>Batas Cakupan</h4><p>Menjembatani arsitektur perangkat keras ke pemrograman C.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Buku 60 (Embedded C).</p>
  <h4>Kesalahan umum</h4><p>Mencampur pemanggilan HAL lambat berulang di dalam ISR frekuensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Inti CPU: Register, ALU, dan Pipeline</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagian internal inti prosesor yang mengeksekusi operasi aritmetika, logika, dan perpindahan data.</p>
  <details>
  <summary><h3>A. Register Serba Guna (R0–R12) dan Register Khusus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali fungsi register cepat di dalam inti CPU yang menyimpan operand sebelum diolah ALU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fungsi register cepat di dalam inti CPU yang menyimpan operand sebelum diolah ALU.</p>
  <h4>Poin bahasan</h4><p>Pada ARM Cortex-M terdapat 13 register serba guna (<strong>R0–R12</strong>), <strong>SP (R13)</strong> (<em>Stack Pointer</em>), <strong>LR (R14)</strong> (<em>Link Register</em> — menyimpan alamat kembali fungsi), dan <strong>PC (R15)</strong> (<em>Program Counter</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi langsung antar register selesai dalam 1 siklus clock tanpa menunggu akses memori lambat (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat memanggil subrutin, CPU menyalin alamat instruksi berikut ke <code>LR</code>. 2. Saat selesai, <code>BX LR</code> mengembalikan <code>PC</code> ke pemanggil.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami peran <code>PC</code>, <code>LR</code>, dan <code>SP</code> sangat penting saat membaca <em>stack trace</em> atau menangani <em>HardFault</em>. Latihan: apa yang terjadi jika nilai <code>LR</code> tertimpa saat memanggil fungsi bersarang tanpa disimpan ke stack?</p>
  <h4>Batas Cakupan</h4><p>Dasar kerja subrutin dan interupsi.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada proses boot Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira variabel global langsung diproses di dalam SRAM tanpa dimuat ke register CPU.</p>
  </details>
  <details>
  <summary><h3>B. Arithmetic Logic Unit (ALU) dan Flag Status (APSR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan operasi tambah, kurang, geser bit, logika, serta bendera hasil komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan operasi tambah, kurang, geser bit, logika, serta bendera hasil komputasi.</p>
  <h4>Poin bahasan</h4><p><strong>ALU</strong> menjalankan perhitungan aritmetika dan operasi logika bitwise. Hasilnya memperbarui bit flag pada <strong>APSR</strong>: <strong>N</strong> (negatif), <strong>Z</strong> (nol), <strong>C</strong> (<em>carry</em> tanpa tanda), dan <strong>V</strong> (<em>overflow</em> bertanda).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bilangan bertanda 32-bit <em>two&#x27;s complement</em> berada di <code>−2³¹</code> hingga <code>+2³¹ − 1</code> (<code>−2.147.483.648</code> s.d. <code>+2.147.483.647</code>) (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan <code>0x7FFFFFFF + 1</code> → hasil <code>0x80000000</code>. 2. Flag <code>V = 1</code> (overflow bertanda) dan <code>N = 1</code> aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Flag <code>Z</code> dan <code>C</code> dipakai langsung oleh instruksi cabang bersyarat seperti <code>BEQ</code> atau <code>BGT</code>. Latihan: sebutkan perbedaan antara flag <em>Carry</em> (<code>C</code>) dan <em>Overflow</em> (<code>V</code>).</p>
  <h4>Batas Cakupan</h4><p>Dasar komputasi inti MCU.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan aritmetika fixed-point.</p>
  <h4>Kesalahan umum</h4><p>Memakai variabel bertanda 16-bit (<code>−32.768</code> s.d. <code>32.767</code>) untuk mencacah pulsa encoder hingga <code>50.000</code>.</p>
  </details>
  <details>
  <summary><h3>C. Stack Pointer (MSP/PSP) dan Operasi Push/Pop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara CPU mengelola penyimpanan sementara variabel lokal, parameter, dan konteks interupsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara CPU mengelola penyimpanan sementara variabel lokal, parameter, dan konteks interupsi.</p>
  <h4>Poin bahasan</h4><p><strong>Stack</strong> bekerja dengan prinsip LIFO (<em>Last-In, First-Out</em>) dan umumnya tumbuh ke arah <strong>alamat memori rendah</strong> (<em>full descending</em>). Cortex-M menyediakan <strong>MSP</strong> (untuk OS/ISR) dan <strong>PSP</strong> (untuk thread aplikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap <em>push</em> register 32-bit menurunkan <code>SP</code> sebesar <code>4 byte</code>; <em>pop</em> menaikkannya <code>4 byte</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>SP</code> awal = <code>0x20002000</code>. 2. Push 4 register (<code>16 byte</code>). 3. <code>SP</code> baru = <code>0x20001FF0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi rekursif dalam atau array lokal besar di dalam stack cepat memicu <strong>stack overflow</strong> yang menimpa variabel global. Latihan: hitung sisa ruang stack jika ukuran stack 1 KB dan 8 fungsi bersarang masing-masing memakai 96 byte.</p>
  <h4>Batas Cakupan</h4><p>Kritis untuk keamanan memori tertanam.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke tata letak SRAM Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mendeklarasikan buffer lokal <code>uint8_t buf[2048]</code> di dalam fungsi dengan ukuran stack total hanya <code>1.024 byte</code>.</p>
  </details>
  <details>
  <summary><h3>D. Pipeline Instruksi 3-Tahap (Fetch, Decode, Execute)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana tumpang tindih tiga tahap meningkatkan laju eksekusi instruksi per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana tumpang tindih tiga tahap meningkatkan laju eksekusi instruksi per detik.</p>
  <h4>Poin bahasan</h4><p>Selagi instruksi ke-1 sedang <strong>Execute</strong>, instruksi ke-2 berada di tahap <strong>Decode</strong>, dan instruksi ke-3 sedang <strong>Fetch</strong>. Teknik ini mendekatkan kinerja ke 1 instruksi per siklus clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Penalti cabang (<em>branch penalty</em>) muncul ketika instruksi lompat mengosongkan isi pipeline (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siklus 1: Fetch I1. 2. Siklus 2: Decode I1 + Fetch I2. 3. Siklus 3: Execute I1 + Decode I2 + Fetch I3.</p>
  <h4>Contoh &amp; latihan</h4><p>Branch prediction atau instruksi kondisional (IT block di Thumb-2) meminimalkan pengosongan pipeline pada loop pendek. Latihan: mengapa <code>PC</code> saat eksekusi selalu sedikit di depan alamat instruksi yang sedang dijalankan?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan arsitektur kecepatan inti.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan memori Flash wait-state Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tiap instruksi membutuhkan waktu tetap tanpa memperhitungkan jeda lompatan dan wait-state.</p>
  </details>
  <details>
  <summary><h3>E. Set Instruksi Thumb-2 dan Efisiensi Kepadatan Kode</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa penggabungan instruksi 16-bit dan 32-bit menghemat kapasitas Flash.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa penggabungan instruksi 16-bit dan 32-bit menghemat kapasitas Flash.</p>
  <h4>Poin bahasan</h4><p>ARM Cortex-M menjalankan set instruksi <strong>Thumb-2</strong> yang memadukan kode 16-bit ringkas dengan instruksi 32-bit bertenaga. Hasilnya adalah ukuran program jauh lebih kecil dibanding set 32-bit murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan kode tinggi menurunkan penggunaan Flash sekitar <code>25%–35%</code> sekaligus menekan kebutuhan daya pengambilan instruksi (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ukuran fungsi kendali PID dalam ARM 32-bit vs Thumb-2. 2. Thumb-2 memakai lebih sedikit byte untuk kinerja setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Kepadatan tinggi juga membuat lebih banyak instruksi masuk ke <em>prefetch buffer</em> Flash berkecepatan tinggi. Latihan: sebutkan dampak penghematan ruang Flash terhadap biaya pemilihan varian chip MCU.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan arsitektur 32-bit modern.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 tentang kapasitas Flash.</p>
  <h4>Kesalahan umum</h4><p>Menulis instruksi mode ARM 32-bit lama pada prosesor Cortex-M yang hanya mendukung Thumb.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Clock System, Oscillator, dan Manajemen Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembangkitan detak sistem (clock tree), PLL, serta mode tidur untuk menghemat energi baterai.</p>
  <details>
  <summary><h3>A. Osilator Internal RC versus Kristal Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan akurasi frekuensi, biaya, dan waktu nyala berbagai sumber clock MCU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi frekuensi, biaya, dan waktu nyala berbagai sumber clock MCU.</p>
  <h4>Poin bahasan</h4><p><strong>Internal RC (HSI)</strong> hemat biaya, tidak butuh komponen luar, dan bangun cepat, tetapi akurasinya sekitar <code>±1%</code> terhadap suhu. <strong>Kristal kuarsa eksternal (HSE)</strong> sangat presisi (<code>±10–50 ppm</code>), wajib untuk USB, CAN, atau UART cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Error baud rate UART total wajib di bawah <code>±2%–3%</code> agar sampling bit tidak meleset di akhir byte (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih HSI <code>8 MHz</code> untuk aplikasi LED/sensor lambat. 2. Pilih kristal <code>8 MHz</code> atau <code>16 MHz</code> untuk komunikasi CAN/USB.</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal 32,768 kHz khusus (LSE) dipakai untuk <em>Real-Time Clock</em> (RTC) karena tepat bernilai <code>2¹⁵ Hz</code> sehingga mudah dibagi tepat menjadi 1 Hz. Latihan: berapa drift waktu per hari bila jam RTC meleset <code>±20 ppm</code>?</p>
  <h4>Batas Cakupan</h4><p>Dasar penentuan timing periferal.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada timer Bab 5 dan UART Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai osilator RC internal murah tanpa kalibrasi untuk komunikasi CAN bus jarak jauh.</p>
  </details>
  <details>
  <summary><h3>B. Phase-Locked Loop (PLL) dan Prescaler Clock Tree</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung frekuensi akhir CPU dan bus periferal dari pembagi dan pengali PLL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi akhir CPU dan bus periferal dari pembagi dan pengali PLL.</p>
  <h4>Poin bahasan</h4><p><strong>PLL</strong> mengalikan frekuensi osilator rendah (misal <code>8 MHz</code>) menjadi clock inti tinggi (misal <code>72 MHz</code> atau <code>168 MHz</code>), lalu <strong>prescaler</strong> membagi frekuensi tersebut sesuai batas masing-masing bus (AHB, APB1, APB2).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi inti: <code>f_sys = f_in × (N / M) / P</code>, dengan <code>N, M, P</code> faktor konfigurasi integer PLL (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>f_in = 8 MHz</code>, <code>M = 4</code>, <code>N = 168</code>, <code>P = 2</code>. 2. <code>f_vco = (8 / 4) × 168 = 336 MHz</code>. 3. <code>f_sys = 336 / 2 = 168 MHz</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas bus periferal (seperti APB1 maks <code>42 MHz</code>) wajib dipatuhi agar peripheral timer atau I2C tidak gagal bekerja. Latihan: hitung <code>f_sys</code> bila <code>f_in = 16 MHz</code>, <code>M = 8</code>, <code>N = 120</code>, <code>P = 2</code>.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi dasar saat proses startup.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 8 tentang boot.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan clock CPU ke maksimum tanpa mengaktifkan <em>wait-state</em> memori Flash.</p>
  </details>
  <details>
  <summary><h3>C. Daya Dinamis versus Daya Statis (Kebocoran)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan pengaruh langsung frekuensi clock dan tegangan suplai terhadap konsumsi arus chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh langsung frekuensi clock dan tegangan suplai terhadap konsumsi arus chip.</p>
  <h4>Poin bahasan</h4><p>Daya dinamis rangkaian CMOS sebanding dengan frekuensi switching dan kuadrat tegangan suplai. Daya statis berasal dari arus bocor transistor yang naik tajam saat suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan daya dinamis: <code>P_din = C_L × V_dd² × f_clk</code>, dengan <code>C_L</code> kapasitansi efektif (F) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan <code>V_dd</code> dari <code>3,3 V</code> ke <code>1,8 V</code>. 2. Daya dinamis turun sebesar <code>(1,8 / 3,3)² ≈ 0,297</code> (hemat ~70%).</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan frekuensi clock saat sistem diam sama pentingnya dengan mematikan periferal yang tidak terpakai (<em>clock gating</em>). Latihan: hitung persentase penghematan daya dinamis bila <code>f_clk</code> diturunkan dari <code>100 MHz</code> ke <code>25 MHz</code>.</p>
  <h4>Batas Cakupan</h4><p>Fondasi desain bertenaga baterai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan seluruh clock periferal sejak startup meskipun hanya dua modul yang benar-benar dipakai.</p>
  </details>
  <details>
  <summary><h3>D. Mode Hemat Daya: Sleep, Stop, dan Standby</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih kedalaman mode tidur berdasarkan keseimbangan konsumsi arus dan waktu bangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kedalaman mode tidur berdasarkan keseimbangan konsumsi arus dan waktu bangun.</p>
  <h4>Poin bahasan</h4><p><strong>Sleep</strong> mematikan clock CPU namun periferal tetap jalan (bangun nanodetik–mikrodetik). <strong>Stop</strong> mematikan osilator utama sambil menahan isi SRAM (arus µA). <strong>Standby</strong> mematikan SRAM &amp; regulator inti (arus sub-µA, bangun lewat reset).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rata-rata siklus <code>I_avg = (I_aktif × t_aktif + I_tidur × t_tidur) / T_total</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktif <code>20 mA</code> selama <code>10 ms</code>, Stop <code>5 µA</code> selama <code>990 ms</code> (<code>T = 1 s</code>). 2. <code>I_avg = (0,2 + 0,00495) ≈ 0,205 mA</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan baterai <code>2.000 mAh</code>, arus rata-rata <code>0,205 mA</code> bertahan sekitar <code>9.756 jam</code> (lebih dari 1 tahun). Latihan: hitung perkiraan umur baterai <code>1.000 mAh</code> bila <code>I_avg = 100 µA</code>.</p>
  <h4>Batas Cakupan</h4><p>Kunci umur panjang sensor nirkabel IoT.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan LED indikator daya menyala terus <code>5 mA</code> di papan sensor yang dioptimalkan ke mode Stop <code>5 µA</code>.</p>
  </details>
  <details>
  <summary><h3>E. Clock Security System (CSS) dan Deteksi Gagal Osilator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjamin sistem kembali aman saat kristal eksternal berhenti akibat getaran atau retak solder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin sistem kembali aman saat kristal eksternal berhenti akibat getaran atau retak solder.</p>
  <h4>Poin bahasan</h4><p><strong>CSS</strong> memantau detak kristal eksternal secara perangkat keras; bila kristal mati mendadak, CSS otomatis memindah clock sistem ke osilator internal RC dan memicu interupsi <em>Non-Maskable</em> (NMI).</p>
  <h4>Definisi &amp; notasi</h4><p>Peralihan otomatis mencegah CPU macet total (<em>hang</em>) di lapangan industri bergetar tinggi (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan CSS setelah kristal stabil. 2. Di handler NMI, matikan aktuator berbahaya. 3. Nyalakan kode peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Fitur CSS wajib aktif pada pengendali mesin pemanas, pompa tekanan tinggi, atau sistem otomotif. Latihan: mengapa deteksi gagal osilator tidak bisa dilakukan oleh timer yang memakai osilator itu sendiri?</p>
  <h4>Batas Cakupan</h4><p>Aspek keandalan perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Melengkapi watchdog Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan handler NMI setelah mengaktifkan Clock Security System.</p>
  </details>
  <details>
  <summary><h3>F. Perhitungan Jeda Waktu Bangun (Wake-Up Latency)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung waktu transisi dari mode tidur ke eksekusi instruksi penuh agar data sensor tidak hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu transisi dari mode tidur ke eksekusi instruksi penuh agar data sensor tidak hilang.</p>
  <h4>Poin bahasan</h4><p>Saat bangun dari mode Stop, MCU membutuhkan waktu untuk menstabilkan regulator tegangan internal serta mengunci ulang osilator dan PLL sebelum kembali pada kecepatan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu siap <code>t_ready = t_reg + t_osc + t_pll</code>, tipikal puluhan mikrodetik hingga beberapa milidetik (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>t_osc = 1,5 ms</code> (kristal). 2. Jika sensor mengirim paket tiap <code>0,5 ms</code>, bangun dari Stop memakai HSI cepat (<code>~5 µs</code>) dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan sumber clock bangun cepat menjaga responsivitas sistem tanpa mengorbankan arus tidur. Latihan: mengapa <em>wake-up</em> dari Standby memakan waktu jauh lebih lama dibanding mode Sleep?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi waktu nyata mode daya rendah.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan clock Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim perintah komunikasi UART pada baris pertama usai bangun tanpa menunggu PLL terkunci.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Organisasi Memori: Flash, SRAM, dan EEPROM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembagian memori non-volatil dan volatil serta batas keausan siklus tulis pada mikrokontroler.</p>
  <details>
  <summary><h3>A. Memori Program Flash dan Wait-State</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara kerja memori kode program serta mengapa akses cepat butuh <em>wait-state</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja memori kode program serta mengapa akses cepat butuh <em>wait-state</em>.</p>
  <h4>Poin bahasan</h4><p><strong>Flash</strong> menyimpan kode program dan konstanta secara permanen tanpa catu daya. Kecepatan baca Flash umumnya terbatas (<code>20–50 MHz</code>), sehingga CPU cepat (<code>168 MHz</code>) menyisipkan <strong>wait-state</strong> dan <em>prefetch buffer</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah wait-state mengikuti rasio clock CPU terhadap batas waktu akses Flash <code>t_acc</code> (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Batas Flash = <code>30 MHz</code>, clock CPU = <code>120 MHz</code>. 2. Diperlukan minimal <code>3–4 wait-state</code> agar pembacaan instruksi tidak korup.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan rutin ISR sangat kritis di dalam SRAM menghilangkan wait-state dan memberi eksekusi seragam paling cepat. Latihan: mengapa membaca Flash tidak pernah merusak siklus ketahanannya?</p>
  <h4>Batas Cakupan</h4><p>Fondasi pemetaan kode program.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan linker script Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Mengubah clock ke 100 MHz dengan setting Flash <code>0 wait-state</code> sehingga terjadi <em>HardFault</em> acak.</p>
  </details>
  <details>
  <summary><h3>B. SRAM: Variabel Global, Stack, dan Heap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelola pembagian memori kerja volatil secara deterministik di dalam sistem tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola pembagian memori kerja volatil secara deterministik di dalam sistem tertanam.</p>
  <h4>Poin bahasan</h4><p><strong>SRAM</strong> cepat dan tahan siklus tulis tak terbatas, namun isinya hilang saat listrik padam. Ruang SRAM dibagi menjadi segmen <code>.data</code> (bernilai awal), <code>.bss</code> (nol), <strong>stack</strong>, dan <strong>heap</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan <strong>heap</strong> (<code>malloc</code>/<code>free</code>) dihindari pada sistem kritis karena rawan <em>fragmentation</em> dan waktu alokasi tak terduga (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. MCU punya SRAM <code>32 KB</code>. 2. Alokasi statis buffer/global <code>18 KB</code>, stack <code>4 KB</code>, sisa margin aman <code>10 KB</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memantau pemakaian RAM lewat berkas <code>.map</code> mencegah tabrakan tak kasatmata antara puncak stack dan variabel global. Latihan: sebutkan perbedaan antara variabel di segmen <code>.data</code> dan <code>.bss</code>.</p>
  <h4>Batas Cakupan</h4><p>Dasar manajemen memori embedded.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Buku 60 (Embedded C).</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan memori dinamis berulang di dalam loop utama tanpa mengecek kegagalan pointer <code>NULL</code>.</p>
  </details>
  <details>
  <summary><h3>C. EEPROM Internal dan Emulasi EEPROM di Flash</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpan parameter kalibrasi, alamat node, serta data log yang bertahan saat listrik mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan parameter kalibrasi, alamat node, serta data log yang bertahan saat listrik mati.</p>
  <h4>Poin bahasan</h4><p><strong>EEPROM</strong> mendukung tulis/hapus per-byte dengan ketahanan tinggi (<code>100.000–1.000.000</code> siklus). MCU modern tanpa EEPROM terpisah menggunakan <strong>emulasi Flash</strong> dengan menghapus per-halaman besar (<em>sector/page</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghapusan halaman Flash memerlukan rentang <code>10.000–100.000</code> siklus; teknik <strong>wear leveling</strong> membagi penulisan bergantian (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sensor menyimpan kalibrasi 1× per hari. 2. Ketahanan <code>100.000</code> siklus = <code>&gt; 270 tahun</code>. 3. Jika ditulis tiap 1 detik → rusak dalam <code>27,7 jam</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan pernah menulis data sensor berkala setiap detik langsung ke alamat Flash/EEPROM yang sama. Latihan: hitung umur ketahanan memori 10.000 siklus bila ditulis setiap 10 menit.</p>
  <h4>Batas Cakupan</h4><p>Strategi penyimpanan parameter aman.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi kalibrasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai penghitung <em>uptime</em> setiap detik ke alamat EEPROM tetap hingga sel memori rusak permanen.</p>
  </details>
  <details>
  <summary><h3>D. Peta Memori (Memory Map) dan Ruang Alamat 32-Bit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca pembagian blok alamat tetap untuk Flash, SRAM, periferal, dan sistem inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca pembagian blok alamat tetap untuk Flash, SRAM, periferal, dan sistem inti.</p>
  <h4>Poin bahasan</h4><p>Pada ARM Cortex-M, ruang alamat <strong>4 GB</strong> (<code>0x00000000</code>–<code>0xFFFFFFFF</code>) dibagi baku: <strong>Code</strong> pada <code>0x00000000–0x1FFFFFFF</code> (contoh <code>0x08000000</code> umum dipakai keluarga STM32), <strong>SRAM</strong> mulai <code>0x20000000</code>, <strong>Periferal</strong> mulai <code>0x40000000</code>, dan <strong>PPB/NVIC</strong> mulai <code>0xE0000000</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas alamat 32-bit <code>= 2³² byte = 4.294.967.296 byte = 4 GB</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Alamat <code>0x20000100</code> berada di wilayah <strong>SRAM</strong>. 2. Alamat <code>0x40020000</code> berada di wilayah register <strong>Periferal</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tata letak baku mempermudah pengembang berpindah lintas vendor MCU ARM tanpa harus menghafal ulang alamat kontroler interupsi. Latihan: di wilayah mana alamat <code>0x08004000</code> berada?</p>
  <h4>Batas Cakupan</h4><p>Jembatan ke <em>memory-mapped I/O</em> Bab 6.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat debugging Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menulis data biasa ke alamat Flash <code>0x0800xxxx</code> seolah itu adalah array SRAM.</p>
  </details>
  <details>
  <summary><h3>E. Memory Protection Unit (MPU) dan Isolasi Kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membatasi hak akses baca/tulis/eksekusi di wilayah memori untuk mencegah kegagalan berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi hak akses baca/tulis/eksekusi di wilayah memori untuk mencegah kegagalan berantai.</p>
  <h4>Poin bahasan</h4><p><strong>MPU</strong> (opsional pada Cortex-M0+/M3/M4/M7) memungkinkan kode menandai wilayah tertentu sebagai <em>read-only</em>, <em>no-execute</em> (XN), atau daerah <em>guard</em> di batas bawah stack.</p>
  <h4>Definisi &amp; notasi</h4><p>Akses melanggar aturan MPU langsung memicu <em>MemManage Fault</em> sebelum data penting lain rusak tertimpa (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai SRAM sebagai <em>Execute Never</em> (XN). 2. Pasang <em>guard region</em> 32 byte di dasar stack. 3. Tangkap error <em>overflow</em> seketika.</p>
  <h4>Contoh &amp; latihan</h4><p>Fitur MPU meningkatkan keamanan fungsional serta ketahanan terhadap serangan eksekusi kode liar. Latihan: sebutkan manfaat menandai region konstanta kalibrasi sebagai <em>read-only</em> di MPU.</p>
  <h4>Batas Cakupan</h4><p>Proteksi keandalan firmware modern.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola reset Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh SRAM berizin eksekusi bebas pada sistem yang terhubung ke jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Periferal Inti: GPIO, Timer, Watchdog, dan ADC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas empat blok periferal terpenting yang menjadikan mikrokontroler mampu berinteraksi langsung dengan dunia fisik.</p>
  <details>
  <summary><h3>A. General Purpose Input/Output (GPIO) dan Struktur Pin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih mode masukan/keluaran digital termasuk <em>pull-up</em>, <em>open-drain</em>, dan batas arus pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode masukan/keluaran digital termasuk <em>pull-up</em>, <em>open-drain</em>, dan batas arus pin.</p>
  <h4>Poin bahasan</h4><p>Pin <strong>GPIO</strong> dapat dikonfigurasi sebagai <strong>input</strong> (floating, <em>pull-up</em>, <em>pull-down</em>, analog) atau <strong>output</strong> (<em>push-pull</em> untuk kendali dua arah, <em>open-drain</em> untuk bus bersama seperti I2C). Batas arus tiap pin umumnya <code>4–25 mA</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi pull-up internal berkisar <code>30–50 kΩ</code>, cukup untuk tombol lambat namun terlalu besar untuk jalur cepat (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. LED 2 V, suplai 3,3 V, target arus <code>5 mA</code>. 2. Resistor seri <code>R = (3,3 − 2,0) / 0,005 = 260 Ω</code> (pilih <code>270 Ω</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menggerakkan relay atau motor DC, wajib tambahkan transistor/MOSFET penguat dan dioda <em>flyback</em>. Latihan: mengapa dua output <em>push-pull</em> tidak boleh dihubungkan langsung ke satu jalur bus?</p>
  <h4>Batas Cakupan</h4><p>Antarmuka digital paling dasar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada driver sensor Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambung koil relay 12 V langsung ke pin GPIO 3,3 V tanpa driver transistor.</p>
  </details>
  <details>
  <summary><h3>B. Timer/Counter, Prescaler, dan Auto-Reload Register</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung periode pencacahan tepat dan membangkitkan interupsi waktu berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode pencacahan tepat dan membangkitkan interupsi waktu berkala.</p>
  <h4>Poin bahasan</h4><p><strong>Timer</strong> adalah pencacah biner yang naik/turun setiap pulsa clock setelah dibagi <strong>Prescaler (PSC)</strong> hingga mencapai nilai <strong>Auto-Reload (ARR)</strong>, lalu memicu kejadian <em>update</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi update <code>f_upd = f_tim / ((PSC + 1) × (ARR + 1))</code> (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>f_tim = 72 MHz</code>, target <code>f_upd = 1.000 Hz</code> (<code>1 ms</code>). 2. Pilih <code>PSC = 71</code> (clock jadi <code>1 MHz</code>) dan <code>ARR = 999</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketepatan pengaturan <code>PSC + 1</code> dan <code>ARR + 1</code> mencegah error <em>off-by-one</em> yang umum terjadi pada pemula. Latihan: hitung <code>ARR</code> bila <code>f_tim = 48 MHz</code>, <code>PSC = 47</code>, dan target <code>f_upd = 500 Hz</code>.</p>
  <h4>Batas Cakupan</h4><p>Dasar penjadwalan dan PWM.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada kontrol motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengisi <code>PSC = 72</code> dan <code>ARR = 1.000</code> sehingga menghasilkan periode sedikit lebih lambat dari 1 ms.</p>
  </details>
  <details>
  <summary><h3>C. Pulse Width Modulation (PWM) dan Input Capture</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengendalikan daya rata-rata aktuator serta mengukur lebar pulsa sensor secara perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan daya rata-rata aktuator serta mengukur lebar pulsa sensor secara perangkat keras.</p>
  <h4>Poin bahasan</h4><p><strong>PWM</strong> membandingkan nilai pencacah terhadap register <strong>CCR</strong> (<em>Capture/Compare</em>) untuk mengatur <em>duty cycle</em>. Mode <strong>Input Capture</strong> menyalin nilai timer secara otomatis saat tepi sinyal sensor berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle <code>D = (CCR / (ARR + 1)) × 100%</code>; resolusi bit <code>= log₂(ARR + 1)</code> (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ARR = 999</code> (1.000 langkah, ~10 bit). 2. Target duty <code>35%</code> → isi <code>CCR = 350</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan ultrasonik atau tachometer memakai <em>input capture</em> membebaskan CPU dari polling cepat berulang. Latihan: berapa nilai <code>CCR</code> untuk duty cycle <code>75%</code> jika <code>ARR = 1.999</code>?</p>
  <h4>Batas Cakupan</h4><p>Pembangkitan sinyal aktuator dan sensor.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan kontrol motor Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Memakai loop penunda <code>delay()</code> perangkat lunak untuk membentuk sinyal PWM kontrol motor.</p>
  </details>
  <details>
  <summary><h3>D. Watchdog Timer (IWDG dan WWDG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memulihkan mikrokontroler secara otomatis ketika firmware mengalami hang atau loop tak berujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memulihkan mikrokontroler secara otomatis ketika firmware mengalami hang atau loop tak berujung.</p>
  <h4>Poin bahasan</h4><p><strong>Independent Watchdog (IWDG)</strong> berjalan dari osilator RC rendah terpisah; jika tidak di-<em>refresh</em> sebelum habis, chip langsung direset. <strong>Window Watchdog (WWDG)</strong> juga mendeteksi <em>refresh</em> yang terjadi terlalu cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode timeout <code>t_wdg = (PSC × RLR) / f_LSI</code> (umumnya <code>f_LSI ≈ 32 kHz</code>) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>f_LSI = 32 kHz</code>, <code>PSC = 32</code> (<code>1 kHz</code>). 2. Isi <code>RLR = 500</code> → timeout <code>500 ms</code>. 3. Refresh di akhir loop utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan pernah meletakkan perintah <em>refresh watchdog</em> di dalam ISR timer berkala karena sistem tetap terlihat sehat meski loop utama sudah macet total. Latihan: mengapa IWDG memakai osilator terpisah dari clock CPU?</p>
  <h4>Batas Cakupan</h4><p>Pengaman keandalan sistem tanpa operator.</p>
  <h4>Keterkaitan</h4><p>Melengkapi CSS Bab 3 dan reset Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>kick watchdog</em> secara membabi buta di dalam interupsi SysTick.</p>
  </details>
  <details>
  <summary><h3>E. ADC Internal: Resolusi, Sampling Time, dan Tegangan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah tegangan analog sensor menjadi bilangan biner terukur dengan memperhatikan impedansi sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah tegangan analog sensor menjadi bilangan biner terukur dengan memperhatikan impedansi sumber.</p>
  <h4>Poin bahasan</h4><p><strong>ADC</strong> internal (tipikal SAR 10–12 bit) mencuplik tegangan pada kapasitor internal selama <strong>sampling time</strong>, lalu membandingkannya terhadap tegangan referensi <code>V_ref</code> (misal <code>3,3 V</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai digital <code>ADC_val = (V_in / V_ref) × (2^N − 1)</code>; resolusi <code>LSB = V_ref / 2^N</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. ADC 12-bit (<code>4.095</code>), <code>V_ref = 3,3 V</code> → <code>1 LSB ≈ 0,806 mV</code>. 2. Masukan <code>V_in = 1,65 V</code> → <code>ADC_val ≈ 2.048</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumber berimpedansi tinggi (seperti pembagi tegangan 100 kΩ) butuh <em>sampling time</em> lebih lama atau <em>buffer op-amp</em> agar kapasitor internal terisi penuh. Latihan: hitung <code>ADC_val</code> untuk <code>V_in = 1,0 V</code> pada ADC 10-bit <code>V_ref = 5,0 V</code>.</p>
  <h4>Batas Cakupan</h4><p>Pintu masuk sinyal analog dunia nyata.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke DMA Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyambung sensor bertegangan 5 V langsung ke pin ADC 3,3 V tanpa pembagi tegangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bus Internal, Memory-Mapped I/O, dan DMA</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jalan raya data di dalam chip yang menghubungkan CPU, memori, periferal, serta pemindahan data tanpa CPU.</p>
  <details>
  <summary><h3>A. Bus Matriks AHB dan Bus Periferal APB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami arsitektur jalur cepat dan lambat di dalam mikrokontroler 32-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arsitektur jalur cepat dan lambat di dalam mikrokontroler 32-bit.</p>
  <h4>Poin bahasan</h4><p><strong>AHB</strong> (<em>Advanced High-Performance Bus</em>) menghubungkan inti CPU, Flash, SRAM, dan DMA berkecepatan penuh. <strong>APB</strong> (<em>Advanced Peripheral Bus</em>) melayani periferal lebih lambat (UART, I2C, SPI, Timer) lewat jembatan pemisah clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks bus AHB memungkinkan beberapa master (CPU dan DMA) mengakses memori berbeda secara simultan (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. CPU membaca instruksi dari Flash lewat I-Code. 2. DMA menulis hasil ADC ke SRAM lewat bus sistem secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan APB berfrekuensi rendah menghemat daya dinamis tanpa mengorbankan kecepatan inti CPU. Latihan: mengapa jembatan AHB–APB wajib ada pada arsitektur ARM modern?</p>
  <h4>Batas Cakupan</h4><p>Struktur komunikasi internal chip.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 tentang clock tree.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh periferal lambat langsung pada bus utama berkecepatan ratusan MHz.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Memory-Mapped I/O (MMIO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana konfigurasi perangkat keras diakses dengan membaca dan menulis alamat memori biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana konfigurasi perangkat keras diakses dengan membaca dan menulis alamat memori biasa.</p>
  <h4>Poin bahasan</h4><p>Tidak ada instruksi khusus I/O pada ARM Cortex-M; setiap register periferal menempati satu alamat tetap di ruang <code>0x40000000–0x5FFFFFFF</code>. Mengubah nilai bit pada alamat tersebut langsung mengontrol pin atau timer.</p>
  <h4>Definisi &amp; notasi</h4><p>Akses register MMIO di bahasa C wajib memakai kata kunci <code>volatile</code> agar kompiler tidak menghapus operasi baca/tulis (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan base address GPIOA + offset <code>ODR</code>. 2. Set bit 5 menjadi 1. 3. Pin PA5 berubah ke logika HIGH.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <em>read-modify-write</em> biasa rawan gangguan jika interupsi ikut mengubah bit lain pada register yang sama. Latihan: mengapa ARM menyediakan register set/reset atomik seperti <code>BSRR</code>?</p>
  <h4>Batas Cakupan</h4><p>Penghubung langsung antara perangkat keras dan kode C.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Buku 60 (Embedded C).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan qualifier <code>volatile</code> pada pointer register sehingga loop polling menjadi <em>infinite loop</em>.</p>
  </details>
  <details>
  <summary><h3>C. Operasi Bit-Band dan Register Atomik BSRR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah satu bit tunggal tanpa mengganggu bit tetangga pada saat interupsi aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah satu bit tunggal tanpa mengganggu bit tetangga pada saat interupsi aktif.</p>
  <h4>Poin bahasan</h4><p>Operasi baca-ubah-tulis (<code>GPIOA→ODR |= BIT5</code>) membutuhkan tiga instruksi terpisah dan tidak atomik. Register <strong>BSRR</strong> (<em>Bit Set/Reset Register</em>) mengubah pin dalam satu tulis tunggal yang kebal interupsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus alias <strong>Bit-Band</strong> Cortex-M3/M4: <code>alias = base + (offset × 32) + (bit × 4)</code> (base SRAM <code>0x22000000</code>, periferal <code>0x42000000</code>), sementara <code>BSRR</code> memberi atomisitas serupa pada vendor tertentu (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis <code>GPIOA→BSRR = BIT5</code> untuk set PA5 HIGH. 2. Tulis <code>BIT21</code> untuk set PA5 LOW.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik ini menjaga keamanan saat task utama dan ISR sama-sama mengontrol pin berbeda di port yang sama. Latihan: jelaskan skenario <em>race condition</em> bila memakai <code>ODR |=</code> pada dua konteks berbeda.</p>
  <h4>Batas Cakupan</h4><p>Keamanan akses register bersama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan interupsi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>ODR &amp;= ~mask</code> di main loop saat ISR juga memodifikasi bit lain pada port sama.</p>
  </details>
  <details>
  <summary><h3>D. Direct Memory Access (DMA) dan Beban CPU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memindahkan ribuan byte antara periferal dan SRAM tanpa menyita siklus kerja CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindahkan ribuan byte antara periferal dan SRAM tanpa menyita siklus kerja CPU.</p>
  <h4>Poin bahasan</h4><p><strong>DMA</strong> adalah pengendali transfer khusus yang menyalin data langsung dari register ADC/SPI/UART ke array SRAM (atau sebaliknya), lalu memicu satu interupsi di akhir transfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan siklus CPU dapat mencapai <code>&gt; 90%</code> saat mengalirkan aliran data ADC atau layar LCD (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set alamat sumber = <code>&amp;ADC1→DR</code>. 2. Alamat tujuan = <code>buf[1000]</code>. 3. CPU bebas menjalankan algoritma PID selama pengisian.</p>
  <h4>Contoh &amp; latihan</h4><p>Mode <strong>circular buffer</strong> DMA memungkinkan pencuplikan kontinu sinyal getaran tanpa satu pun sampel hilang. Latihan: kapan pemakaian DMA justru tidak efisien dibandingkan polling CPU biasa?</p>
  <h4>Batas Cakupan</h4><p>Optimasi kinerja throughput sistem.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penyelarasan ukuran data (<em>byte</em> vs <em>half-word</em> vs <em>word</em>) antara periferal dan memori DMA.</p>
  </details>
  <details>
  <summary><h3>E. Double Buffering (Ping-Pong Buffer) dengan DMA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memproses blok data lama secara aman sementara DMA mengisi blok baru secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memproses blok data lama secara aman sementara DMA mengisi blok baru secara paralel.</p>
  <h4>Poin bahasan</h4><p>Buffer dibagi dua paruh: <strong>half-transfer interrupt</strong> menandakan paruh pertama siap diolah CPU saat DMA lanjut mengisi paruh kedua; <strong>transfer-complete interrupt</strong> menukar giliran sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat bebas hilang data: waktu proses CPU per setengah blok <code>t_proc ≤ t_fill_half</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. DMA mengisi 1.000 sampel ADC pada <code>10 kHz</code> (<code>50 ms</code> per paruh). 2. CPU selesai mengolah FFT dalam <code>12 ms</code> → margin aman <code>38 ms</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola <em>ping-pong</em> menjadi standar pengolahan sinyal audio, getaran bantalan mesin, dan komunikasi paket berkecepatan tinggi. Latihan: apa akibatnya bila <code>t_proc</code> melampaui <code>t_fill_half</code>?</p>
  <h4>Batas Cakupan</h4><p>Pola desain <em>real-time</em> deterministik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan audio/getaran Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengolah isi array DMA yang sedang aktif ditulis sehingga data tercampur antara sampel lama dan baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Interrupt Controller (NVIC) dan Penanganan Kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme interupsi perangkat keras, prioritas bersarang, serta latensi respons CPU.</p>
  <details>
  <summary><h3>A. Polling versus Interrupt-Driven Architecture</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih metode respons kejadian yang hemat energi dan tepat waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode respons kejadian yang hemat energi dan tepat waktu.</p>
  <h4>Poin bahasan</h4><p><strong>Polling</strong> memeriksa bendera status terus-menerus di loop utama (sederhana, membuang siklus CPU dan energi). <strong>Interrupt</strong> membiarkan CPU tidur atau bekerja hingga perangkat keras mengetuk langsung saat kejadian muncul.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi waktu nyata meningkat tajam ketika kejadian eksternal bersifat sporadis dan berbatas waktu ketat (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tombol darurat jarang ditekan → pakai interupsi EXTI. 2. Loop LED indikator santai → cukup timer atau polling.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan interupsi memungkinkan CPU masuk mode <em>Sleep</em> di sela-sela kejadian sehingga memangkas arus baterai drastis. Latihan: sebutkan satu kasus di mana <em>polling</em> lebih tepat dibanding interupsi.</p>
  <h4>Batas Cakupan</h4><p>Paradigma desain perangkat lunak tertanam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mode hemat daya Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>while(!flag)</code> panjang di loop utama sehingga memblokir seluruh fungsi penting lainnya.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur NVIC dan Prioritas Interupsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur tingkatan prioritas <em>preemption</em> agar kejadian kritis selalu mendahului tugas ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur tingkatan prioritas <em>preemption</em> agar kejadian kritis selalu mendahului tugas ringan.</p>
  <h4>Poin bahasan</h4><p><strong>NVIC</strong> (<em>Nested Vectored Interrupt Controller</em>) pada ARM Cortex-M mendukung penumpukan interupsi bersarang (<em>nesting</em>). Angka prioritas <strong>lebih kecil</strong> berarti tingkat <strong>lebih tinggi</strong> (misal 0 mengalahkan 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Interupsi berprioritas lebih tinggi dapat memotong (<em>preempt</em>) ISR berprioritas lebih rendah di tengah eksekusi (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Atur <code>Emergency Stop</code> pada prioritas <code>0</code>. 2. Kontrol PWM <code>1</code>. 3. Log UART pada prioritas <code>5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah mengatur prioritas <code>SysTick</code> atau komunikasi serial sering memicu keterlambatan kendali motor. Latihan: apa yang terjadi bila dua interupsi memiliki prioritas preemption identik?</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan waktu nyata tingkat perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada kendali gerak Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan angka prioritas besar (misal 15) sebagai prioritas tertinggi di NVIC ARM.</p>
  </details>
  <details>
  <summary><h3>C. Interrupt Latency, Stacking, dan Tail-Chaining</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung siklus waktu tunda sejak sinyal pin naik hingga instruksi pertama ISR berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung siklus waktu tunda sejak sinyal pin naik hingga instruksi pertama ISR berjalan.</p>
  <h4>Poin bahasan</h4><p>Saat interupsi tiba, CPU otomatis menyimpan 8 register konteks (<code>R0–R3, R12, LR, PC, xPSR</code>) ke stack (<em>hardware stacking</em>) dalam <strong>12 siklus</strong> pada Cortex-M3/M4. <strong>Tail-chaining</strong> memangkas jeda antar dua ISR berurutan menjadi hanya <strong>6 siklus</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada clock <code>168 MHz</code> (<code>5,95 ns/siklus</code>), latensi 12 siklus setara <code>~71,4 ns</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Clock <code>72 MHz</code> → 1 siklus = <code>13,89 ns</code>. 2. Latensi stacking 12 siklus = <code>166,7 ns</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Respon sub-mikrodetik inilah alasan mikrokontroler ARM tetap tak tergantikan pada proteksi arus hubung singkat inverter. Latihan: hitung latensi 12 siklus pada MCU Cortex-M <code>48 MHz</code>.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi batas waktu nyata Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menunjang desain sistem kontrol Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan fungsi <code>printf()</code> atau <code>delay_ms()</code> yang lambat di dalam tubuh ISR.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Emas Penulisan Interrupt Service Routine (ISR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga tubuh ISR tetap singkat, cepat, bebas blokir, dan aman terhadap data bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga tubuh ISR tetap singkat, cepat, bebas blokir, dan aman terhadap data bersama.</p>
  <h4>Poin bahasan</h4><p>ISR harus selesai secepat mungkin: bersihkan flag interupsi, baca/salin data ke buffer atau naikkan penanda <code>volatile</code>, lalu serahkan pemrosesan berat ke loop utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu total seluruh ISR berfrekuensi tinggi wajib menjaga utilisasi CPU di bawah <code>50%–70%</code> agar tidak <em>starvation</em> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Di ISR UART: simpan byte ke ring buffer, naikkan <code>head</code>. 2. Di main loop: urai protokol lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Lupa menghapus bendera status interupsi menyebabkan CPU terjebak memanggil ulang ISR yang sama selamanya. Latihan: mengapa variabel yang diubah di dalam ISR dan dibaca di <code>main()</code> wajib berlabel <code>volatile</code>?</p>
  <h4>Batas Cakupan</h4><p>Kunci stabilitas firmware industri.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Buku 60 (Embedded C).</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi <code>malloc()</code> yang tidak re-entrant di dalam ISR.</p>
  </details>
  <details>
  <summary><h3>E. Exception Sistem: HardFault, BusFault, dan UsageFault</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mekanisme tangkapan kesalahan fatal tingkat inti CPU untuk mempermudah debugging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme tangkapan kesalahan fatal tingkat inti CPU untuk mempermudah debugging.</p>
  <h4>Poin bahasan</h4><p>Ketika firmware mencoba membagi nol, melanggar batas memori, atau melompat ke alamat instruksi tak sah, CPU memicu exception fault. Register status (<code>CFSR</code>, <code>HFSR</code>, <code>BFAR</code>) menyimpan penyebab tepat terjadinya error.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis <em>stack frame</em> saat masuk <code>HardFault_Handler</code> langsung mengungkapkan alamat instruksi (<code>PC</code>) pemicu kesalahan (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tangkap <em>stacked PC</em> dari <code>MSP</code>/<code>PSP</code>. 2. Cek register <code>CFSR</code>. 3. Cari nomor baris tepat lewat berkas <code>.elf/.map</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih membiarkan <em>HardFault</em> macet dalam <code>while(1)</code> bisu, sistem produksi mencatat kode fault lalu mereset terkendali lewat watchdog. Latihan: sebutkan satu kesalahan kode C yang memicu <em>BusFault</em>.</p>
  <h4>Batas Cakupan</h4><p>Alat diagnosa keandalan tingkat inti.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus interupsi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <code>HardFault_Handler</code> kosong tanpa catatan log atau strategi pemulihan aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Proses Boot, Reset Vector, dan Startup Code</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri langkah demi langkah sejak tegangan daya naik hingga baris pertama fungsi <code>main()</code> dieksekusi.</p>
  <details>
  <summary><h3>A. Jenis Sumber Reset dan Brown-Out Detector (BOD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan reset daya awal, reset eksternal, reset watchdog, serta proteksi tegangan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan reset daya awal, reset eksternal, reset watchdog, serta proteksi tegangan turun.</p>
  <h4>Poin bahasan</h4><p>Sumber reset mencakup <strong>POR</strong> (<em>Power-On Reset</em>), pin <code>NRST</code> eksternal, <strong>IWDG/WWDG</strong>, reset perangkat lunak, dan <strong>BOR/BOD</strong> (<em>Brown-Out Reset</em>) yang menahan CPU dalam reset bila tegangan turun di bawah ambang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>BOD mencegah CPU mengeksekusi instruksi korup atau menulis nilai sampah ke Flash saat baterai hampir habis (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tegangan nominal <code>3,3 V</code>. 2. Set ambang BOD di <code>2,7 V</code>. 3. Saat catu jatuh ke <code>2,5 V</code>, chip tertahan aman di mode reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Membaca register penyebab reset saat startup mempermudah pencatatan histori kerusakan lapangan. Latihan: mengapa mengetahui beda antara reset POR dan reset IWDG penting bagi teknisi lapangan?</p>
  <h4>Batas Cakupan</h4><p>Perlindungan saat penyalaan dan gangguan daya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 tentang watchdog.</p>
  <h4>Kesalahan umum</h4><p>Mematikan fitur Brown-Out Reset pada perangkat industri dengan catu daya tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Vektor Interupsi (Vector Table) dan Reset Vector</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami dua kata 32-bit pertama yang selalu dibaca CPU tepat setelah reset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua kata 32-bit pertama yang selalu dibaca CPU tepat setelah reset.</p>
  <h4>Poin bahasan</h4><p>Pada awal memori program (<code>0x08000000</code>), kata ke-0 berisi nilai awal <strong>Main Stack Pointer (MSP)</strong>, dan kata ke-1 berisi <strong>Reset Vector</strong> (alamat awal <code>Reset_Handler</code>). Diikuti oleh alamat seluruh exception dan IRQ periferal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri tabel vektor berukuran <code>4 byte</code> dengan bit-0 bernilai <code>1</code> menandakan mode eksekusi Thumb (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca alamat <code>0x08000000</code> → muat ke <code>MSP</code>. 2. Baca <code>0x08000004</code> → lompat ke <code>Reset_Handler</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Keberadaan tabel vektor dapat dipindah ke alamat lain (misal <code>0x08010000</code>) menggunakan register <strong>VTOR</strong> saat memakai <em>bootloader</em>. Latihan: mengapa bit-0 alamat fungsi pada tabel vektor ARM Cortex-M wajib bernilai <code>1</code>?</p>
  <h4>Batas Cakupan</h4><p>Fondasi pemetaan kode startup.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan memori Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuat <em>bootloader</em> tanpa memperbarui register <code>VTOR</code> sehingga interupsi melompat ke aplikasi yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Inisialisasi <code>.data</code> dan <code>.bss</code> Sebelum <code>main()</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan pekerjaan kode startup menyalin nilai awal variabel global dari Flash ke SRAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pekerjaan kode startup menyalin nilai awal variabel global dari Flash ke SRAM.</p>
  <h4>Poin bahasan</h4><p>Variabel global bernilai awal (<code>.data</code>) disimpan di Flash agar tidak hilang saat listrik mati, lalu disalin ke SRAM oleh startup code. Variabel bernilai nol (<code>.bss</code>) langsung dibersihkan menjadi <code>0</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan startup baku: set MSP → salin <code>.data</code> → nolkan <code>.bss</code> → <code>SystemInit()</code> → panggil <code>main()</code> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan alamat awal/akhir <code>_sdata</code>, <code>_edata</code>, <code>_sbss</code>, <code>_ebss</code> cocok di linker script. 2. Baru panggil <code>main()</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langkah salin <code>.data</code> dilewati pada startup kustom, seluruh variabel global bernilai awal berisi data acak SRAM. Latihan: mengapa segmen <code>.rodata</code> (konstanta) tidak perlu disalin ke SRAM?</p>
  <h4>Batas Cakupan</h4><p>Penghubung arsitektur dan toolchain C.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Buku 60 (Embedded C).</p>
  <h4>Kesalahan umum</h4><p>Mengira variabel global langsung berisi nilai benar tanpa proses inisialisasi startup code.</p>
  </details>
  <details>
  <summary><h3>D. Boot Pins dan Mode Pemrograman Sistem (DFU/UART)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan pin <code>BOOT0</code> untuk memilih mulai dari Flash pengguna atau <em>ROM bootloader</em> pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pin <code>BOOT0</code> untuk memilih mulai dari Flash pengguna atau <em>ROM bootloader</em> pabrik.</p>
  <h4>Poin bahasan</h4><p>Sebagian besar MCU memiliki <em>system bootloader</em> permanen di ROM yang aktif bila pin <code>BOOT0</code> ditarik HIGH saat reset, memungkinkan pembaruan firmware lewat UART, USB DFU, atau CAN tanpa programmer eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Logika penentuan mode boot dibaca tepat pada tepi naik reset sebelum CPU mengambil Reset Vector dari Flash atau System ROM (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kondisi normal: <code>BOOT0 = 0</code> → eksekusi Flash <code>0x08000000</code>. 2. Pemulihan lapangan: <code>BOOT0 = 1</code> + reset → masuk ROM DFU.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin <code>BOOT0</code> yang dibiarkan mengambang (<em>floating</em>) sering membuat perangkat pabrik gagal menyala secara acak. Latihan: sebutkan keuntungan menyediakan <em>header</em> UART boot di PCB produksi.</p>
  <h4>Batas Cakupan</h4><p>Strategi pembaruan firmware lapangan.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemeliharaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah status <code>BOOT0</code> setelah reset selesai dan berharap chip langsung berpindah ke ROM bootloader.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Bootloader Kustom dan Firmware Update Aman (OTA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membagi Flash menjadi area bootloader kecil dan area aplikasi utama untuk pembaruan jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi Flash menjadi area bootloader kecil dan area aplikasi utama untuk pembaruan jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Bootloader kustom menempati sektor awal Flash (misal <code>0x08000000–0x08007FFF</code>), memverifikasi checksum/CRC serta tanda tangan kriptografi aplikasi baru di <code>0x08008000</code>, baru melompat ke aplikasi utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan skema <strong>A/B dual-bank</strong> mencegah perangkat mati permanen (<em>brick</em>) bila listrik putus saat pembaruan (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Unduh firmware baru ke Bank B. 2. Verifikasi CRC-32 dan tanda tangan. 3. Tukar flag boot dan reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Bank B gagal booting, watchdog otomatis mengembalikan sistem ke Bank A yang sudah terbukti stabil. Latihan: mengapa validasi CRC saja tidak cukup untuk melindungi OTA dari firmware berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Arsitektur produk IoT komersial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menimpa langsung kode aplikasi berjalan di satu bank tunggal tanpa cadangan <em>rollback</em>.</p>
  </details>
  <details>
  <summary><h3>F. Urutan Konfigurasi <code>SystemInit()</code> untuk Stabilitas Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur clock dasar, cache Flash, dan prioritas pengelompokan NVIC sebelum logika bisnis berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur clock dasar, cache Flash, dan prioritas pengelompokan NVIC sebelum logika bisnis berjalan.</p>
  <h4>Poin bahasan</h4><p>Fungsi <code>SystemInit()</code> mempersiapkan pondasi chip: mengaktifkan osilator internal sementara, mengatur FPU (bila ada), menetapkan lokasi VTOR, dan menyiapkan <em>wait-state</em> Flash sesuai target frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaktifan FPU pada Cortex-M4F wajib selesai sebelum instruksi <em>floating-point</em> pertama agar tidak memicu <em>UsageFault</em> (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan FPU melalui register <code>CPACR</code>. 2. Set Flash latency. 3. Aktifkan PLL dan cek flag <em>Ready</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan yang tertib mencegah error misterius ketika kode aplikasi memakai variabel <code>float</code> di awal fungsi <code>main()</code>. Latihan: sebutkan dua risiko bila FPU belum diaktifkan saat pustaka matematika dipanggil.</p>
  <h4>Batas Cakupan</h4><p>Tahap persiapan perangkat keras yang disiplin.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus boot Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan clock tinggi di <code>SystemInit()</code> sebelum menyetel wait-state Flash.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Antarmuka Debugging: SWD, JTAG, dan Trace</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pin komunikasi perangkat keras untuk mengunggah firmware, memasang breakpoint, dan memantau variabel langsung.</p>
  <details>
  <summary><h3>A. Perbandingan JTAG (4–5 Pin) versus SWD (2 Pin)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih standar debug fisik yang paling hemat pin PCB untuk mikrokontroler modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih standar debug fisik yang paling hemat pin PCB untuk mikrokontroler modern.</p>
  <h4>Poin bahasan</h4><p><strong>JTAG</strong> memakai minimal 4–5 pin (<code>TCK, TMS, TDI, TDO, TRST</code>) dan mendukung rantai beberapa chip sekaligus (<em>boundary scan</em>). <strong>SWD</strong> (<em>Serial Wire Debug</em>) dirancang ARM hanya memakai <strong>2 pin</strong> (<code>SWDIO</code>, <code>SWCLK</code>) dengan fitur setara.</p>
  <h4>Definisi &amp; notasi</h4><p>SWD menghemat 2–3 pin I/O berharga pada paket MCU berukuran kecil tanpa mengorbankan kecepatan unggah (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. PCB mungil dengan STM32 48-pin → gunakan header 2-pin SWD + GND + 3V3. 2. Papan multi-chip besar → pertimbangkan JTAG.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyediakan konektor debug kecil (atau <em>test pad</em>) wajib di setiap desain PCB produksi untuk analisis gangguan lapangan. Latihan: sebutkan kelebihan utama JTAG dibanding SWD pada pengujian perakitan PCB.</p>
  <h4>Batas Cakupan</h4><p>Desain <em>debugability</em> perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat praktik Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyediakan jalur pin SWD/JTAG sama sekali pada prototipe PCB pertama.</p>
  </details>
  <details>
  <summary><h3>B. Breakpoint Perangkat Keras versus Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas jumlah breakpoint di dalam Flash dan mengapa RAM bebas breakpoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas jumlah breakpoint di dalam Flash dan mengapa RAM bebas breakpoint.</p>
  <h4>Poin bahasan</h4><p>Karena kode di Flash tidak mudah diubah tiap saat, inti Cortex-M menyediakan blok <strong>FPB</strong> (<em>Flash Patch and Breakpoint</em>) dengan batas tipikal <strong>4–8 breakpoint perangkat keras</strong>. Di SRAM, debugger bebas menyisipkan instruksi <code>BKPT</code> tanpa batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan jumlah komparator FPB menuntut pemilihan titik berhenti yang strategis saat melacak bug (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan 2–4 breakpoint di titik cabang penting. 2. Hapus breakpoint lama jika debugger menolak memasang baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan breakpoint pada ISR kontrol motor dapat membuat arus koil tertahan tinggi dan merusak MOSFET daya. Latihan: mengapa berbahaya menghentikan CPU menggunakan breakpoint saat mengendalikan beban induktif besar?</p>
  <h4>Batas Cakupan</h4><p>Teknik pelacakan bug aman.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan keamanan laboratorium Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang breakpoint di tengah rutin sakelar PWM inverter saat terhubung ke tegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Watchpoint Data (DWT) untuk Melacak Korupsi Memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghentikan CPU tepat saat satu alamat variabel tertentu berubah nilainya secara misterius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghentikan CPU tepat saat satu alamat variabel tertentu berubah nilainya secara misterius.</p>
  <h4>Poin bahasan</h4><p>Unit <strong>DWT</strong> (<em>Data Watchpoint and Trace</em>) memantau bus data tanpa memperlambat eksekusi CPU. Saat suatu instruksi menulis ke alamat yang diawasi, debugger langsung berhenti tepat di baris pelakunya.</p>
  <h4>Definisi &amp; notasi</h4><p>DWT juga menyediakan pencacah siklus <strong>CYCCNT</strong> 32-bit untuk mengukur durasi eksekusi fungsi seakurat 1 siklus clock (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih <code>CYCCNT</code> sebelum dan sesudah fungsi PID. 2. Bagi dengan <code>f_sys</code> (contoh 168 MHz) → waktu dalam mikrodetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran siklus DWT jauh lebih akurat daripada memasang <code>printf()</code> yang justru mengubah timing asli program. Latihan: bagaimana cara memanfaatkan DWT untuk mendeteksi variabel global yang tertimpa nilai sampah?</p>
  <h4>Batas Cakupan</h4><p>Alat profiling presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjang optimasi kode Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Mengira <code>printf()</code> lewat UART aman dipakai mengukur durasi eksekusi rutin 10 µs.</p>
  </details>
  <details>
  <summary><h3>D. Serial Wire Viewer (SWV) dan Semihosting</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyalurkan pesan diagnostik lewat pin <code>SWO</code> tunggal tanpa mengorbankan modul UART aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyalurkan pesan diagnostik lewat pin <code>SWO</code> tunggal tanpa mengorbankan modul UART aplikasi.</p>
  <h4>Poin bahasan</h4><p><strong>SWV/ITM</strong> menggunakan satu pin tambahan <code>SWO</code> untuk mengirim teks log dan nilai variabel grafik <em>real-time</em> langsung ke IDE. <strong>Semihosting</strong> memakai debugger untuk meminjam konsol PC namun menghentikan CPU sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>ITM bekerja jauh lebih cepat dan tidak memblokir waktu nyata dibandingkan mekanisme <em>semihosting</em> (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan pin <code>SWO</code> dan port ITM 0. 2. Redirect <code>_write()</code> ke <code>ITM_SendChar()</code>. 3. Pantau grafik variabel langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Hindari meninggalkan <em>semihosting</em> aktif di firmware produksi karena perangkat akan langsung macet bila tidak ada debugger terhubung. Latihan: sebutkan kerugian meninggalkan semihosting pada pengujian lapangan.</p>
  <h4>Batas Cakupan</h4><p>Instrumentasi perangkat lunak non-intrusif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi debugging dasar Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan kode semihosting di rilis produksi tanpa mencabutnya.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Baca Memori (RDP / Readout Protection)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengunci akses pembacaan isi Flash lewat SWD/JTAG untuk melindungi hak cipta firmware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci akses pembacaan isi Flash lewat SWD/JTAG untuk melindungi hak cipta firmware.</p>
  <h4>Poin bahasan</h4><p>Seluruh MCU komersial menyediakan level kunci keamanan (<strong>RDP Level 1/2</strong> atau <em>Fuse Lock</em>) agar pihak luar tidak dapat menyalin berkas biner <code>.bin</code> produk secara bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Level kunci tertinggi (<em>RDP Level 2</em>) umumnya bersifat permanen dan menonaktifkan akses debug selamanya (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selama riset &amp; uji: biarkan RDP Level 0. 2. Sebelum pengiriman massal: aktifkan RDP Level 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan agar selalu menguji prosedur <em>firmware update</em> terlebih dahulu sebelum mengunci permanen unit sampel. Latihan: mengapa produsen umumnya lebih memilih RDP Level 1 dibanding Level 2?</p>
  <h4>Batas Cakupan</h4><p>Keamanan kekayaan intelektual firmware.</p>
  <h4>Keterkaitan</h4><p>Melengkapi boot aman Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kunci permanen RDP Level 2 pada satu-satunya papan prototipe riset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Periferal Komunikasi Serial: UART, SPI, dan I2C</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga protokol serial papan sirkuit paling umum di dalam mikrokontroler.</p>
  <details>
  <summary><h3>A. UART/USART: Frame Data dan Toleransi Baud Rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kecepatan kirim efektif dan batas deviasi clock untuk komunikasi asinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan kirim efektif dan batas deviasi clock untuk komunikasi asinkron.</p>
  <h4>Poin bahasan</h4><p><strong>UART</strong> mengirim data tanpa jalur clock bersama, memakai format <strong>8N1</strong> (1 start bit, 8 data bit, 0 parity, 1 stop bit = 10 bit per byte). Baik pengirim maupun penerima wajib menyepakati <em>baud rate</em> sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput maksimum <code>B_max = Baud / 10</code> (byte/s); error frekuensi total <code>&lt; ±2%–3%</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baud rate <code>115.200 bps</code> format 8N1. 2. Throughput maksimum <code>= 11.520 byte/s</code> (~11,25 KB/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan UART dengan RS-485 transceiver untuk komunikasi kabel jarak jauh di lantai pabrik. Latihan: berapa byte/detik maksimum pada baud rate <code>9.600 bps</code> 8N1?</p>
  <h4>Batas Cakupan</h4><p>Komunikasi diagnostik dan modul eksternal.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada log data Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambung langsung TX ke TX dan RX ke RX alih-alih menyilangkan TX–RX.</p>
  </details>
  <details>
  <summary><h3>B. SPI (Serial Peripheral Interface) Berkecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami komunikasi sinkron <em>full-duplex</em> 4-kabel untuk layar LCD, SD card, dan ADC cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami komunikasi sinkron <em>full-duplex</em> 4-kabel untuk layar LCD, SD card, dan ADC cepat.</p>
  <h4>Poin bahasan</h4><p><strong>SPI</strong> memakai jalur <code>SCK</code> (clock), <code>MOSI</code>, <code>MISO</code>, dan <code>CS/SS</code> (<em>Chip Select</em>). Tidak ada batas alamat maupun acknowledgment sehingga kecepatannya mencapai puluhan MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat mode operasi ditentukan kombinasi <strong>CPOL</strong> (polaritas clock diam) dan <strong>CPHA</strong> (tepi cuplik data) (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa mode SPI sensor di lembar data (misal Mode 0: CPOL=0, CPHA=0). 2. Turunkan pin <code>CS</code> ke LOW. 3. Tukar byte simultan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menggabungkan 3 perangkat SPI pada satu bus, cukup bagikan <code>SCK/MOSI/MISO</code> dan sediakan 3 pin <code>CS</code> terpisah. Latihan: mengapa perangkat SPI lambat tetap bisa membaca data dengan mode CPOL/CPHA salah hanya terlihat acak?</p>
  <h4>Batas Cakupan</h4><p>Antarmuka cepat sensor dan penyimpanan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang DMA.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dua pin <code>CS</code> aktif LOW bersamaan sehingga kedua chip <code>MISO</code> saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>C. I2C (Inter-Integrated Circuit) dan Resistor Pull-Up</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung nilai resistor tarik atas (<em>pull-up</em>) agar sinyal dua kabel <code>SDA/SCL</code> naik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistor tarik atas (<em>pull-up</em>) agar sinyal dua kabel <code>SDA/SCL</code> naik tajam.</p>
  <h4>Poin bahasan</h4><p><strong>I2C</strong> adalah bus 2-kabel <em>open-drain</em> (<code>SDA</code>, <code>SCL</code>) untuk banyak perangkat berkecepatan sedang (<code>100 kHz</code> standard, <code>400 kHz</code> fast). Setiap chip dikenali lewat alamat 7-bit unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu naik dibatasi kapasitansi bus <code>C_b</code>: <code>R_p_max ≈ t_r / (0,8473 × C_b)</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mode Fast <code>400 kHz</code> (<code>t_r_max = 300 ns</code>), <code>C_b = 100 pF</code>. 2. <code>R_p_max ≈ 3,54 kΩ</code> (pilih <code>2,2 kΩ–3,3 kΩ</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Resistor <em>pull-up</em> internal MCU (<code>~40 kΩ</code>) terlalu besar sehingga sinyal <code>SCL</code> menjadi bulat melengkung dan gagal di <code>400 kHz</code>. Latihan: mengapa I2C memakai output <em>open-drain</em> bukan <em>push-pull</em>?</p>
  <h4>Batas Cakupan</h4><p>Bus sensor papan hemat pin.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan GPIO open-drain Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan bus I2C eksternal tanpa resistor <em>pull-up</em> sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Bus Industri: Pengantar CAN dan RS-485 pada MCU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran periferal <code>bxCAN/FDCAN</code> dan UART diferensial untuk lingkungan bising.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran periferal <code>bxCAN/FDCAN</code> dan UART diferensial untuk lingkungan bising.</p>
  <h4>Poin bahasan</h4><p>Mikrokontroler industri sering menyediakan kontroler <strong>CAN</strong> bawaan yang hanya membutuhkan transceiver eksternal (seperti TJA1050) untuk membentuk sinyal diferensial kebal derau mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>CAN menggunakan arbitrasi non-destruktif berbasis ID pesan sehingga pesan prioritas tinggi selalu menang otomatis (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan pin <code>CAN_TX/RX</code> ke transceiver. 2. Pasang terminator <code>120 Ω</code> di kedua ujung bus utama. 3. Konfigurasi bit timing.</p>
  <h4>Contoh &amp; latihan</h4><p>Protokol CAN dan RS-485 memperluas jangkauan komunikasi MCU dari beberapa sentimeter di PCB menjadi ratusan meter di mesin pabrik. Latihan: mengapa MCU tetap memerlukan IC transceiver terpisah untuk CAN bus?</p>
  <h4>Batas Cakupan</h4><p>Jembatan ke jaringan mesin cerdas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada komunikasi pabrik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan langsung pin logika <code>CAN_TX</code> 3,3 V ke kabel diferensial <code>CAN_H/CAN_L</code>.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Protokol Serial Berdasarkan Jarak dan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan UART, SPI, I2C, dan CAN agar desain papan sirkuit optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan UART, SPI, I2C, dan CAN agar desain papan sirkuit optimal.</p>
  <h4>Poin bahasan</h4><p>Gunakan <strong>I2C</strong> untuk sensor pendek hemat pin; <strong>SPI</strong> untuk memori/layar cepat di satu PCB; <strong>UART</strong> untuk debug atau modul modem; dan <strong>CAN/RS-485</strong> untuk komunikasi antar modul berjarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian ditentukan kombinasi jumlah pin, kecepatan transfer, panjang kabel, dan ketahanan derau (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Display TFT 320×240 → SPI + DMA. 2. Tiga sensor suhu board → I2C. 3. Koneksi panel lain 20 m → RS-485/CAN.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih I2C untuk kabel luar papan sepanjang 5 meter mengundang kegagalan akibat kapasitansi dan interferensi elektromagnetik. Latihan: protokol mana yang paling tepat untuk menghubungkan SD card ke MCU?</p>
  <h4>Batas Cakupan</h4><p>Panduan desain antarmuka papan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menarik kabel bus SPI berkecepatan 20 MHz melintasi ruang mesin sepanjang 3 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Periferal Analog Lanjutan: DAC, Komparator, dan Op-Amp</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kemampuan analog internal MCU di luar ADC untuk kendali cepat dan pembangkitan sinyal.</p>
  <details>
  <summary><h3>A. Digital-to-Analog Converter (DAC) Internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah bilangan digital menjadi tegangan keluaran analog kontinu untuk referensi atau audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah bilangan digital menjadi tegangan keluaran analog kontinu untuk referensi atau audio.</p>
  <h4>Poin bahasan</h4><p><strong>DAC</strong> internal (umumnya 12-bit) mengubah angka <code>0–4.095</code> menjadi tegangan <code>0–V_ref</code> tanpa membutuhkan filter RC eksternal seperti PWM. Cocok untuk referensi arus motor atau bentuk gelombang uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan keluaran <code>V_out = V_ref × (DAC_val / 2^N)</code> (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. DAC 12-bit, <code>V_ref = 3,3 V</code>, isi <code>DAC_val = 2.048</code>. 2. <code>V_out ≈ 1,65 V</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Buffer keluaran internal DAC memiliki arus terbatas (<code>~mA</code>), sehingga tidak dapat langsung menggerakkan speaker tanpa penguat luar. Latihan: sebutkan perbedaan antara keluaran DAC murni dan keluaran PWM yang difilter RC.</p>
  <h4>Batas Cakupan</h4><p>Pembangkit sinyal analog presisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ADC Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyambung beban resistansi rendah (50 Ω) langsung ke pin DAC tanpa buffer.</p>
  </details>
  <details>
  <summary><h3>B. Komparator Analog Internal untuk Proteksi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mematikan sinyal PWM dalam hitungan nanodetik saat arus berlebih tanpa menunggu CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mematikan sinyal PWM dalam hitungan nanodetik saat arus berlebih tanpa menunggu CPU.</p>
  <h4>Poin bahasan</h4><p><strong>Komparator analog internal</strong> membandingkan dua tegangan masukan dengan pilihan histeresis terprogram (mV) untuk mencegah osilasi (<em>chattering</em>) di sekitar titik ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons perangkat keras murni selesai dalam puluhan nanodetik, bebas dari latensi software ISR (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sensor arus memberi <code>0,5 V/A</code>. 2. Target batas <code>5 A</code> → set ambang DAC <code>2,5 V</code>. 3. Hubungkan keluaran komparator ke Timer Break.</p>
  <h4>Contoh &amp; latihan</h4><p>Proteksi cepat tingkat silikon ini menyelamatkan MOSFET daya dari kerusakan hubung singkat sebelum firmware sempat bereaksi. Latihan: mengapa proteksi arus lebih baik menggunakan komparator dibanding polling ADC?</p>
  <h4>Batas Cakupan</h4><p>Keamanan perangkat keras kontrol daya.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada kendali motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi <code>if (adc lebih dari limit)</code> di main loop lambat untuk proteksi hubung singkat inverter.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Op-Amp Internal dan Programmable Gain (PGA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguatkan sinyal sensor lemah langsung di dalam chip untuk menghemat komponen PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguatkan sinyal sensor lemah langsung di dalam chip untuk menghemat komponen PCB.</p>
  <h4>Poin bahasan</h4><p>Sejumlah MCU modern (seperti keluarga STM32G4 atau PIC) menyertakan <strong>Op-Amp/PGA</strong> internal untuk memperkuat sinyal shunt resistor arus motor sebelum masuk ke ADC internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan non-inverting <code>G = 1 + (R_f / R_g)</code>, dapat diprogram lewat register tanpa mengganti resistor PCB (Fraden, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Shunt arus <code>10 mΩ</code> pada <code>2 A</code> memberi <code>20 mV</code>. 2. PGA <code>G = 16×</code> → sinyal jadi <code>320 mV</code> siap dibaca ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai PGA internal menekan biaya komponen luar dan memperkecil luas papan kontrol motor kompak. Latihan: sebutkan satu batasan tegangan kerja op-amp internal dibanding op-amp eksternal presisi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Integrasi <em>analog front-end</em> kompak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sensor arus.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sinyal negatif di bawah <code>0 V</code> ke masukan op-amp internal bersuplai tunggal <code>0–3,3 V</code>.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan Referensi Internal (VREFINT) dan Kalibrasi ADC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengoreksi pembacaan ADC saat tegangan suplai baterai <code>V_dd</code> mulai menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi pembacaan ADC saat tegangan suplai baterai <code>V_dd</code> mulai menurun.</p>
  <h4>Poin bahasan</h4><p>Bila <code>V_ref</code> terhubung ke <code>V_dd</code> baterai yang turun dari <code>3,3 V</code> ke <code>2,8 V</code>, seluruh bacaan ADC ikut bergeser naik. Membaca kanal internal <strong>VREFINT</strong> (~1,2 V stabil) memungkinkan perhitungan ulang <code>V_dd</code> aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan suplai aktual <code>V_dd = V_REFINT_kal × (FullScale / ADC_vrefint)</code> (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>V_REFINT = 1,21 V</code>, <code>ADC_vrefint = 1.650</code> (12-bit <code>4.095</code>). 2. <code>V_dd ≈ 1,21 × (4.095 / 1.650) ≈ 3,00 V</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Trik ini menghilangkan kebutuhan referensi eksternal mahal pada perangkat sensor IoT bertenaga baterai litium. Latihan: mengapa bacaan sensor suhu terlihat naik saat baterai hampir habis bila memakai <code>V_dd</code> mentah?</p>
  <h4>Batas Cakupan</h4><p>Akurasi pengukuran daya baterai.</p>
  <h4>Keterkaitan</h4><p>Menunjang studi kasus IoT Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan <code>V_ref</code> selalu tepat <code>3,300 V</code> sepanjang masa pakai baterai.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Suhu Internal MCU dan Batas Penggunaannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memantau panas internal silikon chip untuk proteksi termal atau derating frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau panas internal silikon chip untuk proteksi termal atau derating frekuensi.</p>
  <h4>Poin bahasan</h4><p>Sensor suhu di dalam <em>die</em> silikon mengukur suhu persimpangan (<strong>junction temperature</strong>, <code>T_j</code>), bukan suhu udara ruangan, karena panas dari daya aktif chip sendiri menaikkan suhu internal beberapa derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi <code>T_j = T_amb + (P_total × R_θJA)</code>, dengan <code>R_θJA</code> resistansi termal paket (°C/W) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>T_amb = 40 °C</code>, <code>P = 0,2 W</code>, <code>R_θJA = 50 °C/W</code>. 2. <code>T_j = 40 + 10 = 50 °C</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan sensor internal untuk peringatan panas berlebih MCU, namun selalu pasang sensor eksternal (NTC/DS18B20) bila ingin mengukur suhu ruang. Latihan: mengapa sensor internal kurang akurat untuk termometer ruangan?</p>
  <h4>Batas Cakupan</h4><p>Pemantauan kesehatan termal chip.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daya dinamis Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan sensor internal die MCU sebagai pengukur suhu ruangan presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Arsitektur 8-Bit Klasik: 8051, AVR, dan PIC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ciri teknis ketiga keluarga MCU 8-bit klasik yang masih luas ditemui pada produk industri dan pembelajaran.</p>
  <details>
  <summary><h3>A. Arsitektur Intel 8051 dan Varian Modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal struktur register akumulator, memori terpisah, serta alasan 8051 tetap bertahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal struktur register akumulator, memori terpisah, serta alasan 8051 tetap bertahan.</p>
  <h4>Poin bahasan</h4><p>Keluarga <strong>8051</strong> memiliki inti akumulator (<code>ACC</code>), bus memori eksternal/internal terpisah, dan bit-addressable RAM. Varian modern (<em>1T 8051</em>) mampu mengeksekusi instruksi 12× lebih cepat dari desain asli 1980-an.</p>
  <h4>Definisi &amp; notasi</h4><p>8051 klasik membagi 1 siklus mesin menjadi 12 pulsa clock; varian 1T modern mengeksekusi dalam 1 pulsa (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kristal <code>12 MHz</code>: 8051 klasik = <code>1 MIPS</code>. 2. Varian 1T modern pada clock sama = hingga <code>12 MIPS</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya sangat rendah menjadikan 8051 modern masih dipakai pada pengisi daya, kontrol LED, dan peralatan dapur massal. Latihan: mengapa 8051 klasik membutuhkan kristal <code>11,0592 MHz</code> untuk baud rate UART?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman sejarah dan pasar MCU.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan ARM Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai kode penunda untuk 8051 klasik pada chip 1T modern tanpa menyesuaikan faktor 12×.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur AVR (ATmega/ATtiny): RISC 32 Register</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami keunggulan arsitektur RISC satu siklus pada ekosistem AVR dan Arduino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan arsitektur RISC satu siklus pada ekosistem AVR dan Arduino.</p>
  <h4>Poin bahasan</h4><p><strong>AVR</strong> memadukan 32 register kerja umum langsung terhubung ke ALU dengan arsitektur Harvard murni. Mayoritas instruksi selesai dalam 1 siklus clock sehingga kinerja per MHz sangat tinggi untuk kelas 8-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja mendekati <code>1 MIPS/MHz</code>; contoh ATmega328P <code>16 MHz</code> mencapai hingga <code>16 MIPS</code> (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek kapasitas ATmega328P: Flash <code>32 KB</code>, SRAM <code>2 KB</code>, EEPROM <code>1 KB</code>. 2. Cukup untuk prototipe dan kendali sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Keterbatasan utama AVR adalah ketiadaan FPU serta ruang SRAM kecil (2 KB) yang mudah penuh jika memproses string besar. Latihan: sebutkan dampak memproses array <code>float[300]</code> di ATmega328P.</p>
  <h4>Batas Cakupan</h4><p>Ekosistem prototipe dan pendidikan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan ARM Cortex-M Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas SRAM <code>2 KB</code> mampu menampung buffer gambar OLED warna penuh.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur PIC (Microchip): Periferal Analog Kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali pembagian keluarga PIC16/PIC18 serta keunggulan <em>Core Independent Peripherals</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pembagian keluarga PIC16/PIC18 serta keunggulan <em>Core Independent Peripherals</em>.</p>
  <h4>Poin bahasan</h4><p>MCU <strong>PIC</strong> terkenal karena kekebalan derau industri, dokumentasi lengkap, dan fitur <strong>CIP</strong> (<em>Core Independent Peripherals</em>) yang membolehkan logika internal berjalan bahkan saat CPU tidur.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur PIC16 klasik membagi instruksi menjadi 4 siklus clock (<code>F_osc / 4 = F_cy</code>) (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kristal <code>20 MHz</code> pada PIC16 → kecepatan eksekusi instruksi <code>F_cy = 5 MIPS</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Fitur CLC (<em>Configurable Logic Cell</em>) pada PIC modern memungkinkan rangkaian logika kecil langsung di dalam chip tanpa IC gerbang eksternal. Latihan: sebutkan keuntungan <em>Core Independent Peripherals</em> untuk sistem berdaya rendah.</p>
  <h4>Batas Cakupan</h4><p>Solusi industri kokoh dan hemat daya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi kristal <code>F_osc</code> langsung dengan kecepatan siklus instruksi <code>F_cy</code> pada PIC16.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Bit-Width 8-Bit pada Kendali Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis lonjakan jumlah siklus CPU saat mengolah bilangan 32-bit atau <em>floating-point</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis lonjakan jumlah siklus CPU saat mengolah bilangan 32-bit atau <em>floating-point</em>.</p>
  <h4>Poin bahasan</h4><p>Pada MCU 8-bit, penjumlahan atau perkalian 32-bit harus dipecah menjadi puluhan instruksi ALU berurutan, dan operasi <em>floating-point</em> diemulasi penuh lewat perangkat lunak yang sangat lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu operasi <code>float</code> perkalian di 8-bit dapat memakan <code>100–300</code> siklus clock vs <code>1–3</code> siklus di Cortex-M4F (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Filter PID <code>float</code> di 8-bit 16 MHz → waktu eksekusi ~<code>200 µs</code>. 2. Di Cortex-M4F 168 MHz → hanya ~<code>2 µs</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika algoritma memerlukan banyak trigonometri, matriks, atau Kalman filter, beralih ke 32-bit jauh lebih hemat waktu dan energi. Latihan: mengapa perkalian <em>fixed-point</em> sering dipakai di MCU 8-bit?</p>
  <h4>Batas Cakupan</h4><p>Batas teknis sebelum migrasi ke 32-bit.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan algoritma FFT besar atau matriks invers <code>float</code> di MCU 8-bit 16 MHz.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih MCU 8-Bit di Era 32-Bit Murah?</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang faktor biaya massal, kemudahan solder, dan kesederhanaan rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang faktor biaya massal, kemudahan solder, dan kesederhanaan rangkaian.</p>
  <h4>Poin bahasan</h4><p>MCU 8-bit tetap unggul pada produksi jutaan unit dengan logika sangat sederhana (paket SOT-23 6-pin harga beberapa sen), suhu ekstrem, atau perangkat legasi yang sudah tersertifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi menggabungkan harga unit, luas PCB, ukuran Flash/RAM, dan biaya migrasi kode (<em>switching cost</em>) (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kontrol timer lampu 1 input 1 output → ATtiny/PIC 8-pin cukup. 2. Mesin cerdas berlayar &amp; jaringan → Cortex-M.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti MCU 8-bit yang sudah stabil di produk terjual hanya demi mengikuti tren teknologi justru menambah risiko rekayasa. Latihan: sebutkan dua keunggulan praktis MCU 8-bit untuk proyek kendali sangat sederhana.</p>
  <h4>Batas Cakupan</h4><p>Keputusan rekayasa pragmatis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai MCU 8-bit karena kebiasaan lama meski algoritma sudah membutuhkan RAM <code>64 KB</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur 32-Bit Modern: Keluarga ARM Cortex-M</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan lini prosesor ARM Cortex-M0+, M3, M4F, M7, hingga M33 beserta fitur DSP dan keamanan.</p>
  <details>
  <summary><h3>A. Cortex-M0 dan M0+: Efisiensi Daya dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal inti 32-bit paling kecil yang menjadi pengganti ekonomis MCU 8-bit dan 16-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal inti 32-bit paling kecil yang menjadi pengganti ekonomis MCU 8-bit dan 16-bit.</p>
  <h4>Poin bahasan</h4><p><strong>Cortex-M0/M0+</strong> menggunakan subset instruksi Thumb ringkas dengan pipeline 2–3 tahap, menghasilkan jumlah gerbang silikon sangat kecil dan konsumsi daya ultra-rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi daya dinamis sangat efisien (kelas puluhan <code>µA/MHz</code>) pada node silikon modern (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sensor suhu nirkabel baterai koin → Cortex-M0+ <code>32–48 MHz</code>, Flash <code>64 KB</code>, SRAM <code>8–16 KB</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya chip Cortex-M0+ kini bersaing langsung dengan MCU 8-bit namun menawarkan ruang alamat 32-bit yang jauh lebih lega. Latihan: sebutkan keterbatasan utama Cortex-M0+ dibanding M4F dalam pemrosesan sinyal.</p>
  <h4>Batas Cakupan</h4><p>Pintu masuk keluarga 32-bit hemat daya.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan M4/M7 pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan Cortex-M0+ untuk menjalankan kontrol FOC motor ber-floating point berat.</p>
  </details>
  <details>
  <summary><h3>B. Cortex-M3 dan M4F: FPU dan Instruksi DSP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan akselerasi perangkat keras untuk filter digital, PID cepat, dan kontrol motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan akselerasi perangkat keras untuk filter digital, PID cepat, dan kontrol motor.</p>
  <h4>Poin bahasan</h4><p><strong>Cortex-M3</strong> menambah set instruksi Thumb-2 penuh dan pembagian perangkat keras. <strong>Cortex-M4F</strong> menambahkan ekstensi <strong>DSP</strong> (SIMD, MAC 1 siklus) serta <strong>FPU</strong> <em>single-precision</em> (<code>float</code> 32-bit).</p>
  <h4>Definisi &amp; notasi</h4><p>Instruksi <em>Multiply-Accumulate</em> (MAC) 1 siklus mempercepat perhitungan filter FIR dan kendali PID secara drastis (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Aktifkan FPU <code>-mfpu=fpv4-sp-d16</code>. 2. Hitung akar kuadrat <code>sqrtf()</code> dalam ~14 siklus perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Cortex-M4F (seperti STM32F4/G4) menjadi tulang punggung drone, printer 3D, dan pengendali motor servo industri. Latihan: mengapa memakai <code>double</code> (64-bit) justru melambatkan M4F yang FPU-nya hanya <code>float</code> 32-bit?</p>
  <h4>Batas Cakupan</h4><p>Standar utama mekatronika modern.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka <code>3.14</code> (tanpa sufiks <code>f</code>) pada Cortex-M4F sehingga kompiler memaksa emulasi <code>double</code> lunak.</p>
  </details>
  <details>
  <summary><h3>C. Cortex-M7: Dual-Issue, Cache, dan TCM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami inti berkinerja tinggi untuk pemrosesan sinyal berat, audio, dan grafis lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami inti berkinerja tinggi untuk pemrosesan sinyal berat, audio, dan grafis lokal.</p>
  <h4>Poin bahasan</h4><p><strong>Cortex-M7</strong> berjalan di atas <code>400–600 MHz</code> dengan pipeline <em>dual-issue</em>, <strong>I-Cache/D-Cache</strong>, FPU <em>double-precision</em>, serta <strong>TCM</strong> (<em>Tightly Coupled Memory</em>) berlatensi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberadaan D-Cache menuntut operasi <em>cache clean/invalidate</em> saat bertukar buffer dengan DMA (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Taruh kode kontrol waktu-nyata kritis di <code>ITCM</code>. 2. Taruh data loop cepat di <code>DTCM</code> bebas <em>cache miss</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengabaikan koherensi D-Cache saat menggunakan DMA sering memicu bug aneh berupa data lama yang terus terbaca. Latihan: mengapa akses <code>DTCM</code> selalu lebih deterministik dibanding <code>D-Cache</code>?</p>
  <h4>Batas Cakupan</h4><p>Puncak performa mikrokontroler bare-metal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan DMA Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sinkronisasi cache saat DMA menulis ke SRAM biasa yang ter-cache pada M7.</p>
  </details>
  <details>
  <summary><h3>D. Cortex-M33 dan Ekstensi Keamanan TrustZone</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memisahkan ruang firmware aman (<em>Secure</em>) dan tidak aman (<em>Non-Secure</em>) di tingkat silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan ruang firmware aman (<em>Secure</em>) dan tidak aman (<em>Non-Secure</em>) di tingkat silikon.</p>
  <h4>Poin bahasan</h4><p><strong>Cortex-M33</strong> (arsitektur Armv8-M) menggabungkan fitur DSP/FPU dengan <strong>TrustZone</strong>, memungkinkan penyimpanan kunci kriptografi dan <em>secure boot</em> terisolasi penuh dari kode jaringan/aplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Akses langsung dari kode <em>Non-Secure</em> ke memori <em>Secure</em> langsung dicegah perangkat keras (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan kunci TLS dan bootloader di zona <em>Secure</em>. 2. Jalankan protokol Wi-Fi/MQTT di zona <em>Non-Secure</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Isolasi perangkat keras meminimalkan risiko kebocoran kunci rahasia bahkan jika modul jaringan mengalami celah keamanan. Latihan: sebutkan perbedaan antara proteksi MPU biasa dengan TrustZone.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur keamanan IoT modern.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi RDP Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh stack komunikasi jaringan bersama kunci enkripsi dalam satu zona terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Singkat RISC-V di Dunia Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali alternatif set instruksi terbuka yang mulai diadopsi luas di chip tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali alternatif set instruksi terbuka yang mulai diadopsi luas di chip tertanam.</p>
  <h4>Poin bahasan</h4><p><strong>RISC-V</strong> adalah arsitektur set instruksi terbuka (<em>open-source ISA</em>) tanpa biaya lisensi royalti inti. Keluarga seperti RV32IMC mulai populer di perangkat IoT murah (misal seri ESP32-C).</p>
  <h4>Definisi &amp; notasi</h4><p>Modularitas ekstensi (<code>I</code> integer, <code>M</code> multiply, <code>C</code> compressed 16-bit) menyamai kepadatan kode Thumb-2 (Waterman &amp; Asanović, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek ekstensi inti (contoh <code>RV32IMC</code>). 2. Gunakan toolchain GCC RISC-V standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun ekosistem komersial ARM masih jauh lebih matang, RISC-V menjadi alternatif strategis yang tumbuh cepat. Latihan: sebutkan satu keunggulan model lisensi RISC-V dibanding arsitektur tertutup.</p>
  <h4>Batas Cakupan</h4><p>Wawasan perkembangan industri terkini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan arsitektur inti.</p>
  <h4>Kesalahan umum</h4><p>Mengira kode mesin biner ARM dapat langsung dijalankan di atas chip RISC-V tanpa kompilasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kebutuhan Perangkat Keras Minimum dan Tata Letak PCB MCU</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rangkaian pendukung wajib agar mikrokontroler menyala stabil dan bebas reset liar di lingkungan industri.</p>
  <details>
  <summary><h3>A. Kapasitor Decoupling (Bypass) di Setiap Pasangan VDD–VSS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan lonjakan arus sesaat saat transistor internal berpindah logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lonjakan arus sesaat saat transistor internal berpindah logika.</p>
  <h4>Poin bahasan</h4><p>Setiap pasangan pin catu daya <code>VDD–VSS</code> wajib dipasang kapasitor keramik <strong><code>100 nF</code> (0,1 µF)</strong> sedekat mungkin dengan kaki chip, ditambah kapasitor <em>bulk</em> <code>4,7–10 µF</code> per catu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor keramik menekan penurunan tegangan sesaat <code>ΔV = L × (dI / dt)</code> akibat induktansi jalur tembaga (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempatkan <code>100 nF</code> kurang dari <code>2–3 mm</code> dari tiap pin <code>VDD</code>. 2. Hubungkan kaki <code>VSS</code> langsung ke <em>ground plane</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurangnya decoupling adalah penyebab paling umum reset acak dan pembacaan ADC melompat saat pin output berubah serempak. Latihan: mengapa satu kapasitor <code>10 µF</code> besar tidak bisa menggantikan beberapa kapasitor <code>100 nF</code> lokal?</p>
  <h4>Batas Cakupan</h4><p>Pondasi kestabilan listrik PCB.</p>
  <h4>Keterkaitan</h4><p>Menunjang akurasi ADC Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh kapasitor decoupling berjajar rapi di sudut jauh papan dari chip MCU.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Reset Eksternal (NRST) dan Pin Boot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga sinyal reset bersih dari lonjakan derau serta mencegah salah masuk mode bootloader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga sinyal reset bersih dari lonjakan derau serta mencegah salah masuk mode bootloader.</p>
  <h4>Poin bahasan</h4><p>Pin <code>NRST</code> dilengkapi kapasitor kecil (<code>100 nF</code>) ke ground dan resistor <em>pull-up</em> (<code>10 kΩ</code>) untuk meredam gangguan transien. Pin <code>BOOT0</code> diberi resistor <em>pull-down</em> (<code>10 kΩ</code>) agar stabil di mode Flash.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu <code>τ = R × C = 10 kΩ × 100 nF = 1 ms</code> menyaring pulsa derau pendek pada jalur reset (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang <code>R_pu = 10 kΩ</code> dan <code>C = 100 nF</code> di pin <code>NRST</code>. 2. Jaga jalur reset pendek menjauh dari relay.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkungan bergetar atau banyak sakelar motor, jalur <code>NRST</code> panjang bertindak seperti antena yang memicu reset palsu. Latihan: mengapa tombol reset manual perlu kapasitor paralel kecil?</p>
  <h4>Batas Cakupan</h4><p>Keandalan sirkuit startup fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proses boot Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur reset panjang dekat koil kontaktor tanpa filter RC.</p>
  </details>
  <details>
  <summary><h3>C. Layout Kristal Eksternal dan Kapasitor Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung nilai kapasitor beban kristal agar osilator selalu bergetar stabil tepat di frekuensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kapasitor beban kristal agar osilator selalu bergetar stabil tepat di frekuensinya.</p>
  <h4>Poin bahasan</h4><p>Kristal kuarsa dipasang sedekat mungkin dengan pin <code>OSC_IN/OSC_OUT</code> dengan dua kapasitor beban identik <code>C1, C2</code> ke ground, serta dikelilingi area bebas jalur sinyal cepat (<em>guard ring</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus estimasi: <code>C_L = (C1 × C2) / (C1 + C2) + C_stray</code>; untuk <code>C1 = C2 = C</code>: <code>C = 2 × (C_L − C_stray)</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kristal <code>C_L = 12 pF</code>, <code>C_stray ≈ 3 pF</code>. 2. <code>C = 2 × (12 − 3) = 18 pF</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai kapasitor beban yang salah jauh menggeser frekuensi clock ratusan ppm hingga membuat komunikasi USB/CAN gagal. Latihan: hitung <code>C</code> jika <code>C_L = 10 pF</code> dan <code>C_stray = 2 pF</code>.</p>
  <h4>Batas Cakupan</h4><p>Kestabilan sumber detak perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan clock Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur komunikasi PWM kecepatan tinggi melintas tepat di bawah bodi kristal.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Ground Analog (VDDA/VSSA) untuk ADC Bersih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah derau pensaklaran digital masuk ke referensi tegangan pengukuran sensor analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah derau pensaklaran digital masuk ke referensi tegangan pengukuran sensor analog.</p>
  <h4>Poin bahasan</h4><p>Pin suplai analog <code>VDDA</code> disaring lewat <strong>ferrite bead</strong> dan kapasitor <code>100 nF + 1 µF</code> dari rel digital <code>VDD</code> agar ADC internal bebas lonjakan switching.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman frekuensi tinggi ferrite bead memutus rambatan derau clock puluhan MHz ke sisi analog (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang ferrite bead seri antara <code>VDD</code> dan <code>VDDA</code>. 2. Tambah kapasitor <code>1 µF</code> + <code>100 nF</code> dekat pin <code>VDDA</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah sederhana berbiaya murah ini dapat memangkas sebaran pembacaan ADC internal hingga beberapa LSB. Latihan: mengapa kedua ground (analog &amp; digital) biasanya disatukan hanya di satu titik bintang?</p>
  <h4>Batas Cakupan</h4><p>Desain <em>mixed-signal</em> papan kontrol.</p>
  <h4>Keterkaitan</h4><p>Menunjang akurasi ADC Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyambung <code>VDDA</code> tanpa penyaringan langsung ke rel daya motor DC.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi ESD dan Tegangan Lebih pada Pin I/O Luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi pintu masuk PCB yang terhubung langsung ke tombol, kabel luar, atau sensor lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi pintu masuk PCB yang terhubung langsung ke tombol, kabel luar, atau sensor lapangan.</p>
  <h4>Poin bahasan</h4><p>Sinyal yang keluar melalui konektor eksternal rawan tersambar listrik statis (<strong>ESD</strong>) maupun salah sambung tegangan. Tambahkan resistor seri (<code>100–1 kΩ</code>), dioda <strong>TVS</strong>, atau optocoupler isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas pin MCU umumnya melarang tegangan melampaui <code>V_dd + 0,3 V</code> atau di bawah <code>−0,3 V</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Input tombol luar → resistor seri <code>1 kΩ</code> + TVS <code>5 V</code> + filter RC. 2. Input 24 V pabrik → wajib optocoupler.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya beberapa ratus rupiah untuk dioda TVS menyelamatkan MCU utama dari kerusakan permanen saat perakitan maupun operasional. Latihan: sebutkan dua bahaya menyambung kabel luar panjang langsung ke pin GPIO.</p>
  <h4>Batas Cakupan</h4><p>Ketahanan fisik lapangan industri.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek perangkat keras Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sinyal sakelar limit 24 V pabrik langsung ke pin GPIO 3,3 V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Matriks Seleksi Mikrokontroler untuk Proyek Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum parameter kuantitatif dan strategis untuk memilih MCU paling tepat.</p>
  <details>
  <summary><h3>A. Menghitung Anggaran Memori Flash dan SRAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperkirakan kebutuhan memori kode dan data sejak awal desain dengan margin aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kebutuhan memori kode dan data sejak awal desain dengan margin aman.</p>
  <h4>Poin bahasan</h4><p>Hitung perkiraan ukuran driver/protokol (misal stack BLE/MQTT memakan <code>100–200 KB</code> Flash) ditambah logika aplikasi, lalu sediakan <strong>cadangan 30%–50%</strong> untuk pembaruan fitur masa depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas minimum <code>Mem_pilih ≥ 1,4 × Mem_estimasi</code> (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Estimasi aplikasi = <code>40 KB</code> Flash, <code>12 KB</code> RAM. 2. Target pilih minimal <code>64 KB</code> Flash dan <code>20 KB</code> RAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih varian memori terlalu pas sering memaksa pengembang mengganti chip di tengah proyek saat fitur keamanan baru ditambahkan. Latihan: mengapa cadangan memori sangat penting pada produk yang mendukung OTA?</p>
  <h4>Batas Cakupan</h4><p>Perencanaan sumber daya firmware.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan memori Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih MCU Flash <code>16 KB</code> hanya karena prototipe awal hari pertama berukuran <code>14 KB</code>.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Jumlah Pin, Periferal, dan Kompatibilitas Paket</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tidak ada konflik pin alternatif (<em>alternate function</em>) pada skematik awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada konflik pin alternatif (<em>alternate function</em>) pada skematik awal.</p>
  <h4>Poin bahasan</h4><p>Periksa fungsi pin alternatif menggunakan alat seperti <em>pinout configurator</em> vendor karena satu pin sering dipakai bergantian oleh SPI, Timer, dan ADC. Sediakan minimal 10% pin cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan paket (<strong>LQFP</strong>, <strong>QFN</strong>, <strong>TSSOP</strong>) menyeimbangkan kemudahan perakitan prototipe vs kepadatan PCB produksi (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar semua kebutuhan GPIO/ADC/PWM/UART. 2. Petakan di configurator. 3. Pastikan tidak ada benturan kanal timer/DMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket <code>LQFP-48/64</code> jauh lebih mudah diukur dengan probe osiloskop di lab daripada paket <code>BGA</code> tersembunyi. Latihan: sebutkan satu risiko utama menggunakan paket <code>QFN</code> tanpa <em>test pad</em> pada prototipe pertama.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan revisi PCB.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata letak Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membeli chip sebelum memeriksa benturan <em>pin multiplexing</em> periferal di lembar data.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Kecepatan CPU, FPU, dan Periferal Khusus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencocokkan beban komputasi algoritma dan kebutuhan modul kontrol khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan beban komputasi algoritma dan kebutuhan modul kontrol khusus.</p>
  <h4>Poin bahasan</h4><p>Tentukan apakah aplikasi memerlukan <strong>FPU</strong> (PID/DSP), <strong>advanced timer</strong> (dead-time komplementer motor 3-fasa), <strong>CAN/Ethernet</strong>, atau <strong>USB</strong>. Periferal khusus jauh lebih hemat dibanding emulasi perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan CPU dinilai berdasarkan kombinasi frekuensi clock dan CPI/ekstensi instruksi (misal Cortex-M4F vs M0+) (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kontrol motor BLDC → wajib <em>advanced timer</em> 3-fasa + dead-time + ADC sinkron. 2. Logger sederhana → cukup M0+.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih MCU dengan peripheral perangkat keras cocok memangkas kompleksitas kode secara drastis. Latihan: mengapa timer dengan fitur <em>dead-time</em> wajib pada kendali jembatan MOSFET setengah/penuh?</p>
  <h4>Batas Cakupan</h4><p>Pencocokan kebutuhan komputasi.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 5 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dukungan FPU pada sistem yang menuntut kendali matriks waktu nyata.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Ekosistem, Ketersediaan Stok, dan Umur Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mempertimbangkan faktor non-teknis seperti ketersediaan pasokan, lisensi alat, dan komunitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan faktor non-teknis seperti ketersediaan pasokan, lisensi alat, dan komunitas.</p>
  <h4>Poin bahasan</h4><p>Pastikan ketersediaan distributor resmi, ketersediaan pin-to-pin keluarga sama (untuk opsi upgrade), dukungan <em>open-source toolchain</em> (GCC), serta jaminan umur pasokan (<em>longevity</em> 10 tahun untuk industri).</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi kelayakan mencakup biaya chip, biaya alat debug, ketersediaan stok, dan dukungan pustaka vendor (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek ketersediaan stok di 2 distributor. 2. Pastikan ada varian pin-kompatibel dengan Flash 2× lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih chip langka dengan harga termurah bisa menghentikan jalur produksi selama berbulan-bulan bila stok global kosong. Latihan: sebutkan manfaat memilih keluarga MCU yang memiliki varian pin-kompatibel.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi risiko rantai pasok teknik.</p>
  <h4>Keterkaitan</h4><p>Menutup perencanaan seleksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih MCU yang berstatus <em>Not Recommended for New Designs</em> (NRND) untuk produk baru.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Akhir Sebelum Desain PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan 6 verifikasi wajib sebelum mengunci pilihan chip pada skematik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 6 verifikasi wajib sebelum mengunci pilihan chip pada skematik.</p>
  <h4>Poin bahasan</h4><p>Pastikan enam hal tuntas: suplai daya &amp; arus, ukuran Flash/SRAM + margin, pinout tanpa konflik, ketersediaan SWD/JTAG, rentang suhu industri (<code>−40 s.d. +85 °C</code>), dan referensi decoupling resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi sistematis menekan risiko <em>board spin</em> mahal akibat kesalahan arsitektur awal (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek daya. 2. Cek memori. 3. Cek pinout. 4. Cek header SWD. 5. Cek suhu. 6. Cek stok distributor.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu tinjauan skematik 30 menit berbasis daftar periksa ini dapat menghemat biaya dan waktu revisi PCB berminggu-minggu. Latihan: tambahkan satu poin verifikasi yang spesifik untuk proyek aktuator bertegangan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Gerbang akhir sebelum pabrikasi prototipe.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak PCB produksi massal tanpa menguji papan evaluasi (<em>eval board</em>) terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Node Sensor IoT Industri Berdaya Baterai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan arsitektur MCU, manajemen daya, ADC, dan komunikasi serial pada node pemantau nirkabel.</p>
  <details>
  <summary><h3>A. Arsitektur Perangkat Keras Node Pemantau Suhu/Getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun diagram blok efisien berbasis Cortex-M0+ atau M4 berdaya ultra-rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram blok efisien berbasis Cortex-M0+ atau M4 berdaya ultra-rendah.</p>
  <h4>Poin bahasan</h4><p>Node membaca sensor suhu/getaran tiap 10 detik, mengirim ringkasan via modul LoRa/BLE lewat SPI/UART, lalu segera tidur dalam mode Stop (<code>~2–5 µA</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh catu sensor eksternal diputus lewat sakelar MOSFET sisi-tinggi (<em>load switch</em>) saat MCU tidur (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun tiap <code>10 s</code>. 2. Nyalakan sensor → tunggu stabil <code>5 ms</code>. 3. Baca ADC/I2C → kirim paket <code>40 ms</code> → matikan sensor → Stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemutusan daya sensor eksternal sering menghemat arus lebih besar daripada mengoptimalkan mode tidur MCU sendiri. Latihan: sebutkan manfaat mengirim ringkasan data dibanding seluruh sampel mentah.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis Bab 3 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11 tentang VREFINT.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan modul radio dan sensor eksternal sepanjang waktu meski data hanya dikirim tiap menit.</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Daya dan Estimasi Umur Baterai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung konsumsi rata-rata mAh untuk memprediksi berapa tahun node bekerja mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi rata-rata mAh untuk memprediksi berapa tahun node bekerja mandiri.</p>
  <h4>Poin bahasan</h4><p>Total muatan per siklus dihitung dengan menjumlahkan perkalian arus dan durasi setiap fase: tidur, bangun, baca sensor, dan transmisi radio.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur baterai <code>t_jam = Kapasitas_mAh / I_rata_rata_mA</code>, dikalikan faktor derating <code>0,8</code> untuk self-discharge (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tidur <code>5 µA × 9,95 s = 0,05 mAs</code>; aktif <code>50 mA × 0,05 s = 2,5 mAs</code>. 2. <code>I_avg = 2,55 / 10 = 0,255 mA</code>. 3. Baterai <code>2.400 mAh × 0,8 / 0,255 ≈ 7.529 jam</code> (~313 hari).</p>
  <h4>Contoh &amp; latihan</h4><p>Memperpanjang interval kirim dari 10 detik menjadi 60 detik langsung menaikkan umur baterai mendekati 5 tahun. Latihan: hitung umur baterai bila fase transmisi dipangkas dari <code>50 ms</code> menjadi <code>20 ms</code>.</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi desain ultra-low-power.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus daya Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung umur baterai hanya menggunakan angka arus mode tidur tanpa memperhitungkan pulsa transmisi radio.</p>
  </details>
  <details>
  <summary><h3>C. Akuisisi Getaran Cepat Memakai ADC + DMA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencuplik blok data getaran bantalan mesin secara seragam tanpa membebani CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencuplik blok data getaran bantalan mesin secara seragam tanpa membebani CPU.</p>
  <h4>Poin bahasan</h4><p>Timer hardware memicu konversi ADC pada frekuensi tepat (misal <code>2 kHz</code>), sementara <strong>DMA</strong> langsung mengisi 512 sampel ke buffer SRAM lalu membangunkan CPU sekali saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemicuan timer menjamin jarak antar sampel seragam bebas <em>jitter</em>, syarat mutlak analisis frekuensi FFT (Doebelin, 2003).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Timer trigger <code>2 kHz</code>. 2. DMA isi <code>512</code> sampel (<code>256 ms</code>). 3. CPU bangun → hitung RMS/FFT → kirim hasil → tidur.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampling berbasis timer + DMA menjaga keakuratan spektrum getaran tanpa membuang daya memutar loop polling. Latihan: mengapa <code>delay()</code> perangkat lunak buruk untuk memicu cuplikan getaran?</p>
  <h4>Batas Cakupan</h4><p>Pola akuisisi sinyal efisien.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencuplik sinyal getaran memakai loop <code>for</code> perangkat lunak yang rentan terpotong interupsi.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Baterai Memakai VREFINT dan Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengirim peringatan daya rendah dan menghentikan penulisan Flash sebelum tegangan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirim peringatan daya rendah dan menghentikan penulisan Flash sebelum tegangan kritis.</p>
  <h4>Poin bahasan</h4><p>Sebelum masuk fase kirim radio yang menyedot arus puncak, firmware membaca tegangan baterai lewat <code>VREFINT</code>. Bila di bawah batas aman (<code>2,9 V</code>), sistem menunda kirim dan mencatat peringatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan dini perangkat lunak melengkapi mekanisme reset perangkat keras (dibahas di Bab 8.A) sebelum tegangan turun kritis (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek <code>V_bat</code> tiap jam. 2. Bila <code>V_bat kurang dari 3,0 V</code>, kirim bit flag <em>Low Battery</em>. 3. Bila <code>&lt; 2,7 V</code>, tahan penulisan Flash.</p>
  <h4>Contoh &amp; latihan</h4><p>Mendeteksi tegangan jatuh lebih awal memberi tim pemeliharaan waktu mengganti baterai sebelum node mati bisu. Latihan: mengapa pemeriksaan tegangan paling baik dilakukan saat beban arus aktif sedang tinggi?</p>
  <h4>Batas Cakupan</h4><p>Keandalan operasi jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis log ke Flash ketika tegangan baterai turun ke batas ambang reset.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Recovery Watchdog untuk Node Terpencil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan node tetap hidup otomatis bila modul radio macet atau terjadi gangguan elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan node tetap hidup otomatis bila modul radio macet atau terjadi gangguan elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Karena node dipasang jauh di atap pabrik atau tangki terpencil, <strong>IWDG</strong> wajib aktif untuk mereset chip jika komunikasi SPI/UART menggantung melampaui timeout.</p>
  <h4>Definisi &amp; notasi</h4><p>Sediakan timeout <code>IWDG</code> sedikit lebih panjang dari durasi maksimum transaksi radio (misal <code>4–10 detik</code>) (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Refresh watchdog tepat sebelum tidur dan setelah transaksi selesai. 2. Batasi <code>while</code> menunggu radio dengan timeout.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghindari loop tunggu tanpa batas (<code>while(!ready)</code>) adalah kunci nomor satu agar node terpencil tidak pernah mati macet. Latihan: mengapa mode Stop panjang perlu menyelaraskan periode bangun dengan IWDG?</p>
  <h4>Batas Cakupan</h4><p>Keamanan operasi tanpa pengawasan.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pertama.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <code>while(UART_busy);</code> tanpa timeout di node sensor yang berada di luar jangkauan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Pengendali Kecepatan Motor BLDC Deterministik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan timer canggih, interupsi cepat, komparator proteksi, dan ADC sinkron pada kendali motor.</p>
  <details>
  <summary><h3>A. Arsitektur Kendali Motor 3-Fasa pada Cortex-M4F</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan advanced timer 6-channel, sensor Hall/encoder, serta ADC arus fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan advanced timer 6-channel, sensor Hall/encoder, serta ADC arus fasa.</p>
  <h4>Poin bahasan</h4><p>Pengendali motor memakai <strong>advanced timer</strong> untuk membangkitkan tiga pasang PWM komplementer dengan <strong>dead-time</strong>, membaca sudut rotor dari Hall/encoder, serta menghitung algoritma PI/FOC di Cortex-M4F.</p>
  <h4>Definisi &amp; notasi</h4><p>Dead-time mencegah <em>shoot-through</em> (kedua MOSFET atas dan bawah menyala bersamaan dan terbakar) (Alciatore &amp; Histand, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Frekuensi PWM <code>20 kHz</code> (<code>50 µs</code>). 2. Sisipkan dead-time <code>500 ns</code>. 3. Jalankan hitung kontrol arus tiap siklus <code>50 µs</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengaturan <em>center-aligned PWM</em> menekan riak arus serta mempermudah sinkronisasi pencuplikan ADC di titik paling bebas derau. Latihan: apa dampak mematikan <em>dead-time</em> pada jembatan inverter 3-fasa?</p>
  <h4>Batas Cakupan</h4><p>Penerapan lengkap Bab 5 dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komparator proteksi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan PWM 3-fasa memakai enam timer berbeda tanpa sinkronisasi fase.</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Waktu Nyata ISR 20 kHz (50 µs)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh tugas baca sensor, hitung kontrol, dan update PWM selesai jauh sebelum periode habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh tugas baca sensor, hitung kontrol, dan update PWM selesai jauh sebelum periode habis.</p>
  <h4>Poin bahasan</h4><p>Pada <code>20 kHz</code>, seluruh rutin ISR (baca arus + baca sudut + PI/FOC + tulis CCR) harus selesai di bawah <strong><code>25–30 µs</code></strong> agar tersisa waktu bagi komunikasi dan tugas latar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukur durasi eksekusi aktual dengan <strong>DWT→CYCCNT</strong> pada clock CPU <code>168 MHz</code> (1 µs = 168 siklus) (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat <code>CYCCNT</code> awal dan akhir ISR. 2. Hasil <code>2.100</code> siklus → <code>2.100 / 168 = 12,5 µs</code> (<code>25%</code> beban CPU).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran siklus nyata membuktikan apakah masih ada ruang untuk fitur filter baru tanpa melanggar deadline. Latihan: hitung persen utilisasi CPU jika ISR memakan <code>40 µs</code> pada periode <code>50 µs</code>.</p>
  <h4>Batas Cakupan</h4><p>Disiplin waktu nyata tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1, Bab 7, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan perintah cetak teks UART di dalam ISR kendali arus <code>20 kHz</code>.</p>
  </details>
  <details>
  <summary><h3>C. Sinkronisasi ADC dengan Titik Tengah PWM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca arus shunt tepat saat tidak ada transisi pensaklaran MOSFET yang penuh derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca arus shunt tepat saat tidak ada transisi pensaklaran MOSFET yang penuh derau.</p>
  <h4>Poin bahasan</h4><p>Transisi nyala/mati MOSFET menciptakan lonjakan derau listrik kuat. Advanced timer memicu <strong>injected ADC</strong> tepat di puncak/lembah <em>center-aligned PWM</em> saat arus fasa stabil dan tenang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemicuan perangkat keras sinkron menjaga ketepatan waktu dalam resolusi puluhan nanodetik (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set <em>Update Event</em> timer sebagai trigger ADC. 2. Baca arus 2 fasa dalam hitungan mikrodetik. 3. Hitung fasa ke-3 dari <code>I_a + I_b + I_c = 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik ini membuat bacaan arus jauh lebih bersih dibanding memicu ADC secara acak dari loop utama. Latihan: mengapa arus fasa ketiga tidak selalu perlu diukur dengan sensor terpisah pada motor simetris?</p>
  <h4>Batas Cakupan</h4><p>Kualitas pengukuran pada sistem daya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membaca ADC arus secara acak tepat di momen MOSFET sedang berpindah keadaan.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Arus Lebih Perangkat Keras (Timer Break)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memutus seluruh enam keluaran PWM seketika bila arus melampaui batas aman inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus seluruh enam keluaran PWM seketika bila arus melampaui batas aman inverter.</p>
  <h4>Poin bahasan</h4><p>Sinyal dari komparator internal langsung masuk ke input <strong>Break (BKIN)</strong> pada advanced timer, memaksa seluruh pin PWM ke keadaan aman (<code>OFF</code>/high-impedance) dalam puluhan nanodetik.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme break berjalan murni di perangkat keras sehingga tetap bekerja meski CPU sedang sibuk atau hang (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Set ambang komparator ke arus maksimum aman. 2. Aktifkan mode <em>Break</em> otomatis. 3. Tampilkan status fault di loop utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Proteksi lapis ganda (hardware break + batas arus lunak PI) merupakan standar keselamatan kontroler motor komersial. Latihan: mengapa batas arus lunak saja tidak cukup melindungi MOSFET dari hubung singkat?</p>
  <h4>Batas Cakupan</h4><p>Aspek keselamatan penggerak industri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11 tentang komparator.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan interupsi perangkat lunak berprioritas rendah untuk memadamkan hubung singkat inverter.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Telemetry Aman Tanpa Mengganggu Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengirim grafik kecepatan, torsi, dan suhu motor ke PC memakai prioritas rendah dan DMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirim grafik kecepatan, torsi, dan suhu motor ke PC memakai prioritas rendah dan DMA.</p>
  <h4>Poin bahasan</h4><p>Komunikasi CAN atau UART berjalan di prioritas NVIC lebih rendah dan memakai <strong>DMA</strong> agar transmisi data tidak pernah memotong ISR <code>20 kHz</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan prioritas menjamin <em>hard real-time</em> kontrol selalu terisolasi dari <em>soft real-time</em> tampilan (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Prioritas <code>0</code>: fault/break. 2. Prioritas <code>1</code>: PWM/ADC <code>20 kHz</code>. 3. Prioritas <code>6</code>: kirim paket telemetry DMA tiap <code>10 ms</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan desain berprioritas rapi, operator dapat memantau grafik motor secara langsung tanpa menimbulkan getaran suara pada putaran rotor. Latihan: apa akibatnya bila prioritas UART disetel lebih tinggi daripada kontrol motor?</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh subsistem tertanam.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus kedua.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan prioritas interupsi telemetry dengan interupsi kendali motor utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Firmware, Dokumentasi, dan Peta Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum dokumentasi perangkat keras–lunak, pembaruan lapangan, serta jembatan menuju Buku 60.</p>
  <details>
  <summary><h3>A. Dokumentasi Pinout, Peta Memori, dan Clock Tree</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun acuan tunggal yang menyatukan tim perancang PCB dan tim pemrogram firmware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun acuan tunggal yang menyatukan tim perancang PCB dan tim pemrogram firmware.</p>
  <h4>Poin bahasan</h4><p>Setiap proyek wajib menyimpan dokumen versi terkendali berisi tabel alokasi pin, konfigurasi clock tree (<code>PSC/PLL</code>), pembagian sektor Flash/SRAM, dan daftar prioritas NVIC.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi sinkron menekan risiko salah konfigurasi pin ketika revisi papan baru dicetak (Barr &amp; Massa, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan tabel pinout CSV di repositori Git. 2. Catat versi hardware (<code>REV-A</code>, <code>REV-B</code>). 3. Tautkan dengan berkas konfigurator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaruan satu dokumen tabel pin menghemat berjam-jam pencarian bug antar teknisi elektro dan firmware. Latihan: sebutkan tiga hal yang paling sering dilupakan saat menulis dokumentasi <em>bring-up</em> PCB baru.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola proyek lintas disiplin.</p>
  <h4>Keterkaitan</h4><p>Menunjang kolaborasi dengan Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Mengubah sambungan pin di PCB tanpa memberi tahu tim pemrograman firmware.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Unit Bring-Up Papan Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjalankan urutan tes terstruktur sebelum mengunggah firmware aplikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan tes terstruktur sebelum mengunggah firmware aplikasi lengkap.</p>
  <h4>Poin bahasan</h4><p>Uji <strong>bring-up</strong> bertahap: cek hubung singkat rel daya → ukur tegangan <code>3,3 V</code> → cek koneksi SWD → uji kedip LED (<code>clock</code>) → uji komunikasi UART/SPI → baru uji aktuator berdaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan bertahap mengisolasi kesalahan perangkat keras lebih awal sebelum tercampur bug perangkat lunak (Valvano, 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur resistansi <code>3V3–GND</code> dengan ohmmeter sebelum daya masuk. 2. Nyalakan lewat catu daya berbatas arus (<em>current limit</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyalakan prototipe pertama memakai catu daya berbatas arus <code>100 mA</code> menyelamatkan puluhan chip bila terjadi solder pendek. Latihan: mengapa tes kedip LED 1 Hz adalah cara cepat memvalidasi konfigurasi PLL?</p>
  <h4>Batas Cakupan</h4><p>Prosedur disiplin laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14 tentang PCB.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambung baterai besar penuh tanpa membatasi arus pada penyalaan pertama papan baru.</p>
  </details>
  <details>
  <summary><h3>C. Checklist Kesiapan Produksi dan Kunci Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh pengaman lapangan aktif sebelum unit dikirim ke pengguna akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh pengaman lapangan aktif sebelum unit dikirim ke pengguna akhir.</p>
  <h4>Poin bahasan</h4><p>Sebelum rilis massal, pastikan: watchdog <strong>IWDG</strong> aktif, <strong>BOD</strong> menyala, <strong>semihosting</strong> dicabut, <strong>RDP Level 1</strong> disetel (sesuai kebijakan), dan nomor versi firmware tercatat jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa rilis mencegah terlewatnya pengaturan debug berbahaya di dalam unit komersial (Arm, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi build mode <code>Release</code> (bukan <code>Debug</code>). 2. Uji reset mati-nyala 10 kali. 3. Arsipkan checksum SHA-256 berkas biner.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan versi biner produksi bersama berkas <code>.elf</code> memudahkan pembacaan <em>HardFault</em> bila kelak ada unit kembali dari lapangan. Latihan: mengapa berkas <code>.elf</code> perlu diarsipkan selain berkas <code>.bin</code>?</p>
  <h4>Batas Cakupan</h4><p>Standar rilis produk industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengirim unit produksi berisi firmware mode debug yang masih menunggu koneksi debugger PC.</p>
  </details>
  <details>
  <summary><h3>D. Pembaruan Berkelanjutan dan Pengelolaan Revisi Errata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca dokumen <em>Errata Sheet</em> silikon pabrikan untuk menghindari bug perangkat keras bawaan chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dokumen <em>Errata Sheet</em> silikon pabrikan untuk menghindari bug perangkat keras bawaan chip.</p>
  <h4>Poin bahasan</h4><p>Tidak ada silikon yang 100% bebas cacat; pabrikan menerbitkan <strong>Errata Sheet</strong> resmi berisi bug periferal tertentu (misal quirk I2C atau ADC) beserta solusi (<em>workaround</em>) perangkat lunaknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Memeriksa revisi <em>die</em> chip terhadap Errata Sheet mencegah pemborosan hari mencari bug yang sebenarnya berasal dari silikon (Mazidi et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Unduh Datasheet + Reference Manual + Errata Sheet terbaru. 2. Cek kode revisi chip. 3. Terapkan workaround yang disarankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sejumlah masalah komunikasi I2C misterius ternyata sudah terdokumentasi jelas pada bab Errata pabrikan beserta solusinya. Latihan: apa perbedaan antara <em>Datasheet</em> dan <em>Reference Manual</em> pada dokumentasi MCU?</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan rekayasa profesional.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemeliharaan produk panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dokumen Errata Sheet dan menganggap setiap keanehan pasti kesalahan kode sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Menuju Pemrograman Embedded C (Transisi ke Buku 60)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyambungkan pemahaman arsitektur silikon pada buku ini ke penguasaan bahasa C level mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyambungkan pemahaman arsitektur silikon pada buku ini ke penguasaan bahasa C level mesin.</p>
  <h4>Poin bahasan</h4><p>Setelah memahami inti CPU, register, peta memori, bus AHB/APB, DMA, NVIC, serta proses boot, pembaca siap menulis kode <strong>Embedded C</strong> yang aman, portabel, dan efisien pada <strong>Buku 60</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan perangkat keras membuat kata kunci seperti <code>volatile</code>, pointer register, dan <em>linker script</em> terasa logis dan nyata (Yiu, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terjemahkan peta memori Bab 4 menjadi skrip linker. 2. Gunakan <code>volatile</code> pada register MMIO Bab 6. 3. Terapkan aturan ISR Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan konsep yang kuat ini menghindarkan pemrogram pemula dari pendekatan &#x27;coba-coba&#x27; saat berhadapan dengan periferal baru. Latihan: sebutkan satu konsep dari buku ini yang paling langsung Anda butuhkan saat belajar pointer C.</p>
  <h4>Batas Cakupan</h4><p>Penutup seri Buku 59 menuju Buku 60.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Buku 60.</p>
  <h4>Kesalahan umum</h4><p>Memulai belajar Embedded C tanpa memahami peta memori dan mekanisme interupsi perangkat keras.</p>
  </details>
</details>
