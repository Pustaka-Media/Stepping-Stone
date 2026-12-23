<h1>RTOS dari Dalam: Task, Scheduler, dan Sinkronisasi</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika<br>
<strong>Rumpun:</strong> Sistem Tertanam dan Mikrokontroler<br>
<strong>Buku:</strong> 64</p>

<h2>Daftar Bab Buku 64</h2>

<p><strong>Batas Cakupan:</strong> Real-time operating system: task dan state (ready, running, blocked, suspended); scheduler preemptive dan prioritas; context switch dan overhead; komunikasi antar-task: queue, mailbox, event/flag groups; sinkronisasi: semaphore biner/counting, mutex, priority inversion dan inheritance; deadlock dan pencegahannya; software timer; memori statis versus dinamis di RTOS; contoh FreeRTOS; analisis penggunaan RTOS vs bare-metal. <strong>TIDAK</strong> membahas Linux embedded secara mendalam (milik cabang Sistem Operasi dan Arsitektur Komputer di bidang 08 ILMU KOMPUTER), tidak membahas sertifikasi safety RTOS (IEC 61508 detail di luar cakupan seri ini), dan tidak membahas RTOS komersial per-vendor detail (di luar cakupan seri ini).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Barry, R., &amp; The FreeRTOS Team (2024). <em>Mastering the FreeRTOS Real Time Kernel: A Hands-On Tutorial Guide</em> (Release v1.1.0, FreeRTOS V10.6.2). FreeRTOS Documentation.<br>
2. Liu, C. L., &amp; Layland, J. W. (1973). Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment. <em>Journal of the ACM</em>, 20(1), 46-61.<br>
3. Silberschatz, A., Galvin, P. B., &amp; Gagne, G. (2018). <em>Operating System Concepts</em> (ed. ke-10). John Wiley &amp; Sons.</p>

<details>
<summary><h2>Bab 1: Fondasi Sistem Waktu-Nyata dan Arsitektur Kernel RTOS</h2></summary>
<p><strong>Catatan:</strong> Dasar sistem waktu-nyata dan batas cakupan RTOS mikrokontroler.</p>
  <details>
  <summary><h3>A. Karakteristik Hard, Firm, dan Soft Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kategori tenggat waktu-nyata pada sistem tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa waktu-nyata bukan berarti sekadar cepat, melainkan deterministik dan tepat tenggat.</p>
  <h4>Poin bahasan</h4><p>Definisi hard real-time (gagal tenggat = bahaya/kegagalan sistem), firm (hasil lewat tenggat tidak berguna), dan soft (kualitas menurun).</p>
  <h4>Definisi &amp; notasi</h4><p>Deadline (D): batas waktu maksimum penyelesaian satu tugas sejak dilepas (release time).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat ketepatan waktu-nyata: waktu respons aktual R_i &lt;= D_i untuk seluruh tugas kritis i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontrol arus motor 10 kHz memiliki periode T = 100 us; jika WCET + jitter = 85 us maka R &lt;= D (aman). Latihan: klasifikasikan kontrol airbag, tampilan LCD suhu, dan dekoder audio ke hard/firm/soft (kunci: hard, soft, firm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi safety IEC 61508 secara detail.</p>
  <h4>Keterkaitan</h4><p>Membuka ruang lingkup Buku 64 pada sistem tertanam mikrokontroler. Sumber: Liu &amp; Layland (1973); Barry (2024), Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Bare-Metal Superloop vs Kernel RTOS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan alur eksekusi superloop sederhana dengan kernel multitasking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas kompleksitas superloop dan nilai tambah penjadwalan berbasis task.</p>
  <h4>Poin bahasan</h4><p>Pola superloop (while(1) + ISR); masalah blocking panjang; struktur kernel RTOS dengan tick dan ready list.</p>
  <h4>Definisi &amp; notasi</h4><p>Superloop: pola pemrograman tunggal tanpa kernel yang memanggil fungsi secara berurutan di dalam loop utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Worst-case latency superloop mendekati jumlah waktu eksekusi seluruh cabang loop (sum C_i), sedangkan RTOS preemptive membatasi latensi tugas prioritas tinggi hanya pada waktu switch + blocking singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 4 fungsi masing-masing 5 ms, 8 ms, 20 ms, dan 2 ms di superloop memberi latensi maksimum 35 ms; dengan RTOS preemptive tugas 2 ms tetap berjalan dalam &lt; 1 ms setelah dipicu. Latihan: kapan superloop lebih cocok daripada RTOS (kunci: saat tugas sedikit, RAM sangat kecil, dan tidak ada blocking panjang).</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif keputusan akhir diperdalam pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan task dan scheduler di Bab 2-4. Sumber: Barry (2024), Bab 1 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Kernel Microkernel vs Monolitik Tertanam</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ukuran dan tanggung jawab inti sebuah kernel RTOS mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan kernel RTOS berukuran kecil (beberapa KB flash/RAM) dan terpisah dari driver kompleks.</p>
  <h4>Poin bahasan</h4><p>Layanan inti (penjadwalan, sinkronisasi, komunikasi antar-task, timer); pemisahan dari protokol jaringan/filesystem.</p>
  <h4>Definisi &amp; notasi</h4><p>RTOS Kernel: perangkat lunak sistem ringan yang mengelola waktu CPU, status task, dan sinkronisasi deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jejak memori tipikal kernel inti FreeRTOS hanya ~5-12 KB flash tergantung fitur yang diaktifkan di FreeRTOSConfig.h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mikrokontroler dengan 64 KB flash masih menyisakan ~52 KB bagi kode aplikasi jika kernel inti memakan 12 KB (18,75% flash). Latihan: sebutkan 3 layanan inti kernel RTOS (kunci: scheduler, queue/IPC, semaphore/mutex).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kernel Linux embedded (cabang Sistem Operasi bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur kernel ke konfigurasi memori di Bab 12. Sumber: Barry (2024), Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Peran Tick Interrupt dan Granularitas Waktu</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana detak sistem (system tick) menggerakkan penjadwalan periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan frekuensi tick (mis. 100 Hz vs 1000 Hz) dan kompromi antara resolusi waktu vs overhead CPU.</p>
  <h4>Poin bahasan</h4><p>Hardware timer SysTick; increment xTickCount; evaluasi wake-up daftar tugas blocked; konsep tickless idle.</p>
  <h4>Definisi &amp; notasi</h4><p>Tick Period (T_tick): interval waktu tetap antara dua interupsi penjadwalan kernel (T_tick = 1 / configTICK_RATE_HZ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 1000 Hz, T_tick = 1 ms; pada 100 Hz, T_tick = 10 ms. Beban CPU tick = (t_tick_isr / T_tick) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika ISR tick butuh 5 us dan T_tick = 1 ms (1000 Hz), overhead CPU hanya 0,5%; jika dinaikkan ke 10 kHz (100 us), overhead melonjak ke 5%. Latihan: hitung resolusi delay minimum pada 200 Hz (kunci: 5 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail register hardware timer per vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan delay periodik di Bab 3 dan software timer di Bab 11. Sumber: Barry (2024), Bab 4 &amp; 6.</p>
  <h4>Kesalahan umum</h4><p>Menyetel frekuensi tick terlalu tinggi (mis. 10 kHz) pada MCU lambat sehingga CPU habis hanya untuk melayani interupsi tick.</p>
  </details>
  <details>
  <summary><h3>E. Peta Cakupan Buku 64 dan Batasan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas materi agar fokus pada mekanisme dalam RTOS mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antar bab dari task, scheduler, IPC, sinkronisasi, hingga studi kasus FreeRTOS.</p>
  <h4>Poin bahasan</h4><p>Cakupan dalam (task, preemptive, context switch, queue, semaphore, mutex, deadlock, timer, memori, FreeRTOS); luar cakupan (Linux embedded, sertifikasi IEC 61508, detail RTOS komersial).</p>
  <h4>Definisi &amp; notasi</h4><p>Determinisme: kemampuan sistem menjamin batas atas waktu respons terburuk secara konsisten dan dapat dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Model Task (Bab 2-3) -&gt; Penjadwalan &amp; Context Switch (Bab 4-6) -&gt; IPC &amp; Sinkronisasi (Bab 7-10) -&gt; Timer, Memori, FreeRTOS &amp; Evaluasi (Bab 11-18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem kontrol robot menggunakan FreeRTOS di MCU untuk loop real-time, sementara antarmuka web berada di komputer terpisah. Latihan: sebutkan 2 topik di luar cakupan Buku 64 (kunci: Linux embedded mendalam dan sertifikasi IEC 61508 detail).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail internal RTOS komersial per-vendor.</p>
  <h4>Keterkaitan</h4><p>Menutup bab orientasi menuju anatomi task di Bab 2. Sumber: Barry (2024), Bab 1 &amp; 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Task, Stack, dan Task Control Block (TCB)</h2></summary>
<p><strong>Catatan:</strong> Anatomi internal sebuah task dan isolasi memori stack di RTOS.</p>
  <details>
  <summary><h3>A. Anatomi Task Function dan Loop Tak Berbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur fungsi C sebuah task yang tidak boleh return sembarangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami parameter void*, struktur while(1) dengan titik blocking, dan alasan task tidak boleh kembali ke caller.</p>
  <h4>Poin bahasan</h4><p>Signature fungsi task; titik yield/blocking (vTaskDelay, xQueueReceive); penghapusan task aman dengan vTaskDelete(NULL).</p>
  <h4>Definisi &amp; notasi</h4><p>Task: utas eksekusi independen yang memiliki prioritas, stack pribadi, dan satu blok kendali (TCB) di dalam kernel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur wajib: inisialisasi lokal -&gt; loop while(1) -&gt; eksekusi kerja -&gt; panggilan blocking/delay agar CPU dapat diserahkan ke task lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task pembaca sensor menjalankan baca I2C lalu memanggil vTaskDelay(pdMS_TO_TICKS(50)) sehingga statusnya berpindah ke Blocked selama 50 ms. Latihan: apa akibatnya jika task prioritas tinggi tidak pernah memanggil API blocking (kunci: starvation pada seluruh task prioritas lebih rendah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multithreading POSIX pthread Linux.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar transisi state task di Bab 3. Sumber: Barry (2024), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuat fungsi task tanpa loop tak berbatas sehingga jatuh keluar dari fungsi dan memicu crash CPU.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Task Control Block (TCB)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi field kunci yang disimpan kernel di dalam TCB tiap task.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana kernel menyimpan status, prioritas, pointer stack, dan node antrean pada tiap task.</p>
  <h4>Poin bahasan</h4><p>pxTopOfStack (wajib di offset pertama untuk assembly context switch); uxPriority; xStateListItem; xEventListItem; nama task.</p>
  <h4>Definisi &amp; notasi</h4><p>TCB (Task Control Block): struktur data metadata yang mewakili identitas dan keadaan runtime lengkap satu task.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total RAM per task = sizeof(TCB) + ukuran_stack_byte (tergantung arsitektur CPU dan fitur konfigurasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika sizeof(TCB) = 96 byte dan stack dialokasikan 256 word (32-bit = 1024 byte), total RAM 1 task = 96 + 1024 = 1120 byte. Latihan: hitung total RAM untuk 5 task identik tersebut (kunci: 5600 byte).</p>
  <h4>Batas Cakupan</h4><p>Field spesifik vendor RTOS lain dapat berbeda nama tetapi fungsinya setara.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung oleh mekanisme context switch di Bab 6. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Stack Pribadi dan Perhitungan Ukuran Stack</h3></summary>
  <p><strong>Catatan:</strong> Menentukan alokasi stack aman agar tidak terjadi overflow atau pemborosan RAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pemakaian stack variabel lokal, frame panggilan fungsi, dan penyimpanan register context switch.</p>
  <h4>Poin bahasan</h4><p>Faktor pemakaian (kedalaman call tree, array lokal besar, printf, context ISR); satuan word vs byte di FreeRTOS; margin aman 20-30%.</p>
  <h4>Definisi &amp; notasi</h4><p>Stack High Water Mark: jumlah sisa ruang stack minimum yang pernah tercatat selama task berjalan (semakin dekat ke 0, semakin rawan overflow).</p>
  <h4>Rumus &amp; prosedur</h4><p>Stack_aman = ceil(1,25 x (stack_panggilan_terdalam + stack_context_save + stack_ISR_jika_berbagi)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika penggunaan puncak terukur 720 byte dan margin 25%, maka alokasi aman = 720 x 1,25 = 900 byte (dibulatkan ke atas menjadi 1024 byte atau 256 word 32-bit). Latihan: hitung sisa aman jika alokasi 1024 byte dan high water mark 180 byte (kunci: puncak pakai 844 byte).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis stack statis biner tingkat compiler lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain task ke manajemen memori di Bab 12. Sumber: Barry (2024), Bab 3 &amp; 4.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan buffer array besar (mis. uint8_t buf[2048]) sebagai variabel lokal di dalam task ber-stack kecil 1 KB.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi dan Pencegahan Stack Overflow</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik pendeteksian runtime ketika task melampaui batas stack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan metode pemeriksaan pointer stack (Method 1) dan pola canary (Method 2).</p>
  <h4>Poin bahasan</h4><p>Stack canary (mis. 0xA5A5A5A5); hook vApplicationStackOverflowHook; MPU hardware guard region bila tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Stack Overflow: penulisan data melampaui ujung alokasi stack sehingga merusak TCB atau variabel milik task lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Method 1 memeriksa apakah pxTopOfStack berada di luar batas saat context switch; Method 2 memeriksa apakah 16 byte terakhir pola 0xA5 berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengaktifkan configCHECK_FOR_STACK_OVERFLOW = 2 langsung menangkap lonjakan sementara akibat panggilan rekursif yang kembali sebelum switch. Latihan: sebutkan mengapa Method 2 lebih andal dari Method 1 (kunci: mampu mendeteksi overflow sementara yang sudah pulih sebelum context switch).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi detail register MPU per seri mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menjadi praktik keamanan runtime wajib pada studi kasus Bab 17. Sumber: Barry (2024), Bab 3 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Task dan Idle Task</h3></summary>
  <p><strong>Catatan:</strong> Memahami penomoran prioritas FreeRTOS dan peran penting Idle Task.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan prioritas (0 terendah hingga configMAX_PRIORITIES - 1 tertinggi) dan tugas pembersihan Idle Task.</p>
  <h4>Poin bahasan</h4><p>Pembebasan memori task terhapus di Idle Task; Idle Task Hook; larangan fungsi blocking di dalam Idle Task Hook.</p>
  <h4>Definisi &amp; notasi</h4><p>Idle Task: task bawaan berprioritas 0 yang otomatis dibuat saat scheduler mulai berjalan agar selalu ada minimal satu task siap dijalankan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah level prioritas = configMAX_PRIORITIES; jaga sekecil mungkin (mis. 5-8) agar penggunaan RAM daftar ready list hemat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika configMAX_PRIORITIES = 5, prioritas sah adalah 0 (Idle) sampai 4 (tertinggi). Latihan: mengapa Idle Task Hook tidak boleh memanggil vTaskDelay (kunci: Idle Task tidak boleh masuk Blocked karena harus selalu ada task runnable).</p>
  <h4>Batas Cakupan</h4><p>Catatan: beberapa RTOS lain memakai angka 0 sebagai prioritas tertinggi (kebalikan FreeRTOS).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat memahami antrean Ready List pada Bab 3-4. Sumber: Barry (2024), Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Siklus Hidup dan State Task</h2></summary>
<p><strong>Catatan:</strong> Empat state utama task RTOS serta mekanisme transisi dan delay deterministik.</p>
  <details>
  <summary><h3>A. Empat State Utama: Running, Ready, Blocked, Suspended</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh kemungkinan keadaan satu task pada CPU inti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan hanya tepat satu task berada di Running pada satu waktu pada arsitektur single-core.</p>
  <h4>Poin bahasan</h4><p>Definisi Running (sedang dieksekusi CPU), Ready (siap tapi menunggu giliran), Blocked (menunggu event/timeout), Suspended (dibekukan eksplisit).</p>
  <h4>Definisi &amp; notasi</h4><p>Task State Machine: model transisi terhingga yang memastikan kernel selalu tahu apakah suatu task layak dipilih scheduler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum single-core: jumlah task di state Running selalu &lt;= 1; jika seluruh task aplikasi Blocked, Idle Task menempati Running.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task A sedang berjalan (Running), Task B siap dengan prioritas lebih rendah (Ready), Task C menunggu queue dengan timeout 100 ms (Blocked), Task D dinonaktifkan sementara (Suspended). Latihan: state mana yang tidak ikut penjadwalan meskipun ada event masuk (kunci: Suspended).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model inti tunggal; ekstensi SMP multi-core hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anatomi task Bab 2 dengan logika scheduler Bab 4. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Transisi State Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Melacak pemicu API yang memindahkan task antar state.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui setiap panggilan API atau interupsi yang memicu perpindahan state secara akurat.</p>
  <h4>Poin bahasan</h4><p>Blocked -&gt; Ready (event tiba atau timeout); Ready -&gt; Running (dispatch scheduler); Running -&gt; Suspended (vTaskSuspend); Suspended -&gt; Ready (vTaskResume).</p>
  <h4>Definisi &amp; notasi</h4><p>Blocking Timeout: batas waktu maksimum task bertahan di state Blocked sebelum dipaksa kembali ke Ready dengan status gagal/timeout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur normal task periodik: Running -&gt; memanggil vTaskDelayUntil -&gt; Blocked -&gt; tick mencapai wake time -&gt; Ready -&gt; dipilih scheduler -&gt; Running.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Task C memanggil xQueueReceive dengan timeout 50 ms dan data tiba di ms ke-12, Task C langsung berpindah Blocked -&gt; Ready pada ms ke-12 (bukan menunggu ms ke-50). Latihan: sebutkan dua kejadian yang memindahkan Blocked ke Ready (kunci: event terjadi atau waktu timeout habis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas state khusus task zombie sistem operasi desktop.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung saat memahami IPC di Bab 7 dan sinkronisasi di Bab 8. Sumber: Barry (2024), Bab 4 &amp; 5.</p>
  </details>
  <details>
  <summary><h3>C. Delay Relatif (vTaskDelay) vs Delay Absolut (vTaskDelayUntil)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari drift waktu pada task periodik menggunakan delay absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penyebab melencengnya periode kontrol apabila memakai vTaskDelay biasa.</p>
  <h4>Poin bahasan</h4><p>Drift akibat waktu eksekusi task dan preemption; parameter pxPreviousWakeTime pada vTaskDelayUntil; xTaskDelayUntil terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>Period Drift: pergeseran akumulatif waktu bangun task periodik ketika jeda dihitung relatif dari akhir eksekusi, bukan dari jadwal awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan vTaskDelay(T), periode aktual = T + t_eksekusi + t_preemption. Dengan vTaskDelayUntil(&amp;t_prev, T), wake time = t_prev + T (bebas drift).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: task kontrol berperiode 10 ms memiliki durasi eksekusi 2 ms; dengan vTaskDelay(10) ia berjalan di t = 0, 12, 24, 36 ms (drift +2 ms/siklus), sedangkan dengan vTaskDelayUntil ia berjalan tepat di t = 0, 10, 20, 30 ms. Latihan: hitung total drift setelah 100 siklus jika durasi eksekusi 1 ms (kunci: 100 ms).</p>
  <h4>Batas Cakupan</h4><p>Pastikan waktu eksekusi tidak melampaui T agar tidak kehilangan siklus.</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan pada task kontrol motor dan akuisisi data periodik. Sumber: Barry (2024), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan vTaskDelay untuk loop PID/kontrol sehingga frekuensi sampling melenceng saat beban CPU naik.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Antrean Internal: Ready List, Delayed List, dan Event List</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kernel menyimpan task berdasarkan state menggunakan linked list.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui struktur data internal kernel yang membuat pemilihan task prioritas tertinggi berlangsung O(1) atau sangat cepat.</p>
  <h4>Poin bahasan</h4><p>Array pxReadyTasksLists[prioritas]; dua Delayed List untuk menangani overflow tick counter; Event List terurut prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tick Overflow Handling: pemisahan daftar delayed aktif dan daftar overflow agar wrap-around integer xTickCount tetap berurutan benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada port teroptimasi (mis. ARM Cortex-M CLZ), pencarian prioritas tertinggi siap jalan berlangsung dalam waktu konstan O(1) melalui bitmap 32-bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat xTickCount 32-bit akan wrap-around dari 0xFFFFFFFF ke 0, kernel menukar pointer pxDelayedTaskList dan pxOverflowDelayedTaskList. Latihan: mengapa Ready List dibuat satu daftar per prioritas (kunci: agar scheduler tidak perlu memindai semua task untuk mencari prioritas tertinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail pointer linked-list list.c baris demi baris.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan performa scheduler di Bab 4 dan Bab 6. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Starvation, Suspend yang Aman, dan Penghapusan Task</h3></summary>
  <p><strong>Catatan:</strong> Mencegah task berprioritas rendah mati kelaparan atau sumber daya tertinggal saat task dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya memutus task saat masih memegang mutex dan cara menghentikan task dengan bersih.</p>
  <h4>Poin bahasan</h4><p>Konsep starvation; larangan vTaskSuspend pada task pemegang kunci; pembersihan resource sebelum vTaskDelete.</p>
  <h4>Definisi &amp; notasi</h4><p>Starvation: kondisi ketika task Ready tidak pernah mendapat waktu CPU karena task berprioritas lebih tinggi terus berjalan tanpa blocking.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain aman: setiap task berprioritas tinggi wajib bersifat event-driven atau periodik dengan rasio utilisasi &lt; 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task logging berprioritas 1 berhenti menulis SD card selama 30 detik akibat task komunikasi berprioritas 3 sibuk polling tanpa delay. Latihan: mengapa menghapus task yang sedang memegang mutex berbahaya (kunci: mutex terkunci selamanya sehingga memicu deadlock pada task lain).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebijakan resource quota POSIX cgroups.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju analisis kelayakan penjadwalan di Bab 4-5. Sumber: Barry (2024), Bab 4; Silberschatz dkk. (2018), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Scheduler Preemptive, Prioritas, dan Time Slicing</h2></summary>
<p><strong>Catatan:</strong> Algoritma penjadwalan inti RTOS berbasis prioritas tetap.</p>
  <details>
  <summary><h3>A. Cooperative vs Preemptive Scheduling</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penyerahan CPU sukarela dengan interupsi paksa oleh kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan RTOS sistem tertanam kritis hampir selalu memilih mode preemptive.</p>
  <h4>Poin bahasan</h4><p>Cooperative (wajib taskYIELD); Preemptive (kernel segera memotong task rendah saat task tinggi siap); kompromi sinkronisasi data.</p>
  <h4>Definisi &amp; notasi</h4><p>Preemption: penghentian sementara eksekusi task prioritas rendah oleh scheduler untuk langsung menjalankan task prioritas tinggi yang baru menjadi Ready.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode preemptive murni, task yang sedang berjalan selalu merupakan task Ready berprioritas tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat interupsi UART membangunkan Task Komando (prioritas 3), Task Display (prioritas 1) langsung dipotong dalam beberapa mikrodetik. Latihan: sebutkan 1 keunggulan mode cooperative (kunci: lebih sedikit kebutuhan mutex untuk variabel bersama antar task karena perpindahan hanya di titik eksplisit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas scheduler fair-share desktop CFS Linux.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan transisi state Bab 3A. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Fixed-Priority Preemptive Scheduling</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip dasar pemilihan task berdasarkan angka prioritas tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara manual urutan eksekusi rangkaian task pada diagram pewaktuan (timing diagram).</p>
  <h4>Poin bahasan</h4><p>Aturan prioritas tetap; dampak pilihan prioritas tinggi untuk tugas singkat/kritis; risiko inversion saat berbagi sumber daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed-Priority Scheduler: penjadwal yang selalu memberikan prioritas statis yang ditentukan perancang saat task dibuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua task Ready memiliki prioritas P_A &gt; P_B, maka A selalu berjalan penuh hingga selesai/blocking sebelum B mendapat CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Task A (P=3, C=2 ms, T=10 ms) dan Task B (P=1, C=4 ms, T=10 ms) sama-sama siap di t=0; A berjalan t=0..2 ms, lalu B berjalan t=2..6 ms, lalu Idle t=6..10 ms. Latihan: hitung total waktu Idle dalam 10 ms tersebut (kunci: 4 ms).</p>
  <h4>Batas Cakupan</h4><p>Masalah berbagi sumber daya lintas prioritas dibahas khusus di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis Rate Monotonic di Bab 5. Sumber: Liu &amp; Layland (1973); Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Round-Robin dan Time Slicing pada Prioritas Sama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kernel membagi CPU secara adil bagi dua atau lebih task berprioritas identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui pengaruh configUSE_TIME_SLICING terhadap pergantian task di setiap tick interrupt.</p>
  <h4>Poin bahasan</h4><p>Antrean FIFO per level prioritas; satu jendela time slice = 1 tick period; perilaku jika time slicing dimatikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Time Slicing: mekanisme rotasi otomatis antar task Ready berprioritas sama setiap kali tick interrupt terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan N task CPU-bound berprioritas sama dan time slice T_tick, tiap task menunggu maksimal (N - 1) x T_tick sebelum gilirannya tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 3 task CPU-bound sama-sama prioritas 2 pada tick 1 ms bergantian berjalan t=0..1, 1..2, 2..3 ms sehingga masing-masing menunggu 2 ms antar giliran. Latihan: berapa waktu tunggu jika N = 4 dan T_tick = 2 ms (kunci: 6 ms).</p>
  <h4>Batas Cakupan</h4><p>Hindari terlalu banyak task berprioritas sama untuk tugas kritis waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan tick Bab 1D dan daftar Ready List Bab 3D. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Yield Eksplisit dan Perubahan Prioritas Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan taskYIELD dan vTaskPrioritySet secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan sebuah task perlu melepaskan sisa time slice atau menaikkan prioritas sementara.</p>
  <h4>Poin bahasan</h4><p>taskYIELD() hanya memindahkan ke sesama prioritas sama; perubahan prioritas dinamis; bahaya mengubah prioritas acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Explicit Yield: permintaan sukarela task Running agar scheduler memeriksa ulang Ready List pada prioritas yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>vTaskPrioritySet(handle, new_prio) dapat langsung memicu context switch jika new_prio melampaui prioritas task Running saat ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task kalibrasi sementara menaikkan prioritasnya dari 1 ke 3 selama fase kritis lalu mengembalikannya ke 1 setelah selesai. Latihan: apakah taskYIELD memindahkan CPU ke task berprioritas lebih rendah (kunci: tidak, task itu tetap akan dipilih lagi jika masih prioritas tertinggi).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan priority inheritance otomatis pada mutex (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman mekanisme pewarisan prioritas Bab 9. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Latensi Dispatch dan Non-Determinisme Cache/Pipeline</h3></summary>
  <p><strong>Catatan:</strong> Mengenali faktor perangkat keras kecil yang memengaruhi batas atas waktu respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa selain logika scheduler, waktu eksekusi bisa sedikit berubah akibat interrupt masking atau cache miss.</p>
  <h4>Poin bahasan</h4><p>Jitter kecil akibat critical section; efek mematikan interrupt terlalu lama; perbedaan SRAM cepat vs Flash lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dispatch Latency: selang waktu sejak event membangunkan task prioritas tinggi hingga instruksi pertama task tersebut dieksekusi CPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Worst-case dispatch latency = t_isr + t_critical_max + t_scheduler + t_context_switch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika t_isr = 4 us, critical section terpanjang = 10 us, scheduler = 3 us, dan context switch = 5 us, maka batas atas dispatch latency = 22 us. Latihan: faktor mana yang paling sering membesar akibat kode aplikasi buruk (kunci: t_critical_max).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis WCET perangkat keras cache tingkat mikroarsitektur.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke analisis kelayakan jadwal Bab 5 dan context switch Bab 6. Sumber: Silberschatz dkk. (2018), Bab 5; Barry (2024), Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Analisis Penjadwalan Real-Time (RMA, EDF, dan RTA)</h2></summary>
<p><strong>Catatan:</strong> Metode matematis membuktikan seluruh tenggat task terpenuhi.</p>
  <details>
  <summary><h3>A. Model Task Periodik: C, T, D, dan Utilisasi CPU</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter dasar beban komputasi untuk analisis kelayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung utilisasi total U dari sekumpulan task periodik sebelum menyalakan sistem di lapangan.</p>
  <h4>Poin bahasan</h4><p>WCET (C_i), Period (T_i), Relative Deadline (D_i), Utilization (u_i = C_i / T_i), Hyperperiod = LCM(T_1..T_n).</p>
  <h4>Definisi &amp; notasi</h4><p>Total CPU Utilization (U): fraksi waktu CPU yang dibutuhkan oleh seluruh task periodik dalam jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>U = sum(C_i / T_i); syarat perlu (necessary condition) agar jadwal mungkin ada pada satu core adalah U &lt;= 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Task 1 (C=1 ms, T=4 ms) dan Task 2 (C=2 ms, T=5 ms) memiliki U = 0,25 + 0,40 = 0,65 (65%). Hyperperiod = LCM(4, 5) = 20 ms. Latihan: hitung U untuk Task A (2/10 ms) dan Task B (3/15 ms) (kunci: 0,40 atau 40%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi dasar: task independen tanpa blocking sumber daya.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung uji RMA dan EDF pada subbab berikutnya. Sumber: Liu &amp; Layland (1973).</p>
  </details>
  <details>
  <summary><h3>B. Rate Monotonic Scheduling (RMS) dan Batas Liu-Layland</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prioritas optimal untuk task periodik tetap dan menguji batas cukupnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami aturan periode lebih pendek mendapat prioritas lebih tinggi dan arti batas 69,3%.</p>
  <h4>Poin bahasan</h4><p>Aturan RMS (T_1 &lt; T_2 =&gt; P_1 &gt; P_2); rumus batas cukup Liu-Layland; nilai batas untuk n=1, 2, 3, hingga tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Liu-Layland Bound: uji cukup (sufficient test) yang menjamin seluruh tenggat RMS terpenuhi apabila U &lt;= n(2^(1/n) - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>U_lub(n) = n x (2^(1/n) - 1); untuk n=1: 1,000; n=2: 0,828; n=3: 0,780; limit n-&gt;inf: ln(2) ~ 0,693.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 2 task dengan U = 0,75 lulus uji Liu-Layland karena 0,75 &lt;= 0,828. Latihan: apakah 3 task dengan U = 0,80 otomatis gagal RMS menurut uji Liu-Layland (kunci: tidak otomatis gagal, karena ini hanya uji cukup; wajib dilanjutkan dengan uji RTA).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika relative deadline D_i = T_i.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada perencanaan prioritas studi kasus Bab 17. Sumber: Liu &amp; Layland (1973); Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Earliest Deadline First (EDF) dan Batas 100%</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penjadwalan prioritas dinamis EDF dengan prioritas tetap RMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui keunggulan utilisasi EDF hingga 100% dan alasan RTOS kecil jarang menjadikannya default.</p>
  <h4>Poin bahasan</h4><p>Aturan prioritas dinamis berdasarkan tenggat absolut terdekat; uji perlu-dan-cukup U &lt;= 1,0; perilaku saat overload (domino effect).</p>
  <h4>Definisi &amp; notasi</h4><p>EDF (Earliest Deadline First): algoritma penjadwal dinamis yang selalu memilih task dengan sisa waktu menuju tenggat paling kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada satu core dengan task independen dan D_i = T_i, task set feasible dengan EDF jika dan hanya jika U &lt;= 1,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 3 task (1/4, 2/6, 3/10) memberi U = 0,25 + 0,333 + 0,30 = 0,883; nilai ini melebihi batas cukup RMS (0,780) namun tetap feasible 100% di bawah EDF (0,883 &lt;= 1,0). Latihan: sebutkan 1 risiko EDF saat CPU overload (kunci: tidak deterministik tugas mana yang pertama kali gagal tenggat).</p>
  <h4>Batas Cakupan</h4><p>Sebagian besar RTOS mikrokontroler standar seperti FreeRTOS memakai fixed-priority, bukan EDF.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan perbandingan algoritma penjadwalan dari Bab 4. Sumber: Liu &amp; Layland (1973); Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Response Time Analysis (RTA) Eksak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kelayakan task set RMS yang berada di antara batas Liu-Layland dan 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu respons terburuk tiap task menggunakan iterasi titik tetap (fixed-point iteration).</p>
  <h4>Poin bahasan</h4><p>Persamaan rekursi R_i; kontribusi preemption task prioritas lebih tinggi ceil(R_i/T_j)*C_j; syarat konvergensi R_i &lt;= D_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Response Time Analysis (RTA): uji perlu-dan-cukup (eksak) untuk penjadwalan prioritas tetap dengan memeriksa titik kritis pelepasan serentak.</p>
  <h4>Rumus &amp; prosedur</h4><p>W_i^(n+1) = C_i + sum_{j &lt; i} ceil(W_i^(n) / T_j) x C_j, mulai dari W_i^(0) = C_i; berhenti saat konvergen (schedulable jika &lt;= D_i) atau melebihi D_i (gagal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: T1=(1, 4), T2=(2, 5), T3=(1, 10) (U=0,75). Untuk T3: W^(0)=1; W^(1)=1 + ceil(1/4)*1 + ceil(1/5)*2 = 4; W^(2)=1 + ceil(4/4)*1 + ceil(4/5)*2 = 4 (konvergen &lt;= 10, LULUS). Latihan: cek apakah T2=(2, 5) lulus RTA terhadap T1=(1, 4) (kunci: W=3 &lt;= 5, LULUS).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan overhead context switch sebelum Bab 6 dan blocking sebelum Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik verifikasi utama ketika U mendekati 0,7-0,85. Sumber: Liu &amp; Layland (1973); Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Deadline Monotonic (DM) saat Tenggat Lebih Kecil dari Periode</h3></summary>
  <p><strong>Catatan:</strong> Memilih prioritas optimal ketika relatif deadline D_i lebih pendek dari periode T_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan task dengan deadline paling ketat wajib mendapat prioritas tertinggi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan RMS (urut T_i) vs DM (urut D_i); contoh kasus tugas sporadik respons cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadline Monotonic: kebijakan prioritas tetap optimal ketika setiap task memiliki D_i &lt;= T_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas ditetapkan berdasarkan urutan D_1 &lt;= D_2 &lt;= ... &lt;= D_n; kelayakan tetap diuji memakai RTA pada subbab 5D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task deteksi tabrakan memiliki periode T = 50 ms namun harus bereaksi dalam D = 5 ms; menurut DM ia diberi prioritas di atas task kontrol T = 20 ms dengan D = 20 ms. Latihan: mengapa RMS gagal optimal pada kasus ini (kunci: karena RMS hanya melihat T=50 ms &gt; 20 ms dan mengabaikan tenggat 5 ms).</p>
  <h4>Batas Cakupan</h4><p>Asumsi D_i &lt;= T_i tetap berlaku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan RMS Bab 5B untuk kasus nyata sistem mekatronika. Sumber: Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>F. Memasukkan Overhead Context Switch dan Blocking ke Uji Schedulability</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan model teoretis agar mendekati realitas mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan waktu context switch dan batas blocking mutex (B_i) ke persamaan utilisasi dan RTA.</p>
  <h4>Poin bahasan</h4><p>Penggantian C_i menjadi C_i + 2*t_cs; penambahan suku blocking B_i pada persamaan RTA; margin aman desain 15-20%.</p>
  <h4>Definisi &amp; notasi</h4><p>Practical Schedulability: analisis RTA realistis yang tidak mengabaikan biaya perpindahan konteks maupun waktu tunggu kunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>W_i^(n+1) = C_i + B_i + sum_{j &lt; i} ceil(W_i^(n) / T_j) x (C_j + 2*t_cs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika task memiliki C=100 us dan 2x switch memakan 10 us, beban efektifnya adalah 110 us (+10%). Latihan: hitung ulang utilisasi task (C=1 ms, T=10 ms) bila overhead total per siklus 0,1 ms (kunci: 0,11 atau 11%).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan B_i akibat mutex dijelaskan rinci pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara teori Bab 5 dan realitas perangkat keras Bab 6. Sumber: Barry (2024), Bab 4 &amp; 8; Silberschatz dkk. (2018), Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Context Switch, Register, dan Overhead</h2></summary>
<p><strong>Catatan:</strong> Mekanisme tingkat rendah penyimpanan status CPU saat berpindah task.</p>
  <details>
  <summary><h3>A. Apa yang Disimpan Saat Context Switch</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan setiap task memiliki salinan register CPU pribadi di stack-nya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan isi frame register integer (PC, LR, SP, R0-R12, xPSR) dan opsional register FPU.</p>
  <h4>Poin bahasan</h4><p>Stacking otomatis perangkat keras (Cortex-M R0-R3, R12, LR, PC, xPSR); penyimpanan manual R4-R11 oleh kernel; lazy stacking FPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Context: seluruh keadaan CPU (register umum, program counter, status flag, dan stack pointer) yang diperlukan untuk melanjutkan task persis di titik ia berhenti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran frame integer Cortex-M ~ 64 byte (16 register x 4 byte); jika FPU aktif bertambah ~ 136 byte (~200 byte total per task switch).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 6 task yang memakai operasi float dengan FPU aktif memerlukan tambahan ruang stack sekitar 6 x 136 = 816 byte hanya untuk penyimpanan FPU. Latihan: sebutkan mengapa Program Counter wajib disimpan (kunci: agar CPU tahu alamat instruksi berikutnya saat task dilanjutkan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode assembly arsitektur non-ARM secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan margin stack di Bab 2C. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Alur Kerja PendSV dan Pemisahan dari ISR Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa perpindahan konteks di ARM Cortex-M ditunda ke interupsi berprioritas terendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui peran PendSV agar interupsi perangkat keras kritis tidak terhambat context switch.</p>
  <h4>Poin bahasan</h4><p>SysTick/ISR menandai kebutuhan switch; pemicu bit PendSV; eksekusi PendSV setelah seluruh ISR lain selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>PendSV (Pendable Service Call): interupsi perangkat lunak berprioritas terendah yang bertugas mengeksekusi penyimpanan/pemulihan register antar task.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan prioritas interupsi: SysTick dan PendSV wajib berada pada prioritas interupsi terendah agar tidak menunda ISR motor/ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat ISR UART selesai memanggil xQueueSendFromISR, ia hanya memicu PendSV; jika ada ISR timer lebih penting tertunda, timer itu jalan dulu sebelum task berpindah. Latihan: apa akibatnya jika PendSV diberi prioritas tertinggi (kunci: menunda dan berisiko merusak eksekusi ISR hardware yang sedang aktif).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme serupa ada pada arsitektur RISC-V/MIPS dengan nama berbeda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penjelasan dispatch latency Bab 4E. Sumber: Barry (2024), Bab 4 &amp; 7.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Waktu dan Biaya Overhead Context Switch</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak frekuensi pergantian task terhadap utilisasi CPU bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi persentase waktu CPU yang habis hanya untuk berpindah konteks.</p>
  <h4>Poin bahasan</h4><p>Pengukuran dengan pin GPIO + osiloskop atau DWT cycle counter; perhitungan overhead persen; bahaya switch berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Context Switch Overhead: rasio waktu CPU yang terpakai untuk menyimpan/memulihkan konteks dibandingkan total waktu operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Overhead (%) = (N_switch_per_s x t_switch) x 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada CPU dengan t_switch = 4 us, jika terjadi 2.000 switch/detik maka overhead = 2000 x 4 us = 8 ms/s = 0,8%. Jika dipicu 50.000 switch/detik, overhead melonjak ke 20%. Latihan: hitung overhead untuk 5.000 switch/detik pada t_switch = 6 us (kunci: 3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cache pollution pada CPU Cortex-A atau x86.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi angka t_cs yang dimasukkan ke RTA pada Bab 5F. Sumber: Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Critical Section dan Interrupt Masking</h3></summary>
  <p><strong>Catatan:</strong> Melindungi baris kode pendek atomik dari gangguan context switch atau ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan taskENTER_CRITICAL() dengan vTaskSuspendAll() dan menjaga durasinya sesingkat mungkin.</p>
  <h4>Poin bahasan</h4><p>Penonaktifan interupsi di bawah configMAX_SYSCALL_INTERRUPT_PRIORITY; penguncian scheduler sementara tanpa mematikan ISR; batas durasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Critical Section: blok kode singkat yang harus dieksekusi tanpa terpotong untuk menjaga konsistensi struktur data bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan vTaskSuspendAll() bila hanya melindungi antar task (ISR tetap hidup); gunakan critical section hanya untuk akses 5-20 instruksi yang juga disentuh ISR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyalin struct 16-byte yang ditulis ISR membutuhkan critical section ~1 us agar tidak terjadi torn read. Latihan: mengapa tidak boleh memanggil vTaskDelay di dalam critical section (kunci: mematikan interupsi mencegah tick berjalan sehingga sistem macet).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan jangka panjang wajib memakai mutex (Bab 8), bukan critical section.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integritas data tingkat rendah ke sinkronisasi Bab 8. Sumber: Barry (2024), Bab 7 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Menaruh printf atau loop delay di dalam taskENTER_CRITICAL() sehingga seluruh sistem berhenti merespons.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Interrupt: Deferred Processing Pattern</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan pekerjaan berat dari ISR ke task biasa menggunakan pola defer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ISR tetap ultra-pendek dan deterministik sementara pengolahan data berjalan di prioritas task.</p>
  <h4>Poin bahasan</h4><p>API berakhiran FromISR; parameter pxHigherPriorityTaskWoken; pemanggilan portYIELD_FROM_ISR; alasan melarang blocking di ISR.</p>
  <h4>Definisi &amp; notasi</h4><p>Deferred Interrupt Processing: pola di mana ISR hanya menangkap data/sinyal lalu langsung membangunkan task khusus untuk memproses sisanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur standar: ISR baca register -&gt; kirim event/data via FromISR -&gt; portYIELD_FROM_ISR(xWoken) -&gt; task prioritas tinggi segera memproses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ISR ADC menyimpan sampel dalam 2 us lalu memberi notifikasi ke Task Filter yang butuh 400 us untuk menghitung FFT/filter. Latihan: mengapa API biasa seperti xQueueSend dilarang dipanggil dari ISR (kunci: tidak dirancang untuk konteks interupsi dan berpotensi mencoba melakukan blocking).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan driver DMA per register MCU.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola inti yang menghubungkan ISR dengan IPC Bab 7. Sumber: Barry (2024), Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Komunikasi Antar-Task: Queue, Mailbox, dan Event Group</h2></summary>
<p><strong>Catatan:</strong> Mekanisme pertukaran data yang aman antar task dan dari ISR.</p>
  <details>
  <summary><h3>A. Arsitektur Queue FIFO dan Copy-by-Value</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan RTOS standar menyalin data ke dalam buffer antrean internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui ukuran RAM queue, sifat thread-safe, dan alasan penyalinan aman untuk variabel lokal.</p>
  <h4>Poin bahasan</h4><p>FIFO (First-In First-Out); panjang antrean x item size; keamanan copy-by-value; pengiriman pointer untuk payload besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Message Queue: buffer sirkular tersinkronisasi milik kernel yang memungkinkan task produsen dan konsumen bertukar pesan tanpa race condition.</p>
  <h4>Rumus &amp; prosedur</h4><p>RAM_queue = sizeof(Queue_t) + (uxQueueLength x uxItemSize).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: queue 10 slot berisi struct sensor 16 byte membutuhkan 160 byte payload (+ header ~80 byte = ~240 byte). Latihan: kapan lebih efisien mengirim pointer dibanding copy-by-value (kunci: saat ukuran payload besar seperti frame gambar &gt; 256 byte, dengan catatan pengirim tidak menimpa buffer sebelum diterima).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas IPC socket/pipe Linux.</p>
  <h4>Keterkaitan</h4><p>Menerapkan deferred processing dari Bab 6E. Sumber: Barry (2024), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Blocking Read/Write dan Pemilihan Panjang Queue</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kedalaman queue agar lonjakan data singkat tidak hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang buffer berdasarkan selisih laju produksi dan konsumsi selama burst.</p>
  <h4>Poin bahasan</h4><p>Wait time pada baca (queue kosong) dan tulis (queue penuh); risiko overflow pesan; timeout 0 untuk non-blocking.</p>
  <h4>Definisi &amp; notasi</h4><p>Queue Depth Sizing: perhitungan kapasitas antrean untuk menyerap lonjakan data sementara saat task konsumen sedang sibuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Length_min = ceil((r_prod_burst - r_cons) x t_burst) + 1 margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: produsen mengirim 100 pesan/s selama burst 0,2 s sementara konsumen rata-rata mengolah 60 pesan/s -> selisih (100 - 60) x 0,2 = 8 pesan (+ margin 2 = gunakan length 10). Latihan: hitung panjang minimum jika burst 0,5 s dengan laju 40 vs 30 pesan/s (kunci: 5 pesan + margin).</p>
  <h4>Batas Cakupan</h4><p>Queue besar tidak menyelesaikan sistem yang rata-rata konsumsi &lt; rata-rata produksi permanen.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan pipeline data antar task di Bab 17. Sumber: Barry (2024), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Mailbox (Queue Panjang 1 dengan Overwrite)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan queue berukuran 1 untuk menyimpan nilai status terbaru saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kebutuhan antrean histori (FIFO) dengan kebutuhan snapshot terbaru (mailbox).</p>
  <h4>Poin bahasan</h4><p>xQueueOverwrite (tulis tanpa pernah block); xQueuePeek (baca tanpa menghapus); aplikasi setpoint/status sensor terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>Mailbox RTOS: antrean berkapasitas tepat 1 elemen di mana pesan baru selalu menimpa pesan lama agar pembaca selalu mendapat kondisi terkini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika produsen lebih cepat dari konsumen dan hanya nilai terbaru yang penting, gunakan Mailbox (overwrite), bukan FIFO panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task kendali motor membaca sudut setpoint terbaru via xQueuePeek sementara task GUI menulis ulang via xQueueOverwrite. Latihan: mengapa xQueuePeek lebih cocok daripada xQueueReceive untuk mailbox multi-pembaca (kunci: data tetap ada untuk task pembaca lain).</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk paket perintah yang tidak boleh terlewat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi queue standar pada subbab 7A. Sumber: Barry (2024), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Event Groups dan Sinkronisasi Multi-Kondisi (Flag Bits)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan beberapa sinyal status biner menjadi satu kata bit untuk menunggu kondisi AND/OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan xEventGroupWaitBits untuk menunggu seluruh atau salah satu dari beberapa task siap.</p>
  <h4>Poin bahasan</h4><p>Bitmask 8/24-bit; tunggu ANY (OR) vs tunggu ALL (AND); auto-clear saat kembali; pola rendezvous/barrier.</p>
  <h4>Definisi &amp; notasi</h4><p>Event Group: sekumpulan flag biner tersinkronisasi tempat task dapat memblokir diri menunggu kombinasi logika beberapa event sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu ALL: task baru bangun hanya ketika (EventBits &amp; Mask) == Mask; tunggu ANY: bangun saat (EventBits &amp; Mask) != 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: task produksi utama menunggu Bit 0 (Sensor Ready) AND Bit 1 (Motor Homed) AND Bit 2 (Safety OK) dengan mask 0x07. Latihan: tuliskan mask heksadesimal untuk menunggu Bit 0, Bit 2, dan Bit 3 sekaligus (kunci: 0x0D).</p>
  <h4>Batas Cakupan</h4><p>Catatan: setting bit dari ISR di FreeRTOS memakan waktu ekstra melalui daemon task.</p>
  <h4>Keterkaitan</h4><p>Menghindari pembuatan banyak semaphore biner terpisah (Bab 8). Sumber: Barry (2024), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Direct-to-Task Notifications sebagai Alternatif Ringan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mekanisme sinyal langsung ber-overhead rendah pada FreeRTOS modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keuntungan kecepatan dan penghematan RAM notifikasi langsung dibanding semaphore biner/event.</p>
  <h4>Poin bahasan</h4><p>Setiap task memiliki array nilai 32-bit internal; tidak butuh objek kernel terpisah; batas satu penerima tunggal (unicast).</p>
  <h4>Definisi &amp; notasi</h4><p>Task Notification: fitur bawaan di dalam TCB yang memungkinkan ISR/task lain membangunkan task tujuan secara langsung lebih cepat dan tanpa alokasi RAM tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan RAM = 100% ukuran struktur queue/semaphore (sering menghemat ~80 byte per saluran sinyal 1-ke-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ISR tombol membangunkan satu Task Debounce menggunakan vTaskNotifyGiveFromISR tanpa membuat semaphore biner terpisah. Latihan: kapan notifikasi langsung tidak bisa menggantikan queue (kunci: saat butuh banyak penerima atau antrean payload struct berurutan).</p>
  <h4>Batas Cakupan</h4><p>Spesifik pada FreeRTOS V8.2+ (konsep serupa ada di beberapa kernel lain).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pilihan IPC ringan sebelum bahasan sinkronisasi Bab 8. Sumber: Barry (2024), Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sinkronisasi: Semaphore Biner, Counting, dan Mutex</h2></summary>
<p><strong>Catatan:</strong> Mengendalikan akses sumber daya bersama dan koordinasi sinyal.</p>
  <details>
  <summary><h3>A. Critical Resource dan Penyebab Race Condition</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana dua task yang membaca-ubah-tulis variabel yang sama merusak data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan interleaving read-modify-write yang memicu bug sulit direproduksi.</p>
  <h4>Poin bahasan</h4><p>Variabel global bersama; operasi non-atomik; periferal bersama (SPI, I2C, UART); kebutuhan mutual exclusion.</p>
  <h4>Definisi &amp; notasi</h4><p>Race Condition: keadaan ketika hasil eksekusi bergantung pada urutan tak terduga pemotongan CPU di antara dua task atau ISR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skenario rusak: Task A baca X=5 -&gt; preempt -&gt; Task B baca X=5, tulis X=6 -&gt; Task A lanjut tulis X=6 (seharusnya 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua task memanggil printf ke UART yang sama tanpa kunci sehingga teks `SENSOR OK` dan `MOTOR ERR` tercampur menjadi `SEMOTOR NSOR OK ERR`. Latihan: sebutkan 2 sumber daya fisik MCU yang rawan race condition (kunci: bus I2C/SPI bersama dan UART debug).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model memori CPU multi-core cache coherence.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pemakaian mutex dan semaphore pada subbab 8B-8D. Sumber: Barry (2024), Bab 8; Silberschatz dkk. (2018), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Semaphore Biner untuk Sinkronisasi Kejadian</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan semaphore biner sebagai sinyal satu kali dari ISR atau task produsen ke task konsumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku awal kosong (0) pada semaphore biner dibanding awal tersedia (1) pada mutex.</p>
  <h4>Poin bahasan</h4><p>Take/Give; nilai maksimum 1; sinyal ganda sebelum diambil akan hilang (latch); tidak punya konsep kepemilikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Binary Semaphore: primitif sinkronisasi bernilai 0 atau 1 yang ideal untuk signaling (kejadian), bukan untuk melindungi data jangka panjang karena tanpa priority inheritance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan signaling: ISR memanggil Give() (nilai 0 -&gt; 1) -&gt; task menunggu Take() langsung bangun dan mengembalikan nilai 1 -&gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ISR data-ready dari sensor akselerometer memanggil xSemaphoreGiveFromISR untuk membangunkan Task Pembaca SPI. Latihan: apa yang terjadi jika 3 event cepat terjadi sebelum task sempat memanggil Take (kunci: hanya 1 sinyal yang tercatat; gunakan counting semaphore jika jumlah event penting).</p>
  <h4>Batas Cakupan</h4><p>Bukan pilihan utama untuk mutual exclusion (gunakan Mutex di Bab 8D).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kebutuhan deferred ISR dari Bab 6E. Sumber: Barry (2024), Bab 7 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>C. Counting Semaphore untuk Sumber Daya Banyak dan Event Burst</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kumpulan slot identik (buffer pool) atau menghitung event yang menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai maksimum dan nilai awal counting semaphore secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pencacah 0..N; manajemen pool N buffer; pelacakan banyak interupsi sebelum task konsumen bangun.</p>
  <h4>Definisi &amp; notasi</h4><p>Counting Semaphore: primitif sinkronisasi dengan pencacah bulat hingga batas N untuk melacak ketersediaan beberapa sumber daya atau jumlah event.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah sumber daya tersedia saat runtime = nilai pencacah saat ini (berkisar 0 sampai uxMaxCount).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pool memori memiliki 4 buffer paket Ethernet; buat counting semaphore dengan max=4, init=4. Tiap task memanggil Take() sebelum memakai buffer dan Give() saat selesai. Latihan: jika 4 buffer sedang dipakai semua, apa status task ke-5 yang memanggil Take dengan timeout 10 ms (kunci: masuk Blocked maksimal 10 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membawa payload data (gunakan queue untuk mengirim indeks buffer).</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi semaphore biner 8B. Sumber: Barry (2024), Bab 7 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>D. Mutex: Kepemilikan dan Perlindungan Sumber Daya</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan mutex untuk menjamin tepat satu task mengakses sumber daya bersama dalam satu waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan mendasar mutex vs semaphore biner (kepemilikan, pewarisan prioritas, larangan dari ISR).</p>
  <h4>Poin bahasan</h4><p>Konsep ownership (hanya pengambil yang boleh melepas); priority inheritance; larangan dipakai dalam ISR; aturan kunci sesingkat mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Mutex (Mutual Exclusion): kunci khusus yang dimulai pada status tersedia (1), hanya boleh dilepas oleh task pemiliknya, dan mendukung priority inheritance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola aman: if (xSemaphoreTake(xMutex, timeout) == pdTRUE) { akses_sumber_daya(); xSemaphoreGive(xMutex); }.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `xI2cMutex` melindungi bus I2C1 yang dipakai Task IMU dan Task OLED; saat Task IMU memegang kunci, Task OLED menunggu dengan aman. Latihan: mengapa mutex tidak boleh dipanggil dari ISR (kunci: ISR bukan task sehingga tidak bisa menunggu/block dan tidak punya prioritas task untuk inheritance).</p>
  <h4>Batas Cakupan</h4><p>Mutex rekursif hanya digunakan bila benar-benar dibutuhkan fungsi bersarang.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi dasar sebelum analisis priority inversion di Bab 9. Sumber: Barry (2024), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai semaphore biner sebagai pengganti mutex untuk bus I2C sehingga memicu unbounded priority inversion.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Primitif: Mutex vs Semaphore vs Queue vs Event Group</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat sinkronisasi paling sederhana dan aman untuk tiap skenario desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan matriks keputusan cepat untuk mencegah kesalahan desain umum.</p>
  <h4>Poin bahasan</h4><p>Lindungi bus/variabel -&gt; Mutex; Sinyal 1-ke-1 dari ISR -&gt; Task Notification/Binary Semaphore; Hitung burst/pool -&gt; Counting Semaphore; Kirim data -&gt; Queue; Tunggu kombinasi flag -&gt; Event Group.</p>
  <h4>Definisi &amp; notasi</h4><p>Primitive Matching: mencocokkan kebutuhan semantik aplikasi ke objek kernel agar terhindar dari bug desain halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa nilai kembali fungsi Take/Receive (pdTRUE/pdFALSE) apabila memakai timeout berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur mengganti mutex yang salah dipakai dari ISR dengan xQueueSendFromISR untuk mengantre perintah penulisan LCD. Latihan: pilih primitif terbaik untuk 4 kasus (kunci: I2C-&gt;Mutex, payload ADC-&gt;Queue, tunggu 3 flag-&gt;Event Group, pool 5 buffer-&gt;Counting Semaphore).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan perbandingan tanpa memperkenalkan API baru.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju bahasan bahaya priority inversion di Bab 9. Sumber: Barry (2024), Bab 5, 8 &amp; 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Priority Inversion, Inheritance, dan Ceiling</h2></summary>
<p><strong>Catatan:</strong> Menghindari kegagalan tenggat tersembunyi akibat perebutan kunci lintas prioritas.</p>
  <details>
  <summary><h3>A. Anatomi Unbounded Priority Inversion</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana task berprioritas tinggi dapat tertahan tak terbatas oleh task menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar skenario klasik tiga task (H, M, L) yang merebut satu sumber daya bersama.</p>
  <h4>Poin bahasan</h4><p>Task L memegang kunci -&gt; Task H preempt lalu blocked menunggu kunci -&gt; Task M preempt Task L terus-menerus -&gt; H tertahan selama M berjalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Priority Inversion: situasi saat task berprioritas tinggi terpaksa menunggu task berprioritas lebih rendah; menjadi unbounded jika task prioritas menengah ikut memotong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu tunggu terburuk Task H tanpa perlindungan dapat melebihi C_L + sum(C_M) tanpa batas ketat yang mudah diprediksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Task L pegang kunci (sisa 2 ms), Task H (P=3) butuh kunci, sementara Task M (P=2) berjalan selama 15 ms -> tanpa proteksi, Task H tertunda 17 ms (jauh di atas 2 ms). Latihan: mengapa Task M bisa berjalan padahal Task H memiliki prioritas lebih tinggi dari M (kunci: karena H sedang Blocked menunggu L, sementara L kalah prioritas dari M).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas studi sejarah misi luar angkasa secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan celah fatal pemakaian semaphore biner untuk mutual exclusion. Sumber: Silberschatz dkk. (2018), Bab 5; Barry (2024), Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Priority Inheritance Protocol (PIP)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara mutex otomatis menaikkan prioritas task L sementara selama memegang kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak proses kenaikan dan pemulihan prioritas task L pada protokol pewarisan prioritas.</p>
  <h4>Poin bahasan</h4><p>Saat H blocked menunggu mutex milik L, kernel menaikkan prioritas L ke prioritas H; M tidak bisa lagi memotong L; saat L melepas mutex prioritasnya kembali normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Priority Inheritance: mekanisme dinamis di mana pemilik mutex sementara mewarisi prioritas tertinggi dari seluruh task yang sedang menunggu mutex tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada skenario 9A, prioritas L naik dari 1 ke 3 sehingga M (P=2) tidak dapat memotong L; waktu tunggu H terpangkas dari 17 ms menjadi tepat 2 ms (bounded).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task L segera menyelesaikan akses bus SPI selama 2 ms, memanggil xSemaphoreGive, kembali ke prioritas 1, lalu Task H langsung mengambil kunci dan berjalan. Latihan: kapan Task M baru boleh melanjutkan eksekusinya (kunci: setelah Task L melepas kunci dan Task H selesai atau blocking).</p>
  <h4>Batas Cakupan</h4><p>Catatan: implementasi PIP standar di FreeRTOS menyederhanakan pelepasan saat memegang banyak mutex sekaligus.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan oleh API xSemaphoreCreateMutex di FreeRTOS. Sumber: Barry (2024), Bab 8; Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Priority Ceiling Protocol (PCP) dan Perbandingannya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali alternatif proaktif di mana setiap mutex memiliki batas atas prioritas statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan PCP (mencegah deadlock tunggal) dengan PIP yang lebih umum pada RTOS kecil.</p>
  <h4>Poin bahasan</h4><p>Definisi ceiling priority = prioritas tertinggi semua task yang mungkin memakai mutex; langsung naik saat kunci diambil; tidak butuh menunggu H blocked dulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Priority Ceiling: protokol penguncian di mana prioritas task langsung dinaikkan ke nilai langit-langit mutex segera setelah kunci berhasil diambil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan blocking terjamin: di bawah PCP, sebuah task berprioritas tinggi maksimal hanya diblokir oleh satu critical section task berprioritas lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mutex bus I2C dipakai oleh Task H (P=3) dan Task L (P=1) maka ceiling = 3; begitu L mengunci mutex, prioritas L langsung 3 meski H belum memintanya. Latihan: sebutkan 1 keunggulan PCP dibanding PIP (kunci: mencegah chained blocking dan mengurangi risiko deadlock).</p>
  <h4>Batas Cakupan</h4><p>Sebagian besar port standar FreeRTOS mengimplementasikan PIP, bukan PCP penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas teori sinkronisasi real-time dari Bab 9B. Sumber: Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Faktor Blocking (B_i) untuk RTA</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan waktu tunggu kunci maksimum ke dalam analisis penjadwalan Bab 5F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis bahwa system masih tepat tenggat meski ada perebutan mutex.</p>
  <h4>Poin bahasan</h4><p>B_i = durasi critical section terpanjang task prioritas lebih rendah yang memakai kunci yang sama atau lebih tinggi ceiling-nya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bounded Blocking: jaminan waktu tunggu maksimum akibat mutex telah dihitung eksplisit dan berada dalam margin deadline.</p>
  <h4>Rumus &amp; prosedur</h4><p>W_i^(n+1) = C_i + B_i + sum_{j &lt; i} ceil(W_i^(n) / T_j) x C_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika critical section I2C terpanjang task L adalah 0,4 ms, maka B_H = 0,4 ms ditambahkan ke C_H sebelum cek batas D_H. Latihan: mengapa critical section tidak boleh mengandung operasi delay panjang (kunci: memperbesar B_i seluruh task prioritas tinggi).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penggunaan mutex dengan priority inheritance/ceiling.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus RTA pada Bab 5F. Sumber: Silberschatz dkk. (2018), Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Desain Tanpa Kunci: Gatekeeper Task</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerumitan mutex dengan menyerahkan satu periferal hanya kepada satu task pemilik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pola Gatekeeper Task yang berkomunikasi murni melalui queue.</p>
  <h4>Poin bahasan</h4><p>Semua task mengirim permintaan ke queue milik Gatekeeper; hanya Gatekeeper yang mengakses perangkat fisik (LCD/UART/SD card); bebas priority inversion.</p>
  <h4>Definisi &amp; notasi</h4><p>Gatekeeper Task: task tunggal yang memiliki hak eksklusif atas satu sumber daya bersama sehingga tidak memerlukan mutex sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsitektur: N task produsen -&gt; xQueueSend -&gt; 1 Gatekeeper Task -&gt; Periferal fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada 4 task saling berebut mutex UART log, seluruh task cukup mengirim pointer/string ke `xLogQueue` dan `Task_Logger` mencetaknya berurutan dengan aman. Latihan: sebutkan 2 keuntungan Gatekeeper Task (kunci: bebas deadlock kunci dan aman juga bila dipanggil dari ISR lewat FromISR).</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk bus berlatensi mikrodetik yang membutuhkan pembacaan balik sinkron cepat.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju pencegahan deadlock Bab 10. Sumber: Barry (2024), Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Deadlock, Livelock, dan Strategi Pencegahannya</h2></summary>
<p><strong>Catatan:</strong> Empat syarat deadlock, deteksi, dan aturan penguncian bebas macet.</p>
  <details>
  <summary><h3>A. Empat Syarat Coffman Terjadinya Deadlock</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi simultan yang menyebabkan dua atau lebih task saling mengunci permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami Mutual Exclusion, Hold and Wait, No Preemption, dan Circular Wait.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik AB-BA (Task 1 pegang Mutex A tunggu B; Task 2 pegang Mutex B tunggu A); memutus minimal satu syarat menghilangkan deadlock.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadlock: keadaan macet permanen ketika sekumpulan task masing-masing menunggu sumber daya yang sedang dipegang task lain dalam siklus tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deadlock terjadi hanya jika keempat syarat Coffman terpenuhi bersamaan; memutus Circular Wait adalah teknik paling praktis di RTOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Task A mengunci `mSPI` lalu meminta `mLog`; Task B mengunci `mLog` lalu meminta `mSPI` -> keduanya berhenti selamanya. Latihan: sebutkan 4 syarat Coffman (kunci: mutual exclusion, hold and wait, no preemption, circular wait).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Banker's penuh untuk sistem operasi desktop.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan risiko penguncian bersama dari Bab 8-9. Sumber: Silberschatz dkk. (2018), Bab 7; Barry (2024), Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Lock Ordering (Urutan Penguncian Global)</h3></summary>
  <p><strong>Catatan:</strong> Memutus syarat Circular Wait dengan menetapkan urutan baku pengambilan beberapa mutex.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penomoran hierarki mutex pada seluruh codebase sistem tertanam.</p>
  <h4>Poin bahasan</h4><p>Pemberian ID/peringkat mutex (m1 &lt; m2 &lt; m3); kewajiban selalu mengunci dari peringkat kecil ke besar; pelepasan urutan terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Global Lock Ordering: disiplin arsitektur yang melarang task mengunci mutex berperingkat lebih rendah saat masih memegang mutex berperingkat lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika urutan resmi adalah `mI2C (1) -&gt; mSD (2) -&gt; mLog (3)`, maka setiap task yang butuh dua kunci wajib mengambil nomor lebih kecil lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memaksa Task B mengubah urutan menjadi `mSPI` lalu `mLog` (sama dengan Task A) langsung melenyapkan deadlock AB-BA. Latihan: urutkan pengambilan jika Task C membutuhkan `mLog (3)` dan `mI2C (1)` (kunci: ambil `mI2C` dulu lalu `mLog`).</p>
  <h4>Batas Cakupan</h4><p>Wajib didokumentasikan agar pengembang baru tidak melanggar urutan.</p>
  <h4>Keterkaitan</h4><p>Teknik pencegahan paling ringan dan tanpa overhead runtime. Sumber: Silberschatz dkk. (2018), Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Timeout Berhingga dan Pola Rollback</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penggunaan portMAX_DELAY tanpa batas pada sistem kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemulihan bersih bila kunci kedua gagal didapat sebelum timeout habis.</p>
  <h4>Poin bahasan</h4><p>Bahaya portMAX_DELAY saat terjadi anomali; pelepasan kunci pertama ketika kunci kedua timeout; penghitung kegagalan dan log error.</p>
  <h4>Definisi &amp; notasi</h4><p>Try-and-Backoff: pola mengambil kunci dengan timeout pendek, lalu melepas kunci yang sudah dipegang bila kunci berikutnya tidak tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>if (Take(mA, 20ms)) { if (Take(mB, 20ms)) { kerja(); Give(mB); } else { catat_err(); } Give(mA); }.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika akses SD card macet karena kartu dicabut, timeout 50 ms membebaskan mutex sehingga task sensor tidak ikut membeku. Latihan: apa yang harus dilakukan segera jika `Take(mB, 20ms)` mengembalikan `pdFALSE` (kunci: segera panggil `Give(mA)` agar tidak menahan sumber daya lain).</p>
  <h4>Batas Cakupan</h4><p>Timeout bukan pengganti perbaikan urutan penguncian Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketahanan sistem terhadap kesalahan perangkat keras lapangan. Sumber: Barry (2024), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan portMAX_DELAY di semua xSemaphoreTake tanpa mekanisme pemulihan atau watchdog.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Deadlock, Livelock, dan Self-Deadlock</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga jenis kemacetan logika agar diagnosis lapangan tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui mengapa self-deadlock terjadi saat fungsi memanggil dirinya sendiri dengan mutex non-rekursif.</p>
  <h4>Poin bahasan</h4><p>Deadlock (Blocked permanen); Livelock (Running/CPU 100% tapi tidak ada progres karena terus saling mengalah); Self-deadlock (task mengunci mutex yang sudah dipegangnya).</p>
  <h4>Definisi &amp; notasi</h4><p>Self-Deadlock: kebuntuan pada satu task tunggal akibat mengambil mutex non-rekursif dua kali sebelum melepasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satu fungsi publik dan helper internal sama-sama mengunci mutex yang sama, pisahkan helper versi `_locked()` yang mengasumsikan kunci sudah dipegang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi `writeConfig()` mengunci `mFlash` lalu memanggil `eraseSector()` yang juga mengunci `mFlash` -&gt; self-deadlock seketika. Latihan: bedakan penggunaan CPU saat deadlock vs livelock (kunci: deadlock ~0% / Idle, livelock ~100% sibuk tanpa kemajuan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deadlock terdistribusi lintas jaringan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kebersihan API driver internal pada proyek RTOS. Sumber: Barry (2024), Bab 8; Silberschatz dkk. (2018), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Hardware Watchdog dengan Task Health Monitoring</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem mampu pulih otomatis jika satu task benar-benar macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan task pengawas yang hanya memberi makan hardware watchdog (WDT) bila seluruh task kritis masih melaporkan detak hidup.</p>
  <h4>Poin bahasan</h4><p>Pola heartbeat bitmask lewat Event Group; bahaya langsung meletakkan kick WDT di ISR timer; perekaman alasan reset.</p>
  <h4>Definisi &amp; notasi</h4><p>Cooperative Watchdog Supervision: teknik memastikan tiap task kritis menyelesaikan siklusnya sebelum hardware watchdog di-refresh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kick WDT hanya jika `(EventBits &amp; ALL_CRITICAL_MASK) == ALL_CRITICAL_MASK`, lalu bersihkan bit untuk periode berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 3 task kritis (kontrol 10 ms, komunikasi 50 ms, logger 200 ms) melaporkan heartbeat ke Event Group; task supervisor memeriksa tiap 500 ms dengan batas WDT hardware 1.000 ms. Latihan: mengapa kick WDT di dalam ISR tick buruk (kunci: ISR tetap jalan meski semua task aplikasi deadlock sehingga WDT gagal me-reset MCU).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi keselamatan fungsional IEC 61508.</p>
  <h4>Keterkaitan</h4><p>Menutup bab keandalan sinkronisasi menuju software timer Bab 11. Sumber: Barry (2024), Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Software Timer dan Timer Daemon Task</h2></summary>
<p><strong>Catatan:</strong> Menjalankan aksi terjadwal ringan tanpa menghabiskan hardware timer MCU.</p>
  <details>
  <summary><h3>A. Arsitektur Timer Service / Daemon Task</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana seluruh software timer FreeRTOS dieksekusi oleh satu task khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui peran Timer Command Queue dan prioritas configTIMER_TASK_PRIORITY.</p>
  <h4>Poin bahasan</h4><p>Bukan konteks ISR; seluruh callback timer berbagi satu stack daemon task; komunikasi perintah melalui queue.</p>
  <h4>Definisi &amp; notasi</h4><p>Timer Daemon Task (Tmr Svc): task bawaan kernel yang dibangunkan hanya saat ada software timer jatuh tempo atau perintah timer masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas daemon task menentukan seberapa cepat callback timer dijalankan dibandingkan task aplikasi lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 8 LED status berkedip dengan periode berbeda cukup memakai 8 software timer tanpa mengalokasikan 8 hardware timer fisik MCU. Latihan: di konteks mana callback software timer berjalan (kunci: di konteks Timer Daemon Task, bukan di konteks ISR).</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk presisi mikrodetik di bawah satu tick period.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep tick Bab 1D dan queue Bab 7. Sumber: Barry (2024), Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. One-Shot Timer vs Auto-Reload Timer</h3></summary>
  <p><strong>Catatan:</strong> Memilih mode timer perangkat lunak yang sesuai untuk timeout tunggal atau aksi berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku timer berhenti otomatis vs aktif ulang otomatis.</p>
  <h4>Poin bahasan</h4><p>One-shot (timeout komunikasi, debounce, mati lampu otomatis); Auto-reload (sampling lambat, kedip indikator, heartbeat).</p>
  <h4>Definisi &amp; notasi</h4><p>Auto-Reload Timer: software timer yang secara otomatis menjadwalkan ulang dirinya setiap kali periode berakhir hingga dihentikan eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi periode minimum = 1 tick period (T_tick); nilai period = pdMS_TO_TICKS(ms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: timeout penekanan tombol memakai one-shot 30 ms untuk debounce, sementara kedip LED hidup memakai auto-reload 500 ms. Latihan: sebutkan 1 contoh kasus one-shot timer (kunci: timeout balasan UART 200 ms).</p>
  <h4>Batas Cakupan</h4><p>Hindari memakai software timer untuk loop PID cepat ber-jitter rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fungsi delay Bab 3C untuk pola event ringan. Sumber: Barry (2024), Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Emas Callback Software Timer (Non-Blocking)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga callback tetap sangat singkat agar tidak menunda timer lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahaya memanggil fungsi blocking di dalam callback timer.</p>
  <h4>Poin bahasan</h4><p>Larangan vTaskDelay/xQueueReceive dengan timeout &gt; 0; pola menyerahkan pekerjaan berat ke task lain lewat queue/notifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-Blocking Callback Rule: setiap callback timer wajib segera selesai dan dilarang masuk state Blocked.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika callback A blocking selama 200 ms, seluruh timer B, C, dan D yang berbagi daemon task ikut tertunda minimal 200 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: callback timer tidak langsung menulis file ke SD card, melainkan hanya mengirim flag `EVT_SAVE_LOG` ke `Task_Storage` lalu langsung return. Latihan: apa akibatnya jika callback memanggil vTaskDelay(100) (kunci: seluruh software timer lain berhenti sementara).</p>
  <h4>Batas Cakupan</h4><p>Sama pentingnya dengan aturan menjaga ISR tetap pendek di Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Mencegah gangguan determinisme antar fitur di seluruh aplikasi. Sumber: Barry (2024), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memanggil xSemaphoreTake(..., portMAX_DELAY) di dalam callback software timer sehingga daemon task terkunci permanen.</p>
  </details>
  <details>
  <summary><h3>D. Reset Timer dan Perubahan Periode Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan xTimerReset untuk pola inactivity timeout atau watchdog perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui interaksi pengiriman perintah timer dari ISR (xTimerResetFromISR).</p>
  <h4>Poin bahasan</h4><p>Timer Command Queue full risk; pemilihan configTIMER_QUEUE_LENGTH; pembedaan API biasa vs FromISR.</p>
  <h4>Definisi &amp; notasi</h4><p>Inactivity Timeout Pattern: memanggil xTimerReset setiap ada paket data masuk agar callback alarm hanya jalan saat komunikasi diam total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika data masuk tiap 200 ms dan timer diatur 1.000 ms, callback tidak pernah aktif selama aliran data sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu latar LCD otomatis mati setelah 30 detik tidak ada tombol ditekan; tiap ISR tombol memanggil xTimerResetFromISR. Latihan: mengapa configTIMER_QUEUE_LENGTH tidak boleh terlalu kecil (kunci: agar perintah reset/start beruntun dari banyak task tidak gagal masuk queue).</p>
  <h4>Batas Cakupan</h4><p>Pastikan panjang queue daemon sesuai jumlah timer aktif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan komunikasi lintas task Bab 7. Sumber: Barry (2024), Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Software Timer vs Hardware Timer vs Dedicated Task</h3></summary>
  <p><strong>Catatan:</strong> Menentukan alat pewaktuan paling efisien sesuai kebutuhan presisi dan beban kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi, konsumsi RAM stack, dan fleksibilitas ketiga opsi.</p>
  <h4>Poin bahasan</h4><p>Hardware timer (us presisi/PWM); Software timer (ms lambat, hemat RAM); Dedicated task (kerja berat/perlu blocking).</p>
  <h4>Definisi &amp; notasi</h4><p>Timing Tiering: memisahkan tugas pewaktuan presisi tinggi pada perangkat keras dari tugas terjadwal santai pada software timer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan RAM: 5 software timer berbagi 1 stack daemon task (mis. 1 KB), jauh lebih hemat daripada 5 task terpisah (5 x 1 KB = 5 KB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mengganti 4 task kedip/timeout sederhana menjadi 4 software timer menghemat sekitar 3 x 1024 = 3.072 byte RAM stack. Latihan: pilih alat terbaik untuk pembangkit PWM motor 20 kHz (kunci: hardware timer).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan pewaktuan sebelum manajemen memori Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan RAM dengan strategi memori statis vs dinamis Bab 12. Sumber: Barry (2024), Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Memori Statis vs Dinamis di Dalam RTOS</h2></summary>
<p><strong>Catatan:</strong> Strategi alokasi RAM deterministik dan analisis skema heap FreeRTOS.</p>
  <details>
  <summary><h3>A. Bahaya Fragmentasi Heap pada Sistem Tertanam 24/7</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko malloc/free standar C pada sistem yang beroperasi berbulan-bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fragmentasi eksternal, alokasi tidak deterministik, dan kehabisan memori mendadak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan malloc standar vs heap RTOS; non-determinisme waktu pencarian blok; kegagalan out-of-memory di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>External Fragmentation: kondisi total memori bebas sebenarnya cukup besar namun terpecah menjadi celah-celah kecil yang tidak bisa memenuhi satu permintaan besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: 4 KB total bebas terpecah menjadi delapan lubang 512 byte tidak mampu melayani permintaan satu array 1 KB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem logging IoT berjalan normal 2 minggu lalu berhenti bekerja akibat fragmentasi alokasi string dinamis berulang. Latihan: mengapa malloc/free standar C berisiko di hard real-time (kunci: waktu eksekusi tidak deterministik dan rawan fragmentasi serta tidak selalu thread-safe).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas garbage collector bahasa tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama RTOS menyediakan skema alokasi khusus. Sumber: Barry (2024), Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Skema Heap FreeRTOS (heap_1 hingga heap_5)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lima implementasi manajemen memori bawaan FreeRTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih file heap_x.c yang paling sesuai dengan siklus hidup objek kernel proyek.</p>
  <h4>Poin bahasan</h4><p>heap_1 (allocate-only, tanpa free, deterministik); heap_2 (best-fit, tanpa coalesce); heap_3 (wrapper malloc thread-safe); heap_4 (coalescing blok bebas berdekatan); heap_5 (heap_4 lintas wilayah RAM non-kontigu).</p>
  <h4>Definisi &amp; notasi</h4><p>Block Coalescing: penggabungan otomatis dua blok memori bebas yang bersebelahan untuk menekan fragmentasi eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan heap_1 jika seluruh task/queue dibuat sekali saat boot dan tidak pernah dihapus; gunakan heap_4 untuk alokasi/dealokasi terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mikrokontroler yang memiliki dua blok SRAM terpisah (128 KB internal + 64 KB CCM), `heap_5` menyatukannya menjadi satu pool 192 KB. Latihan: skema heap mana yang mendukung penggabungan blok bebas (kunci: heap_4 dan heap_5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen memori virtual MMU Linux.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan saat mengonfigurasi proyek FreeRTOS di Bab 15. Sumber: Barry (2024), Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Alokasi Statis Murni (configSUPPORT_STATIC_ALLOCATION)</h3></summary>
  <p><strong>Catatan:</strong> Membuat seluruh task, queue, semaphore, dan timer tanpa memakai heap sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui keuntungan verifikasi RAM 100% saat waktu kompilasi (compile-time).</p>
  <h4>Poin bahasan</h4><p>API akhiran Static (xTaskCreateStatic, xQueueCreateStatic); penyimpanan di segmen .bss/.data; penghapusan risiko malloc NULL saat runtime.</p>
  <h4>Definisi &amp; notasi</h4><p>Static Kernel Allocation: penetapan seluruh RAM objek kernel pada waktu kompilasi sehingga ukuran pemakaian tercatat pasti di file .map linker.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total RAM diketahui = ukuran_array_statis_task + queue + semaphore + timer (0 byte kegagalan heap runtime).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perangkat medis/otomasi industri mengaktifkan `configSUPPORT_STATIC_ALLOCATION = 1` dan `configSUPPORT_DYNAMIC_ALLOCATION = 0` agar linker langsung menolak kompilasi jika RAM tidak cukup. Latihan: sebutkan 1 keuntungan utama alokasi statis (kunci: bebas fragmentasi dan dijamin tidak pernah gagal alokasi saat runtime).</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan penulisan fungsi callback penyedia memori Idle dan Timer task.</p>
  <h4>Keterkaitan</h4><p>Memenuhi praktik terbaik keandalan sistem tertanam jangka panjang. Sumber: Barry (2024), Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Anggaran RAM Sistem RTOS Secara Total</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lembar anggaran RAM dari stack task, objek IPC, heap, dan buffer ISR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan masih tersisa ruang cadangan RAM aman minimal 20% setelah seluruh fitur aktif.</p>
  <h4>Poin bahasan</h4><p>Komponen: .data/.bss global + stack MSP ISR + stack seluruh task + queue/mutex/timer + sisa margin aman.</p>
  <h4>Definisi &amp; notasi</h4><p>RAM Budget: perhitungan menyeluruh kebutuhan memori baca/tulis agar tidak terjadi tabrakan heap-stack saat beban puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>RAM_tersisa = RAM_total_MCU - (RAM_aplikasi + sum(TCB_i + Stack_i) + RAM_IPC + RAM_ISR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: MCU 64 KB (65.536 B): aplikasi 14 KB + 5 task (5 x 1,2 KB = 6 KB) + IPC/timer 2 KB + stack ISR 2 KB = 24 KB -&gt; sisa aman 40 KB (62,5%). Latihan: hitung total RAM 6 task jika tiap task 2 KB + TCB 100 byte (kunci: 12.600 byte).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi RAM tumpukan TCP/IP atau GUI grafis besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan kapasitas sebelum studi kasus Bab 17. Sumber: Barry (2024), Bab 3 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>E. Memory Pool Ukuran Tetap (Fixed-Size Block Allocator)</h3></summary>
  <p><strong>Catatan:</strong> Menangani alokasi buffer pesan dinamis secara deterministik tanpa fragmentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kumpulan slot berukuran identik (mis. 16 slot x 128 byte) berpasangan dengan counting semaphore atau queue pointer.</p>
  <h4>Poin bahasan</h4><p>Waktu alokasi O(1); nol fragmentasi eksternal; deteksi kebocoran slot (memory leak) lebih mudah.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed-Size Memory Pool: array statis berisi N blok memori identik yang dipinjam dan dikembalikan secara konstan O(1).</p>
  <h4>Rumus &amp; prosedur</h4><p>RAM_pool = N_blok x Ukuran_blok; bebas fragmentasi karena seluruh blok berukuran sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 8 paket sensor masing-masing 64 byte menempati pool statis 512 byte; alamat blok dikirim lewat queue pointer sehingga tidak perlu menyalin 64 byte. Latihan: kapan memory pool mengungguli heap_4 (kunci: saat aplikasi sering meminjam dan melepas buffer berukuran seragam secara cepat).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ukuran blok sedikit membuang ruang internal bila variasi data terlalu besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengelolaan buffer Bab 7A dan Bab 8C. Sumber: Barry (2024), Bab 3 &amp; 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur Konfigurasi FreeRTOS</h2></summary>
<p><strong>Catatan:</strong> Memahami opsi konfigurasi inti di FreeRTOSConfig.h dan dampaknya pada performa.</p>
  <details>
  <summary><h3>A. Parameter Penjadwalan dan Prioritas di FreeRTOSConfig.h</h3></summary>
  <p><strong>Catatan:</strong> Mengatur perilaku inti kernel sesuai kebutuhan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui dampak configUSE_PREEMPTION, configUSE_TIME_SLICING, configMAX_PRIORITIES, dan configTICK_RATE_HZ.</p>
  <h4>Poin bahasan</h4><p>Kombinasi preemption + time slicing; penyetelan jumlah prioritas efisien; pemilihan frekuensi tick 100-1000 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Compile-Time Configuration: mekanisme preprocessor C di FreeRTOSConfig.h untuk membuang fitur tidak terpakai agar ukuran flash tetap kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap level prioritas tambahan menambah satu node list_t pada array pxReadyTasksLists.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menonaktifkan `configUSE_TRACE_FACILITY` dan menurunkan `configMAX_PRIORITIES` dari 32 menjadi 6 menghemat RAM list siap pakai dan mempercepat build. Latihan: jika `configUSE_PREEMPTION = 0`, mode penjadwalan apa yang aktif (kunci: cooperative).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seluruh ratusan makro port-spesifik tiap vendor MCU.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 1-4 ke file konfigurasi nyata FreeRTOS. Sumber: Barry (2024), Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Fitur Sinkronisasi, Timer, dan Hook</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan hanya primitif kernel yang benar-benar diperlukan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami makro mutex, counting semaphore, software timer, serta hook keselamatan runtime.</p>
  <h4>Poin bahasan</h4><p>configUSE_MUTEXES, configUSE_COUNTING_SEMAPHORES, configUSE_TIMERS, configCHECK_FOR_STACK_OVERFLOW, configUSE_MALLOC_FAILED_HOOK.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel Hook Function: callback khusus yang otomatis dipanggil kernel saat peristiwa penting atau error fatal terjadi (mis. stack overflow atau gagal malloc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu aktifkan hook overflow stack dan malloc failed selama pengembangan dan pengujian FAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `vApplicationMallocFailedHook()` langsung menyalakan LED merah dan mencatat kode error ke backup register saat heap habis. Latihan: sebutkan 2 hook keselamatan penting saat debugging FreeRTOS (kunci: vApplicationStackOverflowHook dan vApplicationMallocFailedHook).</p>
  <h4>Batas Cakupan</h4><p>Jangan menyisakan hook kosong tanpa pencatatan pada firmware produksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi overflow Bab 2D dan memori Bab 12. Sumber: Barry (2024), Bab 2 &amp; 3.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Prioritas Interupsi pada ARM Cortex-M</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan internal kernel akibat salah mengatur prioritas NVIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan interupsi di atas dan di bawah configMAX_SYSCALL_INTERRUPT_PRIORITY.</p>
  <h4>Poin bahasan</h4><p>Nilai angka prioritas kecil di ARM berarti urgensi lebih tinggi; interupsi yang memanggil API FromISR wajib memiliki prioritas logis &gt;= batas syscall.</p>
  <h4>Definisi &amp; notasi</h4><p>Syscall Interrupt Ceiling: batas prioritas interupsi tertinggi yang diizinkan memanggil API FreeRTOS berakhiran FromISR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interupsi prioritas lebih tinggi dari ceiling tidak pernah dimatikan kernel (zero latency jitter) tetapi dilarang keras memanggil API FreeRTOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Cortex-M 4-bit prioritas (0 tertinggi, 15 terendah), jika ceiling = 5, maka ISR timer motor prioritas 2 bebas jitter (tanpa API RTOS), sedangkan ISR UART prioritas 6 aman memanggil xQueueSendFromISR. Latihan: apakah ISR prioritas 3 boleh memanggil xQueueSendFromISR jika ceiling = 5 (kunci: tidak boleh, akan merusak struktur data kernel).</p>
  <h4>Batas Cakupan</h4><p>Detail per-vendor mengacu ke dokumentasi port resmi FreeRTOS.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug paling mematikan bagi pemula ARM Cortex-M + FreeRTOS. Sumber: Barry (2024), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memanggil API FromISR dari interupsi berprioritas lebih tinggi dari configMAX_SYSCALL_INTERRUPT_PRIORITY.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Daya: Tickless Idle Mode</h3></summary>
  <p><strong>Catatan:</strong> Menghemat konsumsi baterai dengan mematikan tick periodik saat seluruh task Blocked.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja mode tidur (sleep) otomatis dan penyesuaian ulang xTickCount saat bangun.</p>
  <h4>Poin bahasan</h4><p>configUSE_TICKLESS_IDLE; perhitungan lama tidur hingga event wake-up terdekat; kompromi wake-up latency vs arus baterai.</p>
  <h4>Definisi &amp; notasi</h4><p>Tickless Idle: teknik menghentikan interupsi tick selama periode kosong panjang agar MCU tetap di mode daya rendah hingga tugas berikutnya tiba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika task berikutnya baru bangun dalam 500 ms dan T_tick = 1 ms, mode tickless memangkas 499 interupsi bangun CPU yang sia-sia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor nirkabel baterai yang hanya aktif tiap 1.000 ms mengurangi konsumsi arus rata-rata secara signifikan berkat tickless idle. Latihan: kapan tickless idle tidak diperlukan (kunci: pada mesin industri bertenaga listrik AC yang terus bekerja berkecepatan penuh).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain konverter DC-DC daya rendah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi efisiensi energi kernel RTOS modern. Sumber: Barry (2024), Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Debugging Runtime: Trace, Stat CPU, dan List Task</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan task nyata di lapangan memakai fasilitas inspeksi kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uxTaskGetStackHighWaterMark, vTaskGetRunTimeStats, dan vTaskList secara bijak.</p>
  <h4>Poin bahasan</h4><p>Pemetaan pemakaian CPU per task; pengamatan sisa stack tiap task; overhead pembacaan trace (matikan di rilis ketat jika perlu).</p>
  <h4>Definisi &amp; notasi</h4><p>Runtime Statistics: pengukuran proporsi waktu CPU yang dipakai tiap task menggunakan hardware timer cepat terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan total persen seluruh task termasuk Idle Task berjumlah ~100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil `vTaskGetRunTimeStats()` menunjukkan `Idle` 58%, `Task_Ctrl` 22%, `Task_Comm` 15%, `Task_Log` 5% (margin CPU sangat sehat). Latihan: jika `Idle` turun ke 0%, apa artinya bagi sistem (kunci: CPU jenuh 100% dan task prioritas rendah mengalami starvation).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debugger trace hardware ETM mahal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat verifikasi sebelum studi kasus Bab 17. Sumber: Barry (2024), Bab 4 &amp; 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pola Arsitektur Aplikasi Multi-Task di RTOS</h2></summary>
<p><strong>Catatan:</strong> Pola desain modular untuk memecah firmware menjadi task yang bersih.</p>
  <details>
  <summary><h3>A. Pola Producer-Consumer dengan Queue</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pengumpulan data sensor dari pengolahan atau transmisi yang lebih lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan decoupling kecepatan antara sumber data dan pemroses.</p>
  <h4>Poin bahasan</h4><p>Produsen cepat mengirim struct ke queue; konsumen mengolah sesuai ritme; penentuan panjang antrean aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Producer-Consumer: pola arsitektur klasik yang memisahkan pihak penghasil data dari pihak pengolah melalui buffer FIFO tersinkronisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kestabilan rata-rata: laju konsumsi jangka panjang wajib &gt;= laju produksi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `Task_Sensor` menghasilkan sampel tiap 10 ms dan `Task_Telemetry` mengirim batch 10 sampel tiap 100 ms melalui queue berukuran 16. Latihan: apa yang terjadi jika laju produksi tetap 2x laju konsumsi (kunci: queue akhirnya penuh permanen dan data hilang).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup streaming broker jaringan terdistribusi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan queue dari Bab 7A-7B dalam skala arsitektur. Sumber: Barry (2024), Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Pola Pipeline / Pemrosesan Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Membagi rantai pengolahan berat menjadi beberapa tahap dengan prioritas terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi tahap akuisisi waktu-kritis dari tahap enkoding atau penyimpanan lambat.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: Baca ADC -&gt; Tahap 2: Filter/Kontrol -&gt; Tahap 3: Log SD Card; penggunaan queue antar tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Task Pipeline: rangkaian task berurutan di mana keluaran satu tahap menjadi masukan tahap berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Latensi total end-to-end = sum(waktu tunggu queue + waktu proses tiap tahap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipeline 3 tahap masing-masing 1 ms, 3 ms, dan 8 ms memiliki latensi total minimum 12 ms tanpa memblokir tahap 1 untuk terus membaca sampel tiap 2 ms. Latihan: tahap mana yang harus berprioritas paling tinggi (kunci: Tahap 1 akuisisi agar sampel tidak terlewat).</p>
  <h4>Batas Cakupan</h4><p>Hindari terlalu banyak tahap kecil karena menambah overhead context switch.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan analisis overhead Bab 6C. Sumber: Barry (2024), Bab 5.</p>
  </details>
  <details>
  <summary><h3>C. Pola Active Object / Event-Driven Task</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan satu mesin keadaan (FSM) di dalam satu task yang hanya bereaksi pada pesan masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan state machine bersih dengan isolasi data tanpa kebutuhan banyak mutex.</p>
  <h4>Poin bahasan</h4><p>Loop `while(1) { xQueueReceive(evt); switch(state) { ... } }`; seluruh variabel state bersifat lokal/privat task.</p>
  <h4>Definisi &amp; notasi</h4><p>Active Object: objek komputasi mandiri yang membungkus satu thread/task, satu queue event, dan satu state machine pribadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena hanya satu task yang mengubah variabel state internalnya, tidak ada race condition pada data state.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `Task_SystemFSM` menerima event `EVT_START`, `EVT_FAULT`, `EVT_RESET` dari tombol, sensor, dan timer secara terurut melalui satu queue. Latihan: sebutkan 1 keuntungan Active Object dibanding variabel state global (kunci: bebas race condition tanpa perlu banyak mutex).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka kerja komersial QP/C++ secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pola Gatekeeper Bab 9E ke arsitektur aplikasi penuh. Sumber: Barry (2024), Bab 5 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>D. Pola Server/Broker Periferal Bersama</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan seluruh permintaan periferal lambat (SD Card, Display, Flash) ke satu task pengelola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah konflik akses bus fisik sekaligus menyederhanakan penanganan error perangkat.</p>
  <h4>Poin bahasan</h4><p>Antrean permintaan berisi struct `{cmd, payload, replyQueue}`; dukungan transaksi asinkron.</p>
  <h4>Definisi &amp; notasi</h4><p>Peripheral Server Task: perluasan pola Gatekeeper yang dapat mengembalikan hasil operasi ke task peminta melalui queue balasan opsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu periferal = tepat satu task pemilik eksklusif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baik task menu HMI maupun task alarm mengirim permintaan simpan log ke `Task_Storage` lewat `xStorageQueue` tanpa pernah saling merusak sistem file. Latihan: sebutkan 1 risiko bila antrean permintaan penuh saat burst (kunci: pemanggil harus menyiapkan kebijakan timeout atau buang pesan prioritas rendah).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur mikroservis jaringan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pola Gatekeeper Bab 9E. Sumber: Barry (2024), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Dekomposisi Prioritas Berbasis Kritikalitas dan Periode</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hierarki prioritas yang konsisten dan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan aturan Rate Monotonic (periode pendek = prioritas tinggi) dengan batas keselamatan sistem.</p>
  <h4>Poin bahasan</h4><p>Tingkat atas: Safety/Control Loop; Tengah: Akuisisi/Komunikasi; Bawah: HMI/Logging; Paling bawah: Idle.</p>
  <h4>Definisi &amp; notasi</h4><p>Priority Stratification: pengelompokan jelas level prioritas dalam satu tabel dokumen desain firmware.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu dokumentasikan nomor prioritas, periode/trigger, ukuran stack, dan WCET tiap task dalam satu tabel arsitektur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: P=4 `Task_MotorCtrl` (2 ms), P=3 `Task_Sensor` (10 ms), P=2 `Task_Comm` (event), P=1 `Task_Log` (200 ms), P=0 `Idle`. Latihan: di level mana `Task_UpdateLCD` sebaiknya diletakkan (kunci: rendah, mis. P=1, karena keterlambatan visual puluhan ms tidak berbahaya).</p>
  <h4>Batas Cakupan</h4><p>Hindari memberi semua task prioritas sama atau terlalu dekat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil uji RMS Bab 5B ke proyek nyata. Sumber: Liu &amp; Layland (1973); Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>F. Anti-Pattern Dekomposisi Task Berlebihan (Task Sprawl)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemecahan fungsi sepele menjadi terlalu banyak task yang menghabiskan RAM stack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga jumlah task tetap ramping (ideal 4-10 task untuk MCU menengah) agar overhead rendah.</p>
  <h4>Poin bahasan</h4><p>Gejala task sprawl (RAM habis, context switch tinggi, deadlock rumit); penggabungan tugas lambat sefrekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Task Sprawl: kesalahan arsitektur membuat puluhan task terpisah untuk pekerjaan sederhana yang sebenarnya cukup satu task atau software timer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: buat task baru hanya bila tugas tersebut memiliki siklus waktu berbeda tegas, sumber blocking independen, atau prioritas berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: menggabungkan 6 task indikator LED/tombol/buzzer menjadi 1 task UI atau software timer menghemat sekitar 5 KB RAM stack. Latihan: kapan dua fungsi boleh digabung dalam satu task (kunci: bila memiliki periode/prioritas sama dan tidak saling memblokir lama).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem tertanam mikrokontroler terbatas RAM.</p>
  <h4>Keterkaitan</h4><p>Menjaga efisiensi sumber daya sebelum studi kasus Bab 15 dan 17. Sumber: Barry (2024), Bab 4 &amp; 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi dan Praktik Pemrograman FreeRTOS</h2></summary>
<p><strong>Catatan:</strong> Langkah praktis menginisialisasi kernel, objek IPC, dan menangani error startup.</p>
  <details>
  <summary><h3>A. Urutan Startup Bersih Sebelum vTaskStartScheduler()</h3></summary>
  <p><strong>Catatan:</strong> Menyusun inisialisasi hardware, objek kernel, dan task dalam urutan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari interupsi perangkat keras menyala sebelum queue/semaphore tujuan selesai dibuat.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi clock &amp; GPIO -&gt; buat queue/mutex/timer -&gt; buat task -&gt; aktifkan interupsi periferal -&gt; panggil vTaskStartScheduler().</p>
  <h4>Definisi &amp; notasi</h4><p>Safe Boot Sequence: memastikan seluruh struktur data RTOS sudah valid di memori sebelum ISR pertama berpotensi memanggil API FromISR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah memanggil vTaskDelay atau xSemaphoreTake sebelum scheduler dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika interupsi UART diaktifkan sebelum `xUartQueue` dibuat, paket pertama saat boot langsung memicu null pointer crash. Latihan: apa artinya jika `vTaskStartScheduler()` ternyata mengembalikan eksekusi (kunci: heap tidak cukup untuk membuat Idle Task atau Timer Daemon Task).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kode bootloader atau linker script detail.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin konfigurasi Bab 13A. Sumber: Barry (2024), Bab 2 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Kode Kembali API (configASSERT dan Fail Check)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa nilai kembali setiap pembuatan task, queue, dan pengambilan kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan configASSERT selama pengembangan untuk langsung menghentikan sistem di titik pelanggaran.</p>
  <h4>Poin bahasan</h4><p>Pengecekan pdPASS / non-NULL; penggunaan configASSERT untuk mendeteksi prioritas ISR salah atau parameter tidak valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-Fast Debugging: strategi menangkap kesalahan konfigurasi secepat mungkin tepat di baris pemicu menggunakan assert.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan `configASSERT(x)` dengan memetakan aksi ke log alamat file/baris lalu halt aman selama uji lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `configASSERT` bawaan port Cortex-M langsung menangkap error jika programmer lupa menyetel prioritas NVIC di bawah ceiling syscall. Latihan: sebutkan 1 alasan mengapa assert tidak boleh dibiarkan tanpa aksi pemulihan pada alat produksi (kunci: dapat menghentikan sistem permanen jika tidak memicu reset terkendali).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas praktik pemrograman defensif inti.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keandalan runtime Bab 13B. Sumber: Barry (2024), Bab 2 &amp; 7.</p>
  </details>
  <details>
  <summary><h3>C. Keamanan Pustaka Standar C (Thread-Safety dan Reentrancy)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan memori tersembunyi dari fungsi C non-reentrant seperti strtok atau rand.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi reentrant vs non-reentrant serta risiko printf berat di dalam task.</p>
  <h4>Poin bahasan</h4><p>Penggunaan versi reentrant (`strtok_r`); pembungkusan printf/malloc; bahaya variabel statis tersembunyi di driver.</p>
  <h4>Definisi &amp; notasi</h4><p>Reentrancy: sifat fungsi yang aman dipanggil bersamaan atau terpotong oleh beberapa task berbeda tanpa merusak hasil satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi yang hanya memakai variabel lokal di stack dan parameter input bersifat reentrant secara alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua task memanggil `strtok()` pada string berbeda secara bergantian saling merusak pointer statis internal pustaka C. Latihan: mengapa `printf()` pada task ber-stack kecil sering memicu overflow (kunci: karena `printf` memakai buffer stack lokal besar untuk pemformatan angka/float).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi internal newlib-nano secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga kestabilan kode aplikasi di atas kernel RTOS. Sumber: Barry (2024), Bab 4 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>D. Berbagi Driver Bus I2C/SPI Secara Aman Antar Task</h3></summary>
  <p><strong>Catatan:</strong> Membungkus driver perangkat keras bersama dengan mutex dan timeout terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pola transaksi atomik penuh (select CS -&gt; transfer -&gt; deselect CS) di bawah satu kunci.</p>
  <h4>Poin bahasan</h4><p>Kepemilikan bus; pemulihan error NACK/timeout; larangan memegang mutex bus saat menunggu delay panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Atomic Bus Transaction: penguncian mutex mencakup seluruh rangkaian tulis-alamat + baca-data agar tidak disisipi perangkat lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Take(mSPI) -&gt; CS_Low() -&gt; Transfer() -&gt; CS_High() -&gt; Give(mSPI).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Task A hanya mengunci saat menulis perintah lalu melepas kunci sebelum membaca hasil, Task B dapat masuk dan mengacaukan chip select perangkat. Latihan: di mana posisi `CS_High()` wajib berada sebelum `Give(mSPI)` (kunci: tepat sebelum melepas mutex agar transaksi tuntas atomik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail register periferal SPI/I2C spesifik MCU.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep mutex Bab 8D ke kasus driver nyata. Sumber: Barry (2024), Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Unit dan Integrasi Modul RTOS</h3></summary>
  <p><strong>Catatan:</strong> Menguji task, queue, dan sinkronisasi secara bertahap sebelum seluruh sistem digabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun uji asap (smoke test) untuk tiap task, injeksi burst data, dan pemeriksaan high water mark.</p>
  <h4>Poin bahasan</h4><p>Uji batas queue penuh; uji timeout mutex; verifikasi stack minimum setelah uji beban 1 jam; cek rasio Idle Task.</p>
  <h4>Definisi &amp; notasi</h4><p>RTOS Soak Test: pengujian beban kontinu jangka menengah untuk menangkap kebocoran memori, drift waktu, atau overflow stack jarang terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat lulus uji integrasi: 0 stack overflow, sisa stack tiap task &gt;= 20%, Idle CPU &gt;= 20%, dan 0 WDT reset tak terduga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjalankan sistem dengan laju sensor buatan 2x normal selama 30 menit memastikan queue tidak bocor dan heap stabil. Latihan: sebutkan 2 indikator runtime utama yang wajib diperiksa setelah soak test (kunci: Stack High Water Mark dan sisa free heap).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian sertifikasi keselamatan formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju analisis RTOS vs bare-metal Bab 16. Sumber: Barry (2024), Bab 3, 4 &amp; 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis Keputusan: RTOS vs Bare-Metal</h2></summary>
<p><strong>Catatan:</strong> Kerangka objektif memilih antara superloop bare-metal dan RTOS untuk proyek.</p>
  <details>
  <summary><h3>A. Indikator Kuantitatif Kapan Bare-Metal Lebih Baik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali proyek kecil di mana RTOS justru menambah kerumitan dan overhead tidak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban RAM/flash MCU kecil dan kesederhanaan jadwal tugas.</p>
  <h4>Poin bahasan</h4><p>MCU sangat kecil (flash &lt;= 16 KB, RAM &lt;= 2 KB); hanya 1-2 fungsi sederhana; tidak ada blocking I/O panjang; kebutuhan biaya minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Over-Engineering Penalty: tambahan memori stack, waktu debug sinkronisasi, dan kompleksitas konfigurasi yang tidak memberi nilai tambah pada sistem sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika total tugas &lt;= 3, semua non-blocking, dan RAM &lt; 4 KB, bare-metal superloop sering lebih cepat selesai dan lebih hemat daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali suhu satu sensor dengan satu relay dan satu tombol cukup memakai bare-metal superloop 200 baris kode. Latihan: sebutkan 2 keuntungan bare-metal pada MCU sangat kecil (kunci: jejak RAM/flash minimal dan tidak ada risiko race condition antar task).</p>
  <h4>Batas Cakupan</h4><p>Tidak menutup opsi pemakaian state machine ringan di bare-metal.</p>
  <h4>Keterkaitan</h4><p>Membandingkan kembali temuan awal Bab 1B secara kuantitatif. Sumber: Barry (2024), Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Kuat Proyek Membutuhkan RTOS</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi sistem yang mulai tidak terkelola dengan superloop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kombinasi kebutuhan waktu-nyata, protokol komunikasi kompleks, dan banyak modul paralel.</p>
  <h4>Poin bahasan</h4><p>Gabungan tugas cepat (motor/sensor) + tugas lambat blocking (TLS, SD card, UI); banyak pengembang paralel; kebutuhan determinisme ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Complexity Threshold: titik di mana menjaga responsivitas superloop memaksa perancang memecah semua pustaka menjadi state machine manual yang rapuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada minimal 2 tugas dengan tenggat waktu sangat berbeda (mis. 2 ms vs 500 ms) ditambah pustaka jaringan blocking, RTOS memberikan keuntungan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot bergerak dengan kontrol PID 5 ms, Wi-Fi telemetri, pembacaan LIDAR, dan logging SD card jauh lebih bersih dikelola di atas RTOS. Latihan: mengapa pustaka SD card/TLS menyulitkan superloop (kunci: karena operasi tulis/jabat tangan dapat blocking puluhan hingga ratusan ms).</p>
  <h4>Batas Cakupan</h4><p>Linux embedded dipertimbangkan bila butuh RAM puluhan MB dan aplikasi multimedia/web penuh.</p>
  <h4>Keterkaitan</h4><p>Memandu keputusan arsitektur proyek mekatronika nyata. Sumber: Barry (2024), Bab 1 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Perbandingan Trade-Off Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan langsung bare-metal vs RTOS pada 6 dimensi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan flash/RAM, latensi, keterbacaan kode, risiko bug sinkronisasi, skalabilitas, dan kurva belajar.</p>
  <h4>Poin bahasan</h4><p>Ringkasan objektif tanpa bias; pertimbangan ukuran tim dan masa pakai produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision Matrix: tabel pembobotan sederhana untuk menjustifikasi pilihan arsitektur secara tertulis di dokumen desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri bobot tiap kriteria (total 100%) sesuai proyek Anda: mis. RAM (25%), Determinisme (30%), Skalabilitas (25%), Waktu Rilis (20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek sensor baterai sekali pakai memberi bobot tinggi pada RAM/biaya (menang bare-metal), sedangkan pengontrol mesin CNC memberi bobot tinggi pada determinisme &amp; skalabilitas (menang RTOS). Latihan: bobot mana yang paling menentukan pada gateway IoT multi-protokol (kunci: skalabilitas &amp; penanganan I/O paralel).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada RTOS mikrokontroler open-source/standar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh konsep Bab 1-15 ke keputusan teknik. Sumber: Barry (2024), Bab 1.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Hibrida: Bare-Metal ISR Cepat + RTOS</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan eksekusi ultra-deterministik perangkat keras dengan kemudahan task RTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan tugas frekuensi sangat tinggi (mis. 20 kHz PWM arus) di ISR di luar jangkauan syscall RTOS.</p>
  <h4>Poin bahasan</h4><p>Pemisahan domain keras (ISR prioritas di atas ceiling syscall) dari domain aplikasi (task FreeRTOS); komunikasi data lewat buffer lock-free sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid Real-Time Architecture: memakai ISR bare-metal untuk loop mikrodetik dan RTOS untuk koordinasi milidetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop kontrol arus 20 kHz (50 us) berjalan di ISR timer prioritas 1 (tanpa API RTOS), sementara loop posisi 500 Hz (2 ms) berjalan sebagai task FreeRTOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: drive motor BLDC modern tidak memaksa RTOS melakukan context switch 20.000 kali/detik karena loop arus berada di ISR cepat terpisah. Latihan: mengapa loop 20 kHz tidak efisien dijadikan task RTOS biasa (kunci: overhead context switch akan menyita porsi besar CPU).</p>
  <h4>Batas Cakupan</h4><p>Wajib mematuhi aturan larangan API FromISR dari Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keunggulan bare-metal dan RTOS pada sistem mekatronika cepat. Sumber: Barry (2024), Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Migrasi Bertahap dari Superloop ke RTOS</h3></summary>
  <p><strong>Catatan:</strong> Mengubah firmware lama yang mulai berat menjadi arsitektur task RTOS secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan porting bertahap tanpa menulis ulang driver perangkat keras yang sudah stabil.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: bungkus superloop lama ke 1 task utama -&gt; Tahap 2: pisahkan task blocking lambat -&gt; Tahap 3: pisahkan loop kontrol periodik -&gt; Tahap 4: pasang mutex/queue &amp; uji soak.</p>
  <h4>Definisi &amp; notasi</h4><p>Incremental Porting: strategi migrasi berisiko rendah yang menjaga fungsionalitas mesin tetap bekerja pada setiap langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari pemisahan satu tugas paling sering menyebabkan blocking terlebih dahulu (mis. SD card atau jaringan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan hanya rutin tulis log SD card ke task berprioritas rendah dengan queue langsung memulihkan jitter loop sensor di sistem lama. Latihan: urutkan 3 langkah pertama memigrasikan superloop dengan fungsi baca sensor, kontrol motor, dan kirim Wi-Fi (kunci: bungkus semua ke 1 task -&gt; pisahkan Wi-Fi -&gt; pisahkan kontrol motor).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergantian arsitektur chip MCU.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis keputusan menuju studi kasus terpadu Bab 17. Sumber: Barry (2024), Bab 1 &amp; 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Pengendali Robot Mobil Berbasis FreeRTOS</h2></summary>
<p><strong>Catatan:</strong> Perancangan lengkap 4 task, queue, mutex, dan verifikasi RTA pada satu MCU.</p>
  <details>
  <summary><h3>A. Spesifikasi Tugas, Periode, dan Prioritas Robot</h3></summary>
  <p><strong>Catatan:</strong> Merancang arsitektur perangkat lunak robot beroda dua berbasis mikrokontroler ARM Cortex-M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan daftar task, periode T, WCET C, ukuran stack, dan prioritas berdasarkan RMS.</p>
  <h4>Poin bahasan</h4><p>Task_Ctrl (P=4, T=5 ms, C=0,8 ms); Task_IMU (P=3, T=10 ms, C=1,5 ms); Task_Comm (P=2, T=50 ms, C=5 ms); Task_Log (P=1, T=200 ms, C=12 ms).</p>
  <h4>Definisi &amp; notasi</h4><p>System Task Table: dokumen ringkasan tunggal seluruh parameter penjadwalan dan memori firmware robot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utilisasi total U = (0,8/5) + (1,5/10) + (5/50) + (12/200) = 0,16 + 0,15 + 0,10 + 0,06 = 0,47 (47%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk n=4 task, batas cukup Liu-Layland = 4 x (2^(1/4) - 1) ~ 0,757 (75,7%). Karena U = 0,47 &lt;= 0,757, seluruh tenggat dijamin terpenuhi. Latihan: berapa sisa utilisasi CPU sebelum mencapai batas 75,7% (kunci: 28,7%).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan driver visi komputer atau ROS pada komputer pendamping.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh teori RMS Bab 5B dan stratifikasi Bab 14E. Sumber: Liu &amp; Layland (1973); Barry (2024), Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Rancangan Komunikasi IPC dan Perlindungan Bus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keempat task dengan primitif sinkronisasi paling tepat dan bebas deadlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih Mailbox untuk data IMU terbaru, Queue untuk paket perintah/log, dan Mutex untuk bus I2C.</p>
  <h4>Poin bahasan</h4><p>Mailbox `xImuMailbox` (len=1); Queue `xLogQueue` (len=16, 32 B); Mutex `xI2cMutex` (dengan PIP); Task Notification dari ISR encoder.</p>
  <h4>Definisi &amp; notasi</h4><p>Data Flow Wiring: peta aliran data jelas yang memastikan tidak ada variabel global telanjang diakses lintas prioritas.</p>
  <h4>Rumus &amp; prosedur</h4><p>RAM IPC payload utama: Mailbox ~40 B + LogQueue (16 x 32 = 512 B) + overhead kernel ~300 B -&gt; total ~852 byte.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `Task_IMU` menulis quaternion terbaru ke `xImuMailbox` via `xQueueOverwrite`, dan `Task_Ctrl` membacanya tiap 5 ms via `xQueuePeek` tanpa pernah blocking lama. Latihan: mengapa `Task_Log` memakai queue sedangkan `Task_IMU` memakai mailbox (kunci: log tidak boleh hilang berurutan, kontrol motor hanya butuh sudut terbaru).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail protokol radio Bluetooth/Wi-Fi.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7, Bab 8, dan Bab 9E dalam satu aplikasi nyata. Sumber: Barry (2024), Bab 5 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kelayakan RTA dengan Faktor Blocking Mutex</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan waktu akses bus I2C maksimum ke verifikasi tenggat `Task_Ctrl` dan `Task_IMU`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis bahwa margin tenggat tetap aman meski ada perebutan sumber daya.</p>
  <h4>Poin bahasan</h4><p>Asumsi B_IMU = 0,4 ms (pembacaan sensor lambat) dan overhead switch t_cs = 0,02 ms per siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>End-to-End Timing Proof: verifikasi akhir sebelum implementasi bahwa seluruh R_i &lt;= D_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk `Task_IMU` (T=10 ms): W^(0)=1,5+0,4=1,9; W^(1)=1,9 + ceil(1,9/5)*0,8 = 2,7; W^(2)=1,9 + ceil(2,7/5)*0,8 = 2,7 ms (&lt;= 10 ms, LULUS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: waktu respons terburuk `Task_IMU` adalah 2,7 ms (margin 7,3 ms atau 73% dari periode 10 ms). Latihan: apakah `Task_IMU` tetap lulus jika C_Ctrl naik dari 0,8 ms menjadi 1,5 ms (kunci: W = 1,9 + 1,5 = 3,4 ms &lt;= 10 ms, tetap LULUS).</p>
  <h4>Batas Cakupan</h4><p>Angka WCET tetap wajib diukur ulang di hardware aktual.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan persamaan RTA Bab 5D dan Bab 9D. Sumber: Silberschatz dkk. (2018), Bab 5; Barry (2024), Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Memori Statis dan Keamanan Runtime</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total pemakaian RAM MCU 64 KB dan mengaktifkan pengaman stack serta WDT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai alokasi statis penuh agar nol risiko kegagalan heap selama robot beroperasi.</p>
  <h4>Poin bahasan</h4><p>Stack: Ctrl 1,5 KB, IMU 1,5 KB, Comm 2 KB, Log 2,5 KB, Idle/Timer 2 KB; TCB + IPC 2 KB; Driver/App 10 KB.</p>
  <h4>Definisi &amp; notasi</h4><p>Compile-Time Memory Verification: memastikan pemakaian RAM puncak selalu terkendali dari file .map linker.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total RAM terpakai = 1,5 + 1,5 + 2,0 + 2,5 + 2,0 + 2,0 + 10,0 = 21,5 KB dari 64 KB (utilisasi 33,6%, sisa cadangan 42,5 KB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengaktifkan `configCHECK_FOR_STACK_OVERFLOW = 2` dan supervisor WDT 500 ms memastikan jika `Task_Log` membeku saat SD card macet, robot masuk kondisi aman motor mati. Latihan: berapa sisa RAM jika buffer log diperbesar 4 KB (kunci: 38,5 KB).</p>
  <h4>Batas Cakupan</h4><p>Angka TCB/IPC merupakan estimasi konservatif khas ARM Cortex-M.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2D, Bab 10E, dan Bab 12C-12D. Sumber: Barry (2024), Bab 3 &amp; 4.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Uji Runtime dan Verifikasi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur uji performa CPU, jitter periodik, dan pemulihan gangguan pada robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil perhitungan teoretis selaras dengan perilaku aktual di atas perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Ukur jitter pin GPIO `Task_Ctrl` (target &lt; 100 us); cek `uxTaskGetStackHighWaterMark` tiap task; uji lepas kabel sensor I2C; uji beban penuh 1 jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Hardware-in-the-Loop Validation: konfirmasi angka aktual di osiloskop dan debugger terhadap model kertas Bab 17A-17D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: jitter &lt; 2% periode (100 us pada 5 ms), sisa stack &gt;= 25%, dan motor berhenti aman saat I2C timeout.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian osiloskop menunjukkan `Task_Ctrl` berjalan tiap 5,00 ms +/- 0,03 ms dan sisa Idle CPU aktual adalah 51% (mendekati estimasi 53%). Latihan: sebutkan 3 uji gangguan wajib sebelum robot dilepas di lantai lab (kunci: cabut sensor I2C, lepas SD card, dan banjir perintah komunikasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi keselamatan robot kolaboratif ISO 10218.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus utama menuju sintesis Bab 18. Sumber: Barry (2024), Bab 4 &amp; 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup, Checklist Kesiapan RTOS, dan Transisi</h2></summary>
<p><strong>Catatan:</strong> Sintesis seluruh konsep internal RTOS, checklist rilis, dan arah belajar berikutnya.</p>
  <details>
  <summary><h3>A. Sintesis Arsitektur Internal RTOS dari Dalam</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan model task, scheduler, context switch, IPC, sinkronisasi, dan memori dalam satu peta utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterkaitan erat antar subsistem kernel sehingga tidak ada keputusan desain yang berdiri sendiri.</p>
  <h4>Poin bahasan</h4><p>TCB + Stack -&gt; State Lists -&gt; Fixed-Priority Preemptive + PendSV -&gt; Queue/Event/Notification -&gt; Mutex PIP + Lock Ordering -&gt; Static/Heap4 Memory.</p>
  <h4>Definisi &amp; notasi</h4><p>Systems Mental Model: kemampuan membayangkan alur perpindahan CPU dan data di dalam mikrokontroler setiap kali interupsi atau API RTOS dipanggil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kematangan Firmware RTOS = Jadwal Terbukti (Bab 5) + Overhead Terkendali (Bab 6) + Sinkronisasi Bebas Deadlock (Bab 8-10) + Memori Pasti (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu diagram halaman merangkum interaksi ISR -&gt; PendSV -&gt; Ready List -&gt; Mutex -&gt; WDT Supervisor sebagai pegangan tim. Latihan: jelaskan dalam 2 kalimat mengapa priority inheritance tidak bisa menggantikan lock ordering (kunci: PIP mengatasi priority inversion, sedangkan lock ordering mencegah deadlock circular wait).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa menambah API baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 17 Buku 64. Sumber: Barry (2024), Bab 1-10; Silberschatz dkk. (2018), Bab 5-7.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Kesiapan Produksi Firmware RTOS</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa biner sebelum firmware di-flash ke produk lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi disiplin stack, prioritas ISR, lock ordering, timeout, dan pengawasan WDT.</p>
  <h4>Poin bahasan</h4><p>Cek configCHECK_FOR_STACK_OVERFLOW=2; cek prioritas NVIC vs ceiling syscall; cek 0 pemakaian vTaskDelay pada loop periodik; cek 0 API blocking di ISR/timer; cek WDT supervisor; cek sisa RAM &gt;= 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>Firmware Release Gate: titik audit mutu terakhir untuk mencegah bug klasik RTOS lolos ke unit pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>100% butir kritis keselamatan (ISR priority, stack overflow hook, timeout mutex, WDT supervisor) wajib LULUS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim melewati 10 butir checklist sebelum merilis firmware v1.0 pengendali robot mobil dan menemukan 1 panggilan `vTaskDelay` tersisa di dalam callback timer. Latihan: adaptasikan 5 butir paling kritis checklist untuk proyek MCU Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit sertifikasi IEC 61508 formal.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh aturan emas dari Bab 2 hingga Bab 17. Sumber: Barry (2024), Bab 2-10.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Troubleshooting Cepat Bug Klasik RTOS</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gejala kegagalan di lapangan ke akar masalah RTOS yang paling mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat proses isolasi saat firmware macet, reset acak, atau jitter membesar.</p>
  <h4>Poin bahasan</h4><p>Reset acak -&gt; cek stack overflow/NVIC priority; Beku total (CPU 0%) -&gt; cek deadlock/self-deadlock; Tugas rendah berhenti -&gt; cek starvation/blocking; Data korup -&gt; cek race condition/torn read.</p>
  <h4>Definisi &amp; notasi</h4><p>Symptom-to-Root-Cause Map: panduan diagnosis cepat sebelum menghabiskan waktu membaca ulang ribuan baris driver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek awal: (1) High Water Mark stack -&gt; (2) configASSERT/HardFault handler -&gt; (3) Prioritas NVIC -&gt; (4) Timeout mutex &amp; queue.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: firmware yang selalu HardFault saat paket UART masuk ternyata melanggar batas `configMAX_SYSCALL_INTERRUPT_PRIORITY`. Latihan: hubungkan gejala `data struct setengah lama setengah baru` ke kemungkinan penyebab dan solusinya (kunci: race condition/torn read; lindungi dengan mutex atau critical section pendek).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penggunaan logic analyzer tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesiapan pemeliharaan jangka panjang di tim rekayasa. Sumber: Barry (2024), Bab 4, 7 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Eksperimen Mandiri di Simulator/Board MCU</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rencana latihan praktis 3 tahap untuk memantapkan intuisi RTOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencoba langsung perilaku preemption, priority inversion, dan context switch di perangkat keras murah.</p>
  <h4>Poin bahasan</h4><p>Lab 1: dua task periodik + vTaskDelayUntil diukur di pin GPIO; Lab 2: memicu lalu memperbaiki priority inversion dengan semaphore vs mutex; Lab 3: pipeline ISR -&gt; queue -&gt; consumer.</p>
  <h4>Definisi &amp; notasi</h4><p>Hands-On Kernel Lab: eksperimen terkontrol yang membuktikan secara visual teori penjadwalan dan sinkronisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati perubahan bentuk gelombang osiloskop saat Anda menukar `xSemaphoreCreateBinary` menjadi `xSemaphoreCreateMutex`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam waktu 1 jam di board STM32 atau ESP32, mahasiswa dapat melihat langsung Task H terbebas dari blocking Task M begitu PIP aktif. Latihan: selesaikan minimal Lab 1 dan ukur drift vTaskDelay vs vTaskDelayUntil.</p>
  <h4>Batas Cakupan</h4><p>Catatan: pada ESP32 dual-core, sematkan task ke satu core yang sama agar perilaku single-core terlihat jelas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin pengujian dari Bab 15E. Sumber: Barry (2024), Bab 4, 5 &amp; 8.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi ke Sistem Tertanam Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca menuju topik selanjutnya dalam rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan langkah berikutnya sesuai kebutuhan karier (keamanan firmware, komunikasi industri, atau Linux embedded di bidang 08).</p>
  <h4>Poin bahasan</h4><p>Lanjutan komunikasi/periferal/kontrol pada rumpun ini; RTOS multi-core SMP sebagai topik pengayaan; Linux embedded (bidang 08 Ilmu Komputer).</p>
  <h4>Definisi &amp; notasi</h4><p>Curriculum Bridge: penutup buku yang menempatkan penguasaan RTOS dalam peta besar keahlian teknik mekatronika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai penuh sinkronisasi, determinisme, dan memori RTOS sebelum melompat ke sistem operasi multi-core atau embedded Linux kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang ingin mendalami sistem operasi ber-MMU diarahkan ke cabang Sistem Operasi dan Arsitektur Komputer (bidang 08). Latihan: tentukan 1 proyek mini ber-RTOS yang ingin Anda bangun dalam 2 minggu ke depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci buku-buku lain di luar Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 64 dengan rapi dan terarah. Sumber: Barry (2024), Bab 1 &amp; 10; Silberschatz dkk. (2018), Bab 5.</p>
  </details>
</details>


<h2>Daftar Pustaka</h2>
<ul>
<li>Barry, R., &amp; The FreeRTOS Team (2024). <em>Mastering the FreeRTOS Real Time Kernel: A Hands-On Tutorial Guide</em> (Release v1.1.0 Edition, FreeRTOS V10.6.2). https://www.freertos.org/Documentation/02-Kernel/07-Books-and-manual/01-RTOS_book</li>
<li>Liu, C. L., &amp; Layland, J. W. (1973). Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment. <em>Journal of the ACM</em>, 20(1), 46-61.</li>
<li>Silberschatz, A., Galvin, P. B., &amp; Gagne, G. (2018). <em>Operating System Concepts</em> (ed. ke-10). John Wiley &amp; Sons.</li>
</ul>
