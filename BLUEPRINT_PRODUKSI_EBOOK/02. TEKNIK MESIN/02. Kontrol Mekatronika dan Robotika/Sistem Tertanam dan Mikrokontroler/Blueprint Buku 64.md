<h1>RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi</h1>

<h2>Daftar Bab Buku 64</h2>

<p><strong>Batas Cakupan:</strong> Real-time operating system untuk sistem tertanam dan mekatronika: arsitektur task, TCB, dan stack; diagram status dan delayed list; scheduler preemptive, kooperatif, time slicing, dan uji RTA; context switch dan overhead kernel; critical section dan atomik; komunikasi queue dan mailbox; sinkronisasi semaphore, event group, dan task notification; mutex, priority inversion, inheritance, dan ceiling; pencegahan deadlock dan livelock; software timer dan watchdog; memori statis versus dinamis (heap_1 hingga heap_5); daya rendah tickless idle; pengantar dual-core ESP32 dan FreeRTOS SMP; konfigurasi praktis FreeRTOS; debugging runtime stats dan trace; serta studi kasus terpadu pengendali mesin. Tidak membahas Linux embedded secara mendalam (Bidang 08 Ilmu Komputer), tidak membahas sertifikasi keselamatan fungsional penuh seperti IEC 61508 atau DO-178C, dan tidak membahas RTOS komersial per-vendor secara rinci.</p>

<details>
<summary><h2>Bab 1: Posisi RTOS dalam Arsitektur Sistem Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran Real-Time Operating System di atas perangkat keras mikrokontroler serta membedakan kebutuhannya dari arsitektur super-loop bare-metal.</p>
  <details>
  <summary><h3>A. Batasan super-loop bare-metal pada sistem multi-laju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batasan super-loop bare-metal pada sistem multi-laju dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan arsitektur super-loop mulai gagal memenuhi batas waktu periodik majemuk pada pengendali mesin.</p>
  <h4>Poin bahasan</h4><p>Jitter latensi polling; waktu eksekusi loop terburuk; pemisahan tugas kritis dan non-kritis; penjadwalan kooperatif manual; jejak beban CPU latar belakang. (Laplante &amp; Ovaska, 2011; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>T_loop = Σ C_i (waktu siklus maksimum super-loop); U = Σ (C_i / T_i) (utilisasi prosesor); D_i (tenggat waktu tugas ke-i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas waktu respons tugas ke-i saat seluruh tugas lain berjalan maksimum: R_max = Σ C_j untuk j ≠ i. Bandingkan R_max terhadap D_i; jika R_max ≥ D_i, super-loop berisiko melewati tenggat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengendali konveyor membaca encoder setiap 1 ms (C = 0,2 ms), mengatur PID motor 10 ms (C = 1,5 ms), dan mengirim telemetri UART 100 ms (C = 4 ms). Tanpa preempsi, telemetri 4 ms menunda pembacaan encoder sebesar 400%. Latihan: Tentukan tugas mana yang harus dipecah atau dipindah ke ISR/RTOS.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan struktur perangkat lunak; perancangan rangkaian ISR perangkat keras dasar tetap menjadi cakupan Buku 63.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan model waktu nyata dan prioritas interupsi dari Buku 63 menuju konsep task pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan kecepatan clock selalu menyelesaikan keterlambatan super-loop tanpa memperbaiki struktur pemblokiran.</p>
  </details>
  <details>
  <summary><h3>B. Definisi hard, firm, dan soft real-time pada mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah definisi hard, firm, dan soft real-time pada mesin dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan konsekuensi pelanggaran tenggat waktu pada subsistem mekatronika ke dalam tiga kategori waktu nyata.</p>
  <h4>Poin bahasan</h4><p>Fungsi utilitas ketepatan waktu; toleransi pelanggaran tenggat; perbedaan determinisme dengan throughput rata-rata; contoh kontrol katup hidrolik, visi konveyor, dan layar HMI. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>d_i (tenggat relatif); f_i (waktu selesai); L_i = f_i - d_i (keterlambatan). Sistem hard menuntut L_i ≤ 0 untuk seluruh instansi tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks risiko kegagalan untuk tiap subsistem: (1) identifikasi dampak fisik jika L_i &gt; 0, (2) tetapkan kelas hard/firm/soft, (3) tentukan margin keamanan waktu minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop arus FOC motor PMSM 20 kHz adalah hard real-time (melewati 50 µs merusak kendali arus), penghitung botol optik konveyor adalah firm real-time (sampel terlambat dibuang), pembaruan suhu OLED 2 Hz adalah soft real-time. Latihan: Klasifikasikan 5 tugas pada lengan robot industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis sertifikasi keselamatan fungsional IEC 61508 atau ISO 13849.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penetapan prioritas task pada Bab 3 dan kebijakan penjadwalan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sistem real-time dengan sistem berkecepatan tinggi, padahal sistem lambat dengan batas waktu ketat tetap bersifat hard real-time.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi kernel RTOS dibandingkan OS tujuan umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anatomi kernel rtos dibandingkan os tujuan umum dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan komponen inti kernel RTOS (scheduler, IPC, timer, manajemen memori) dengan kernel Linux desktop.</p>
  <h4>Poin bahasan</h4><p>Ukuran footprint ROM/RAM; ketiadaan MMU pada MCU Cortex-M; eksekusi pada ruang alamat tunggal; latensi sistem terprediksi; perbandingan FreeRTOS versus kernel monolitik. (Barry, 2016; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel footprint F_rom (byte) dan F_ram (byte); overhead RAM per task = ukuran TCB + ukuran stack; batas latensi interrupt-off t_crit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan target MCU: pastikan (F_rom + ukuran aplikasi) ≤ 80% Flash dan (F_ram + Σ stack_i + heap_rtos) ≤ 75% SRAM untuk menyediakan margin pertumbuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FreeRTOS minimal pada ARM Cortex-M4 memerlukan sekitar 6 hingga 10 KB Flash dan beberapa ratus byte RAM kernel dasar sebelum stack aplikasi, sedangkan Linux embedded membutuhkan puluhan megabyte RAM dan MMU. Latihan: Hitung estimasi kebutuhan SRAM minimum untuk 4 task dengan stack 1 KB dan 2 queue 64 byte.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas port kernel Linux embedded maupun driver perangkat Linux ruang pengguna.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami struktur TCB pada Bab 2 dan konfigurasi FreeRTOS pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan RTOS menyediakan sistem berkas, driver jaringan TCP/IP, dan proteksi memori proses secara bawaan seperti OS desktop.</p>
  </details>
  <details>
  <summary><h3>D. Siklus eksekusi tick dan layanan kernel dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah siklus eksekusi tick dan layanan kernel dasar dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana timer perangkat keras (seperti SysTick Cortex-M) menggerakkan basis waktu kernel dan penundaan deterministik.</p>
  <h4>Poin bahasan</h4><p>Periode tick (configTICK_RATE_HZ); inkrementasi penghitung tick; daftar task tertunda (delayed list); kompromi resolusi waktu versus overhead interupsi tick. (Barry, 2016; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>T_tick = 1 / f_tick; resolusi delay Δt = T_tick; overhead CPU tick O_tick = C_isr_tick / T_tick.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih f_tick optimal: mulai dari 1000 Hz (T_tick = 1 ms) untuk kendali umum atau 100 Hz untuk hemat daya; hitung O_tick pada frekuensi CPU terendah dan pastikan O_tick ≤ 2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Cortex-M4 80 MHz, ISR tick 400 siklus memakan 5 µs. Jika f_tick = 1000 Hz (1 ms), overhead hanya 0,5%. Jika dinaikkan ke 10 kHz (100 µs), overhead melonjak menjadi 5%. Latihan: Hitung overhead bila C_isr_tick = 600 siklus pada CPU 48 MHz dengan f_tick = 1000 Hz.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi register prescaler timer spesifik vendor sudah dibahas di Buku 61 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan software timer pada Bab 12 dan mode tickless idle pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengatur configTICK_RATE_HZ terlalu tinggi (misal 10 kHz) demi akurasi PWM atau pembacaan encoder, padahal pekerjaan itu seharusnya ditangani periferal timer perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria rekayasa memilih RTOS versus bare-metal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kriteria rekayasa memilih rtos versus bare-metal dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode penilaian kuantitatif untuk memutuskan adopsi RTOS pada proyek mesin dan mekatronika baru.</p>
  <h4>Poin bahasan</h4><p>Jumlah aliran kerja independen; kebutuhan tumpukan protokol komunikasi (CAN, Modbus, MQTT); ukuran tim dan modularitas kode; keterbatasan SRAM/Flash MCU. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor keputusan S = Σ w_k × s_k untuk kriteria k ∈ {konkurensi, latensi, protokol, memori, tim} dengan bobot Σ w_k = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel keputusan berbobot skala 1 hingga 5 untuk proyek target. Jika jumlah tugas independen ≥ 3 dan terdapat protokol komunikasi asinkron dengan blocking I/O, prioritaskan RTOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek sensor getaran nirkabel dengan akuisisi DMA, kalkulasi FFT, dan telemetri BLE memiliki 3 laju berbeda serta stack BLE yang wajib blocking; skor RTOS 4,4 vs bare-metal 2,3. Sebaliknya, pengendali lampu LED tunggal memiliki skor bare-metal 4,6. Latihan: Nilai proyek mesin CNC 3-sumbu mini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan harga lisensi RTOS komersial per-vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup orientasi Bab 1 dan rujukan studi kasus pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggunaan RTOS pada MCU ber-SRAM 2 KB dengan satu loop sederhana sehingga seluruh memori habis oleh stack task.</p>
  </details>
  <details>
  <summary><h3>F. Peta rujukan standar dan konvensi kode RTOS dalam buku ini</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta rujukan standar dan konvensi kode rtos dalam buku ini dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan konvensi penamaan handle, notasi satuan waktu, serta batas antara kode contoh FreeRTOS dan konsep umum RTOS.</p>
  <h4>Poin bahasan</h4><p>Notasi awalan Hungaria FreeRTOS (v, x, u, pv, px); konvensi satuan (µs, ms, word vs byte); cakupan FreeRTOS kernel V10/V11; pemisahan API portabel vs spesifikasi vendor. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan awalan tipe: x = BaseType_t/handle/struct, u = unsigned, v = void, pv = void pointer, px = pointer ke struct.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti konvensi penulisan contoh: setiap handle queue diawali xQ, mutex diawali xMtx, semaphore diawali xSem, dan fungsi task diawali vTask agar mudah ditelusuri saat membaca listing pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nama xMtxSpiBus langsung menandakan handle bertipe SemaphoreHandle_t untuk saling eksklusi bus SPI tanpa perlu membuka deklarasi header. Latihan: Terjemahkan fungsi xTaskCreate() untuk menentukan tipe data setiap argumennya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan MISRA-C lengkap selain bagian yang relevan dengan keamanan pointer RTOS.</p>
  <h4>Keterkaitan</h4><p>Menjadi konvensi bacaan bagi seluruh Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan byte dan word pada parameter fungsi sehingga mengakibatkan alokasi stack seperempat ukuran seharusnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Task, Stack, dan Task Control Block</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan representasi internal task dalam kernel RTOS, tata letak stack pribadi, dan pengelolaan TCB di memori.</p>
  <details>
  <summary><h3>A. Struktur Task Control Block (TCB) dalam kernel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah struktur task control block (tcb) dalam kernel dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedah bidang-bidang inti TCB yang disimpan kernel untuk melacak status, stack, dan prioritas setiap task.</p>
  <h4>Poin bahasan</h4><p>Pointer puncak stack (pxTopOfStack); simpul daftar generik (xStateListItem dan xEventListItem); prioritas saat ini dan prioritas dasar; nama debug task; pointer dasar stack untuk deteksi overflow. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran TCB sizeof(TCB_t) umumnya 64 hingga 120 byte tergantung opsi konfigurasi seperti notifikasi, statistik runtime, dan MPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit alokasi TCB: (1) periksa apakah daftar task menggunakan alokasi statis atau dinamis, (2) verifikasi bahwa pointer pxTopOfStack berada di offset 0 agar assembly context switch efisien, (3) petakan total biaya TCB seluruh task.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada FreeRTOS 32-bit tanpa MPU dan tanpa statistik tambahan, 10 task membutuhkan sekitar 900 byte SRAM hanya untuk TCB sebelum menghitung ukuran stack masing-masing. Latihan: Identifikasi bidang TCB mana yang berubah saat task mengalami priority inheritance.</p>
  <h4>Batas Cakupan</h4><p>Detail pengemasan struct C dan perataan byte (alignment) merujuk pada Buku 60.</p>
  <h4>Keterkaitan</h4><p>Dasar teknis untuk mekanisme perpindahan konteks (context switch) pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira menghapus task langsung membebaskan memori TCB dan stack secara sinkron sebelum task Idle sempat berjalan membersihkan daftar terminasi.</p>
  </details>
  <details>
  <summary><h3>B. Model memori stack pribadi per task pada ARM Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah model memori stack pribadi per task pada arm cortex-m dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak stack descending penuh untuk setiap task dan mengestimasi kedalaman stack terburuk.</p>
  <h4>Poin bahasan</h4><p>Full descending stack; frame awal untuk context switch pertama (R0-R3, R12, LR, PC, xPSR ditambah R4-R11); stack ISR terpisah (MSP) versus stack task (PSP) pada Cortex-M. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>S_total = S_call_max + S_locals_max + S_ctx_frame + S_fpu_frame + S_margin; dengan S_ctx_frame = 64 byte (16 register 32-bit) dan S_fpu_frame = 136 byte bila FPU aktif (S0-S31, FPSCR, alignment).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan flag kompilator -fstack-usage pada GCC untuk memetakan kedalaman panggilan maksimum tiap fungsi, tambahkan ukuran frame konteks, lalu beri margin keamanan 25 hingga 35%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task kontrol PID Cortex-M4F dengan fungsi filter IIR (panggilan maksimum 220 byte), variabel lokal 64 byte, frame konteks integer 64 byte, dan frame FPU 136 byte memerlukan S_min = 484 byte; dengan margin 30%, alokasikan minimal 640 byte (160 word 32-bit). Latihan: Hitung stack dalam satuan StackType_t untuk task tanpa FPU.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi MPU hardware protection per wilayah stack secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk deteksi stack overflow pada Bab 2D dan analisis penggunaan memori statis pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa parameter ukuran stack pada xTaskCreate() FreeRTOS dinyatakan dalam satuan word (4 byte pada 32-bit), bukan byte.</p>
  </details>
  <details>
  <summary><h3>C. Pembuatan, penghapusan, dan parameterisasi fungsi task</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembuatan, penghapusan, dan parameterisasi fungsi task dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tanda tangan fungsi task yang aman dengan loop tak berujung dan injeksi parameter melalui pointer.</p>
  <h4>Poin bahasan</h4><p>Prototipe void vTaskFunc(void *pvParameters); argumen prioritas, ukuran stack, dan handle task; masa hidup data yang ditunjuk pvParameters; pola task sekali jalan yang memanggil vTaskDelete(NULL). (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan masa hidup: jika pointer P diberikan ke task saat pembuatan, lokasi memori *P wajib bertahan hingga task selesai membacanya (static, global, atau heap yang dikelola).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuatan aman: (1) validasi nilai kembalian pdPASS, (2) pastikan fungsi task tidak pernah return tanpa memanggil vTaskDelete(NULL), (3) gunakan instance tunggal fungsi task untuk beberapa saluran motor dengan struct parameter berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua konveyor identik memakai satu fungsi vConveyorTask(void *pv) dengan parameter berupa pointer ke array statis ConveyorCfg_t cfg[2] yang berisi ID kanal PWM dan pin encoder. Latihan: Temukan bug jika cfg[2] dideklarasikan sebagai variabel lokal di dalam main() sebelum vTaskStartScheduler().</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemrograman berorientasi objek C++ di atas RTOS.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara luas pada pola producer-consumer (Bab 7) dan integrasi peripheral (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan variabel stack lokal sebagai argumen pvParameters dari fungsi pemanggil yang langsung keluar sebelum task sempat berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi stack overflow dan high-water mark</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deteksi stack overflow dan high-water mark dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan mekanisme pemeriksaan batas stack dan pemantauan high-water mark untuk mencegah korupsi memori senyap.</p>
  <h4>Poin bahasan</h4><p>Pola pengisian awal stack (0xA5); fungsi uxTaskGetStackHighWaterMark(); metode deteksi FreeRTOS Metode 1 (pemeriksaan pointer puncak) dan Metode 2 (pemeriksaan sentinel 16 byte terbawah). (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi stack η_s = (S_alloc - S_hwm) / S_alloc × 100%, dengan S_hwm adalah sisa ruang stack terendah yang pernah tersisa dalam satuan byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pengujian beban penuh di target perangkat keras: (1) panggil skenario terburuk tiap task, (2) catat S_hwm, (3) pastikan η_s ≤ 75% dan aktifkan configCHECK_FOR_STACK_OVERFLOW = 2 selama pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task telemetri dialokasikan 1024 byte (256 word). Setelah menjalankan fungsi snprintf() dengan format float, high-water mark tersisa 36 word (144 byte), sehingga η_s = 85,9% yang melampaui ambang aman 75% dan wajib diperbesar ke 1536 byte. Latihan: Bandingkan mengapa Metode 1 gagal menangkap lonjakan stack sementara yang kembali lagi sebelum tick.</p>
  <h4>Batas Cakupan</h4><p>Analisis statis jalur pemanggilan tingkat lanjut dengan alat berbayar berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan strategi diagnostik sistem dan uji beban pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan pemeriksaan stack overflow di tahap integrasi karena menganggap kode C tanpa rekursi pasti aman, padahal printf/snprintf dapat menyedot lebih dari 1 KB stack.</p>
  </details>
  <details>
  <summary><h3>E. Peran task Idle dan hook sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peran task idle dan hook sistem dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan task Idle prioritas terendah untuk pembersihan sumber daya, penghematan daya, dan penghitungan beban CPU.</p>
  <h4>Poin bahasan</h4><p>vTaskDelete() dan pembersihan tertunda di Idle; fungsi vApplicationIdleHook(); larangan memanggil API blocking dari Idle hook; transisi ke instruksi WFI (Wait For Interrupt). (Barry, 2016; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi CPU U_cpu = 1 - (T_idle / T_total), dengan T_idle diperoleh dari penghitung siklus atau timer bebas saat task Idle berjalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh task aplikasi memiliki titik blocking (vTaskDelay, queue, atau semaphore) agar task Idle mendapat waktu eksekusi rutin untuk membersihkan task terhapus dan memberi makan watchdog perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika task logger berprioritas 1 terjebak dalam polling while(!uart_tx_ready()), task Idle (prioritas 0) mengalami starvation sehingga instruksi WFI tidak pernah dijalankan dan arus baterai naik dari 4 mA menjadi 35 mA. Latihan: Rancang estimasi beban CPU sederhana di dalam Idle hook.</p>
  <h4>Batas Cakupan</h4><p>Detail manajemen daya tingkat register deep-sleep spesifik ESP32/STM32 dibahas pada Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan siklus hidup task (Bab 3) dengan optimasi daya rendah pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi blocking seperti vTaskDelay() atau xQueueReceive(..., portMAX_DELAY) di dalam vApplicationIdleHook(), yang menyebabkan kernel crash.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Diagram Status Task dan Transisi Kernel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan mesin status task secara formal beserta daftar antrean internal kernel yang menyimpan setiap status tersebut.</p>
  <details>
  <summary><h3>A. Empat status utama task: Running, Ready, Blocked, Suspended</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah empat status utama task: running, ready, blocked, suspended dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh perpindahan status yang sah bagi sebuah task selama eksekusi aplikasi real-time.</p>
  <h4>Poin bahasan</h4><p>Status Running (aktif pada satu inti CPU); Ready (siap berjalan menunggu prioritas); Blocked (menunggu waktu atau event dengan timeout); Suspended (dibekukan secara eksplisit tanpa timeout). (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan status S = {Running, Ready, Blocked, Suspended}. Pada sistem inti tunggal (single-core), jumlah task di Running selalu tepat 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak setiap pemanggilan API terhadap diagram status: vTaskDelay membawa Running ke Blocked; habisnya waktu membawa Blocked ke Ready; vTaskSuspend membawa status mana pun ke Suspended; hanya vTaskResume yang mengembalikan Suspended ke Ready.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task pembaca sensor suhu menunggu xSemaphoreTake(sem_drdy, pdMS_TO_TICKS(50)). Selama menunggu, ia berada di Blocked (0% CPU). Ketika interupsi DRDY tiba atau 50 ms lewat, ia pindah ke Ready dan segera menjadi Running bila prioritasnya tertinggi. Latihan: Gambarkan jejak transisi status untuk 3 task selama 10 ms.</p>
  <h4>Batas Cakupan</h4><p>Model penjadwalan multi-core simetris (SMP) hanya disinggung sepintas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami algoritma scheduler pada Bab 4 dan daftar event pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan perbedaan antara Blocked (punya pemicu event/waktu otomatis) dan Suspended (hanya bangun lewat perintah resume eksplisit).</p>
  </details>
  <details>
  <summary><h3>B. Struktur daftar Ready List berbasis prioritas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah struktur daftar ready list berbasis prioritas dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kernel mengelola satu daftar berantai ganda untuk setiap tingkat prioritas agar pemilihan task berlangsung konstan.</p>
  <h4>Poin bahasan</h4><p>Array pxReadyTasksLists[configMAX_PRIORITIES]; bitmap prioritas siap (uxTopReadyPriority); instruksi CLZ (Count Leading Zeros) Cortex-M untuk pencarian prioritas tertinggi O(1). (Barry, 2016; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu pemilihan task tertinggi: O(1) menggunakan bitmap 32-bit, dengan indeks P_max = 31 - CLZ(uxTopReadyPriority).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan configUSE_PORT_OPTIMISED_TASK_SELECTION = 1 pada arsitektur Cortex-M untuk mengganti loop pemindaian C dengan instruksi perangkat keras CLZ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika bitmap siap bernilai 0x00000028 (bit 3 dan bit 5 aktif), CLZ mengembalikan 26, sehingga P_max = 31 - 26 = 5 hanya dalam beberapa siklus CPU tanpa bergantung jumlah total task. Latihan: Tentukan hasil CLZ untuk bitmap 0x00000104.</p>
  <h4>Batas Cakupan</h4><p>Implementasi bitmap lebih dari 32 prioritas memerlukan array kata bertingkat yang tidak dibahas detail di sini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan overhead scheduler sangat deterministik pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan configMAX_PRIORITIES bernilai ratusan padahal aplikasi hanya memakai 6 tingkat prioritas, sehingga memboroskan RAM array Ready List.</p>
  </details>
  <details>
  <summary><h3>C. Delayed List dan penanganan overflow penghitung tick</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah delayed list dan penanganan overflow penghitung tick dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme dua daftar tertunda untuk mencegah bug perbandingan waktu saat penghitung tick 32-bit berputar kembali ke nol.</p>
  <h4>Poin bahasan</h4><p>pxDelayedTaskList dan pxOverflowDelayedTaskList; TickType_t 32-bit vs 16-bit; waktu bangkit xTimeToWake = xTickCount + xTicksToDelay; pertukaran pointer daftar saat tick wrap-around. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk TickType_t 32-bit pada f_tick = 1000 Hz, waktu overflow T_ovf = 2^32 ms ≈ 49,71 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menambahkan task ke status Blocked dengan batas waktu, bandingkan apakah xTimeToWake &lt; xTickCount; jika ya, masukkan ke pxOverflowDelayedTaskList sehingga urutan kronologis tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada TickType_t 16-bit (maks 65535), jika xTickCount = 65500 dan delay = 100 tick, maka xTimeToWake = 64 (&lt; 65500). Task ditempatkan di daftar overflow agar tidak langsung bangun pada tick berikutnya. Latihan: Hitung T_ovf untuk TickType_t 16-bit pada 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain timer perangkat keras 64-bit eksternal.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemakaian vTaskDelayUntil() yang akurat pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menulis pemeriksaan timeout manual dengan perbandingan langsung (xTickCount &gt; deadline) alih-alih pengurangan unsigned (xTickCount - start &gt;= duration) yang aman terhadap overflow.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan vTaskDelay dan vTaskDelayUntil untuk loop periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan vtaskdelay dan vtaskdelayuntil untuk loop periodik dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penundaan absolut untuk menghilangkan pergeseran fase (drift) pada loop kendali diskrit.</p>
  <h4>Poin bahasan</h4><p>Delay relatif (vTaskDelay) terhadap waktu pemanggilan vs delay absolut (vTaskDelayUntil) terhadap waktu bangkit sebelumnya; akumulasi jitter eksekusi pada loop kendali. (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan vTaskDelay, periode aktual T_act = T_delay + C_exec + T_preempt (terjadi drift positif). Dengan vTaskDelayUntil, T_act rata-rata tepat sama dengan T_period selama C_exec + T_preempt &lt; T_period.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi xLastWakeTime = xTaskGetTickCount() sekali sebelum loop, lalu panggil vTaskDelayUntil(&amp;xLastWakeTime, xPeriod) di akhir setiap iterasi loop kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop PID membutuhkan eksekusi 2 ms dan dipanggil setiap 10 ms. Memakai vTaskDelay(10) menghasilkan periode nyata 12 ms (kesalahan periode +20% atau penurunan frekuensi 16,7% dari 100 Hz ke 83,33 Hz yang merusak gain integral). Memakai vTaskDelayUntil dengan xPeriod = 10 menjaga periode tetap 10 ms. Latihan: Hitung akumulasi error waktu setelah 1000 iterasi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan diskrit PID (ZOH/Tustin) tidak dibahas di buku ini dan merujuk pada buku kontrol digital terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola dasar task kontrol periodik pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui xLastWakeTime dengan memanggil xTaskGetTickCount() di dalam loop, yang justru mengubah vTaskDelayUntil kembali menjadi delay relatif.</p>
  </details>
  <details>
  <summary><h3>E. Event List dan mekanisme bangun sebelum timeout</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah event list dan mekanisme bangun sebelum timeout dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana satu task dapat berada sekaligus di Delayed List dan Event List saat menunggu queue atau semaphore bertimeout.</p>
  <h4>Poin bahasan</h4><p>Dua simpul list item di TCB (xStateListItem dan xEventListItem); pengurutan Event List berdasarkan prioritas task; pelepasan ganda saat data tiba lebih dulu dibanding timeout. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah task dengan prioritas p berada di Event List, urutan bangun saat objek IPC dilepaskan selalu dari prioritas p tertinggi (bukan FIFO murni bila beberapa task menunggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketika event tiba dari ISR atau task lain, kernel menghapus simpul xStateListItem dari Delayed List dan xEventListItem dari Event List secara atomik di dalam critical section.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task A (prioritas 4) dan Task B (prioritas 2) sama-sama menunggu mutex dengan timeout 100 ms. Ketika pemilik mutex memanggil xSemaphoreGive(), Task A selalu dibangunkan terlebih dahulu karena posisinya lebih depan di Event List. Latihan: Jelaskan apa yang terjadi bila timeout Task B habis sebelum mutex dilepas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan antrean tunggu fair-queue (FIFO ketat) di luar implementasi bawaan FreeRTOS.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi komunikasi antar-task pada Bab 7 dan sinkronisasi pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan task yang menunggu paling lama pada semaphore selalu menjadi task pertama yang mendapatkannya tanpa memperhatikan prioritas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Scheduler Preemptive, Kooperatif, dan Time Slicing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pengambilan keputusan scheduler, teori penjadwalan prioritas tetap, serta kompromi overhead akibat time slicing.</p>
  <details>
  <summary><h3>A. Preemptive priority-based scheduling</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah preemptive priority-based scheduling dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana scheduler preemptive segera menghentikan task berprioritas rendah ketika task berprioritas lebih tinggi menjadi Ready.</p>
  <h4>Poin bahasan</h4><p>Prinsip prioritas tetap (fixed-priority preemptive); titik keputusan penjadwalan (ISR exit, unblock event, tick, yield); penjaminan respons cepat untuk tugas kritis. (Buttazzo, 2011; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemilihan: task t* = argmax {priority(t) : t ∈ Ready}. Jika priority(t_new) &gt; priority(t_curr), lakukan context switch segera.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang hierarki prioritas monotonik frekuensi (Rate Monotonic): tugas dengan periode terpendek mendapat prioritas tertinggi, lalu verifikasi kelayakan waktu dengan analisis respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tiga tugas (T1=10 ms, C1=2 ms), (T2=20 ms, C2=5 ms), (T3=50 ms, C3=10 ms), prioritas berurutan P1 &gt; P2 &gt; P3. Jika T1 bangun saat T3 sedang berjalan 3 ms, T3 langsung dipreempti dan baru melanjutkan sisa 7 ms setelah T1 selesai. Latihan: Hitung waktu selesai T2 dan T3 bila ketiganya rilis bersamaan pada t = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma dynamic-priority seperti Earliest Deadline First (EDF) secara implementasi kode di FreeRTOS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori schedulability dari Buku 63 ke implementasi kernel RTOS.</p>
  <h4>Kesalahan umum</h4><p>Memberikan prioritas lebih tinggi kepada task I/O lambat atau antarmuka pengguna hanya karena dianggap penting secara bisnis, sehingga mengganggu loop kontrol motor berfrekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Cooperative scheduling dan pengurangan race condition</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah cooperative scheduling dan pengurangan race condition dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi skenario pemakaian penjadwalan kooperatif saat context switch tak terduga ingin dihindari.</p>
  <h4>Poin bahasan</h4><p>configUSE_PREEMPTION = 0; perpindahan konteks hanya melalui taskYIELD() atau pemanggilan API blocking; risiko monopoli CPU oleh task komputasi panjang. (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi respons terburuk pada mode kooperatif: R_worst = max(C_segment_i) + C_self, dengan C_segment_i adalah segmen kode terpanjang tanpa titik yield/blocking.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika memilih mode kooperatif, pecah komputasi berat menjadi potongan-potongan pendek di bawah 20% tenggat tugas terketat, lalu sisipkan taskYIELD() di antara potongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila kalkulasi CRC blok flash 64 KB memakan 12 ms tanpa titik yield, maka tugas kontrol berperiode 5 ms akan selalu terlambat meskipun prioritasnya lebih tinggi. Latihan: Tentukan berapa titik yield minimal agar latensi respons ≤ 2 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghilangkan kebutuhan perlindungan data bersama antara task dan ISR.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung dengan mode preemptive (Bab 4A) dan mekanisme critical section (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira mode kooperatif membuat program bebas dari kebutuhan mutex atau critical section, padahal ISR perangkat keras tetap mempreempti task.</p>
  </details>
  <details>
  <summary><h3>C. Round-robin time slicing untuk task berprioritas sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah round-robin time slicing untuk task berprioritas sama dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi dan mengukur dampak time slicing ketika dua atau lebih task berbagi tingkat prioritas yang identik.</p>
  <h4>Poin bahasan</h4><p>configUSE_TIME_SLICING = 1; rotasi daftar Ready pada setiap interupsi tick; pembagian bandwidth CPU adil namun meningkatkan overhead context switch. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N task berbagi prioritas tertinggi dan siap terus, tiap task menerima jatah 1 T_tick lalu menunggu (N - 1) × T_tick sebelum berjalan lagi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prioritas sama hanya untuk tugas non-kritis setara (seperti beberapa pekerja pemrosesan batch). Pastikan waktu eksekusi kritis tidak bergantung pada giliran time slicing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga task diagnostik prioritas 1 (tanpa blocking) dengan f_tick = 1000 Hz masing-masing mendapat CPU 1 ms setiap 3 ms, dengan tambahan 1000 context switch per detik (sekitar 2,0 ms total overhead per detik bila C_cs = 2 µs, atau 0,2% CPU) dibanding mode tanpa time slicing di mana satu task dapat memonopoli CPU. Latihan: Hitung jitter respons jika salah satu task memblokir 0,4 ms sebelum tick berakhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma proportional-share atau weighted fair queueing.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pengukuran overhead context switch pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap task yang baru bangun tepat sebelum batas tick pasti mendapatkan penuh 1 ms waktu CPU.</p>
  </details>
  <details>
  <summary><h3>D. Uji utilisasi Rate Monotonic (Liu &amp; Layland) dan batasnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji utilisasi rate monotonic (liu &amp; layland) dan batasnya dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji batas utilisasi dan analisis waktu respons eksak (RTA) untuk memverifikasi seluruh task RTOS memenuhi tenggat.</p>
  <h4>Poin bahasan</h4><p>Total utilisasi U = Σ (C_i / T_i); batas cukup Liu-Layland U_LL(n) = n(2^(1/n) - 1); kondisi cukup namun tidak perlu; iterasi Response Time Analysis (RTA). (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n = 1, 2, 3, 4: U_LL berturut-turut 1,000; 0,828; 0,780; 0,757; dan menuju ln(2) ≈ 0,693 untuk n → ∞. Persamaan RTA: R_i^(k+1) = C_i + Σ_{j ∈ hp(i)} ceil(R_i^(k) / T_j) × C_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung U terlebih dahulu; jika U ≤ U_LL(n), himpunan task pasti schedulable. Jika U_LL(n) &lt; U ≤ 1, wajib lakukan iterasi RTA sampai konvergen (R_i ≤ D_i) atau melewati tenggat (R_i &gt; D_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga task (C1=1, T1=4), (C2=2, T2=6), (C3=3, T3=12) memiliki U = 0,25 + 0,333 + 0,25 = 0,833 &gt; U_LL(3) = 0,780. Uji RTA untuk task 3: R_3^(0) = 3; R_3^(1) = 3 + 1(1) + 1(2) = 6; R_3^(2) = 3 + 2(1) + 1(2) = 7; R_3^(3) = 3 + 2(1) + 2(2) = 9; R_3^(4) = 3 + 3(1) + 2(2) = 10; R_3^(5) = 3 + 3(1) + 2(2) = 10 ≤ 12 (schedulable!). Latihan: Tambah C3 menjadi 5 dan ulangi RTA.</p>
  <h4>Batas Cakupan</h4><p>Versi dasar RTA ini belum memperhitungkan waktu blocking mutex (akan ditambahkan pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara desain prioritas (Bab 4) dan mitigasi priority inversion (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem gagal schedulable semata-mata karena U melampaui 0,693 tanpa melakukan uji RTA eksak.</p>
  </details>
  <details>
  <summary><h3>E. Starvation dan strategi keadilan beban latar belakang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah starvation dan strategi keadilan beban latar belakang dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan mencegah task berprioritas rendah kehilangan akses CPU secara permanen akibat beban tinggi task prioritas atas.</p>
  <h4>Poin bahasan</h4><p>Definisi starvation; dampak loop tak terduga atau frekuensi ISR berlebihan; kuota waktu atau mekanisme throttling; peran watchdog per-task. (Laplante &amp; Ovaska, 2011; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa bandwidth CPU untuk task prioritas terendah: U_rem = 1 - Σ_{j ∈ hp(low)} (C_j / T_j). Agar terhindar dari starvation, U_rem harus lebih besar dari kebutuhan minimum task tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang deteksi heart-beat berbasis penghitung iterasi per task yang dipantau oleh task pengawas; jika satu task tidak memperbarui heartbeat dalam jendela waktu 3 × T_max, catat kode kesalahan atau lakukan pemulihan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika task komunikasi CAN menerima burst pesan beruntun sehingga beban naik menjadi 95% selama 2 detik, task logger SD card prioritas rendah tidak pernah menulis buffer dan data hilang. Solusi: batasi pemrosesan burst dengan budget kuota per siklus. Latihan: Rancang mekanisme monitor heartbeat untuk 4 task.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma aging prioritas otomatis seperti pada scheduler Unix.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi keandalan dan diagnostik sistem pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan watchdog refresh hanya di dalam ISR timer atau task prioritas tertinggi sehingga sistem tetap dianggap sehat meski task aplikasi utama sudah membeku.</p>
  </details>
  <details>
  <summary><h3>F. Deadline Monotonic Scheduling untuk tenggat lebih pendek dari periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deadline monotonic scheduling untuk tenggat lebih pendek dari periode dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penetapan prioritas berdasarkan tenggat relatif D_i ketika D_i &lt; T_i pada tugas pengendali kritis.</p>
  <h4>Poin bahasan</h4><p>Aturan Deadline Monotonic (DM): prioritas lebih tinggi diberikan ke task dengan D_i lebih kecil; perbandingan dengan Rate Monotonic (RM) saat D_i = T_i. (Buttazzo, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pasangan task i dan j: jika D_i &lt; D_j maka priority(i) &gt; priority(j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan DM apabila terdapat task yang periodenya panjang namun memerlukan waktu tanggap cepat setelah dipicu (misal deteksi batas arus 20 ms sekali tetapi wajib merespons dalam 2 ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task sensor pintu darurat hanya dipicu tiap 50 ms tetapi wajib berhenti dalam 1 ms (D=1 ms). Memakai RM memberinya prioritas rendah; memakai DM memberinya prioritas tertinggi sehingga keselamatan terjaga. Latihan: Susun ulang prioritas 4 task yang memiliki D_i ≠ T_i.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk prioritas tetap (fixed-priority).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hierarki prioritas RM pada Bab 4A dan RTA pada Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan prioritas semata dari frekuensi periode padahal satu tugas berperiode jarang memiliki tenggat keselamatan sangat ketat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Context Switch dan Overhead Kernel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai operasi tingkat mesin saat prosesor berpindah dari satu task ke task lain serta cara mengukur biaya waktu nyata tersebut.</p>
  <details>
  <summary><h3>A. Mekanisme context switch menggunakan PendSV pada ARM Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mekanisme context switch menggunakan pendsv pada arm cortex-m dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan penyimpanan dan pemulihan register otomatis serta manual melalui interupsi PendSV berprioritas terendah.</p>
  <h4>Poin bahasan</h4><p>Exception stacking otomatis perangkat keras (R0-R3, R12, LR, PC, xPSR); penyimpanan manual R4-R11 (dan S16-S31 bila FPU aktif); pemisahan MSP dan PSP; prioritas PendSV terendah. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Total siklus context switch: N_cs = N_hw_stack + N_sw_save + N_select + N_sw_restore + N_hw_unstack.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi urutan kerja PendSV_Handler: (1) baca PSP task lama, (2) simpan R4-R11 ke stack task lama, (3) simpan PSP baru ke pxCurrentTCB-&gt;pxTopOfStack, (4) panggil vTaskSwitchContext(), (5) muat PSP task baru, (6) pulihkan R4-R11, (7) return dari exception.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Cortex-M4 168 MHz, context switch integer murni umumnya memakan 120 hingga 220 siklus (sekitar 0,7 hingga 1,3 µs). Menempatkan PendSV pada prioritas terendah mencegah pemotongan ISR perangkat keras yang sedang bersarang. Latihan: Hitung waktu context switch dalam mikrodetik pada CPU 48 MHz bila N_cs = 180 siklus.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur RISC-V dan Xtensa (ESP32) menggunakan mekanisme register saving berbeda dan tidak dirinci baris per baris assembly-nya di sini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan biaya tersembunyi dari keputusan preempsi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan prioritas interupsi PendSV agar sama atau lebih tinggi daripada ISR komunikasi sehingga menyebabkan UsageFault saat berpindah konteks di dalam ISR.</p>
  </details>
  <details>
  <summary><h3>B. Dampak FPU (Floating-Point Unit) dan lazy stacking</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dampak fpu (floating-point unit) dan lazy stacking dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan latensi dan penggunaan stack ketika task menggunakan instruksi titik ambang pada MCU dengan FPU.</p>
  <h4>Poin bahasan</h4><p>Register S0-S31 dan FPSCR; mekanisme lazy stacking Cortex-M4F/M7; bit CONTROL.FPCA; aktivasi penjadwalan konteks FPU hanya bagi task yang memakainya. (Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan frame FPU saat context switch: 32 register × 4 byte + FPSCR (4 byte) + padding (4 byte) = 136 byte per task.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi operasi float hanya pada task kendali tertentu dan hindari pemakaian float di dalam ISR agar prosesor tidak memicu lazy stacking di jalur latensi kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah task kendali memakai float dan ISR UART juga memakai float tanpa sengaja, setiap kali context switch terjadi terdapat tambahan penulisan 136 byte ke stack dan lonjakan waktu switch dari 1,1 µs menjadi sekitar 2,0 µs. Latihan: Evaluasi apakah filter fixed-point Q15 lebih menguntungkan bagi task kecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi detail compiler ABI (hard-float vs soft-float) merujuk pada Buku 60.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan perhitungan kedalaman stack pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan variabel double 64-bit secara tidak sengaja pada Cortex-M4F yang hanya memiliki FPU 32-bit, sehingga memicu emulasi perangkat lunak yang sangat lambat.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran overhead context switch dan latensi interupsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran overhead context switch dan latensi interupsi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang eksperimen pengukuran langsung menggunakan pin GPIO, DWT cycle counter, dan logic analyzer.</p>
  <h4>Poin bahasan</h4><p>Register DWT-&gt;CYCCNT; teknik toggle pin GPIO sebelum/sesudah switch; pembedaan interrupt latency, dispatch latency, dan response time. (White, 2024; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>t_latensi = ΔCYCCNT / f_CPU; gunakan minimal N = 1000 sampel untuk mendapatkan nilai minimum, rata-rata, dan maksimum (worst-case teramati).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan unit trace DWT (DEMCR.TRCENA dan DWT_CTRL.CYCCNTENA), baca CYCCNT tepat sebelum pemicu switch dan tepat saat task target mulai berjalan, lalu catat nilai maksimumnya saat sistem berada pada beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran 1000 siklus pada STM32F4 168 MHz menghasilkan waktu rata-rata 1,2 µs dan maksimum 4,8 µs; lonjakan 4,8 µs terjadi ketika critical section menonaktifkan interupsi selama penyalinan buffer. Latihan: Rancang protokol pengukuran menggunakan dua kanal logic analyzer.</p>
  <h4>Batas Cakupan</h4><p>Alat trace komersial ETM dan SEGGER SystemView hanya disinggung sebagai opsi lanjut.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan verifikasi anggaran waktu (Bab 4D) dan pemetaan performa pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu eksekusi rata-rata tanpa menangkap kondisi terburuk saat cache miss atau critical section sedang aktif.</p>
  </details>
  <details>
  <summary><h3>D. Efek cache, branch predictor, dan memori tunggu (Flash wait state)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah efek cache, branch predictor, dan memori tunggu (flash wait state) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sumber variabilitas waktu eksekusi (jitter) pada mikrokontroler modern berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Instruction/data cache miss pada Cortex-M7; Flash wait state dan ART Accelerator STM32; penempatan kode kritis di Tightly Coupled Memory (ITCM/DTCM). (Yiu, 2013; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>WCET (Worst-Case Execution Time) meningkat ketika laju cache miss m naik: T_eff = T_hit + m × T_miss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ISR atau task kendali berlatensi sangat ketat, tempatkan rutin kritis di RAM cepat (ITCM/SRAM1) menggunakan atribut linker section agar eksekusi bebas dari Flash wait state dan konflik bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rutin kendali motor 40 µs berjalan stabil pada 18 µs dari ITCM namun sesekali melonjak ke 34 µs ketika berjalan dari Flash eksternal QSPI karena cache miss akibat task komunikasi besar. Latihan: Bandingkan risiko jitter saat menggunakan Flash wait state 5 siklus.</p>
  <h4>Batas Cakupan</h4><p>Optimasi koherensi cache DMA tingkat lanjut berada pada rumpun arsitektur mikroprosesor dan dokumentasi spesifik vendor.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan akurasi input C_i pada analisis schedulability Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan cache secara global demi determinisme padahal dapat menurunkan kinerja sistem hingga 50% dibandingkan menempatkan kode kritis saja di ITCM.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran overhead kernel dalam analisis RTA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anggaran overhead kernel dalam analisis rta dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan biaya context switch, tick ISR, dan manajemen daftar kernel ke dalam persamaan waktu respons.</p>
  <h4>Poin bahasan</h4><p>C_cs (waktu satu context switch); C_tick (waktu eksekusi ISR tick); inflasi waktu eksekusi efektif setiap job task; batas toleransi overhead total ≤ 10%. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>C_i_eff = C_i + 2 × C_cs; persamaan RTA diperluas: R_i^(k+1) = C_i_eff + ceil(R_i^(k)/T_tick) × C_tick + Σ_{j ∈ hp(i)} ceil(R_i^(k)/T_j) × C_j_eff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 2 × C_cs (sekali masuk, sekali keluar) ke setiap task dan suku interupsi tick periodik, lalu ulangi iterasi RTA untuk memastikan seluruh task tetap lolos tenggat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila C_cs = 10 µs, C_tick = 15 µs (T_tick = 1 ms), dan ada task 1 ms (C1 = 100 µs), maka C1_eff = 120 µs dan beban tick menambah 1,5% utilisasi. Pada beban 85% tanpa overhead, angka riil bisa menembus 95%. Latihan: Hitung kenaikan utilisasi jika f_tick dinaikkan 5×.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup overhead dari driver periferal eksternal atau latensi bus SPI/I2C.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis biaya kernel sebelum memasuki mekanisme perlindungan data pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan overhead kernel dalam perhitungan utilisasi karena merasa nilainya kecil, padahal pada task berfrekuensi tinggi (10 kHz) dua context switch dapat menyita 20% siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Critical Section dan Operasi Atomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perlindungan sumber daya bersama berdurasi sangat pendek antara task dan ISR menggunakan penonaktifan interupsi terarah dan instruksi atomik.</p>
  <details>
  <summary><h3>A. Kondisi race (race condition) pada variabel bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kondisi race (race condition) pada variabel bersama dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi urutan akses read-modify-write yang tidak atomik dan dapat merusak konsistensi data di antara task maupun ISR.</p>
  <h4>Poin bahasan</h4><p>Operasi non-atomik pada arsitektur load-store RISC; variabel multi-byte (64-bit pada CPU 32-bit); kata kunci volatile yang tidak menjamin atomisitas. (White, 2024; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh urutan rusak: Task membaca x=10 -> ISR memodifikasi x=11 -> Task menulis x=10+1=11 (kehilangan satu inkrementasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit seluruh variabel global yang diakses oleh lebih dari satu konteks (task-task atau task-ISR): klasifikasikan sebagai (a) atomik alami (ukuran ≤ lebar bus dengan akses tunggal load/store), (b) perlu critical section, atau (c) pindahkan ke queue.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penghitung pulsa encoder 64-bit pada MCU 32-bit dibaca dalam dua instruksi LDR terpisah. Jika ISR memperbarui nilai tepat di antara kedua LDR (dari 0x00000000_FFFFFFFF menjadi 0x00000001_00000000), task membaca nilai korup 0x00000001_FFFFFFFF. Latihan: Perbaiki pembacaan 64-bit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Model memori konsistensi lemah pada prosesor multi-core kompleks berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama untuk seluruh mekanisme sinkronisasi pada Bab 6 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan kata kunci volatile pada variabel C sudah cukup mencegah race condition antar-task.</p>
  </details>
  <details>
  <summary><h3>B. Masking interupsi BASEPRI versus PRIMASK</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah masking interupsi basepri versus primask dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penonaktifan interupsi yang tepat pada ARM Cortex-M agar ISR berprioritas sangat tinggi tetap responsif.</p>
  <h4>Poin bahasan</h4><p>PRIMASK (memblokir semua interupsi terprogram) vs BASEPRI (memblokir hanya interupsi berprioritas numerik ≥ nilai ambang); batas configMAX_SYSCALL_INTERRUPT_PRIORITY. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Cortex-M, angka prioritas lebih kecil berarti urgensi lebih tinggi. Interupsi dengan prioritas numerik &lt; configMAX_SYSCALL_INTERRUPT_PRIORITY tidak pernah dimatikan kernel dan dilarang memanggil API RTOS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur configMAX_SYSCALL_INTERRUPT_PRIORITY untuk memisahkan dua kelompok ISR: (1) ISR super-cepat (misal proteksi overcurrent PWM) di atas ambang tanpa panggilan API RTOS, dan (2) ISR biasa di bawah ambang yang boleh memanggil API *FromISR().</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada STM32 4-bit prioritas (0 hingga 15), jika configMAX_SYSCALL_INTERRUPT_PRIORITY = 5, maka ISR prioritas 0 hingga 4 tetap berjalan instan meski kernel sedang berada di critical section, sedangkan ISR prioritas 5 hingga 15 boleh memanggil xQueueSendFromISR(). Latihan: Jelaskan bug jika ISR prioritas 2 memanggil xSemaphoreGiveFromISR().</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi kontroler interupsi non-Cortex-M seperti AVR SREG atau Xtensa.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hierarki prioritas NVIC dari Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi FreeRTOS *FromISR() dari ISR berprioritas lebih tinggi dari ambang syscall sehingga merusak struktur daftar kernel.</p>
  </details>
  <details>
  <summary><h3>C. Critical section bersarang dengan taskENTER_CRITICAL</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah critical section bersarang dengan taskenter_critical dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan makro critical section kernel yang melacak kedalaman nesting dengan aman baik dari task maupun dari ISR.</p>
  <h4>Poin bahasan</h4><p>Pasangan taskENTER_CRITICAL() / taskEXIT_CRITICAL() di task; taskENTER_CRITICAL_FROM_ISR() / taskEXIT_CRITICAL_FROM_ISR() di ISR; variabel penghitung nesting uxCriticalNesting. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas durasi wajib: waktu maksimum di dalam critical section t_crit ≤ 50% batas jitter ISR terketat yang dikelola RTOS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga isi blok critical section sependek mungkin (hanya salin struct kecil atau ubah pointer/indeks): dilarang memanggil fungsi blocking, printf, malloc, atau loop panjang di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyalin struct telemetry 16 byte antara buffer ISR dan task memerlukan sekitar 10 instruksi (~0,1 µs pada 100 MHz). Sebaliknya, menghitung checksum 4 KB di dalam critical section membekukan seluruh penjadwalan selama puluhan mikrodetik. Latihan: Pangkas sebuah blok critical section yang memuat operasi pembagian float.</p>
  <h4>Batas Cakupan</h4><p>Tidak ditujukan untuk penguncian sumber daya berdurasi milidetik (gunakan mutex pada Bab 9).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi implementasi internal queue (Bab 7) dan semaphore (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Melakukan return awal dari fungsi di tengah critical section tanpa memanggil taskEXIT_CRITICAL(), sehingga interupsi tetap mati selamanya.</p>
  </details>
  <details>
  <summary><h3>D. Penangguhan scheduler sementara (vTaskSuspendAll)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penangguhan scheduler sementara (vtasksuspendall) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapan penangguhan scheduler lebih tepat dibandingkan penonaktifan interupsi penuh.</p>
  <h4>Poin bahasan</h4><p>vTaskSuspendAll() / xTaskResumeAll(); interupsi perangkat keras tetap menyala; pending ready list; larangan memanggil API blocking selama scheduler ditangguhkan. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Saat scheduler ditangguhkan, perpindahan antar-task diblokir namun t_isr_latency tidak bertambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan vTaskSuspendAll() hanya saat memperbarui beberapa struktur data yang murni dibagi antar-task (tidak pernah disentuh ISR) dan membutuhkan waktu eksekusi sedikit lebih lama dari batas critical section.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyusun ulang tabel konfigurasi sensor 128 byte yang hanya dibaca oleh task lain dapat dilakukan di bawah vTaskSuspendAll() sambil membiarkan ISR encoder 10 kHz terus menangkap pulsa tanpa kehilangan satu pun. Latihan: Bandingkan vTaskSuspendAll() dengan mutex untuk data yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghentikan ISR perangkat keras sehingga tidak melindungi data yang dimodifikasi ISR.</p>
  <h4>Keterkaitan</h4><p>Alternatif ringan sebelum menggunakan mutex (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memanggil vTaskDelay() atau xQueueReceive() dengan timeout di antara vTaskSuspendAll() dan xTaskResumeAll().</p>
  </details>
  <details>
  <summary><h3>E. Instruksi atomik perangkat keras (LDREX/STREX) dan C11 atomics</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah instruksi atomik perangkat keras (ldrex/strex) dan c11 atomics dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan operasi atomik bebas-kunci (lock-free) untuk penghitung, flag status, dan indeks ring buffer tunggal.</p>
  <h4>Poin bahasan</h4><p>Load-Link/Store-Conditional (LDREX/STREX) pada Cortex-M3/M4/M7; absennya instruksi tersebut pada Cortex-M0/M0+; stdatomic.h standar C11; memory barrier DMB/DSB. (Yiu, 2013; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pola atomic compare-and-swap (CAS) atau atomic fetch-add mengulangi pasangan LDREX/STREX sampai nilai balik STREX == 0 (tidak ada interupsi penyela).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan intrinsik atomik (__atomic_fetch_add atau C11 atomic_fetch_add) untuk penghitung statistik sederhana di Cortex-M3/M4/M7; untuk Cortex-M0+, jatuh kembali ke critical section singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ring buffer single-producer single-consumer (SPSC) antara ISR UART dan task parser aman tanpa mutex jika indeks head hanya ditulis oleh ISR dan tail hanya ditulis oleh task, dilengkapi memory barrier __DMB(). Latihan: Verifikasi keamanan SPSC pada ukuran indeks 8-bit vs 32-bit.</p>
  <h4>Batas Cakupan</h4><p>Algoritma lock-free multi-producer multi-consumer kompleks tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pola transfer data efisien sebelum memasuki queue pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghapus memory barrier pada arsitektur modern sehingga kompilator atau prosesor mengurutkan ulang penulisan indeks sebelum data selesai ditulis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Komunikasi Antar-Task: Queue dan Mailbox</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pertukaran data yang aman dari kondisi race melalui mekanisme antrean berbasis penyalinan nilai (pass-by-copy) dan mailbox.</p>
  <details>
  <summary><h3>A. Arsitektur queue FIFO dan semantik pass-by-copy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur queue fifo dan semantik pass-by-copy dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur memori internal queue dan keunggulan penyalinan nilai dibanding pengiriman pointer untuk data berukuran kecil hingga sedang.</p>
  <h4>Poin bahasan</h4><p>Buffer sirkular internal queue; ukuran elemen uxItemSize dan kapasitas uxQueueLength; penyalinan byte memcpy(); kebebasan kepemilikan buffer pengirim setelah xQueueSend() kembali. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Total RAM queue: M_q = sizeof(Queue_t) + (uxQueueLength × uxItemSize).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pass-by-copy jika ukuran struct data ≤ 32 byte agar tidak perlu mengelola alokasi/pembebasan buffer dinamis. Jika struct &gt; 64 byte (misal frame gambar atau array FFT), kirim pointer ke pool buffer statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim data sensor IMU (akselerometer + giroskop, 6 float = 24 byte) sebanyak 16 sampel ke task filter membutuhkan buffer 16 × 24 = 384 byte. Setelah fungsi send kembali, task pengirim langsung boleh menimpa variabel lokalnya. Latihan: Tentukan ukuran queue optimal bila laju produksi 100 Hz dan konsumsi sempat tertahan 250 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antrean persisten berbasis flash atau file system.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola komunikasi utama untuk arsitektur producer-consumer pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pointer ke variabel stack lokal melalui queue (pass-by-reference yang rusak saat fungsi pengirim selesai).</p>
  </details>
  <details>
  <summary><h3>B. Pengiriman dan penerimaan data dari konteks ISR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengiriman dan penerimaan data dari konteks isr dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan varian API *FromISR() agar komunikasi antara interupsi perangkat keras dan task berjalan aman tanpa blocking.</p>
  <h4>Poin bahasan</h4><p>xQueueSendFromISR() dan xQueueReceiveFromISR(); parameter pxHigherPriorityTaskWoken; makro portYIELD_FROM_ISR(); larangan timeout di dalam ISR. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan latensi: ISR tidak boleh pernah menunggu (timeout = 0). Jika queue penuh, data harus dibuang dengan aman atau menaikkan penghitung overflow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi BaseType_t xWoken = pdFALSE; panggil xQueueSendFromISR(q, &amp;data, &amp;xWoken); di baris akhir ISR, panggil portYIELD_FROM_ISR(xWoken) agar task penerima berprioritas lebih tinggi langsung berjalan saat keluar dari ISR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ISR penangkapan encoder mengirim stempel waktu 4 byte ke task kecepatan. Bila task kecepatan memiliki prioritas lebih tinggi dari task yang sedang berjalan, xWoken menjadi pdTRUE dan PendSV langsung dipicu. Latihan: Jelaskan gejala sistem jika lupa memanggil portYIELD_FROM_ISR(xWoken).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme DMA double-buffering yang meminimalkan frekuensi ISR.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pola deferred interrupt processing dari Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi xQueueSend() biasa (bukan FromISR) dari dalam rutin interupsi yang memicu assertion atau deadlock kernel.</p>
  </details>
  <details>
  <summary><h3>C. Pola mailbox (queue panjang 1 dengan overwrite)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pola mailbox (queue panjang 1 dengan overwrite) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mailbox untuk berbagi nilai pengukuran terkini (state terbaru) di mana konsumen selalu membutuhkan sampel paling mutakhir.</p>
  <h4>Poin bahasan</h4><p>Queue panjang 1; fungsi xQueueOverwrite() / xQueueOverwriteFromISR(); pembacaan non-destruktif dengan xQueuePeek(); perbedaan antara aliran event FIFO dan state terkini. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan xQueueOverwrite(), operasi selalu berhasil (tidak pernah gagal akibat penuh) dan penghitung isi queue selalu ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mailbox untuk parameter status seperti suhu tangki terkini atau setpoint operator. Gunakan xQueuePeek() bila beberapa task pembaca perlu memeriksa nilai yang sama tanpa menghapusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task HMI membaca suhu ruang pemanas setiap 500 ms sementara task sensor memperbaruinya setiap 10 ms. Jika memakai queue FIFO biasa panjang 10, HMI menampilkan data lama yang basi; memakai mailbox overwrite menjamin HMI selalu melihat suhu terakhir. Latihan: Rancang mailbox setpoint dua arah antara telemetri dan kontrol.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendukung penyiaran pesan besar ke puluhan konsumen secara transaksional.</p>
  <h4>Keterkaitan</h4><p>Alternatif hemat RAM dibanding mutex plus variabel global untuk pengiriman satu arah.</p>
  <h4>Kesalahan umum</h4><p>Memakai xQueueOverwrite() pada queue berpanjang &gt; 1, yang melanggar syarat API FreeRTOS.</p>
  </details>
  <details>
  <summary><h3>D. Queue sets untuk menunggu banyak sumber event sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah queue sets untuk menunggu banyak sumber event sekaligus dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pemantauan beberapa queue dan semaphore ke dalam satu titik blocking terpusat.</p>
  <h4>Poin bahasan</h4><p>xQueueCreateSet(); xQueueAddToSet(); xQueueSelectFromSet(); kapasitas set wajib ≥ jumlah seluruh kapasitas anggota queue dan semaphore. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas set: L_set = Σ L_queue_i + Σ L_sem_i (semaphore biner dihitung 1, counting dihitung max_count).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan configUSE_QUEUE_SETS = 1; tambahkan seluruh objek saat kosong sebelum scheduler mulai; ketika select mengembalikan handle aktif, segera baca tepat satu item dari handle tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task supervisor menerima perintah tombol (queue panjang 4), pesan CAN (queue panjang 8), dan flag darurat (semaphore biner). Menggunakan queue set tunggal berkapasitas 13 menghilangkan polling aktif dan menghemat dua task tambahan. Latihan: Hitung kesalahan kapasitas jika lupa menghitung panjang queue CAN.</p>
  <h4>Batas Cakupan</h4><p>Overwriting queue (mailbox) dan event group tidak dapat dimasukkan ke dalam queue set.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan Event Group (Bab 8) dan Direct-to-Task Notification (Bab 8) untuk efisiensi lebih tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap queue set cukup menggantikan perancangan ulang protokol pesan ketika sebenarnya satu queue berisi tagged-union struct sudah lebih sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan queue penuh, overflow, dan ukuran buffer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penanganan queue penuh, overflow, dan ukuran buffer dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas queue berbasis teori antrean sederhana serta merancang kebijakan degradasi terkendali saat beban puncak.</p>
  <h4>Poin bahasan</h4><p>Backpressure; kebijakan drop-newest vs drop-oldest; penghitung statistik dropped frames; penggunaan teori buffer lonjakan (burst arrival). (Laplante &amp; Ovaska, 2011; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran buffer minimum untuk menyerap burst: L_min = ceil((λ_burst - µ_drain) × T_burst), dengan λ_burst laju kedatangan puncak dan µ_drain laju konsumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kedalaman puncak queue dengan uxQueueMessagesWaiting() secara berkala; tetapkan ambang peringatan pada 80% kapasitas agar masalah keterlambatan konsumen terdeteksi sebelum data terbuang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor mengirim data 500 sampel/detik selama burst 200 ms, sedangkan task penulis SD card rata-rata menyerap 300 sampel/detik. Dibutuhkan L_min = (500 - 300) × 0,2 = 40 slot. Dengan margin 25%, alokasikan 50 slot. Latihan: Rancang kebijakan drop-oldest memakai ring buffer jika data terbaru lebih penting.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model antrean stokastik M/M/1 kompleks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perancangan IPC dengan pengujian beban pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai timeout portMAX_DELAY pada pengirim yang berprioritas tinggi sehingga saat konsumen melambat, pengirim ikut membeku dan menghentikan kendali utama.</p>
  </details>
  <details>
  <summary><h3>F. Studi perbandingan kinerja queue pointer versus salinan langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah studi perbandingan kinerja queue pointer versus salinan langsung dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur ambang ukuran payload (break-even size) di mana pengiriman pointer menjadi lebih cepat dibanding pass-by-copy.</p>
  <h4>Poin bahasan</h4><p>Biaya memcpy() linier terhadap ukuran payload B; biaya alokasi/pengembalian pool O(1) konstan; keamanan kepemilikan memori. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Pass-by-copy optimal saat t_copy(B) ≤ t_pool_alloc + t_pool_free; umumnya titik impas terjadi di sekitar B = 32 hingga 64 byte pada MCU 32-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu pengiriman untuk ukuran payload 8, 32, 64, dan 256 byte dengan DWT cycle counter lalu pilih metode tercepat yang tetap aman secara kepemilikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim data sensor 16 byte lewat queue salinan langsung memakan ~1 µs tanpa perlu alokasi pool; mengirim paket telemetry 256 byte lewat salinan langsung memakan ~12 µs sedangkan kirim pointer 4 byte hanya ~0,8 µs. Latihan: Tentukan pilihan terbaik untuk struct log 48 byte.</p>
  <h4>Batas Cakupan</h4><p>Pengiriman zero-copy berbasis DMA cache-coherent membutuhkan penanganan cache flush khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A dengan fixed-block memory pool pada Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Memakai queue pointer hanya untuk struct 8 byte sehingga menambah kerumitan pool tanpa keuntungan performa nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Semaphore, Event Group, dan Task Notification</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas primitif pensinyalan ringan untuk sinkronisasi kejadian antara interupsi dan task maupun koordinasi banyak task sekaligus.</p>
  <details>
  <summary><h3>A. Semaphore biner untuk deferred interrupt processing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah semaphore biner untuk deferred interrupt processing dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindahkan pemrosesan interupsi berdurasi lama dari dalam ISR ke task khusus berprioritas tinggi menggunakan semaphore biner.</p>
  <h4>Poin bahasan</h4><p>xSemaphoreCreateBinary(); xSemaphoreGiveFromISR(); xSemaphoreTake(); nilai awal 0 (kosong); pola top-half (ISR singkat) dan bottom-half (handler task). (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi total pemrosesan tertunda: L_def = T_isr_top + T_cs + C_task_handler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di dalam ISR: bersihkan flag interupsi perangkat keras, berikan semaphore biner melalui GiveFromISR, dan panggil portYIELD_FROM_ISR. Seluruh parsing protokol, filter, atau penulisan bus dilakukan di handler task.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika paket 64 byte selesai masuk dari modul IMU lewat DMA, ISR hanya memicu semaphore biner (~1 µs), lalu task sensor prioritas tinggi langsung terbangun untuk menghitung fusi sudut (40 µs) tanpa memblokir ISR lainnya. Latihan: Jelaskan apa yang terjadi bila dua interupsi tiba sebelum task sempat selesai memproses yang pertama.</p>
  <h4>Batas Cakupan</h4><p>Semaphore biner tidak memiliki kepemilikan dan tidak cocok untuk saling eksklusi sumber daya (gunakan mutex pada Bab 9).</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme deferred processing dengan counting semaphore (Bab 8B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan semaphore biner padahal event dapat datang lebih cepat dari kecepatan task memprosesnya sehingga event kedua hilang tanpa terhitung.</p>
  </details>
  <details>
  <summary><h3>B. Counting semaphore untuk pelacakan event dan pool sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah counting semaphore untuk pelacakan event dan pool sumber daya dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan counting semaphore baik untuk menghitung tumpukan event asinkron maupun mengelola akses ke N unit sumber daya identik.</p>
  <h4>Poin bahasan</h4><p>xSemaphoreCreateCounting(uxMaxCount, uxInitialCount); mode event counting (awal 0) vs mode resource pool (awal N); pencegahan kehilangan sinyal saat burst. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang nilai penghitung: 0 ≤ c ≤ uxMaxCount. Give menaikkan c hingga batas atas; Take menurunkan c dan memblokir jika c == 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan uxMaxCount sesuai kapasitas maksimum buffer event atau jumlah aktual slot pool; setiap kegagalan GiveFromISR mengembalikan pdFALSE sehingga harus dicatat sebagai error overflow.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima buffer paket komunikasi dikelola dengan counting semaphore (uxMaxCount=5, uxInitialCount=5). Task jaringan mengambil satu slot sebelum mengisi data dan melepaskannya setelah paket terkirim. Latihan: Tentukan nilai awal untuk skenario penghitungan pulsa encoder burst.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyimpan payload data; bila data harus ikut serta, gabungkan dengan queue (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi bagi kelemahan kehilangan event beruntun pada semaphore biner.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara parameter awal uxInitialCount = 0 dan uxInitialCount = N sehingga task langsung memblokir selamanya pada pengambilan pool pertama.</p>
  </details>
  <details>
  <summary><h3>C. Event groups dan sinkronisasi multi-kondisi (rendezvous)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah event groups dan sinkronisasi multi-kondisi (rendezvous) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkoordinasikan beberapa task sekaligus menggunakan bit flag logika AND/OR dan titik temu sinkronisasi (barrier).</p>
  <h4>Poin bahasan</h4><p>EventBits_t (24 bit berguna pada 32-bit); xEventGroupWaitBits() dengan xClearOnExit dan xWaitForAllBits; xEventGroupSync() untuk barrier rendezvous. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi bangun logika: OR = (bits &amp; mask) ≠ 0; AND = (bits &amp; mask) == mask.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan satu bit flag per subsistem (misal BIT_MOTOR_OK, BIT_SENSOR_OK, BIT_CAN_OK); task pemulai menunggu dengan xWaitForAllBits = pdTRUE agar mesin hanya aktif setelah seluruh cek kesehatan lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem robot mobile memverifikasi kalibrasi IMU (bit 0), homing aktuator (bit 1), dan tegangan baterai aman (bit 2). Hanya ketika nilai event mencapai 0b111, state machine berpindah dari INIT ke READY. Latihan: Rancang barrier xEventGroupSync untuk menyinkronkan tiga task pengukur paralel.</p>
  <h4>Batas Cakupan</h4><p>Operasi xEventGroupSetBitsFromISR() bersifat tertunda melalui timer daemon task (tidak instan di ISR).</p>
  <h4>Keterkaitan</h4><p>Alternatif lebih hemat RAM dibanding menggabungkan beberapa semaphore biner.</p>
  <h4>Kesalahan umum</h4><p>Mengatur event bit secara langsung dari dalam ISR tanpa memperhitungkan bahwa ia didelegasikan ke task daemon timer dengan latensi ekstra.</p>
  </details>
  <details>
  <summary><h3>D. Direct-to-Task Notifications sebagai sinyal ultra-ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah direct-to-task notifications sebagai sinyal ultra-ringan dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti semaphore biner, counting, dan event group sederhana dengan notifikasi bawaan TCB untuk menghemat RAM dan siklus CPU.</p>
  <h4>Poin bahasan</h4><p>Array notifikasi bawaan TCB (configTASK_NOTIFICATION_ARRAY_ENTRIES); xTaskNotifyGive() / ulTaskNotifyTake(); mode eSetBits, eIncrement, dan eSetValueWithOverwrite; hingga 45% lebih cepat dari semaphore. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan RAM: 0 byte objek IPC tambahan per task (sudah tertanam di TCB), menghemat ~80 byte per semaphore/event group yang dihapus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan direct-to-task notification hanya bila penerima tunggal sudah diketahui secara pasti (single consumer) dan tidak perlu pengiriman multi-slot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengendali servo, ISR timer selesai ADC hanya memberi sinyal kepada satu task kontrol PID tertentu. Mengganti semaphore biner dengan vTaskNotifyGiveFromISR() memangkas RAM 80 byte dan mengurangi waktu buka blokir sekitar 40%. Latihan: Identifikasi dua kasus di mana notifikasi tidak bisa menggantikan queue.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendukung lebih dari satu task pembaca (broadcast) ataupun penyimpanan antrean data.</p>
  <h4>Keterkaitan</h4><p>Opsi optimasi langsung setelah memahami primitif standar pada Bab 7 dan Bab 8A-C.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu indeks notifikasi yang sama untuk dua sumber event berbeda tanpa memisahkan bit atau menggunakan indeks array terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan primitif sinkronisasi yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan primitif sinkronisasi yang tepat dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan panduan pemilihan arsitektural di antara queue, mailbox, semaphore, event group, dan task notification.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan berdasarkan jumlah pengirim/penerima, kepemilikan data, kebutuhan blocking multi-objek, dan efisiensi RAM/waktu. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: Data banyak? -> Queue. State terbaru? -> Mailbox. Sinyal 1-ke-1? -> Task Notification. Event banyak/pool? -> Counting Semaphore. Multi-flag/barrier? -> Event Group. Eksklusi bersama? -> Mutex.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap jalur komunikasi di diagram blok sistem menggunakan matriks di atas; pilih primitif paling sederhana dan paling ringan yang memenuhi syarat fungsional tanpa memaksakan abstraksi berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek pemantau turbin angin memakai 1 task notification (ADC -> FFT), 1 mailbox (RPM terbaru -> HMI), 1 event group (kesiapan 3 subsistem), dan 1 mutex (bus SPI bersama). Latihan: Sederhanakan desain yang awalnya memakai 4 queue untuk mengirim flag boolean.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup IPC lintas-prosesor pada sistem dual-core asimetris (dibahas singkat pada Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan perancangan sebelum masuk ke saling eksklusi pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih queue penuh ukuran 1 hanya untuk mengirim angka kosong sebagai pengganti sinyal notifikasi, sehingga membuang RAM dan waktu penyalinan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mutex, Recursive Mutex, dan Saling Eksklusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengamanan sumber daya perangkat keras bersama (bus SPI/I2C, port serial, flash eksternal) menggunakan mutex yang memiliki kepemilikan dan perlindungan prioritas.</p>
  <details>
  <summary><h3>A. Perbedaan fundamental mutex dan semaphore biner</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan fundamental mutex dan semaphore biner dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep kepemilikan (ownership) dan mengapa mutex wajib digunakan untuk saling eksklusi sumber daya.</p>
  <h4>Poin bahasan</h4><p>Task pemilik mutex; kewajiban task yang sama untuk mengembalikan mutex; ketiadaan mekanisme priority inheritance pada semaphore biner; larangan penggunaan mutex di dalam ISR. (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian mutex: jika Take dilakukan oleh task T_a, maka Give wajib dilakukan oleh task T_a yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bungkus setiap transaksi perangkat keras bersama (misal transaksi SPI termasuk pin chip-select) dengan xSemaphoreTake(mtx, timeout) dan xSemaphoreGive(mtx) dalam fungsi wrapper penggerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task logger menulis ke kartu SD melalui SPI sementara task layar OLED mengirim piksel melalui bus SPI yang sama. Tanpa mutex, sinyal chip-select bertumpuk dan merusak sistem berkas SD. Latihan: Tunjukkan akibat jika task pengirim logger lupa melepas mutex saat terjadi error timeout SPI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas locking perangkat keras berbasis semaphore antar-inti (spinlock).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk memahami priority inversion dan inheritance pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai mutex untuk menyinkronkan kejadian antara ISR dan task, padahal ISR tidak boleh blocking dan tidak dapat menjadi pemilik mutex.</p>
  </details>
  <details>
  <summary><h3>B. Pola wrapper akses periferal bersama (gatekeeper vs mutex)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pola wrapper akses periferal bersama (gatekeeper vs mutex) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendekatan mutex langsung di fungsi driver dengan pola gatekeeper task tunggal untuk bus komunikasi bersama.</p>
  <h4>Poin bahasan</h4><p>Fungsi driver terproteksi mutex; arsitektur gatekeeper task pemilik eksklusif periferal (seperti UART debug atau I2C); pengurangan kerumitan deadlock. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gatekeeper, jumlah task yang menyentuh register periferal adalah tepat 1, sehingga waktu akses serial dan bebas dari konflik penguncian ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan gatekeeper untuk sumber daya lambat dan banyak diakses (misal pencatatan log UART); gunakan mutex bila transaksi singkat dan perlu latensi serendah mungkin tanpa context switch ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat task ingin mencetak pesan diagnostik ke UART 115200 bps. Menggunakan mutex memicu pemblokiran hingga seluruh string selesai dikirim (~8 ms); memakai gatekeeper dengan queue memungkinkan task kritis langsung lanjut setelah menyalin pointer string dalam beberapa mikrodetik. Latihan: Rancang struct pesan untuk gatekeeper bus I2C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manajemen DMA multi-channel khusus per vendor.</p>
  <h4>Keterkaitan</h4><p>Alternatif bersih untuk mencegah deadlock pada arsitektur kompleks (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengirim string stack lokal ke gatekeeper UART tanpa memastikan buffer tetap hidup hingga selesai ditransmisikan.</p>
  </details>
  <details>
  <summary><h3>C. Recursive mutex untuk fungsi bersarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah recursive mutex untuk fungsi bersarang dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan recursive mutex ketika satu task yang sama dapat memanggil fungsi pengunci berulang kali tanpa mengunci dirinya sendiri.</p>
  <h4>Poin bahasan</h4><p>xSemaphoreCreateRecursiveMutex(); penghitung kedalaman kunci (uxRecursiveCallCount); keseimbangan jumlah TakeRecursive dan GiveRecursive. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Mutex hanya benar-benar dilepaskan untuk task lain ketika penghitung kedalaman kunci kembali tepat ke nilai 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan recursive mutex hanya untuk pustaka legacy atau fungsi rekursif yang sahih; jika desain baru, pisahkan API publik (mengambil kunci) dari helper internal (diasumsikan sudah terkunci) untuk menghindari kebutuhan rekursif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver sensor I2C memiliki fungsi readReg() dan readMulti() yang keduanya mengambil kunci bus; ketika fungsi kalibrasi memanggil kunci lalu memanggil readReg() di dalamnya, mutex biasa akan menyebabkan self-deadlock sedangkan recursive mutex mengizinkannya. Latihan: Hitung apa yang terjadi bila satu jalur error melewatkan satu GiveRecursive().</p>
  <h4>Batas Cakupan</h4><p>Recursive mutex memakan RAM sedikit lebih besar dan lebih lambat daripada mutex standar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan disiplin pelepasan kunci pada pencegahan deadlock Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan API xSemaphoreTake() biasa pada handle recursive mutex (harus selalu menggunakan pasangan *Recursive).</p>
  </details>
  <details>
  <summary><h3>D. Timeout mutex dan penanganan kegagalan akuisisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah timeout mutex dan penanganan kegagalan akuisisi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai timeout realistis saat mengambil mutex dan menyusun jalur pemulihan yang aman bila waktu habis.</p>
  <h4>Poin bahasan</h4><p>Larangan portMAX_DELAY membabi buta pada sistem keselamatan; batas waktu W_mtx = k × C_hold_max; pencatatan fault dan mode aman (safe state). (White, 2024; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih timeout T_out = 2 × hingga 3 × waktu pegang maksimum yang sahih dari task pemilik lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa nilai kembalian xSemaphoreTake(): jika bernilai pdFALSE, jangan mengakses sumber daya yang dilindungi, naikkan penghitung kesalahan, dan alihkan aksi ke fallback aman atau laporkan ke task supervisor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver bus I2C rata-rata memakan 1,5 ms untuk membaca sensor suhu. Dengan timeout 10 ms, jika bus macet akibat noise, task tidak membeku selamanya tetapi memicu prosedur pemulihan clock-toggle I2C 9 pulsa. Latihan: Hitung konsekuensi timeout 0 (non-blocking) vs timeout 50 ms pada loop aktuator.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain protokol watchdog perangkat keras eksternal.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan deteksi kebuntuan dan pemulihan pada Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai kembalian xSemaphoreTake() dan tetap mengakses bus SPI meski penguncian gagal karena timeout.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi waktu pegang kunci (lock granularity)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah optimasi waktu pegang kunci (lock granularity) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan waktu pegang mutex agar blocking time pada sistem real-time tetap rendah dan prediktabel.</p>
  <h4>Poin bahasan</h4><p>Fine-grained vs coarse-grained locking; mengeluarkan operasi lambat (komputasi, formatting string, delay) dari dalam area terkunci; batas rasio waktu pegang. (Buttazzo, 2011; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin panjang waktu pegang C_hold, semakin besar blocking term B_i pada persamaan schedulability.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan langkah berikut di luar mutex: (1) persiapkan buffer data dan hitung CRC, (2) ambil mutex, (3) salin/kirim data secepat mungkin, (4) lepas mutex segera, (5) lakukan logging/pemrosesan lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan proses snprintf() dan konversi unit ke luar mutex UART memangkas waktu pegang kunci dari 450 µs menjadi 45 µs (turun 90%), sehingga tugas lain nyaris tidak mengalami penundaan. Latihan: Audit potongan fungsi akuisisi-kirim-simpan untuk memperpendek area terkunci.</p>
  <h4>Batas Cakupan</h4><p>Penguncian terlalu halus (terlalu banyak mutex kecil) meningkatkan risiko deadlock bila urutan penguncian tidak konsisten.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis blocking term B_i pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi vTaskDelay() di dalam wilayah terkunci mutex saat menunggu respons sensor lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Priority Inversion dan Protokol Pewarisan Prioritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bahaya pembalikan prioritas tak terbatas (unbounded priority inversion) serta implementasi mekanisme priority inheritance dan ceiling.</p>
  <details>
  <summary><h3>A. Mekanisme terjadinya unbounded priority inversion</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mekanisme terjadinya unbounded priority inversion dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri skenario tiga task (High, Medium, Low) yang menyebabkan task kritis tertahan tanpa batas waktu oleh task prioritas menengah.</p>
  <h4>Poin bahasan</h4><p>Task L memegang mutex; task H memblokir menunggu mutex dari L; task M (tidak memakai mutex) mempreempti L; penundaan H menjadi sepanjang eksekusi seluruh instansi M. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Blocking tak terbatas: B_H ≈ C_L_rem + Σ (semua eksekusi M yang berjalan selama L belum selesai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap mutex yang dipakai oleh task berprioritas berbeda; identifikasi keberadaan task menengah yang dapat berjalan tanpa membutuhkan mutex tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik wahana Mars Pathfinder (1997): task bus informasi berprioritas rendah memegang mutex lalu dipreempti oleh task komunikasi menengah, menyebabkan task manajemen bus tinggi melewati tenggat dan memicu reset watchdog berulang. Latihan: Buat diagram garis waktu (Gantt chart) untuk task H(p=5), M(p=3), L(p=1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur reset watchdog sistem antariksa secara khusus.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep kepemilikan mutex dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan prioritas task H lebih tinggi lagi akan menyelesaikan masalah, padahal justru memperburuk jurang dengan L dan tidak mencegah M mempreempti L.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Priority Inheritance pada FreeRTOS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mekanisme priority inheritance pada freertos dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kernel sementara menaikkan prioritas task pemilik mutex menyamai task tertinggi yang menunggu.</p>
  <h4>Poin bahasan</h4><p>uxBasePriority vs uxPriority di TCB; pembaruan otomatis saat task tinggi memblokir pada mutex; pemulihan kembali ke uxBasePriority saat mutex dilepas; keterbatasan chained inheritance. (Barry, 2016; Buttazzo, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Selama L memegang mutex yang ditunggu H: priority(L) ← max(priority(L), priority(H)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan xSemaphoreCreateMutex() (bukan binary semaphore) untuk sumber daya bersama lintas prioritas karena FreeRTOS mengaktifkan priority inheritance secara otomatis pada mutex.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika H(p=5) mencoba mengambil mutex yang dipegang L(p=1), kernel menaikkan sementara prioritas L menjadi 5. Kini M(p=3) tidak dapat lagi mempreempti L; L cepat selesai, melepas mutex, kembali ke p=1, dan H segera berjalan. Latihan: Jelaskan perilaku jika H1(p=5) dan H2(p=4) keduanya menunggu mutex yang dipegang L(p=1).</p>
  <h4>Batas Cakupan</h4><p>Implementasi FreeRTOS dasar menyederhanakan pelepasan saat satu task memegang beberapa mutex bertingkat (penurunan prioritas terjadi saat seluruh mutex dilepas).</p>
  <h4>Keterkaitan</h4><p>Mengatasi masalah Bab 10A sebelum dibandingkan dengan Priority Ceiling Protocol pada Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan priority inheritance mencegah deadlock; ia hanya membatasi durasi blocking akibat task menengah.</p>
  </details>
  <details>
  <summary><h3>C. Priority Ceiling Protocol (PCP) dan Immediate Ceiling</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah priority ceiling protocol (pcp) dan immediate ceiling dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Priority Inheritance dengan Priority Ceiling Protocol untuk mencegah deadlock dan membatasi blocking maksimal satu critical section.</p>
  <h4>Poin bahasan</h4><p>Ceiling prioritas sumber daya C(R) = max prioritas seluruh task yang pernah memakai R; pengangkatan prioritas langsung saat akuisisi; penjaminan bebas deadlock pada satu prosesor. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan PCP/ICPP, sebuah task H hanya dapat diblokir paling banyak satu kali oleh satu critical section terpanjang dari task berprioritas lebih rendah: B_H = max C_L,R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika menerapkan pola ceiling secara manual di atas RTOS tanpa dukungan native PCP, naikkan sementara prioritas task saat mengambil mutex ke C(R) melalui vTaskPrioritySet() dan turunkan kembali setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mutex bus SPI dipakai oleh task sensor (p=5) dan task logger (p=2). Nilai ceiling C(SPI) = 5. Saat logger mengambil mutex, prioritasnya langsung naik ke 5 sebelum konflik sempat terjadi, sehingga bebas deadlock akibat urutan kunci ganda. Latihan: Hitung B_H untuk sistem dengan 3 mutex berbeda.</p>
  <h4>Batas Cakupan</h4><p>Implementasi native PCP otomatis tidak tersedia di kernel FreeRTOS standar tanpa ekstensi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat jaminan matematis RTA pada Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ceiling prioritas yang melampaui task hard real-time yang sama sekali tidak memakai sumber daya tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Memasukkan blocking term ke dalam Response Time Analysis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan blocking term ke dalam response time analysis dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas rumus RTA Bab 4D dengan menambahkan waktu blocking terburuk B_i akibat mutex.</p>
  <h4>Poin bahasan</h4><p>B_i (blocking term akibat critical section prioritas lebih rendah); syarat konvergensi lengkap; pengujian skenario terburuk bersama. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan RTA lengkap: R_i^(k+1) = C_i + B_i + Σ_{j ∈ hp(i)} ceil(R_i^(k) / T_j) × C_j; dengan syarat lulus R_i ≤ D_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung B_i sebagai nilai maksimum durasi pegang mutex yang dipakai oleh task lebih rendah sekaligus bersinggungan dengan task i (atau salah satu task di hp(i)), lalu masukkan ke iterasi RTA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task T2 memiliki C2 = 2 ms, T2 = 10 ms, dan T1 (C1 = 1 ms, T1 = 5 ms) mempreemptinya. Tanpa blocking, R2 = 3 ms. Jika T3 (prioritas terendah) memegang mutex bersama selama B2 = 2,5 ms, maka R2^(0)=4,5; R2^(1)=5,5; R2^(2)=6,5 ≤ 10 ms (masih aman). Latihan: Hitung batas maksimum B2 sebelum T2 gagal tenggat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup blocking akibat latensi bus DMA perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis schedulability dari Bab 4D dan Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh waktu pegang mutex dari semua task secara berlebihan (terlalu pesimistis) alih-alih mengambil maksimum tunggal saat memakai PCP.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi dan logging priority inversion di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deteksi dan logging priority inversion di lapangan dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang instrumen pemantauan runtime untuk menangkap kejadian inversion yang tidak terduga pada produk terpasang.</p>
  <h4>Poin bahasan</h4><p>Trace hook FreeRTOS (traceTASK_PRIORITY_INHERIT dan traceTASK_PRIORITY_DISINHERIT); pencatatan durasi blocking ke ring buffer diagnostik; pengujian stress test lintas prioritas. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat metrik Δt_inv = t_disinherit - t_inherit untuk setiap insiden pewarisan prioritas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang trace macro ringan yang menyimpan pasangan ID task dan stempel waktu DWT ke array RAM melingkar; baca keluar lewat perintah konsol diagnostik setelah uji ketahanan 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengujian lapangan mendeteksi satu kejadian inversion selama 18 ms pada task pembaca baterai akibat pembaruan flash internal yang tidak sengaja memegang mutex SPI terlalu lama. Latihan: Rancang makro trace bebas-printf yang aman dieksekusi di dalam kernel.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan debugger trace berbiaya tinggi dibahas secara pengantar pada Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori sinkronisasi dengan prosedur verifikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan panggilan printf() di dalam trace hook kernel sehingga merusak pewaktuan dan memicu rekursi tak berujung.</p>
  </details>
  <details>
  <summary><h3>F. Pencegahan priority inversion pada antarmuka bus berbagi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencegahan priority inversion pada antarmuka bus berbagi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan disiplin desain transaksi bus I2C/SPI/CAN untuk membatasi durasi pegang kunci saat perangkat keras lambat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan fase tulis perintah dan tunggu hasil konversi; penghindaran polling sibuk sambil memegang mutex; pembatasan ukuran transfer tunggal. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pegang maksimum: C_hold = N_byte × (8 / f_baud) + t_overhead_driver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah pembacaan sensor lambat menjadi dua fase terpisah: (1) ambil mutex, kirim perintah mulai konversi, lepas mutex; (2) delay/tunggu konversi selesai di luar kunci; (3) ambil mutex, baca hasil, lepas mutex.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor tekanan memerlukan waktu konversi 30 ms. Jika mutex I2C dipegang selama menunggu 30 ms, seluruh sensor lain terblokir. Dengan dua fase, bus hanya terkunci 0,2 ms untuk perintah dan 0,3 ms untuk bacaan (turun 98%). Latihan: Rancang pola dua fase untuk EEPROM dengan waktu tulis internal 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Detail protokol elektrik I2C/SPI dibahas penuh pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi praktik langsung dari optimasi Bab 9E dan batas blocking Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memanggil delay 10 ms di antara perintah tulis dan baca sensor saat masih memegang mutex bus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Deadlock, Livelock, dan Strategi Pencegahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kondisi kebuntuan sistem (deadlock) akibat penguncian ganda dan prosedur desain untuk mematahkan siklus tunggu.</p>
  <details>
  <summary><h3>A. Empat kondisi Coffman penyebab deadlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah empat kondisi coffman penyebab deadlock dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis empat syarat simultan yang memungkinkan terjadinya deadlock pada aplikasi embedded multi-task.</p>
  <h4>Poin bahasan</h4><p>Mutual exclusion; hold and wait; no preemption; circular wait; pemetaan masing-masing kondisi ke kode RTOS nyata. (Laplante &amp; Ovaska, 2011; Buttazzo, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Deadlock terjadi jika dan hanya jika keempat kondisi Coffman aktif bersamaan membentuk siklus dalam graf alokasi sumber daya (Resource Allocation Graph).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencegah deadlock, pastikan minimal satu dari empat kondisi dipatahkan secara struktural; pendekatan paling praktis di RTOS adalah mematahkan kondisi circular wait melalui pengurutan kunci global.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task A mengunci Mutex SPI lalu menunggu Mutex SD_Card; pada saat bersamaan Task B mengunci Mutex SD_Card lalu menunggu Mutex SPI. Keduanya membeku permanen. Latihan: Identifikasi keempat kondisi Coffman pada skenario transfer data CAN-ke-EEPROM.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deteksi deadlock dinamis berbasis algoritma Banker karena terlalu berat bagi MCU.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari aturan mutex pada Bab 9 dan berlanjut ke teknik pematahan siklus pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengira penggunaan priority inheritance otomatis mencegah deadlock jenis circular wait.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki penguncian global (lock ordering)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah hierarki penguncian global (lock ordering) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penomoran urutan tetap bagi seluruh mutex dalam sistem untuk memutus kondisi circular wait secara matematis.</p>
  <h4>Poin bahasan</h4><p>Indeks peringkat mutex R(m_k); kewajiban akuisisi menaik R(m_1) kurang dari R(m_2) hingga R(m_n); dokumentasi grafik urutan kunci pada arsitektur proyek. (White, 2024; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap task selalu mengambil mutex dalam urutan indeks menaik yang ketat, mustahil terbentuk siklus tertutup pada graf tunggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan semua mutex dalam satu tabel enum terpusat beserta peringkatnya; tinjau setiap fungsi yang memegang lebih dari satu mutex pada sesi code review untuk memverifikasi urutan menaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tetapkan peringkat: 1=MTX_CONFIG, 2=MTX_I2C, 3=MTX_SPI, 4=MTX_LOG. Seluruh task wajib mengunci MTX_I2C sebelum MTX_SPI dan melepasnya dalam urutan terbalik (MTX_SPI lalu MTX_I2C). Latihan: Perbaiki tiga fungsi yang melanggar aturan peringkat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk mutex yang jumlah dan identitasnya diketahui saat waktu desain (statis).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi arsitektur sistem kendali kompleks pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan penguncian di satu modul driver baru tanpa memeriksa tabel peringkat global.</p>
  </details>
  <details>
  <summary><h3>C. Livelock dan kondisi ketiadaan kemajuan (no-progress)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah livelock dan kondisi ketiadaan kemajuan (no-progress) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan livelock (task aktif mengonsumsi CPU namun tidak pernah maju) dari deadlock (task membeku di status Blocked).</p>
  <h4>Poin bahasan</h4><p>Pola retry agresif tanpa backoff; saling mengalah terus-menerus pada antarmuka protokol; pendeteksian dengan penghitung kemajuan. (Laplante &amp; Ovaska, 2011; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada livelock, utilisasi CPU mendekati 100%, namun laju penyelesaian pekerjaan µ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisipkan jeda mundur acak atau eksponensial (exponential backoff) saat terjadi kegagalan akuisisi ganda dan batasi jumlah percobaan ulang maksimum sebelum masuk ke mode pemulihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua task mendeteksi konflik kunci menggunakan try-lock (timeout 0), keduanya melepas kuncinya, lalu langsung mengulang di siklus yang sama secara sinkron sehingga CPU 100% sibuk tanpa ada paket terkirim. Latihan: Terapkan jeda backoff berbasis ID task (task A 2 ms, task B 5 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mekanisme arbitrase CSMA/CD perangkat keras jaringan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum kegagalan konkurensi setelah deadlock dan starvation.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika watchdog task masih menyala dan CPU sibuk, sistem pasti sedang bekerja secara produktif.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan try-lock dan pemulihan terkendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan try-lock dan pemulihan terkendali dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mekanisme coba-dan-mundur (try-lock with rollback) saat pengurutan kunci global sulit dipaksakan.</p>
  <h4>Poin bahasan</h4><p>xSemaphoreTake() dengan timeout terbatas; pelepasan kunci yang sudah dipegang ketika kunci kedua gagal diperoleh; batas percobaan ulang. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Take(m2, T_out) == pdFALSE, wajib eksekusi Give(m1) segera sebelum melakukan retry setelah t_backoff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pola rollback hanya pada antarmuka opsional non-kritis dan selalu catat jumlah kegagalan ke penghitung telemetri kesehatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat task pembaruan log mencoba mengambil MTX_SD setelah memegang MTX_CACHE, jika timeout 20 ms habis, ia langsung melepas MTX_CACHE agar task akuisisi sensor tidak terhambat, lalu mencoba lagi 50 ms kemudian. Latihan: Tulis pseudocode aman dua kunci dengan rollback.</p>
  <h4>Batas Cakupan</h4><p>Mengurangi kepastian waktu respons dibanding lock ordering murni.</p>
  <h4>Keterkaitan</h4><p>Alternatif praktis ketika berintegrasi dengan pustaka pihak ketiga.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kunci pertama tetap terkunci saat kunci kedua timeout dan langsung keluar dari fungsi error.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur bebas-deadlock dengan single-owner dan message passing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur bebas-deadlock dengan single-owner dan message passing dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendesain subsistem agar sepenuhnya terbebas dari penguncian ganda melalui kepemilikan tunggal dan komunikasi pesan.</p>
  <h4>Poin bahasan</h4><p>Pola Active Object / Actor; satu task pemilik eksklusif sumber daya; komunikasi asinkron melalui queue; penghapusan mutex lintas modul. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan jumlah mutex = 0 pada jalur kritis, peluang deadlock akibat circular wait secara struktural bernilai 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi semua periferal yang sebelumnya memakai banyak mutex bersama, alihkan kepemilikannya ke satu task manajer khusus, dan sediakan antarmuka fungsi pengirim perintah lewat queue.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Subsistem pencatatan data (SD card + jam RTC + LED indikator) dikendalikan oleh satu task DataLogger yang menerima struct LogCmd_t melalui queue; task lain tidak pernah menyentuh mutex SD card atau I2C RTC. Latihan: Konversi arsitektur 3-mutex menjadi 2 active object.</p>
  <h4>Batas Cakupan</h4><p>Menambah sedikit penggunaan RAM untuk stack task manajer dan ukuran queue pesan.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak filosofi perancangan RTOS bersih sebelum masuk ke manajemen timer pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pesan sinkron timbal balik (A menunggu balasan B sementara B menunggu balasan A) yang menciptakan deadlock level protokol pesan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Software Timer dan Penjadwalan Berbasis Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembuatan, pelaksanaan, dan batas akurasi software timer yang dijalankan oleh task daemon timer kernel.</p>
  <details>
  <summary><h3>A. Arsitektur timer daemon task (prvTimerTask)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur timer daemon task (prvtimertask) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana software timer berjalan di dalam konteks satu task layanan terpusat, bukan langsung di dalam ISR tick.</p>
  <h4>Poin bahasan</h4><p>configUSE_TIMERS = 1; queue perintah timer (xTimerQueue); prioritas configTIMER_TASK_PRIORITY; stack configTIMER_TASK_STACK_DEPTH; fungsi callback wajib pendek dan non-blocking. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi eksekusi callback timer: L_tmr = T_tick_res + T_queue_cmd + C_callback_antre.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfigurasikan ukuran xTimerQueue cukup besar agar perintah Start/Stop dari ISR tidak gagal saat terjadi burst, dan tetapkan prioritas daemon lebih tinggi dari task pemakai bila ketepatan waktu penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah mesin memiliki 8 timer perangkat lunak (debounce tombol, timeout komunikasi, jeda pemanas). Semuanya dieksekusi oleh satu task daemon sehingga menghemat 7 buah stack task tersendiri. Latihan: Hitung penghematan RAM dibanding membuat 8 task terpisah berstack 512 byte.</p>
  <h4>Batas Cakupan</h4><p>Resolusi timer perangkat lunak selalu dibatasi oleh periode tick (misal 1 ms); untuk presisi mikrodetik gunakan periferal hardware timer (Buku 61).</p>
  <h4>Keterkaitan</h4><p>Melengkapi manajemen waktu berbasis tick pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi blocking seperti vTaskDelay() atau xQueueReceive(..., portMAX_DELAY) di dalam callback timer sehingga membekukan seluruh software timer lain.</p>
  </details>
  <details>
  <summary><h3>B. One-shot timer versus auto-reload timer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah one-shot timer versus auto-reload timer dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode kerja timer perangkat lunak yang sesuai untuk tugas sekali jalan (timeout) maupun tugas berkala.</p>
  <h4>Poin bahasan</h4><p>Parameter xAutoReload (pdFALSE vs pdTRUE); fungsi xTimerCreate(), xTimerStart(), xTimerReset(), dan xTimerStop(); manajemen ID timer (pvTimerGetTimerID). (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>One-shot masuk ke status dormant setelah callback selesai; auto-reload menghitung ulang periode xTimerPeriod secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan one-shot timer untuk timeout komunikasi, debounce tombol, atau mematikan lampu latar HMI setelah tidak aktif; gunakan auto-reload untuk blinking LED status atau polling sensor lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tombol darurat mekanis dipantau dengan ISR tepi turun yang me-reset one-shot timer 30 ms. Hanya jika kontak berhenti memantul selama 30 ms berturut-turut, callback membaca pin final dan menyatakan penekanan sah. Latihan: Rancang timer timeout komunikasi UART yang di-reset tiap kali byte masuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup operasi penjadwalan kalender absolut (RTC waktu nyata).</p>
  <h4>Keterkaitan</h4><p>Pola dasar untuk watchdog perangkat lunak pada Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Membuat 10 callback identik padahal satu fungsi callback bersama dapat membedakan timer menggunakan pvTimerGetTimerID().</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan akurasi, drift, dan jitter callback</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keterbatasan akurasi, drift, dan jitter callback dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dan mengendalikan penyimpangan waktu akibat antrean callback beruntun di satu daemon task.</p>
  <h4>Poin bahasan</h4><p>Beban gabungan callback; efek satu callback berat menunda timer lain; pembatasan prioritas daemon; kapan harus berpindah ke hardware timer. (Laplante &amp; Ovaska, 2011; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jitter maksimum callback: J_tmr_max = Σ_{k ≠ i} C_cb_k + T_preempt_daemon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain ketat: setiap callback timer harus selesai dalam beberapa mikrodetik (sekadar memberi notifikasi atau mengubah flag); pindahkan komputasi berat ke task pekerja tersendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika timer 1 (periode 10 ms) memiliki callback 3 ms karena membaca sensor I2C, maka timer 2 (periode 5 ms) mengalami keterlambatan hingga 60% dari periodenya. Latihan: Perbaiki contoh tersebut dengan memindahkan bacaan I2C ke task yang dibangunkan oleh notifikasi callback.</p>
  <h4>Batas Cakupan</h4><p>Analisis sinyal PWM dan jitter sub-mikrodetik berada pada lingkup periferal perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan disiplin ISR singkat pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap software timer memiliki akurasi yang sama dengan timer capture/compare perangkat keras.</p>
  </details>
  <details>
  <summary><h3>D. Implementasi software watchdog berbasis timer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah implementasi software watchdog berbasis timer dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun mekanisme pengawas kesehatan multi-task yang memberi makan hardware watchdog hanya jika seluruh task kritis sehat.</p>
  <h4>Poin bahasan</h4><p>Bit flag kesehatan task (mask); periode check-in tiap task; eskalasi reset perangkat keras bila ada satu task membeku; pencatatan penyebab reset. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat feed watchdog: (health_bits &amp; ALL_CRITICAL_MASK) == ALL_CRITICAL_MASK pada setiap periode pengawasan T_wd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan periode hardware watchdog (misal IWDG) 2× lebih panjang dari T_wd; tiap task kritis menyetel bitnya pada setiap iterasi loop sahih, dan callback/task pengawas me-reset IWDG hanya jika seluruh bit aktif lalu menghapus bit tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat task kritis (motor, sensor, CAN, supervisor) memiliki mask 0x0F. Jika task CAN terjebak deadlock, bit 2 tidak pernah aktif, sehingga bitmask hanya 0x0B. Task pengawas berhenti memberi makan IWDG dan MCU melakukan reset terkendali dalam 2 detik. Latihan: Tambahkan penulisan ID task yang macet ke register backup SRAM sebelum reset.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sirkuit watchdog eksternal independen untuk aplikasi berisiko tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengelolaan keandalan dengan deteksi starvation (Bab 4E) dan diagnostik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memberi makan hardware watchdog langsung dari dalam ISR tick atau callback timer tanpa memverifikasi kesehatan task aplikasi.</p>
  </details>
  <details>
  <summary><h3>E. Pola deferred function call (xTimerPendFunctionCall)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pola deferred function call (xtimerpendfunctioncall) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan fungsi tertunda di konteks daemon timer tanpa membuat task baru atau mengalokasikan objek timer permanen.</p>
  <h4>Poin bahasan</h4><p>xTimerPendFunctionCallFromISR(); pengiriman pointer fungsi dan dua parameter (pvParameter1, ulParameter2) melalui xTimerQueue. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah perintah maksimum tertunda dibatasi oleh panjang configTIMER_QUEUE_LENGTH.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pola ini untuk menunda eksekusi tugas non-rutin dari dalam ISR (misal penanganan error jarang terjadi atau pencatatan log event sistem) agar RAM tetap hemat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika ISR brown-out mendeteksi penurunan tegangan baterai sementara, ia memanggil xTimerPendFunctionCallFromISR() untuk menjalankan rutin penonaktifan beban non-kritis di konteks task tanpa menyita stack tambahan. Latihan: Bandingkan overhead xTimerPendFunctionCall dengan task pekerja khusus.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk event berfrekuensi sangat tinggi karena kapasitas queue perintah timer terbatas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi deferred processing pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa kegagalan akibat xTimerQueue penuh dapat mengabaikan panggilan fungsi tertunda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Manajemen Memori Statis versus Dinamis di RTOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas risiko fragmentasi heap pada sistem tertanam berumur panjang, lima skema alokasi FreeRTOS, dan praktik alokasi statis penuh.</p>
  <details>
  <summary><h3>A. Bahaya fragmentasi heap dan ketidaktentuan malloc()</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahaya fragmentasi heap dan ketidaktentuan malloc() dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa alokasi dinamis standar libc berbahaya bagi sistem kendali mesin yang beroperasi berbulan-bulan nonstop.</p>
  <h4>Poin bahasan</h4><p>Fragmentasi eksternal heap; waktu pencarian blok non-deterministik; thread-safety malloc()/free(); kebocoran memori (memory leak). (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio fragmentasi f = 1 - (blok_bebas_terbesar / total_memori_bebas). Saat f mendekati 1, alokasi gagal meski total ruang bebas terlihat cukup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang pemanggilan malloc()/free() setelah fase inisialisasi selesai (steady-state runtime). Jika membutuhkan alokasi sementara, gunakan memory pool berukuran blok tetap (fixed-block pool).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi jaringan secara berkala mengalokasikan dan membebaskan buffer 64 byte dan 120 byte. Setelah beberapa jam, SRAM masih tersisa 20 KB bebas namun terpecah menjadi celah 56 byte sehingga permintaan buffer 128 byte gagal dan merusak koneksi. Latihan: Simulasikan pola alokasi yang menyebabkan fragmentasi dalam 4 langkah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail algoritma alokator TLSF atau glibc malloc desktop berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan skema heap FreeRTOS pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan malloc() di dalam fungsi callback atau task periodik tanpa memeriksa nilai kembalian NULL.</p>
  </details>
  <details>
  <summary><h3>B. Lima skema heap FreeRTOS (heap_1 hingga heap_5)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah lima skema heap freertos (heap_1 hingga heap_5) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik teknis, keamanan, dan determinisme dari lima implementasi manajer memori bawaan FreeRTOS.</p>
  <h4>Poin bahasan</h4><p>heap_1 (hanya alokasi, tanpa free); heap_2 (best-fit tanpa coalescing); heap_3 (wrapper malloc thread-safe); heap_4 (first-fit dengan coalescing blok bersebelahan); heap_5 (seperti heap_4 lintas wilayah RAM non-kontigu). (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Coalescing menggabungkan dua blok bebas bersebelahan berukuran A dan B menjadi satu blok bebas tunggal berukuran A + B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih heap_1 atau statis penuh untuk sistem keselamatan deterministik; pilih heap_4 bila butuh alokasi dinamis terbatas saat startup; pilih heap_5 pada MCU seperti STM32F4/F7 atau ESP32 yang memiliki beberapa bank SRAM terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: STM32F407 memiliki 128 KB SRAM utama dan 64 KB CCM RAM yang terpisah alamatnya. Dengan heap_5 dan vPortDefineHeapRegions(), keduanya dapat digabung sebagai satu pool memori terkendali tanpa celah alamat. Latihan: Tentukan skema heap yang tepat untuk proyek dengan pembaruan task dinamis terbatas.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan linker script untuk menentukan alamat wilayah CCM/DTCM dirujuk ke Buku 60.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung dengan alokasi statis penuh pada Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memakai heap_2 untuk alokasi ukuran variabel acak yang cepat memicu fragmentasi parah karena tidak adanya fitur coalescing.</p>
  </details>
  <details>
  <summary><h3>C. Alokasi statis penuh (configSUPPORT_STATIC_ALLOCATION)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah alokasi statis penuh (configsupport_static_allocation) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang seluruh task, queue, semaphore, dan timer menggunakan array statis agar kebutuhan RAM diketahui pasti saat waktu kompilasi.</p>
  <h4>Poin bahasan</h4><p>configSUPPORT_STATIC_ALLOCATION = 1; xTaskCreateStatic(), xQueueCreateStatic(), StaticTask_t; vApplicationGetIdleTaskMemory(); deteksi kelebihan RAM saat linking. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan alokasi statis penuh: M_heap_runtime = 0 byte, dan seluruh penggunaan memori terlihat pasti di berkas peta linker (.map).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan dukungan statis, nonaktifkan configSUPPORT_DYNAMIC_ALLOCATION bila memungkinkan, implementasikan fungsi penyedia memori untuk task Idle dan Timer daemon, lalu audit bagian .bss/.data di berkas .map.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin pencetak 3D industri menuntut nol risiko out-of-memory di tengah operasi 48 jam. Dengan alokasi statis penuh untuk 6 task, 4 queue, dan 3 mutex, linker langsung menolak build bila total RAM melewati batas SRAM fisik MCU. Latihan: Konversi satu xTaskCreate() menjadi xTaskCreateStatic().</p>
  <h4>Batas Cakupan</h4><p>Menambah sedikit baris deklarasi variabel statis di tingkat modul.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan jangka panjang pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan struct StaticTask_t dan array stack sebagai variabel lokal di dalam main() alih-alih static/global.</p>
  </details>
  <details>
  <summary><h3>D. Fixed-block memory pool untuk transfer paket besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah fixed-block memory pool untuk transfer paket besar dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun alokator blok tetap O(1) yang dikombinasikan dengan queue pointer untuk mengirim payload besar tanpa menyalin ulang.</p>
  <h4>Poin bahasan</h4><p>Struktur pool N blok berukuran B byte; indeks blok bebas yang dilindungi queue/counting semaphore; zero-copy message passing; bebas fragmentasi selamanya. (White, 2024; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu alokasi dan pembebasan: O(1) konstan tanpa pencarian daftar bebas; total RAM pool = N × B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi pool dengan mengisi alamat seluruh blok ke dalam free_queue. Pengirim mengambil pointer dari free_queue, mengisi payload, lalu mengirim pointer ke data_queue; penerima memproses data lalu mengembalikan pointer ke free_queue.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task kamera atau akuisisi FFT memproduksi frame 1024 byte setiap 20 ms. Menggunakan 6 blok statis (6 KB) dan pengiriman pointer 4 byte memangkas waktu memcpy() sebesar 250× dibanding queue pass-by-copy. Latihan: Tambahkan penghitung double-free guard pada fungsi pengembalian blok.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan ukuran blok maksimum ditetapkan di awal sesuai payload terbesar.</p>
  <h4>Keterkaitan</h4><p>Mengatasi kelemahan pass-by-copy data besar yang dibahas pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Membocorkan blok pool pada cabang penanganan error karena lupa mengembalikan pointer ke free_queue.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan sisa heap dan hook kegagalan alokasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemantauan sisa heap dan hook kegagalan alokasi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang alat pantau kesehatan memori runtime untuk menangkap kebocoran dini dan kegagalan alokasi secara aman.</p>
  <h4>Poin bahasan</h4><p>xPortGetFreeHeapSize(); xPortGetMinimumEverFreeHeapSize(); vApplicationMallocFailedHook(); ambang peringatan sisa memori. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Margin memori minimum aman: M_min_ever ≥ 15% dari configTOTAL_HEAP_SIZE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan configUSE_MALLOC_FAILED_HOOK = 1 selama pengembangan; catat xPortGetMinimumEverFreeHeapSize() pada akhir uji ketahanan untuk mengkalibrasi ukuran heap riil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah perangkat IoT menunjukkan free heap stabil 12 KB pada awal operasi, namun menurun 128 byte setiap kali koneksi ulang terjadi. Pemantauan minimum-ever menangkap kebocoran sebelum crash hari ke-4. Latihan: Tulis handler MallocFailedHook yang menyimpan alamat pemanggil lalu memicu safe shutdown.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perangkat analisis heap berbasis PC seperti Valgrind.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari rangkaian uji integrasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyisakan malloc failed hook dalam keadaan loop kosong tanpa indikator kesalahan sehingga perangkat terlihat mati misterius.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Manajemen Daya Rendah dan Tickless Idle</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengurangan konsumsi energi sistem RTOS bertenaga baterai melalui mode sleep Cortex-M dan mekanisme tickless idle.</p>
  <details>
  <summary><h3>A. Masalah konsumsi daya dari interupsi tick periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah masalah konsumsi daya dari interupsi tick periodik dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa interupsi SysTick 1000 Hz terus-menerus membangunkan CPU dan menghambat penghematan daya mendalam.</p>
  <h4>Poin bahasan</h4><p>Energi per siklus bangun E_wake; durasi tidur rata-rata terpotong setiap 1 ms; perbandingan arus aktif vs arus Sleep/Stop mode pada MCU ARM Cortex-M. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rata-rata: P_avg = (E_active × T_active + E_sleep × T_sleep + E_tick) / T_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur profil arus pada osiloskop atau power profiler saat perangkat idle tanpa beban; jika muncul paku arus periodik setiap 1 ms yang mendominasi konsumsi dasar, aktifkan tickless idle.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Node sensor suhu baterai tidur 99% waktu. Pada STM32L4, arus Stop mode adalah 1 µA, namun membangunkan CPU setiap 1 ms untuk tick ISR menaikkan arus rata-rata ke sekitar 180 µA. Dengan tickless idle (bangun tiap 10 detik), arus rata-rata turun mendekati 2 µA. Latihan: Hitung estimasi umur baterai Li-ion 2000 mAh untuk kedua skenario.</p>
  <h4>Batas Cakupan</h4><p>Detail sirkuit regulator LDO/buck efisiensi tinggi berada pada cakupan Buku 66.</p>
  <h4>Keterkaitan</h4><p>Memperluas peran task Idle dari Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan mode sleep sederhana (WFI) memberikan daya mikroampere saat tick ISR 1 kHz masih menyala.</p>
  </details>
  <details>
  <summary><h3>B. Cara kerja Tickless Idle (configUSE_TICKLESS_IDLE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah cara kerja tickless idle (configuse_tickless_idle) dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan penghentian tick, penjadwalan timer bangun tunggal, dan kompensasi penghitung tick setelah CPU terbangun.</p>
  <h4>Poin bahasan</h4><p>vPortSuppressTicksAndSleep(); xExpectedIdleTime; pemrograman timer bangun untuk sisa waktu terdekat; pembaruan xTickCount menggunakan vTaskStepTick(). (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika xExpectedIdleTime ≥ configEXPECTED_IDLE_TIME_BEFORE_SLEEP (misal 2 tick), kernel mematikan tick, tidur selama Δt_sleep, lalu menambahkan sejumlah tick kompensasi saat bangun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh timer wakeup (LPTIM atau RTC) memiliki resolusi dan stabilitas yang cukup agar kompensasi vTaskStepTick() tidak memicu pergeseran waktu kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika seluruh task sedang vTaskDelay selama 500 ms dan tidak ada software timer lebih cepat, kernel memprogram timer bangun 500 ms lalu masuk mode Sleep. Setelah bangun tepat waktu (atau lebih cepat karena interupsi tombol), kernel menyesuaikan xTickCount secara otomatis. Latihan: Telusuri kasus race condition bila interupsi tiba tepat sebelum instruksi WFI.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kustom untuk mode Standby yang kehilangan isi SRAM memerlukan penyimpanan status terpisah.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan akurasi software timer (Bab 12) dan pengelolaan sumber jam (Bab 14C).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembaruan waktu akibat durasi wake-up clock PLL sehingga jam sistem melambat secara perlahan.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Low-Power Timer (LPTIM) dan RTC pada mode Stop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah integrasi low-power timer (lptim) dan rtc pada mode stop dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sumber timer berdaya ultra-rendah saat jam CPU utama dan SysTick dimatikan dalam mode Stop.</p>
  <h4>Poin bahasan</h4><p>Sumber jam LSE (32,768 kHz) atau LSI; keterbatasan SysTick yang ikut berhenti pada mode Stop; konfigurasi pre-sleep dan post-sleep processing hook. (Noviello, 2025; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi waktu LPTIM pada LSE 32,768 kHz: t_step = 1 / 32768 ≈ 30,52 µs per pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan makro configPRE_SLEEP_PROCESSING() untuk mematikan periferal sementara sebelum masuk Stop dan configPOST_SLEEP_PROCESSING() untuk memulihkan PLL serta clock bus sesudah bangun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada STM32L4, mengganti SysTick dengan LPTIM berjam kristal 32,768 kHz memungkinkan MCU masuk mode Stop 2 selama hingga 2 detik penuh di antara pembacaan sensor tanpa kehilangan hitungan tick FreeRTOS. Latihan: Hitung kesalahan pembulatan maksimum ketika mengonversi 1 ms tick ke kelipatan pulsa 32,768 kHz.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi fisik kristal LSE dan kapasitor beban dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik kernel dengan arsitektur board nyata (Buku 65).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan DMA atau peripheral UART tetap aktif sebelum masuk Stop mode sehingga menghalangi penghematan daya atau merusak byte transmisi.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi izin tidur (sleep lock) antar subsistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah koordinasi izin tidur (sleep lock) antar subsistem dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun penghitung referensi izin tidur agar task latar belakang tidak menidurkan MCU saat transfer komunikasi sedang berlangsung.</p>
  <h4>Poin bahasan</h4><p>Penghitung sleep_disable_count; API acquire_wake_lock() / release_wake_lock(); perlindungan critical section pada penghitung. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi boleh tidur mendalam: sleep_disable_count == 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap driver aktif (UART TX, SPI flash write, motor PWM) mengambil wake lock sebelum memulai transaksi dan melepaskannya di callback selesai atau akhir fungsi; Idle hook memeriksa penghitung ini sebelum memanggil mode Stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika task telemetri sedang mengirim paket 128 byte lewat UART, ia memegang wake lock sehingga mode Stop tidak mematikan baud generator di tengah karakter. Begitu TX selesai, lock dilepas dan MCU kembali tidur nyenyak. Latihan: Rancang mekanisme timeout pengaman jika satu driver lupa melepas wake lock.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi manajemen daya level aplikasi berbasis state machine.</p>
  <h4>Keterkaitan</h4><p>Berjalan beriringan dengan disiplin pelepasan kunci pada Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan flag boolean tunggal untuk izin tidur, sehingga ketika dua driver selesai tidak bersamaan, driver pertama mematikan tidur untuk driver kedua.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsumsi energi dan waktu bangun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi konsumsi energi dan waktu bangun dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pengukuran profil arus dinamis dan durasi bangun (wake-up latency) untuk memvalidasi anggaran daya baterai.</p>
  <h4>Poin bahasan</h4><p>Shunt resistor dan osiloskop diferensial; power analyzer; penghitungan muatan coulomb per siklus aktif; evaluasi trade-off efisiensi vs responsivitas. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi arus rata-rata teoretis: I_avg = (Q_active + I_sleep × T_sleep) / T_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam satu siklus penuh operasi termasuk bangun PLL, pembacaan sensor, transmisi, dan kembali tidur; integrasikan arus terhadap waktu untuk memperoleh nilai muatan riil (mAs) dan bandingkan terhadap spesifikasi baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika satu siklus aktif memakan 12 mA selama 25 ms (0,3 mAs), arus tidur 5 µA selama 9,975 s (0,05 mAs), maka I_avg = 0,35 mAs / 10 s = 35 µA. Pada baterai 1000 mAh (dengan derating 80%), umur pakai mencapai sekitar 2,6 tahun. Latihan: Hitung dampak penambahan waktu wake-up PLL 3 ms.</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi self-discharge baterai kimiawi pada suhu ekstrem tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metrik verifikasi daya untuk sistem tertanam lapangan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengukur arus tidur menggunakan multimeter digital murah yang mengalami voltage burden drop saat lonjakan arus transmisi aktif.</p>
  </details>
  <details>
  <summary><h3>F. Profil konsumsi daya task komunikasi nirkabel dan burst</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah profil konsumsi daya task komunikasi nirkabel dan burst dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran daya untuk skenario pemrosesan singkat namun berarus tinggi seperti WiFi/BLE atau penggerak selenoida.</p>
  <h4>Poin bahasan</h4><p>Energi burst E_burst = V × I_peak × t_burst; dampak interval pengiriman terhadap daya rata-rata; pengelompokan (batching) payload untuk mengurangi jumlah bangun radio. (Espressif Systems, 2026; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penghematan saat menggabungkan K paket menjadi 1 transmisi: penghematan waktu overhead radio sebesar (K - 1) × t_overhead.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahan data sensor dalam buffer statis RAM selama tidur singkat dan nyalakan radio hanya saat buffer terisi K sampel atau ada alarm darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyalakan WiFi ESP32 memakan rata-rata 120 mA selama 1,5 detik untuk koneksi dan kirim. Mengirim setiap menit memakan arus rata-rata 3 mA; mengelompokkan data dan mengirim tiap 10 menit memangkas arus rata-rata ke 0,3 mA. Latihan: Tentukan interval batch optimal bila alarm suhu kritis tetap harus dikirim seketika.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan protokol MQTT Keep-Alive dan koneksi TLS diulas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis daya tickless idle pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menjaga modul radio tetap menyala di mode aktif terus-menerus padahal pengiriman data hanya berlangsung 1 detik tiap jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengantar Dual-Core RTOS (ESP32 dan SMP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tantangan dan pola penjadwalan RTOS pada mikrokontroler dual-core seperti ESP32 dan ekstensi FreeRTOS SMP.</p>
  <details>
  <summary><h3>A. Arsitektur dual-core ESP32 dan pemisahan peran inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur dual-core esp32 dan pemisahan peran inti dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembagian tugas antara PRO_CPU (Core 0) dan APP_CPU (Core 1) pada port FreeRTOS Espressif.</p>
  <h4>Poin bahasan</h4><p>Core 0 biasanya menjalankan stack WiFi/Bluetooth; Core 1 untuk logika aplikasi dan kendali; fungsi xTaskCreatePinnedToCore(); afinitas inti (core affinity). (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memisahkan inti, utilisasi maksimum teoretis sistem naik menuju U_max = 2,0 namun dengan biaya sinkronisasi lintas-inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan loop kendali mesin atau pembacaan sensor kritis pada Core 1 agar tidak terganggu lonjakan interupsi WiFi/BLE pada Core 0; gunakan queue atau ring buffer untuk komunikasi lintas inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengendali printer atau robot mobile berbasis ESP32, menempatkan task PID motor di Core 1 mencegah jitter akibat transmisi paket WiFi pada Core 0. Latihan: Evaluasi apakah task web server perlu dipinned ke Core 0 atau dibiarkan mengambang.</p>
  <h4>Batas Cakupan</h4><p>Detail konfigurasi radio WiFi, MQTT, dan OTA dibahas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep single-core RTOS (Bab 1-14) dengan papan ESP32 pada Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan atau memblokir watchdog Core 0 menggunakan loop CPU padat berprioritas tinggi sehingga memicu Task Watchdog Reset.</p>
  </details>
  <details>
  <summary><h3>B. Spinlock dan critical section pada multi-core</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah spinlock dan critical section pada multi-core dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penonaktifan interupsi lokal saja tidak cukup melindungi data bersama di antara dua inti CPU.</p>
  <h4>Poin bahasan</h4><p>Instruksi atomik spinlock (portMUX_TYPE); taskENTER_CRITICAL(&amp;myMux) pada ESP-IDF; perbedaan blocking mutex vs busy-wait spinlock. (Espressif Systems, 2026; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Core 0 dan Core 1 mengakses variabel bersama secara simultan, penonaktifan interupsi di Core 0 tidak menghentikan Core 1; dibutuhkan spinlock perangkat keras bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan spinlock hanya untuk segmen kode super-pendek (beberapa siklus CPU); hindari mengunci spinlock berdurasi lama karena inti kedua akan berputar kosong (busy-wait) membuang daya dan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbarui struktur status motor 12 byte yang dibaca Core 0 (untuk telemetri JSON) dan ditulis Core 1 (dari loop kontrol) dilindungi portMUX_TYPE spinlock selama ~0,5 µs. Latihan: Jelaskan bahaya deadlock jika sebuah ISR mencoba mengambil spinlock yang sudah dipegang inti yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi lock-free wait-free lanjut lintas cache coherence domain.</p>
  <h4>Keterkaitan</h4><p>Memperluas materi critical section Bab 6 ke domain paralel sejati.</p>
  <h4>Kesalahan umum</h4><p>Menyalin pola taskENTER_CRITICAL() tanpa argumen dari Cortex-M ke ESP32 dual-core.</p>
  </details>
  <details>
  <summary><h3>C. Komunikasi lintas-inti dan latensi inter-processor interrupt</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah komunikasi lintas-inti dan latensi inter-processor interrupt dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan queue lintas-inti dan mekanisme Inter-Processor Interrupt (IPI) untuk menyinkronkan kejadian antara dua inti.</p>
  <h4>Poin bahasan</h4><p>xQueueSend() lintas inti pada FreeRTOS SMP/ESP-IDF; pemicu IPI untuk memicu context switch di inti seberang; overhead latensi sinkronisasi. (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi total lintas-inti: L_ipi = T_lock + T_copy + T_ipi_signal + T_cs_remote.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data berfrekuensi tinggi menjadi batch kecil sebelum dikirim melintasi batas inti guna meminimalkan frekuensi IPI dan persaingan spinlock internal queue.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim satu sampel ADC setiap 10 µs ke inti lain lewat queue menimbulkan beban IPI masif; mengumpulkan 20 sampel dalam buffer lokal lalu mengirim sekali setiap 200 µs memangkas overhead hingga 95%. Latihan: Tentukan ukuran batch optimal untuk laju 50 kSPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem heterogen MCU + FPGA atau AMP Linux + Cortex-M secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi transfer data Bab 7 dan Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pemetaan memori bersama DMA tanpa memperhatikan aturan cache flush atau invalidasi.</p>
  </details>
  <details>
  <summary><h3>D. Aspek afinitas inti pada pemakaian sumber daya lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aspek afinitas inti pada pemakaian sumber daya lokal dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bug ketergantungan FPU, interupsi periferal, dan register spesifik inti pada lingkungan dual-core.</p>
  <h4>Poin bahasan</h4><p>Pengaitan ISR ke inti tempat gpio_install_isr_service() atau timer diinisialisasi; migrasi task yang memakai FPU; pin-to-core sebagai mitigasi sederhana. (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah aman: inisialisasi dan jalankan handler interupsi periferal kritis pada inti yang sama dengan task konsumen utamanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat debugging glitch waktu nyata pada ESP32, lakukan pengujian dengan mengikat task kritis ke Core 1 untuk mengisolasi gangguan penjadwalan dari inti komunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan sensor ultrasonik mikrodetik pada Core 1 terganggu bila ISR dipasang di Core 0 yang sedang sibuk menjalankan SSL handshake. Memasang ISR dan task pada Core 1 menstabilkan hasil pengukuran. Latihan: Periksa dampak migrasi task ber-FPU pada ESP32 terhadap latency switch.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas fitur manajemen inti ESP32-S3 maupun RISC-V dual-core secara detail vendor.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan praktik pengembangan papan ESP32 di Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh task mengambang bebas (tskNO_AFFINITY) padahal driver menggunakan resource terikat inti.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar FreeRTOS SMP standar dan perbedaannya dengan AMP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengantar freertos smp standar dan perbedaannya dengan amp dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arsitektur Symmetric Multiprocessing (SMP) tunggal dari Asymmetric Multiprocessing (AMP) terpisah.</p>
  <h4>Poin bahasan</h4><p>Satu instance kernel SMP untuk N inti simetris; dua instance kernel terpisah (AMP) yang berkomunikasi via RPMsg/shared memory; batasan portabiltas API. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada SMP, scheduler memilih N task tertinggi dari satu Ready List bersama secara paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami apakah proyek memakai SMP resmi (FreeRTOS V11+, ESP-IDF modern) atau AMP (misal STM32H7 Cortex-M7 + Cortex-M4) karena pola sinkronisasi dan alat debugnya berbeda signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: STM32H745 memakai Cortex-M7 (480 MHz) dan Cortex-M4 (240 MHz) secara AMP: masing-masing memiliki kode dan RTOS terpisah yang berkomunikasi lewat Hardware Semaphore (HSEM) dan SRAM bersama. Latihan: Bandingkan kelebihan SMP vs AMP untuk desain robot dual-core.</p>
  <h4>Batas Cakupan</h4><p>Protokol IPC OpenAMP/RPMsg berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Penutup aspek paralelisme sebelum masuk ke konfigurasi praktis FreeRTOS pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh kode single-core lama otomatis aman dari race condition saat dijalankan pada FreeRTOS SMP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Implementasi dan Konfigurasi Praktis FreeRTOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyetelan berkas FreeRTOSConfig.h, integrasi lapisan abstraksi CMSIS-RTOS v2, dan pola pengorganisasian berkas proyek.</p>
  <details>
  <summary><h3>A. Anatomi dan parameter kunci FreeRTOSConfig.h</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anatomi dan parameter kunci freertosconfig.h dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi parameter dasar kernel secara tepat untuk keseimbangan kinerja, ukuran RAM, dan keamanan debug.</p>
  <h4>Poin bahasan</h4><p>configCPU_CLOCK_HZ, configTICK_RATE_HZ, configMAX_PRIORITIES, configMINIMAL_STACK_SIZE, configTOTAL_HEAP_SIZE, configUSE_PREEMPTION, configCHECK_FOR_STACK_OVERFLOW, configASSERT(). (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi awal Cortex-M4: f_tick = 1000 Hz, max_priorities = 8 (cukup untuk 95% sistem), stack check = 2 saat debug, configASSERT aktif saat uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau setiap makro konfigurasi dalam berkas FreeRTOSConfig.h; jangan menyalin mentah konfigurasi demo vendor karena sering mematikan proteksi atau memboroskan RAM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaktifkan configASSERT() segera menangkap kesalahan pemanggilan API FreeRTOS dari ISR berprioritas terlalu tinggi pada hari pertama pengujian, alih-alih berubah menjadi HardFault acak setelah produk dikirim. Latihan: Sesuaikan nilai configTOTAL_HEAP_SIZE untuk MCU dengan SRAM 32 KB.</p>
  <h4>Batas Cakupan</h4><p>Parameter khusus ekstensi MPU atau Tracealyzer ditinjau sebagai lampiran tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh parameter yang diperkenalkan sejak Bab 1 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan configASSERT() kosong di tahap pengembangan dan pengujian integrasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemanfaatan configASSERT dan penanganan HardFault</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemanfaatan configassert dan penanganan hardfault dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan perangkap kesalahan deterministik saat pelanggaran kontrak API RTOS atau akses memori ilegal terjadi.</p>
  <h4>Poin bahasan</h4><p>Definisi makro configASSERT(x) yang mematikan interupsi dan menyimpan info berkas/baris; pelacakan stacked PC/LR pada HardFault; pembedaan bug perangkat lunak vs masalah perangkat keras. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Saat assert gagal: simpan __FILE__, __LINE__, dan xTickCount ke buffer permanen sebelum menghentikan sistem pada kondisi aman (aktuator off).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada fase produksi, arahkan handler configASSERT() dan HardFault_Handler() untuk mematikan output PWM motor seketika, menyimpan informasi error ke backup RAM, dan memicu reset terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah motor sedang berjalan dan assert gagal pada task komunikasi, mematikan driver bridge terlebih dahulu di dalam assert handler mencegah lengan robot bergerak tak terkendali selama fase reboot. Latihan: Susun daftar periksa 4 langkah saat terjadi HardFault di dalam vListInsert().</p>
  <h4>Batas Cakupan</h4><p>Teknik decoding register CFSR/HFSR tingkat mendalam merujuk pada manual referensi ARM dan Buku 65.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pengujian ketahanan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaruh loop while(1){} kosong pada assert handler di produk lapangan tanpa mematikan aktuator atau memicu pemulihan.</p>
  </details>
  <details>
  <summary><h3>C. Struktur portabilitas CMSIS-RTOS v2 vs API native FreeRTOS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah struktur portabilitas cmsis-rtos v2 vs api native freertos dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi untung-rugi memakai pembungkus standar CMSIS-RTOS v2 dibandingkan memanggil API native FreeRTOS secara langsung.</p>
  <h4>Poin bahasan</h4><p>osThreadNew(), osMessageQueueNew(), osMutexNew(); abstraksi vendor (STM32CubeMX default); overhead pembungkus tipis; kehilangan beberapa fitur spesifik seperti direct notification penuh. (Noviello, 2025; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>API native memberikan akses fitur lengkap (task notification, event group kompleks, static allocation rapi); CMSIS-RTOS v2 mempermudah perpindahan ke RTX5 atau ThreadX.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu konvensi yang konsisten di seluruh repositori proyek; jangan mencampur pemanggilan osDelay() dengan vTaskDelay() di modul yang sama agar kode mudah dibaca dan diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek berbasis STM32 yang menargetkan migrasi masa depan ke Zephyr/ThreadX dapat membungkus driver dalam CMSIS-RTOS v2. Sebaliknya, proyek kecil yang ingin memaksimalkan efisiensi RAM dan fitur FreeRTOS lebih diuntungkan memakai API native. Latihan: Konversi satu deklarasi task osThreadNew ke xTaskCreateStatic.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan mendalam API Zephyr RTOS atau RT-Thread.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung dengan alur kerja STM32CubeIDE pada Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CMSIS-RTOS v2 tidak memiliki overhead sedikit pun atau 100% mendukung seluruh ekstensi FreeRTOS tanpa pengecualian.</p>
  </details>
  <details>
  <summary><h3>D. Organisasi kode modular dan pemisahan aplikasi dari kernel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah organisasi kode modular dan pemisahan aplikasi dari kernel dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur folder firmware agar modul logika kendali, driver perangkat keras, dan pembungkus RTOS mudah diuji secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Pemisahan berkas logika murni (host-testable) dari kode task RTOS; pola modul *_task.c; penghindaran inklusi FreeRTOS.h di berkas algoritma inti. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio cakupan uji: makin sedikit ketergantungan header RTOS di berkas algoritma (PID, filter, parser), makin tinggi kemudahan unit test di PC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat satu berkas main_rtos.c sebagai pengatur perakitan (composition root) yang mendeklarasikan seluruh queue/mutex dan menyuntikkan handle tersebut ke fungsi inisialisasi tiap modul task.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul pid_controller.c hanya berisi perhitungan matematika C murni tanpa header FreeRTOS; modul motor_task.c memanggil pid_update() di dalam loop vTaskDelayUntil(). Latihan: Rancang pohon direktori firmware untuk mesin pemilah optik.</p>
  <h4>Batas Cakupan</h4><p>Strategi unit test host dan CI/CD firmware dibahas lengkap pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 64 dengan metode verifikasi perangkat lunak Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menyebarkan panggilan API RTOS dan pembuatan queue secara acak di dalam puluhan berkas driver rendah.</p>
  </details>
  <details>
  <summary><h3>E. Strategi migrasi dari kode bare-metal ke RTOS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah strategi migrasi dari kode bare-metal ke rtos dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah pemindahan bertahap agar aplikasi bare-metal yang sudah bekerja dapat dipindahkan ke RTOS tanpa memicu regresi.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: isolasi loop utama ke satu task tunggal; Langkah 2: pecah modul asinkron lambat (komunikasi/UI); Langkah 3: pisahkan kontrol kritis dengan vTaskDelayUntil; Langkah 4: ganti flag global dengan IPC. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip migrasi aman: setiap tahap wajib lolos uji fungsi dan pengukuran waktu sebelum beralih ke tahap berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menulis ulang seluruh sistem sekaligus; pindahkan satu tanggung jawab besar per siklus commit agar sumber bug regresi mudah dilokalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aplikasi kontrol pemanas bare-metal dipindahkan dalam 4 commit: pertama seluruh super-loop dijadikan vMainTask, kedua layar LCD dipindah ke task sendiri berprioritas rendah, ketiga pembacaan sensor dipindah ke timer periodik, keempat proteksi suhu lebih dipisah ke task prioritas tertinggi. Latihan: Susun rencana migrasi 3 langkah untuk proyek logger Arduino.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konversi otomatis kode menggunakan perangkat lunak generator.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup siklus implementasi praktis sebelum pengujian pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan seluruh kode bare-metal ke 10 task baru sekaligus di hari pertama sehingga muncul belasan race condition serentak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Debugging, Profiling, dan Diagnostik Runtime RTOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode sistematis untuk melacak bug konkurensi, memetakan profil beban CPU per task, dan memvisualisasikan jejak eksekusi.</p>
  <details>
  <summary><h3>A. Pengumpulan statistik waktu jalan (runtime stats) per task</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengumpulan statistik waktu jalan (runtime stats) per task dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur persentase pemakaian CPU aktual untuk setiap task menggunakan timer beresolusi tinggi yang lebih cepat dari tick.</p>
  <h4>Poin bahasan</h4><p>configGENERATE_RUN_TIME_STATS = 1; vTaskGetRunTimeStats(); timer statistik minimal 10× hingga 20× lebih cepat dari f_tick (misal 10-50 µs); penghitung overflow 32-bit. (Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi task i: U_i = (T_run_i / T_total_timer) × 100%, dengan syarat f_stat ≥ 10 × f_tick agar resolusi cukup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan DWT-&gt;CYCCNT atau hardware timer 100 kHz sebagai basis waktu statistik; jalankan sistem pada beban puncak selama 60 detik lalu cetak tabel statistik melalui konsol UART diagnostik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan runtime stats menunjukkan task kontrol PID memakai 14%, task komunikasi CAN 8%, task HMI OLED 42%, dan task Idle 36%. Temuan HMI yang terlalu berat memandu optimasi pembaruan layar hanya pada piksel yang berubah. Latihan: Hitung kapan penghitung 32-bit pada timer 1 MHz akan mengalami overflow.</p>
  <h4>Batas Cakupan</h4><p>Menambah sedikit overhead pada setiap context switch; nonaktifkan pada rilis produksi ekstrem bila tidak diperlukan.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi estimasi utilisasi teoretis dari Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan xTaskGetTickCount() sebagai timer statistik sehingga semua task berdurasi di bawah 1 ms terbaca 0%.</p>
  </details>
  <details>
  <summary><h3>B. Visualisasi garis waktu (trace) untuk melacak bug interaksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah visualisasi garis waktu (trace) untuk melacak bug interaksi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca diagram garis waktu eksekusi task, ISR, dan objek IPC untuk mendiagnosis jitter, inversion, serta bottleneck.</p>
  <h4>Poin bahasan</h4><p>Perekaman event kernel (task switch, queue send/take, ISR enter/exit); alat visualisasi seperti Tracealyzer, SEGGER SystemView, atau OpenOCD/RTT; mode snapshot vs streaming. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead perekaman event per titik trace harus dijaga &lt; 1 hingga 2 µs agar tidak mengubah perilaku waktu nyata (probe effect).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan buffer trace snapshot di SRAM internal, picu berhenti otomatis (trigger) saat anomali seperti timeout mutex terjadi, lalu unggah buffer lewat debugger SWD untuk diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangkapan trace memperlihatkan lonjakan keterlambatan loop PID tepat ketika task SD card melakukan operasi erase blok selama 18 ms sambil memicu interupsi DMA prioritas sama. Latihan: Identifikasi tanda visual deadlock dan livelock pada grafik timeline trace.</p>
  <h4>Batas Cakupan</h4><p>Pembelian lisensi alat komersial bukan prasyarat wajib; alternatif RTT open-source tetap dapat dipakai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik tracing dengan debugging SWD/JTAG di Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perintah printf() UART untuk mendebug bug konkurensi milidetik, karena latensi printf justru menyembunyikan atau mengubah urutan race condition.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa diagnostik bug RTOS paling umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa diagnostik bug rtos paling umum dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan alur pelacakan terstruktur untuk mempercepat isolasi stack overflow, prioritas ISR salah, dan kebocoran memori.</p>
  <h4>Poin bahasan</h4><p>Gejala HardFault acak -> cek stack HWM; gejala sistem macet tanpa reset -> cek deadlock &amp; assert; gejala assert di ISR -> cek prioritas NVIC; gejala memori turun perlahan -> cek free heap. (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan isolasi 4 langkah: (1) pastikan tidak ada stack overflow, (2) verifikasi prioritas NVIC terhadap MAX_SYSCALL, (3) periksa urutan mutex, (4) pantau minimum-ever free heap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah verifikasi satu per satu menggunakan debugger SWD dan simpan tangkapan nilai register PC, LR, dan pxCurrentTCB sebelum memodifikasi kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah perangkat mengalami reboot mendadak hanya saat suhu tinggi. Pengecekan HWM membuktikan task log error hanya menyisakan 4 byte stack; saat pesan error ekstra panjang muncul, stack menimpa TCB tetangga. Latihan: Diagnosa penyebab freeze ketika hanya satu task tertentu berhenti merespons.</p>
  <h4>Batas Cakupan</h4><p>Analisis kegagalan perangkat keras akibat ESD atau drop tegangan catu daya dibahas di Buku 66.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan seluruh mekanisme proteksi Bab 2D, 6B, 11, dan 13E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambah ukuran delay secara acak (trial-and-error) untuk menutupi gejala race condition tanpa mencari akar masalah.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian beban puncak (stress testing) dan uji ketahanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengujian beban puncak (stress testing) dan uji ketahanan dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skenario pengujian terarah yang memaksa sistem beroperasi di kondisi terburuk secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Injeksi burst interupsi sintetis; pengisian penuh queue dan pool; pengujian batas overflow tick; burn-in 24 hingga 72 jam dengan pemantauan otomatis. (White, 2024; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus ketahanan: 0 assert, 0 stack overflow, 0 watchdog reset, 0 kebocoran heap, dan jitter maksimum ≤ batas spesifikasi selama durasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan mode uji sementara yang membangkitkan trafik pesan sintetis 1,5× beban normal untuk memverifikasi apakah mekanisme backpressure dan timeout bekerja tanpa merusak task kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem konveyor diuji dengan menggandakan laju kedatangan botol palsu selama 24 jam sambil menarik kabel sensor secara acak; log diagnostik membuktikan seluruh alarm timeout pulih bersih tanpa kebocoran memori. Latihan: Rancang 3 kasus stress test untuk node kontrol berbasis ESP32.</p>
  <h4>Batas Cakupan</h4><p>Otomatisasi pengujian Hardware-in-the-Loop (HIL) di pipeline CI diulas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti mutu sebelum studi kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengujian hanya dalam kondisi laboratorium tenang selama 5 menit lalu menyimpulkan firmware siap dipasang di pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan fault logging non-volatil untuk investigasi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengelolaan fault logging non-volatil untuk investigasi lapangan dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pencatatan pasca-insiden yang ringan agar kegagalan langka di lokasi pelanggan tetap dapat dianalisis.</p>
  <h4>Poin bahasan</h4><p>Buffer melingkar di bagian SRAM .noinit; integritas CRC32; pencatatan kode kesalahan, alamat PC saat crash, tick terakhir, dan ID task aktif; pembacaan aman saat boot berikutnya. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Format entri ringkas (16-32 byte): {magic, timestamp, fault_code, task_id, pc, lr, crc32}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan struktur log crash pada alamat SRAM yang tidak dinolkan oleh startup code; pada saat reset selesai, periksa apakah magic dan CRC valid, lalu kirim atau simpan rekaman ke memori non-volatil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sebuah pompa industri mengalami reset di lapangan tanpa debugger terpasang, log .noinit merekam fault=STACK_OVF, task_id=TASK_MODBUS, dan nilai PC yang menunjuk tepat ke fungsi parser paket rusak. Latihan: Definisikan struktur C untuk log crash 24 byte lengkap dengan verifikasi CRC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enkripsi atau unggahan telemetri cloud (dibahas pada Buku 67).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus observabilitas RTOS dari pengembangan hingga lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi penulisan Flash langsung di dalam HardFault handler yang berisiko merusak sektor Flash bila tegangan sedang turun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Arsitektur RTOS Mesin Mekatronika</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh prinsip RTOS dalam satu rancangan sistem pengendali mesin industri multi-laju dari spesifikasi hingga validasi waktu.</p>
  <details>
  <summary><h3>A. Spesifikasi kebutuhan dan dekomposisi task mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah spesifikasi kebutuhan dan dekomposisi task mesin dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan fungsional sebuah lengan robot pemilah atau konveyor presisi ke dalam daftar task RTOS lengkap.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi laju: loop kontrol motor 1 kHz, akuisisi sensor IMU/encoder 500 Hz, komunikasi CAN/Modbus 50 Hz, state machine keselamatan 100 Hz, HMI/logging 5 Hz. (Barry, 2016; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan tepat 5 task aplikasi + 1 gatekeeper UART + task Idle dan Timer daemon = total 8 task terkelola.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap task, tulis kontrak lengkap: periode/pemicu, estimasi C_i, tenggat D_i, prioritas, ukuran stack, dan daftar objek IPC yang disentuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task Control (T=1 ms, D=1 ms, p=6, stack 1024 B), Task Safety (T=10 ms, D=10 ms, p=7 tertinggi, stack 768 B), Task Sensor (T=2 ms, D=2 ms, p=5, stack 768 B), Task Comm (T=20 ms, D=20 ms, p=3, stack 1536 B), Task HMI/Log (T=200 ms, D=200 ms, p=2, stack 1536 B). Latihan: Tambah satu task pembaruan telemetri nirkabel tanpa mengganggu prioritas 5 hingga 7.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan torsi mekanik dan pemilihan motor tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh konsep dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan seluruh subsistem terpisah tanpa kontrak prioritas dan tenggat waktu yang tertulis.</p>
  </details>
  <details>
  <summary><h3>B. Peta IPC, mutex, dan verifikasi bebas deadlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta ipc, mutex, dan verifikasi bebas deadlock dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang aliran data antar-task tanpa race condition serta memverifikasi tidak adanya siklus kunci ganda.</p>
  <h4>Poin bahasan</h4><p>Aliran sensor-ke-kontrol (mailbox), kontrol-ke-safety (event group/notification), comm-ke-safety (queue), dan akses log (gatekeeper UART). (Barry, 2016; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah mutex pada jalur kontrol kritis (p=5, 6, 7) dijaga = 0 agar blocking term B_i mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan graf ketergantungan antar-task dan verifikasi secara eksplisit bahwa tidak ada panah bolak-balik yang bersifat blocking antara dua task.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task Sensor menulis pembacaan sudut terbaru ke mailbox overheat-free; Task Control membacanya dengan xQueuePeek(timeout=0) sehingga tidak pernah tertahan oleh task mana pun. Latihan: Periksa apakah pengiriman perintah emergency-stop lewat event group aman terhadap burst pesan komunikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enkripsi payload komunikasi CAN atau Ethernet industri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip bebas-deadlock dari Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menaruh pembacaan layar HMI dan sensor kendali pada satu mutex bus SPI yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran memori SRAM/Flash dan verifikasi alokasi statis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anggaran memori sram/flash dan verifikasi alokasi statis dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel anggaran memori total yang mencakup kernel, stack seluruh task, queue, mailbox, serta margin keamanan.</p>
  <h4>Poin bahasan</h4><p>Target MCU referensi: ARM Cortex-M4F 168 MHz dengan 128 KB SRAM dan 512 KB Flash; seluruh objek RTOS memakai StaticTask_t dan StaticQueue_t. (Yiu, 2013; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Total RAM RTOS = Σ (stack_i + sizeof(TCB_t)) + Σ buffer_IPC + overhead_kernel; target utilisasi total ≤ 75% SRAM fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar anggaran memori per komponen, jumlahkan terhadap kapasitas perangkat keras, lalu konfirmasikan angka aktualnya terhadap keluaran berkas .map hasil kompilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total 8 task (~7,5 KB stack + ~0,8 KB TCB = 8,3 KB), buffer IPC (~1,2 KB), kernel statis (~0,5 KB), sehingga total RAM RTOS hanya ~10 KB (7,8% dari 128 KB SRAM), menyisakan ruang melimpah bagi buffer aplikasi dan DMA. Latihan: Sesuaikan anggaran bila proyek diturunkan ke MCU dengan 20 KB SRAM.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kompresi gambar atau aset font HMI berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode alokasi statis penuh dari Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung ruang stack ISR utama (MSP) di berkas linker saat memetakan anggaran SRAM.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Response Time Analysis dan anggaran overhead lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi response time analysis dan anggaran overhead lengkap dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan perhitungan RTA akhir lengkap termasuk overhead context switch, tick ISR, dan blocking term maksimum.</p>
  <h4>Poin bahasan</h4><p>Pemasukan nilai C_i terukur dari DWT cycle counter, C_cs = 10 µs, C_tick = 15 µs; uji kelulusan R_i ≤ D_i untuk seluruh task kritis. (Buttazzo, 2011; Laplante &amp; Ovaska, 2011)</p>
  <h4>Definisi &amp; notasi</h4><p>R_i^(k+1) = (C_i + 2C_cs) + B_i + ceil(R_i^(k)/T_tick)×C_tick + Σ_{j∈hp(i)} ceil(R_i^(k)/T_j)×(C_j + 2C_cs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu respons satu per satu mulai dari task prioritas tertinggi hingga terendah; sisakan margin minimal 25% antara R_i akhir dan tenggat D_i untuk menyerap variasi masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task Safety (C=60 µs, T=10 ms, p=7) memberi R=95 µs (margin 99%). Task Control (C=180 µs, T=1 ms, p=6) dipreempti Safety maksimal sekali memberi R=295 µs ≤ 1000 µs (margin 70,5%). Task Sensor (C=200 µs, T=2 ms, p=5) dengan C_eff=220 µs, tick 15 µs, Control C_eff=200 µs, dan Safety C_eff=80 µs konvergen pada R=515 µs ≤ 2000 µs (margin 74,25%). Latihan: Hitung batas maksimum C_control sebelum sistem gagal schedulable.</p>
  <h4>Batas Cakupan</h4><p>Skenario ekstrem cache miss penuh diasumsikan sudah masuk dalam pengukuran WCET C_i.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus akhir dari Bab 4D, Bab 5E, dan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Meluluskan analisis waktu hanya dengan melihat total utilisasi 45% tanpa memverifikasi respons masing-masing task terhadap tenggatnya.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan pengujian, dokumentasi, dan transisi ke produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta jalan pengujian, dokumentasi, dan transisi ke produksi dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist serah terima desain RTOS menuju verifikasi perangkat lunak lanjut dan pemeliharaan jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi tabel task dan peringkat kunci; rencana burn-in 72 jam; pengujian kehilangan catu daya mendadak; verifikasi log .noinit; handoff ke tahap CI/CD. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist gerbang rilis: 100% task memiliki HWM ≥ 25% bebas; 0 assert; 0 peringatan kompilator; RTA terdokumentasi dan terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan seluruh tabel desain (task, IPC, memori, RTA) ke dokumen arsitektur firmware yang disimpan bersama kode sumber agar setiap perubahan masa depan dievaluasi dampaknya terhadap pewaktuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum rilis versi 1.0, tim menjalankan uji beban penuh selama 72 jam, mengekstrak statistik CPU dan HWM akhir, lalu membandingkan hasilnya terhadap prediksi tabel RTA awal. Selisih deviasi kurang dari 8% menandakan arsitektur siap produksi. Latihan: Susun daftar 5 item audit sebelum menambahkan fitur jaringan baru pada Buku 67.</p>
  <h4>Batas Cakupan</h4><p>Integrasi MQTT/WiFi/OTA dilanjutkan pada Buku 67, dan otomatisasi rilis/pengujian CI dilanjutkan pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Buku 64 sekaligus penghubung ke Buku 65, 67, dan 68.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dokumen arsitektur RTOS hanya dibuat saat proyek dimulai dan tidak pernah diperbarui setelah revisi firmware.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa audit akhir struktur RTOS sebelum rilis lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa audit akhir struktur rtos sebelum rilis lapangan dalam konteks RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan ringkasan kendali mutu praktis yang dapat dijalankan tim rekayasa untuk memverifikasi desain RTOS secara menyeluruh.</p>
  <h4>Poin bahasan</h4><p>Verifikasi statis (tidak ada penanda tugas tertunda, peringatan -Wall -Wextra = 0); verifikasi prioritas NVIC; verifikasi bebas deadlock; verifikasi HWM dan heap; verifikasi RTS/RTA. (White, 2024; Barry, 2016)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria gerbang rilis: 100% item daftar periksa bernilai LULUS sebelum firmware dikemas untuk uji lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit peer-review bersama satu rekan rekayasa menggunakan tabel checklist berikut dan tandai setiap metrik terukur (HWM terendah, C_max teramati, nilai U total).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama audit rilis V1.2 ditemukan satu pemanggilan printf() tersisa di task prioritas tinggi dan satu mutex tanpa timeout. Keduanya diperbaiki sebelum uji burn-in akhir dijalankan. Latihan: Sesuaikan checklist untuk proyek dengan standar keselamatan lebih ketat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proses audit sertifikasi formal IEC 61508 atau DO-178C.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional seluruh rangkaian Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan audit akhir karena tekanan tenggat rilis sehingga masalah memori baru terungkap di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Barry, R. (2016). <em>Mastering the FreeRTOS Real Time Kernel: A Hands-On Tutorial Guide</em>. Real Time Engineers Ltd.</li>
  <li>Buttazzo, G. C. (2011). <em>Hard Real-Time Computing Systems: Predictable Scheduling Algorithms and Applications</em> (3rd ed.). Springer. ISBN 978-1-4614-0675-4.</li>
  <li>Espressif Systems. (2026). <em>ESP32 Technical Reference Manual</em> (Version 5.9). Espressif Systems. https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf</li>
  <li>Laplante, P. A., &amp; Ovaska, S. J. (2011). <em>Real-Time Systems Design and Analysis: Tools for the Practitioner</em> (4th ed.). Wiley-IEEE Press. ISBN 978-0-470-76864-8.</li>
  <li>Noviello, C. (2025). <em>Mastering STM32</em> (2nd ed.). Leanpub. https://leanpub.com/mastering-stm32-2nd</li>
  <li>White, E. (2024). <em>Making Embedded Systems: Design Patterns for Great Software</em> (2nd ed.). O'Reilly Media. ISBN 978-1-0981-5154-6.</li>
  <li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (3rd ed.). Newnes/Elsevier. ISBN 978-0-12-408082-9.</li>
</ul>
</details>
