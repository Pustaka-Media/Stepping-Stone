<h1>Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat lunak PLC; lima bahasa: ladder diagram (LD), function block diagram (FBD), structured text (ST), sequential function chart (SFC), instruction list (IL — usang sejak edisi 3, disebut untuk migrasi); kekuatan dan kelemahan tiap bahasa; organisasi program (POU) ringkas — detail organisasi milik Buku 18 (Kontrol Mekatronika dan Robotika); standar tugas (task) dan model eksekusi; portabilitas antar-vendor. TIDAK membahas instruksi detail per bahasa (milik Buku 15 dan 17 (Kontrol Mekatronika dan Robotika)), tidak membahas standar komunikasi (milik Buku 20 (Kontrol Mekatronika dan Robotika)), dan tidak membahas pemilihan vendor PLC detail (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Peta Ekosistem IEC 61131-3:2013 dan Kedudukan Lima Bahasa Kontrol</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan posisi IEC 61131-3:2013 di dalam keluarga standar IEC 61131 serta menjelaskan mengapa satu kontroler industri menyediakan beberapa paradigma bahasa yang saling melengkapi. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Sejarah revisi IEC 61131-3 dari Edisi 1 hingga Edisi 3 (2013) dan Edisi 4 (2025)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan evolusi standar pemrograman PLC dari edisi awal 1993, Edisi 2 (2003), Edisi 3 (2013), hingga Edisi 4 (2025) beserta status bahasa secara tepat pada konteks sejarah revisi iec 61131-3 dari edisi 1 hingga edisi 3 (2013) dan edisi 4 (2025).</p>

  <h4>Poin bahasan</h4>
  <p>Evolusi standar pemrograman PLC dari edisi awal 1993, Edisi 2 (2003), Edisi 3 (2013), hingga Edisi 4 (2025) beserta status bahasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IEC 61131-3:2013 (edisi ke-3); IEC 61131-3:2025 (edisi ke-4); PADT (Programming and Debugging Tool); status deprecated pada IL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (IEC 61131-3:2013 (edisi ke-3)); (2) terapkan ketentuan teknisnya — kronologi perubahan utama meliputi pengenalan OOP pada 2013, penandaan usang Instruction List (IL), dan penghapusan IL pada edisi 2025; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan berkas proyek lama berbasis IL (Edisi 2) dengan proyek modern LD/ST pada CODESYS V3.5 atau OpenPLC. Latihan: susun tabel tiga kolom yang memetakan tiga fitur baru IEC 61131-3:2013 terhadap dampak migrasi kode pabrik lama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah perangkat keras PLC spesifik vendor atau detail spesifikasi kelistrikan modul I/O (IEC 61131-2:2017).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk buku ini sekaligus menyambung pembahasan dasar ladder diagram dari Buku 15 (Kontrol Mekatronika dan Robotika).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Instruction List masih direkomendasikan untuk proyek baru padahal sudah usang sejak IEC 61131-3:2013.</p>

  </details>

  <details>
  <summary><h3>B. Posisi Bagian 3 di dalam keluarga standar IEC 61131 (Part 1 sampai Part 10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan hubungan Bagian 3 dengan informasi umum (Part 1), uji perangkat (Part 2), panduan pengguna (Part 4), dan format XML (Part 10) secara tepat pada konteks posisi bagian 3 di dalam keluarga standar iec 61131 (part 1 sampai part 10).</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan Bagian 3 dengan informasi umum (Part 1), uji perangkat (Part 2), panduan pengguna (Part 4), dan format XML (Part 10).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IEC 61131-1:2003; IEC 61131-2:2017; IEC 61131-3:2013; IEC 61131-10:2019 (PLCopen XML).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (IEC 61131-1:2003); (2) terapkan ketentuan teknisnya — pemisahan tanggung jawab antara standar perangkat keras, semantik bahasa, dan pertukaran proyek lintas alat rekayasa; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S1] (IEC 61131-1:2003); [S2] (IEC 61131-2:2017); [S3] (IEC 61131-3:2013); [S5] (IEC 61131-10:2019); [S10] (IEC 61131-4:2004).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan bagan dependensi proyek yang menghubungkan spesifikasi perangkat IEC 61131-2:2017 ke kode aplikasi IEC 61131-3:2013 dan ekspor IEC 61131-10:2019. Latihan: petakan empat dokumen standar IEC 61131 untuk audit teknis mesin pengemasan baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil komunikasi industri IEC 61784 atau IEC 61158 secara rinci (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kerangka normatif sebelum memasuki arsitektur perangkat lunak PLC pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan persyaratan EMC/listrik dari IEC 61131-2:2017 ke dalam klausul sintaks bahasa di IEC 61131-3:2013.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi paradigma: bahasa grafis (LD, FBD, SFC) dan tekstual (ST, IL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan perbedaan representasi visual aliran daya/sinyal/keadaan versus representasi tekstual berbasis pernyataan dan akumulator secara tepat pada konteks klasifikasi paradigma.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan representasi visual aliran daya/sinyal/keadaan versus representasi tekstual berbasis pernyataan dan akumulator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa grafis: LD, FBD, SFC; bahasa tekstual: ST (terstruktur ala Pascal) dan IL (rendah ala assembly).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Bahasa grafis: LD); (2) terapkan ketentuan teknisnya — karakteristik kognitif masing-masing paradigma saat dibaca oleh teknisi pemeliharaan versus insinyur perangkat lunak kontrol; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan satu logika interlock pompa yang sama dalam cuplikan LD, FBD, dan ST berdampingan. Latihan: tentukan paradigma paling sesuai bagi tim pemeliharaan listrik yang hanya terbiasa membaca skema relai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian sintaks instruksi timer, counter, atau aritmatika tiap bahasa (milik Buku 15 dan 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman status standar dengan peta paradigma sebelum meninjau kriteria kepatuhan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan SFC sebagai bahasa instruksi murni padahal SFC membutuhkan bahasa lain untuk aksi dan kondisi transisi.</p>

  </details>

  <details>
  <summary><h3>D. Tingkat kepatuhan, tabel fitur vendor, dan peran konsorsium PLCopen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mekanisme compliance table yang wajib disediakan pembuat IDE dan kontribusi PLCopen dalam mendorong keseragaman secara tepat pada konteks tingkat kepatuhan, tabel fitur vendor, dan peran konsorsium plcopen.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme compliance table yang wajib disediakan pembuat IDE dan kontribusi PLCopen dalam mendorong keseragaman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Feature Table; Common Elements; PLCopen TC6 XML; sertifikasi IEC 61131-3 Base/Extended.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Feature Table); (2) terapkan ketentuan teknisnya — bagaimana dua lingkungan pengembangan yang sama-sama menyebut diri patuh standar tetap memiliki perbedaan fitur opsional; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tabel Kepatuhan); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa contoh baris tabel kepatuhan tipe data LINT dan WSTRING pada lembar spesifikasi perangkat lunak. Latihan: buat daftar periksa lima item wajib untuk memverifikasi klaim kepatuhan IEC 61131-3:2013 dari dua alat rekayasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan perbandingan komersial atau pemilihan merek PLC tertentu (di luar cakupan seri ini).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kepatuhan ini ke strategi portabilitas dan IEC 61131-10:2019 di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh kode otomatis dapat dikompilasi ulang tanpa modifikasi di semua platform hanya karena berlabel IEC.</p>

  </details>

  <details>
  <summary><h3>E. Alur rekayasa aplikasi kontrol dari spesifikasi fungsi hingga komisioning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan tahapan pemodelan kebutuhan, pemilihan bahasa per modul, pengkodean POU, simulasi, dan serah terima pabrik secara tepat pada konteks alur rekayasa aplikasi kontrol dari spesifikasi fungsi hingga komisioning.</p>

  <h4>Poin bahasan</h4>
  <p>Tahapan pemodelan kebutuhan, pemilihan bahasa per modul, pengkodean POU, simulasi, dan serah terima pabrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FDS (Functional Design Specification); arsitektur POU; FAT (Factory Acceptance Test); SAT (Site Acceptance Test).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FDS (Functional Design Specification)); (2) terapkan ketentuan teknisnya — keterkaitan antara kualitas dekomposisi awal dan kemudahan pemecahan masalah saat lini produksi berjalan 24 jam; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun alur empat tahap untuk mesin pencucian botol yang memisahkan mode otomatis (SFC), kendali suhu (FBD), dan interlock katup (LD). Latihan: tuliskan pembagian tugas bahasa untuk tiga modul utama dalam satu proyek pengisian cairan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur keselamatan fungsional atau arsitektur E-Stop PL/SIL (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi pengantar arsitektur Configuration–Resource–Task pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis seluruh kode dalam satu program LD monolitik sebelum menetapkan struktur FDS dan batas bahasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Arsitektur Perangkat Lunak PLC: Configuration, Resource, dan Task</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan model hierarki perangkat lunak IEC 61131-3:2013 dari tingkat sistem kontrol hingga unit eksekusi terjadwal. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Hierarki Configuration dan pemetaan perangkat keras kontroler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan definisi Configuration sebagai wadah perangkat lunak teratas yang merepresentasikan satu sistem PLC atau rak kontrol secara tepat pada konteks hierarki configuration dan pemetaan perangkat keras kontroler.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Configuration sebagai wadah perangkat lunak teratas yang merepresentasikan satu sistem PLC atau rak kontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CONFIGURATION ... END_CONFIGURATION; VAR_GLOBAL; access paths; pemetaan I/O fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (CONFIGURATION ... END_CONFIGURATION); (2) terapkan ketentuan teknisnya — isolasi batas konfigurasi untuk sistem terpusat vs multi-kontroler serta hubungan variabel global terhadap antarmuka luar; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Model Konfigurasi); [S8] (Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan struktur Configuration untuk stasiun pemilah kotak dengan dua jalur sensor dan satu konveyor utama. Latihan: rancang blok deklarasi CONFIGURATION ringkas yang mendefinisikan dua variabel global status darurat dan mode operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol pertukaran data antar-PLC di jaringan pabrik (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan konteks ekosistem Bab 1 menjadi struktur fisik-logis pertama di proyek PLC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh variabel kerja internal POU di tingkat VAR_GLOBAL konfigurasi sehingga merusak enkapsulasi.</p>

  </details>

  <details>
  <summary><h3>B. Resource sebagai inti pemrosesan dan isolasi domain eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan peran Resource dalam mewakili satu CPU atau unit pemrosesan independen di dalam sebuah Configuration secara tepat pada konteks resource sebagai inti pemrosesan dan isolasi domain eksekusi.</p>

  <h4>Poin bahasan</h4>
  <p>Peran Resource dalam mewakili satu CPU atau unit pemrosesan independen di dalam sebuah Configuration.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RESOURCE ... ON &lt;processor_type&gt; END_RESOURCE; CPU multi-core; pemisahan memori lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (RESOURCE ... ON kurang dari processor_typelebih dari  END_RES); (2) terapkan ketentuan teknisnya — bagaimana satu Configuration dapat menampung lebih dari satu Resource yang berjalan paralel tanpa saling menimpa memori lokal; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Model Konfigurasi); [S8] (Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modelkan kontroler mesin cetak dengan Resource_Motion dan Resource_HMI_Logic terpisah. Latihan: sebutkan dua risiko ketika dua Resource mengakses variabel yang sama tanpa mekanisme sinkronisasi yang jelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur mikroprosesor perangkat keras atau sistem operasi waktu nyata tingkat kernel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Configuration ke penjadwalan Task di dalam setiap Resource.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap Program otomatis berjalan di CPU terpisah padahal seluruhnya dapat berada dalam satu Resource.</p>

  </details>

  <details>
  <summary><h3>C. Deklarasi Task: periodik (cyclic), berbasis kejadian (event), dan latar belakang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan jenis-jenis Task yang mengendalikan kapan dan seberapa sering sebuah Program atau instance Function Block dijalankan secara tepat pada konteks deklarasi task.</p>

  <h4>Poin bahasan</h4>
  <p>Jenis-jenis Task yang mengendalikan kapan dan seberapa sering sebuah Program atau instance Function Block dijalankan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TASK name (INTERVAL := T#10ms, PRIORITY := 2); SINGLE := trigger_bool; freewheeling task.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (TASK name (INTERVAL := T#10ms); (2) terapkan ketentuan teknisnya — perbedaan perilaku jitter, latensi respons, dan potensi starvation antara tugas periodik, event-driven, dan latar belakang; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Model Konfigurasi); [S8] (Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sistem konveyor pemilah: Task_Sensor (T#5ms, prioritas 1), Task_Analog (T#20ms, prioritas 2), dan Task_Log (T#100ms, prioritas 3); rasio laju pindai Task_Sensor terhadap Task_Log adalah 20:1. Latihan: jelaskan dampak apabila Task_Log diberi prioritas 1 di atas Task_Sensor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma penjadwalan RTOS komersial atau tuning kernel Linux real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter numerik yang akan dianalisis secara matematis dengan RMA pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan prioritas tertinggi pada tugas pencatatan log yang memakan waktu sehingga mengganggu loop kontrol kritis.</p>

  </details>

  <details>
  <summary><h3>D. Pengikatan Program dan instance Function Block ke dalam Task</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan aturan deklarasi WITH pada IEC 61131-3:2013 untuk menugaskan unit eksekusi ke jadwal waktu tertentu secara tepat pada konteks pengikatan program dan instance function block ke dalam task.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan deklarasi WITH pada IEC 61131-3:2013 untuk menugaskan unit eksekusi ke jadwal waktu tertentu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PROGRAM P1 WITH Task_PID_FBD : ControlLoop; FB instance binding; eksekusi berurutan dalam satu Task.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (PROGRAM P1 WITH Task_PID_FBD : ControlLo); (2) terapkan ketentuan teknisnya — konsekuensi urutan deklarasi terhadap aliran data antar-program dalam siklus task yang sama (zero-cycle vs one-cycle delay); (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Model Konfigurasi); [S8] (Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun deklarasi pengikatan tiga Program (P_ReadSensor, P_Compute, P_DriveOut) pada satu Resource dengan urutan deterministik. Latihan: jelaskan perubahan keterlambatan sinyal bila urutan P_Compute dan P_DriveOut dibalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur detail dekomposisi library POU berskala besar (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan deklarasi Task ke eksekusi aktual model siklus pindai pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat dua instance yang memodifikasi output fisik sama ke dua Task dengan prioritas berbeda sehingga menimbulkan race condition.</p>

  </details>

  <details>
  <summary><h3>E. Variabel global, Access Paths, dan komunikasi internal antar-Resource</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mekanisme berbagi data lintas Resource secara terstruktur melalui Access Paths tanpa melanggar batas cakupan secara tepat pada konteks variabel global, access paths, dan komunikasi internal antar-resource.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme berbagi data lintas Resource secara terstruktur melalui Access Paths tanpa melanggar batas cakupan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VAR_ACCESS ... READ_ONLY / READ_WRITE; VAR_GLOBAL; konsistensi snapshot data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (VAR_ACCESS ... READ_ONLY / READ_WRITE); (2) terapkan ketentuan teknisnya — pentingnya penentuan arah akses baca-tulis tunggal (single-writer principle) untuk mencegah data korup pada pemrosesan paralel; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Model Konfigurasi); [S8] (Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang deklarasi VAR_ACCESS untuk mengekspor nilai suhu proses dari Resource_Temp ke tampilan diagnostik dengan atribut READ_ONLY. Latihan: tuliskan kebijakan single-writer untuk tiga variabel status mesin antar dua Resource.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkabelan atau pengalamatan registri protokol Modbus/PROFINET/OPC UA (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka sistem tipe data IEC 61131-3:2013 pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan dua Task berbeda menulis ke variabel global yang sama tanpa mekanisme mutual exclusion atau buffer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sistem Tipe Data Dasar, Generik, dan Turunan Pengguna (UDT)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan disiplin pengetikan kuat (strong typing) IEC 61131-3:2013 yang menjamin keamanan komputasi dan kejelasan representasi memori. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Tipe data bilangan bulat bertanda/tak bertanda dan titik mengambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan rentang bit, presisi, serta pemilihan tipe SINT, INT, DINT, LINT, USINT, UINT, UDINT, ULINT, REAL, dan LREAL secara tepat pada konteks tipe data bilangan bulat bertanda/tak bertanda dan titik mengambang.</p>

  <h4>Poin bahasan</h4>
  <p>Rentang bit, presisi, serta pemilihan tipe SINT, INT, DINT, LINT, USINT, UINT, UDINT, ULINT, REAL, dan LREAL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>INT (16-bit, −32.768 s.d. 32.767); DINT (32-bit); REAL (IEEE 754 32-bit); LREAL (64-bit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (INT (16-bit); (2) terapkan ketentuan teknisnya — trade-off antara penggunaan memori, kecepatan eksekusi CPU, dan risiko overflow atau kehilangan presisi saat integrasi numerik; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tipe Data); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung penggunaan memori 16 kanal analog INT (32 byte) dibandingkan LREAL (128 byte) pada buffer I/O. Latihan: pilih tipe data paling aman untuk penghitung total produksi botol yang mencapai 50 juta unit per tahun dan buktikan tidak terjadi overflow.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instruksi aritmatika rinci ADD/SUB/MUL/DIV atau scaling register (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan batas memori Resource dari Bab 2 ke representasi nilai data di dalam POU.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan INT 16-bit untuk akumulator produksi berjumlah besar sehingga nilainya berputar menjadi negatif setelah 32.767.</p>

  </details>

  <details>
  <summary><h3>B. Tipe data bit-string, boolean, karakter, dan string panjang variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan karakteristik BOOL, BYTE, WORD, DWORD, LWORD, CHAR, WCHAR, STRING, dan WSTRING dalam pengolahan status serta teks secara tepat pada konteks tipe data bit-string, boolean, karakter, dan string panjang variabel.</p>

  <h4>Poin bahasan</h4>
  <p>Karakteristik BOOL, BYTE, WORD, DWORD, LWORD, CHAR, WCHAR, STRING, dan WSTRING dalam pengolahan status serta teks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>BOOL (TRUE/FALSE); WORD (16-bit tanpa interpretasi aritmatika); STRING['...'] vs WSTRING["..."] (ISO/IEC 10646).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (BOOL (TRUE/FALSE)); (2) terapkan ketentuan teknisnya — perbedaan semantik antara bit-string (masking/pola bit) dan bilangan bulat serta pengelolaan batas panjang karakter; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tipe Data); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pemetaan 8 status katup dalam satu BYTE dibandingkan delapan tag BOOL terpisah. Latihan: tentukan perbedaan tanda kutip literal antara STRING dan WSTRING untuk menyimpan kode batch dan nama operator berkarakter khusus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi bit shift/rotate mendalam untuk sequencer (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tipe numerik dengan tipe logis dan tekstual untuk antarmuka diagnostik dan pesan alarm.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan operasi penjumlahan langsung pada tipe WORD tanpa konversi eksplisit karena mengira WORD identik dengan UINT.</p>

  </details>

  <details>
  <summary><h3>C. Literal waktu, durasi, tanggal, dan jam (TIME, LTIME, DATE, TOD, DT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan format baku IEC 61131-3:2013 untuk menyatakan selang waktu dan cap waktu dengan presisi milidetik hingga nanodetik secara tepat pada konteks literal waktu, durasi, tanggal, dan jam (time, ltime, date, tod, dt).</p>

  <h4>Poin bahasan</h4>
  <p>Format baku IEC 61131-3:2013 untuk menyatakan selang waktu dan cap waktu dengan presisi milidetik hingga nanodetik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T#6m30s15ms (nilai overflow unit tunggal hanya sah pada unit paling kiri seperti T#90s); LTIME (64-bit nanodetik); D#2026-12-23; TOD#14:30:00; DT#2026-12-23-14:30:00.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (T#6m30s15ms (nilai overflow unit tunggal); (2) terapkan ketentuan teknisnya — penerapan tipe durasi yang tahan terhadap pergantian tanggal dan perbedaan TIME vs LTIME pada kontrol gerak cepat; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tipe Data); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan literal TIME untuk jeda pembersihan 2 menit 45 detik 500 ms serta cap waktu kalibrasi harian menggunakan DT. Latihan: konversi 1,25 jam ke format literal durasi IEC baku dan periksa apakah nilainya berada dalam rentang TIME 32-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cara kerja internal timer TON/TOF/TP secara rinci (milik Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konsistensi satuan waktu bagi spesifikasi perioda Task dan parameter SFC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan durasi timer sebagai bilangan bulat polos tanpa satuan sehingga menimbulkan salah tafsir milidetik vs detik.</p>

  </details>

  <details>
  <summary><h3>D. Tipe data generik (ANY_NUM, ANY_BIT, ANY_INT) untuk fungsi polimorfik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan hierarki tipe abstrak yang dipakai dalam definisi fungsi standar agar dapat menerima berbagai lebar tipe data secara tepat pada konteks tipe data generik (any_num, any_bit, any_int) untuk fungsi polimorfik.</p>

  <h4>Poin bahasan</h4>
  <p>Hierarki tipe abstrak yang dipakai dalam definisi fungsi standar agar dapat menerima berbagai lebar tipe data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ANY; ANY_ELEMENTARY; ANY_MAGNITUDE; ANY_NUM; ANY_REAL; ANY_INT; ANY_BIT; ANY_STRING; ANY_DATE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (ANY); (2) terapkan ketentuan teknisnya — cara kompiler memeriksa kecocokan tipe saat pemanggilan fungsi standar dan mencegah pencampuran tipe yang tidak aman; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tipe Data); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan tanda tangan fungsi standar LIMIT yang menerima ANY_ELEMENTARY untuk membatasi tekanan proses. Latihan: tentukan tiga tipe konkret yang sah dan dua tipe yang tidak sah untuk parameter bertipe ANY_SIGNED.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme template C++ atau pemrograman generik di luar spesifikasi IEC 61131-3:2013.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pemahaman tentang pemeriksaan tipe ketat sebelum membangun tipe turunan pengguna.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tipe generik dapat dipakai untuk mendeklarasikan variabel global biasa di dalam Program.</p>

  </details>

  <details>
  <summary><h3>E. Tipe turunan pengguna (UDT): STRUCT, ARRAY, ENUM, Subrange, dan Reference</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pemodelan struktur domain mesin yang rapi menggunakan enumerasi bernama, batas nilai, larik, dan struktur komposit secara tepat pada konteks tipe turunan pengguna (udt).</p>

  <h4>Poin bahasan</h4>
  <p>Pemodelan struktur domain mesin yang rapi menggunakan enumerasi bernama, batas nilai, larik, dan struktur komposit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>TYPE ... END_TYPE; STRUCT; ARRAY[1..10] OF REAL; ENUM (Idle, Run, Fault); INT(4..20); REF_TO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (TYPE ... END_TYPE); (2) terapkan ketentuan teknisnya — manfaat UDT dalam memadatkan antarmuka blok fungsi, menjaga konsistensi memori retentif, dan melarang aritmatika pada pointer; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Tipe Data); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan STRUCT Calibration_t (16 byte: offset REAL, gain REAL, status INT, valid BOOL, cadangan 5 byte) untuk 10 kanal sensor tekanan (total 160 B). Latihan: rancang tipe ENUM StatusPompa_t (Stopped, Starting, Running, Fault) dan subrange arus 4..20 mA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik indexing array dan UDT lanjutan untuk pemrosesan batch (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mempersiapkan cakupan serta masa hidup variabel di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh parameter resep tersebar sebagai 40 variabel terpisah sehingga rawan salah salin antar-POU.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Variabel, Cakupan Deklarasi, Pengalamatan Langsung, dan Memori Retentif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aturan penempatan, visibilitas, retensi daya, dan inisialisasi variabel agar aplikasi kontrol mudah dirawat serta tahan gangguan listrik. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Kelas cakupan variabel: VAR, VAR_INPUT, VAR_OUTPUT, VAR_IN_OUT, dan VAR_TEMP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan perbedaan cara melewatkan data berdasarkan nilai (pass-by-value) versus referensi (pass-by-reference) dan masa hidup nilai secara tepat pada konteks kelas cakupan variabel.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan cara melewatkan data berdasarkan nilai (pass-by-value) versus referensi (pass-by-reference) dan masa hidup nilai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VAR (lokal persisten); VAR_TEMP (hilang tiap siklus); VAR_IN_OUT (referensi dua arah); CONSTANT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (VAR (lokal persisten)); (2) terapkan ketentuan teknisnya — kapan memakai VAR_IN_OUT untuk struktur besar agar menghemat penyalinan memori serta mencegah perubahan tak sengaja dengan CONSTANT; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Variabel); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan STRUCT Recipe_t 32 byte sebagai parameter VAR_IN_OUT pada fungsi validasi resep. Latihan: pilih kelas cakupan tepat untuk (a) penghitung pulsa internal FB, (b) batas atas tetap, dan (c) variabel perantara perhitungan siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penataan pustaka global multi-proyek (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sistem tipe Bab 3 dengan aturan kepemilikan dan akses data di dalam POU.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan nilai akumulasi status pada VAR_TEMP sehingga nilainya tereset menjadi nol di setiap siklus pindai baru.</p>

  </details>

  <details>
  <summary><h3>B. Pengalamatan langsung (%I, %Q, %M) versus pengikatan variabel simbolik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan sintaks prefiks lokasi, ukuran (X, B, W, D, L), dan praktik pemisahan alamat fisik perangkat keras dari logika kontrol secara tepat pada konteks pengalamatan langsung (%i, %q, %m) versus pengikatan variabel simbolik.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks prefiks lokasi, ukuran (X, B, W, D, L), dan praktik pemisahan alamat fisik perangkat keras dari logika kontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>%IX0.0 (input bit); %QW4 (output word); %MD10 (memori double word); AT %IX1.2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (%IX0.0 (input bit)); (2) terapkan ketentuan teknisnya — alasan rekayasa modern lebih membatasi pengalamatan langsung hanya pada lapisan pemetaan I/O terpusat; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Variabel); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan deklarasi pengikatan 64 DI (8 byte) dan 16 AI 16-bit (32 byte) sehingga total citra input menjadi 40 byte. Latihan: tuliskan deklarasi variabel simbolik untuk tombol Start di input byte 2 bit 3 dan katup keluar di output byte 0 bit 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkabelan terminal PLC atau konvensi warna kabel panel kontrol.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan fisik modul dengan citra memori input 40 B dan output 22 B pada studi kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebar alamat keras seperti %QX0.4 di puluhan subbab kode sehingga pemindahan kartu I/O memaksa edit massal.</p>

  </details>

  <details>
  <summary><h3>C. Memori retentif (RETAIN, NON_RETAIN, PERSISTENT) dan ketahanan mati listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan perilaku variabel saat cold start, warm start, dan kehilangan daya listrik utama secara tepat pada konteks memori retentif (retain, non_retain, persistent) dan ketahanan mati listrik.</p>

  <h4>Poin bahasan</h4>
  <p>Perilaku variabel saat cold start, warm start, dan kehilangan daya listrik utama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VAR RETAIN; PERSISTENT; warm restart vs cold restart; baterai/NVRAM/kapasitor super.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (VAR RETAIN); (2) terapkan ketentuan teknisnya — pemisahan ketat antara memori retentif kalibrasi/log produksi (contoh 20 titik kalibrasi × 16 B + 8 counter × 4 B = 352 B) dan bit perintah sesaat NON_RETAIN; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Variabel); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pisahkan parameter kalibrasi pompa (RETAIN) dari bit perintah mulai sesaat (NON_RETAIN) agar mesin tidak langsung bergerak saat listrik pulih. Latihan: klasifikasikan lima variabel mesin konveyor ke kelompok RETAIN atau NON_RETAIN beserta alasan keselamatannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian catu daya UPS atau spesifikasi baterai NVRAM internal perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan data lintas siklus daya sebelum membahas inisialisasi dan aturan penamaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandai koil perintah gerak motor sebagai RETAIN sehingga aktuator hidup mendadak ketika tegangan panel kembali normal.</p>

  </details>

  <details>
  <summary><h3>D. Nilai awal (initial value), urutan inisialisasi, dan status aman awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan prioritas antara nilai awal bawaan tipe data, nilai awal deklarasi UDT, dan nilai awal instansiasi variabel secara tepat pada konteks nilai awal (initial value), urutan inisialisasi, dan status aman awal.</p>

  <h4>Poin bahasan</h4>
  <p>Prioritas antara nilai awal bawaan tipe data, nilai awal deklarasi UDT, dan nilai awal instansiasi variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>xReady : BOOL := FALSE; nMaxSpd : INT := 1200; default zero-initialization.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (xReady : BOOL := FALSE); (2) terapkan ketentuan teknisnya — pencegahan kondisi transien berbahaya selama siklus pertama setelah unduh program atau restart kontroler; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Variabel); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan deklarasi inisialisasi aman untuk setelan tekanan awal 0,0 bar dan status valve tertutup saat boot. Latihan: jelaskan nilai efektif variabel ketika tipe dasar bernilai awal 10 tetapi instansinya diinisialisasi ke 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur flashing firmware atau konfigurasi bootloader kontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman awal sebelum memasuki struktur blok program pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan asumsi nilai memori lama sudah nol tanpa menuliskan nilai awal eksplisit pada parameter kendali kritis.</p>

  </details>

  <details>
  <summary><h3>E. Higienitas penamaan, prefiks tipe (Hungarian/PLCopen), dan jejak audit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan konvensi penamaan variabel agar tipe data dan maksud fungsional langsung terbaca di kode ST, LD, maupun FBD secara tepat pada konteks higienitas penamaan, prefiks tipe (hungarian/plcopen), dan jejak audit.</p>

  <h4>Poin bahasan</h4>
  <p>Konvensi penamaan variabel agar tipe data dan maksud fungsional langsung terbaca di kode ST, LD, maupun FBD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bStartCmd (BOOL); nCycleCnt (INT); rTempSP (REAL); tDelay (TIME); stRecipe (STRUCT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (bStartCmd (BOOL)); (2) terapkan ketentuan teknisnya — keseimbangan antara keterbacaan manusia dan keterbatasan panjang identifier di lingkungan pemrograman lama; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Variabel); [S8] (Bab 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konversi lima nama kabur (v1, tmp, flag, val, x) menjadi nama simbolik sesuai panduan penamaan PLCopen. Latihan: buat aturan penamaan singkat untuk membedakan sinyal masukan fisik, perintah keluaran, dan status internal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar manajemen repositori kode atau sistem kontrol versi Git eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi fondasi penulisan POU yang rapi di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nama seperti Data1 dan Flag2 yang memaksa teknisi membuka tabel deklarasi berulang kali saat mencari gangguan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model Organisasi Program (POU) Ringkas: Program, Function, dan Function Block</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan ikhtisar ringkas tiga unit organisasi program utama IEC 61131-3:2013 tanpa mengambil alih pembahasan arsitektur mendalam di Buku 18. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Perbedaan fundamental Function (FC), Function Block (FB), dan Program (PRG)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan kriteria pemisahan berdasarkan penyimpanan status internal (stateful vs stateless) dan keterikatan langsung ke Task secara tepat pada konteks perbedaan fundamental function (fc), function block (fb), dan program (prg).</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria pemisahan berdasarkan penyimpanan status internal (stateful vs stateless) dan keterikatan langsung ke Task.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FUNCTION (tanpa memori antar-panggilan); FUNCTION_BLOCK (berstatus dengan instance data); PROGRAM (puncak pengikat Task).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FUNCTION (tanpa memori antar-panggilan)); (2) terapkan ketentuan teknisnya — dampak kesalahan memilih FC saat dibutuhkan memori status (seperti integrator atau deteksi tepi) terhadap perilaku kontrol; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan fungsi penskalaan linier FC_Scale (stateless) dengan blok kendali motor FB_Motor (64 B instance) dan PRG_MainLine. Latihan: tentukan jenis POU paling tepat untuk (a) konversi °C ke K, (b) deteksi tepi naik tombol, dan (c) koordinator lini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola desain POU berskala pabrik atau pustaka hierarki lanjutan (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan cakupan variabel Bab 4 ke unit modularitas inti standar IEC 61131-3:2013.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyimpan riwayat siklus sebelumnya di variabel lokal Function biasa sehingga hasilnya selalu tereset setiap pindai.</p>

  </details>

  <details>
  <summary><h3>B. Function (FC): kemurnian fungsional, nilai balik, dan pemakaian ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan anatomi deklarasi FUNCTION, penetapan nilai balik melalui nama fungsi, serta sifat deterministik tanpa efek samping secara tepat pada konteks function (fc).</p>

  <h4>Poin bahasan</h4>
  <p>Anatomi deklarasi FUNCTION, penetapan nilai balik melalui nama fungsi, serta sifat deterministik tanpa efek samping.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FUNCTION CalcFlow : REAL; VAR_INPUT ... END_VAR; bebas variabel global bila memungkinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FUNCTION CalcFlow : REAL); (2) terapkan ketentuan teknisnya — mengapa Function yang murni (pure function) sangat mudah diuji secara terisolasi di seluruh bahasa LD, FBD, dan ST; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis kerangka tanda tangan fungsi FC_ClampReal yang membatasi nilai input di antara rMin dan rMax. Latihan: jelaskan mengapa menulis ke variabel global di dalam FC merusak keterujian ulang di banyak Task.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi aritmatika vektor atau matriks tingkat lanjut (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemanggilan fungsi lintas bahasa pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah variabel global tersembunyi di dalam Function sehingga dua pemanggilan dengan input sama menghasilkan keluaran berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Function Block (FB): instansiasi ganda dan alokasi memori data instance</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mekanisme instansiasi FB sehingga satu definisi kode melayani puluhan aktuator dengan memori independen secara tepat pada konteks function block (fb).</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme instansiasi FB sehingga satu definisi kode melayani puluhan aktuator dengan memori independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>fbMotor1 : FB_Motor; fbMotor2 : FB_Motor; struktur memori instance terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (fbMotor1 : FB_Motor); (2) terapkan ketentuan teknisnya — menghitung jejak memori FB: 12 motor (12 × 64 B = 768 B), 6 PID (6 × 128 B = 768 B), 1 SFC master (512 B), ditambah array (4.096 B) = 6.144 B; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan dua motor pompa yang berbagi satu definisi FB_Motor namun memiliki timer start dan alarm trip masing-masing. Latihan: hitung total memori instance apabila jumlah motor bertambah menjadi 18 unit dan PID menjadi 8 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen memori dinamis heap karena pemrograman PLC menghindari alokasi runtime tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kalkulasi memori aktual yang akan diintegrasikan pada studi kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil satu instance FB_Motor yang sama secara bergantian untuk dua motor berbeda sehingga statusnya saling menimpa.</p>

  </details>

  <details>
  <summary><h3>D. Program (PRG): peran sebagai orkestrator lapisan atas dalam Task</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan bagaimana Program mengumpulkan pemetaan I/O, memanggil FB/FC bawahan, dan bertindak sebagai titik masuk eksekusi Task secara tepat pada konteks program (prg).</p>

  <h4>Poin bahasan</h4>
  <p>Bagaimana Program mengumpulkan pemetaan I/O, memanggil FB/FC bawahan, dan bertindak sebagai titik masuk eksekusi Task.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PROGRAM PRG_Conveyor; hanya Program yang dapat diikat langsung ke Task melalui kata kunci WITH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (PROGRAM PRG_Conveyor); (2) terapkan ketentuan teknisnya — struktur berlapis yang sehat agar Program tidak membengkak menjadi ribuan baris logika campuran; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan diagram panggilan PRG_Main yang mengoordinasikan FB_SensorFilter, FB_PID_Zone, dan FB_ValveOut. Latihan: pisahkan 10 tugas kecil lini pengemasan ke dalam tiga Program sesuai laju pindainya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengorganisasian folder/proyek multi-pengguna berskala perusahaan (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan deklarasi Task Bab 2 langsung ke eksekusi fisik Program.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh perhitungan PID, sekuens batch, dan interlock motor langsung di satu Program tanpa FB bawahan.</p>

  </details>

  <details>
  <summary><h3>E. EN/ENO pada pemanggilan grafis dan penanganan eksekusi bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan peran pin enable input (EN) dan enable output (ENO) pada LD/FBD untuk menjaga kejelasan alur kesalahan secara tepat pada konteks en/eno pada pemanggilan grafis dan penanganan eksekusi bersyarat.</p>

  <h4>Poin bahasan</h4>
  <p>Peran pin enable input (EN) dan enable output (ENO) pada LD/FBD untuk menjaga kejelasan alur kesalahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EN := TRUE (eksekusi blok); ENO := FALSE (menandakan kegagalan seperti pembagian nol atau overflow).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (EN := TRUE (eksekusi blok)); (2) terapkan ketentuan teknisnya — perbedaan perilaku pemanggilan FB saat EN bernilai FALSE: blok dilewati dan nilai keluaran sebelumnya tetap bertahan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pemanggilan fungsi konversi dengan pin EN dihubungkan ke sinyal validitas sensor. Latihan: jelaskan risiko memutus pin EN pada blok PID yang sedang mengendalikan pemanas di tengah siklus operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme try/catch runtime kompleks yang dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan antar-POU saat berpindah antara bahasa grafis dan tekstual.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan EN pada timer atau detektor tepi lalu berharap status internalnya otomatis tereset ke awal.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan batas cakupan organisasi POU menuju Buku 18</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan menegaskan garis demarkasi antara pengenalan POU di Buku 16 dan desain modular skala besar di Buku 18 secara tepat pada konteks ringkasan batas cakupan organisasi pou menuju buku 18.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan garis demarkasi antara pengenalan POU di Buku 16 dan desain modular skala besar di Buku 18.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan: konsep FC/FB/PRG ringkas di Buku 16 vs arsitektur pustaka & standar proyek penuh di Buku 18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Batas cakupan: konsep FC/FB/PRG ringkas ); (2) terapkan ketentuan teknisnya — checklist transisi yang memudahkan pembaca memahami kapan perlu merujuk ke Buku 18 untuk proyek pabrik besar; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, POU); [S8] (Bab 4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan diagram POU sistem satu mesin (4 blok) dengan arsitektur pabrik multi-lini yang membutuhkan pustaka versi terpisah. Latihan: tulis tiga pertanyaan desain POU yang berada di luar cakupan ringkas Buku 16 dan harus dirujuk ke Buku 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan secara mendalam version control pustaka, namespace berlapis, atau pola desain pabrik (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka model eksekusi serta determinisme waktu pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan seluruh prinsip rekayasa pustaka multi-tim ke dalam satu bab pengantar sehingga membingungkan pemula.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model Eksekusi, Siklus Pindai (Scan Cycle), dan Penjadwalan Task Deterministik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas cara kontroler mengeksekusi kode lintas bahasa secara berulang dan terukur dalam batas waktu nyata. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Tahapan siklus pindai klasik: baca input, eksekusi logika, tulis output</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan konsep process image input/output yang menjamin konsistensi sinyal selama satu siklus evaluasi logika secara tepat pada konteks tahapan siklus pindai klasik.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep process image input/output yang menjamin konsistensi sinyal selama satu siklus evaluasi logika.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Input Scan (0,35 ms contoh) → Program Execution → Output Scan (0,28 ms contoh) → Housekeeping.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Input Scan (0); (2) terapkan ketentuan teknisnya — mengapa citra proses mencegah perubahan sinyal masukan di tengah evaluasi logika menghasilkan keputusan yang kontradiktif; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun urutan pembacaan sensor pengaman saat nilai berubah di pertengahan siklus eksekusi 9,10 ms serial ekuivalen. Latihan: jelaskan perbedaan hasil logika bila sebuah bit input dibaca langsung dari perangkat keras dibanding dari citra proses.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian filter RC analog pada modul masukan fisik PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan %I/%Q Bab 4 dengan jaminan konsistensi waktu nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis keluaran yang sama di dua jaringan berbeda dalam satu siklus tanpa menyadari hanya nilai terakhir yang dikirim ke terminal.</p>

  </details>

  <details>
  <summary><h3>B. Eksekusi preemptive antar-Task berbasis prioritas dan jitter waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mekanisme Task berprioritas tinggi menyela Task berprioritas lebih rendah untuk menjaga ketepatan waktu kendali cepat secara tepat pada konteks eksekusi preemptive antar-task berbasis prioritas dan jitter waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme Task berprioritas tinggi menyela Task berprioritas lebih rendah untuk menjaga ketepatan waktu kendali cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Preemption; prioritas 1 (tertinggi) s.d. N; Worst-Case Response Time (WCRT); jitter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Preemption); (2) terapkan ketentuan teknisnya — pengaruh jumlah konteks switching terhadap beban CPU dan ketidakpastian waktu pada Task paling bawah; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pompa hidraulik dua tugas: Task_Tekanan (T=4,0 ms, C=0,80 ms) menyela Task_Suhu (T=20,0 ms, C=3,00 ms) sehingga waktu respons Task_Suhu naik menjadi 3,00 + 0,80 = 3,80 ms (masih ≤ 20,0 ms). Latihan: hitung margin waktu tersisa pada Task_Suhu bila WCET Task_Tekanan bertambah menjadi 1,10 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi assembly context switch pada mikroprosesor spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi penjadwalan sebelum penurunan rumus RMA formal di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan interferensi penyelaan saat menghitung waktu selesai Task lambat dan hanya memakai WCET murni.</p>

  </details>

  <details>
  <summary><h3>C. Urutan evaluasi eksekusi di dalam LD, FBD, ST, dan SFC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan perbedaan aturan penelusuran kiri-ke-kanan, atas-ke-bawah, dan evaluasi berbasis ketergantungan sinyal secara tepat pada konteks urutan evaluasi eksekusi di dalam ld, fbd, st, dan sfc.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan aturan penelusuran kiri-ke-kanan, atas-ke-bawah, dan evaluasi berbasis ketergantungan sinyal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LD: rung atas ke bawah; FBD: urutan eksekusi blok (network execution order); ST: sekuensial per baris; SFC: langkah aktif saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (LD: rung atas ke bawah); (2) terapkan ketentuan teknisnya — mengapa loop umpan balik eksplisit pada FBD dapat mengubah perilaku jika urutan evaluasi blok tidak dikunci; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan dua blok penjumlahan yang saling terhubung dengan satu delay siklus pada FBD dan tandai nomor urut evaluasi (1, 2). Latihan: sebutkan dampak urutan eksekusi terbalik pada logika seal-in sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail sintaks instruksi lompatan JMP/SBR pada register (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesamaan dan perbedaan semantik runtime sebelum masuk ke tiap bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser posisi blok secara visual di editor FBD tanpa memeriksa nomor urutan eksekusi yang otomatis berubah.</p>

  </details>

  <details>
  <summary><h3>D. Watchdog timer, overrun task, dan kebijakan pemulihan deterministik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan peran watchdog sebagai penjaga waktu agar kontroler tidak macet akibat loop tak terbatas atau beban puncak secara tepat pada konteks watchdog timer, overrun task, dan kebijakan pemulihan deterministik.</p>

  <h4>Poin bahasan</h4>
  <p>Peran watchdog sebagai penjaga waktu agar kontroler tidak macet akibat loop tak terbatas atau beban puncak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Watchdog timeout; task overrun counter; safe state output (de-energize to safe).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Watchdog timeout); (2) terapkan ketentuan teknisnya — prinsip penentuan batas watchdog di atas waktu respons terburuk terukur ditambah margin jitter (misalnya 0,25 ms) tanpa terlalu longgar; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan perhitungan margin keamanan bila waktu respons maksimum Task_Seq 12,64 ms dengan batas watchdog 25 ms atau 50 ms. Latihan: tuliskan tiga penyebab umum overrun pada kode ST yang mengandung perulangan FOR/WHILE.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem watchdog keselamatan eksternal terpisah PL d/e (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain eksekusi ke diagnostik runtime pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan nilai watchdog ke 1.000 ms hanya untuk menyembunyikan bug perulangan lambat di dalam kode kontrol.</p>

  </details>

  <details>
  <summary><h3>E. Bandingkan siklus serial tunggal versus arsitektur multi-task</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan evaluasi kuantitatif mengapa memisahkan tugas gerak cepat dari sekuens lambat meningkatkan responsivitas sistem secara tepat pada konteks bandingkan siklus serial tunggal versus arsitektur multi-task.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi kuantitatif mengapa memisahkan tugas gerak cepat dari sekuens lambat meningkatkan responsivitas sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Serial scan ekuivalen = 0,42 + 1,65 + 6,40 + 0,35 + 0,28 = 9,10 ms vs multi-task terpisah 2,0 / 10,0 / 50,0 ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Serial scan ekuivalen = 0); (2) terapkan ketentuan teknisnya — trade-off antara kesederhanaan pelacakan data pada satu tugas serial dan ketepatan waktu pada multi-task; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh perbandingan reaktor pencampur: satu tugas serial berdurasi total 14,5 ms memiliki latensi sensor cepat hingga 14,5 ms, sedangkan pemisahan Task cepat T#4ms memangkas latensi maksimum 72,4% menjadi 4,0 ms. Latihan: hitung persen penghematan latensi apabila tugas serial 20 ms dipisah ke Task cepat 5 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinkronisasi distributed clock jaringan EtherCAT/PROFINET IRT (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan memulai pendalaman masing-masing bahasa mulai dari Ladder Diagram di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan multi-task secara berlebihan untuk logika sederhana yang sebenarnya cukup dengan satu task periodik 10 ms.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ladder Diagram (LD) dalam Kerangka IEC 61131-3:2013: Kekuatan dan Batasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan Ladder Diagram sebagai bagian dari ekosistem multi-bahasa IEC 61131-3:2013 dengan fokus pada kekuatan diagnostik dan batas strukturalnya. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Elemen struktural LD standar IEC: rel daya, kontak, koil, dan blok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan notasi grafis baku LD yang menyerupai diagram sirkuit listrik namun mematuhi semantik evaluasi perangkat lunak secara tepat pada konteks elemen struktural ld standar iec.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi grafis baku LD yang menyerupai diagram sirkuit listrik namun mematuhi semantik evaluasi perangkat lunak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Power rail kiri/kanan; kontak NO/NC/P/N; koil standar, negated, set/reset; pemanggilan blok FB/FC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Power rail kiri/kanan); (2) terapkan ketentuan teknisnya — bagaimana IEC 61131-3:2013 menyatukan notasi LD lintas vendor sehingga tidak bergantung pada satu tradisi skema listrik saja; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, LD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan satu jaringan start/stop dengan pemanggilan blok FB_Motor secara berdampingan. Latihan: identifikasi tiga simbol LD yang sering berbeda gaya penggambaran antar-vendor tetapi memiliki semantik IEC yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang katalog lengkap instruksi interlock, seal-in, atau bintang–segitiga (milik Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Membangun di atas fondasi praktis Buku 15 menuju perspektif standar multi-bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira power rail kiri pada LD menyalurkan arus listrik nyata sehingga mengabaikan aturan evaluasi logika bit murni.</p>

  </details>

  <details>
  <summary><h3>B. Kelebihan utama LD untuk pemecahan masalah daring (online monitoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan visualisasi jalur energi berwarna real-time yang mempercepat pelacakan gangguan oleh teknisi listrik di lantai pabrik secara tepat pada konteks kelebihan utama ld untuk pemecahan masalah daring (online monitoring).</p>

  <h4>Poin bahasan</h4>
  <p>Visualisasi jalur energi berwarna real-time yang mempercepat pelacakan gangguan oleh teknisi listrik di lantai pabrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Online power-flow highlighting; kontak aktif; pencarian cepat kondisi interlock terputus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Online power-flow highlighting); (2) terapkan ketentuan teknisnya — mengapa LD tetap tak tergantikan pada jaringan pengaman non-safety, tombol tekan panel, dan konfirmasi aktuator diskrit; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, LD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pelacakan satu sensor batas terbuka yang memutus jalur koil konveyor dalam hitungan detik pada layar LD. Latihan: jelaskan mengapa jaringan interlock 6 kontak lebih cepat dipahami oleh teknisi shift malam dalam LD dibandingkan ST.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik troubleshooting kabel lapangan atau pengukuran multimeter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kualitatif yang dibandingkan dengan FBD, ST, dan SFC pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh LD dan memaksa teknisi pemeliharaan membaca percabangan IF bersarang dalam untuk sinyal tombol sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan LD pada perhitungan matematis, manipulasi string, dan larik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan gejala pembengkakan jumlah rung ketika LD dipaksa melakukan algoritma numerik, perulangan, atau manajemen resep secara tepat pada konteks keterbatasan ld pada perhitungan matematis, manipulasi string, dan larik.</p>

  <h4>Poin bahasan</h4>
  <p>Gejala pembengkakan jumlah rung ketika LD dipaksa melakukan algoritma numerik, perulangan, atau manajemen resep.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Spaghetti ladder; kesulitan iterasi array; keterbacaan buruk untuk formula teknik berurutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Spaghetti ladder); (2) terapkan ketentuan teknisnya — ambang praktis kapan sebuah logika sebaiknya dipindahkan dari LD ke FBD atau ST agar tidak mengorbankan keterpeliharaan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, LD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kode pembersihan 10 nilai rata-rata bergerak yang membutuhkan puluhan cabang LD vs beberapa baris ST. Latihan: tentukan batas kompleksitas sendiri untuk memisahkan jaringan interlock LD dari perhitungan numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian instruksi aritmatika dan array (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke motivasi penggunaan FBD (Bab 8) dan ST (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat ratusan jaringan MOVE dan MUL bertingkat di LD untuk mengelola satu tabel konversi sensor non-linier.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi LD sebagai cangkang pemanggil FB/FC berbahasa lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pola rekayasa hibrida: LD mengatur izin jalan dan interlock sedangkan FB di dalamnya ditulis menggunakan ST atau FBD secara tepat pada konteks integrasi ld sebagai cangkang pemanggil fb/fc berbahasa lain.</p>

  <h4>Poin bahasan</h4>
  <p>Pola rekayasa hibrida: LD mengatur izin jalan dan interlock sedangkan FB di dalamnya ditulis menggunakan ST atau FBD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wrapper LD; pin enable & interlock eksternal; keluaran alarm langsung terlihat di rung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Wrapper LD); (2) terapkan ketentuan teknisnya — bagaimana pola ini menggabungkan keterbacaan teknisi listrik dengan efisiensi perhitungan insinyur perangkat lunak; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, LD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan satu rung LD yang menghubungkan sensor aman dan tombol start ke pin masukan sebuah FB_PID berbahasa ST. Latihan: rancang antarmuka pin (minimal 3 input, 2 output) untuk FB penghitung efisiensi lini yang mudah dipantau di LD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penataan repositori dan versi modul lintas proyek (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola nyata yang diterapkan pada arsitektur multi-bahasa Bab 13 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan sinyal tombol fisik dan stop panel jauh di dalam kode ST tanpa menampilkannya pada jaringan LD tingkat atas.</p>

  </details>

  <details>
  <summary><h3>E. Aturan penataan jaringan (rung) agar bersih dan lintas-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan praktik penulisan komentar rung, lebar maksimum jaringan, dan penghindaran cabang paralel berlebih secara tepat pada konteks aturan penataan jaringan (rung) agar bersih dan lintas-vendor.</p>

  <h4>Poin bahasan</h4>
  <p>Praktik penulisan komentar rung, lebar maksimum jaringan, dan penghindaran cabang paralel berlebih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tanggung jawab per rung; komentar aksi dan alasan; penghindaran koil ganda (double coil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Satu tanggung jawab per rung); (2) terapkan ketentuan teknisnya — dampak keteraturan visual terhadap kemudahan ekspor/impor grafis melalui skema koordinat IEC 61131-10:2019; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, LD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rapikan sebuah rung dengan 14 elemen memanjang menjadi dua rung terpisah dengan variabel bantu bReadyToStart. Latihan: susun daftar periksa empat poin audit visual untuk jaringan LD sebelum dirilis ke tim pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian tata letak skema XML koordinat x/y secara mendalam (dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan berpindah ke bahasa grafis aliran sinyal FBD pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk cabang OR/AND tanpa nama sinyal perantara sehingga teks tag terpotong di layar laptop pemeliharaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Function Block Diagram (FBD): Aliran Sinyal, Blok Kontrol, dan Siklus Umpan Balik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan paradigma aliran data grafis pada FBD yang sangat efektif untuk kontrol kontinu, pemrosesan sinyal, dan pemodelan blok kontrol. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Filosofi aliran sinyal grafis dari kiri ke kanan pada FBD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan representasi blok fungsi yang saling terhubung melalui garis aliran data bertipe ketat tanpa konsep rel daya listrik secara tepat pada konteks filosofi aliran sinyal grafis dari kiri ke kanan pada fbd.</p>

  <h4>Poin bahasan</h4>
  <p>Representasi blok fungsi yang saling terhubung melalui garis aliran data bertipe ketat tanpa konsep rel daya listrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Input pin (kiri); output pin (kanan); garis sinyal bertipe BOOL/REAL/INT; konektor lompatan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Input pin (kiri)); (2) terapkan ketentuan teknisnya — kesamaan visual FBD dengan diagram blok sistem kendali klasik dan skema sirkuit gerbang logika digital; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan rantai sinyal pemrosesan suhu: Filter_LP → Limit_Range → PID_Zone → PWM_Out dalam satu jaringan FBD. Latihan: identifikasi perbedaan konsep penghubung antara kawat boolean pada LD dan garis data bertipe REAL pada FBD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori penalaan PID atau kestabilan domain frekuensi (milik rumpun Teori Sistem Kendali).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasa grafis diskrit LD (Bab 7) dengan paradigma aliran sinyal kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghubungkan pin keluaran bertipe INT langsung ke pin masukan bertipe REAL tanpa blok konversi eksplisit.</p>

  </details>

  <details>
  <summary><h3>B. Eksekusi blok, urutan evaluasi, dan penomoran otomatis jaringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan cara kompiler menentukan urutan pemanggilan blok FBD dan mencegah hasil acak saat jaringan berkembang secara tepat pada konteks eksekusi blok, urutan evaluasi, dan penomoran otomatis jaringan.</p>

  <h4>Poin bahasan</h4>
  <p>Cara kompiler menentukan urutan pemanggilan blok FBD dan mencegah hasil acak saat jaringan berkembang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Topological sort; nomor eksekusi blok; sinyal balik eksplisit (feedback path).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Topological sort); (2) terapkan ketentuan teknisnya — bagaimana penomoran eksplisit melindungi logika ketika teknisi menggeser posisi blok secara estetis di kanvas; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beri nomor urut 1–4 pada diagram FBD pencampur aliran dua fluida dan tunjukkan jalur mana yang dievaluasi lebih dulu. Latihan: jelaskan efek satu siklus tunda yang muncul ketika jalur keluaran dihubungkan kembali ke blok hulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail optimasi kode mesin yang dihasilkan kompiler.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan konsep urutan evaluasi Bab 6 secara langsung pada diagram FBD.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda panah umpan balik implisit sehingga perhitungan rata-rata menggunakan nilai lama di salah satu cabang.</p>

  </details>

  <details>
  <summary><h3>C. Penggunaan negasi pin, input/output tak terhubung, dan konektor nama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan notasi lingkaran negasi (bubble) pada pin boolean dan label konektor untuk menghindari garis menyilang panjang secara tepat pada konteks penggunaan negasi pin, input/output tak terhubung, dan konektor nama.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi lingkaran negasi (bubble) pada pin boolean dan label konektor untuk menghindari garis menyilang panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Negated pin (bulatan kecil); default unconnected input; connector/continuation label.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Negated pin (bulatan kecil)); (2) terapkan ketentuan teknisnya — standar kerapian kanvas FBD agar garis sinyal tetap dapat diikuti tanpa efek jaring laba-laba; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ganti tiga garis umpan balik panjang yang melintasi kanvas dengan pasangan konektor bernama rTempPV. Latihan: gambarkan cara menerapkan logika AND dengan satu input ternegasi menggunakan bubble pin alih-alih menambah blok NOT terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format ekspor koordinat grafis ke PDF atau alat CAD eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterbacaan diagram sebelum membahas perbandingan CFC bebas posisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai terlalu banyak konektor tersembunyi pada jaringan kecil sehingga pembaca kehilangan alur utama sinyal.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan FBD standar IEC versus Continuous Function Chart (CFC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengapa sejumlah vendor menyediakan varian CFC bebas jaringan dan di mana posisi resminya terhadap IEC 61131-3:2013 secara tepat pada konteks perbedaan fbd standar iec versus continuous function chart (cfc).</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa sejumlah vendor menyediakan varian CFC bebas jaringan dan di mana posisi resminya terhadap IEC 61131-3:2013.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FBD (berbasis network/rung baku IEC); CFC (ekstensi vendor kanvas bebas, tidak selalu portabel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FBD (berbasis network/rung baku IEC)); (2) terapkan ketentuan teknisnya — risiko keterikatan vendor (vendor lock-in) jika seluruh aplikasi dibangun dengan CFC non-standar dibanding FBD baku; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan diagram kontrol kaskade yang sama dalam FBD berjaringan vs CFC bebas posisi beserta dampaknya saat ekspor IEC 61131-10:2019. Latihan: tuliskan dua kriteria keputusan sebelum tim mengizinkan penggunaan CFC pada proyek baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan fitur eksklusif satu merek IDE tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan portabilitas penting yang akan diperdalam pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CFC adalah bagian wajib dari IEC 61131-3:2013 sehingga kaget saat proyek tidak dapat diimpor ke alat vendor lain.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan FBD untuk kontrol analog, penskalaan, dan loop proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pola umum FBD pada regulasi suhu, tekanan, laju alir, serta pembatasan ramp dan deadband secara tepat pada konteks penerapan fbd untuk kontrol analog, penskalaan, dan loop proses.</p>

  <h4>Poin bahasan</h4>
  <p>Pola umum FBD pada regulasi suhu, tekanan, laju alir, serta pembatasan ramp dan deadband.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deadband; hysteresis; ramp generator; anti-windup feedback pada blok kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Deadband); (2) terapkan ketentuan teknisnya — keunggulan FBD saat insinyur proses dan operator berdiskusi langsung di atas layar blok aliran sinyal; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun blok FBD pengendali tekanan hidrolik yang memantau sinyal 4–20 mA, menerapkan deadband 0,5 bar, lalu menggerakkan katup proporsional. Latihan: tambahkan blok pembatas laju perubahan (slew rate limiter) di antara setpoint dan kontroler.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika katup proporsional atau teori kestabilan hidrolik secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan peran ideal FBD pada Task_PID_FBD (10 ms) di studi kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk logika status batch panjang di FBD sehingga puluhan blok kondisi mengaburkan aliran sinyal proses utama.</p>

  </details>

  <details>
  <summary><h3>F. Kelebihan dan keterbatasan FBD dalam pemeliharaan serta pengujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan evaluasi seimbang mengenai kemudahan visual nilai real-time pada setiap pin vs keterbatasan percabangan tekstual secara tepat pada konteks kelebihan dan keterbatasan fbd dalam pemeliharaan serta pengujian.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi seimbang mengenai kemudahan visual nilai real-time pada setiap pin vs keterbatasan percabangan tekstual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Live pin values; kekuatan pada dataflow; kelemahan pada struktur perulangan dan string.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Live pin values); (2) terapkan ketentuan teknisnya — rekomendasi batas ukuran jaringan FBD agar tetap nyaman dilihat pada satu layar rekayasa tanpa pengguliran ekstrem; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, FBD); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit satu jaringan FBD yang memiliki 24 blok dengan membaginya menjadi dua jaringan bernama: Kondisioning Sinyal dan Kendali Aktuator. Latihan: sebutkan dua jenis algoritma yang lebih efisien dipindahkan dari FBD ke ST.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengujian otomatis berbasis skrip eksternal (dibahas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantarkan pembahasan bahasa tekstual utama Structured Text pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan 50 blok fungsi menumpuk pada satu halaman sehingga nilai live pin saling bertumpuk dan sulit dibaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Structured Text (ST): Sintaks, Aliran Kendali, dan Pengolahan Data Terstruktur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Structured Text sebagai bahasa tekstual utama berdaya ekspresi tinggi pada IEC 61131-3:2013 yang menggantikan peran IL. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Sintaks dasar ST: pernyataan, penugasan (:=), ekspresi, dan komentar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan aturan leksikal, prioritas operator, pemisah titik koma, dan pembedaan penugasan := dari perbandingan = secara tepat pada konteks sintaks dasar st.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan leksikal, prioritas operator, pemisah titik koma, dan pembedaan penugasan := dari perbandingan =.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x := (a + b) * c; = (persamaan); &lt;&gt; (tidak sama); (* komentar blok *); // komentar baris (Edisi 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (x := (a + b) * c); (2) terapkan ketentuan teknisnya — keseragaman semantik ST dengan bahasa Pascal/Ada sehingga mudah dikuasai insinyur perangkat lunak kontrol; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan satu ekspresi ST perhitungan daya efisiensi sederhana dengan tanda kurung eksplisit agar prioritas operator tak ambigu. Latihan: koreksi tiga kesalahan sintaks umum pada cuplikan penugasan ST yang memakai = sebagai assignment.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koleksi lengkap operator manipulasi bit/kata tingkat lanjut (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar tekstual modern sebelum membahas kendali alur dan iterasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis IF a := b THEN (terbalik operator) atau melupakan titik koma penutup pada pernyataan IF/END_IF.</p>

  </details>

  <details>
  <summary><h3>B. Percabangan terstruktur: IF–THEN–ELSIF–ELSE dan CASE–OF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pemilihan struktur percabangan yang tepat untuk kondisi bertingkat vs mesin keadaan berbasis enumerasi secara tepat pada konteks percabangan terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan struktur percabangan yang tepat untuk kondisi bertingkat vs mesin keadaan berbasis enumerasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IF ... ELSIF ... ELSE ... END_IF; CASE eState OF Idle: ... Run: ... ELSE ... END_CASE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (IF ... ELSIF ... ELSE ... END_IF); (2) terapkan ketentuan teknisnya — mengapa CASE sangat cocok untuk menerjemahkan nilai ENUM ModeMesin_t dengan kejelasan visual dan kelengkapan cabang ELSE; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan CASE untuk memilih kecepatan konveyor berdasarkan tiga mode (Idle, Auto, Cleaning) dan penanganan fault default. Latihan: ubah rantai lima IF–ELSIF yang memeriksa satu variabel mode integer menjadi satu blok CASE yang bersih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur SFC grafis yang menjadi fokus Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung penggunaan tipe ENUM dari Bab 3 langsung ke kendali alur program.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan cabang ELSE pada CASE sehingga nilai enumerasi tak terduga tidak tertangani dengan aman.</p>

  </details>

  <details>
  <summary><h3>C. Perulangan deterministik: FOR, WHILE, REPEAT, dan pencegahan scan overrun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan aturan iterasi berbatas pada lingkungan waktu nyata agar tidak memicu pelanggaran watchdog timer secara tepat pada konteks perulangan deterministik.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan iterasi berbatas pada lingkungan waktu nyata agar tidak memicu pelanggaran watchdog timer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FOR i := 1 TO 10 DO ... END_FOR; EXIT; batas iterasi maksimum pada WHILE/REPEAT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FOR i := 1 TO 10 DO ... END_FOR); (2) terapkan ketentuan teknisnya — prinsip bahwa setiap loop WHILE wajib memiliki pencacah pengaman (safety counter) agar eksekusi pasti berhenti dalam satu siklus; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis cuplikan pencarian nilai maksimum pada array 10 elemen memakai FOR serta hitung waktu eksekusi kasarnya. Latihan: tambahkan mekanisme pembatas iterasi maksimum pada sebuah loop WHILE yang menunggu kondisi konvergensi numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi algoritma numerik skala besar untuk komputer desktop.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan disiplin waktu nyata Bab 6 langsung dengan konstruksi kode ST.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai WHILE NOT bSensorDO END_WHILE di dalam siklus PLC sehingga CPU langsung macet dan memicu watchdog trip.</p>

  </details>

  <details>
  <summary><h3>D. Pemanggilan Function dan Function Block serta parameter bernama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan gaya pemanggilan positional vs named parameter (formal assignment) untuk meningkatkan kejelasan dan ketahanan perubahan secara tepat pada konteks pemanggilan function dan function block serta parameter bernama.</p>

  <h4>Poin bahasan</h4>
  <p>Gaya pemanggilan positional vs named parameter (formal assignment) untuk meningkatkan kejelasan dan ketahanan perubahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>fbMotor(bStart := bCmd, bStop := NOT bSafe, bRunning =&gt; bRunOut);</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (fbMotor(bStart := bCmd); (2) terapkan ketentuan teknisnya — keunggulan parameter bernama ketika sebuah FB memiliki banyak masukan opsional atau mengalami penambahan pin baru; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pemanggilan fbPID dengan tiga input bernama dan satu output tersambung memakai operator =>. Latihan: identifikasi alasan mengapa pemanggilan positional berbahaya bila urutan parameter FB diubah di revisi pustaka.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pewarisan kelas penuh OOP (dibahas terpisah di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kemampuan pemanggilan lintas bahasa pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil FB yang sama di dalam dua cabang IF yang saling eksklusif sehingga timer internalnya berhenti saat cabang tak aktif.</p>

  </details>

  <details>
  <summary><h3>E. Pengolahan array, STRUCT, dan resep produksi secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan kekuatan utama ST dalam mengiterasi larik tabel kalibrasi, memvalidasi rentang parameter, dan merangkum statistik produksi secara tepat pada konteks pengolahan array, struct, dan resep produksi secara ringkas.</p>

  <h4>Poin bahasan</h4>
  <p>Kekuatan utama ST dalam mengiterasi larik tabel kalibrasi, memvalidasi rentang parameter, dan merangkum statistik produksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>stRecipes[i].rTempSP; operasi penyalinan struktur utuh; validasi batas subrange.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (stRecipes[i].rTempSP); (2) terapkan ketentuan teknisnya — perbandingan keringkasan pemrosesan tabel data di ST dibandingkan ratusan rung LD untuk kebutuhan yang identik; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan validasi 24 nilai suhu sensor pada array rTempLog[1..24] menggunakan satu blok FOR 6 baris untuk menghitung rata-rata serta menandai anomali di atas 95,0 °C. Latihan: tuliskan logika ST yang menyalin data batch baru ke buffer kerja hanya jika seluruh parameter dalam rentang sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi string/register komunikasi tingkat byte (milik Buku 17 dan 20).</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan ST sebagai bahasa utama pengolahan data pada Task_Seq_SFC_ST (50 ms).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakses indeks array tanpa memeriksa batas bawah dan atas sehingga memicu pengecualian out-of-bounds di runtime.</p>

  </details>

  <details>
  <summary><h3>F. Kelebihan ST, tantangan pemeliharaan oleh teknisi, dan standar gaya kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan evaluasi seimbang penggunaan ST di pabrik: cepat ditulis, mudah didiff dengan Git, namun butuh pelatihan baca dasar secara tepat pada konteks kelebihan st, tantangan pemeliharaan oleh teknisi, dan standar gaya kode.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi seimbang penggunaan ST di pabrik: cepat ditulis, mudah didiff dengan Git, namun butuh pelatihan baca dasar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Clean code ST; indentasi baku; penghindaran nesting &gt; 3 tingkat; komentar niat bukan pengulangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Clean code ST); (2) terapkan ketentuan teknisnya — strategi memadukan kejelasan ST bagi insinyur dengan tampilan status tingkat tinggi di HMI atau LD bagi teknisi; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, ST); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rapikan satu fungsi ST bersarang 5 tingkat menggunakan early RETURN dan variabel boolean deskriptif. Latihan: susun tiga aturan gaya kode ST wajib bagi tim proyek kontrol pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat CI/CD perangkat lunak enterprise di luar ruang lingkup kontrol.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan beralih ke koordinasi urutan waktu pada Sequential Function Chart (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satu baris rumus logika panjang 200 karakter tanpa jeda baris atau variabel perantara yang bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Sequential Function Chart (SFC): Langkah, Transisi, Aksi, dan Percabangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan SFC sebagai bahasa struktural grafis untuk memodelkan proses sekuensial, batch, dan koordinasi keadaan paralel. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Anatomi dasar SFC: Step, Initial Step, Transition, dan Action Block</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan elemen pembentuk diagram keadaan SFC yang memisahkan 'di mana proses berada' dari 'kapan proses berpindah' secara tepat pada konteks anatomi dasar sfc.</p>

  <h4>Poin bahasan</h4>
  <p>Elemen pembentuk diagram keadaan SFC yang memisahkan 'di mana proses berada' dari 'kapan proses berpindah'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Initial Step (kotak ganda); Step (kotak tunggal); Transition (garis palang); Action qualifier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Initial Step (kotak ganda)); (2) terapkan ketentuan teknisnya — mengapa SFC bukan bahasa instruksi mandiri melainkan kerangka koordinasi yang membungkus aksi LD/FBD/ST; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan urutan empat langkah pencucian wadah: Idle → Fill → Wash → Drain dengan satu syarat transisi per palang. Latihan: jelaskan peran Initial Step ketika kontroler menjalani cold restart atau reset urutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail teori otomata hingga (finite state automata) matematis formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap sekuensial alami bagi LD (Bab 7), FBD (Bab 8), dan ST (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh perhitungan panjang langsung di kondisi transisi sehingga sulit dipantau dan di-debug saat transisi macet.</p>

  </details>

  <details>
  <summary><h3>B. Qualifier aksi standar IEC 61131-3:2013 (N, S, R, L, D, P, SD, DS, SL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan semantik eksekusi aksi berdasarkan waktu dan tepi aktivasi langkah untuk kendali aktuator presisi secara tepat pada konteks qualifier aksi standar iec 61131-3.</p>

  <h4>Poin bahasan</h4>
  <p>Semantik eksekusi aksi berdasarkan waktu dan tepi aktivasi langkah untuk kendali aktuator presisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N (Non-stored); S (Set/stored); R (Reset); L (Time Limited); D (Time Delayed); P (Pulse); SD (Stored and time Delayed — tetap aktif setelah tunda walau langkah sudah ditinggalkan); DS (Delayed and Stored — hanya tersimpan aktif bila langkah masih bertahan selama waktu tunda); SL (Stored and time Limited — tersimpan aktif untuk durasi terbatas tertentu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (N (Non-stored)); (2) terapkan ketentuan teknisnya — perbedaan perilaku penting antara qualifier N yang otomatis mati saat langkah ditinggalkan dan qualifier S yang wajib di-Reset; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan pemakaian qualifier D (delay 2 detik) untuk pembukaan katup uap dan L (limit 5 detik) untuk pengadukan awal. Latihan: pilih qualifier tepat agar lampu indikator aktif hanya saat langkah berlangsung dan pompa penguras tetap aktif hingga direset manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman timer internal di dalam setiap aksi (milik Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah bug aktuator tertahan aktif yang paling sering terjadi pada diagram SFC.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan motor dengan qualifier S di Langkah 2 tetapi lupa menaruh qualifier R di Langkah 5 atau penanganan darurat.</p>

  </details>

  <details>
  <summary><h3>C. Percabangan alternatif (selection branch) dan paralel (simultaneous branch)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan notasi garis tunggal untuk pilihan eksklusif vs garis ganda untuk eksekusi serentak dan sinkronisasi join secara tepat pada konteks percabangan alternatif (selection branch) dan paralel (simultaneous branch).</p>

  <h4>Poin bahasan</h4>
  <p>Notasi garis tunggal untuk pilihan eksklusif vs garis ganda untuk eksekusi serentak dan sinkronisasi join.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Divergence/convergence OR (garis tunggal); Divergence/convergence AND (garis ganda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Divergence/convergence OR (garis tunggal); (2) terapkan ketentuan teknisnya — aturan mutual exclusion pada cabang alternatif dan risiko deadlock jika salah satu jalur paralel tidak pernah selesai; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang percabangan paralel pengisian botol (jalur kiri) dan pencetakan label (jalur kanan) yang bergabung di stasiun inspeksi. Latihan: jelaskan konsekuensi jika dua kondisi transisi pada percabangan alternatif keduanya bernilai TRUE bersamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis jaringan Petri formal tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan koordinasi mesin multi-stasiun yang nyata pada studi kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan garis tunggal untuk jalur yang seharusnya paralel sehingga salah satu sub-proses tidak pernah dieksekusi.</p>

  </details>

  <details>
  <summary><h3>D. Variabel status langkah otomatis (Step.X dan Step.T) dan pengawasan waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pemanfaatan atribut bawaan IEC untuk membaca status aktif dan lama waktu aktif langkah guna alarm macet (timeout) secara tepat pada konteks variabel status langkah otomatis (step.x dan step.t) dan pengawasan waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan atribut bawaan IEC untuk membaca status aktif dan lama waktu aktif langkah guna alarm macet (timeout).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>StepName.X (BOOL aktif); StepName.T (TIME durasi di langkah aktif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (StepName.X (BOOL aktif)); (2) terapkan ketentuan teknisnya — pola rekayasa andal untuk mendeteksi kegagalan sensor yang menahan transisi tanpa memasang puluhan timer manual; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan kondisi S_Fill.X AND (S_Fill.T > T#30s) untuk memicu alarm tangki tidak kunjung penuh. Latihan: tuliskan logika ST tiga baris untuk menampilkan nomor langkah aktif dan durasinya ke antarmuka operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan grafis layar HMI SCADA untuk menampilkan langkah (di luar cakupan inti).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan SFC ke diagnostik kesalahan runtime Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai StepName.T ke variabel global tanpa memperhatikan reset otomatis saat langkah aktif kembali.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan mode Manual, Pause, Hold, Abort, dan Reset pada SFC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengapa diagram sekuensial produksi wajib dirancang sejak awal untuk gangguan, tombol jeda, dan pemulihan aman secara tepat pada konteks penanganan mode manual, pause, hold, abort, dan reset pada sfc.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa diagram sekuensial produksi wajib dirancang sejak awal untuk gangguan, tombol jeda, dan pemulihan aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Flag kontrol SFC (SFCReset, SFCPause, SFCInit); pemisahan sekuens otomatis dari izin perangkat keras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Flag kontrol SFC (SFCReset); (2) terapkan ketentuan teknisnya — pola pemisahan koil fisik dari blok SFC agar mode manual tidak memaksa langkah otomatis berpindah sembarangan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bagaimana aksi SFC mengisi variabel permintaan bReqValveOpen yang kemudian digabung dengan izin manual di LD. Latihan: jelaskan perbedaan perilaku keluaran saat mesin masuk keadaan Pause vs Abort pada mesin pengisi cairan panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain tombol E-Stop perangkat keras PL/SIL (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan desain sekuensial siap beroperasi di lingkungan industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun SFC hanya untuk jalur normal (happy path) sehingga operator terpaksa mematikan panel setiap terjadi kemacetan botol.</p>

  </details>

  <details>
  <summary><h3>F. SFC versus mesin keadaan berbasis CASE di ST: kapan memilih masing-masing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan perbandingan kejelasan visual operator, kemudahan pelacakan Git/diff, dan dukungan alat lintas vendor secara tepat pada konteks sfc versus mesin keadaan berbasis case di st.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan kejelasan visual operator, kemudahan pelacakan Git/diff, dan dukungan alat lintas vendor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SFC (visual langsung bagi tim pabrik) vs ST CASE (teks ringan, portabilitas tinggi, diff mudah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (SFC (visual langsung bagi tim pabrik) vs); (2) terapkan ketentuan teknisnya — kriteria praktis memilih SFC untuk proses lini/batch multi-cabang vs ST CASE untuk protokol sederhana di dalam FB; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, SFC); [S8] (Bab 6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan mesin keadaan 4 langkah komunikasi internal (ST CASE) dengan sekuens mesin pengemasan 12 langkah bercabang paralel (SFC). Latihan: berikan rekomendasi bahasa disertai dua alasan untuk sekuens pembersihan CIP 8 langkah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format XML detail langkah SFC (dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup empat bahasa aktif dan menjadi pengantar evaluasi Instruction List (IL) yang sudah usang di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan SFC grafis di dalam FB utilitas kecil berulang yang sebenarnya cukup 15 baris CASE di ST.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Instruction List (IL): Status Usang Edisi 3, Penghapusan Edisi 4, dan Migrasi ke ST</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendokumentasikan Instruction List secara objektif khusus untuk keperluan pembacaan kode lama dan migrasi sistematis menuju Structured Text. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Model akumulator dan sintaks dasar Instruction List (IL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan struktur satu instruksi per baris (label, operator, modifier, operan) serta peran register akumulator tunggal secara tepat pada konteks model akumulator dan sintaks dasar instruction list (il).</p>

  <h4>Poin bahasan</h4>
  <p>Struktur satu instruksi per baris (label, operator, modifier, operan) serta peran register akumulator tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LD, LDN, ST, STN, S, R, AND, OR, XOR, NOT, JMP, JMPC, CAL, RET.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (LD); (2) terapkan ketentuan teknisnya — mengapa kemiripan IL dengan bahasa rakitan membuat kode ringkas tetapi sangat sulit dipelihara ketika logika bercabang; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, IL); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baca cuplikan 6 baris IL: LD bStart / OR bRun / ANDN bStop / ST bRun yang setara dengan rangkaian start/stop seal-in. Latihan: terjemahkan potongan IL yang memakai ANDN bFault dan ST bLamp menjadi ekspresi boolean ST satu baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendorong penulisan proyek baru menggunakan IL karena berstatus usang sejak IEC 61131-3:2013.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani bahasa aktif Bab 7–10 dengan pemahaman historis sistem pabrik lama.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca instruksi berurutan di IL tanpa melacak nilai saat ini di dalam akumulator secara cermat.</p>

  </details>

  <details>
  <summary><h3>B. Alasan IL ditandai usang pada IEC 61131-3:2013 dan dihapus pada 2025</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan faktor keterbacaan rendah, ketiadaan dukungan penuh di IDE modern, serta tumpang tindih fungsi dengan ST secara tepat pada konteks alasan il ditandai usang pada iec 61131-3.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor keterbacaan rendah, ketiadaan dukungan penuh di IDE modern, serta tumpang tindih fungsi dengan ST.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Deprecated (IEC 61131-3:2013); removed (IEC 61131-3:2025).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Deprecated (IEC 61131-3:2013)); (2) terapkan ketentuan teknisnya — risiko dukungan jangka panjang jika pabrik mempertahankan aset kode IL pada perangkat baru; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, IL); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan cuplikan kalkulasi prioritas operator di IL (tanda kurung tertunda) vs ST (ekspresi langsung). Latihan: susun dua argumen teknis bagi manajemen pabrik untuk menyetujui anggaran migrasi POU IL warisan ke ST.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan lisensi perangkat lunak vendor untuk alat migrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung sejarah standar pada Bab 1 ke rencana migrasi praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama 2003 tanpa menyebut bahwa Edisi 3 (2013) telah menandai IL sebagai deprecated.</p>

  </details>

  <details>
  <summary><h3>C. Pola migrasi logika boolean IL menuju LD atau ST yang bersih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan langkah sistematis memetakan modifier N (negasi) dan tanda kurung bertumpuk menjadi rung LD atau pernyataan ST secara tepat pada konteks pola migrasi logika boolean il menuju ld atau st yang bersih.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah sistematis memetakan modifier N (negasi) dan tanda kurung bertumpuk menjadi rung LD atau pernyataan ST.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LDN → NOT; AND( ... ) → tanda kurung eksplisit di ST atau cabang paralel di LD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (LDN → NOT); (2) terapkan ketentuan teknisnya — kapan hasil migrasi sebaiknya diarahkan ke LD (untuk interlock panel) vs ST (untuk perhitungan numerik); (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, IL); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah blok IL berisikan LD bAuto, OR bManual, AND( bSafe, ANDN bTrip ), ST bEnable menjadi dua pilihan: rung LD dan satu baris ST. Latihan: verifikasi tabel kebenaran 4 baris untuk memastikan keluaran sebelum dan sesudah migrasi identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekompilasi biner PLC yang tidak memiliki kode sumber.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik konversi akurat untuk instruksi kendali dan lompatan berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kurung pada instruksi AND( ... ) saat konversi sehingga urutan evaluasi logika berubah diam-diam.</p>

  </details>

  <details>
  <summary><h3>D. Konversi lompatan (JMP/JMPC), panggilan blok (CAL), dan RET ke ST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengganti pola lompatan tidak terstruktur IL dengan IF–THEN, CASE, dan pemanggilan FB bernama di ST secara tepat pada konteks konversi lompatan (jmp/jmpc), panggilan blok (cal), dan ret ke st.</p>

  <h4>Poin bahasan</h4>
  <p>Mengganti pola lompatan tidak terstruktur IL dengan IF–THEN, CASE, dan pemanggilan FB bernama di ST.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>JMPC lblErr → IF bErr THEN ... END_IF; CAL fbTimer → fbTimer(IN := ...).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (JMPC lblErr → IF bErr THEN ... END_IF); (2) terapkan ketentuan teknisnya — mengapa penghilangan JMP mundur di IL mengurangi risiko infinite loop dan overrun watchdog; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, IL); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terjemahkan pola IL yang melompati perhitungan saat bReady = FALSE menjadi blok IF bReady THEN ... END_IF yang mudah dibaca. Latihan: jelaskan dua bahaya kode IL lama yang menggunakan label lompatan mundur untuk membuat iterasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur instruksi lompatan register lanjut (milik Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan pembacaan warisan kode sebelum melakukan perbandingan lima bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan struktur goto/JMP rumit ditiru mentah-mentah ke ST tanpa mengubahnya menjadi percabangan terstruktur.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kesetaraan fungsional pasca-migrasi (equivalence testing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan metode uji regresi menggunakan vektor masukan identik untuk menjamin perilaku program baru sama persis dengan IL lama secara tepat pada konteks verifikasi kesetaraan fungsional pasca-migrasi (equivalence testing).</p>

  <h4>Poin bahasan</h4>
  <p>Metode uji regresi menggunakan vektor masukan identik untuk menjamin perilaku program baru sama persis dengan IL lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Golden reference test; tabel kebenaran; pengujian nilai batas dan kondisi gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Golden reference test); (2) terapkan ketentuan teknisnya — pentingnya menyimpan log jejak nilai sebelum mesin dijalankan di lantai produksi pasca-migrasi; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, IL); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun matriks uji 6 kasus untuk memverifikasi FB pengaman pompa hasil migrasi dari IL ke ST. Latihan: tuliskan tiga kriteria lulus uji regresi sebelum program hasil migrasi boleh diaktifkan pada shift produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian keselamatan resmi PL/SIL (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membuka perbandingan komparatif seluruh bahasa pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengunduh hasil migrasi ke PLC aktif tanpa membandingkan keluaran terhadap skenario uji kode IL asli.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan Komparatif Lima Bahasa: Keterbacaan, Determinisme, dan Pemeliharaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan matriks evaluasi menyeluruh untuk membantu insinyur memilih bahasa paling tepat bagi setiap tugas kontrol. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Matriks perbandingan berdasarkan jenis masalah (diskrit, analog, data, sekuens)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan peta kesesuaian LD untuk interlock diskrit, FBD untuk sinyal analog, ST untuk data/algoritma, SFC untuk sekuens, dan IL untuk migrasi secara tepat pada konteks matriks perbandingan berdasarkan jenis masalah (diskrit, analog, data, sekuens).</p>

  <h4>Poin bahasan</h4>
  <p>Peta kesesuaian LD untuk interlock diskrit, FBD untuk sinyal analog, ST untuk data/algoritma, SFC untuk sekuens, dan IL untuk migrasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian domain; kepadatan informasi; profil pembaca utama (teknisi vs insinyur).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Kesesuaian domain); (2) terapkan ketentuan teknisnya — mengapa tidak ada satu bahasa tunggal terbaik untuk seluruh modul pabrik otomatis modern; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan tabel evaluasi empat kriteria (diskrit, PID, array/resep, batch) untuk membagi proyek mesin pengisi botol. Latihan: pasangkan lima contoh fungsi pabrik nyata ke bahasa IEC 61131-3:2013 yang paling sesuai beserta alasan ringkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan merek IDE atau harga lisensi perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis pengetahuan Bab 7–11 menjadi panduan keputusan rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan kebijakan kaku satu bahasa untuk seluruh pabrik tanpa mempertimbangkan kebutuhan pemeliharaan tiap sub-sistem.</p>

  </details>

  <details>
  <summary><h3>B. Keterbacaan visual, waktu pelatihan operator, dan debugging daring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan dampak pilihan bahasa terhadap Mean Time To Repair (MTTR) saat lini produksi mengalami henti tak terencana secara tepat pada konteks keterbacaan visual, waktu pelatihan operator, dan debugging daring.</p>

  <h4>Poin bahasan</h4>
  <p>Dampak pilihan bahasa terhadap Mean Time To Repair (MTTR) saat lini produksi mengalami henti tak terencana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MTTR; live monitoring LD/FBD; watch window & breakpoint ST; step tracking SFC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (MTTR); (2) terapkan ketentuan teknisnya — trade-off antara kecepatan menulis kode baru oleh insinyur vs kecepatan melacak gangguan oleh teknisi shift; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan langkah diagnostik gangguan sensor terputus pada jaringan LD (highlight warna) dibanding watch window ST. Latihan: rancang strategi pelapisan antarmuka agar teknisi lapangan tetap mudah mendiagnosis modul yang berisi kode ST.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pelatihan sumber daya manusia di luar konteks dokumentasi teknis kode.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan keseimbangan antara rekayasa perangkat lunak dan operasional pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur efisiensi bahasa hanya dari jumlah baris kode saat penulisan awal tanpa menghitung biaya pemeliharaan 10 tahun.</p>

  </details>

  <details>
  <summary><h3>C. Performa eksekusi, jejak memori, dan determinisme waktu siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan fakta bahwa setelah dikompilasi ke kode mesin, LD, FBD, dan ST sederhana menghasilkan performa eksekusi yang hampir setara secara tepat pada konteks performa eksekusi, jejak memori, dan determinisme waktu siklus.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta bahwa setelah dikompilasi ke kode mesin, LD, FBD, dan ST sederhana menghasilkan performa eksekusi yang hampir setara.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WCET; overhead pemanggilan FB; prediktabilitas cabang kode; hindari alokasi dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (WCET); (2) terapkan ketentuan teknisnya — mengapa efisiensi sebenarnya lebih ditentukan oleh struktur algoritma dan pembagian Task daripada pilihan bahasa grafis vs tekstual; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan WCET kalkulasi interlock sederhana di LD vs ST pada CPU PLC yang sama dengan toleransi orde mikrodetik. Latihan: jelaskan dua pola pemrograman ST (seperti loop tak berbatas) yang merusak determinisme jauh lebih parah dibanding pemilihan bahasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas benchmark kecepatan CPU PLC komersial antar-merek.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan bahasa kembali ke penganggaran scan time Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebarkan mitos bahwa ST selalu jauh lebih lambat atau lebih cepat daripada LD tanpa melakukan pengukuran scan time aktual.</p>

  </details>

  <details>
  <summary><h3>D. Kesiapan kontrol versi (diff/merge) dan kolaborasi tim rekayasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan kemudahan membandingkan revisi kode tekstual (ST) dibanding representasi grafis (LD/FBD/SFC) di Git secara tepat pada konteks kesiapan kontrol versi (diff/merge) dan kolaborasi tim rekayasa.</p>

  <h4>Poin bahasan</h4>
  <p>Kemudahan membandingkan revisi kode tekstual (ST) dibanding representasi grafis (LD/FBD/SFC) di Git.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Line-by-line text diff; XML diff (IEC 61131-10:2019); binary project files.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Line-by-line text diff); (2) terapkan ketentuan teknisnya — praktik kerja tim paralel agar revisi blok grafis tidak saling menimpa akibat keterbatasan merge visual; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan perbedaan output diff satu baris konstanta di ST vs perubahan koordinat XML puluhan baris di blok FBD. Latihan: susun dua aturan pembagian modul supaya dua insinyur dapat bekerja paralel tanpa konflik berkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi server Git atau pipeline DevOps perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pentingnya portabilitas berkas pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan perubahan proyek grafis besar dalam satu berkas tunggal tanpa catatan revisi per modul POU.</p>

  </details>

  <details>
  <summary><h3>E. Panduan keputusan pemilihan bahasa untuk proyek baru dan retrofit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan checklist lima pertanyaan sebelum menentukan bahasa utama setiap Program atau Function Block secara tepat pada konteks panduan keputusan pemilihan bahasa untuk proyek baru dan retrofit.</p>

  <h4>Poin bahasan</h4>
  <p>Checklist lima pertanyaan sebelum menentukan bahasa utama setiap Program atau Function Block.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist: siapa pembaca akhir, tipe sinyal, frekuensi perubahan logika, ketersediaan skill tim, kebutuhan portabilitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Checklist: siapa pembaca akhir); (2) terapkan ketentuan teknisnya — contoh kebijakan standar arsitektur hibrida yang disepakati sejak fase desain awal; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan checklist lima pertanyaan pada dua skenario: retrofit panel relai tua (LD utama) dan sistem pemilah resep cerdas (ST + SFC). Latihan: buat kebijakan pemilihan bahasa ringkas satu paragraf untuk tim kontrol pabrik skala menengah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengadaan perangkat keras PLC atau kontrak vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan memasuki integrasi praktis antar-bahasa pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih bahasa hanya mengikuti preferensi pribadi pemrogram pertama tanpa mempertimbangkan penerus pemeliharaan proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pemrograman Multi-Bahasa dalam Satu Kontroler dan Integrasi Antar-POU</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan LD, FBD, ST, dan SFC secara harmonis dalam satu proyek kontrol yang kohesif. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Pola arsitektur hibrida: SFC (koordinator) + LD (interlock) + FBD (analog) + ST (data)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pembagian peran ideal antar empat bahasa aktif agar setiap lapisan proyek memakai bahasa terkuatnya secara tepat pada konteks pola arsitektur hibrida.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian peran ideal antar empat bahasa aktif agar setiap lapisan proyek memakai bahasa terkuatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan sekuens (SFC); lapisan izin/interlock (LD); lapisan regulasi kontinu (FBD); lapisan resep/kalkulasi (ST).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Lapisan sekuens (SFC)); (2) terapkan ketentuan teknisnya — cara menjaga antarmuka antar-lapisan tetap tipis melalui struktur data jelas tanpa ketergantungan melingkar; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Elemen Umum); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan diagram blok empat lapisan untuk mesin pengemasan karton yang berjalan di tiga Task berbeda. Latihan: tentukan bahasa tiap modul untuk sistem pengolahan air mini yang mencakup pompa, filter backwash, dan kontrol pH.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola arsitektur pabrik lintas-lini skala besar (milik Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah matriks perbandingan Bab 12 menjadi cetak biru arsitektur nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur logika matematika kompleks, transisi sekuensial, dan penguncian tombol fisik dalam satu POU bahasa tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Memanggil FB/FC lintas bahasa tanpa hambatan tipe data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan aturan pemanggilan blok ST dari rung LD, blok FBD dari aksi SFC, serta fungsi LD dari ekspresi ST secara tepat pada konteks memanggil fb/fc lintas bahasa tanpa hambatan tipe data.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan pemanggilan blok ST dari rung LD, blok FBD dari aksi SFC, serta fungsi LD dari ekspresi ST.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Common Element Interface; keseragaman tipe IEC di seluruh bahasa; EN/ENO wrapper.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Common Element Interface); (2) terapkan ketentuan teknisnya — mengapa batas pemanggilan antar-bahasa harus selalu mengacu pada tipe data standar (bukan tipe non-portabel vendor); (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Elemen Umum); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan satu FB_ScaleAnalog yang ditulis dalam ST namun dipanggil langsung sebagai kotak blok di dalam diagram FBD. Latihan: tuliskan daftar lima pin antarmuka yang aman dipanggil sekaligus dari LD, FBD, dan ST.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail interoperabilitas protokol antar-perangkat (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peran Common Elements IEC 61131-3:2013 dalam menyatukan lima bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tipe data pointer spesifik platform di antarmuka publik FB sehingga tidak bisa dipanggil rapi dari LD.</p>

  </details>

  <details>
  <summary><h3>C. Penulisan aksi dan transisi SFC menggunakan ST, LD, atau FBD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan aturan penentuan kapan transisi SFC cukup berupa ekspresi boolean ST satu baris vs jaringan kontak LD secara tepat pada konteks penulisan aksi dan transisi sfc menggunakan st, ld, atau fbd.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan penentuan kapan transisi SFC cukup berupa ekspresi boolean ST satu baris vs jaringan kontak LD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Inline ST transition; LD transition network; action association block.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Inline ST transition); (2) terapkan ketentuan teknisnya — praktik menjaga kondisi transisi bebas efek samping (read-only) agar tidak mengubah variabel sistem sebelum langkah berpindah; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Elemen Umum); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan transisi S_Fill ke S_Cap yang memakai ekspresi ST bBottleFull AND bLevelOK dibandingkan jaringan LD 2 kontak. Latihan: jelaskan mengapa menulis penugasan output fisik di dalam kondisi transisi adalah praktik yang sangat berbahaya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks transisi khusus vendor yang menyimpang dari IEC.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kualitas kode SFC dari Bab 10 dalam ekosistem multi-bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai counter atau flag di dalam evaluasi transisi sehingga perilaku berubah tergantung frekuensi pemindaian.</p>

  </details>

  <details>
  <summary><h3>D. Sinkronisasi data antar-POU yang berjalan di Task berkecepatan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan teknik mencegah data torn/inkonsisten ketika Task_Fast (2 ms) berbagi variabel dengan Task_Seq (50 ms) secara tepat pada konteks sinkronisasi data antar-pou yang berjalan di task berkecepatan berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Teknik mencegah data torn/inkonsisten ketika Task_Fast (2 ms) berbagi variabel dengan Task_Seq (50 ms).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Double buffering; atomic copy (struktural); handshake flag; prinsip single-writer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Double buffering); (2) terapkan ketentuan teknisnya — mengapa menyalin struktur resep 32 byte tanpa buffer berisiko dibaca separuh lama dan separuh baru oleh Task cepat; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Elemen Umum); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan mekanisme handshake bNewDataReq / bNewDataAck antara Task_Seq_SFC_ST dan Task_PID_FBD. Latihan: jelaskan risiko membaca variabel REAL bertingkat saat diperbarui oleh Task berprioritas lebih tinggi di tengah siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian mutex RTOS tingkat kernel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan integrasi multi-bahasa ke perhitungan WCRT Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan dua Task menulis bit berbeda pada satu WORD status yang sama tanpa mekanisme proteksi atomik.</p>

  </details>

  <details>
  <summary><h3>E. Pola isolasi antarmuka I/O fisik (Hardware Abstraction Layer sederhana)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan menempatkan seluruh pemetaan %I/%Q pada satu Program khusus sehingga bahasa inti proyek bebas alamat keras secara tepat pada konteks pola isolasi antarmuka i/o fisik (hardware abstraction layer sederhana).</p>

  <h4>Poin bahasan</h4>
  <p>Menempatkan seluruh pemetaan %I/%Q pada satu Program khusus sehingga bahasa inti proyek bebas alamat keras.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HAL / IO Mapping Layer; PRG_IO_Read & PRG_IO_Write; simulasi mudah tanpa perangkat keras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (HAL / IO Mapping Layer); (2) terapkan ketentuan teknisnya — keuntungan besar lapisan abstraksi saat melakukan pengujian simulasi atau mengganti tipe kartu I/O di masa depan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Elemen Umum); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang pasangan PRG_IO_Read dan PRG_IO_Write yang memetakan 64 DI/48 DO serta 16 AI/8 AO ke STRUCT global. Latihan: tuliskan dua manfaat langsung lapisan ini ketika tim ingin menguji sekuens SFC di emulator laptop.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi alamat IP modul remote I/O (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka fitur modern berorientasi objek pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebarkan alamat fisik langsung di dalam kode FB sehingga blok tidak dapat dipakai ulang untuk aktuator serupa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Ekstensi Berorientasi Objek (OOP) pada IEC 61131-3:2013: Interface, Method, dan Property</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan ekstensi berorientasi objek yang resmi masuk di IEC 61131-3:2013 untuk membangun kontroler modular modern. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. EXTENDS dan pewarisan Function Block secara terkendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mekanisme pewarisan kode dan data dari FB induk ke FB turunan serta penggunaan kata kunci SUPER secara tepat pada konteks extends dan pewarisan function block secara terkendali.</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme pewarisan kode dan data dari FB induk ke FB turunan serta penggunaan kata kunci SUPER.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FUNCTION_BLOCK FB_MotorVFD EXTENDS FB_MotorBasic; SUPER^(); kedalaman pewarisan dangkal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FUNCTION_BLOCK FB_MotorVFD EXTENDS FB_Mo); (2) terapkan ketentuan teknisnya — alasan rekayasa kontrol menyarankan kedalaman pewarisan maksimal 2 tingkat agar pelacakan runtime tetap transparan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Ekstensi OOP); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan FB_MotorBasic (start/stop/alarm) yang diturunkan menjadi FB_MotorVFD (tambahan referensi frekuensi). Latihan: sebutkan dua keuntungan dan satu risiko pemeliharaan saat memakai EXTENDS dibandingkan komposisi FB biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paradigma OOP penuh untuk aplikasi desktop seperti Java atau C++.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan evolusi Edisi 3 (Bab 1) ke perluasan kemampuan FB Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat rantai pewarisan 6 tingkat yang membuat teknisi kebingungan melacak asal perilaku suatu output motor.</p>

  </details>

  <details>
  <summary><h3>B. INTERFACE dan kontrak perilaku seragam antar-perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan deklarasi antarmuka abstrak (IMPLEMENTS) agar berbagai jenis aktuator dapat dikendalikan dengan pola panggilan sama secara tepat pada konteks interface dan kontrak perilaku seragam antar-perangkat.</p>

  <h4>Poin bahasan</h4>
  <p>Deklarasi antarmuka abstrak (IMPLEMENTS) agar berbagai jenis aktuator dapat dikendalikan dengan pola panggilan sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>INTERFACE I_Actuator; METHOD Start : BOOL; METHOD Stop : BOOL; IMPLEMENTS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (INTERFACE I_Actuator); (2) terapkan ketentuan teknisnya — keunggulan interface ketika sebuah mesin harus mendukung dua jenis motor berbeda tanpa mengubah kode koordinator SFC; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Ekstensi OOP); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang I_Conveyor dengan tiga metode (Enable, Move, GetFault) yang diimplementasikan oleh FB_BeltConv dan FB_RollerConv. Latihan: jelaskan bagaimana pemakaian interface memudahkan penggantian modul perangkat keras baru di masa depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola desain enterprise kompleks di luar kebutuhan kontrol mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat decoupling antar-lapisan pada proyek multi-bahasa Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan terlalu banyak metode ke satu interface besar sehingga FB sederhana terpaksa mengimplementasikan metode kosong.</p>

  </details>

  <details>
  <summary><h3>C. METHOD pada Function Block: pemanggilan aksi diskrit dan data lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pemisahan tindakan spesifik (seperti ResetFault atau Calibrate) dari badan eksekusi siklik utama FB secara tepat pada konteks method pada function block.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan tindakan spesifik (seperti ResetFault atau Calibrate) dari badan eksekusi siklik utama FB.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>METHOD ResetFault : BOOL; VAR_INPUT ... END_VAR; pemanggilan fbMotor.ResetFault().</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (METHOD ResetFault : BOOL); (2) terapkan ketentuan teknisnya — peringatan penting mengenai perbedaan variabel VAR di dalam METHOD (hilang tiap panggilan) vs VAR di FB induk (persisten); (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Ekstensi OOP); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis kerangka METHOD ResetFault pada FB_Motor yang hanya menghapus alarm jika sinyal trip fisik sudah hilang. Latihan: identifikasi bug yang muncul bila seorang pemrogram menyimpan status timer di variabel lokal METHOD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemanggilan asinkron multi-thread di dalam method PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan enkapsulasi logika perangkat keras di dalam Structured Text.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan panggilan METHOD yang berat di setiap siklus tanpa menyadari efek samping urutan eksekusi terhadap badan utama FB.</p>

  </details>

  <details>
  <summary><h3>D. PROPERTY (Get/Set) untuk validasi nilai dan perlindungan enkapsulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengontrol akses baca dan tulis ke variabel internal FB dengan validasi batas secara otomatis secara tepat pada konteks property (get/set) untuk validasi nilai dan perlindungan enkapsulasi.</p>

  <h4>Poin bahasan</h4>
  <p>Mengontrol akses baca dan tulis ke variabel internal FB dengan validasi batas secara otomatis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PROPERTY rTargetSpeed : REAL; blok Get dan Set; validasi rentang 0,0 s.d. 100,0%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (PROPERTY rTargetSpeed : REAL); (2) terapkan ketentuan teknisnya — bagaimana PROPERTY mencegah komponen luar menyuntikkan nilai kecepatan negatif atau di luar kapasitas motor; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Ekstensi OOP); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang PROPERTY rSetpoint dengan blok Set yang menjepit nilai ke rentang aman 0–60 Hz sebelum disimpan. Latihan: jelaskan mengapa akses langsung ke variabel internal FB lebih rawan bug dibandingkan memakai Property dengan validasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas refleksi tipe data dinamis saat waktu jalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas data instance sebelum memasuki penanganan eksepsi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan perhitungan lambat atau perubahan status besar di dalam Property Get sehingga mengejutkan pembaca kode.</p>

  </details>

  <details>
  <summary><h3>E. Kapan menggunakan OOP vs pemrograman prosedural klasik di PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan penilaian pragmatis mengenai dukungan IDE, kesiapan tim pemeliharaan, dan kebutuhan portabilitas lintas vendor secara tepat pada konteks kapan menggunakan oop vs pemrograman prosedural klasik di plc.</p>

  <h4>Poin bahasan</h4>
  <p>Penilaian pragmatis mengenai dukungan IDE, kesiapan tim pemeliharaan, dan kebutuhan portabilitas lintas vendor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>OOP cocok untuk mesin modular kompleks & OEM; prosedural klasik cocok untuk pabrik konvensional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (OOP cocok untuk mesin modular kompleks &); (2) terapkan ketentuan teknisnya — mengingat tidak semua platform industri lama mendukung ekstensi OOP Edisi 3 secara penuh, evaluasi kompatibilitas mutlak diperlukan; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Ekstensi OOP); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua proyek: panel pompa air tunggal (prosedural LD/FBD) vs keluarga mesin pengemasan OEM 15 varian (OOP ST). Latihan: buat tiga pertanyaan uji kesiapan tim sebelum memutuskan mengadopsi OOP pada proyek pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak simulasi OOP komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka keandalan diagnostik runtime pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan seluruh kode sederhana memakai interface dan method hanya demi terlihat modern padahal menyulitkan teknisi lokal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Penanganan Kesalahan, Eksepsi Waktu Jalan, dan Diagnostik Task</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi deteksi dini, isolasi kesalahan, dan pemulihan aman terhadap anomali perangkat lunak selama mesin beroperasi. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Jenis kesalahan runtime PLC: pembagian nol, overflow, array out-of-bounds</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan klasifikasi gangguan perangkat lunak umum yang dapat menghentikan eksekusi Task atau menghasilkan nilai NaN/Inf secara tepat pada konteks jenis kesalahan runtime plc.</p>

  <h4>Poin bahasan</h4>
  <p>Klasifikasi gangguan perangkat lunak umum yang dapat menghentikan eksekusi Task atau menghasilkan nilai NaN/Inf.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Division by zero; integer overflow; NaN/Inf pada IEEE 754 REAL; null reference; array bounds.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Division by zero); (2) terapkan ketentuan teknisnya — mengapa pencegahan proaktif (guard condition) selalu lebih baik daripada mengandalkan penanganan crash sistem; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S6] (ISO 13849-1:2023).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tambahkan penjagaan IF rDenom <> 0.0 THEN sebelum operasi pembagian serta batas indeks array 1..40. Latihan: sebutkan dampak membiarkan nilai NaN masuk ke dalam loop PID pada Task_PID_FBD.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlindungan lonjakan tegangan listrik panel atau sekering fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi kode ST (Bab 9) dan Property (Bab 14) dengan pertahanan runtime.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan operasi pembagian atau dereferensi pointer tanpa memeriksa kondisi nol atau validitas referensi terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Propagasi kesalahan melalui status ENO dan struktur kode error (ErrorID)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan desain seragam status keluaran FB (bBusy, bDone, bError, nErrorID) mengikuti pola pustaka PLCopen secara tepat pada konteks propagasi kesalahan melalui status eno dan struktur kode error (errorid).</p>

  <h4>Poin bahasan</h4>
  <p>Desain seragam status keluaran FB (bBusy, bDone, bError, nErrorID) mengikuti pola pustaka PLCopen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bError : BOOL; nErrorID : UINT; enumerasi kode error terdokumentasi; ENO pada grafis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (bError : BOOL); (2) terapkan ketentuan teknisnya — keunggulan pola seragam PLCopen dalam memudahkan antarmuka HMI menampilkan pesan perbaikan yang spesifik; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S6] (ISO 13849-1:2023).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan 4 keluaran diagnostik standar PLCopen untuk FB_RecipeManager beserta tiga kode nErrorID unik. Latihan: tuliskan logika LD yang menghentikan langkah berikutnya secara otomatis ketika bError dari FB bernilai TRUE.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol pengiriman alarm SNMP/OPC UA A&E ke SCADA pusat (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menyeragamkan komunikasi kesalahan antar-POU multi-bahasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengembalikan hanya satu bit gagal tanpa kode alasan sehingga operator tidak tahu apakah gagal karena sensor, timeout, atau resep.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan kesehatan Task: waktu eksekusi min/maks/rata-rata dan overrun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan penggunaan fungsi diagnostik sistem untuk mengamati beban CPU aktual dan mendeteksi lonjakan sesaat secara tepat pada konteks pemantauan kesehatan task.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan fungsi diagnostik sistem untuk mengamati beban CPU aktual dan mendeteksi lonjakan sesaat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Task current/min/max cycle time; jitter monitor; overrun counter; alarm degradasi 80%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Task current/min/max cycle time); (2) terapkan ketentuan teknisnya — penerapan ambang peringatan dini sebelum beban CPU benar-benar menyentuh batas gagal watchdog; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S6] (ISO 13849-1:2023).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pantau profil waktu Task_PID_FBD (periode 10 ms) dengan peringatan jika eksekusi terburuk melewati 8,0 ms. Latihan: susun langkah investigasi tiga tahap jika penghitung overrun Task_Seq naik satu kali setiap tengah malam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil kernel tingkat perangkat keras khusus merek.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data empiris yang akan dibandingkan dengan model teoritis RMA Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji beban CPU saat lini kosong tanpa simulasi alarm massal, pencatatan log, dan transaksi resep bersamaan.</p>

  </details>

  <details>
  <summary><h3>D. Strategi fail-safe perangkat lunak dan pemulihan terkendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan prinsip memindahkan keluaran non-safety ke keadaan aman tanpa mengunci sistem dalam keadaan tak bisa dipulihkan secara tepat pada konteks strategi fail-safe perangkat lunak dan pemulihan terkendali.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip memindahkan keluaran non-safety ke keadaan aman tanpa mengunci sistem dalam keadaan tak bisa dipulihkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>De-energize to safe; latched fault; manual acknowledge; urutan pemulihan terpandu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (De-energize to safe); (2) terapkan ketentuan teknisnya — perbedaan tegas antara pengamanan logika perangkat lunak aplikasi dan sistem keselamatan fungsional PL/SIL; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S6] (ISO 13849-1:2023).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan logika penguncian alarm suhu berlebih yang hanya boleh direset setelah suhu turun dan tombol Reset ditekan. Latihan: jelaskan alasan mengapa error komunikasi internal tidak boleh otomatis direset tanpa konfirmasi operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan fungsi E-Stop perangkat keras atau PLC keselamatan sesuai ISO 13849-1:2023/IEC 61511:2016 (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan perangkat lunak dengan disiplin operasional pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan auto-reset terus-menerus pada alarm gangguan kritis sehingga mesin terus mencoba hidup kembali dalam kondisi berbahaya.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan diagnostik lokal (ring buffer) untuk analisis pasca-kejadian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan membangun larik penyimpan jejak kejadian (timestamp + kode error + langkah SFC) di memori lokal terbatas secara tepat pada konteks pencatatan diagnostik lokal (ring buffer) untuk analisis pasca-kejadian.</p>

  <h4>Poin bahasan</h4>
  <p>Membangun larik penyimpan jejak kejadian (timestamp + kode error + langkah SFC) di memori lokal terbatas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ring buffer FIFO ukuran tetap (misalnya 32–64 entri); cap waktu DT/TIME; bebas alokasi dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Ring buffer FIFO ukuran tetap (misalnya ); (2) terapkan ketentuan teknisnya — manfaat rekaman lokal untuk menangkap gangguan sesaat (intermittent fault) yang hilang sebelum teknisi tiba di panel; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S6] (ISO 13849-1:2023).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang struktur ST_LogEntry berisi cap waktu, ID sumber, dan kode kesalahan untuk ring buffer berukuran 32 slot. Latihan: hitung total memori yang dibutuhkan jika satu entri berukuran 24 byte pada buffer 32 slot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas database historian SCADA berskala gigabyte.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan memasuki analisis kuantitatif waktu nyata pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan catatan diagnostik tanpa batas indeks sehingga memori PLC penuh atau menimpa data konfigurasi lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Anggaran Waktu Pindai, Utilisasi CPU, dan Analisis Rate Monotonic (RMA)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan dasar perhitungan deterministik untuk memastikan seluruh Task periodik memenuhi tenggat waktu nyata tanpa overrun. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Pengukuran dan estimasi WCET (Worst-Case Execution Time) per POU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengapa perancang harus memakai waktu eksekusi terburuk (bukan rata-rata) dalam menganggarkan kapasitas CPU secara tepat pada konteks pengukuran dan estimasi wcet (worst-case execution time) per pou.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa perancang harus memakai waktu eksekusi terburuk (bukan rata-rata) dalam menganggarkan kapasitas CPU.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WCET (C_i); periode (T_i); jalur eksekusi terpanjang termasuk kondisi alarm dan loop penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (WCET (C_i)); (2) terapkan ketentuan teknisnya — cara menambahkan margin aman terhadap fluktuasi cache, interupsi komunikasi, dan layanan latar belakang; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan data proyek mesin pengemasan: Task_Fast C=0,42 ms, Task_PID C=1,65 ms, dan Task_Seq C=6,40 ms. Latihan: jelaskan mengapa menguji WCET tanpa memicu jalur cabang penanganan resep terpanjang menghasilkan estimasi yang terlalu optimistis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat penganalisis statis WCET khusus avionik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan numerik utama bagi uji kelayakan utilisasi CPU.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata waktu siklus pada layar monitor sebagai acuan anggaran sehingga sistem gagal saat beban puncak terjadi.</p>

  </details>

  <details>
  <summary><h3>B. Uji utilisasi CPU dan batas Liu–Layland untuk penjadwalan RMA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan rumus jumlah utilisasi periodik dan batas kecukupan Liu–Layland U_LL(n) = n·(2^(1/n) − 1) secara tepat pada konteks uji utilisasi cpu dan batas liu–layland untuk penjadwalan rma.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus jumlah utilisasi periodik dan batas kecukupan Liu–Layland U_LL(n) = n·(2^(1/n) − 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U = Σ(C_i / T_i); untuk n = 3, U_LL(3) = 77,98%; ruang sisa (headroom).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (U = Σ(C_i / T_i)); (2) terapkan ketentuan teknisnya — interpretasi jika utilisasi total melebihi batas Liu–Layland: belum tentu gagal, tetapi wajib diuji dengan analisis WCRT eksak; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung studi kasus terverifikasi: 0,42/2,0 (21,0%) + 1,65/10,0 (16,5%) + 6,40/50,0 (12,8%) = 50,3% ≤ 77,98% (headroom 27,68%). Latihan: tambahkan satu Task keempat (T = 20 ms, C = 2,0 ms) lalu periksa kembali total utilisasi terhadap U_LL(4) = 75,68%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan dinamis EDF (Earliest Deadline First) yang jarang dipakai di PLC industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan nilai kritis dari teori penjadwalan langsung ke angka praktis panel kontrol.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 100% utilisasi CPU sebagai target desain sehingga tidak menyisakan ruang untuk tugas latar belakang dan jitter.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan iteratif Worst-Case Response Time (WCRT) eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan persamaan rekursif interferensi penyelaan dari seluruh Task berprioritas lebih tinggi hingga titik tetap tercapai secara tepat pada konteks perhitungan iteratif worst-case response time (wcrt) eksak.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan rekursif interferensi penyelaan dari seluruh Task berprioritas lebih tinggi hingga titik tetap tercapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R_i^(k+1) = C_i + Σ_{j &lt; i} ceil(R_i^(k) / T_j) · C_j; syarat lulus R_i ≤ T_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (R_i^(k+1) = C_i + Σ_{j kurang dari  i} ceil(R_i^(k)); (2) terapkan ketentuan teknisnya — membuktikan kelayakan waktu secara eksak ketika batas Liu–Layland terlampaui atau ketika prioritas tidak murni RMA; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi studi kasus: Task_Fast R = 0,42 ms; Task_PID R = 1,65 + ceil(2,49/2)·0,42 = 2,49 ms; Task_Seq R = 6,40 + 7·0,42 + 2·1,65 = 12,64 ms (semua ≤ T_i). Latihan: selesaikan iterasi R untuk Task_PID jika WCET Task_Fast naik dari 0,42 ms menjadi 0,70 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interferensi bus memori multi-core tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi angka WCRT yang telah dirujuk pada Bab 2 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan WCET sekali saja tanpa memakai fungsi ceil untuk menghitung penyelaan berulang dari Task berkecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Penjadwalan tugas latar belakang (freewheeling) dan layanan komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan menyisihkan porsi waktu CPU untuk HMI, diagnostik online, dan kompilasi perubahan daring tanpa mengganggu kendali secara tepat pada konteks penjadwalan tugas latar belakang (freewheeling) dan layanan komunikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyisihkan porsi waktu CPU untuk HMI, diagnostik online, dan kompilasi perubahan daring tanpa mengganggu kendali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Background budget (contoh 1,5 ms per 100 ms = 1,5%); total utilisasi 50,3% + 1,5% = 51,8%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Background budget (contoh 1); (2) terapkan ketentuan teknisnya — dampak buruk ketika utilisasi periodik mendekati 90% sehingga antarmuka operator membeku saat pemantauan daring; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan ruang sisa CPU sebesar 48,2% pada kontroler pengemasan untuk melayani transaksi HMI dan unggah log. Latihan: estimasikan dampaknya pada keterlambatan pembaruan layar HMI bila tugas periodik membengkak hingga 92% CPU.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaan paket jaringan SCADA/Ethernet eksternal (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan nyata antara determinisme kontrol dan responsivitas antarmuka manusia.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan beban komunikasi latar belakang saat menghitung kelayakan CPU sebelum komisioning lini.</p>

  </details>

  <details>
  <summary><h3>E. Strategi optimasi bila anggaran waktu pindai mulai kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan tindakan konkret saat utilisasi atau WCRT mendekati batas aman: relokasi POU ke Task lebih lambat, pemangkasan iterasi, atau pemecahan beban secara tepat pada konteks strategi optimasi bila anggaran waktu pindai mulai kritis.</p>

  <h4>Poin bahasan</h4>
  <p>Tindakan konkret saat utilisasi atau WCRT mendekati batas aman: relokasi POU ke Task lebih lambat, pemangkasan iterasi, atau pemecahan beban.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Task decimation; event-triggered split; eliminasi konversi tipe berulang; pemisahan logika lambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Task decimation); (2) terapkan ketentuan teknisnya — mengapa memindahkan perhitungan resep dari Task 2 ms ke Task 50 ms sering menyelesaikan masalah tanpa mengganti perangkat keras CPU; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013, Task); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan penurunan utilisasi drastis ketika blok pembaruan tampilan 0,30 ms dipindahkan dari Task_Fast (2 ms = 15% CPU) ke Task_Seq (50 ms = 0,6% CPU). Latihan: susun tiga opsi optimasi terurut berdasarkan risiko terendah untuk sebuah proyek yang mengalami overrun ringan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas overclocking atau modifikasi perangkat keras kontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka isu portabilitas serta pertukaran proyek pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli CPU dua kali lebih mahal sebelum mengaudit apakah ada kalkulasi lambat yang salah ditempatkan di Task tercepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Portabilitas Antar-Vendor, Tabel Kepatuhan, dan Format Pertukaran IEC 61131-10:2019</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan strategi menjaga aset kode tetap mudah dipindahkan lintas platform melalui kepatuhan standar dan format XML terbuka. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Hambatan nyata portabilitas kode IEC 61131-3:2013 antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan mengapa proyek yang diklaim standar tetap kerap mengalami gesekan saat dipindahkan: ekstensi khusus, pustaka sistem, dan tata letak grafis secara tepat pada konteks hambatan nyata portabilitas kode iec 61131-3.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa proyek yang diklaim standar tetap kerap mengalami gesekan saat dipindahkan: ekstensi khusus, pustaka sistem, dan tata letak grafis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vendor extensions; non-standard data types; proprietary motion/safety blocks; dialect differences.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Vendor extensions); (2) terapkan ketentuan teknisnya — memisahkan kode inti algoritma (sangat portabel) dari pembungkus perangkat keras/I/O (spesifik platform); (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan FB_MathFilter berbasis ST murni (100% portabel) dengan blok akses servo eksklusif vendor (perlu adapter). Latihan: identifikasi tiga sumber ketergantungan vendor yang paling sering tersembunyi di dalam kode pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan ulasan perbandingan komersial antar-merek perangkat lunak PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kepatuhan Bab 1 ke arsitektur XML baku.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan label IEC 61131-3:2013 otomatis menjamin impor biner satu-klik antar seluruh merek PLC.</p>

  </details>

  <details>
  <summary><h3>B. Memanfaatkan IEC 61131-10:2019 (PLCopen XML Exchange Format)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan anatomi skema XML standar edisi 1.0 (April 2019) untuk mengekspor dan mengimpor proyek, tipe data, dan seluruh POU secara tepat pada konteks memanfaatkan iec 61131-10.</p>

  <h4>Poin bahasan</h4>
  <p>Anatomi skema XML standar edisi 1.0 (April 2019) untuk mengekspor dan mengimpor proyek, tipe data, dan seluruh POU.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IEC 61131-10:2019 (.xsd); elemen Project; koordinat grafis; AddData untuk ekstensi vendor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (IEC 61131-10:2019 (.xsd)); (2) terapkan ketentuan teknisnya — bagaimana mekanisme AddData memungkinkan metadata spesifik vendor tetap terbawa tanpa merusak validitas skema XML inti; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri hierarki utama dokumen XML PLCopen: fileHeader → contentHeader → types → dataTypes / pous → instances. Latihan: sebutkan dua keuntungan teknis menyimpan ekspor IEC 61131-10:2019 di samping berkas proyek biner asli.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi penulisan parser XML tingkat lanjut dalam bahasa pemrograman eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan solusi konkret bagi masalah diff/merge kontrol versi pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan validasi skema XSD saat mengolah berkas ekspor XML secara otomatis dengan skrip internal.</p>

  </details>

  <details>
  <summary><h3>C. Subset portabel: memilih konstruksi yang didukung hampir semua PADT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan panduan menulis kode netral vendor menggunakan tipe dasar baku, ST standar, dan menghindari fitur eksklusif secara tepat pada konteks subset portabel.</p>

  <h4>Poin bahasan</h4>
  <p>Panduan menulis kode netral vendor menggunakan tipe dasar baku, ST standar, dan menghindari fitur eksklusif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Portable subset: BOOL/INT/DINT/REAL/TIME; ST baku; hindari CFC & pointer liar; tabel kepatuhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Portable subset: BOOL/INT/DINT/REAL/TIME); (2) terapkan ketentuan teknisnya — strategi membungkus fungsi khusus vendor di balik antarmuka FB adapter standar agar inti proyek tetap utuh; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun aturan portabilitas lima poin untuk pustaka kendali pompa perusahaan yang akan dipakai pada dua platform berbeda. Latihan: jelaskan mengapa mengisolasi blok komunikasi/hardware ke dalam lapisan adapter memangkas waktu porting.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dukungan pustaka komunikasi jaringan spesifik vendor (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Memaksimalkan nilai investasi kode perangkat lunak jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ekstensi sintaks satu IDE secara bebas pada blok algoritma bisnis inti sehingga migrasi memaksa penulisan ulang penuh.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi otomatis dan audit statis berbasis berkas XML terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pemanfaatan format terbuka untuk menghasilkan dokumentasi proyek, pemeriksaan aturan penamaan, dan deteksi variabel tak terpakai secara tepat pada konteks dokumentasi otomatis dan audit statis berbasis berkas xml terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan format terbuka untuk menghasilkan dokumentasi proyek, pemeriksaan aturan penamaan, dan deteksi variabel tak terpakai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Static analysis; unused variable check; cross-reference report; automated PDF/HTML doc export.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Static analysis); (2) terapkan ketentuan teknisnya — dampak audit otomatis terhadap penurunan jumlah bug sederhana sebelum pengujian simulasi dimulai; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bagaimana alat pemeriksa statis dapat mendeteksi satu kasus koil ganda di LD dan satu variabel REAL belum diinisialisasi di ST. Latihan: tuliskan empat aturan pemeriksaan otomatis paling bernilai bagi tim kendali industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan alat CI/CD enterprise penuh di luar domain kontrol.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke praktik pengujian dan verifikasi pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan peninjauan visual manual semata pada ribuan baris proyek untuk menangkap ketidakkonsistenan penamaan.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan menuju IEC 61131-3:2025 dan kesiapan masa depan aset kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan menyiapkan basis kode hari ini agar mulus beralih ke Edisi 4 (2025) yang menghapus IL sepenuhnya secara tepat pada konteks peta jalan menuju iec 61131-3.</p>

  <h4>Poin bahasan</h4>
  <p>Menyiapkan basis kode hari ini agar mulus beralih ke Edisi 4 (2025) yang menghapus IL sepenuhnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>IEC 61131-3:2025; penghapusan IL; penguatan pemrograman modern dan konsistensi tipe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (IEC 61131-3:2025); (2) terapkan ketentuan teknisnya — langkah bertahap mengaudit proyek warisan dan menjadwalkan migrasi modul berisiko tertinggi terlebih dahulu; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S4] (IEC 61131-3:2025).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun rencana transisi tiga fase: (1) hentikan penulisan IL baru, (2) dokumentasikan ekspor XML proyek, (3) migrasikan modul IL kritis ke ST. Latihan: buat daftar periksa kesiapan migrasi singkat untuk satu lini pabrik eksisting.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanggal rilis perangkat keras kontroler spesifik dari pabrik mana pun.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan membuka pengujian lintas bahasa di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda seluruh pembaruan standar hingga dukungan perangkat lunak pabrik benar-benar dihentikan (end-of-life).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengujian, Simulasi, Komisioning, dan Verifikasi Kode Lintas Bahasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik sistematis memverifikasi kebenaran logika multi-bahasa sebelum dan sesudah dihubungkan ke mesin fisik. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Pengujian unit POU (FC/FB) terisolasi dengan harness ST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan membangun blok pengujian sederhana yang menyuntikkan skenario masukan dan membandingkan keluaran terhadap nilai harapan secara tepat pada konteks pengujian unit pou (fc/fb) terisolasi dengan harness st.</p>

  <h4>Poin bahasan</h4>
  <p>Membangun blok pengujian sederhana yang menyuntikkan skenario masukan dan membandingkan keluaran terhadap nilai harapan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Test harness; assert boolean; boundary value testing; nominal, ekstrem, dan error case.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Test harness); (2) terapkan ketentuan teknisnya — alasan mengapa pengujian unit paling efektif dilakukan pada Function murni dan Function Block terenkapsulasi; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis logika uji 3 kasus untuk memverifikasi FB_Clamp (input di bawah minimum, di dalam rentang, dan di atas maksimum). Latihan: rancang lima kasus uji untuk FB_Motor guna memverifikasi transisi Start, Stop, dan Trip beban lebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka uji unit perangkat lunak desktop komersial yang tidak berjalan di PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan manfaat lapisan abstraksi I/O Bab 13 dan struktur PLCopen Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menguji seluruh mesin terpadu di lantai pabrik tanpa memverifikasi logika tiap FB dasar secara terpisah.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi perangkat lunak (SIL) dan emulasi proses sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan memanfaatkan simulator bawaan PADT untuk menjalankan kode kontrol tanpa panel fisik menggunakan model respons aktuator tiruan secara tepat pada konteks simulasi perangkat lunak (sil) dan emulasi proses sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Memanfaatkan simulator bawaan PADT untuk menjalankan kode kontrol tanpa panel fisik menggunakan model respons aktuator tiruan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Software-in-the-Loop (SIL); plant stub model; loop balik umpan sensor virtual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Software-in-the-Loop (SIL)); (2) terapkan ketentuan teknisnya — bagaimana model tiruan sederhana (misalnya katup terbuka → sensor batas aktif 1,5 detik kemudian) memungkinkan uji penuh SFC; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buat stub ST 5 baris yang mensimulasikan pengisian tangki berdasarkan status pompa aktif dan laju alir konstan. Latihan: tentukan tiga kesalahan urutan SFC yang bisa tertangkap di simulasi laptop sebelum pengiriman mesin ke pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi fisika 3D digital twin tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Memangkas waktu komisioning lapangan dan mengurangi risiko kerusakan mekanis awal.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menekan tombol force secara manual tanpa membuat model respons sederhana sehingga skenario timeout tidak teruji nyata.</p>

  </details>

  <details>
  <summary><h3>C. Factory Acceptance Test (FAT) dan Site Acceptance Test (SAT) multi-bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan prosedur uji terstruktur yang memvalidasi fungsi LD, FBD, ST, dan SFC terhadap dokumen spesifikasi awal (FDS) secara tepat pada konteks factory acceptance test (fat) dan site acceptance test (sat) multi-bahasa.</p>

  <h4>Poin bahasan</h4>
  <p>Prosedur uji terstruktur yang memvalidasi fungsi LD, FBD, ST, dan SFC terhadap dokumen spesifikasi awal (FDS).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FAT checklist; SAT checklist; I/O loop check; uji skenario gangguan daya dan darurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (FAT checklist); (2) terapkan ketentuan teknisnya — pentingnya melibatkan perwakilan operator/teknisi pemeliharaan selama FAT agar keterbacaan diagnostik turut diuji; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun empat poin skenario uji FAT untuk mesin pengemasan: mode auto, jeda manual, putus daya saat berjalan, dan trip sensor. Latihan: bedakan minimal dua hal yang hanya dapat diverifikasi saat SAT dibandingkan saat FAT.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek kontrak komersial atau denda keterlambatan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus rekayasa aplikasi yang diperkenalkan sejak Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandatangani berita acara FAT hanya setelah uji siklus normal satu kali tanpa menguji mode pemulihan dan alarm.</p>

  </details>

  <details>
  <summary><h3>D. Teknik debugging daring yang aman saat mesin sedang beroperasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan penggunaan breakpoint (hanya simulasi/stop), trigger trace, dan bahaya memaksa sinyal (forcing) pada mesin aktif secara tepat pada konteks teknik debugging daring yang aman saat mesin sedang beroperasi.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan breakpoint (hanya simulasi/stop), trigger trace, dan bahaya memaksa sinyal (forcing) pada mesin aktif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Online trace/oscilloscope; watch list; bahaya force permanen; audit pelepasan force.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Online trace/oscilloscope); (2) terapkan ketentuan teknisnya — aturan ketat mengapa breakpoint pada PLC produksi aktif dapat menghentikan keluaran dan merusak produk atau mesin; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan fitur online trace untuk merekam perubahan cepat sinyal Task_Fast (2 ms) selama 200 ms tanpa menghentikan CPU. Latihan: tuliskan prosedur keselamatan tiga langkah sebelum dan sesudah melakukan forcing sinyal I/O saat komisioning.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alat penganalisis logika perangkat keras berkecepatan gigahertz.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keselamatan operasional ketika menginvestigasi perilaku Task cepat Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal force aktif tertinggal di PLC setelah shift komisioning selesai tanpa dicatat atau dilepas.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi serah terima: matriks tag, diagram POU, dan panduan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan daftar artefak rekayasa yang wajib diserahkan bersama kode sumber agar tim pabrik mandiri memelihara sistem secara tepat pada konteks dokumentasi serah terima.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar artefak rekayasa yang wajib diserahkan bersama kode sumber agar tim pabrik mandiri memelihara sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tag list (I/O + retentif); peta panggilan POU & Task; tabel kode error; salinan ekspor IEC 61131-10:2019.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Tag list (I/O + retentif)); (2) terapkan ketentuan teknisnya — mengapa proyek yang sangat rapi secara teknis tetap gagal dirawat jika panduan gangguan tidak mencerminkan kode revisi terakhir; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S9] (PLCopen 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buat struktur daftar isi dokumen serah terima satu halaman untuk lini mesin pengemasan hibrida. Latihan: tentukan tiga item dokumentasi yang wajib diperbarui setiap kali ada perubahan parameter Task atau penambahan kode alarm baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan brosur pemasaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan menyiapkan integrasi seluruh materi dalam Studi Kasus Terpadu Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan kode PLC final tanpa menyertakan komentar bahasa, daftar kode error, dan peta Task yang berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Arsitektur Kontrol Mesin Pengemasan Hibrida Multi-Bahasa</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep buku ke dalam satu rancangan kontrol utuh dari spesifikasi kebutuhan hingga verifikasi waktu nyata. Seluruh uraian berada dalam koridor Batas Cakupan Buku 16 (Bidang Teknik Mesin, Cabang Kontrol Mekatronika dan Robotika, Rumpun PLC, SCADA, dan Otomasi Pabrik) dan mengacu pada IEC 61131-3:2013 serta IEC 61131-10:2019.</p>

  <details>
  <summary><h3>A. Spesifikasi kebutuhan fungsional, daftar I/O, dan memori retentif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pendefinisian mesin pengemasan otomatis (pemilah, penyegel pemanas, penggerak cepat, 40 resep produksi) secara tepat pada konteks spesifikasi kebutuhan fungsional, daftar i/o, dan memori retentif.</p>

  <h4>Poin bahasan</h4>
  <p>Pendefinisian mesin pengemasan otomatis (pemilah, penyegel pemanas, penggerak cepat, 40 resep produksi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>64 DI + 16 AI 16-bit = 40 B input; 48 DO + 8 AO 16-bit = 22 B output; 40 resep × 32 B + 16 counter × 4 B = 1.344 B retentif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (64 DI + 16 AI 16-bit = 40 B input); (2) terapkan ketentuan teknisnya — penghitungan menyeluruh kebutuhan memori data: 40 + 22 + 6.144 (instance FB) + 1.344 (retentif) = 7.550 B total data inti; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkum tabel anggaran I/O dan memori mesin pengemasan dengan alokasi cadangan pengembangan 25% di atas 7.550 B. Latihan: hitung ulang total memori data inti apabila kapasitas resep diperluas dari 40 menjadi 60 catatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambar mekanik CAD atau perhitungan daya listrik motor utama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh angka memori dari Bab 3, Bab 4, dan Bab 5 menjadi satu spesifikasi konsisten.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang kapasitas memori retentif pas-pasan tanpa menyisakan ruang untuk penambahan counter atau parameter baru.</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi Task dan pemilihan bahasa per modul kontrol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan penugasan ketiga Task periodik dan latar belakang ke empat bahasa aktif IEC 61131-3:2013 secara tepat pada konteks dekomposisi task dan pemilihan bahasa per modul kontrol.</p>

  <h4>Poin bahasan</h4>
  <p>Penugasan ketiga Task periodik dan latar belakang ke empat bahasa aktif IEC 61131-3:2013.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Task_Fast_Motion_LD (2,0 ms, P1, LD); Task_PID_FBD (10,0 ms, P2, FBD); Task_Seq_SFC_ST (50,0 ms, P3, SFC+ST).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Task_Fast_Motion_LD (2); (2) terapkan ketentuan teknisnya — alasan teknis penempatan interlock cepat di LD, 6 loop PID pemanas/tekanan di FBD, serta orkestrasi 12 motor & resep di SFC+ST; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sajikan tabel alokasi: tiap Task mencatat periode, prioritas, bahasa utama, dan daftar Program yang diikat via WITH. Latihan: justifikasi secara singkat mengapa modul validasi 40 resep ditempatkan pada Task 50 ms dan bukan Task 2 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan merek PLC komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip arsitektur hibrida Bab 13 dan penjadwalan Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan seluruh 3 Task ke satu siklus serial 9,10 ms sehingga akurasi waktu gerak cepat memburuk lebih dari empat kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Rancangan antarmuka POU, abstraksi I/O, dan isolasi lapisan keselamatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan pembentukan PRG_IO_Read/Write, 12 instance FB_Motor (64 B), 6 instance FB_PID (128 B), dan 1 SFC master (512 B) secara tepat pada konteks rancangan antarmuka pou, abstraksi i/o, dan isolasi lapisan keselamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Pembentukan PRG_IO_Read/Write, 12 instance FB_Motor (64 B), 6 instance FB_PID (128 B), dan 1 SFC master (512 B).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total instance FB = 768 + 768 + 512 + 4.096 (array) = 6.144 B; single-writer handshake antar-Task.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Total instance FB = 768 + 768 + 512 + 4.); (2) terapkan ketentuan teknisnya — memastikan tidak ada alamat keras %I/%Q yang bocor ke blok algoritma serta menjaga batas tegas terhadap E-Stop eksternal; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan diagram keterkaitan antar-POU yang memperlihatkan arah aliran data dari PRG_IO_Read menuju ketiga Task dan kembali ke PRG_IO_Write. Latihan: tentukan mekanisme handshake aman agar pergantian resep oleh operator tidak mengganggu siklus penyegelan aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendesain rangkaian keselamatan keras PL/SIL atau E-Stop (milik Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pola desain POU Bab 5, abstraksi Bab 13, dan perlindungan data Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan Task_Seq menulis langsung ke variabel perintah gerak cepat tanpa melalui buffer sinkronisasi.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi anggaran waktu nyata (RMA, WCRT) dan margin keamanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan rekonsiliasi penuh utilisasi periodik, batas Liu–Layland, WCRT eksak, dan alokasi tugas latar belakang secara tepat pada konteks verifikasi anggaran waktu nyata (rma, wcrt) dan margin keamanan.</p>

  <h4>Poin bahasan</h4>
  <p>Rekonsiliasi penuh utilisasi periodik, batas Liu–Layland, WCRT eksak, dan alokasi tugas latar belakang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U_total = 50,3% (U_LL = 77,98%, headroom 27,68%); +1,5% latar = 51,8%; WCRT = 0,42 / 2,49 / 12,64 ms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (U_total = 50); (2) terapkan ketentuan teknisnya — konfirmasi seluruh nilai WCRT jauh di bawah tenggat masing-masing (0,42 ≤ 2,0; 2,49 ≤ 10,0; 12,64 ≤ 50,0 ms) dengan watchdog terukur; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S3] (IEC 61131-3:2013); [S8] (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun tabel verifikasi akhir yang membandingkan WCET, WCRT, periode, utilisasi, dan status LULUS untuk setiap Task. Latihan: tetapkan nilai peringatan degradasi beban (80% dari periode) untuk ketiga Task pada layar diagnostik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaminan determinisme jaringan eksternal antar-mesin (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan utuh perhitungan matematis Bab 16 pada kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penambahan beban tugas latar belakang 1,5% atau tidak menghitung interferensi Task_Fast terhadap Task_Seq.</p>

  </details>

  <details>
  <summary><h3>E. Rencana uji FAT/SAT, ekspor IEC 61131-10:2019, dan peta belajar lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mempraktikkan ringkasan langkah verifikasi akhir, pengarsipan format XML terbuka, serta jembatan ke buku berikutnya dalam rumpun secara tepat pada konteks rencana uji fat/sat, ekspor iec 61131-10.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan langkah verifikasi akhir, pengarsipan format XML terbuka, serta jembatan ke buku berikutnya dalam rumpun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Equivalence test, FAT/SAT, ekspor .xml IEC 61131-10:2019, transisi ke Buku 17, Buku 18, Buku 20, dan Buku 22.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi parameter atau elemen kunci terkait (Equivalence test); (2) terapkan ketentuan teknisnya — menegaskan kesiapan produksi proyek sekaligus memetakan jalur pengembangan kompetensi pembaca setelah menguasai Buku 16; (3) verifikasi hasil terhadap batasan waktu nyata, tipe data, dan keterbacaan tim pemeliharaan. Rujukan: [S5] (IEC 61131-10:2019); [S3] (IEC 61131-3:2013).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun daftar periksa serah terima akhir 5 butir yang mencakup uji RMA, pelepasan force, validasi resep, ekspor XML, dan pelatihan operator. Latihan: pilih satu modul dalam studi kasus ini dan uraikan bagaimana modul tersebut dapat diperluas dengan instruksi data lanjutan di Buku 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang instruksi aritmatika mendalam (Buku 17) atau jaringan komunikasi pabrik (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 16 dan menjembatani pembaca menuju Buku 17 (Kontrol Mekatronika dan Robotika).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek tanpa arsip ekspor XML terbuka dan tanpa dokumen panduan pemulihan gangguan bagi shift malam.</p>

  </details>

</details>

<h3>Daftar Pustaka dan Sumber Rujukan</h3>
<ul>
  <li><strong>[S1]</strong> IEC 61131-1:2003, <em>Programmable controllers — Part 1: General information</em>, International Electrotechnical Commission (IEC).</li>
  <li><strong>[S2]</strong> IEC 61131-2:2017, <em>Programmable controllers — Part 2: Equipment requirements and tests</em>, International Electrotechnical Commission (IEC).</li>
  <li><strong>[S3]</strong> IEC 61131-3:2013, <em>Programmable controllers — Part 3: Programming languages</em> (Edition 3.0), International Electrotechnical Commission (IEC).</li>
  <li><strong>[S4]</strong> IEC 61131-3:2025, <em>Programmable controllers — Part 3: Programming languages</em> (Edition 4.0 — rujukan penghapusan IL), International Electrotechnical Commission (IEC).</li>
  <li><strong>[S5]</strong> IEC 61131-10:2019, <em>Programmable controllers — Part 10: PLC open XML exchange format</em> (Edition 1.0), International Electrotechnical Commission (IEC).</li>
  <li><strong>[S6]</strong> ISO 13849-1:2023, <em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em> (batas demarkasi non-safety vs safety).</li>
  <li><strong>[S7]</strong> IEC 61511:2016, <em>Functional safety — Safety instrumented systems for the process industry sector</em> (batas demarkasi sistem keselamatan proses).</li>
  <li><strong>[S8]</strong> John, K.-H. &amp; Tiegelkamp, M. (2010), <em>IEC 61131-3: Programming Industrial Automation Systems</em> (2nd ed.), Springer.</li>
  <li><strong>[S9]</strong> PLCopen (2016), <em>PLCopen Coding Guidelines v1.0</em>, PLCopen Organization.</li>
  <li><strong>[S10]</strong> IEC 61131-4:2004, <em>Programmable controllers — Part 4: User guidelines</em>, International Electrotechnical Commission (IEC).</li>
</ul>
