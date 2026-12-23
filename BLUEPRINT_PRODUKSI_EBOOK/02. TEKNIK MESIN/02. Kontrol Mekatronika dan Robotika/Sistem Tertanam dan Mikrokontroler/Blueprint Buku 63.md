<h1>Interupsi dan Real-Time: Dari ISR ke Schedulability</h1>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &middot; <strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika &middot; <strong>Rumpun:</strong> Sistem Tertanam dan Mikrokontroler &middot; <strong>Buku:</strong> 63</p>
<p><strong>Deskripsi singkat:</strong> Blueprint produksi ebook ini membahas rekayasa interupsi dan penjadwalan waktu-nyata pada sistem tertanam dari level perangkat keras hingga verifikasi matematis: arsitektur NVIC dan tabel vektor, <em>interrupt latency</em>, <em>tail-chaining</em>, <em>lazy stacking</em>, <em>jitter</em>, sumber keterlambatan (<em>interrupt storm</em>, <em>DMA contention</em>, <em>cache/wait state</em>), <em>reentrancy</em>, <em>critical section</em>, <em>ring buffer</em> bebas-kunci, perbandingan <em>polling</em> versus <em>interrupt-driven</em>, teori <em>Rate-Monotonic Scheduling</em> (RMS), <em>Deadline-Monotonic</em> (DMS), <em>Response Time Analysis</em> (RTA) eksak, <em>Earliest Deadline First</em> (EDF), inversi prioritas, timer perangkat keras, komunikasi serial non-blocking, studi kasus terpadu empat tugas, salah tafsir umum, ketahanan <em>watchdog</em>, serta jembatan transisi ke RTOS (Buku 64) dan papan pengembangan (Buku 65).</p>
<p><strong>Target pembaca:</strong> Mahasiswa teknik mesin/mekatronika/elektro, insinyur sistem tertanam pemula–menengah, dan pengembang firmware kendali bare-metal.</p>
<p><strong>Prasyarat:</strong> Pemrograman bahasa C dasar, konsep bilangan biner/heksadesimal, serta dasar arsitektur mikrokontroler dan periferal I/O.</p>
<p><strong>Struktur:</strong> 18 bab &middot; 91 subbab (Bab 1 memiliki 6 subbab; Bab 2–18 masing-masing 5 subbab).</p>
<details>
<summary><h2>Daftar Bab Buku 63</h2></summary>
<ol>
<li>Bab 1: Peta Konsep Real-Time, Interupsi, dan Batas Cakupan</li>
<li>Bab 2: Vektor Interupsi, Kontroler NVIC, dan Hierarki Prioritas</li>
<li>Bab 3: Interrupt Latency, Tail-Chaining, dan Jitter</li>
<li>Bab 4: Sumber Keterlambatan Tersembunyi dan Mitigasinya</li>
<li>Bab 5: Reentrancy, Atomicity, dan Critical Section</li>
<li>Bab 6: Polling versus Interrupt-Driven dan Desain Hibrida</li>
<li>Bab 7: Model Tugas Real-Time dan Konsep Penjadwalan</li>
<li>Bab 8: Rate-Monotonic Scheduling (RMS) dan Deadline-Monotonic (DMS)</li>
<li>Bab 9: Analisis Waktu Respons Eksak (Response Time Analysis / RTA)</li>
<li>Bab 10: Earliest Deadline First (EDF) dan Perbandingan dengan RMS</li>
<li>Bab 11: Inversi Prioritas dan Protokol Penghindaran Dasar</li>
<li>Bab 12: Timer Perangkat Keras, SysTick, dan Penjadwalan Waktu Nyata</li>
<li>Bab 13: Komunikasi Serial, Protokol Berbingkai, dan Batas Waktu ISR</li>
<li>Bab 14: Studi Kasus Terpadu: Sistem Kendali dengan Deadline Ketat</li>
<li>Bab 15: Pola Salah Tafsir Lazim dalam Sistem Interupsi &amp; Real-Time</li>
<li>Bab 16: Desain Deterministik, Watchdog, dan Strategi Pemulihan</li>
<li>Bab 17: Sejarah dan Evolusi Teori Penjadwalan Real-Time</li>
<li>Bab 18: Sintesis, Pertanyaan Terbuka, dan Transisi ke RTOS (Buku 64)</li>
</ol>
</details>
<details>
<summary><h2>Bab 1: Peta Konsep Real-Time, Interupsi, dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab 1 menetapkan fondasi terminologi real-time (hard vs soft), memosisikan mekanisme interupsi perangkat keras di atas eksekusi utama, dan mengunci batas cakupan terhadap Buku 64 (RTOS) serta Buku 65 (papan pengembangan).</p>
  <details>
  <summary><h3>A. Hakikat sistem real-time: benar secara logis dan tepat waktu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketepatan komputasi terhadap ketepatan waktu (deadline) pada kendali mesin dan mekatronika. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1A, pembaca dapat membedakan sistem real-time keras (hard), tegas (firm), dan lunak (soft) menggunakan kriteria konsekuensi lewat deadline.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebenaran ganda pada sistem real-time: nilai keluaran akurat dan waktu penyelesaian tidak melampaui tenggat (deadline).</li>
    <li>Konsekuensi kegagalan pada hard real-time (rem ABS, proteksi arus lebih), firm real-time (bingkai inspeksi kamera usang dibuang), dan soft real-time (pembaruan angka layar operator).</li>
    <li>Perbedaan antara sistem cepat (throughput tinggi) dan sistem deterministik (variansi waktu respons rendah).</li>
    <li>Peran periode pencuplikan (sampling period) dalam menjaga kestabilan lingkar kendali mekanik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu respons (R): selang dari rilis kejadian hingga keluaran selesai. Tenggat (D): batas atas waktu respons yang diizinkan. Determinisme: keterjaminan batas atas waktu respons terburuk (WCRT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi aksi aktuator paling kritis terhadap keselamatan. 2. Tentukan konsekuensi bila keluaran terlambat 1 siklus. 3. Klasifikasikan sebagai hard (bahaya/rusak), firm (data tak bernilai), atau soft (kualitas turun bertahap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengendali arus motor servo berperiode 100 µs (hard) vs pencatat suhu ke kartu SD setiap 1 s (soft). Latihan: klasifikasikan pembacaan encoder sudut 1 kHz dan pembaruan indikator LED status 2 Hz! Jawab: encoder 1 kHz = hard/firm (tergantung loop kendali); LED 2 Hz = soft.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1A: klasifikasi konseptual waktu respons tanpa desain algoritma kendali PID maupun arsitektur RTOS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi 1B (arsitektur interupsi) dan Bab 14 (studi kasus deadline).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap prosesor berkecepatan tinggi otomatis memenuhi syarat hard real-time tanpa jaminan batas waktu terburuk. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Anatomi peristiwa eksternal dan jalur masuk interupsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan fisik dari sinyal gangguan listrik hingga instruksi pertama Interrupt Service Routine (ISR). (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1B, pembaca dapat mengurutkan tahapan perangkat keras sejak permintaan interupsi (IRQ) aktif hingga pengeksekusian handler selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi sinyal IRQ (tepi naik, tepi turun, atau level) oleh periferal atau pin eksternal.</li>
    <li>Pengaturan flag pending dan evaluasi masker/prioritas oleh kontroler interupsi (NVIC pada Arm Cortex-M).</li>
    <li>Penyelamatan konteks otomatis (stacking register) sebelum loncatan ke vektor ISR.</li>
    <li>Pengembalian konteks (unstacking) dan pemulihan instruksi latar belakang yang sempat terhenti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IRQ (Interrupt Request): sinyal permintaan layanan perangkat keras. ISR (Interrupt Service Routine): fungsi penangan interupsi. Flag pending: bit penanda bahwa interupsi menunggu dilayani.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sinyal eksternal memicu bit pending. 2. Kontroler membandingkan prioritas IRQ terhadap tingkat eksekusi aktif. 3. Jika lebih tinggi, inti CPU menyelesaikan/menghentikan instruksi saat ini, menumpuk konteks, lalu melompat ke alamat vektor ISR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa optocoupler indeks poros memicu EXTI0, menetapkan flag PR0, dan memanggil EXTI0_IRQHandler. Latihan: sebutkan dampak bila programmer lupa membersihkan flag pending di dalam ISR! Jawab: CPU langsung masuk kembali ke ISR yang sama tanpa henti (interrupt storm).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1B: alur logis umum berbasis Arm Cortex-M tanpa membahas register spesifik vendor STM32/ESP32 (Buku 65).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1A; menjadi prasyarat langsung bagi 1C (posisi terhadap Buku 64–65) dan Bab 2 (vektor &amp; NVIC).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kode penundaan panjang (busy-wait delay) di dalam ISR sehingga memblokir interupsi berprioritas lebih rendah. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 63 terhadap Buku 64 (RTOS) dan Buku 65 (Development Board)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar pembahasan interupsi dan schedulability bare-metal tidak bertabrakan dengan RTOS atau pemilihan papan. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat memisahkan cakupan Buku 63 (ISR, prioritas perangkat keras, RTA/RMS) dari cakupan Buku 64 (FreeRTOS) dan Buku 65 (papan &amp; flashing).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan Buku 63: interupsi perangkat keras, latency, jitter, reentrancy, critical section, polling vs interrupt, dan uji schedulability matematis.</li>
    <li>Batas terhadap Buku 64: API FreeRTOS (xTaskCreate, xQueueSend, mutex, priority inheritance) dibahas terpisah di Buku 64.</li>
    <li>Batas terhadap Buku 65: perbandingan Arduino/ESP32/STM32, antarmuka USB-serial, flashing, dan breadboard dibahas di Buku 65.</li>
    <li>Kegunaan Buku 63 sebagai prasyarat teknis sebelum memahami penjadwalan preemptive tingkat sistem operasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bare-metal: eksekusi firmware langsung di atas perangkat keras tanpa penjadwal OS. RTOS: kernel waktu-nyata yang mengelola banyak task di atas mekanisme interupsi (dibahas di Buku 64).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan setiap masalah sistem tertanam ke lapisannya: perangkat keras IRQ/ISR (Buku 63), orkestrasi task/sinkronisasi OS (Buku 64), atau konfigurasi papan &amp; debug (Buku 65). 2. Selesaikan batas waktu tingkat perangkat keras sebelum menambah lapisan OS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung WCRT tiga ISR periodik = Buku 63; memilih ukuran stack task FreeRTOS = Buku 64; memasang probe SWD ke papan Nucleo = Buku 65. Latihan: ke buku mana topik priority inheritance pada mutex dimasukkan? Jawab: Buku 64.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1C: peta ruang lingkup seri; tidak membahas instalasi toolchain atau pembuatan proyek RTOS.</p>
  <h4>Keterkaitan</h4>
  <p>Berdiri setelah 1B; mengikat seluruh Bab 2–18 agar tetap fokus pada ISR dan teori penjadwalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang RTOS untuk menutupi cacat ISR lambat padahal interupsi berprioritas tinggi tetap memotong scheduler OS. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Siklus eksekusi bare-metal: superloop dengan latar depan ISR</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pola klasik foreground–background (superloop + ISR) yang umum dipakai pada pengontrol mesin berdaya rendah. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1D, pembaca dapat merancang pemisahan tugas cepat di ISR (foreground) dan pengolahan lambat di main loop (background).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar depan (foreground): ISR singkat yang menangkap data, mencatat timestamp, dan menetapkan flag kejadian.</li>
    <li>Latar belakang (background): loop while(1) yang memproses filter data, antarmuka tombol, dan komunikasi lambat.</li>
    <li>Antrean cincin (ring buffer) berkapasitas tetap sebagai jembatan aman antara produser (ISR) dan konsumen (superloop).</li>
    <li>Penurunan risiko overflow buffer ketika beban pemrosesan latar belakang berfluktuasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superloop: perulangan tak berujung pada fungsi main(). Foreground: kode yang dipicu interupsi. Background: kode yang berjalan saat tidak ada ISR aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan hanya operasi deterministik berdurasi mikrodetik di dalam ISR. 2. Pindahkan parsing, floating-point berat, dan printf ke superloop melalui flag atau ring buffer. 3. Pastikan kapasitas buffer N &gt;= laju kedatangan puncak × waktu layanan maksimum superloop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ISR UART menaruh 1 byte ke ring buffer dalam 2 µs, sedangkan superloop mem-parse bingkai paket 16 byte setiap 2 ms. Latihan: berapa kapasitas minimum buffer jika byte datang tiap 100 µs dan superloop paling lama tertunda 1,2 ms? Jawab: ceil(1,2 ms / 0,1 ms) = 12 byte (pilih 16 atau 32 untuk margin).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1D: pola produser-konsumen tunggal bare-metal; tidak mencakup antrean multi-task FreeRTOS (Buku 64).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1B; menyiapkan pembaca untuk perbandingan polling vs interrupt di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil fungsi format teks (sprintf) atau komunikasi blocking (I2C/SPI polling) langsung di dalam ISR. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Glosarium inti, satuan waktu, dan konvensi notasi buku</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol matematis untuk waktu eksekusi, periode, deadline, blocking, jitter, dan utilisasi CPU sepanjang buku. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1E, pembaca dapat membaca dan menulis persamaan penjadwalan serta tabel anggaran waktu dengan satuan dan notasi yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi satuan SI waktu: sekon (s), milisekon (ms = 10⁻³ s), mikrosekon (µs = 10⁻⁶ s), dan nanosekon (ns = 10⁻⁹ s).</li>
    <li>Notasi tugas/ISR periodik: τ_i = (C_i, T_i, D_i) dengan C_i waktu eksekusi terburuk (WCET), T_i periode, dan D_i tenggat relatif.</li>
    <li>Notasi gangguan tambahan: B_i (waktu pemblokiran maksimum), J_i (release jitter), dan R_i (worst-case response time).</li>
    <li>Notasi utilisasi prosesor U = Σ (C_i / T_i) dan efisiensi beban interupsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WCET (C_i): Worst-Case Execution Time. T_i: periode antar-rilis minimum. D_i: tenggat relatif (biasanya D_i &lt;= T_i). R_i: waktu respons terburuk. U: fraksi beban CPU (0 sampai 1 atau 0%–100%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi seluruh parameter waktu ke satu satuan seragam (misalnya µs atau ms) sebelum menghitung. 2. Pastikan C_i &lt;= D_i &lt;= T_i untuk setiap tugas periodik. 3. Hitung U sebagai jumlah rasio tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas τ_1 memiliki C_1 = 250 µs dan T_1 = 2 ms = 2.000 µs sehingga U_1 = 250/2.000 = 0,125 (12,5%). Latihan: konversi 0,4 ms dan 80 µs ke milisekon lalu jumlahkan! Jawab: 0,4 + 0,08 = 0,48 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1E: daftar simbol standar Buku 63; tidak mencakup pemodelan probabilistik deadline acak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kamus simbol wajib bagi Bab 7 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan mikrosekon pada C_i dan milisekon pada T_i sehingga utilisasi CPU meleset 1.000 kali lipat. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>F. Kaidah keselamatan kode interupsi dalam sistem tertanam kritis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum disiplin penulisan ISR yang aman menurut prinsip MISRA C untuk mencegah perilaku tak terdefinisi dan korupsi memori. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1F, pembaca dapat menyusun daftar periksa keamanan statis untuk fungsi ISR sebelum pengujian perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban mendeklarasikan variabel bersama antara ISR dan main loop dengan kualifikasi volatile agar tidak dihilangkan optimasi kompiler.</li>
    <li>Larangan memanggil fungsi non-reentrant atau alokasi memori dinamis (malloc/free) dari dalam ISR.</li>
    <li>Pentingnya membatasi waktu penonaktifan interupsi global agar tidak melampaui anggaran latency sinyal kritis.</li>
    <li>Penerapan prinsip analisis statis dan kepatuhan kode untuk firmware kendali keselamatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>volatile: kata kunci C yang memaksa kompiler selalu membaca/menulis memori fisik variabel. Reentrant: aman dipanggil ulang secara bersamaan tanpa merusak keadaan global. Non-reentrant: memiliki keadaan statis bersama yang rentan rusak saat terinterupsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit setiap variabel global yang diakses ISR dan main loop: tambahkan volatile dan lindungi akses multi-byte. 2. Periksa daftar pemanggilan fungsi di dalam ISR agar bebas malloc/printf/fungsi pustaka tak aman. 3. Uji batas waktu ISR maksimum secara empiris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deklarasi volatile uint32_t tick_count = 0 mencegah kompiler menyimpan tick_count di register secara permanen dalam loop tunggu. Latihan: mengapa volatile saja tidak cukup untuk variabel 64-bit pada CPU 32-bit? Jawab: karena baca/tulis 64-bit membutuhkan dua instruksi terpisah yang dapat terpotong interupsi (tidak atomik).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1F: prinsip keamanan tingkat bahasa C; bukan panduan sertifikasi penuh IEC 61508/ISO 26262.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1; menjadi acuan langsung bagi Bab 5 (reentrancy &amp; critical section).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata kunci volatile secara otomatis menjadikan operasi baca-modifikasi-tulis (x++) bersifat atomik. (MISRA, 2023).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Vektor Interupsi, Kontroler NVIC, dan Hierarki Prioritas</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah struktur tabel vektor interupsi, mekanisme pengelompokan prioritas pada NVIC Arm Cortex-M, serta perbedaan preemption priority dan subpriority.</p>
  <details>
  <summary><h3>A. Tabel vektor interupsi (IVT) dan pemetaan alamat handler</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana prosesor menemukan alamat awal ISR secara cepat tanpa percabangan perangkat lunak. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2A, pembaca dapat menghitung lokasi entri vektor interupsi di memori flash/RAM dan memahami peran VTOR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan tabel vektor: nilai awal Stack Pointer (MSP), vektor Reset, pengecualian inti (NMI, HardFault, SysTick), lalu IRQ periferal.</li>
    <li>Pengindeksan langsung (vectored interrupt) dengan offset 4 byte per alamat pada arsitektur 32-bit.</li>
    <li>Relokasi tabel vektor menggunakan register VTOR (Vector Table Offset Register) untuk bootloader dan pembaruan firmware.</li>
    <li>Perbandingan waktu pencarian vektor perangkat keras (O(1)) dengan interupsi tak bervektor (shared pin polling).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IVT (Interrupt Vector Table): larik alamat pointer fungsi handler. VTOR: register alamat dasar tabel vektor. NMI: Non-Maskable Interrupt yang tak dapat dimatikan oleh perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nomor indeks pengecualian k (0 untuk MSP, 1 untuk Reset, 16+n untuk IRQ eksternal n). 2. Alamat entri vektor = VTOR_base + 4 × k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Cortex-M, jika VTOR = 0x08000000 dan EXTI0 adalah IRQ ke-6 (indeks k = 22), alamat vektornya = 0x08000000 + 4×22 = 0x08000058. Latihan: hitung alamat entri untuk IRQ ke-10 (k = 26)! Jawab: 0x08000000 + 104 = 0x08000068.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2A: arsitektur vektor 32-bit Arm Cortex-M3/M4; detail linker script vendor berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1B; mendasari penentuan prioritas pada 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Merelokasi tabel vektor ke alamat yang tidak selaras (alignment) dengan kelipatan daya dua sesuai syarat perangkat keras. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur NVIC: prioritas numerik, masking, dan jumlah level</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengkodean level prioritas pada Nested Vectored Interrupt Controller (NVIC) di mana angka lebih kecil berarti prioritas lebih tinggi. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2B, pembaca dapat mengonfigurasi dan mengurutkan hingga 240 interupsi eksternal beserta aturan nilai prioritas 0–255.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi prioritas terbalik pada Cortex-M: level 0 adalah prioritas terprogram tertinggi dan angka lebih besar lebih rendah.</li>
    <li>Rentang implementasi vendor: 3 hingga 8 bit prioritas (8 hingga 256 level) yang disimpan pada bit paling signifikan (MSB) register 8-bit.</li>
    <li>Pengecualian tetap: Reset (-3), NMI (-2), dan HardFault (-1) selalu mengalahkan seluruh IRQ terprogram.</li>
    <li>Kemampuan reprioritisasi dinamis dan jumlah saluran IRQ eksternal (1–240).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Priority bit (n): jumlah bit prioritas terimplementasi (mis. 4 bit = 16 level). Interrupt Masking: penonaktifan IRQ berdasarkan ambang prioritas (BASEPRI) atau global (PRIMASK).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah level unik = 2^n. 2. Urutkan IRQ berdasarkan tenggat terketat (RMS/DMS) dari angka prioritas terkecil ke terbesar. 3. Pastikan bit MSB ditulis sesuai implementasi perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mikrokontroler dengan 4 bit prioritas memiliki 2^4 = 16 level (0–15). Level 0 menginterupsi level 1, sedangkan level 15 adalah terendah. Latihan: bila perangkat memiliki 3 bit prioritas, berapa level prioritas unik yang tersedia? Jawab: 2^3 = 8 level (0–7).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2B: konvensi NVIC Cortex-M; arsitektur RISC-V PLIC/CLINT hanya disinggung sekilas sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A; langsung dipakai untuk pembagian grup/subprioritas di 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka prioritas 15 lebih tinggi daripada angka prioritas 1 sehingga tugas kritis justru paling sering tertunda. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Priority grouping: membedakan preemption priority dan subpriority</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemecahan bit prioritas menjadi prioritas penyelaan (group/preemption) dan prioritas pemecah seri (subpriority). (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat memilih skema grouping bit prioritas agar hanya interupsi mendesak yang menyela ISR yang sedang berjalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Preemption priority (group priority): menentukan apakah sebuah IRQ baru boleh menyela (nest) ISR yang sedang berjalan.</li>
    <li>Subpriority: hanya menentukan urutan pelayanan ketika dua IRQ ber-preemption priority sama berstatus pending bersamaan.</li>
    <li>Aturan nesting: tidak ada penyelaan jika preemption priority sama, meskipun nilai subpriority lebih kecil.</li>
    <li>Dampak kedalaman nesting maksimum terhadap ukuran stack utama (MSP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Preemption priority: tingkat penyelaan aktif. Subpriority: tie-breaker antrean pending. Nesting: eksekusi ISR di dalam ISR lain yang memiliki preemption priority lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan total bit implementasi n = g + s (g bit preemption, s bit subpriority). 2. Jumlah tingkat nesting maksimum &lt;= 2^g. 3. Gunakan s &gt; 0 jika ingin mencegah tumpukan nesting berlebihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 4 bit dibagi g = 2 dan s = 2, terdapat 4 level preemption (0–3) dan 4 subpriority per level. IRQ (1,0) tidak dapat menyela (1,2) yang sedang berjalan. Latihan: dapatkah IRQ (0,3) menyela ISR (1,0)? Jawab: Ya, karena preemption priority 0 &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2C: aturan grouping perangkat keras NVIC; tidak membahas kebijakan priority ceiling OS (Buku 64).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas 2B; menjadi input langsung pada Bab 3 (nesting &amp; tail-chaining).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka semua bit sebagai preemption priority tanpa menghitung kebutuhan stack terburuk saat seluruh level bersarang bersamaan. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Deteksi level vs tepi (edge) dan manajemen flag pending</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan pemicuan sinyal berbasis level dan berbasis pulsa/tepi serta risiko kehilangan atau pengulangan kejadian. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2D, pembaca dapat memilih mode pemicuan sinyal yang tepat untuk tombol mekanis, sensor cepat, dan saluran bus bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edge-triggered (tepi naik/turun/keduanya): menangkap transisi sinyal sesaat, cocok untuk pulsa encoder dan penghitung putaran.</li>
    <li>Level-triggered (aktif tinggi/rendah): tetap memicu selama level aktif bertahan, cocok untuk saluran IRQ bersama (wired-OR).</li>
    <li>Pembersihan flag pending di awal vs di akhir ISR untuk mencegah hilangnya pulsa berikutnya.</li>
    <li>Fenomena bounce mekanis pada sakelar dan perlunya debounce perangkat keras (RC) atau perangkat lunak (timer).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Edge-triggered: pemicu transisi tegangan. Level-triggered: pemicu keadaan tegangan. Pending latch: flip-flop penyimpan permintaan IRQ yang belum dilayani.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan edge-triggered untuk pulsa pendek yang selesai sebelum ISR masuk. 2. Bersihkan flag pending tepat sebelum membaca ulang status atau di awal ISR bila ingin menangkap tepi baru selama ISR berjalan. 3. Hindari pemicu edge langsung dari tombol tanpa debounce.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sakelar mekanis memantul 8 kali dalam 5 ms menghasilkan 8 IRQ jika memakai edge-triggered tanpa filter. Latihan: mengapa membersihkan flag di akhir ISR pada sinyal edge berisiko? Jawab: tepi baru yang datang selama ISR berjalan ikut terhapus sehingga pulsa hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2D: prinsip deteksi sinyal digital; rangkaian analog Schmitt trigger hanya dibahas ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 2A–2C; berlanjut ke masking selektif pada 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan pembersihan flag pending di baris paling bawah ISR edge-triggered pada sistem pencacah pulsa cepat. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>E. Masking selektif: PRIMASK, FAULTMASK, dan BASEPRI</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mematikan seluruh interupsi secara membabi buta dengan menaikkan ambang prioritas secara selektif melalui BASEPRI. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2E, pembaca dapat melindungi critical section pendek tanpa mengganggu ISR kontrol motor berprioritas tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PRIMASK: memblokir seluruh interupsi terprogram (kecuali NMI dan HardFault).</li>
    <li>FAULTMASK: memblokir bahkan HardFault (hanya untuk penangan kesalahan tingkat sistem, jarang dipakai di aplikasi).</li>
    <li>BASEPRI: memblokir hanya interupsi dengan nomor prioritas &gt;= nilai ambang, sehingga IRQ kritis bernomor lebih kecil tetap aktif.</li>
    <li>Kewajiban menyimpan dan memulihkan keadaan register mask lama agar mendukung critical section bersarang (nested lock).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PRIMASK: bit tunggal penutup IRQ global. BASEPRI: filter ambang prioritas numerik. Zero-latency interrupt: IRQ bernomor di bawah ambang BASEPRI yang tak pernah terblokir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan prioritas ambang P_mask (mis. 4). 2. Setel BASEPRI = P_mask saat memasuki bagian kritis tugas berprioritas &gt;= 4. 3. Pulihkan nilai BASEPRI semula saat keluar; IRQ berprioritas 0–3 tetap bebas berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ISR PWM inverter di prioritas 0 tetap berjalan deterministik saat tugas komunikasi di prioritas 6 mengunci buffer menggunakan BASEPRI = 4. Latihan: jika BASEPRI = 3, apakah IRQ prioritas 2 ikut diblokir? Jawab: Tidak, karena 2 &lt; 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2E: instruksi khusus Armv7-M (Cortex-M3/M4/M7); Cortex-M0/M0+ tidak memiliki register BASEPRI.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; menjadi alat teknis utama bagi Bab 5 (critical section) dan Bab 4 (latency).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai PRIMASK global untuk melindungi log komunikasi lambat sehingga memutus sinyal pengaman arus lebih berprioritas tinggi. (Yiu, 2016).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Interrupt Latency, Tail-Chaining, dan Jitter</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mengkuantifikasi setiap komponen penundaan dari pulsa eksternal sampai baris pertama kode ISR, mekanisme akselerasi perangkat keras Arm Cortex-M, serta analisis jitter.</p>
  <details>
  <summary><h3>A. Dekomposisi interrupt latency dari pin fisik hingga baris pertama ISR</h3></summary>
  <p><strong>Catatan:</strong> Memecah total latensi interupsi ke dalam komponen perangkat keras, bus memori, dan perangkat lunak. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3A, pembaca dapat menghitung anggaran latensi maksimum berdasarkan frekuensi clock CPU dan wait state memori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelarasan sinyal dan deteksi tepi pada periferal/NVIC (1–3 siklus clock).</li>
    <li>Penyelamatan konteks otomatis (stacking 8 register: R0–R3, R12, LR, PC, xPSR) dan pengambilan vektor paralel (12 siklus tipikal pada Cortex-M3/M4 tanpa wait state).</li>
    <li>Penundaan akibat instruksi multi-siklus yang tak dapat langsung diputus atau wait state memori Flash.</li>
    <li>Latency perangkat lunak tambahan (software wrapper/prolog C) pada arsitektur non-Cortex-M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interrupt latency (L_int): selang sejak sinyal IRQ aktif di periferal hingga instruksi pertama ISR mulai dieksekusi. Clock cycle (T_clk = 1 / f_clk): periode 1 detak CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T_clk = 1 / f_clk. 2. Jumlahkan siklus stacking/vector fetch (N_hw), wait state memori (N_ws), dan penundaan blocking perangkat lunak (N_sw). 3. L_int = (N_hw + N_ws + N_sw) × T_clk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CPU 100 MHz (T_clk = 10 ns) tanpa blocking dan 0 wait state, latency perangkat keras 12 siklus = 12 × 10 ns = 120 ns. Latihan: hitung latency 12 siklus pada CPU 48 MHz! Jawab: 12 / 48 MHz = 250 ns = 0,25 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3A: estimasi tingkat arsitektur Cortex-M3/M4; dampak cache/TCM pada prosesor aplikasi dibahas ringkas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 2; menjadi dasar perhitungan tail-chaining di 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung latency hanya dari angka 12 siklus datasheet tanpa memasukkan wait state Flash dan waktu penonaktifan IRQ. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>B. Tail-chaining dan late-arriving interrupt pada Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan optimasi perangkat keras NVIC untuk memangkas overhead bolak-balik stacking dan unstacking ketika interupsi datang beruntun. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3B, pembaca dapat menghitung penghematan siklus clock dari tail-chaining dan memprediksi urutan layanan pada kasus late-arriving.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tail-chaining: bila IRQ baru sudah pending saat ISR pertama selesai, NVIC melompat langsung ke handler kedua tanpa unstacking dan stacking ulang.</li>
    <li>Penghematan siklus: pada Cortex-M3/M4, tail-chaining hanya memakan 6 siklus (dibandingkan 12 unstack + 12 stack = 24 siklus).</li>
    <li>Late-arriving: bila IRQ berprioritas lebih tinggi tiba selama fase stacking IRQ berprioritas lebih rendah, CPU langsung melayani vektor berprioritas lebih tinggi dengan konteks yang sedang disimpan.</li>
    <li>Efek efisiensi daya karena menghindari akses memori stack yang tidak perlu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tail-chaining: peralihan langsung antar-ISR tanpa memulihkan lalu menyimpan ulang register. Late-arriving: pengalihan vektor sebelum fase stacking awal tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan dua ISR beruntun tanpa tail-chaining: N_std = N_unstack + N_stack (mis. 12 + 12 = 24 siklus). 2. Dengan tail-chaining: N_tc = 6 siklus. 3. Penghematan siklus = N_std − N_tc = 18 siklus per transisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 72 MHz (13,89 ns/siklus), tail-chaining menghemat 18 siklus = 250 ns per pasangan ISR beruntun. Latihan: jika terjadi 10.000 transisi beruntun per detik pada 72 MHz, berapa total waktu CPU yang dihemat? Jawab: 10.000 × 250 ns = 2,5 ms/detik (0,25% beban CPU).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3B: berlaku pada inti Arm Cortex-M dengan NVIC; prosesor 8-bit klasik tidak memiliki tail-chaining.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3A; mengurangi komponen overhead peralihan pada model RTA di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap interupsi baru selalu membayar biaya penuh stacking + unstacking pada analisis back-to-back IRQ. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>C. Lazy stacking pada unit floating-point (FPU) Cortex-M4F</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertukaran waktu respons saat register FPU (S0–S15, FPSCR) diaktifkan pada sistem tertanam. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat menaksir tambahan latency ketika ISR menggunakan operasi floating-point dibanding ISR bilangan bulat murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penumpukan penuh register FPU menambah 17 register (S0–S15 + FPSCR) sehingga latency stacking meningkat tajam.</li>
    <li>Mekanisme lazy stacking (bawaan aktif pada Cortex-M4F): ruang stack dicadangkan di atas kertas tanpa menulis isi register kecuali ISR benar-benar mengeksekusi instruksi FPU.</li>
    <li>Keuntungan: ISR integer murni tetap cepat (~12 siklus) meski aplikasi latar belakang memakai float.</li>
    <li>Peringatan: ISR kritis yang memakai float tetap membayar penulisan register FPU saat instruksi float pertama dijalankan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lazy stacking: penundaan penyimpanan register FPU hingga instruksi FPU benar-benar muncul dalam ISR. Integer-only ISR: handler tanpa operasi titik-mengambang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah ISR memanggil operasi float/double. 2. Jika tidak, lazy stacking menjaga overhead tetap minimal (~12 siklus). 3. Jika ya, tambahkan biaya penyimpanan 17 register (~17–18 siklus tambahan) ke WCET ISR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CPU 168 MHz (5,95 ns/siklus), tambahan 17 siklus stacking FPU = 101 ns, tetapi overhead aritmetika float lunak jauh lebih besar bila FPU dimatikan. Latihan: mengapa disarankan menghindari operasi float di dalam ISR kontrol cepat jika fixed-point cukup? Jawab: menekan latency entri dan mencegah konsumsi ruang stack ekstra 68 byte per level nesting.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3C: khusus inti ber-FPU seperti Arm Cortex-M4F/M7; tidak mencakup unit vektor SIMD.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 3A–3B; berhubungan dengan anggaran stack pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan lazy stacking tanpa alasan sehingga seluruh ISR ringan menanggung tambahan penundaan penulisan register FPU. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>D. Definisi jitter: variansi waktu mulai dan pengaruhnya pada kendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa jitter (fluktuasi t_start) sering lebih merusak kestabilan kendali daripada latency konstan yang dapat dikompensasi. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3D, pembaca dapat menghitung peak-to-peak jitter dari data pengukuran waktu respons dan menilai pengaruhnya pada pencuplikan sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latency rata-rata konstan (phase lag) dapat diprediksi, sedangkan jitter adalah ketidakpastian waktu antar-sampel (Δt).</li>
    <li>Jenis jitter: release jitter (J_r), interrupt latency jitter, dan output actuation jitter.</li>
    <li>Dampak jitter pada pencuplikan ADC sinyal berfrekuensi tinggi (kesalahan amplitudo e ≈ 2π f_syg A Δt).</li>
    <li>Strategi penekanan jitter: pemicuan perangkat keras langsung (timer TRGO -&gt; ADC) dan pemisahan prioritas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jitter (J): R_max − R_min (peak-to-peak) atau deviasi standar σ_R. Release jitter (J_i): selang maksimum antara kedatangan kejadian dan kesiapan tugas dieksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur serangkaian waktu respons R_1, R_2, ..., R_N (mis. lewat pin GPIO dan osiloskop). 2. Hitung L_min = min(R), L_max = max(R). 3. Jitter puncak-ke-puncak: J_pp = L_max − L_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah ISR pengambil ADC memiliki L_min = 0,8 µs dan L_max = 4,3 µs sehingga J_pp = 3,5 µs. Jika sinyal input 10 kHz amplitudo 1 V, kesalahan akibat jitter ≈ 2π × 10⁴ × 1 × 3,5×10⁻⁶ ≈ 0,22 V (sangat besar). Latihan: hitung J_pp bila L_min = 1,2 µs dan L_max = 1,5 µs! Jawab: 0,3 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3D: analisis jitter domain waktu; estimasi SNR spektral lanjut berada di domain pengolahan sinyal digital.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3A; langsung menjadi masukan untuk analisis sumber keterlambatan di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat rata-rata waktu respons dan mengabaikan pencilan maksimum (tail latency) saat memverifikasi sistem real-time. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>E. Anggaran waktu siklus interupsi dan margin keamanan</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menyusun tabel anggaran waktu terpadu dari deteksi sinyal sampai aksi keluaran pin fisik. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3E, pembaca dapat membuat anggaran waktu (timing budget) lengkap dan menetapkan margin keamanan sebelum implementasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen anggaran: deteksi sinyal + stacking NVIC + pemblokiran critical section + eksekusi badan ISR + unstacking/propagasi driver.</li>
    <li>Menambahkan margin keselamatan (umumnya 15%–25%) untuk menghadapi variasi suhu, wait state, dan perubahan kode masa depan.</li>
    <li>Cara menelusuri bagian paling dominan ketika total anggaran melebihi target periode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Timing budget: tabel alokasi waktu maksimum untuk setiap tahap jalur sinyal. Margin: (D − R_total) / D × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh tahap berurutan dari input ke output. 2. Isi estimasi terburuk (bukan rata-rata). 3. Jumlahkan R_total dan verifikasi R_total &lt;= D_target × (1 − margin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target periode PWM 50 µs, margin 20% → batas atas 40 µs. Jika NVIC = 0,5 µs, blocking = 3 µs, badan ISR = 22 µs, propagasi driver = 2,5 µs, maka R_total = 28 µs (lulus dengan sisa margin 44%). Latihan: jika badan ISR membengkak ke 36 µs, apakah lulus target 40 µs? Jawab: Tidak, total 42 µs &gt; 40 µs.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3E: penganggaran satu jalur interupsi; interaksi banyak ISR dihitung secara formal pada Bab 9–12.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3; mengantar pembaca ke Bab 4 tentang sumber keterlambatan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu eksekusi rata-rata tanpa margin sehingga sistem lulus di meja uji namun gagal ketika beban penuh di lapangan. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Sumber Keterlambatan Tersembunyi dan Mitigasinya</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mengidentifikasi penyebab keterlambatan terburuk yang sering luput dari pengujian ringan: interrupt storm, DMA contention, cache miss, dan penonaktifan interupsi berlebih.</p>
  <details>
  <summary><h3>A. Interrupt storm: penyebab, gejala, dan pembatasan laju</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kondisi di mana banjir interupsi menghabiskan 100% waktu CPU sehingga superloop mati total (livelock). (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4A, pembaca dapat mendeteksi gejala interrupt storm dan merancang perlindungan rate-limiting atau interrupt coalescing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu umum: flag pending tidak dibersihkan, sensor bising/floating pin, kabel UART/CAN putus beresonansi, atau baud rate tak seimbang.</li>
    <li>Gejala utama: CPU macet di ISR (livelock), komunikasi berhenti merespons, watchdog timeout.</li>
    <li>Teknik mitigasi: interrupt coalescing/batching, timer blanking (masking sementara), dan perpindahan ke DMA.</li>
    <li>Penggunaan watchdog independen untuk memulihkan sistem yang terkunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interrupt storm: kondisi laju kedatangan IRQ f_irq melampaui kapasitas pelayanan CPU (f_irq × C_isr &gt;= 1). Livelock: CPU terus sibuk mengeksekusi ISR tanpa kemajuan pekerjaan latar belakang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban interupsi: U_irq = f_irq × (C_isr + C_overhead). 2. Batasi laju maksimum di perangkat keras/filter atau nonaktifkan IRQ sementara setelah N kejadian dalam jendela T_win lalu alihkan ke polling terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: noise 500 kHz pada pin EXTI dengan C_isr = 2,5 µs menghasilkan permintaan beban 500.000 × 2,5 µs = 125% CPU → livelock pasti terjadi. Latihan: berapa laju maksimum aman jika batas beban IRQ ditetapkan 20%? Jawab: 0,20 / 2,5×10⁻⁶ = 80.000 IRQ/detik (80 kHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4A: mitigasi tingkat firmware/periferal; bukan perancangan filter PCB EMI lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3D; melengkapi analisis DMA pada 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan frekuensi clock CPU untuk mengatasi pin berisik alih-alih memasang filter atau membatasi laju IRQ. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>B. Perebutan bus memori (bus contention) akibat DMA</h3></summary>
  <p><strong>Catatan:</strong> Membahas bagaimana transfer Direct Memory Access (DMA) bervolume besar dapat menahan akses CPU ke RAM dan menaikkan jitter ISR. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4B, pembaca dapat mengestimasi perlambatan siklus akibat DMA dan mengatur prioritas bus atau burst size.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbagi jalur bus (AHB matrix) antara inti CPU dan kontroler DMA saat mengakses SRAM/periferal yang sama.</li>
    <li>Dampak transfer burst DMA (mis. kamera/LCD/ADC kontinu) terhadap latensi stacking dan eksekusi ISR.</li>
    <li>Mitigasi: menempatkan kode/data kritis di memori terdedikasi (TCM/SRAM terpisah), mengatur ukuran burst DMA lebih kecil, atau menetapkan prioritas bus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DMA (Direct Memory Access): pemindahan data antar-periferal dan memori tanpa intervensi CPU per byte. Bus contention: penundaan akses akibat dua master bus meminta bank memori yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi master bus aktif (CPU, DMA1, DMA2). 2. Periksa peta bank memori apakah bertumpuk. 3. Jika DMA memonopoli slot 50% pada bank bersama, estimasikan tambahan WCET akses data/stack secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ISR memindahkan 100 kata ke SRAM yang sedang dibanjiri DMA berprioritas lebih tinggi sehingga setiap kata tertunda 1 siklus tambahan (100 siklus ekstra = 1 µs pada 100 MHz). Latihan: sebutkan manfaat menaruh stack ISR di Tightly Coupled Memory (TCM) saat DMA aktif! Jawab: jalur terpisah bebas perebutan bus sehingga jitter turun drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4B: interaksi bus tingkat arsitektur; tidak mencakup pemrograman register stream DMA vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4A; menyiapkan analisis wait state dan cache di 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan DMA transfer raksasa dengan asumsi DMA selalu 100% gratis tanpa pernah memengaruhi waktu eksekusi CPU. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Wait state Flash, pipeline, dan ketidakpastian cache</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa kode yang sama menghasilkan WCET sangat berbeda antara cache hit (panas) dan cache miss (dingin). (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat menghitung efek wait state memori dan menentukan kapan fungsi ISR perlu dipindah ke RAM/ITCM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wait state memori Flash ketika clock CPU melebihi kecepatan baca Flash (mis. 168 MHz memerlukan 5 wait state).</li>
    <li>Perbedaan antara waktu rata-rata (dibantu prefetch/cache) dan waktu terburuk (cache miss / branch misprediction).</li>
    <li>Menempatkan ISR sangat kritis di RAM/ITCM untuk menghilangkan variansi wait state Flash.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wait state (WS): jumlah siklus tunggu tambahan pada tiap pembacaan memori lambat. Cache miss: kegagalan menemukan instruksi/data di cache cepat sehingga wajib mengambil ke memori utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek spesifikasi Flash vendor untuk WS pada f_clk terpilih. 2. Bandingkan eksekusi berulang (hit) vs eksekusi terdingin (flush cache). 3. Gunakan nilai terdingin sebagai batas atas WCET.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca 200 instruksi sekuensial dengan 0 WS (200 siklus) dibanding penalti 5 WS tanpa prefetch (bisa melonjak jauh saat terjadi percabangan). Latihan: mengapa menonaktifkan cache saat mengukur WCET memberi angka yang lebih konservatif? Jawab: karena mencerminkan skenario terburuk saat seluruh instruksi mengalami miss.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4C: efek dasar memori mikrokontroler; bukan arsitektur cache koheren multi-core SMP.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4B; berlanjut ke biaya blocking critical section di 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur waktu eksekusi ISR hanya dalam loop tight berulang lalu mengira hasil cache hit adalah WCET sesungguhnya. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>D. Penonaktifan interupsi global berdurasi panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penundaan langsung (B_i) yang timbul ketika kode latar belakang mematikan IRQ terlalu lama. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4D, pembaca dapat mengukur durasi maksimum penonaktifan interupsi dan memverifikasi dampaknya terhadap anggaran latency.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap disable-IRQ region (PRIMASK=1) menambah suku blocking B_i secara langsung pada interupsi yang terblokir.</li>
    <li>Bahaya tersembunyi di dalam pustaka pihak ketiga (driver Flash erase/write atau printf blocking) yang mematikan IRQ diam-diam.</li>
    <li>Strategi mitigasi: memperpendek bagian kritis menjadi beberapa instruksi salin pointer/indeks atau beralih ke BASEPRI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blocking time (B_i): durasi terpanjang suatu tugas atau IRQ harus menunggu akibat penguncian sumber daya atau penonaktifan interupsi oleh tugas lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap pasangan disable/enable IRQ beserta durasi terburuknya (d_k). 2. B_global = max_k(d_k). 3. Verifikasi B_global + L_hw + C_isr &lt;= D_isr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi penghapus sektor Flash menahan PRIMASK selama 15 ms sementara ISR pemantau arus wajib merespons dalam 100 µs → sistem pasti melanggar deadline. Latihan: bila B_global harus &lt;= 5 µs, bolehkah loop salin 1.000 byte (40 µs) berjalan dengan IRQ mati? Jawab: Tidak, gunakan double buffer dan salin saat IRQ aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4D: analisis blocking bare-metal; perbandingan dengan mutex/priority ceiling RTOS berada di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju Bab 5 (critical section) dan Bab 9 (suku B_i dalam RTA).</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan interupsi di awal fungsi driver besar dan baru menyalakannya kembali di baris akhir sebelum return. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Teknik pengukuran empiris waktu respons di meja uji</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur praktis mengukur latency, durasi ISR, dan jitter menggunakan osiloskop/logic analyzer serta penghitung siklus DWT. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4E, pembaca dapat menjalankan eksperimen stres beban penuh untuk memperoleh angka WCET dan jitter terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toggle pin GPIO di awal dan akhir ISR untuk diamati pada logic analyzer/osiloskop (overhead hanya beberapa siklus).</li>
    <li>Pemanfaatan register DWT-&gt;CYCCNT (Data Watchpoint and Trace) pada Arm Cortex-M3/M4 untuk pengukuran resolusi 1 siklus clock.</li>
    <li>Pengujian stres realistis: jalankan seluruh periferal, komunikasi, dan DMA bersamaan agar tail latency terungkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DWT-&gt;CYCCNT: register pencacah siklus CPU 32-bit. GPIO toggling: metode penandaan titik masuk/keluar perangkat lunak lewat sinyal pin fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyalakan pencacah siklus DWT-&gt;CYCCNT atau setel pin GPIO tinggi di baris pertama ISR dan rendah di baris akhir. 2. Rekam &gt;= 10.000 sampel saat sistem berada pada beban puncak. 3. Laporkan min, rata-rata, dan max (bukan hanya rata-rata).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada CPU 120 MHz, selisih CYCCNT sebesar 360 siklus berarti durasi ISR = 360 / 120×10⁶ = 3,0 µs. Latihan: mengapa pengujian ISR sendirian tanpa DMA/UART tidak boleh dipakai sebagai WCET akhir? Jawab: karena tidak memuat bus contention, preemption, maupun cache miss.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4E: panduan metodologi pengukuran; tata cara operasional kabel probe/osiloskop dibahas di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; menyediakan data empiris C_i dan B_i bagi Bab 7–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam hanya beberapa pulsa saat sistem diam lalu mempercayai angka itu sebagai batas atas permanen. (Yiu, 2016).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Reentrancy, Atomicity, dan Critical Section</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mengkaji bahaya race condition antara ISR dan main loop, perbedaan operasi atomik dan non-atomik, serta teknik perlindungan memori bersama yang aman.</p>
  <details>
  <summary><h3>A. Race condition dan pembacaan terbelah (torn read/write)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana interupsi di tengah akses variabel multi-byte menghasilkan nilai palsu yang mustahil secara logika. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5A, pembaca dapat mengenali akses memori yang rentan torn read/write dan memprediksi kondisi terjadinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep read-modify-write (RMW) tiga tahap: LOAD ke register, MODIFY di ALU, STORE ke memori.</li>
    <li>Torn read pada variabel 64-bit di prosesor 32-bit (kata atas berasal dari sampel baru, kata bawah dari sampel lama).</li>
    <li>Efek jarang terjadi (Heisenbug) yang hilang saat debugger dipasang atau saat optimasi diubah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Race condition: cacat logika ketika hasil program bergantung pada urutan waktu tak terduga antara main loop dan ISR. Torn read: pembacaan sepotong data yang berubah di tengah transaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi setiap variabel bersama antara ISR dan main loop. 2. Periksa apakah lebar variabel &gt; lebar bus atomik CPU atau menggunakan operasi RMW (++, --, |=). 3. Jika ya, tandai sebagai kandidat race condition.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variabel 32-bit counter bernilai 0x0000FFFF. Main loop membaca kata bawah (0xFFFF) pada CPU 16-bit, lalu ISR menaikkan nilai menjadi 0x00010000, lalu main loop membaca kata atas (0x0001) → terbaca 0x0001FFFF (salah besar!). Latihan: mengapa counter++ tidak aman meski counter bertipe 32-bit pada CPU 32-bit? Jawab: karena terdiri dari instruksi LOAD-ADD-STORE terpisah sehingga dapat disela ISR.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5A: sinkronisasi bare-metal CPU tunggal; koherensi memori multi-core tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1F dan 4D; menjadi dasar solusi atomicity pada 5B–5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bug yang tidak muncul dalam 10 menit pengujian berarti bebas dari race condition. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>B. Sifat reentrant vs non-reentrant pada fungsi dan driver</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi murni yang aman dipanggil dari main loop dan ISR sekaligus dengan fungsi yang menyimpan state statis bersama. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5B, pembaca dapat mengaudit fungsi pustaka untuk menentukan apakah aman dipanggil ulang (reentrant).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat fungsi reentrant: hanya memakai variabel lokal di stack/register, tidak memodifikasi state global/statis tak terlindungi, dan tidak memanggil fungsi non-reentrant lain.</li>
    <li>Contoh fungsi klasik non-reentrant di pustaka C standar: strtok, rand, gmtime, dan alokasi dinamis malloc.</li>
    <li>Cara merefaktor fungsi non-reentrant dengan meneruskan pointer struct konteks (ctx*) dari pemanggil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reentrant: fungsi yang eksekusinya dapat dipotong lalu dipanggil ulang dengan aman sebelum panggilan pertama tuntas. Thread-safe: konsep paralel di sistem multi-thread/OS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa badan fungsi terhadap penggunaan kata kunci static lokal atau variabel global. 2. Periksa seluruh fungsi yang dipanggil di dalamnya. 3. Hapus state tersembunyi atau lindungi dengan critical section bila wajib dibagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi hitung_crc(uint8_t *buf, size_t n) yang hanya memakai akumulator lokal di stack bersifat reentrant. Latihan: mengapa printf() pada banyak toolchain tertanam bersifat non-reentrant? Jawab: karena berbagi buffer keluaran statis dan state periferal UART/heap.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5B: audit kode C/C++ bare-metal; aspek reentrancy API RTOS diperluas di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5A; menyiapkan prinsip desain critical section di 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis static int temp di dalam fungsi bantu demi menghemat stack padahal fungsi tersebut dipanggil oleh ISR dan main loop. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>C. Pola critical section yang aman dan mendukung nesting</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pola standar mengunci dan membuka akses data bersama dengan menyimpan keadaan masker sebelumnya. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat mengimplementasikan makro ENTER_CRITICAL() / EXIT_CRITICAL() yang aman untuk pemanggilan bersarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan klasik pola disable_irq()/enable_irq() yang secara tak sengaja membuka IRQ di dalam fungsi luar yang masih mengunci.</li>
    <li>Pola benar: simpan nilai PRIMASK/BASEPRI lama ke variabel lokal, tutup IRQ, akses data, lalu pulihkan nilai lama.</li>
    <li>Menjaga agar critical section hanya berisi penyalinan variabel cepat tanpa percabangan atau loop panjang.</li>
    <li>Penerapan memory barrier (__DMB()) agar kompiler/CPU tidak menukar urutan instruksi keluar dari zona kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Critical section: blok kode minimal yang mengakses sumber daya bersama secara eksklusif. Nested critical section: zona kunci di dalam zona kunci lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan key = __get_PRIMASK(). 2. Panggil __disable_irq(). 3. Salin data bersama ke variabel lokal. 4. Pulihkan dengan __set_PRIMASK(key).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi ambil_encoder() menyalin variabel 64-bit posisi ke lokal p dalam 4 instruksi (&lt;100 ns) lalu segera memulihkan PRIMASK. Latihan: apa yang terjadi jika fungsi A memanggil fungsi B di dalam zona kunci, sementara B memanggil __enable_irq() di akhir? Jawab: zona kunci A bocor terbuka lebih awal sehingga data A rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5C: sinkronisasi CPU tunggal; instruksi eksklusif LDREX/STREX atomik dikenalkan ringkas di 5D.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2E dan 5A; berlanjut ke alternatif bebas-kunci di 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil fungsi return di tengah critical section tanpa memulihkan PRIMASK sehingga seluruh sistem membeku. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Alternatif lock-free: ring buffer produser-konsumen tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara bertukar data kontinu antara satu ISR (produser) dan satu main loop (konsumen) tanpa mematikan interupsi. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5D, pembaca dapat merancang ring buffer (SPSC) berbasis indeks head dan tail yang bebas penguncian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur Single-Producer Single-Consumer (SPSC): hanya ISR yang menulis indeks head, hanya main loop yang menulis indeks tail.</li>
    <li>Ukuran buffer berupa daya dua (mis. 64, 128, 256) agar operasi modulo diganti operasi bitwise AND (&amp; (N-1)).</li>
    <li>Pembedaan kondisi kosong (head == tail) dan penuh (((head + 1) &amp; mask) == tail) dengan mengorbankan 1 slot.</li>
    <li>Kewajiban compiler barrier / __DMB() agar data ditulis ke array sebelum indeks head diperbarui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPSC: Single-Producer Single-Consumer. Head: indeks tulis (milik produser). Tail: indeks baca (milik konsumen). Bitmask: N − 1 untuk buffer berukuran N = 2^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Produser (ISR): cek penuh; tulis buf[head] = val; barrier; head = (head + 1) &amp; (N-1). 2. Konsumen (main): cek kosong; baca val = buf[tail]; barrier; tail = (tail + 1) &amp; (N-1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buffer 16 slot (mask 0x0F) menampung maksimal 15 byte data; jika head = 15, slot berikutnya (15+1) &amp; 15 = 0. Latihan: bila N = 64, berapa kapasitas data efektif dan nilai mask-nya? Jawab: 63 elemen efektif, mask = 63 (0x3F).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5D: hanya aman untuk tepat 1 produser dan 1 konsumen; multi-produser memerlukan penguncian atau LDREX/STREX.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pola 1D; mengurangi B_i pada analisis RTA di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ISR maupun main loop sama-sama memodifikasi variabel count bersama tanpa penguncian sehingga indeks selisih. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Analisis kedalaman stack ISR dan risiko stack overflow</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menghitung konsumsi memori stack terburuk saat beberapa level preemption bersarang terjadi bersamaan. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5E, pembaca dapat memperkirakan ukuran minimum Main Stack Pointer (MSP) agar nesting ISR tidak menimpa variabel global.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap level preemption menumpuk 32 byte konteks dasar (atau 100 byte pada Cortex-M4F dengan FPU penuh) ditambah frame lokal handler.</li>
    <li>Rumus batas atas: Stack_max = Stack_main + Σ (Stack_ISR_k) untuk seluruh tingkat preemption yang mungkin bersarang.</li>
    <li>Teknik deteksi empiris: mengisi area stack saat boot dengan pola sentinel (0xA5A5A5A5) lalu mengukur high-water mark.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stack frame: area memori stack berisi register tersimpan, alamat kembali, dan variabel lokal fungsi. High-water mark: pemakaian stack terdalam yang pernah tercatat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dapatkan pemakaian stack tiap ISR dari laporan kompiler (-fstack-usage) + overhead stacking NVIC (32 byte atau 100 byte FPU). 2. Jumlahkan nilai terbesar per level preemption. 3. Tambahkan margin 25%–30%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 level preemption masing-masing membutuhkan 32 B NVIC + 64 B lokal = 96 B, ditambah 256 B main loop → 544 B minimum; dengan margin 30% alokasikan 768 B (atau 1 KB). Latihan: jika FPU aktif penuh (100 B/level), berapa tambahan memori untuk 3 level dibanding integer-only? Jawab: 3 × (100 − 32) = 204 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5E: anggaran stack bare-metal (MSP); pemisahan PSP/MSP per task RTOS dibahas di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; menjadi bagian dari audit kesiapan sistem di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh array besar (uint8_t buf[512]) sebagai variabel lokal di dalam ISR sehingga stack meluap saat nesting terjadi. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Polling versus Interrupt-Driven dan Desain Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membandingkan efisiensi CPU, latensi, dan determinisme antara metode polling, interupsi murni, serta pendekatan hibrida (DMA + interupsi / polling terjadwal).</p>
  <details>
  <summary><h3>A. Mekanisme polling: kelebihan kesederhanaan dan biaya siklus sia-sia</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kondisi di mana polling justru lebih unggul daripada interupsi, seperti pada sinyal sangat sering dan deterministik. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6A, pembaca dapat menghitung beban siklus polling murni dan mengenali situasi saat polling lebih efisien dari IRQ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polling membuang siklus CPU untuk mengecek flag status saat tidak ada kejadian baru (busy-wait).</li>
    <li>Keuntungan polling: tidak ada biaya stacking/unstacking NVIC, tidak ada race condition ISR, dan alur kode mudah diverifikasi.</li>
    <li>Kondisi unggul polling: laju kejadian sangat tinggi hingga biaya context switch IRQ melampaui biaya pengecekan langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polling: pemeriksaan aktif berulang terhadap status periferal oleh CPU. Busy-wait: perulangan menunggu perubahan status tanpa mengerjakan tugas lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu baca flag status (C_poll) dan periode pengecekan (T_poll). 2. Beban polling murni = C_poll / T_poll. 3. Bandingkan dengan beban interupsi = f_event × (C_hw_ovh + C_svc).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan status SPI 10 siklus (0,1 µs) tiap 1 µs menelan 10% CPU, lebih hemat dibanding IRQ 24 siklus (0,24 µs) jika data selalu hadir tiap 1 µs (24% CPU). Latihan: kapan interupsi jelas menang? Jawab: ketika kejadian jarang (mis. 10 Hz) sehingga polling ketat hanya membuang 99,9% waktu untuk hasil kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6A: evaluasi efisiensi CPU tunggal; aspek daya tidur (sleep mode) dibahas di 6C.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 3–4; dibandingkan langsung dengan interrupt-driven di 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan polling ketat untuk tombol yang ditekan pengguna 2 kali per menit sehingga prosesor tak pernah sempat tidur. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>B. Model beban CPU interrupt-driven dan titik impas (break-even)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan laju kejadian batas (f_break) ketika beban interupsi menyamai dan melampaui beban polling periodik. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6B, pembaca dapat menghitung frekuensi titik impas untuk memutuskan arsitektur polling atau interupsi secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya satu kejadian interupsi: N_entry + N_exit + N_isr_body.</li>
    <li>Persamaan titik impas antara polling periodik dan interupsi murni.</li>
    <li>Dampak overhead tail-chaining yang menggeser titik impas sedikit lebih tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_break: frekuensi kejadian ketika U_interrupt = U_polling. U_irq = f_event × T_irq.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan beban polling tetap U_poll (mis. 0,15). 2. Hitung waktu layanan total satu IRQ T_irq (entry + body + exit). 3. Titik impas: f_break = U_poll / T_irq.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika U_poll = 0,10 dan T_irq = 2 µs, maka f_break = 0,10 / 2×10⁻⁶ = 50.000 kejadian/detik (50 kHz). Di atas 50 kHz, polling/DMA lebih efisien. Latihan: bila T_irq naik ke 5 µs, berapa f_break barunya? Jawab: 0,10 / 5×10⁻⁶ = 20 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6B: asumsi laju kejadian tetap; burst acak dibahas lewat interrupt coalescing di 6D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 6A; berlanjut ke perbandingan konsumsi daya di 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih interupsi untuk sinyal encoder kecepatan sangat tinggi tanpa menghitung apakah f_event sudah melewati f_break. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi energi: mode tidur (WFI/WFE) dan wake-up latency</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran interupsi dalam menghemat daya baterai dengan membiarkan inti CPU tidur hingga ada kejadian nyata. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat menghitung fraksi waktu tidur (duty cycle) CPU pada arsitektur event-driven dibanding polling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Instruksi WFI (Wait For Interrupt) mematikan clock inti CPU sampai IRQ aktif membangunkannya.</li>
    <li>Trade-off wake-up latency: Sleep ringan (mikrodetik) vs Stop/Standby (puluhan mikrodetik hingga milisekon).</li>
    <li>Perhitungan konsumsi daya rata-rata I_avg berdasarkan bobot waktu aktif dan waktu tidur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WFI: Wait For Interrupt. Duty cycle aktif (d): T_active / T_total. I_avg = d × I_run + (1 − d) × I_sleep.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu bangun per detik = f_event × (T_wake + T_isr). 2. d = min(1, f_event × (T_wake + T_isr)). 3. Hitung arus rata-rata I_avg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CPU aktif mengonsumsi 20 mA dan sleep 1 mA. Dengan polling (d = 100%) I_avg = 20 mA. Dengan IRQ 10 Hz berdurasi bangun+kerja 500 µs (d = 0,005), I_avg = 0,005×20 + 0,995×1 = 1,095 mA (hemat &gt;94%). Latihan: berapa I_avg jika d = 0,10? Jawab: 0,10×20 + 0,90×1 = 2,9 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6C: analisis energi inti CPU; penghematan periferal analog dan regulator daya dibahas di domain elektronika daya.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6B; menjadi pertimbangan utama pada perangkat IoT/sensor baterai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu bangun (wake-up latency) dari deep sleep ketika menjamin deadline sinyal eksternal mendadak. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur hibrida: DMA, FIFO periferal, dan NAPI-style mitigation</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keunggulan interupsi (tanggap dan hemat daya) dengan keunggulan polling/DMA (bebas overhead per-byte). (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6D, pembaca dapat merancang akuisisi blok data menggunakan FIFO/DMA dan interupsi half/full-transfer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan FIFO perangkat keras: memicu IRQ hanya setelah 8 atau 16 byte terkumpul alih-alih tiap 1 byte.</li>
    <li>Pola DMA circular double-buffer: IRQ hanya muncul di titik setengah penuh (HT) dan penuh (TC).</li>
    <li>Penurunan drastis frekuensi interupsi sebesar faktor N (ukuran blok/FIFO).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DMA half-transfer (HT): interupsi saat 50% buffer terisi. Coalescing factor (N): jumlah sampel per 1 interupsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ukuran blok N sesuai toleransi latensi maksimum L_max &gt;= N / f_sample. 2. Frekuensi IRQ baru: f_irq_new = f_sample / N. 3. Hitung beban CPU baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ADC 100 kSPS tanpa DMA memicu 100.000 IRQ/dtk (berat). Dengan DMA buffer 200 sampel (HT/TC tiap 100 sampel), IRQ turun menjadi 1.000 IRQ/dtk (hemat 100×) dengan latensi blok 1 ms. Latihan: berapa frekuensi IRQ bila N = 50 sampel pada 100 kSPS? Jawab: 2.000 IRQ/detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6D: desain tingkat arsitektur; konfigurasi register DMA spesifik STM32/ESP32 berada di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah interrupt storm dari Bab 4A secara arsitektural.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran blok DMA terlalu besar sehingga latensi blok melanggar batas waktu tanggap kendali. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan pemilihan: polling vs interrupt vs hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kriteria kuantitatif menjadi panduan keputusan cepat untuk setiap periferal pada proyek mekatronika. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6E, pembaca dapat mengisi matriks pemilihan arsitektur I/O untuk 4–5 periferal berbeda secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria evaluasi: laju kejadian puncak, batas latensi/jitter, anggaran daya baterai, dan kompleksitas verifikasi.</li>
    <li>Kapan memilih polling, interupsi tunggal, atau DMA/FIFO hibrida.</li>
    <li>Validasi ulang setelah pengukuran WCET empiris selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan I/O: tabel evaluasi terstruktur yang memetakan karakteristik periferal terhadap mekanisme layanan CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi f_max, L_max, dan anggaran daya tiap periferal. 2. Pilih polling bila f_max sangat tinggi dan daya bukan kendala; pilih IRQ bila jarang/kritis; pilih hibrida DMA bila laju tinggi dan butuh efisiensi CPU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol darurat = EXTI prioritas 0 (IRQ); UART log lambat = ring buffer + IRQ; ADC 50 kSPS = DMA HT/TC; loop LED status = polling timer tick. Latihan: periferal mana yang paling tepat memakai hibrida DMA antara tombol pintu (0,1 Hz) dan aliran audio (48 kHz)? Jawab: aliran audio 48 kHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6E: panduan arsitektur tingkat perancangan; tidak memuat kode driver lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; menjadi jembatan menuju teori penjadwalan formal di Bab 7–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu strategi seragam (semua polling atau semua interupsi) untuk seluruh periferal dalam satu mikrokontroler. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Model Tugas Real-Time dan Konsep Penjadwalan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 memperkenalkan model matematis klasik Liu &amp; Layland untuk tugas periodik, sporadik, dan aperiodik serta membandingkan sifat penjadwalan non-preemptive, preemptive, dan round-robin.</p>
  <details>
  <summary><h3>A. Klasifikasi tugas: periodik, sporadik, dan aperiodik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga pola kedatangan pekerjaan dalam sistem kendali agar analisis schedulability dapat dimodelkan secara tepat. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7A, pembaca dapat memodelkan pekerjaan perangkat lunak dan interupsi ke dalam parameter (C_i, T_i, D_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tugas periodik: dirilis teratur setiap T_i (mis. loop kendali PWM, pembacaan sensor ter-timer).</li>
    <li>Tugas sporadik: kedatangan tak menentu tetapi memiliki jarak antar-kedatangan minimum MIT (minimum inter-arrival time), sehingga dapat diuji sebagai periodik terburuk.</li>
    <li>Tugas aperiodik: kedatangan benar-benar acak tanpa batas minimum (biasanya untuk tugas soft real-time).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MIT (T_min): jarak minimum antar dua rilis tugas sporadik. Hyperperiod (H): kelipatan persekutuan terkecil (KPK/LCM) dari seluruh periode T_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pola kedatangan tiap beban. 2. Gunakan T_i = T_min bagi tugas sporadik untuk uji batas terburuk. 3. Hitung H = LCM(T_1, T_2, ..., T_n) untuk melihat siklus pengulangan jadwal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga tugas berperiode 4 ms, 6 ms, dan 12 ms memiliki hyperperiod LCM(4, 6, 12) = 12 ms. Latihan: hitung hyperperiod untuk tugas berperiode 5 ms, 10 ms, dan 25 ms! Jawab: 50 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7A: model tugas deterministik ber-CPU tunggal; teori antrean stokastik untuk beban aperiodik acak berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka teori penjadwalan Bab 7–13 setelah landasan perangkat keras Bab 1–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tugas sporadik kritis (seperti limit switch) dengan memasukkannya ke kelompok aperiodik tak teranalisis. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Asumsi klasik Liu &amp; Layland dan batasan nyatanya</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan lima asumsi ideal dari paper klasik Liu &amp; Layland (1973) agar pembaca tidak salah menerapkan rumus di dunia nyata. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7B, pembaca dapat mengidentifikasi asumsi mana yang dilanggar pada sistemnya dan memilih perluasan uji yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A1: semua tugas periodik dengan periode tetap.</li>
    <li>A2: setiap tugas harus selesai sebelum rilis berikutnya (implicit deadline D_i = T_i).</li>
    <li>A3: semua tugas independen (tidak berbagi sumber daya/kunci).</li>
    <li>A4: waktu eksekusi C_i konstan/batas atas dan A5: overhead peralihan konteks diabaikan (nol).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implicit deadline: D_i = T_i. Constrained deadline: D_i &lt;= T_i. Arbitrary deadline: D_i boleh &gt; T_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa lima asumsi A1–A5 terhadap sistem nyata Anda. 2. Jika ada sumber daya bersama (A3 dilanggar), tambahkan B_i (Bab 9). 3. Jika D_i &lt; T_i (A2 dilanggar), beralih ke DMS/RTA (Bab 8–9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah ISR berperiode 10 ms namun harus selesai dalam 2 ms (D_i = 2 ms &lt; T_i = 10 ms) melanggar asumsi A2 sehingga uji utilisasi Liu &amp; Layland tidak sah lagi. Latihan: asumsi mana yang dilanggar jika ada mutex/critical section? Jawab: Asumsi A3 (independensi tugas).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7B: penjelasan asumsi model dasar; rumus kompensasi dibahas di Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak sebelum memakai teorema RMS (Bab 8) dan EDF (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas utilisasi 69,3% pada sistem yang memiliki blocking panjang atau D_i jauh lebih kecil dari T_i. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan non-preemptive (cooperative) dan efek konvoi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sifat penjadwalan kooperatif di mana tugas yang sudah mulai berjalan tidak dapat dipotong hingga selesai. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat menghitung penundaan maksimum akibat blocking tugas terpanjang pada skema non-preemptive.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksekusi tanpa penyelaan: mengurangi kebutuhan critical section karena tugas tak saling memotong.</li>
    <li>Efek konvoi (blocking): tugas cepat berperiode pendek terpaksa menunggu tugas terlama yang sedang berjalan.</li>
    <li>Syarat dasar: tidak ada satupun tugas yang memiliki C_max melebihi tenggat terkecil tugas lain dikurangi C tugas cepat tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-preemptive: penjadwalan kooperatif tanpa penyelaan di tengah tugas. B_np = max(C_j) untuk tugas berprioritas lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi C_max dari seluruh tugas latar belakang. 2. Untuk tugas paling mendesak τ_1, waktu respons terburuk non-preemptive &gt;= B_np + C_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tugas log memiliki C_log = 8 ms sementara tugas kendali membutuhkan D_1 = 2 ms dan C_1 = 0,5 ms, maka skema non-preemptive gagal total (8 + 0,5 = 8,5 ms &gt; 2 ms). Latihan: berapa batas atas C_log agar tugas kendali tersebut tidak pernah lewat tenggat? Jawab: 2 − 0,5 = 1,5 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7C: analisis dasar kooperatif; varian non-preemptive fixed priority lanjutan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7B; menjadi pembanding langsung bagi preemptive di 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penjadwal kooperatif lalu menambahkan satu tugas panjang baru tanpa memeriksa ulang batas C_max. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan preemptive berbasis prioritas tetap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan preemption dalam memutus tugas lambat demi menjamin tenggat tugas cepat serta biaya overhead-nya. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7D, pembaca dapat menggambar diagram Gantt sederhana untuk membandingkan waktu respons tugas prioritas tinggi pada mode preemptive vs non-preemptive.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tugas berprioritas lebih tinggi langsung menyela tugas berprioritas lebih rendah begitu berstatus siap (ready).</li>
    <li>Keuntungan: tugas lambat tak lagi menghambat tugas cepat (tanpa efek konvoi).</li>
    <li>Biaya: overhead context switch tambahan dan kebutuhan perlindungan data bersama (Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Preemptive: eksekusi tugas dapat dihentikan sementara dan dilanjutkan kembali nanti. Critical instant: saat seluruh tugas berprioritas &gt;= τ_i dirilis serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan tugas dari prioritas tertinggi ke terendah. 2. Saat rilis simultan (critical instant), tugas tertinggi berjalan lebih dulu sampai selesai; tugas di bawahnya menerima sisa waktu CPU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ_1 (C=1, T=4, prioritas tinggi) dan τ_2 (C=2, T=6, prioritas rendah) dirilis di t=0. τ_1 selesai di t=1 (bukan t=3 seperti non-preemptive), sedangkan τ_2 selesai di t=3. Latihan: pada t=4, τ_1 dirilis lagi; apakah memengaruhi τ_2 yang sudah selesai di t=3? Jawab: Tidak pada siklus pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7D: konsep diagram Gantt CPU tunggal; perhitungan formal RTA disajikan di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7C; menyiapkan pemahaman bagi round-robin (7E) dan RMS (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya penyimpanan dan pemulihan konteks pada sistem dengan preemption frekuensi sangat tinggi. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>E. Round-robin dan ketidaksesuaiannya untuk hard real-time</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mekanisme time-slicing (round-robin) dan membuktikan mengapa ia adil namun gagal menjamin tenggat kritis. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7E, pembaca dapat menghitung waktu respons terburuk pada round-robin berkuanta q untuk N tugas dan menjelaskan keterbatasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip keadilan: setiap tugas siap menerima jatah waktu tetap (quantum q) secara bergiliran.</li>
    <li>Ketergantungan waktu respons pada jumlah total tugas N (bukan pada tenggat kritis masing-masing).</li>
    <li>Overhead tambahan akibat pergantian konteks paksa di setiap akhir quantum q.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quantum (q): jatah waktu CPU per giliran. Turnaround terburuk untuk tugas berdurasi C dalam antrean N tugas ≈ (N − 1) × ceil(C/q) × q + C (perkiraan kasar saat q membagi C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah putaran k = ceil(C_i / q). 2. Pada kondisi terburuk dengan N tugas lain yang aktif penuh, penantian antar-putaran mencapai (N − 1) × q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 5 tugas siap dan quantum q = 1 ms, satu tugas berdurasi 1 ms di belakang antrean harus menunggu 4 ms sebelum mulai dan selesai di t = 5 ms — meski tenggatnya hanya 2 ms. Latihan: apa yang terjadi jika quantum diperbesar menjadi 10 ms? Jawab: overhead turun, tetapi responsivitas tugas pendek makin buruk.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7E: evaluasi round-robin murni; kombinasi round-robin per level prioritas di RTOS dibahas di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; menguatkan alasan pemilihan prioritas tetap (Bab 8) atau EDF (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan round-robin murni untuk aplikasi kendali mesin hanya karena terasa adil untuk semua tugas. (Liu &amp; Layland, 1973).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Rate-Monotonic Scheduling (RMS) dan Deadline-Monotonic (DMS)</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menyajikan aturan penetapan prioritas statis optimal versi Liu &amp; Layland (RMS) beserta perluasannya ke tenggat lebih kecil dari periode (DMS).</p>
  <details>
  <summary><h3>A. Aturan prioritas RMS: periode terpendek mendapat prioritas tertinggi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan intuisi di balik teorema optimalitas prioritas statis Rate-Monotonic untuk tugas dengan D_i = T_i. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8A, pembaca dapat menetapkan peringkat prioritas RMS yang sahih untuk sekumpulan tugas/ISR periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan sederhana dan deterministik: jika T_1 &lt; T_2, maka prioritas τ_1 &gt; τ_2.</li>
    <li>Bukti pertukaran berpasangan Liu &amp; Layland (1973): menukar urutan dua tugas yang tidak rate-monotonic tidak pernah merusak kelayakan jika versi awal layak.</li>
    <li>RMS optimal di kelas algoritma fixed-priority untuk implicit deadline (D_i = T_i).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RMS (Rate-Monotonic Scheduling): kebijakan prioritas statis berbanding terbalik dengan periode T_i (frekuensi lebih tinggi = prioritas lebih tinggi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh tugas/ISR beserta periodenya T_i. 2. Urutkan naik (T_1 &lt;= T_2 &lt;= ... &lt;= T_n). 3. Tetapkan level prioritas NVIC dari angka terkecil (tertinggi) ke terbesar (terendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat ISR berperiode 0,5 ms (PWM), 2 ms (encoder), 10 ms (CAN), dan 50 ms (LED) diberi prioritas berurutan: PWM (0), encoder (1), CAN (2), LED (3). Latihan: jika ada tugas baru berperiode 5 ms, di antara tugas mana prioritasnya diletakkan? Jawab: di antara encoder (2 ms) dan CAN (10 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8A: berlaku optimal saat D_i = T_i dan bebas blocking; untuk D_i &lt; T_i gunakan DMS (8E).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 7; menjadi dasar rumus utilisasi di 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan prioritas berdasarkan lama eksekusi (C_i) atau kerumitan kode alih-alih periodenya. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Uji batas utilisasi cukup (Liu &amp; Layland Bound)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus batas atas utilisasi terendah (least upper bound) untuk memastikan seluruh deadline terpenuhi. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8B, pembaca dapat menghitung U_total dan membandingkannya dengan ambang n(2^(1/n) − 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus klasik: U_lub(n) = n × (2^(1/n) − 1).</li>
    <li>Nilai referensi cepat: n=1 → 100%; n=2 → 82,8%; n=3 → 78,0%; n=4 → 75,7%; n=5 → 74,3%; n→∞ → ln(2) ≈ 69,3%.</li>
    <li>Sifat uji cukup (sufficient, not necessary): jika U &lt;= U_lub maka pasti layak, namun jika U &gt; U_lub belum tentu gagal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U_total = Σ (C_i / T_i). U_lub(n) = n(2^(1/n) − 1). Syarat cukup RMS: U_total &lt;= U_lub(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung U_i = C_i / T_i tiap tugas lalu jumlahkan menjadi U_total. 2. Hitung U_lub(n). 3. Bila U_total &lt;= U_lub(n), nyatakan PASTI LAYAK; bila U_lub(n) &lt; U_total &lt;= 1, lanjutkan ke uji eksak RTA (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 tugas memiliki (C, T) = (1, 4), (2, 8), (3, 12). U = 0,25 + 0,25 + 0,25 = 0,75 (75,0%). Karena U_lub(3) = 78,0% dan 75% &lt;= 78%, sistem PASTI LAYAK. Latihan: bagaimana bila U = 82% untuk 3 tugas? Jawab: uji cukup tidak dapat menyimpulkan; wajib jalankan RTA/hyperbolic bound.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8B: khusus implicit deadline D_i = T_i dan bebas blocking/jitter.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8A; dibandingkan dengan kasus periode harmonik (8C) dan batas hiperbolik (8D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem otomatis gagal begitu utilisasi melampaui 69,3% tanpa melakukan uji eksak (RTA). (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>C. Kasus khusus periode harmonik (100% utilisasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa memilih periode kelipatan bulat (mis. 1, 2, 4, 8 ms) mengangkat batas RMS dari 69,3% menjadi 100%. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat memanfaatkan pemilihan periode harmonik untuk memaksimalkan utilisasi CPU secara aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan harmonik: setiap periode yang lebih besar merupakan kelipatan bulat dari seluruh periode yang lebih kecil (T_j membagi habis T_k).</li>
    <li>Pada himpunan harmonik, titik batas RMS melonjak ke U &lt;= 100%.</li>
    <li>Keuntungan rekayasa: lebih mudah dibangun dari satu basis waktu (prescaler timer tunggal) dan bebas sisa ruang tak terpakai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode harmonik: ∀ i &lt; j, (T_j mod T_i) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek keterbagian semua pasangan periode. 2. Bila harmonik, syarat perlu dan cukup RMS menjadi U_total &lt;= 1,0 (100%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas berperiode 1 ms, 2 ms, 4 ms, dan 8 ms dengan U_total = 0,92 (92%) dijamin 100% layak di bawah RMS meski 92% &gt; 75,7%. Latihan: apakah himpunan (3 ms, 6 ms, 10 ms) bersifat harmonik? Jawab: Tidak, karena 10 tidak habis dibagi 3 maupun 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8C: masih memerlukan asumsi bebas blocking dan D_i = T_i.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas 8B; memberikan trik desain praktis bagi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih periode prima acak seperti 7 ms, 11 ms, dan 13 ms padahal penyesuaian ringan ke 5 ms, 10 ms, 20 ms jauh lebih aman. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>D. Uji batas hiperbolik (Hyperbolic Bound) yang lebih ketat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyempurnaan Bini–Buttazzo–Buttazzo yang melonggarkan ambang uji cukup dibanding Liu &amp; Layland tanpa iterasi rumit. (Bini dkk., 2003).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8D, pembaca dapat menguji kelayakan RMS dengan perkalian sederhana ∏(U_i + 1) &lt;= 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hiperbolik: ∏_{i=1..n} (U_i + 1) &lt;= 2.</li>
    <li>Selalu lebih kuat (lebih ketat/menerima lebih banyak sistem layak) daripada batas klasik Liu &amp; Layland n(2^(1/n)−1).</li>
    <li>Tetap berupa uji cukup berbiaya O(n) sehingga cocok sebagai saringan cepat sebelum RTA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U_i = C_i / T_i. Hyperbolic product P_H = ∏(U_i + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung faktor (U_i + 1) untuk tiap tugas. 2. Kalikan seluruh faktor menjadi P_H. 3. Jika P_H &lt;= 2, sistem PASTI LAYAK di bawah RMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 tugas dengan U_1 = 0,50 dan U_2 = 0,33 memiliki U_total = 0,83 (&gt; 82,8% Liu-Layland, tidak konklusif). Namun P_H = 1,50 × 1,33 = 1,995 &lt;= 2 → PASTI LAYAK! Latihan: uji U_1 = 0,40, U_2 = 0,40! Jawab: 1,4 × 1,4 = 1,96 &lt;= 2 → layak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8D: tetap mensyaratkan D_i = T_i dan bebas blocking.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8B; mengantar ke uji eksak penuh di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem gagal saat P_H = 2,05 padahal uji hiperbolik pun bersifat sufficient (belum tentu gagal). (Bini dkk., 2003).</p>
  </details>
  <details>
  <summary><h3>E. Deadline-Monotonic Scheduling (DMS) untuk tenggat relatif D_i &lt; T_i</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan aturan RMS harus diganti menjadi pengurutan berdasarkan tenggat relatif terkecil (D_i &lt;= T_i). (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8E, pembaca dapat menetapkan prioritas DMS pada sistem dengan respons darurat cepat namun periode jarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan DMS: jika D_1 &lt; D_2, maka prioritas τ_1 &gt; τ_2.</li>
    <li>Kasus nyata: sinyal pengaman arus lebih (periode mungkin jarang, namun D_i = 50 µs) harus mengalahkan loop kontrol lambat yang periodenya lebih pendek.</li>
    <li>RMS adalah kasus khusus dari DMS ketika D_i = T_i.</li>
    <li>Batas uji: uji utilisasi sederhana RMS tidak lagi berlaku untuk DMS; gunakan RTA (Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DMS (Deadline-Monotonic Scheduling): kebijakan prioritas statis berdasarkan tenggat relatif D_i terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh pasangan (T_i, D_i). 2. Urutkan naik berdasarkan D_i (bukan T_i). 3. Verifikasi kelayakan tiap tugas menggunakan RTA (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas proteksi (T=100 ms, D=0,5 ms) harus berprioritas lebih tinggi daripada loop kontrol suhu (T=10 ms, D=10 ms) di bawah DMS. Latihan: mengapa RMS salah memprioritaskan dua tugas ini? Jawab: RMS melihat 10 ms &lt; 100 ms sehingga mengabaikan kebutuhan darurat 0,5 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8E: khusus constrained deadline (D_i &lt;= T_i); arbitrary deadline (D_i &gt; T_i) berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; menyiapkan panggung untuk Response Time Analysis (RTA) eksak di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan RMS pada sistem yang memiliki interupsi darurat berperiode lambat tetapi berdeadline super ketat. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Analisis Waktu Respons Eksak (Response Time Analysis / RTA)</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mengajarkan metode perlu dan cukup (exact test) dari Joseph &amp; Pandya (1986) untuk menghitung worst-case response time (WCRT) termasuk blocking dan jitter.</p>
  <details>
  <summary><h3>A. Persamaan rekurensi titik tetap (fixed-point iteration) RTA</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus iteratif perhitungan waktu respons terburuk R_i dari kondisi critical instant. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9A, pembaca dapat menjalankan iterasi RTA dengan tangan maupun skrip untuk setiap tugas berprioritas tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dasar: R_i^(k+1) = C_i + Σ_{j ∈ hp(i)} ceil(R_i^(k) / T_j) × C_j.</li>
    <li>Nilai awal iterasi: R_i^(0) = C_i (atau jumlah C_i ditambah C seluruh tugas hp(i) untuk percepatan).</li>
    <li>Syarat berhenti: konvergen saat R_i^(k+1) = R_i^(k), atau GAGAL begitu R_i^(k+1) &gt; D_i.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>hp(i): himpunan seluruh tugas berprioritas lebih tinggi dari τ_i. ceil(x): fungsi pembulatan ke atas ke bilangan bulat terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan R = C_i. 2. Hitung R_new = C_i + Σ ceil(R / T_j) × C_j untuk semua j ∈ hp(i). 3. Ulangi hingga R_new == R (lulus jika &lt;= D_i) atau R_new &gt; D_i (gagal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ_1=(C=1, T=4), τ_2=(C=2, T=6), τ_3=(C=2, T=12), D=T. Untuk τ_3: R^(0)=2; R^(1)=2 + ceil(2/4)×1 + ceil(2/6)×2 = 5; R^(2)=2 + ceil(5/4)×1 + ceil(5/6)×2 = 6; R^(3)=2 + ceil(6/4)×1 + ceil(6/6)×2 = 6 (konvergen, 6 &lt;= 12 → LULUS). Latihan: hitung R_2 untuk τ_2! Jawab: R^(0)=2; R^(1)=2+1=3; R^(2)=2+1=3 → R_2 = 3 &lt;= 6 (LULUS).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9A: berlaku untuk constrained deadline D_i &lt;= T_i tanpa blocking/jitter (ditambahkan pada 9B–9C).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 8; menjawab kasus ketika uji utilisasi Liu &amp; Layland tidak konklusif.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan ke atas (ceil) pada suku preemption sehingga waktu interferensi terhitung terlalu kecil. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan suku blocking B_i akibat critical section</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan waktu tunggu penguncian sumber daya atau penonaktifan interupsi (Bab 4–5) langsung ke dalam persamaan RTA. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9B, pembaca dapat menguji schedulability ketika ada zona kunci berdurasi tetap B_i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dengan blocking: R_i^(k+1) = C_i + B_i + Σ_{j ∈ hp(i)} ceil(R_i^(k) / T_j) × C_j.</li>
    <li>Asal B_i: durasi penonaktifan interupsi oleh tugas berprioritas lebih rendah atau waktu pegang sumber daya bersama.</li>
    <li>Sifat penting: bahkan peningkatan kecil B_i bisa berlipat ganda karena membuka peluang penyelaan baru dari tugas hp(i).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B_i: blocking time maksimum bagi tugas τ_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan B_i maksimum untuk setiap tugas τ_i dari hasil audit critical section/PRIMASK. 2. Tambahkan B_i di suku awal rekurensi RTA. 3. Jalankan iterasi sampai konvergen atau melampaui D_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada τ_3 contoh 9A, jika muncul B_3 = 1 ms: R^(0)=3; R^(1)=3+1+2=6; R^(2)=3+2+2=7; R^(3)=3+2+4=9; R^(4)=3+3+4=10; R^(5)=3+3+4=10 (konvergen di 10 ms, masih &lt;= 12). Terlihat B_3 = 1 ms menaikkan R_3 sebesar 4 ms! Latihan: berapa R_2 jika B_2 = 1 ms (τ_1: C=1,T=4; τ_2: C=2,T=6)? Jawab: R^(0)=3; R^(1)=3+1=4; R^(2)=3+1=4 → R_2 = 4 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9B: blocking bare-metal terbatas; analisis rinci protokol priority ceiling RTOS berada di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4D/5C dengan rumus eksak 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan B_i hanya di hasil akhir R_i tanpa memasukkannya ke dalam iterasi ceil(R_i/T_j). (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>C. Memasukkan release jitter J_j dan overhead peralihan konteks</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan ketidakpastian waktu rilis dan biaya context switch agar hasil RTA mendekati kenyataan perangkat keras. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat menghitung waktu respons terburuk pada sistem yang mengalami jitter rilis dan overhead NVIC terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dengan jitter: W_i^(k+1) = C_i + B_i + Σ_{j ∈ hp(i)} ceil((W_i^(k) + J_j) / T_j) × C_j, dan R_i = W_i + J_i.</li>
    <li>Menyertakan biaya stacking/unstacking: ganti C_j efektif menjadi C_j + C_entry + C_exit.</li>
    <li>Pengaruh jitter besar pada tugas berprioritas tinggi yang memicu efek burst back-to-back.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J_j: release jitter tugas penginterupsi τ_j. W_i: interval sibuk sampai selesai diukur dari kesiapan tugas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan C_eff = C_j + C_ovh untuk semua tugas. 2. Tambahkan J_j di pembilang suku ceil. 3. Tambahkan J_i ke hasil akhir W_i untuk memperoleh R_i total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila J_1 = 1 ms pada τ_1 (C=1, T=4), maka saat W = 3,5 ms suku ceil((3,5+1)/4) = ceil(1,125) = 2 kali preemption (naik dari 1 kali). Latihan: mengapa J_i juga ditambahkan di akhir menjadi R_i = W_i + J_i? Jawab: karena keterlambatan sejak kejadian fisik sampai tugas siap ikut memperpanjang total waktu tanggap.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9C: asumsi J_j &lt; T_j; kasus jitter rilis ekstrem dibahas di literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengukuran J_pp (Bab 3D) ke analisis eksak 9A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan overhead entry/exit ISR ketika C_i sangat kecil (mis. C_i = 0,5 µs sementara overhead = 0,3 µs). (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi titik kegagalan dan tuas optimasi jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membaca keluaran tabel RTA untuk memperbaiki sistem yang melewati tenggat secara terarah. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9D, pembaca dapat memilih tindakan perbaikan paling berdampak berdasarkan hasil analisis sensitivitas RTA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan tuas optimasi: (1) pangkas C_i tugas tertinggi/paling sering; (2) perpanjang T_i bila dinamika fisik mengizinkan; (3) kurangi B_i; (4) ubah prioritas (DMS); (5) pindah ke DMA.</li>
    <li>Konsep slack time: S_i = D_i − R_i (ruang bernapas tersisa sebelum gagal).</li>
    <li>Pola kegagalan umum: hanya tugas prioritas terendah yang gagal karena utilisasi menumpuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Slack time (S_i): selisih D_i − R_i. Sensitivity: perubahan R_i per satuan pengurangan C_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R_i dan S_i untuk semua tugas. 2. Urutkan tugas dengan S_i &lt; 0. 3. Kurangi C_j pada tugas hp(i) ber-U_j terbesar lalu ulangi RTA hingga seluruh S_i &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika τ_3 gagal dengan R_3 = 14 ms (D_3 = 12 ms, S_3 = -2 ms), memangkas 1 ms dari τ_1 yang muncul 3× dalam jendela 12 ms dapat memangkas R_3 lebih dari 3 ms sekaligus! Latihan: mengapa memangkas C_1 sering jauh lebih efektif daripada memangkas C_3? Jawab: karena τ_1 berulang berkali-kali selama τ_3 menunggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9D: panduan rekayasa heuristik berbasis hasil RTA; optimasi multi-objektif otomatis berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9A–9C; menjadi alat bantu langsung pada studi kasus Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan prioritas tugas yang gagal tanpa mengecek apakah tugas berprioritas lebih tinggi yang lain ikut jatuh. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>E. Automasi uji RTA sederhana dengan skrip Python</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan algoritma Python ringkas agar pembaca tidak bergantung pada hitungan manual saat jumlah ISR mencapai belasan. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9E, pembaca dapat membaca logika skrip uji RTA otomatis dan menginterpretasikan keluaran PASS/FAIL-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur data daftar tugas: tuple (nama, C, T, D, B, J) yang sudah diurutkan menurut prioritas menurun.</li>
    <li>Loop iterasi fixed-point dengan pengaman batas maksimum iterasi dan pengecekan W &gt; D.</li>
    <li>Verifikasi hasil skrip dengan kasus uji manual 9A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fixed-point loop: perulangan while True yang berhenti ketika nilai baru sama dengan nilai lama atau melampaui batas D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan list tasks berurut prioritas tinggi ke rendah. 2. Untuk tiap indeks i, hitung W_new = C_i + B_i + sum(ceil((W + J_j)/T_j)*C_j). 3. Kembalikan status LULUS jika W + J_i &lt;= D_i untuk seluruh i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh keluaran: τ_1: R=1,0 (D=4,0) S=3,0 [OK] | τ_2: R=3,0 (D=6,0) S=3,0 [OK] | τ_3: R=6,0 (D=12,0) S=6,0 [OK]. Latihan: apa kondisi penghentian darurat jika U_total &gt; 100%? Jawab: cek W + J_i &gt; D_i di setiap iterasi agar loop tak berjalan selamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9E: logika skrip verifikasi waktu desain; bukan penjadwal runtime di mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; menjadi jembatan ke penjadwalan prioritas dinamis (EDF) di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan float yang menyebabkan ketidaksamaan palsu saat W / T_j bernilai bilangan bulat tepat (mis. 6.000000000000001). (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Earliest Deadline First (EDF) dan Perbandingan dengan RMS</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membahas algoritma prioritas dinamis optimal (EDF) yang sanggup menembus batas utilisasi 100% serta menelaah risiko domino effect saat beban berlebih.</p>
  <details>
  <summary><h3>A. Mekanisme EDF: tenggat absolut terdekat mendapat prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana EDF menetapkan prioritas secara dinamis di setiap rilis berdasarkan kedekatan deadline absolut. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10A, pembaca dapat mensimulasikan urutan eksekusi dua atau tiga tugas periodik menggunakan aturan EDF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tenggat absolut: d_i = t_release + D_i (berubah setiap kali job baru dirilis).</li>
    <li>Pada setiap saat, prosesor menjalankan tugas siap dengan nilai d_i paling kecil.</li>
    <li>Perbedaan mendasar dibanding RMS: prioritas satu tugas dapat naik/turun relatif terhadap tugas lain sepanjang waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EDF (Earliest Deadline First): penjadwalan preemptive prioritas dinamis berdasarkan tenggat absolut terdekat. d_i: waktu absolut batas akhir job aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada setiap kejadian rilis atau selesai job, hitung/perbarui d_i seluruh job yang siap. 2. Pilih job dengan min(d_i). 3. Jalankan secara preemptive sampai selesai atau hingga ada rilis baru ber-d lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ_1 (C=2, T=5) dan τ_2 (C=4, T=7). Di t=0: d_1=5, d_2=7 → τ_1 jalan dulu (t=0..2), τ_2 jalan t=2..6. Di t=5, τ_1 dirilis lagi dengan d_1=10; karena d_2=7 &lt; 10, τ_2 tetap lanjut hingga selesai di t=6! Latihan: berapa total utilisasi kedua tugas ini? Jawab: 2/5 + 4/7 = 0,40 + 0,571 = 97,1% (tetap layak di EDF!).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10A: konsep prioritas dinamis CPU tunggal; tidak membahas implementasi heap EDF di kernel Linux/RTOS.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 8–9; menjadi dasar teorema utilisasi 100% di 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan EDF (tenggat absolut dinamis) dengan DMS (tenggat relatif statis). (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Teorema optimalitas EDF: batas utilisasi perlu dan cukup 100%</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pembuktian ringkas mengapa EDF dapat memanfaatkan seluruh kapasitas CPU untuk tugas independen dengan D_i = T_i. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10B, pembaca dapat menguji kelayakan EDF menggunakan uji utilisasi tunggal U &lt;= 1,0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk implicit deadline (D_i = T_i) tanpa blocking: himpunan tugas layak dengan EDF jika dan hanya jika U_total &lt;= 1,0 (100%).</li>
    <li>EDF optimal di atas CPU tunggal: jika ada algoritma apapun yang sanggup menjadwalkan suatu himpunan tugas, EDF pasti sanggup juga.</li>
    <li>Lebih sedikit preemption dibanding RMS dalam banyak skenario mendekati beban penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu dan cukup EDF (D_i = T_i): Σ (C_i / T_i) &lt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung U_total = Σ (C_i / T_i). 2. Jika U_total &lt;= 1,0 dan bebas blocking, sistem layak. 3. Untuk D_i &lt; T_i, gunakan density test Σ(C_i/D_i) &lt;= 1 sebagai uji cukup atau Processor Demand Criterion (PDC).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ_1=(2,5) dan τ_2=(4,7) gagal uji Liu-Layland RMS (97,1% &gt; 82,8%), bahkan gagal uji RTA RMS (pada t=0..7 τ_1 menyela 2× sehingga R_2 = 8 &gt; 7). Namun di EDF keduanya lulus bersih (97,1% &lt;= 100%). Latihan: apakah EDF tetap lulus jika τ_1 diperbesar menjadi C=3? Jawab: Tidak, 3/5 + 4/7 = 117% &gt; 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10B: tidak berlaku tanpa penyesuaian bila terdapat blocking sumber daya atau beban multi-core.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10A; dibandingkan dengan perilaku overload di 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira batas 100% masih dapat dicapai tanpa mengurangkan overhead scheduler dan manajemen antrean prioritas dinamis. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>C. Efek domino saat beban berlebih (overload behavior)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kelemahan utama EDF di lapangan: saat beban melampaui 100%, seluruh tugas berisiko gagal beruntun secara tak terduga. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat menjelaskan perbedaan degradasi beban berlebih antara RMS dan EDF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada RMS saat overload: tugas berprioritas tinggi tetap aman dan tepat waktu; hanya tugas prioritas terendah yang meleset.</li>
    <li>Pada EDF saat overload: karena setiap job mengejar deadline yang mulai terlewati, kegagalan satu job memicu efek domino ke seluruh tugas lain.</li>
    <li>Alasan banyak sistem keselamatan otomotif/aviasi tetap memilih RMS/fixed-priority meski utilisasi maksimumnya lebih rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domino effect: kegagalan deadline berantai pada EDF akibat kondisi beban puncak sementara &gt; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan skenario beban normal (U &lt;= 80%) vs skenario gangguan puncak sementara (U &gt; 100%). 2. Bila keselamatan mensyaratkan tugas kritis tetap hidup saat overload, pilih fixed-priority (RMS/DMS) atau tambahkan pembatas beban (admission control).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lonjakan sensor darurat mendorong U ke 110% selama 50 ms. Pada RMS, loop proteksi arus tetap 100% tepat waktu sementara tampilan LCD terlambat; pada EDF, keduanya bisa sama-sama meleset. Latihan: siapa yang paling dulu kehilangan deadline saat overload di RMS? Jawab: tugas dengan periode paling panjang (prioritas terendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10C: analisis perilaku kualitatif overload; skema EDF dengan server/degradasi anggun berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10B; melengkapi tabel komparasi 10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih EDF semata-mata karena angka utilisasi 100% tanpa memperhitungkan skenario gangguan lonjakan beban. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan terstruktur RMS/DMS vs EDF untuk mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan dan pengorbanan kedua pendekatan dari sisi overhead CPU, determinisme, dan dukungan perangkat keras. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10D, pembaca dapat memilih RMS/DMS atau EDF berdasarkan jenis prosesor, tingkat risiko, dan ketersediaan fitur perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RMS/DMS didukung langsung secara perangkat keras oleh NVIC pada Arm Cortex-M (tanpa kode scheduler dinamis).</li>
    <li>EDF membutuhkan antrean prioritas dinamis (min-heap) yang menambah overhead perangkat lunak dan kompleksitas verifikasi.</li>
    <li>Predictability saat overload lebih tinggi pada RMS/DMS; efisiensi CPU puncak lebih tinggi pada EDF.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Static priority (RMS/DMS): prioritas tetap sejak waktu desain. Dynamic priority (EDF): prioritas dihitung ulang saat runtime.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai 4 faktor: (a) U_total aktual, (b) kebutuhan dukungan NVIC murni, (c) perilaku saat overload, (d) anggaran verifikasi keselamatan. 2. Gunakan RMS/DMS untuk ISR bare-metal; pertimbangkan EDF hanya bila U &gt; 85% non-harmonik dan beban sangat terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengontrol motor servo 4 ISR di Cortex-M4 memakai NVIC RMS/DMS murni dengan U = 62%. Latihan: kapan sistem layak menanggung kompleksitas kode EDF? Jawab: saat beban normal mendekati 90–95% non-harmonik dan sistem memiliki perlindungan batas waktu eksekusi ketat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10D: perbandingan sistem prosesor tunggal; penjadwalan global/partitioned multi-core berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 8–10; menjadi acuan pemilihan arsitektur di Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan implementasi EDF di lapisan perangkat lunak bare-metal untuk menggantikan fungsi NVIC yang sudah deterministik. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>E. Batas utilisasi campuran (mixed scheduling) untuk sistem nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggabungan praktis antara tugas keras berprioritas tetap (ISR) dan tugas lunak di latar belakang. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10E, pembaca dapat menempatkan tugas soft real-time di bawah batas aman agar tidak pernah mengganggu tugas hard.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola dua lapis: lapis atas hard real-time memakai prioritas tetap (RMS/DMS), lapis bawah soft/background memakai sisa waktu CPU (slack).</li>
    <li>Menetapkan anggaran utilisasi maksimal 70%–80% untuk lapisan hard agar selalu tersisa ruang 20%–30% bagi latar belakang dan margin pertumbuhan fitur.</li>
    <li>Tidak ada mekanisme latar belakang yang boleh menaikkan prioritasnya ke atas lapisan hard.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mixed scheduling: kombinasi kelas prioritas berbeda (mis. hard tetap di NVIC + soft di superloop). Headroom: sisa kapasitas CPU (1 − U_hard).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan daftar tugas menjadi Hard dan Soft. 2. Pastikan seluruh tugas Hard lulus RTA secara mandiri. 3. Hitung kapasitas sisa U_soft_avail = 1 − U_hard untuk memverifikasi kelancaran layanan latar belakang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 ISR kontrol memakan U_hard = 55%, menyisakan 45% headroom bagi komunikasi TCP/UI layar. Latihan: bila fitur tambahan menaikkan U_hard ke 95%, risiko apa yang terjadi pada UI? Jawab: starvation (UI membeku karena hampir tidak mendapat sisa waktu CPU).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10E: pembagian dua lapis bare-metal; skema bandwidth server RTOS (CBS/sporadic server) berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; menyiapkan pemahaman bagi pengendalian sumber daya bersama di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan fungsi logging berat atau animasi layar dalam lapisan prioritas yang sama dengan kendali aktuator. (Liu &amp; Layland, 1973).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Inversi Prioritas dan Protokol Penghindaran Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mengenalkan fenomena priority inversion secara konseptual dan cara mencegahnya di level perangkat keras maupun desain sistem.</p>
  <details>
  <summary><h3>A. Mekanisme terjadinya unbounded priority inversion</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana tugas berprioritas menengah bisa menahan tugas berprioritas tinggi tanpa batas waktu melalui sumber daya bersama. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11A, pembaca dapat menggambar kronologi 3 tugas (Tinggi, Menengah, Rendah) yang memicu inversi prioritas tak terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kejadian: tiga tingkat prioritas (H &gt; M &gt; L) dan satu sumber daya bersama yang dibagi antara H dan L.</li>
    <li>Kronologi: L memegang kunci -&gt; H bangun dan menunggu kunci -&gt; M (tanpa butuh kunci) menyela L tanpa henti -&gt; H ikut tertahan selama M berjalan.</li>
    <li>Sifat berbahaya: waktu tunggu H tidak lagi ditentukan oleh lamanya L memegang kunci, melainkan oleh jumlah waktu kerja semua tugas M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Priority inversion: keadaan ketika tugas berprioritas tinggi tertahan oleh tugas berprioritas lebih rendah. Unbounded: tidak memiliki batas atas durasi yang dapat dihitung dengan RTA sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar garis waktu H, M, L dan status kunci S. 2. Tandai segmen ketika H siap namun M berjalan sementara L memegang S. 3. Evaluasi apakah durasi tunggu tersebut memiliki batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas telemetri (L) mengunci bus SPI, tugas proteksi (H) membutuhkan bus SPI, sedangkan tugas kalkulasi statistik (M) menyela L selama 50 ms → H ikut terlambat 50 ms meski L sebenarnya hanya butuh 0,2 ms. Latihan: mengapa masalah ini tidak muncul jika hanya ada dua tingkat prioritas (H dan L)? Jawab: karena tidak ada tugas M yang bisa menyela L.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11A: konsep teoretis; implementasi API mutex FreeRTOS dibahas terpisah di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 5 dan Bab 9B; mengantar ke solusi pencegahan di 11B–11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka masalah hanya terjadi pada RTOS padahal kombinasi IRQ+main loop bertingkat dengan flag kunci manual juga rentan. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>B. Strategi pencegahan pada bare-metal: menaikkan masking sementara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan padanan sederhana Immediate Priority Ceiling Protocol pada sistem bare-metal menggunakan BASEPRI. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11B, pembaca dapat menentukan nilai ceiling priority suatu sumber daya bersama dan menerapkannya lewat register BASEPRI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ceiling priority sumber daya S = prioritas tertinggi di antara seluruh tugas/ISR yang pernah mengakses S.</li>
    <li>Saat tugas berprioritas rendah mengakses S, naikkan ambang masking (BASEPRI) tepat ke nilai ceiling S.</li>
    <li>Dampak: tugas menengah (M) yang tidak terlibat tak dapat menyela selama S dipegang, sementara tugas lebih tinggi yang tak menyentuh S tetap bebas berjalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ceiling priority (ceil(S)): prioritas maksimum pemakai sumber daya S. Immediate Priority Ceiling: penaikan prioritas langsung saat kunci diambil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua pengakses sumber daya S beserta prioritasnya. 2. Ambil prioritas tertinggi P_max. 3. Kunci dengan BASEPRI = P_max selama operasi kritis pada S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bus SPI dipakai tugas prioritas 2 dan 6 (dan tidak dipakai tugas 0, 1, 4). Ceiling-nya adalah 2; ketika tugas 6 memakai SPI, ia menyetel BASEPRI = 2 sehingga tugas 4 tertahan sementara tugas 0 dan 1 tetap jalan. Latihan: berapa lama H (prioritas 2) paling lama menunggu? Jawab: terbatas sebesar durasi pegang kunci tugas 6 (bounded blocking).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11B: solusi perangkat keras bare-metal Cortex-M; protokol software PI/PCP dibahas rinci di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2E dan 11A; memastikan suku B_i di Bab 9B benar-benar terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan masking hingga level 0 (mematikan semua IRQ) saat hanya ingin melindungi bus komunikasi berprioritas sedang. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Penghapusan berbagi sumber daya melalui arsitektur bebas-kunci</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara terbaik mengatasi inversi prioritas: menghilangkan kebutuhan berbagi sumber daya itu sendiri. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat merefaktor akses periferal agar hanya dimiliki oleh satu konteks (single owner).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola single-owner / gatekeeper: hanya satu konteks yang boleh menyentuh register periferal SPI/I2C/UART secara fisik.</li>
    <li>Pemakai lain cukup mengirim perintah lewat ring buffer SPSC terpisah tanpa pernah menunggu bus.</li>
    <li>Keuntungan: inversi prioritas dan deadlock lenyap secara struktural.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Single-owner pattern: prinsip bahwa satu periferal fisik dikuasai eksklusif oleh satu pemilik logis. Gatekeeper: penjaga akses yang melayani permintaan secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi periferal yang diakses dari &gt;1 level prioritas. 2. Pindahkan akses register fisik ke satu fungsi/context pemilik. 3. Ganti panggilan langsung dari konteks lain menjadi pesan antrean.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daripada membiarkan tiga ISR berbeda sama-sama menulis ke UART debug, arahkan semua pesan ke ring buffer lalu satu handler latar belakang mengirimkannya satu per satu. Latihan: apa kelemahan utama jika buffer gatekeeper penuh? Jawab: pengirim harus membuang pesan non-kritis atau mencatat counter overflow alih-alih menunggu (blocking).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11C: arsitektur bare-metal; implementasi gatekeeper berbasis FreeRTOS queue berada di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan 5D (SPSC) dengan pencegahan inversi 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan kunci berbagi pada UART debug yang hanya berisi pesan diagnostik non-kritis. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Deadlock dasar: empat syarat Coffman dan pencegahannya</h3></summary>
  <p><strong>Catatan:</strong> Membahas kondisi saling tunggu abadi (circular wait) ketika dua sumber daya dikunci dengan urutan terbalik. (Coffman dkk., 1971; pencegahan bahasa C merujuk MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11D, pembaca dapat mendeteksi potensi deadlock dari urutan pengambilan kunci dan memperbaikinya lewat lock ordering.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat syarat Coffman: mutual exclusion, hold and wait, no preemption, circular wait.</li>
    <li>Memutus circular wait dengan aturan urutan pengambilan kunci global yang konsisten (mis. selalu kunci A dulu baru B).</li>
    <li>Penerapan timeout darurat hanya sebagai jaring pengaman diagnostik, bukan perbaikan utama desain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deadlock: kebuntuan permanen ketika dua atau lebih konteks saling menunggu kunci yang dipegang lawannya. Lock ordering: penomoran hierarki tetap untuk urutan akuisisi kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri nomor urut tetap pada setiap sumber daya (mis. SPI=1, I2C=2, Flash=3). 2. Wajibkan setiap jalur kode mengambil kunci selalu dari nomor kecil ke besar. 3. Lepaskan kunci dengan urutan kebalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalur 1 mengambil kunci (SPI -&gt; Flash) sedangkan jalur 2 mengambil (Flash -&gt; SPI) berisiko deadlock; ubah jalur 2 menjadi (SPI -&gt; Flash). Latihan: jika ketiga sumber daya selalu diambil urut 1→2→3, apakah circular wait masih mungkin? Jawab: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11D: pencegahan konseptual deadlock dasar; deteksi grafik multi-task dibahas lebih jauh di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11 sebelum melangkah ke timer dan pencuplikan waktu-nyata (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan watchdog reset sebagai satu-satunya cara mengatasi deadlock pada sistem berprioritas ganda. (Coffman dkk., 1971; pencegahan bahasa C merujuk MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Jalur eskalasi kegagalan: dari jitter ke miss deadline</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan bagaimana race condition, blocking, dan inversi prioritas saling memperburuk kinerja real-time. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11E, pembaca dapat menyusun pohon sebab-akibat sederhana untuk mendiagnosis kegagalan deadline acak di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai umum: blocking panjang -&gt; peningkatan jitter -&gt; penumpukan preemption -&gt; overflow buffer -&gt; miss deadline.</li>
    <li>Pentingnya memisahkan kegagalan rata-rata (kapasitas kurang) dari kegagalan pencilan (inversi/blocking sesaat).</li>
    <li>Langkah triase cepat saat kejadian acak sulit direproduksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Starvation: kondisi tugas rendah tak pernah mendapat giliran CPU sama sekali. Tail event: kejadian penundaan ekstrem yang jarang muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rata-rata vs maksimum waktu respons. 2. Jika rata-rata rendah namun maksimum sangat tinggi, curigai blocking/inversi prioritas (bukan beban CPU). 3. Periksa setiap penguncian dan laju IRQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan beban CPU rata-rata hanya 35% tetap mengalami miss deadline tiap beberapa jam; setelah dilacak, ditemukan rutinitas kalibrasi Flash (L) mematikan IRQ selama 12 ms. Latihan: apakah menaikkan clock CPU 2× menyelesaikan masalah jika rata-rata hanya 35%? Jawab: Tidak banyak membantu selama blokir Flash masih 12 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11E: panduan triase sistematis; bukan alat profiling trace komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; menghubungkan teori dengan pengelolaan perangkat keras waktu di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mengoptimalkan baris algoritma kecil ketika akar masalahnya adalah satu blokir I/O raksasa. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Timer Perangkat Keras, SysTick, dan Penjadwalan Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab 12 menguraikan pembangkitan basis waktu akurat dari prescaler/ARR, peran SysTick, input capture, dan teknik menghindari akumulasi drift waktu.</p>
  <details>
  <summary><h3>A. Prescaler, auto-reload (ARR), dan resolusi timer perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus frekuensi dan resolusi pencacah timer 16-bit maupun 32-bit pada mikrokontroler. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12A, pembaca dapat menghitung nilai PSC dan ARR yang menghasilkan periode interupsi tepat tanpa galat pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dasar: f_tick = f_clk / (PSC + 1) dan f_update = f_tick / (ARR + 1).</li>
    <li>Pengorbanan antara resolusi (ukuran 1 tick) dan rentang waktu maksimum (overflow timer 16-bit = 65.535).</li>
    <li>Keuntungan timer 32-bit untuk menangkap jeda panjang tanpa perlu menghitung overflow perangkat lunak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PSC (Prescaler): pembagi frekuensi clock masuk (berbasis 0). ARR (Auto-Reload Register): batas atas pencacah sebelum kembali ke 0 dan memicu IRQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih f_tick yang membagi habis f_clk. 2. Hitung PSC = (f_clk / f_tick) − 1. 3. Hitung ARR = (f_tick / f_update) − 1 dan pastikan ARR &lt;= 65.535 untuk timer 16-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_clk = 72 MHz, ingin interupsi tepat 1 kHz (1 ms). Pilih f_tick = 1 MHz (resolusi 1 µs): PSC = 71, ARR = 999. Latihan: berapa periode maksimum yang bisa diukur 1 kali penuh oleh timer 16-bit pada resolusi 1 µs? Jawab: 65.536 × 1 µs = 65,536 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12A: aritmetika timer dasar; pemetaan pin/kanal timer vendor STM32/ESP32 berada di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 11; menyediakan detak periodik bagi superloop/kendali di 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi angka 1 saat mengisi register PSC dan ARR sehingga periode aktual meleset sedikit dari target. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Peran SysTick sebagai basis waktu sistem dan batasannya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fungsi timer inti Arm Cortex-M (SysTick 24-bit) sebagai detak periodik ringan serta kelemahan jika dijadikan satu-satunya timer. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12B, pembaca dapat mengonfigurasi konsep SysTick 1 ms dan mengetahui kapan wajib memindahkan kendali cepat ke timer periferal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SysTick adalah pencacah turun 24-bit terintegrasi pada inti Cortex-M untuk kemudahan portabilitas.</li>
    <li>Penggunaan lazim: tick 1 ms (1 kHz) untuk timeout protokol, debounce tombol, dan penjadwal tugas lunak.</li>
    <li>Keterbatasan: resolusi tick 1 ms terlalu kasar untuk loop arus motor (10–20 kHz) dan menambah jitter bila bertabrakan dengan ISR lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SysTick: System Tick Timer 24-bit bawaan inti Cortex-M. Tick rate: frekuensi pembangkitan interupsi sistem (umumnya 1 kHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reload = (f_clk / f_tick) − 1; pastikan Reload &lt;= 0xFFFFFF (16.777.215). 2. Gunakan SysTick untuk waktu kasar (&gt;= 1 ms) dan alokasikan timer terdedikasi untuk waktu mikrodetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 72 MHz dan f_tick = 1 kHz, Reload = 72.000 − 1 = 71.999 (jauh di bawah batas 16,7 juta). Latihan: mengapa menaikkan frekuensi SysTick ke 100 kHz tidak disarankan? Jawab: karena CPU akan dibanjiri 100.000 IRQ/detik hanya untuk memperbarui pencacah tick.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12B: peran arsitektural SysTick; integrasi tick FreeRTOS/tickless idle berada di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12A; menyiapkan analisis drift pada 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan fungsi kalkulasi berat langsung di dalam SysTick_Handler sehingga menggeser seluruh jadwal waktu sistem. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Akumulasi drift waktu dan cara menghindarinya</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemuatan ulang periodik perangkat keras (auto-reload) dari pola memuat ulang timer secara manual di dalam ISR. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat menghilangkan drift kumulatif yang membuat jam perangkat lunak meleset puluhan menit per hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola buruk: mengatur ulang timer now + T di dalam ISR setelah terkena latency (menambah galat positif di tiap siklus).</li>
    <li>Pola benar: gunakan auto-reload perangkat keras atau bandingkan selisih tak bertanda (uint32_t)(now − last_tick) &gt;= T lalu majukan last_tick += T.</li>
    <li>Menangani wrap-around (overflow) pencacah 32-bit secara aman dengan aritmetika modulo tak bertanda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Drift kumulatif: akumulasi selisih kecil per periode yang terus membesar seiring waktu. Wrap-around: kembalinya pencacah dari nilai maksimum (0xFFFFFFFF) ke 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan aritmetika tak bertanda (now − start) &gt;= period untuk memicu tugas. 2. Majukan start += period (bukan start = now) agar fase waktu tetap terkunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika setiap tick 10 ms tertunda rata-rata 50 µs dan timer di-reset ke now, maka dalam 1 jam (360.000 siklus) jam tertinggal 360.000 × 50 µs = 18 detik! Latihan: pada pencacah 32-bit, jika start = 0xFFFFFFF0 dan now = 0x00000010, berapa hasil (uint32_t)(now − start)? Jawab: 0x00000020 = 32 (tetap benar meski terjadi overflow!).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12C: akurasi perangkat lunak terhadap kristal osilator; kompensasi suhu kristal (TCXO/PPM) berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12B; mendasari ketepatan pengukuran kecepatan pada 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis perbandingan langsung if (now &gt;= start + period) yang rusak seketika saat register pencacah meluap ke nol. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Input capture dan timestamping perangkat keras berpresisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menangkap waktu kedatangan sinyal cepat langsung oleh flip-flop perangkat keras tanpa dipengaruhi jitter ISR. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12D, pembaca dapat menghitung kecepatan atau frekuensi pulsa menggunakan selisih register capture CCR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada input capture, nilai counter ditangkap ke register CCR tepat saat tepi sinyal tiba di pin — sebelum CPU sempat melompat ke ISR.</li>
    <li>Manfaat utama: meski ISR tertunda 5 µs oleh interupsi lain, timestamp yang terbaca tetap akurat hingga resolusi 1 tick timer.</li>
    <li>Perhitungan frekuensi dan kecepatan putar poros (RPM) dari ΔCCR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CCR (Capture/Compare Register): register penyimpan salinan pencacah saat kejadian tepi sinyal terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan nilai CCR sekarang dan sebelumnya: delta = (uint16_t)(ccr_now − ccr_prev). 2. Periode pulsa T = delta / f_tick. 3. Frekuensi f = f_tick / delta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: timer 1 MHz (1 µs/tick) menangkap dua tepi berurutan pada CCR = 1.200 dan CCR = 3.700 → delta = 2.500 µs → frekuensi = 400 Hz. Latihan: bila encoder menghasilkan 20 pulsa/putaran pada 400 Hz, berapa kecepatan porosnya? Jawab: 400 / 20 = 20 putaran/detik = 1.200 RPM.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12D: metode periode tunggal; penyaringan kecepatan sangat rendah dengan jendela tetap dibahas ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengeliminasi jitter pengukuran dari Bab 3D pada sisi sensor.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca nilai register CNT bebas di dalam badan ISR alih-alih membaca register CCR yang terkunci oleh perangkat keras. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi perangkat keras antar-periferal (trigger TRGO)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memicu konversi ADC langsung oleh timer tanpa intervensi CPU agar jitter pencuplikan mendekati nol. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12E, pembaca dapat merancang rantai otomatis Timer -&gt; ADC -&gt; DMA sehingga CPU hanya bekerja saat seluruh blok sampel siap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicuan internal (TRGO/Update event) langsung menyalakan konversi ADC tepat pada interval T_s konstan.</li>
    <li>Zero-jitter sampling: tidak terpengaruh sama sekali oleh ISR lain atau critical section di CPU.</li>
    <li>Pembebasan CPU dari tugas mekanis berulang untuk memfokuskan komputasi pada algoritma kendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TRGO (Trigger Output): sinyal internal timer yang terhubung langsung ke pemicu periferal lain (ADC/DAC) di dalam silikon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasi Timer sebagai master pemancar TRGO pada laju f_s. 2. Konfigurasi ADC sebagai slave penerima trigger eksternal internal. 3. Hubungkan keluaran ADC ke DMA double-buffer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendali motor 20 kHz (T_s = 50 µs), Timer PWM memicu ADC tepat di tengah pulsa agar bebas noise pensaklaran MOSFET. Latihan: sebutkan 1 alasan mengapa memicu ADC lewat software start di dalam ISR Timer kalah akurat dari TRGO! Jawab: karena software start menanggung jitter latency stacking dan preemption.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12E: arsitektur pemicu internal; perancangan rangkaian pengkondisi sinyal analog ADC berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; menyempurnakan pendekatan hibrida Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ADC_Start() secara perangkat lunak di dalam ISR komunikasi lalu mengira laju pencuplikan konstan. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Komunikasi Serial, Protokol Berbingkai, dan Batas Waktu ISR</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menerapkan seluruh prinsip interupsi, ring buffer, dan timeout untuk menangani komunikasi UART, SPI, dan I2C tanpa membuat CPU hang atau kehilangan paket.</p>
  <details>
  <summary><h3>A. Penanganan UART berbasis interupsi dan pendeteksian batas bingkai</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penerimaan byte asinkron tanpa polling menggunakan ISR RXNE, ring buffer, dan deteksi kondisi idle line. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13A, pembaca dapat merancang penerima bingkai UART non-blocking yang tahan terhadap noise dan paket terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada baud rate 115.200 bps (10 bit/byte), 1 byte tiba tiap ~86,8 µs.</li>
    <li>ISR RX hanya membaca register data dan menaruhnya ke ring buffer (eksekusi &lt;1 µs).</li>
    <li>Deteksi akhir paket (idle line interrupt atau timeout antar-karakter) untuk memicu parsing di superloop.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baud rate: kecepatan simbol per detik (bps). Frame 8N1: 1 start + 8 data + 1 stop = 10 bit per byte. T_byte = 10 / baud_rate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu antar-byte T_byte = 10 / baud_rate. 2. Pastikan total waktu layanan ISR RX &lt;&lt; T_byte agar tak terjadi overrun (ORE). 3. Tetapkan ukuran ring buffer minimal 2× paket terpanjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 115.200 bps (8N1), T_byte = 10 / 115.200 ≈ 86,8 µs. Pada 921.600 bps, T_byte menyusut ke 10,85 µs sehingga DMA/FIFO sangat disarankan. Latihan: berapa T_byte untuk 9.600 bps 8N1? Jawab: 10 / 9.600 ≈ 1,04 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13A: teknik penerimaan non-blocking; tata letak protokol lapisan aplikasi seperti Modbus berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ring buffer 5D dalam skenario periferal nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan parsing JSON/ASCII atau memverifikasi CRC di dalam ISR RX UART sehingga byte berikutnya mengalami overrun. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>B. Pengiriman asinkron (TX) dan penghindaran blocking wait</h3></summary>
  <p><strong>Catatan:</strong> Mengubah transmisi log dan perintah dari polling blocking menjadi antrean TX berbasis interupsi TXE/TC. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13B, pembaca dapat menghitung waktu blokir yang dihemat ketika beralih dari pengiriman polling ke asinkron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengirim 50 byte log pada 9.600 bps secara blocking menyita CPU selama ~52 ms (fatal bagi real-time).</li>
    <li>Pola asinkron: salin data ke TX ring buffer, aktifkan interrupt TXE; ISR mengirim 1 byte tiap shift register kosong dan mematikan TXE saat buffer habis.</li>
    <li>Pembersihan status TC (Transfer Complete) diperlukan sebelum mengubah arah pin transceiver RS-485 half-duplex.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TXE (Transmit Data Register Empty): sinyal siap menerima byte baru. TC (Transmission Complete): sinyal bahwa byte terakhir telah benar-benar keluar dari pin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Waktu blocking transmisi: T_block = N_bytes × (10 / baud_rate). 2. Dengan TX interrupt, beban CPU hanya N_bytes × C_tx_isr.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengirim 64 byte di 9.600 bps memblokir 66,7 ms jika polling, namun hanya memakan 64 × 1,5 µs = 96 µs waktu CPU tersebar jika memakai TX interrupt! Latihan: mengapa pin DE/RE RS-485 tidak boleh diturunkan saat TXE aktif? Jawab: karena byte terakhir masih sedang digeser keluar; tunggu flag TC.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13B: lapisan driver pengiriman asinkron; standar elektrik RS-485/UART berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13A; mengurangi blocking time B_i pada sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan printf blocking di dalam loop kendali cepat saat melakukan debugging lapangan. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>C. Penanganan timeout dan pemulihan bus I2C/SPI yang macet</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban memasang batas waktu deterministik pada transaksi bus sinkron agar sensor rusak tidak membekukan CPU. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat menghitung timeout transaksi maksimum dan merancang state machine pemulihan bus macet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan nyata bus I2C: garis SDA ditahan rendah oleh sensor yang terputus/reset di tengah transaksi.</li>
    <li>Larangan keras while(!flag) tanpa penghitung timeout berbasis tick.</li>
    <li>Pemulihan terukur: catat jumlah error, kirim 9 pulsa clock manual (bus recovery I2C), atau reset periferal tanpa mengganggu tugas kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bounded wait: penantian yang dijamin berakhir dalam waktu T_timeout. Bus hang: kegagalan fisik atau protokol yang menahan status sibuk tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu transaksi normal T_norm (mis. 40 bit / 100 kHz = 400 µs). 2. Tetapkan T_timeout = 3× sampai 5× T_norm (mis. 2 ms). 3. Kembalikan kode error dan pulihkan periferal bila lewat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembacaan 4 byte I2C pada 400 kHz memerlukan ~90 µs; dengan timeout 1 ms, sistem aman mendeteksi sensor lepas dalam 1 ms tanpa memblokir lama. Latihan: mengapa while(I2C_BUSY) berbahaya dalam produk akhir? Jawab: kabel lepas atau EMI dapat mengunci mikrokontroler selamanya sampai daya diputus.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13C: desain ketahanan waktu driver; protokol komunikasi internal CAN/LIN dikaji khusus pada Buku 53.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 13A–13B; melindungi sistem dari sumber blocking B_i tak terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perangkat keras periferal tidak mungkin macet sehingga meniadakan pengecekan timeout di kode produksi. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Penanganan error framing, parity, dan overrun secara deterministik</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara mengelola bendera kesalahan perangkat keras agar kondisi jalur bising tidak menyebabkan macet atau crash. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13D, pembaca dapat merancang penangan error komunikasi terukur yang tetap menjaga keberlangsungan ISR utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga error serial utama: Overrun Error (ORE), Framing Error (FE), dan Parity/Noise Error (PE/NE).</li>
    <li>Pembersihan flag error wajib mengikuti urutan perangkat keras agar ISR tidak terjebak dalam loop pemanggilan ulang tanpa akhir.</li>
    <li>Menghitung statistik error (err_count) untuk diagnostik kesehatan kabel di lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ORE: byte baru datang menimpa byte lama yang belum sempat dibaca CPU. FE: bit stop tidak terbaca pada posisi diharapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Di dalam ISR, periksa flag error terlebih dahulu. 2. Bersihkan flag sesuai prosedur referensi manual, buang byte rusak, dan naikkan counter diagnostik. 3. Hindari mencatat teks log dari dalam ISR error.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila kabel serial terkena lonjakan EMI, terjadi 5 framing error beruntun; penangan membuang 5 byte tersebut dan menaikkan fe_count sebesar 5 tanpa membekukan sistem. Latihan: apa akibat jika bit ORE tidak pernah dibersihkan pada banyak periferal UART? Jawab: penerima UART berhenti mengangkat flag RX atau terus memicu interrupt storm.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13D: manajemen error komunikasi dasar; skema koreksi error Reed-Solomon/CRC lanjut di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4A (mitigasi storm) pada konteks bus serial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan interupsi error dengan hanya mengaktifkan bit RXNE tanpa membersihkan flag ORE/FE saat terjadi noise. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>E. Anggaran waktu sistem multi-periferal komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh beban ISR komunikasi ke dalam tabel RTA bersama tugas kendali mesin. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13E, pembaca dapat mengecek apakah komunikasi berkecepatan penuh masih menyisakan waktu cukup bagi loop kendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan prioritas komunikasi selalu di bawah loop kendali kritis dan sinyal keselamatan.</li>
    <li>Menghitung skenario terburuk: seluruh jalur komunikasi tiba serentak pada baud rate puncak.</li>
    <li>Menambah ukuran FIFO atau mengalihkan ke DMA ketika RTA menunjukkan komunikasi menyedot &gt;25% anggaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Worst-case communication load: U_comm_max = Σ (f_byte_max,k × C_isr,k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung f_byte_max tiap saluran komunikasi. 2. Masukkan seluruh ISR komunikasi ke model RTA (Bab 9). 3. Verifikasi tugas terendah dan tugas kendali utama tetap memiliki slack positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: UART 115.200 bps (11.520 byte/dtk × 2 µs = 2,3%) + SPI 10 kHz transaksi (5 µs = 5,0%) = 7,3% beban CPU puncak. Latihan: bila UART dinaikkan ke 921.600 bps (92.160 byte/dtk × 2 µs), berapa bebannya? Jawab: 18,4% — jauh lebih aman bila dipindah ke DMA.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13E: penganggaran beban komunikasi CPU tunggal; kapasitas bandwidth bus jaringan CAN berada di Buku 53.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; menjadi pengantar menuju studi kasus penuh di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kendali motor hanya saat komunikasi serial sedang diam lalu terkejut ketika mesin bergetar saat telemetry aktif. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus Terpadu: Sistem Kendali dengan Deadline Ketat</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyatukan seluruh konsep Bab 1–13 melalui analisis langkah demi langkah satu sistem kendali nyata dengan empat tugas/ISR berdeadline ketat.</p>
  <details>
  <summary><h3>A. Spesifikasi sistem target: aktuator, sensor, dan komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan kebutuhan fungsional dan kendala waktu nyata dari sebuah pengontrol aktuator mekatronika berbasis Cortex-M4. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14A, pembaca dapat memetakan spesifikasi mesin nyata menjadi tabel parameter (C_i, T_i, D_i, B_i, J_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar 4 beban utama: τ_1 Proteksi Arus (sporadik T_min=0,5 ms, D=0,1 ms, C=0,04 ms), τ_2 Loop Kendali Motor (T=1 ms, D=1 ms, C=0,25 ms), τ_3 Encoder &amp; Odometri (T=2 ms, D=2 ms, C=0,30 ms), τ_4 Komunikasi &amp; Telemetri (T=5 ms, D=5 ms, C=0,90 ms).</li>
    <li>Asumsi overhead entry/exit terukur = 0,01 ms per tugas; blocking global maksimum B_i = 0,02 ms; jitter rilis J_i = 0,01 ms.</li>
    <li>Penetapan batas keamanan slack minimal 15% dari D_i.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel spesifikasi sistem: rangkuman lengkap parameter deterministik seluruh tugas sebelum dilakukan uji matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan T_i dan D_i dari persyaratan fisika/keselamatan. 2. Ukur atau estimasikan C_i terburuk di perangkat keras (termasuk overhead). 3. Catat B_i dan J_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ_1 memiliki periode jarak minimum 0,5 ms tetapi tenggatnya hanya 0,1 ms (100 µs) agar MOSFET tidak terbakar saat hubung singkat. Latihan: mengapa uji utilisasi Liu &amp; Layland tidak langsung sah pada himpunan ini? Jawab: karena τ_1 memiliki D_1 &lt; T_1 serta ada B_i dan J_i non-nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14A: kasus studi pendidikan berbasis angka realistis Cortex-M4; bukan desain produk komersial bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh konsep teori Bab 1–13 dalam satu simulasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan blocking/jitter saat menyusun tabel spesifikasi awal. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>B. Penetapan prioritas DMS dan uji utilisasi awal</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan prioritas berdasarkan tenggat D_i terkecil dan mengevaluasi ruang kapasitas CPU yang tersedia. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14B, pembaca dapat menetapkan prioritas NVIC dan menilai apakah beban total berada di zona aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan DMS (berdasarkan D_i naik): τ_1 (0,1 ms, P0), τ_2 (1 ms, P1), τ_3 (2 ms, P2), τ_4 (5 ms, P3).</li>
    <li>Perhitungan utilisasi (termasuk overhead 0,01 ms pada tiap C_eff): U_1 = 0,05/0,5 = 0,10; U_2 = 0,26/1 = 0,26; U_3 = 0,31/2 = 0,155; U_4 = 0,91/5 = 0,182.</li>
    <li>Total utilisasi U_total = 0,697 (69,7%) → masih ada headroom 30,3%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C_eff = C_i + C_ovh. U_total = Σ (C_eff,i / T_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan berdasarkan D_i naik untuk menentukan prioritas NVIC. 2. Hitung U_total sebagai pemeriksaan kewarasan pertama (wajib &lt; 100%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski U_total = 69,7% terlihat ringan, τ_1 punya D_1 = 0,1 ms yang sangat sempit sehingga wajib diperiksa lewat RTA eksak. Latihan: jika kita memakai C_1 tanpa overhead (0,04 ms), berapa selisih U_1 dibanding dengan overhead (0,05 ms)? Jawab: 0,10 − 0,08 = 0,02 (2% beban CPU tersembunyi).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14B: langkah skrining awal; kelulusan akhir ditetapkan pada 14C.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14A; langsung diverifikasi oleh iterasi RTA di 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di angka utilisasi 69,7% dan mengira sistem otomatis lulus tanpa memeriksa D_1 = 0,1 ms. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>C. Eksekusi RTA eksak untuk seluruh 4 tugas</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan iterasi titik tetap secara transparan dengan memasukkan blocking B_i = 0,02 ms dan jitter J_i = 0,01 ms. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat memverifikasi setiap iterasi RTA dan menghitung nilai slack S_i masing-masing tugas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>τ_1 (P0, D=0,10): W_1 = 0,05 + 0,02 = 0,07 ms; R_1 = 0,07 + 0,01 = 0,08 ms &lt;= 0,10 ms (S_1 = +0,02 ms, LULUS).</li>
    <li>τ_2 (P1, D=1,00): W^(0) = 0,28; W^(1) = 0,28 + ceil(0,29/0,5)×0,05 = 0,33; W^(2) = 0,33 (konvergen); R_2 = 0,34 ms &lt;= 1,00 ms (S_2 = +0,66 ms, LULUS).</li>
    <li>τ_3 (P2, D=2,00): W^(0) = 0,33; W^(1) = 0,33 + 0,05 + 0,26 = 0,64; W^(2) = 0,33 + 0,10 + 0,26 = 0,69; W^(3) = 0,69; R_3 = 0,70 ms &lt;= 2,00 ms (S_3 = +1,30 ms, LULUS).</li>
    <li>τ_4 (P3, D=5,00): W^(0) = 0,93; W^(1) = 0,93 + 0,10 + 0,26 + 0,31 = 1,60; W^(2) = 0,93 + 0,20 + 0,52 + 0,31 = 1,96; W^(3) = 0,93 + 0,20 + 0,52 + 0,31 = 1,96 (konvergen); R_4 = 1,97 ms &lt;= 5,00 ms (S_4 = +3,03 ms, LULUS).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi RTA: titik ketika W_i^(k+1) sama persis dengan W_i^(k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R_i per level prioritas dari P0 ke P3. 2. Pastikan pembilang ceil menggunakan (W + J_j). 3. Tambahkan J_i di akhir untuk mendapatkan R_i dan bandingkan dengan D_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pengecekan konvergensi τ_4 di W=1,96: ceil((1,96+0,01)/0,5)=ceil(3,94)=4 (×0,05=0,20); ceil(1,97/1)=2 (×0,26=0,52); ceil(1,97/2)=1 (×0,31=0,31); total 0,93+0,20+0,52+0,31=1,96 ms (konvergen!). Latihan: hitung nilai R_4 dan slack S_4! Jawab: R_4 = 1,96 + 0,01 = 1,97 ms; S_4 = 5,00 − 1,97 = +3,03 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14C: perhitungan aritmetika deterministik berdasarkan angka input 14A.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kelayakan sistem dari spesifikasi 14A–14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu iterasi tambahan saat W melonjak melintasi batas periode T_j sehingga R_4 tampak lebih kecil dari kenyataan. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>D. Uji kepekaan: skenario penambahan fitur dan margin gagal</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa besar lonjakan beban (mis. penambahan fitur logging) atau blocking baru yang dapat mematahkan deadline τ_1 dan τ_4. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14D, pembaca dapat menentukan titik patah (breaking point) sistem dan menyarankan mitigasi preventif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik patah τ_1: karena S_1 = 0,02 ms (20%), jika blocking global naik dari 0,02 ms ke 0,05 ms maka R_1 = 0,11 ms &gt; 0,10 ms (GAGAL).</li>
    <li>Pencegahan: jadikan τ_1 sebagai zero-latency interrupt menggunakan BASEPRI sehingga B_1 mendekati 0 ms.</li>
    <li>Dengan B_1 = 0 ms, R_1 turun menjadi 0,06 ms (margin 40%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Breaking point: batas perubahan parameter terkecil yang membuat minimal satu tugas melanggar S_i &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokus pada tugas ber-margin persentase terkecil (τ_1 = 20%). 2. Uji kenaikan B_i atau C_i secara bertahap. 3. Terapkan mitigasi (BASEPRI/DMA) untuk mengangkat margin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti PRIMASK menjadi BASEPRI pada tugas P2–P3 memangkas B_1 dari 20 µs menjadi 0 µs dan menaikkan slack τ_1 dua kali lipat. Latihan: bila τ_1 dipindahkan ke prioritas 0 tanpa pernah diblokir BASEPRI, berapa R_1 barunya? Jawab: 0,05 + 0 + 0,01 = 0,06 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14D: analisis sensitivitas lokal satu parameter pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ilmu Bab 2E ke studi kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sistem kuat hanya karena τ_4 punya slack besar (+3,03 ms), padahal τ_1 hanya berjarak 20 µs dari kegagalan. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>E. Rencana validasi perangkat keras untuk menutup studi kasus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah pengujian akhir di papan prototipe untuk membuktikan prediksi RTA cocok dengan sinyal fisik. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14E, pembaca dapat menyusun protokol uji penerimaan (acceptance test) berbasis osiloskop dan DWT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suntikkan pulsa uji serentak (critical instant buatan) pada semua saluran IRQ dan ukur R_max masing-masing.</li>
    <li>Pastikan nilai terukur di lapangan lebih kecil atau sama dengan nilai teoretis RTA (toleransi margin 15%).</li>
    <li>Dokumentasikan hasil uji sebagai baseline sebelum perubahan firmware berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acceptance test: pengujian terukur pada kondisi beban puncak untuk menyetujui kesiapan waktu nyata sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan pencacah DWT-&gt;CYCCNT pada keempat ISR. 2. Rekam 100.000 siklus saat sistem penuh beban komunikasi + motor. 3. Bandingkan R_measured_max terhadap R_RTA dan D_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kriteria lulus: R_1_meas &lt;= 0,06 ms, R_2_meas &lt;= 0,34 ms, R_3_meas &lt;= 0,70 ms, R_4_meas &lt;= 1,97 ms dengan 0 kejadian deadline miss. Latihan: apa tindakan pertama jika R_2_meas = 0,48 ms (&gt; prediksi 0,34 ms)? Jawab: audit ulang apakah C_2 terukur melebihi 0,25 ms atau terdapat DMA contention/wait state tersembunyi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14E: protokol validasi tingkat laboratorium; sertifikasi keselamatan resmi memerlukan uji tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; menyiapkan pembahasan topik lanjutan dan mitigasi salah tafsir di Bab 15–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan studi kasus selesai tanpa membandingkan angka prediksi model kertas dengan pengukuran fisik osiloskop. (Yiu, 2016).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Pola Salah Tafsir Lazim dalam Sistem Interupsi &amp; Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membongkar lima mitos industri yang paling sering menyebabkan bug laten dan kegagalan deadline di proyek tertanam.</p>
  <details>
  <summary><h3>A. Mitos 1: 'CPU lebih cepat otomatis menyelesaikan masalah real-time'</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mengganti clock 48 MHz ke 480 MHz tidak memperbaiki cacat struktural seperti blocking tak terbatas atau race condition. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15A, pembaca dapat membedakan masalah kapasitas (CPU lambat) dari masalah determinisme (blocking/jitter).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempercepat clock memang memangkas C_i komputasi, namun tidak memotong waktu tunggu I/O blocking atau wait state periferal lambat.</li>
    <li>Race condition justru dapat muncul lebih sering pada CPU lebih cepat akibat perubahan waktu relatif.</li>
    <li>Peningkatan clock membawa biaya konsumsi daya, panas, dan kebutuhan wait state memori yang lebih besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinism defect: cacat yang menyebabkan variansi waktu respons tinggi terlepas dari kecepatan clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah keterlambatan didominasi C_i murni (layak dipercepat clock) atau B_i/I/O blocking (harus diperbaiki arsitektur).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: driver sensor I2C yang menunggu respons 2 ms tetap menahan loop selama 2 ms baik pada CPU 48 MHz maupun 480 MHz. Latihan: sebutkan dampak negatif tak terduga saat menaikkan clock 4× tanpa perlu! Jawab: daya melonjak, EMI meningkat, dan wait state Flash bertambah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15A: evaluasi konseptual arsitektur; bukan perbandingan spesifikasi produk chip tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang prinsip 1A dan 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli mikrokontroler termahal begitu terjadi miss deadline pertama tanpa mengidentifikasi akar penyebab. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Mitos 2: 'Real-time berarti harus selesai secepat mungkin'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham umum antara latensi sangat pendek dan ketepatan memenuhi tenggat (predictability). (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15B, pembaca dapat menilai rancangan berdasarkan kepatuhan terhadap deadline dan margin jitter, bukan sekadar angka rata-rata terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem real-time mengutamakan kepastian selalu selesai sebelum D_i, bukan rekor tercepat saat sistem sedang sepi.</li>
    <li>Sistem 10 µs rata-rata dengan pencilan 5 ms jauh lebih buruk untuk kendali 1 ms dibanding sistem 400 µs konstan tanpa pencilan.</li>
    <li>Menurunkan variansi lebih bernilai daripada mengejar rata-rata mikrodetik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Predictability: keterjaminan perilaku waktu respons selalu berada dalam batas sempit [R_min, R_max] &lt;= D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan metrik R_max (terburuk) dan jitter terhadap D_i, bukan rata-rata R_avg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem A (rata-rata 50 µs, max 1.200 µs) GAGAL memenuhi D = 1 ms; sistem B (rata-rata 500 µs, max 650 µs) LULUS 100%. Latihan: sistem mana yang lebih layak dipilih untuk kontrol katup mesin? Jawab: Sistem B.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15B: klarifikasi terminologi rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat diskusi jitter pada Bab 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memamerkan benchmark rata-rata mikrodetik di presentasi desain sambil menyembunyikan lonjakan maksimum. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>C. Mitos 3: 'Kata kunci volatile membuat variabel otomatis thread/ISR-safe'</h3></summary>
  <p><strong>Catatan:</strong> Menghancurkan salah satu kekeliruan pemrograman C tertanam yang paling berbahaya dan sering muncul. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat menjelaskan secara tepat apa yang dilakukan dan tidak dilakukan oleh kualifikasi volatile.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>volatile hanya memberi tahu kompiler: jangan cache nilai di register dan jangan hapus akses baca/tulis.</li>
    <li>volatile TIDAK menjamin atomicity (operasi 64-bit di CPU 32-bit atau x++ tetap dapat terpotong).</li>
    <li>volatile TIDAK menjamin urutan akses memori lintas instruksi CPU modern (butuh barrier __DMB() bila ada DMA/reordering).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimization barrier vs atomicity: volatile mencegah optimasi kompiler, bukan mencegah interupsi memotong instruksi di tengah jalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetap pakai volatile untuk variabel bersama ISR. 2. Tambahkan critical section atau instruksi atomik untuk setiap akses multi-kata atau operasi read-modify-write.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volatile uint32_t cnt; cnt++; masih bisa kehilangan hitungan bila ISR juga memodifikasi cnt. Latihan: apa perbaikan paling aman jika main loop ingin membaca lalu mereset cnt? Jawab: simpan nilai ke lokal dan set cnt = 0 di dalam critical section singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15C: perilaku standar C untuk sistem tertanam CPU tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pembahasan 1F dan 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus blok penguncian PRIMASK/BASEPRI dengan alasan sudah memakai volatile. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Mitos 4: 'Utilisasi di atas 69,3% pasti melanggar deadline'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan penyalahgunaan rumus batas Liu &amp; Layland sebagai syarat perlu padahal hanya merupakan syarat cukup. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15D, pembaca dapat mendemonstrasikan kasus sistem 90%–100% yang tetap layak dengan RMS harmonik maupun EDF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>69,3% adalah batas bawah paling pesimis untuk n tak terhingga dan rasio periode sembarang.</li>
    <li>Dengan himpunan harmonik, RMS mencapai 100% tanpa melanggar satu deadline pun.</li>
    <li>Bahkan pada periode non-harmonik, uji hiperbolik dan RTA sering meluluskan sistem pada 80%–90%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sufficient condition: lulus berarti pasti aman; gagal berarti belum tentu gagal, perlu uji lebih tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan menolak desain saat 69,3% &lt; U &lt;= 100%. 2. Lakukan uji hiperbolik (8D) lalu RTA eksak (Bab 9). 3. Hanya bila RTA gagal, simpulkan jadwal tak layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tugas (1,2) dan (2,4) memiliki U = 50% + 50% = 100% dan tetap lulus bersih di RMS karena harmonik. Latihan: apakah syarat cukup gagal berarti sistem pasti rusak? Jawab: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15D: klarifikasi batas teoretis RMS/EDF.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 8B–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan biaya mikrokontroler hanya untuk menjaga beban CPU di bawah 69% tanpa mengecek apakah periode sudah harmonik. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>E. Mitos 5: 'Satu RTOS otomatis menyelesaikan semua masalah interupsi'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas tanggung jawab RTOS agar pembaca siap melangkah ke Buku 64 dengan ekspektasi realistis. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15E, pembaca dapat menyebutkan masalah perangkat keras mana yang tetap harus diselesaikan oleh insinyur bahkan ketika memakai RTOS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interupsi perangkat keras (NVIC) selalu berada di atas scheduler RTOS: ISR yang buruk tetap menghancurkan determinisme RTOS.</li>
    <li>DMA contention, bus stall, interrupt storm, dan wait state Flash tetap ada di bawah RTOS.</li>
    <li>RTOS hanya menambah alat orkestrasi task (queue, mutex, semaphore) — bukan memperbaiki driver ISR yang lambat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Layer separation: kernel RTOS berjalan di atas mekanisme pengecualian perangkat keras (SVCall, PendSV, SysTick).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh ISR perangkat keras tetap ramping, bebas blocking, dan lulus RTA sebelum dipasangkan dengan RTOS. 2. Teruskan pendalaman sinkronisasi task ke Buku 64.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memanggil HAL_Delay() atau loop blocking 5 ms di dalam ISR pada proyek FreeRTOS tetap membuat seluruh sistem FreeRTOS membeku. Latihan: sebutkan satu hal yang tetap wajib dirancang dengan disiplin Buku 63 meski sudah memakai RTOS! Jawab: batasan panjang ISR, prioritas NVIC (BASEPRI), dan penanggulangan interrupt storm.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15E: batas konseptual antara Buku 63 dan Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penutup mitos dengan transisi menuju Buku 64.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap migrasi ke FreeRTOS akan secara ajaib menyembuhkan bug overrun UART atau sensor bising. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Desain Deterministik, Watchdog, dan Strategi Pemulihan</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membahas pertahanan lapis kedua ketika kegagalan waktu tetap terjadi di lapangan: watchdog timer independen, fault handler diagnostik, dan mode aman (safe state).</p>
  <details>
  <summary><h3>A. Window watchdog (WWDG) vs independent watchdog (IWDG)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme pengawas perangkat keras yang mendeteksi sistem hang maupun eksekusi terlalu cepat akibat runaway loop. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16A, pembaca dapat memilih dan menghitung jendela refresh watchdog yang aman untuk sistem kendali kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IWDG menggunakan osilator RC internal terpisah sehingga tetap aktif meski clock utama mati.</li>
    <li>WWDG mewajibkan refresh hanya di dalam jendela waktu [T_min, T_max]: terlalu lambat (hang) atau terlalu cepat (loop rusak) keduanya memicu reset.</li>
    <li>Aturan emas: jangan pernah me-refresh watchdog di dalam ISR timer agar main loop yang mati tetap terdeteksi!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IWDG: Independent Watchdog. WWDG: Window Watchdog dengan batas bawah dan atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan siklus sehat penuh main loop (T_loop_min sampai T_loop_max). 2. Tetapkan jendela WWDG mencakup [T_loop_min, T_loop_max × margin]. 3. Refresh hanya setelah seluruh tugas penting melaporkan status sehat (heartbeat flag).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika loop utama berdurasi 8–12 ms, atur WWDG dengan jendela 6 ms sampai 20 ms. Latihan: mengapa menaruh IWDG_Refresh() di dalam SysTick_Handler sangat berbahaya? Jawab: karena bila main loop macet akibat deadlock, SysTick tetap berjalan dan terus memberi makan watchdog sehingga sistem tak pernah pulih.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16A: mekanisme reset lokal; skema redundansi perangkat keras ganda berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ketahanan waktu nyata dari Bab 13C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel timeout watchdog terlalu panjang (mis. 30 detik) untuk mesin aktuator yang berbahaya dalam 50 ms. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Memahami HardFault dan penangkapan jejak kecelakaan (crash dump)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah dasar menangkap isi register stack frame saat pengecualian kesalahan fatal terjadi. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16B, pembaca dapat mengidentifikasi PC (Program Counter) penyebab crash dari stack frame Cortex-M.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum HardFault: dereference pointer NULL/tidak valid, akses memori tak selaras, pembagian nol, atau stack overflow.</li>
    <li>Saat HardFault masuk, CPU sudah otomatis menumpuk R0–R3, R12, LR, PC, dan xPSR.</li>
    <li>Menyimpan alamat PC/LR terakhir ke RAM no-init (bertahan melewati reset) untuk diagnostik pasca-kejadian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HardFault: pengecualian kesalahan perangkat keras/akses memori fatal pada Cortex-M. CFSR: Configurable Fault Status Register yang merinci jenis kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek bit LR untuk memilih stack MSP atau PSP. 2. Ekstrak nilai PC pada offset +24 byte dari pointer stack. 3. Cocokkan alamat PC dengan berkas .map/.elf untuk menemukan baris kode penyebab.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika crash dump mencatat PC = 0x080034A2, jalankan addr2line pada berkas .elf untuk mengetahui fungsi persis yang rusak. Latihan: mengapa log crash tidak boleh dikirim lewat UART blocking dari HardFault_Handler jika penyebab crash adalah bus macet? Jawab: lebih aman disimpan ke memori no-init lalu dilaporkan setelah reboot.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16B: pengantar fault capture tingkat arsitektur; alat debug SWD dibahas rinci di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pemulihan sistem dari 16A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan HardFault_Handler berupa loop kosong while(1) pada produk lapangan tanpa reset atau perekaman lokasi. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Pemulihan terkendali menuju safe state sebelum reset</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan pengamanan keluaran aktuator ketika anomali waktu atau kesalahan fatal terdeteksi. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat mendefinisikan keadaan aman (safe state) untuk tiga jenis aktuator mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Safe state: mematikan daya pemanas, memutus sinyal PWM motor, menutup katup pneumatik pegas-balik.</li>
    <li>Prioritas perangkat keras: fitur Break Input pada timer PWM mematikan keluaran transistor langsung tanpa menunggu eksekusi CPU.</li>
    <li>Mencatat alasan reset (watchdog, brown-out, software fault) untuk audit pemeliharaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Safe state: konfigurasi keluaran fisik berisiko terendah saat sistem kendali gagal. Hardware Break: sinyal pemutus PWM instan di level silikon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh aktuator berbahaya. 2. Tentukan keadaan listrik aman (LOW/HIGH/Hi-Z). 3. Pastikan pull-down/pull-up fisik menahan keadaan aman bahkan selama CPU sedang reset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: driver gate MOSFET selalu diberi resistor pull-down eksternal 10 kΩ agar motor mati saat pin mikrokontroler mengambang (Hi-Z) di tengah proses reset. Latihan: apakah aman hanya mengandalkan kode GPIO_Reset() di dalam watchdog handler? Jawab: Tidak, perangkat keras eksternal wajib tetap aman saat daya turun atau CPU hang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16C: prinsip keselamatan fungsional dasar; bukan sertifikasi penuh IEC 61508 SIL.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keselamatan perangkat lunak dengan perangkat keras mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghiraukan kondisi mengambang (floating) pin aktuator selama fase reset 10–50 ms setelah watchdog aktif. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan diagnostik ringan tanpa merusak determinisme</h3></summary>
  <p><strong>Catatan:</strong> Merancang pencatat telemetri kesalahan dan statistik waktu eksekusi berbiaya nanosekon agar aman dibiarkan aktif di produksi. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16D, pembaca dapat membuat struktur counter diagnostik tetap yang dapat dibaca ulang tanpa menghentikan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari teks format: cukup simpan struct angka biner (max_isr_cycles, missed_deadlines, err_count).</li>
    <li>Pembaruan satu kali tulis atomik if (dt &gt; max_dt) max_dt = dt hanya memakan beberapa siklus.</li>
    <li>Pengiriman statistik secara periodik pada prioritas terendah ketika CPU santai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Telemetry counter: struktur data biner berukuran tetap untuk memantau kesehatan waktu nyata secara kontinu di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat metrik kunci (min/max durasi ISR, puncak isi ring buffer, jumlah timeout). 2. Perbarui secara non-blocking. 3. Baca melalui perintah diagnostik lambat saat inspeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencatat max_buffer_depth pada ring buffer UART mengungkap bahwa dari 64 slot, pemakaian puncak hanya 18 slot (margin aman 72%). Latihan: mengapa mencatat timestamp 32-bit kejadian error lebih hemat daripada menyimpan string pesan error? Jawab: hanya 4 byte per kejadian dibanding puluhan byte + bebas sprintf.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16D: diagnostik lokal di memori mikrokontroler; integrasi dashboard cloud/MES dibahas di Buku 55.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip 1D dan 4E dalam lingkungan produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan printf debug langsung di jalur produksi lalu mematikan beberapa bagian karena membuat sistem lambat. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan waktu-nyata sebelum rilis firmware</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 8 butir audit akhir sebelum firmware kendali berbasis interupsi dipindahkan ke pengujian lapangan. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16E, pembaca dapat mengaudit kesiapan sebuah proyek firmware bare-metal secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh ISR pendek, bebas blocking/delay, bebas malloc/printf, dan flag pending dibersihkan benar.</li>
    <li>Variabel bersama memakai volatile + perlindungan critical section/SPSC yang aman nesting.</li>
    <li>Batas prioritas NVIC terurut sesuai DMS/RMS dan seluruh tugas lulus uji RTA eksak beserta B_i dan J_i.</li>
    <li>Uji beban puncak (GPIO/DWT) mengonfirmasi R_measured_max &lt;= R_RTA, stack high-water mark &lt; 75%, dan watchdog + safe state terverifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-release checklist: gerbang kendali mutu deterministik sebelum deployment perangkat tertanam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Centang setiap butir berdasarkan bukti pengujian nyata (bukan asumsi). 2. Tahan rilis bila ada satu butir gagal pada tugas hard real-time.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek ditahan rilisnya karena hasil high-water mark stack mencapai 94% saat simulasi komunikasi penuh. Latihan: sebutkan dua bukti fisik wajib sebelum menandai checklist lulus! Jawab: tangkapan R_max dari osiloskop/DWT pada beban puncak dan laporan pemakaian stack maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16E: checklist disiplin waktu nyata; tidak mencakup uji sertifikasi EMC/lingkungan fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–16; menjadi pijakan bagi topik peralihan ke sistem lebih besar di Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kompilasi bebas error sudah cukup untuk merilis firmware kendali mesin ke lapangan. (MISRA, 2023).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Sejarah dan Evolusi Teori Penjadwalan Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab 17 meninjau tonggak sejarah dari paper Liu &amp; Layland (1973), Response Time Analysis (1986), hingga perkembangan NVIC modern pada mikrokontroler masa kini.</p>
  <details>
  <summary><h3>A. Tonggak Liu &amp; Layland (1973): lahirnya RMS dan EDF</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri latar belakang kontrol wahana antariksa dan komputer proses yang melahirkan dasar matematika sistem waktu nyata. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17A, pembaca dapat menjelaskan masalah rekayasa apa yang mendorong lahirnya teori RMS dan EDF serta kontribusi utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konteks 1973: komputer kendali tunggal memantau antena pelacak satelit dan sistem industri berbiaya sangat tinggi.</li>
    <li>Terobosan: pembuktian matematis batas utilisasi 69,3% (RMS) dan optimalitas 100% (EDF).</li>
    <li>Warisan abadi: lebih dari lima dekade kemudian, model (C, T, D) masih menjadi standar industri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konteks historis: peralihan dari desain jadwal manual ad-hoc menuju teori kelayakan berbasis pembuktian matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami keterbatasan asumsi asli (1973) terhadap kompleksitas sistem modern. 2. Gunakan teori ini sebagai pondasi yang kemudian diperkaya oleh Joseph-Pandya (1986) dan protokol blocking.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: algoritma pelacakan antena satelit memerlukan jaminan bahwa pemrosesan sinyal tak pernah tertinggal satu periode pun. Latihan: sebutkan 2 algoritma utama yang lahir dari makalah Liu &amp; Layland (1973)! Jawab: Rate-Monotonic Scheduling (RMS) dan Earliest Deadline First (EDF).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17A: tinjauan sejarah konseptual; pembuktian teknis telah disajikan pada Bab 8 dan 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan rumus Bab 8–10 dalam konteks sejarah keilmuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus tahun 1973 sudah usang padahal justru merupakan fondasi inti seluruh analisis real-time modern. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>B. Perkembangan RTA (Joseph &amp; Pandya, 1986) dan DMS</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bagaimana keterbatasan uji utilisasi 69,3% dan asumsi D_i = T_i diselesaikan oleh rekurensi titik tetap. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17B, pembaca dapat menelusuri evolusi dari batas utilisasi pesimis ke perhitungan waktu respons eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran dari pertanyaan 'berapa persen CPU terpakai?' menuju 'berapa milisekon waktu respons terburuk tiap tugas?'.</li>
    <li>Penambahan suku blocking, jitter, dan overhead menjadikan teori dapat dipakai langsung di industri nyata.</li>
    <li>Penerapan luas pada sistem aviasi, otomotif (AUTOSAR/OSEK), dan jaringan CAN.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RTA (1986): perluasan analisis dari batas cukup menjadi syarat perlu dan cukup untuk fixed-priority.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan alur kerja historis: uji kasar (1973) -&gt; uji eksak (1986) -&gt; ekstensi jaringan CAN &amp; multi-core (1990an–2000an).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: analisis RTA kemudian diadaptasi untuk menghitung waktu respons pesan berprioritas pada bus CAN (kaitan ke Buku 53). Latihan: mengapa RTA lebih fleksibel daripada batas Liu &amp; Layland? Jawab: karena dapat memodelkan D_i &lt; T_i, blocking B_i, dan jitter J_i.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17B: tinjauan evolusi konsep tanpa penurunan bukti lengkap aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17A; mengantar ke evolusi perangkat keras di 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan relevansi sejarah RTA terhadap standar komunikasi industri masa kini. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>C. Evolusi perangkat keras: dari PIC/8051 ke NVIC Arm Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penanganan interupsi pada mikrokontroler klasik non-vektor dengan akselerasi perangkat keras NVIC modern. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat mengapresiasi fitur perangkat keras modern (stacking otomatis, tail-chaining, BASEPRI) yang memangkas latency.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Era klasik (8051/AVR awal): perangkat lunak harus menulis prolog panjang untuk menyelamatkan register dan memeriksa bit sumber interupsi secara berurutan.</li>
    <li>Era modern (Arm Cortex-M3/M4): penyimpanan konteks otomatis, vectored interrupt penuh, tail-chaining 6 siklus, dan late-arriving.</li>
    <li>Hasil: latency turun drastis dan konsistensi determinisme meningkat tanpa kode assembly manual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hardware context saving: pemindahan register otomatis ke stack oleh logika silikon saat interupsi diterima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jumlah baris kode assembly prolog/epilog yang dulu dibutuhkan vs handler fungsi C biasa pada Cortex-M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Cortex-M, fungsi ISR biasa dalam bahasa C langsung dapat dipetakan ke tabel vektor tanpa kata kunci __interrupt khusus atau prolog assembly rumit. Latihan: sebutkan 2 fitur NVIC Cortex-M yang secara khusus mempercepat interupsi beruntun! Jawab: tail-chaining dan late-arriving.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17C: perbandingan garis besar arsitektur; tidak membahas pemrograman assembly 8051 secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan sejarah perangkat keras dengan metrik Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis wrapper assembly penyimpanan register manual di Cortex-M karena terbawa kebiasaan dari mikrokontroler lama. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran ke standar keselamatan kode (MISRA C) dan analisis statis</h3></summary>
  <p><strong>Catatan:</strong> Menceritakan bagaimana insiden perangkat lunak kritis mendorong lahirnya pedoman pengkodean formal untuk sistem tertanam. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17D, pembaca dapat mengaitkan aturan teknis penulisan ISR (Bab 1F &amp; 5) dengan evolusi standar industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lahirnya MISRA C (edisi 1998, 2004, 2012, hingga 2023/2025) sebagai pedoman pengurangan perilaku tak terdefinisi di bahasa C.</li>
    <li>Integrasi alat analisis statis (static analyzer) untuk mendeteksi potensi race condition dan ketidaksesuaian tipe otomatis.</li>
    <li>Hubungan erat antara kode deterministik dan kepatuhan keselamatan fungsional (IEC 61508/ISO 26262).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Static analysis: pemeriksaan kode sumber otomatis tanpa mengeksekusinya untuk menemukan pelanggaran aturan dan bug potensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pelajari pemetaan aturan keamanan ISR dengan daftar periksa proyek Anda. 2. Gunakan compiler warning ketat (-Wall -Wextra -Werror) sebagai langkah awal sebelum analisis statis penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan MISRA melarang pemakaian alokasi memori dinamis (malloc) dan rekursi tak terbatas karena merusak kepastian WCET dan stack. Latihan: mengapa analisis statis tidak menggantikan pengujian DWT/osiloskop? Jawab: karena analisis statis tidak mengamati bus contention atau sinyal noise listrik fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17D: ringkasan peran historis standar; bukan salinan isi klausul MISRA berhak cipta.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konteks historis Bab 17 dengan disiplin praktik profesional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kepatuhan pada linter/MISRA otomatis menjamin sistem bebas dari miss deadline. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Tantangan modern: multi-core, IoT konektivitas, dan AI di tepi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti batas model prosesor tunggal ketika mikrokontroler berevolusi menjadi dual-core, memiliki radio Wi-Fi/BLE, atau menjalankan inferensi ML. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17E, pembaca dapat mengenali gangguan baru yang muncul pada chip IoT modern dan strategi isolasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan tumpukan radio (Wi-Fi/BLE) yang memakai interupsi berprioritas sangat tinggi secara berkala.</li>
    <li>Pemisahan inti (asymmetric multiprocessing): satu inti untuk tumpukan jaringan (non-deterministik), satu inti terdedikasi untuk kendali real-time keras.</li>
    <li>Beban inferensi tinyML berdurasi konstan yang dijadwalkan di lapisan bawah agar tidak memotong kendali aktuator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Core isolation: mendedikasikan satu inti CPU murni bagi tugas hard real-time untuk menjaga determinisme dari gangguan jaringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah tumpukan komunikasi nirkabel dapat menahan IRQ &gt; 100 µs. 2. Bila ya, pisahkan tugas hard real-time ke inti terpisah atau mikrokontroler pendamping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan komunikasi nirkabel intensif, loop PWM motor 20 kHz dijaga pada inti terdedikasi sehingga bebas lonjakan latency saat paket Wi-Fi tiba. Latihan: risiko apa yang terjadi bila tumpukan Wi-Fi berjalan di prioritas NVIC lebih tinggi dari loop kendali motor? Jawab: jitter besar dan potensi miss deadline kontrol motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17E: wawasan arsitektur tingkat tinggi; pemrograman dual-core spesifik dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka jembatan menuju sintesis &amp; pertanyaan terbuka di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan tumpukan jaringan berat ke dalam mikrokontroler tunggal yang sebelumnya sudah hampir penuh beban kendali. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Pertanyaan Terbuka, dan Transisi ke RTOS (Buku 64)</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menyatukan peta jalan keseluruhan Buku 63, mencatat batas penelitian terbuka dalam analisis real-time, dan menyiapkan transisi terstruktur ke Buku 64 (RTOS).</p>
  <details>
  <summary><h3>A. Sintesis alur kerja end-to-end: dari sensor fisik ke bukti schedulability</h3></summary>
  <p><strong>Catatan:</strong> Merangkum lima langkah berulang untuk merancang, mengimplementasikan, dan memverifikasi sistem interupsi real-time yang andal. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18A, pembaca dapat memaparkan ulang siklus penuh perancangan waktu nyata dalam satu alur kerja ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Klasifikasi tugas (hard/firm/soft) dan pemodelan (C, T, D).</li>
    <li>2. Pemilihan arsitektur I/O (polling, IRQ, atau DMA hibrida).</li>
    <li>3. Pengamanan memori bersama (volatile + critical section / SPSC).</li>
    <li>4. Penetapan prioritas DMS/RMS dan perhitungan RTA eksak.</li>
    <li>5. Pengukuran empiris beban puncak (GPIO/DWT) dan validasi stack + watchdog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Workflow iteratif: hasil pengukuran empiris di langkah 5 selalu diumpankan kembali untuk memperbarui nilai C_i, B_i, J_i di langkah 1 dan 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan 5 langkah berurutan. 2. Setiap kali terjadi penambahan fitur atau perubahan clock, ulangi minimal langkah 4 dan 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan filter FIR baru menaikkan C_2 sebesar 40 µs → wajib ulangi RTA dan cek ulang osiloskop sebelum merge. Latihan: langkah mana yang paling sering dilewati oleh pengembang pemula? Jawab: langkah 4 (RTA formal) dan langkah 5 (pengukuran beban puncak).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18A: sintesis buku; tidak menambah teorema baru.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–17 menjadi satu resep kerja praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup siklus desain setelah kode berjalan normal sekali tanpa menjalankan pengukuran ulang dan update RTA. (Bril dkk., 2006; merujuk Joseph &amp; Pandya, 1986).</p>
  </details>
  <details>
  <summary><h3>B. Pertanyaan terbuka: analisis WCET statis di prosesor modern</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kesulitan penelitian dalam memprediksi batas atas waktu eksekusi secara pasti pada arsitektur ber-cache, pipeline dalam, dan branch predictor. (Yiu, 2016).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18B, pembaca memahami mengapa pengukuran empiris disertai margin keselamatan masih dominan di industri selain prosesor aviasi khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompleksitas state mikroarsitektur membuat analisis statis (abstract interpretation) menjadi sangat pesimis atau sulit dilakukan.</li>
    <li>Munculnya pendekatan campuran: Probabilistic Timing Analysis (PTA) untuk mengestimasi probabilitas pelanggaran deadline sangat kecil.</li>
    <li>Kesenjangan antara akademisi (pembuktian ketat) dan industri (pengujian beban ekstrem + margin).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WCET statis: estimasi matematis batas atas tanpa menjalankan kode. pWCET: batas atas probabilistik dengan peluang pelampauan terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk mikrokontroler sederhana (tanpa cache/MMU kompleks), kombinasikan inspeksi siklus dengan pengukuran terdingin. 2. Untuk prosesor aplikasi kompleks, gunakan isolasi memori dan margin konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Cortex-M3 tanpa cache, variansi C_i sangat sempit (&lt;5%), sedangkan pada prosesor Linux multi-core variansi bisa mencapai ratusan kali lipat. Latihan: mengapa analisis statis WCET pada Cortex-M0 jauh lebih mudah daripada pada CPU desktop? Jawab: karena tidak ada cache kompleks, out-of-order execution, maupun prediksi cabang dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18B: pengenalan arah riset; bukan tutorial pemakaian alat WCET akademik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C dan Bab 17E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka waktu eksekusi rata-rata di prosesor aplikasi multi-core dapat diperlakukan sama pastinya seperti di Cortex-M. (Yiu, 2016).</p>
  </details>
  <details>
  <summary><h3>C. Pertanyaan terbuka: penjadwalan mixed-criticality dan multi-core</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tantangan menjaga sistem yang memuat tugas berderajat keselamatan tinggi dan tugas hiburan/jaringan pada satu chip multi-core. (Liu &amp; Layland, 1973).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca dapat mengenali mengapa teori klasik 1973 belum cukup langsung diterapkan pada chip multi-core modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada multi-core, anomali penjadwalan bisa terjadi (menambah core atau mempercepat satu tugas justru dapat membuat tugas lain lewat deadline).</li>
    <li>Mixed-criticality: mengelola anggaran waktu ganda (optimis untuk mode normal, pesimis untuk mode kritis).</li>
    <li>Interferensi bank memori bersama (DRAM/L2 cache) antar-core.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mixed-criticality system: sistem tunggal yang menjalankan tugas dengan tingkat keselamatan (SIL/ASIL) berbeda secara berdampingan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali apakah proyek Anda benar-benar butuh multi-core. 2. Jika ya, pisahkan tugas hard ke inti terisolasi (partitioned scheduling) dibanding global scheduling yang kompleks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memisahkan kontrol keselamatan motor pada Core 0 dan antarmuka jaringan/UI pada Core 1 menghindari sebagian besar interferensi penjadwalan lintas inti. Latihan: mengapa teorema optimalitas EDF 100% dari Bab 10B gugur pada sistem multi-core? Jawab: karena terdapat anomali penjadwalan lintas inti sehingga batas utilisasi turun drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18C: ringkasan konsep tantangan lanjutan di luar cakupan bare-metal tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 17E; memberi panduan arah belajar lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh rumus Bab 8–10 otomatis berlaku saat memindahkan firmware ke dua inti sekaligus. (Liu &amp; Layland, 1973).</p>
  </details>
  <details>
  <summary><h3>D. Sinyal kesiapan migrasi: kapan saatnya beralih ke RTOS</h3></summary>
  <p><strong>Catatan:</strong> Memberi kriteria objektif kapan superloop + ISR mulai rapuh dan proyek layak naik kelas ke RTOS (Buku 64). (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18D, pembaca dapat memutuskan secara rasional apakah sebuah proyek cukup memakai bare-metal atau memerlukan RTOS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda cukup bare-metal: &lt;= 4–5 periferal aktif, tanpa tumpukan jaringan kompleks, alur state machine sederhana.</li>
    <li>Tanda butuh RTOS: &gt; 6 tugas independen dengan laju beragam, kebutuhan tumpukan TCP/IP/Wi-Fi/UI sekaligus, perlunya isolasi stack &amp; sinkronisasi antar-task rapi.</li>
    <li>Pengorbanan migrasi ke RTOS: tambahan konsumsi RAM/Flash, overhead scheduler, dan kurva belajar sinkronisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Migration threshold: titik ketika biaya pemeliharaan superloop kompleks melampaui overhead penambahan RTOS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kompleksitas aplikasi saat ini dan proyeksi fitur 12 bulan ke depan. 2. Jika hanya menambah 1–2 ISR sederhana, tetap di bare-metal. 3. Jika beban komunikasi/UI berkembang pesat, rencanakan migrasi ke RTOS (Buku 64).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pengontrol katup presisi tunggal cukup memakai bare-metal selama bertahun-tahun; sebuah robot otonom dengan LiDAR, Wi-Fi, motor, dan LCD jauh lebih rapi di RTOS. Latihan: sebutkan 1 alasan mengapa RTOS tetap tidak menggantikan ilmu Buku 63! Jawab: karena seluruh interupsi perangkat keras (NVIC) tetap wajib dikelola dengan disiplin yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18D: panduan keputusan arsitektural tingkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 63 ke Buku 64 (RTOS dari Dalam).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai RTOS sejak hari pertama untuk tugas sederhana berkedip LED, atau sebaliknya memaksakan superloop raksasa 5.000 baris untuk robot jaringan. (Arm Limited, 2010).</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjutan ke Buku 64 (RTOS) dan Buku 65 (Papan &amp; Debug)</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 63 dengan peta bacaan terarah agar pembaca memahami sambungan utuh rumpun Sistem Tertanam dan Mikrokontroler. (Arm Limited, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18E, pembaca memiliki jalur belajar jelas untuk mengintegrasikan teori interupsi ini dengan RTOS serta praktik papan nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah ke Buku 64: memetakan ISR (Buku 63) ke konsep FromISR API, task state, scheduler preemptive, mutex, priority inheritance, dan software timer di FreeRTOS.</li>
    <li>Langkah ke Buku 65: menerapkan seluruh konsep ini di papan pengembangan nyata (STM32/ESP32), flashing, dan penelusuran bug melalui SWD/JTAG serta osiloskop.</li>
    <li>Penegasan kembali batas seri: jangan mencampur pembahasan API OS ke lapisan perangkat keras sebelum konsep dasarnya kokoh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seri terpadu: Buku 63 (interupsi &amp; teori waktu) → Buku 64 (orkestrasi OS) → Buku 65 (implementasi papan &amp; alat ukur).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan tabel spesifikasi RTA dari Bab 14 sebagai bekal proyek. 2. Lanjutkan ke Buku 64 untuk mengelola banyak task konkuren. 3. Praktikkan pengukuran fisik sesuai Buku 65.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemetaan: BASEPRI (Buku 63) menjadi dasar configMAX_SYSCALL_INTERRUPT_PRIORITY pada FreeRTOS (Buku 64), lalu diamati jitter-nya memakai logic analyzer (Buku 65). Latihan: jika ingin belajar cara memakai xQueueSendFromISR, buku mana yang harus dibuka? Jawab: Buku 64.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18E: peta navigasi akhir seri; bukan ringkasan isi rinci Buku 64 maupun 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 63 secara utuh dan rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pemrograman FreeRTOS tanpa memahami prioritas NVIC dan masking BASEPRI. (Arm Limited, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Liu, C. L., &amp; Layland, J. W. (1973). Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment. JACM, 20(1), 46–61. https://www.cs.ru.nl/~hooman/DES/liu-layland.pdf</li>
  <li>Arm Limited. (2010). Cortex-M3 Technical Reference Manual — Nested Vectored Interrupt Controller (NVIC). https://developer.arm.com/documentation/ddi0337/e/Introduction/Components--hierarchy--and-implementation/NVIC</li>
  <li>Yiu, J. (2016). A Beginner's Guide on Interrupt Latency of the Arm Cortex-M Processors. Arm Community. https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-Blog/posts/beginner-guide-on-interrupt-latency-and-interrupt-latency-of-the-arm-cortex-m-processors</li>
  <li>Bril, R. J., Lukkien, J. J., &amp; Verhaegh, W. F. J. (2006). Worst-Case Response Time Analysis (merujuk Joseph &amp; Pandya, 1986). TU Eindhoven. https://pure.tue.nl/ws/files/2423979/200619.pdf</li>
  <li>MISRA. (2023). MISRA C: Guidelines for the Use of the C Language in Critical Systems. https://misra.org.uk/</li>
  <li>Bini, E., Buttazzo, G. C., &amp; Buttazzo, G. M. (2003). Rate Monotonic Analysis: The Hyperbolic Bound. IEEE Transactions on Computers, 52(7), 933–942.</li>
  <li>Coffman, E. G., Elphick, M., &amp; Shoshani, A. (1971). System Deadlocks. ACM Computing Surveys, 3(2), 67–78.</li>
</ul>
</details>
