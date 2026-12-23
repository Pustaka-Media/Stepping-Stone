<h1>Robot yang Belajar: Pengantar Kecerdasan Buatan untuk Robotika</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun Robotika dan Sistem Robot Cerdas | Buku 35.</p>

<p><strong>Batas Cakupan:</strong> Pengantar terapan kecerdasan buatan untuk robotika fisik pada siklus persepsi, perencanaan, pengambilan keputusan, pembelajaran, dan integrasi perangkat lunak: lanskap otonomi dan anggaran latensi real-time; arsitektur kognitif serta representasi keadaan; peta okupansi dan ruang konfigurasi (C-space); pencarian graf klasik (BFS, DFS, Dijkstra, A*, Weighted A*); perencanaan gerak berbasis sampel (PRM, RRT, RRT*); medan potensial buatan dan penghindaran rintangan lokal (Dynamic Window Approach); pengantar persepsi visual, kalibrasi kamera, deteksi objek, serta visual servoing (IBVS/PBVS); pembelajaran penguatan (MDP, Q-learning, SARSA, tantangan sim-to-real); perencanaan tugas dan behavior tree; integrasi perangkat lunak ROS 2 (node, topik, layanan, aksi, TF2, navigasi dasar); validasi simulasi, metrik kinerja, etika serta keselamatan operasional dasar, dan peta jalan belajar lanjutan. TIDAK membahas teori mendalam pembelajaran mesin atau perancangan arsitektur jaringan saraf dalam (milik Bidang 08 Ilmu Komputer), TIDAK membahas desain mekanisme keselamatan kolaboratif cobot ISO 10218 dan ISO/TS 15066 (milik Buku 34), TIDAK membahas desain end-effector, sel robot, dan integrasi mekanis lini pabrik (milik Buku 36), serta tidak membahas pemrograman PLC dan SCADA lantai pabrik (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>

<h2>Daftar Bab Buku 35</h2>

<details>
<summary><h2>Bab 1: Lanskap Kecerdasan Buatan dalam Robotika dan Batas Cakupan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran kecerdasan buatan pada siklus persepsi, perencanaan, dan kendali robotika, sekaligus menetapkan batas cakupan terhadap buku keselamatan cobot, integrasi sel pabrik, serta pembelajaran mesin mendalam di bidang Ilmu Komputer.</p>
  <details>
  <summary><h3>A. Evolusi dari Otomasi Deterministik ke Otonomi Terarah</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan karakter tugas robot industri tetap dengan robot otonom berbasis penalaran dan pembelajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan otomasi berulang deterministik dari sistem robotika otonom berdasarkan ketidakpastian lingkungan, tingkat persepsi, dan fleksibilitas pengambilan keputusan.</p>
  <h4>Poin bahasan</h4><p>Robot industri klasik beroperasi pada ruang kerja terstruktur dengan posisi benda tetap; robot otonom menghadapi variasi pencahayaan, objek berpindah, serta rintangan dinamis; taksonomi tingkat otonomi dari teleoperasi hingga eksekusi tugas berbasis sasaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Otonomi robotika adalah kemampuan sistem fisik mengeksekusi siklus sense-plan-act secara mandiri dalam batas keselamatan; lingkungan terstruktur memiliki variasi keadaan terbatas, sedangkan lingkungan semi-terstruktur memuat ketidakpastian geometris maupun dinamis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan klasifikasi tugas: (1) identifikasi sumber ketidakpastian (pose objek, geometri ruang, gangguan dinamis); (2) petakan kebutuhan sensor (enkoder saja, LiDAR 2D, kamera RGB-D); (3) pilih lapisan kendali minimum yang memadai tanpa menambah kompleksitas pembelajaran yang tidak perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan pengelasan bodi mobil pada jig terkunci cukup memakai pemrograman titik-ajar (teach pendant). Sebaliknya, robot pengiriman di lorong rumah sakit memerlukan LiDAR, peta okupansi, dan perencana gerak dinamis agar aman melewati manusia yang melintas. Latihan: klasifikasikan lima kasus pabrik ke dalam kategori deterministik, reaktif, atau otonom adaptif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC dan SCADA untuk lini produksi maupun analisis biaya investasi otomasi sel pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh bab selanjutnya, khususnya perbandingan arsitektur pada Bab 2 dan Bab 3. Sumber: (Siegwart et al., 2011; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jaringan saraf dalam untuk tugas yang sebenarnya dapat diselesaikan secara lebih deterministik dan mudah diaudit dengan sensor jarak serta logika status sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Siklus Persepsi, Penalaran, Perencanaan, dan Aksi</h3></summary>
  <p><strong>Catatan:</strong> Dekomposisi fungsional sistem robot cerdas menjadi modul modular yang saling berkomunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram alir fungsional sense-plan-act dan menentukan kontrak data antarmodul persepsi, estimasi status, perencanaan, dan aktuasi.</p>
  <h4>Poin bahasan</h4><p>Aliran data dari sensor mentah ke representasi fitur; modul lokalisasi dan pemetaan; modul pembuat keputusan tingkat tugas dan perencana jalur; modul pengendali gerak tingkat rendah yang mengirim perintah kecepatan atau torsi ke aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>State vector x(t) merangkum posisi, orientasi, dan kecepatan robot pada waktu t (satuan m, rad, m/s, rad/s); command u(t) menyatakan sinyal kendali menuju aktuator; latensi end-to-end L adalah jeda waktu dari akuisisi sensor hingga perubahan keluaran aktuator (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan perancangan antarmuka modul: (1) definisikan tipe pesan dan kerangka koordinat setiap keluaran sensor; (2) tetapkan frekuensi pembaruan minimal tiap lapisan (persepsi lambat 10-30 Hz, pengendali lokal cepat 50-500 Hz); (3) pisahkan logika keselamatan perangkat keras dari modul AI probabilistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada robot mobile gudang, kamera RGB-D mengirim citra pada 30 Hz ke detektor objek, sementara kendali motor diferensial berjalan pada 100 Hz memakai umpan balik enkoder roda. Latihan: susun tabel kontrak data (nama topik, frekuensi, satuan, dan kerangka koordinat) untuk robot pemetik kotak di meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan rangkaian elektronik pengkondisi sinyal sensor atau pengemudi motor daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan anggaran latensi pada Bab 1C serta implementasi graf komunikasi pada Bab 16. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh modul persepsi, perencanaan global, dan kendali motor berjalan dalam satu utas tunggal yang sama sehingga proses deteksi gambar memblokir pengiriman perintah pengereman.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Latensi dan Frekuensi Lingkar Kendali Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan waktu tanggap total dari akuisisi sensor hingga perintah aktuator pada sistem robotika berbasis AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran latensi total siklus persepsi-perencanaan-aksi dan memverifikasi frekuensi maksimum lingkar kendali sistem robot cerdas.</p>
  <h4>Poin bahasan</h4><p>Komponen tunda akuisisi kamera, waktu inferensi model AI, waktu komputasi perencana jalur, waktu hitung kendali gerak, dan latensi komunikasi antarproses; perbedaan kebutuhan real-time lunak dan keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi total T_total (ms) adalah jumlah waktu seluruh tahap serial pada satu siklus kendali; frekuensi maksimum lingkar f_max = 1000 / T_total (Hz); jitter menyatakan simpangan waktu antar-siklus yang harus dibatasi agar kendali tetap stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_total = t_cam + t_inf + t_plan + t_ctrl + t_comm (ms). Frekuensi maksimum: f_max = 1000 / T_total (Hz). Prosedur: ukur persentil ke-95 dan ke-99 setiap tahap di perangkat target, bukan hanya rata-rata laptop pengembang.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui t_cam = 16,7 ms, t_inf = 25,0 ms, t_plan = 12,0 ms, t_ctrl = 2,3 ms, dan t_comm = 4,0 ms. Diperoleh T_total = 16,7 + 25,0 + 12,0 + 2,3 + 4,0 = 60,0 ms, sehingga f_max = 1000 / 60,0 = 16,67 Hz. Latihan: hitung ulang f_max apabila inferensi dipercepat dari 25,0 ms menjadi 10,0 ms melalui kuantisasi model.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan kernel Linux PREEMPT_RT tingkat lanjut atau perancangan RTOS mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan resolusi kamera dan kecepatan komputasi pada Bab 9, Bab 12, dan Bab 18. Sumber: (Corke et al., 2023; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji rata-rata waktu inferensi tanpa memperhitungkan lonjakan waktu (tail latency) saat CPU terbebani logging data atau komunikasi jaringan.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian Sensor, Model, dan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi sumber ketidakpastian utama yang membuat pendekatan robotika berbasis AI bersifat probabilistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis ketidakpastian pada pembacaan sensor, kinematika aktuator, serta dinamika lingkungan dan memilih strategi mitigasi tingkat pengantar.</p>
  <h4>Poin bahasan</h4><p>Derau acak versus bias sistematis pada sensor jarak dan kamera; selip roda pada odometri; oklusi parsial objek; ketidakpastian tindakan akibat gesekan lantai dan variasi beban; strategi margin pengaman geometris dan filter temporal.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias sistematis adalah pergeseran konstan yang dapat dikalibrasi; derau acak adalah fluktuasi yang dimodelkan secara statistik; oklusi adalah kondisi sebagian atau seluruh objek sasaran tertutup benda lain dari sudut pandang sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi tiga lapis: (1) kalibrasi instrumen untuk memangkas bias sistematis; (2) perataan temporal atau filter konsensus untuk menekan derau sesaat; (3) penambahan margin pengaman spasial (d_safety) pada ruang konfigurasi agar kesalahan estimasi tidak berujung tabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kamera kedalaman memunculkan pantulan palsu pada permukaan kaca sehingga robot membaca dinding kosong. Dengan menggabungkan LiDAR 2D dan kamera serta menambah ambang kepercayaan deteksi di atas 0,6, risiko tabrakan berkurang tajam. Latihan: identifikasi tiga sumber ketidakpastian pada robot lengan penyortir botol bening.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap filter Kalman diperluas (EKF) dan lokalisasi partikel (AMCL) diserahkan ke buku lokalisasi mobile robot tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat probabilistik sensor dengan inflasi rintangan C-space pada Bab 4C dan validasi sim-to-real pada Bab 19A. Sumber: (Siegwart et al., 2011; Choset et al., 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan koordinat keluaran detektor objek atau odometri roda selalu tepat tanpa memperhitungkan galat kalibrasi dan derau.</p>
  </details>
  <details>
  <summary><h3>E. Peta Cakupan Buku terhadap Keselamatan, Sel Robot, dan Ilmu Komputer</h3></summary>
  <p><strong>Catatan:</strong> Penegasan batas kompetensi buku agar tidak tumpang tindih dengan volume tetangga di bidang Teknik Mesin maupun Ilmu Komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas materi buku ini terhadap standar keselamatan cobot, rekayasa end-effector sel pabrik, serta teori deep learning mendalam.</p>
  <h4>Poin bahasan</h4><p>Pemisahan fokus pada algoritma kecerdasan robotika tingkat pengantar dan integrasi ROS 2; rujukan silang ke Buku 34 untuk cobot dan standar keselamatan mesin; rujukan ke Buku 36 untuk gripper dan offline programming; rujukan ke Bidang 08 untuk arsitektur deep learning dan teori optimasi stokastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan akademik adalah pembagian tegas domain kajian antar-volume agar pembaca memahami prasyarat, kedalaman matematis, dan standar acuan yang dibahas pada buku ini versus buku rujukan terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan sumber belajar: (1) jika fokus pada ISO 10218-1:2025, PFL, atau SSM, rujuk Buku 34; (2) jika fokus pada perancangan gripper mekanik, TCP, atau siklus sel pabrik, rujuk Buku 36; (3) jika fokus pada derivasi backpropagation, transformer, atau arsitektur GPU, rujuk Bidang 08 Ilmu Komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat merancang sel cobot yang memilih barang acak dengan kamera, Buku 35 membantu merancang deteksi objek, titik genggam, dan simpul ROS 2, sedangkan analisis gaya tumbukan biomekanis tetap harus mengikuti prosedur penilaian risiko di Buku 34. Latihan: petakan empat kebutuhan proyek robot pemilah paket ke volume rujukan yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Bab ini hanya berfungsi sebagai peta orientasi; tidak menurunkan standar keselamatan atau rumus mekanika gripper.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebagai kerangka navigasi menuju Bab 2 (Finite State Machine dan Behavior Trees). Sumber: (Lynch &amp; Park, 2017; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menganggap keberhasilan simulasi perangkat lunak AI di buku ini otomatis memenuhi syarat keselamatan operasi manusia-robot di lantai pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Kendali Robot: Finite State Machine (FSM) dan Behavior Trees</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menstrukturkan perilaku diskret robot menggunakan mesin status hingga dan pohon perilaku modular agar mudah diuji, dirawat, dan diperluas.</p>
  <details>
  <summary><h3>A. Konsep Finite State Machine (FSM) pada Tugas Robotika</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan alur kerja robot menggunakan himpunan status terbatas, peristiwa pemicu, dan aturan transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang model Finite State Machine deterministik untuk mengendalikan urutan tugas robot mobile atau manipulator sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan status, alfabet peristiwa, fungsi transisi, status awal, dan status terminal; perbedaan mesin Moore (keluaran bergantung status) dan mesin Mealy (keluaran bergantung status serta masukan); implementasi status aman (fault/recovery).</p>
  <h4>Definisi &amp; notasi</h4><p>FSM dinyatakan sebagai tupel lima elemen (S, Sigma, delta, s_0, F) dengan S himpunan status hingga, Sigma himpunan peristiwa masukan, delta: S x Sigma -&gt; S fungsi transisi, s_0 status awal, dan F himpunan status akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan FSM: (1) daftar seluruh fase operasi utama (mis. IDLE, NAVIGATE, ALIGN, GRASP, ERROR); (2) definisikan peristiwa masuk/keluar yang saling lepas; (3) buat matriks transisi untuk memastikan tidak ada status buntu atau kondisi tidak tertangani; (4) tambahkan timeout pada setiap status gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengantar barang memakai status IDLE -&gt; NAVIGATING -&gt; WAITING_UNLOAD -&gt; RETURNING -&gt; IDLE, ditambah transisi darurat ke EMERGENCY_STOP dari status mana pun saat tombol henti ditekan. Latihan: buat tabel transisi untuk robot pengisi daya otomatis yang mencari stasiun dock saat baterai turun di bawah 20 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman PLC ladder logic atau Sequential Function Chart (SFC) industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembanding langsung terhadap struktur hierarkis pada Bab 2B dan Behavior Trees pada Bab 2C. Sumber: (Siegwart et al., 2011; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan banyak status baru tanpa memeriksa seluruh kombinasi transisi sehingga memunculkan ledakan status (state explosion) dan status terkunci (deadlock).</p>
  </details>
  <details>
  <summary><h3>B. Hierarchical Finite State Machine (HFSM) dan Keterbatasan Transisi</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan status menjadi super-status bertingkat untuk mereduksi kerumitan diagram transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan FSM besar menjadi struktur HFSM bertingkat serta mengidentifikasi batas skalabilitasnya pada perilaku robot yang kompleks.</p>
  <h4>Poin bahasan</h4><p>Konsep super-state dan sub-state; pewarisan transisi bersama seperti pembatalan misi dan pemulihan kesalahan; masalah keterikatan antar-status ketika perilaku baru disisipkan ke diagram yang sudah padat.</p>
  <h4>Definisi &amp; notasi</h4><p>HFSM adalah perluasan FSM di mana satu status induk dapat memuat FSM anak di dalamnya; transisi global pada induk berlaku serentak untuk seluruh status anak sehingga mengurangi garis transisi berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis kompleksitas transisi: pada FSM datar dengan N status yang terhubung penuh, jumlah potensi transisi mencapai N(N - 1). Dengan mengelompokkan menjadi K modul berukuran N/K, transisi internal berkurang tajam dan logika pembatalan cukup dipasang di tingkat super-state.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 4 sub-status manipulasi (Approach, PreGrasp, CloseGripper, Lift) dikelompokkan dalam super-state PICK_OBJECT, satu peristiwa ObjectSlipped dapat mengarahkan seluruh sub-status kembali ke pemulihan tanpa menggambar empat panah terpisah. Latihan: kelompokkan 9 status robot inspeksi menjadi 3 super-state.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas verifikasi formal temporal logic (LTL/CTL) untuk pembuktian model HFSM.</p>
  <h4>Keterkaitan</h4><p>Menjembatani FSM datar (Bab 2A) dengan alasan beralih ke Behavior Trees pada Bab 2C. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk transisi lintas-hierarki dari sub-status dalam satu super-state langsung ke sub-status super-state lain yang merusak modularitas.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Dasar Behavior Trees: Sequence, Fallback, dan Status Tick</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur pohon perilaku modular berbasis sinyal tick berkala dan tiga nilai kembalian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja simpul kendali Sequence, Fallback (Selector), serta nilai kembalian Success, Failure, dan Running pada Behavior Tree.</p>
  <h4>Poin bahasan</h4><p>Sinyal tick dari root ke daun; semantik Sequence (berjalan berurutan hingga satu gagal); semantik Fallback (mencoba alternatif hingga satu berhasil); perbedaan simpul kondisi (Condition) dan aksi (Action); keuntungan modularitas dan keterbacaan ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Behavior Tree (BT) adalah pohon berarah yang dievaluasi melalui sinyal tick berulang; setiap simpul mengembalikan tepat satu status dari himpunan {SUCCESS, FAILURE, RUNNING}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan evaluasi: (1) Sequence mengembalikan FAILURE segera saat anak pertama gagal, RUNNING saat anak sedang berjalan, dan SUCCESS hanya jika semua anak sukses; (2) Fallback mengembalikan SUCCESS segera saat anak pertama sukses, RUNNING saat sedang berjalan, dan FAILURE hanya jika semua anak gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Cabang Fallback 'Masuk Ruangan' mencoba simpul kondisi 'Pintu Terbuka?', bila FAILURE berpindah ke Sequence 'Buka Pintu' (dekati gagang, putar, dorong) lalu masuk. Latihan: susun pohon BT lima simpul agar robot memeriksa daya baterai sebelum menerima tugas navigasi baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintaks XML spesifik pustaka komersial atau plugin C++ tingkat lanjut pada BehaviorTree.CPP.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara luas dalam Nav2 ROS 2 yang dibahas kembali pada Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menulis simpul Action yang melakukan pemblokiran lama di dalam satu tick sehingga mencegah pohon merespons kondisi darurat pada cabang berprioritas tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Decorator dan Parallel Node pada Behavior Trees untuk Reaktivitas</h3></summary>
  <p><strong>Catatan:</strong> Modifikasi alur eksekusi pohon perilaku menggunakan pembatas percobaan ulang, pembalik logika, dan eksekusi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan simpul Decorator (Inverter, Retry, Timeout) dan Parallel untuk menambahkan toleransi kesalahan serta pemantauan paralel pada robot.</p>
  <h4>Poin bahasan</h4><p>Decorator sebagai simpul satu-anak pengubah status kembalian; penggunaan RetryUntilSuccessful untuk pemulihan lunak; pembatasan waktu dengan Timeout; Parallel node untuk menjalankan pemantauan baterai atau rintangan bersamaan dengan navigasi utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Decorator adalah simpul kontrol tunggal yang membungkus satu anak guna memodifikasi aturan tick atau keluaran statusnya; Parallel node memberi tick pada beberapa anak sekaligus dan menentukan status akhir berdasarkan ambang sukses M dari N anak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penambahan ketahanan misi: (1) bungkus aksi yang rentan gagal sesaat (mis. deteksi tag fiducial) dengan Retry N = 3; (2) bungkus navigasi dengan Timeout sesuai jarak maksimum; (3) gunakan Inverter pada kondisi agar alur terbaca positif; (4) pisahkan cabang pemantau keselamatan pada Parallel atau ReactiveFallback.</p>
  <h4>Contoh &amp; latihan</h4><p>Aksi 'Panggil Service Docking' dibungkus Retry(3) di dalam Timeout(15 s). Jika docking tetap gagal, Fallback induk menjalankan prosedur RECOVERY berupa mundur 0,5 m dan memindai ulang marker. Latihan: rancang sub-pohon BT untuk membatalkan navigasi saat baterai turun di bawah 15 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan multi-threading perangkat lunak di dalam mesin eksekutor BT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar BT (Bab 2C) sebelum membandingkan pendekatan reaktif murni pada Bab 3. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memakai Retry tak terbatas pada kegagalan perangkat keras permanen (mis. kabel sensor terputus) sehingga robot terus berulang tanpa pernah masuk ke status gagal aman.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Praktis FSM vs Behavior Trees untuk Pemeliharaan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Kriteria rekayasa untuk memilih antara FSM sederhana dan Behavior Tree pada proyek robotika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan dan kelemahan FSM dibanding BT dari aspek keterbacaan, modularitas, kemudahan pengujian unit, dan biaya pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Reaktivitas bawaan BT melalui evaluasi tick ulang; kemudahan menyisipkan sub-pohon baru tanpa mengubah simpul lama; keunggulan FSM pada tugas sekuensial ketat dan sedikit status; risiko ketidaksinkronan memori status pada BT non-reaktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Modularitas arsitektur adalah derajat kemudahan mengganti atau menguji satu blok perilaku tanpa merombak blok lain; keterlacakan transisi mengukur seberapa cepat pengembang menelusuri penyebab perubahan perilaku robot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan ringkas: (1) pilih FSM jika jumlah status kurang dari 8, urutan sangat tetap, dan prioritas paralel minimal; (2) pilih BT jika sistem memerlukan pemulihan bertingkat, penambahan fitur rutin oleh beberapa insinyur, serta penggabungan kondisi reaktif dan deliberatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pengetesan aktuator berurutan (Tutup -&gt; Tunggu -&gt; Buka -&gt; Ukur) lebih ringkas memakai FSM 4 status. Sebaliknya, robot patroli otonom dengan fitur pengisian daya, penghindaran gangguan, dan inspeksi kamera lebih bersih dikelola dengan BT. Latihan: berikan rekomendasi arsitektur beserta alasan untuk robot penyemprot tanaman kebun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen proyek perangkat lunak atau estimasi biaya jam kerja pengembang.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri kajian perilaku diskret dan menyiapkan konteks arsitektur reaktif-deliberatif di Bab 3. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memilih BT hanya karena populer pada proyek sangat kecil yang justru menjadi lebih lambat dipahami dibanding FSM tiga status.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perilaku Reaktif, Subsumption Architecture, dan Arsitektur Hibrida Deliberatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan paradigma kendali robot dari refleks sensor-ke-aktuator murni hingga arsitektur tiga lapis hibrida yang menggabungkan kecepatan reaktif dan rencana global.</p>
  <details>
  <summary><h3>A. Paradigma Perilaku Reaktif dan Pasangan Sensor-Aksi</h3></summary>
  <p><strong>Catatan:</strong> Desain perilaku cepat tanpa peta dunia internal yang memetakan sinyal sensor langsung ke perintah gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang aturan perilaku reaktif sederhana dan menjelaskan kekuatan serta batasnya pada navigasi tanpa pemetaan.</p>
  <h4>Poin bahasan</h4><p>Prinsip coupling langsung antara persepsi dan aksi; tidak ada model internal global yang berat; contoh klasik kendaraan Braitenberg dan refleks penghindaran tabrakan jarak dekat; keterbatasan berupa potensi jebakan minimum lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol reaktif adalah skema kendali di mana perintah u(t) dihitung secara langsung dari pembacaan sensor terkini y(t) melalui fungsi u(t) = f(y(t)) tanpa perencanaan urutan jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan proporsional penghindaran kiri-kanan: jika jarak d_kiri lebih kecil dari ambang d_th, beri kecepatan sudut omega positif untuk berbelok kanan; jika d_kanan lebih kecil dari d_th, beri omega negatif. Pastikan terdapat pita mati (hysteresis) agar robot tidak berosilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot penyedot debu murah memantau sensor bumper depan dan sensor jarak dinding untuk berbelok otomatis saat menyentuh rintangan dengan waktu respons di bawah 20 ms. Latihan: tuliskan logika reaktif ber-hysteresis untuk menjaga jarak samping 0,30 m dari dinding lorong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan teori kestabilan nonlinear untuk sistem loop tertutup cepat.</p>
  <h4>Keterkaitan</h4><p>Menjadi lapisan dasar bagi arsitektur subsumption (Bab 3B) dan arsitektur hibrida (Bab 3D). Sumber: (Siegwart et al., 2011; Choset et al., 2005).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan pita mati (hysteresis) pada ambang jarak sehingga robot terus bergetar ke kiri dan kanan ketika berada tepat di dekat ambang.</p>
  </details>
  <details>
  <summary><h3>B. Subsumption Architecture: Lapisan Kompetensi dan Arbitrase</h3></summary>
  <p><strong>Catatan:</strong> Organisasi beberapa perilaku reaktif secara paralel dengan mekanisme penekanan prioritas antar-lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hierarki lapisan kompetensi pada subsumption architecture beserta aturan inhibisi dan penekanan sinyal.</p>
  <h4>Poin bahasan</h4><p>Konsep lapisan perilaku paralel yang diperkenalkan Brooks; lapisan bawah menangani keselamatan dasar (hindari tabrakan), lapisan menengah menangani penjelajahan, lapisan atas menangani pencapaian tujuan; mekanisme suppress dan inhibit pada keluaran antar-lapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur subsumption adalah arsitektur berbasis perilaku di mana lapisan berprioritas lebih tinggi dapat menekan (suppress) masukan atau menghambat (inhibit) keluaran lapisan berprioritas lebih rendah sesuai konteks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) bangun dan uji lapisan 0 (berhenti darurat dan hindari tabrakan) hingga stabil mandiri; (2) tambahkan lapisan 1 (berkeliling acak) dengan mekanisme pengambilalihan jalur perintah; (3) tambahkan lapisan 2 (menuju target) hanya saat lapisan bawah tetap dapat mengambil alih jika ancaman muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada robot eksplorasi gua, lapisan 'Hindari Tebing' berprioritas lebih tinggi daripada lapisan 'Ikuti Dinding' dan 'Menuju Beacon'. Saat sensor mendeteksi jurang, perintah menghindar langsung menekan perintah menuju beacon. Latihan: urutkan empat lapisan prioritas untuk robot pengantar dokumen di lantai kantor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat keras FPGA atau logika gerbang khusus untuk subsumption.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan refleks reaktif (Bab 3A) dengan kebutuhan arbitrase pada perilaku campuran (Bab 3D). Sumber: (Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan lapisan tujuan tingkat tinggi mematikan lapisan keselamatan jarak dekat sehingga robot tetap menabrak rintangan tak terduga.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Deliberatif Klasik: Representasi Peta dan Perencanaan Global</h3></summary>
  <p><strong>Catatan:</strong> Paradigma sense-model-plan-act yang membangun representasi lingkungan menyeluruh sebelum bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur perencanaan deliberatif, keunggulan optimalitas globalnya, serta kelemahannya dalam merespons perubahan mendadak.</p>
  <h4>Poin bahasan</h4><p>Pembuatan dan pembaruan model lingkungan internal; pencarian jalur optimal menuju tujuan; ketergantungan pada akurasi peta dan kapasitas komputasi; kerentanan terhadap objek bergerak cepat saat siklus perencanaan ulang lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur deliberatif adalah paradigma yang menggunakan representasi eksplisit lingkungan (peta atau graf) untuk memprediksi konsekuensi urutan aksi sebelum mengeksekusi langkah pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan siklus: (1) akuisisi data dan perbarui model peta; (2) hitung lintasan optimal dari posisi saat ini ke target dengan algoritma graf atau sampling; (3) konversi lintasan menjadi perintah pelacakan; (4) pantau penyimpangan dan ulangi bila galat melewati batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot forklift otonom di gudang merencanakan rute terpendek melewati tiga lorong rak menggunakan peta CAD gudang sebelum mulai bergerak ke palet tujuan. Latihan: uraikan skenario ketika perencanaan deliberatif murni gagal saat seorang pekerja mendorong troli melintasi jalur.</p>
  <h4>Batas Cakupan</h4><p>Algoritma pencarian spesifik (A* dan RRT*) dibahas mendalam pada Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi lapisan atas dalam arsitektur tiga lapis hibrida pada Bab 3D. Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan lingkungan tetap statis selama seluruh waktu tempuh setelah satu kali rencana global selesai dihitung.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Hibrida Tiga Lapis: Deliberatif, Eksekutif, dan Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan kecepatan refleks lokal dan optimalitas rencana global melalui lapisan perantara pengoordinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arsitektur hibrida tiga lapis untuk sistem robot otonom modern dan menentukan tugas masing-masing lapisan.</p>
  <h4>Poin bahasan</h4><p>Lapisan Deliberatif (perencana misi dan jalur global, laju lambat); Lapisan Eksekutif atau Sequencer (FSM/BT yang memetakan rencana menjadi perintah tugas serta menangani pemulihan); Lapisan Reaktif (pengendali gerak dan penghindar rintangan lokal, laju cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur hibrida tiga lapis memisahkan rentang waktu kendali ke tiga tingkatan agar perubahan lingkungan cepat ditangani lapisan bawah tanpa menunggu perhitungan ulang menyeluruh di lapisan atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan alokasi frekuensi: Lapisan Reaktif beroperasi 20-100 Hz (latensi &lt; 50 ms); Lapisan Eksekutif beroperasi 5-20 Hz untuk mengevaluasi status tugas; Lapisan Deliberatif berjalan 0,1-2 Hz atau dipicu ulang saat jalur terhalang permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Stack navigasi ROS 2 memadukan perencana global (Deliberatif), Behavior Tree Navigator (Eksekutif), dan pengendali lokal seperti DWA (Reaktif) untuk mengantar barang melintasi ruang ramai. Latihan: petakan tugas robot pembersih koridor mall ke dalam tiga lapisan arsitektur hibrida.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi armada multi-robot (fleet management) lintas lantai atau integrasi ERP.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 2 (FSM/BT) dengan Bab 3A-3C sebagai pola baku yang dipakai pada Bab 18. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk tugas perencanaan global berulang kali di lapisan reaktif sehingga membebani CPU dan melanggar batas waktu tanggap kendali motor.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilihan Arsitektur untuk Beragam Kelas Robot</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tukar-tambah kecepatan tanggap, optimalitas jalur, memori, dan kemudahan verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur kendali (reaktif, subsumption, deliberatif, atau hibrida) secara terukur sesuai profil misi dan batasan perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kebutuhan komputasi dan memori; dukungan terhadap lingkungan dinamis; kemudahan audit kesalahan; contoh pilihan arsitektur untuk robot mainan edukasi, drone inspeksi, robot gudang, dan lengan kolaboratif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tukar-tambah reaktivitas-optimalitas adalah kompromi rekayasa antara waktu tanggap cepat terhadap bahaya mendadak dan kepastian mencapai lintasan terpendek menuju sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) tetapkan anggaran CPU/RAM onboard; (2) ukur tingkat dinamika lingkungan (statis vs dinamis padat); (3) nilai risiko kegagalan misi; (4) pilih arsitektur paling sederhana yang tetap memenuhi batas keselamatan dan kinerja target.</p>
  <h4>Contoh &amp; latihan</h4><p>Mikrokontroler berdaya rendah tanpa peta lebih tepat memakai subsumption reaktif, sedangkan robot pengantar kampus berbekal komputer mini dan LiDAR lebih efektif memakai arsitektur hibrida tiga lapis. Latihan: bandingkan dua kandidat arsitektur untuk robot inspeksi pipa tertutup menggunakan empat kriteria teknis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kelayakan finansial atau pemilihan vendor komputer tertanam.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian arsitektur dan mengarahkan ke pemodelan ruang gerak pada Bab 4. Sumber: (Siegwart et al., 2011; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan arsitektur hibrida kompleks dengan banyak proses pada robot ber-mikrokontroler tunggal yang tidak memerlukan peta global.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang Konfigurasi (C-Space), Peta Okupansi, dan Representasi Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa geometris untuk merepresentasikan posisi robot, rintangan, dan batas ruang kerja sebelum algoritma pencarian jalur diterapkan.</p>
  <details>
  <summary><h3>A. Konsep Workspace versus Configuration Space (C-Space)</h3></summary>
  <p><strong>Catatan:</strong> Transformasi masalah robot berdimensi fisik menjadi pergerakan titik tunggal di ruang konfigurasi berdimensi derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ruang kerja fisik (workspace) dari ruang konfigurasi (C-space) serta menentukan dimensi C-space bagi robot mobile dan manipulator.</p>
  <h4>Poin bahasan</h4><p>Pengertian derajat kebebasan (DoF); workspace 2D/3D (SE(2), SE(3)) tempat robot dan benda fisik berada; C-space sebagai himpunan seluruh konfigurasi q yang mungkin; pemisahan C_free (bebas tabrakan) dan C_obs (bertumbukan).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi q memuat koordinat independen yang menentukan posisi seluruh titik pada badan robot secara unik. Ruang bebas adalah C_free = C \ C_obs, di mana C_obs berisi seluruh q yang menyebabkan irisan geometri robot dengan rintangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penentuan dimensi C-space: (1) robot cakram 2D tanpa orientasi memiliki dim(C) = 2 (x, y); (2) robot mobile planar berorientasi memiliki dim(C) = 3 (x, y, theta); (3) lengan manipulator RRR planar memiliki 3 sudut sendi sehingga dim(C) = 3 (theta_1, theta_2, theta_3).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lengan 6-DoF beroperasi di ruang kerja 3D, namun perencana gerak harus mencari kurva bebas tabrakan di ruang konfigurasi 6 dimensi. Latihan: tentukan dimensi dan batas variabel C-space untuk robot pembersih persegi panjang yang dapat berputar di ruangan 2D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi diferensial atau manifold Riemannian tingkat lanjut pada SO(3) dan SE(3).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual untuk inflasi rintangan (Bab 4C), A* (Bab 5), dan RRT (Bab 6). Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lintasan garis lurus di ruang kerja ujung lengan (end-effector) dengan lintasan lurus di ruang sendi tanpa memeriksa potensi tabrakan siku robot.</p>
  </details>
  <details>
  <summary><h3>B. Peta Grid Okupansi (Occupancy Grid) dan Resolusi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Diskretisasi lingkungan 2D menjadi sel-sel berstatus bebas, terisi, atau belum diketahui beserta biaya memorinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah sel, ukuran memori, dan kompromi resolusi pada peta grid okupansi standar robotika mobile.</p>
  <h4>Poin bahasan</h4><p>Representasi grid seragam berukuran resolusi r (m/sel); konvensi nilai sel ROS (0 = bebas, 100 = terisi, -1 = tidak diketahui); trade-off resolusi halus versus ukuran memori dan kecepatan pencarian; pembaruan probabilistik log-odds singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Occupancy Grid membagi area persegi panjang W x H (m) menjadi sel-sel bujur sangkar bersisi r (m); jumlah sel N_x = W / r dan N_y = H / r; setiap sel menyimpan nilai hunian bertipe integer 8-bit bertanda (int8, 1 bita/sel).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_sel = (W / r) * (H / r). Ukuran memori mentah (SI): M = N_sel * 1 bita / 10^6 (MB). Prosedur memilih resolusi: pastikan r sekurang-kurangnya 3-5 kali lebih kecil daripada lebar celah lorong tersempit yang wajib dilewati robot.</p>
  <h4>Contoh &amp; latihan</h4><p>Area lantai gudang W = 40,0 m dan H = 25,0 m dipetakan pada resolusi r = 0,05 m/sel. Maka N_x = 40,0 / 0,05 = 800 sel, N_y = 25,0 / 0,05 = 500 sel, N_sel = 800 * 500 = 400.000 sel, dan memori mentah int8 sebesar 400.000 bita = 0,40 MB. Latihan: hitung ukuran memori bila resolusi diperhalus menjadi 0,02 m/sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan 3D voxel padat seperti OctoMap atau algoritma SLAM penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung bagi pencarian graf diskret pada Bab 5 dan local costmap pada Bab 18. Sumber: (Siegwart et al., 2011; Choset et al., 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih resolusi terlalu kasar (mis. 0,5 m) sehingga pintu selebar 0,9 m tampak tertutup seluruhnya pada grid.</p>
  </details>
  <details>
  <summary><h3>C. Inflasi Rintangan dan Jumlah Minkowski di Ruang 2D</h3></summary>
  <p><strong>Catatan:</strong> Memperbesar rintangan sebesar jari-jari robot ditambah margin aman agar robot cukup diperlakukan sebagai titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius inflasi rintangan dan membentuk C_obs menggunakan pendekatan penjumlahan Minkowski sederhana di bidang 2D.</p>
  <h4>Poin bahasan</h4><p>Konsep jumlah Minkowski antara rintangan dan badan robot yang direfleksikan; pendekatan lingkaran pembatas (bounding circle) untuk robot mobile; pemisahan lapisan rintangan letal (lethal) dan zona biaya peluruhan (inscribed/inflation).</p>
  <h4>Definisi &amp; notasi</h4><p>Radius inflasi r_inflate = r_robot + d_safety (m), dengan r_robot jari-jari lingkaran pembatas badan robot dan d_safety margin pengaman terhadap galat lokalisasi dan pengereman. Untuk rintangan lingkaran berjari-jari R_obs, jari-jari efektif di C-space adalah R_c = R_obs + r_inflate.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_inflate = r_robot + d_safety; R_c = R_obs + r_inflate. Prosedur: (1) ukur radius maksimum dari pusat rotasi robot ke sudut terluar; (2) tambahkan d_safety berdasarkan galat posisi maksimum; (3) terapkan penebalan pada peta grid sebelum menjalankan pencarian jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah robot mobile memiliki r_robot = 0,28 m dan margin aman d_safety = 0,12 m, sehingga r_inflate = 0,28 + 0,12 = 0,40 m. Bila di ruangan terdapat tiang bulat berjari-jari R_obs = 0,50 m, maka tiang tersebut diperbesar di C-space menjadi lingkaran berjari-jari R_c = 0,50 + 0,40 = 0,90 m. Latihan: tentukan lebar celah minimum antara dua tiang agar robot titik dapat lewat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada bentuk planar 2D; perhitungan jumlah Minkowski polihedra 3D non-konveks berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ketidakpastian sensor (Bab 1D) dan peta okupansi (Bab 4B) menuju perencanaan jalur bebas tabrakan pada Bab 5 dan Bab 6. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menghitung r_robot menggunakan setengah lebar badan saja tanpa memperhitungkan sudut diagonal robot persegi panjang saat berputar di tempat.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi Sel dan Representasi Peta Graf (Visibility &amp; Quadtree)</h3></summary>
  <p><strong>Catatan:</strong> Alternatif representasi lingkungan yang lebih hemat memori dibanding grid seragam untuk ruang luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan grid seragam, quadtree, dekomposisi sel trapesium, dan graf visibilitas berdasarkan ukuran data dan ketepatan bentuk.</p>
  <h4>Poin bahasan</h4><p>Pengertian dekomposisi sel eksak versus hampiran; struktur quadtree yang membagi ruang secara rekursif hanya di dekat batas rintangan; graf visibilitas (visibility graph) yang menghubungkan simpul sudut poligon untuk lintasan terpendek Euclidean 2D.</p>
  <h4>Definisi &amp; notasi</h4><p>Quadtree adalah struktur pohon berderajat empat yang memecah area bujur sangkar homogen menjadi lebih besar sementara memecah batas rintangan menjadi sel kecil; Visibility Graph terdiri atas titik sudut rintangan poligonal yang saling terhubung garis lurus tanpa memotong rintangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi graf visibilitas 2D: (1) masukkan posisi awal q_init, target q_goal, dan semua titik sudut rintangan poligonal sebagai simpul; (2) periksa keterlihatan garis lurus antar-pasangan simpul; (3) beri bobot sisi sebesar jarak Euclidean; (4) jalankan Dijkstra atau A*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aula pameran berukuran besar yang sebagian besar kosong, quadtree hanya perlu membagi rapat area di sekitar pilar, sehingga menghemat memori drastis dibanding grid 5 cm merata. Latihan: gambar graf visibilitas sederhana untuk dua rintangan persegi panjang di antara titik awal dan tujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma penyapuan garis (sweep-line) O(n^2 log n) untuk graf visibilitas skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju algoritma pencarian graf pada Bab 5. Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lintasan graf visibilitas mentah tanpa margin inflasi sehingga badan robot menyerempet tepat di sudut tajam rintangan.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Tabrakan Cepat untuk Perencanaan Gerak</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme verifikasi apakah suatu konfigurasi atau segmen gerak memotong rintangan secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji tabrakan berbasis lingkaran pembatas, AABB, dan diskretisasi segmen jalur untuk memvalidasi kelayakan lintasan.</p>
  <h4>Poin bahasan</h4><p>Mengapa pemeriksaan tabrakan sering memakan lebih dari 80 persen waktu perencanaan gerak; hirarki volume pembatas (bounding sphere/circle dan axis-aligned bounding box/AABB); pengecekan segmen kontinu dengan penyamplingan berjarak langkah tetap delta_s.</p>
  <h4>Definisi &amp; notasi</h4><p>Collision checker adalah fungsi biner isFree(q) yang bernilai benar apabila q berada di C_free; resolusi cek tepi delta_s (m) menentukan jarak maksimum antar-titik uji sepanjang segmen garis lurus antara dua konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek segmen dari q_a ke q_b: (1) hitung panjang d = ||q_b - q_a||; (2) tentukan jumlah sampel M = ceil(d / delta_s); (3) evaluasi isFree(q_a + (i/M)*(q_b - q_a)) untuk i = 1..M; (4) pastikan delta_s lebih kecil daripada setengah ketebalan rintangan tertipis agar tidak terjadi tunneling.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segmen sepanjang 1,0 m melewati ruang dengan sekat tipis setebal 0,10 m, gunakan delta_s &lt;= 0,04 m (minimal 25 titik uji) agar segmen tidak melompati dinding di antara dua titik sampel. Latihan: hitung jumlah uji minimum untuk segmen sepanjang 2,4 m jika dinding tertipis 0,12 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka deteksi tabrakan 3D mesh tingkat lanjut seperti FCL atau algoritma GJK.</p>
  <h4>Keterkaitan</h4><p>Menjadi subrutin wajib bagi planner berbasis sampling PRM, RRT, dan RRT* pada Bab 6. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Memilih delta_s terlalu besar sehingga segmen garis di perencana jalur terlihat bebas padahal menembus tiang atau partisi tipis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pencarian Graf Deterministik: BFS, Dijkstra, dan Algoritma A*</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar pencarian jalur global pada graf diskret serta pembuktian intuitif mengapa heuristik yang layak (admissible) menjamin lintasan terpendek pada A*.</p>
  <details>
  <summary><h3>A. Breadth-First Search (BFS) dan Dijkstra pada Peta Grid</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan pencarian tanpa bobot (BFS) dan pencarian berbobot jarak minimum (Dijkstra).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri cara kerja antrean FIFO pada BFS serta antrean prioritas pada Dijkstra untuk menemukan jalur minimum pada graf berjarak.</p>
  <h4>Poin bahasan</h4><p>Representasi grid 4-konektivitas dan 8-konektivitas; konsep frontier (open set) dan visited (closed set); kelemahan BFS pada biaya gerak diagonal tidak sama; jaminan optimalitas Dijkstra saat seluruh bobot sisi non-negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf G = (V, E) dengan bobot sisi w(u, v) &gt;= 0, g(n) menyatakan biaya jalur terpendek yang diketahui dari simpul awal menuju simpul n. Antrean prioritas selalu mengembangkan simpul dengan nilai g(n) terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan relaksasi Dijkstra: jika g(u) + w(u, v) &lt; g(v), perbarui g(v) = g(u) + w(u, v) dan catat parent(v) = u. Pada grid 8-tetangga dengan resolusi r, bobot ortogonal adalah r dan bobot diagonal adalah r * sqrt(2).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lorong yang dipenuhi sel bebas di belakang posisi awal robot, Dijkstra memperluas gelombang melingkar merata ke semua arah hingga menyentuh target, sehingga banyak simpul tidak relevan ikut dievaluasi. Latihan: jalankan relaksasi Dijkstra secara manual pada graf 5 simpul berbobot positif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi struktur data Fibonacci heap tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung penambahan fungsi heuristik menuju A* pada Bab 5B dan Bab 5C. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan BFS murni pada grid 8-arah dengan asumsi langkah diagonal sama panjangnya dengan langkah ortogonal.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Heuristik pada Grid: Manhattan, Euclidean, dan Octile</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan taksiran sisa jarak menuju tujuan yang sesuai dengan konektivitas pergerakan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan nilai heuristik Manhattan, Euclidean, dan Octile agar sifat admissible tetap terjaga.</p>
  <h4>Poin bahasan</h4><p>Syarat admissibility (h(n) tidak pernah melebihi biaya sejati h*(n)) dan konsistensi (pertidaksamaan segitiga); kecocokan Manhattan untuk grid 4-arah, Euclidean untuk gerak bebas, dan Octile untuk grid 8-arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sel n = (x, y) dan tujuan g = (x_g, y_g), dx = |x_g - x| dan dy = |y_g - y|. Heuristik bersifat admissible bila 0 &lt;= h(n) &lt;= h*(n) untuk seluruh simpul n.</p>
  <h4>Rumus &amp; prosedur</h4><p>h_Manhattan = dx + dy; h_Euclidean = sqrt(dx^2 + dy^2); h_Octile = max(dx, dy) + (sqrt(2) - 1) * min(dx, dy). Prosedur: cocokkan heuristik dengan model aksi grid agar tidak melanggar batas admissibility.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari simpul (2, 3) ke tujuan (10, 9) diperoleh dx = 8 dan dy = 6. Maka h_Manhattan = 8 + 6 = 14, h_Euclidean = sqrt(8^2 + 6^2) = 10,000, dan h_Octile = 8 + (1,41421 - 1) * 6 = 10,485. Latihan: jelaskan mengapa h_Manhattan tidak admissible pada grid 8-arah untuk pasangan titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas heuristik terpelajari berbasis jaringan saraf dalam.</p>
  <h4>Keterkaitan</h4><p>Menyediakan komponen h(n) untuk fungsi biaya total f(n) algoritma A* pada Bab 5C. Sumber: (Choset et al., 2005; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak Manhattan pada grid 8-konektivitas sehingga menaksir terlalu tinggi jarak diagonal dan menghilangkan jaminan jalur terpendek.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma A* dan Variasi Weighted A* untuk Komputasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan biaya tempuh g(n) dan heuristik h(n) beserta tukar-tambah optimalitas terhadap kecepatan pencarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi fungsi prioritas f(n) pada A* standar dan Weighted A* untuk mempercepat pencarian jalur di peta besar.</p>
  <h4>Poin bahasan</h4><p>Mekanisme open set dan closed set berbasis f(n) = g(n) + h(n); efek skala bobot heuristik epsilon &gt; 1 pada Weighted A* yang menukar jaminan optimalitas ketat menjadi jumlah simpul diekspansi lebih sedikit; batas sub-optimalitas terkendali sebesar faktor epsilon.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total estimasi A* adalah f(n) = g(n) + h(n). Pada Weighted A*, f_w(n) = g(n) + epsilon * h(n) dengan faktor bobot epsilon &gt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>A* standar: pilih simpul argmin f(n) = g(n) + h(n). Weighted A*: f_w(n) = g(n) + epsilon * h(n), menjamin panjang jalur keluaran paling besar epsilon * C* (dengan C* biaya optimal sejati).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu simpul kandidat diketahui g(n) = 12,0 m dan h(n) = 10,0 m. A* standar memberi prioritas f(n) = 12,0 + 10,0 = 22,0 m. Weighted A* dengan epsilon = 1,5 memberi f_w(n) = 12,0 + 1,5 * 10,0 = 27,0 m dan mempercepat gerak pencarian ke arah tujuan. Latihan: bandingkan dua simpul kandidat saat epsilon dinaikkan dari 1,0 ke 2,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian inkremental lanjutan seperti D* Lite atau Lifelong Planning A* secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pembanding efisiensi dimensi rendah terhadap planner sampling di Bab 6. Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai epsilon secara ekstrem (mis. 10) lalu tetap berharap hasil lintasan selalu terpendek tanpa memeriksa belokan panjang yang tidak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi Jalur, Tie-Breaking, dan Penghalusan Awal</h3></summary>
  <p><strong>Catatan:</strong> Teknik pasca-pemrosesan ringan agar jalur grid A* tidak berzigzag berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penelusuran balik (backtracking) simpul induk dan menerapkan penghalusan garis pandang (shortcutting) sederhana.</p>
  <h4>Poin bahasan</h4><p>Penelusuran pointer parent dari tujuan ke titik awal; pengaruh tie-breaking ketika dua simpul memiliki f(n) sama (memilih h(n) lebih kecil); penghalusan sudut tajam menggunakan uji garis lurus bebas tabrakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Backtracking adalah pembentukan urutan konfigurasi [q_0, q_1, ..., q_k] dengan menelusuri simpul induk secara mundur; tie-breaking adalah aturan penentu urutan saat nilai f(n) identik pada antrean prioritas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penghalusan shortcutting: (1) mulai dari indeks i = 0; (2) cari indeks terjauh j &gt; i sehingga segmen lurus dari q_i ke q_j bebas tabrakan; (3) buang simpul perantara antara i dan j; (4) lanjutkan dari i = j sampai mencapai simpul tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur A* berbentuk tangga pada area terbuka sepanjang 6 m menyisakan 120 titik grid. Setelah proses shortcutting dengan pengecekan tabrakan, jalur menyusut menjadi 2 titik ujung lurus yang lebih cepat diikuti robot. Latihan: tunjukkan apakah shortcutting aman diterapkan bila di tengah belokan terdapat tiang kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan kurva spline B-spline atau lintasan minimum-jerk berorde tinggi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan lintasan global yang halus untuk diikuti pengendali lokal DWA pada Bab 8. Sumber: (Choset et al., 2005; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Melakukan penghalusan jalur secara geometris murni tanpa memverifikasi ulang tabrakan sehingga garis baru memotong sudut rintangan.</p>
  </details>
  <details>
  <summary><h3>E. Biaya Traversabilitas pada Costmap untuk Navigasi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Penambahan bobot biaya di luar jarak geometris agar robot menjauhi tepi rintangan dan area berisiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan peta biaya (costmap) ke fungsi biaya sisi g(n) pada A* agar jalur lebih aman dan tidak menempel ke dinding.</p>
  <h4>Poin bahasan</h4><p>Perbedaan peta biner (bebas/terisi) dengan costmap bertingkat (0-252); peluruhan eksponensial biaya di sekitar rintangan letal; trade-off jarak terpendek versus kelonggaran ruang gerak (clearance).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya transisi berbobot didefinisikan sebagai w(u, v) = d(u, v) * (1 + alpha_c * c(v)), dengan d(u, v) jarak fisik, c(v) biaya sel ternormalisasi dalam [0, 1], dan alpha_c bobot penalti kedekatan rintangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi costmap: (1) tandai sel terisi sebagai rintangan letal; (2) beri nilai biaya peluruhan menurun dari batas inflasi menuju nol; (3) sesuaikan alpha_c agar robot memilih tengah koridor daripada menyerempet dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Di koridor selebar 2,0 m, sel tepat di sebelah dinding mendapat penalti biaya 0,8 sedangkan sel tengah lorong bernilai 0,0. Dengan alpha_c = 2,0, A* memilih jalur tengah meskipun berputar sedikit lebih jauh di tikungan. Latihan: hitung perbandingan biaya dua segmen lurus sepanjang 1,0 m dengan nilai c(v) berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan semantik permukaan seperti rumput versus aspal berbasis klasifikasi visual mendalam.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan inflasi C-space (Bab 4C) dan konfigurasi global costmap ROS 2 pada Bab 18. Sumber: (Macenski et al., 2022; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Memasang bobot penalti alpha_c terlalu besar pada pintu sempit sehingga perencana mengira jalan keluar tidak layak dilewati.</p>
  </details>
  <details>
  <summary><h3>F. Kutukan Dimensi dan Batas Pencarian Graf Diskret</h3></summary>
  <p><strong>Catatan:</strong> Alasan teoretis mengapa grid seragam tidak lagi praktis pada manipulator berderajat kebebasan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pertumbuhan eksponensial jumlah sel grid terhadap dimensi C-space untuk memotivasi peralihan ke planner berbasis sampling.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan jumlah simpul B^D dengan B titik diskretisasi per sumbu dan D jumlah dimensi; contoh manipulator 6-DoF dibanding robot mobile 2D; alasan industri berpindah ke metode stokastik seperti PRM dan RRT.</p>
  <h4>Definisi &amp; notasi</h4><p>Kutukan dimensi (curse of dimensionality) adalah lonjakan eksponensial kebutuhan memori dan waktu pencarian seiring bertambahnya jumlah derajat kebebasan robot pada diskretisasi seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_total = B^D. Apabila setiap sudut sendi dibagi menjadi B = 36 sel (resolusi 10 derajat), untuk D = 2 terdapat 1.296 sel, untuk D = 3 terdapat 46.656 sel, dan untuk D = 6 mencapai 36^6 = 2.176.782.336 sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan jika tiap sel hanya butuh 1 bita, grid seragam 6-DoF beresolusi 10 derajat membutuhkan lebih dari 2,17 GB memori mentah hanya untuk menyimpan status hunian, jauh melampaui efisiensi komputasi praktis. Latihan: hitung jumlah sel untuk lengan 4-DoF dengan resolusi 15 derajat (B = 24).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma grid multiresolusi adaptif atau teknik kompresi tensor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logis langsung menuju perencanaan berbasis sampling pada Bab 6. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Memaksa penggunaan A* grid seragam penuh untuk merencanakan gerak sendi lengan 6-DoF di ruang kerja padat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perencanaan Gerak Berbasis Sampling: PRM, RRT, dan RRT*</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menemukan lintasan bebas tabrakan pada ruang konfigurasi berdimensi tinggi tanpa membangun grid seragam penuh.</p>
  <details>
  <summary><h3>A. Probabilistic Roadmap (PRM): Fase Konstruksi dan Kueri</h3></summary>
  <p><strong>Catatan:</strong> Metode multi-kueri yang membangun peta jalan acak di C_free untuk dipakai berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua fase PRM (konstruksi graf dan kueri lintasan) serta skenario penggunaannya pada lingkungan statis.</p>
  <h4>Poin bahasan</h4><p>Penyampelan titik acak seragam di C_free; penghubungan simpul ke k tetangga terdekat menggunakan local planner bebas tabrakan; penyimpanan roadmap untuk berbagai pasangan awal-tujuan; sifat completeness probabilistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilistic Roadmap (PRM) adalah perencana multi-kueri yang membangun graf tak berarah G = (V, E) dalam dua tahap: learning phase (membangun roadmap di ruang statis) dan query phase (menghubungkan q_init serta q_goal ke graf lalu mencari jalur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konstruksi PRM: (1) sampel konfigurasi acak q; (2) jika q ada di C_free, tambahkan ke V; (3) cari k tetangga terdekat atau dalam radius R; (4) hubungkan dengan uji segmen lurus (Bab 4E) jika bebas tabrakan; (5) ulangi hingga jumlah simpul N tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel perakitan yang tata letak meja dan mesinnya tetap, PRM cukup dibangun satu kali sebelum produksi dimulai sehingga setiap kueri perpindahan baru dapat diselesaikan dalam hitungan milidetik. Latihan: identifikasi tiga keuntungan PRM dibandingkan perencanaan tunggal apabila robot harus melayani sepuluh stasiun kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemeliharaan PRM dinamis ketika rintangan berpindah terus-menerus.</p>
  <h4>Keterkaitan</h4><p>Menggunakan subrutin uji tabrakan segmen dari Bab 4E dan pencarian graf dari Bab 5. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Membangun ulang keseluruhan PRM dari nol setiap kali posisi rintangan bergerak sedikit di lingkungan dinamis.</p>
  </details>
  <details>
  <summary><h3>B. Rapidly-exploring Random Tree (RRT): Pertumbuhan Pohon dan Steering</h3></summary>
  <p><strong>Catatan:</strong> Algoritma single-query cepat yang menumbuhkan pohon konfigurasi ke arah area yang belum dijelajahi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan langkah ekspansi pohon RRT (sample, nearest, steer, collision check) dan menghitung koordinat simpul baru q_new.</p>
  <h4>Poin bahasan</h4><p>Bias Voronoi alami yang menarik pertumbuhan cabang ke area kosong luas; langkah steering dengan batas panjang maksimum eta; penggunaan goal bias kecil (mis. 5-10 persen) agar pohon tetap mengarah ke target; ketiadaan jaminan optimalitas panjang jalur.</p>
  <h4>Definisi &amp; notasi</h4><p>RRT adalah perencana single-query yang menumbuhkan pohon T dari q_init. Jika jarak antara q_near dan sampel acak q_rand melebihi ukuran langkah eta, simpul baru q_new digeser sejauh eta sepanjang garis hubung keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika d = ||q_rand - q_near|| &gt; eta, maka q_new = q_near + (eta / d) * (q_rand - q_near). Jika d &lt;= eta, maka q_new = q_rand. Prosedur diulangi hingga jarak ke q_goal berada dalam toleransi tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui q_near = (1,0; 2,0), sampel acak q_rand = (5,0; 5,0), dan ukuran langkah maksimum eta = 0,8 m. Jarak Euclidean d = sqrt((5,0 - 1,0)^2 + (5,0 - 2,0)^2) = 5,0 m. Karena d &gt; eta, diperoleh x_new = 1,0 + (0,8 / 5,0) * 4,0 = 1,64 m dan y_new = 2,0 + (0,8 / 5,0) * 3,0 = 2,48 m. Latihan: hitung q_new apabila eta diubah menjadi 1,2 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan RRT untuk sistem nonholonomik berdiferensial orde tinggi secara formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum penambahan optimasi biaya jalur pada RRT* di Bab 6C. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan goal bias terlalu besar (mis. 80 persen) sehingga pohon terus menabrak dinding di depan target dan kehilangan daya jelajah keluar dari penghalang.</p>
  </details>
  <details>
  <summary><h3>C. RRT*: Optimalitas Asimptotik melalui Rewiring</h3></summary>
  <p><strong>Catatan:</strong> Penyempurnaan RRT dengan pemilihan induk terbaik dan penyambungan ulang tetangga untuk memangkas panjang lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan langkah pemilihan induk (chooseParent) dan penyambungan ulang (rewire) pada RRT* serta memahami konsep optimalitas asimptotik.</p>
  <h4>Poin bahasan</h4><p>Mengapa jalur RRT mentah sering berkelok jauh dari jalur terpendek; pencarian seluruh simpul di dalam radius ketetanggaan r_n; pemilihan induk yang menghasilkan biaya tempuh terkecil dari akar; proses rewiring untuk menurunkan biaya simpul tetangga melalui q_new.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimalitas asimptotik berarti seiring jumlah iterasi n mendekati tak hingga, probabilitas bahwa panjang jalur terbaik yang ditemukan RRT* konvergen menuju biaya optimal sejati C* bernilai satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tambahan RRT* setelah q_new lolos cek tabrakan: (1) kumpulkan himpunan Q_near dalam radius r_n sekitar q_new; (2) pilih q_min dari Q_near yang meminimalkan cost(q) + dist(q, q_new) sebagai induk; (3) untuk tiap q di Q_near, jika cost(q_new) + dist(q_new, q) &lt; cost(q) dan tepi bebas tabrakan, alihkan induk q menjadi q_new (rewire).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada iterasi awal, RRT menemukan lintasan berputar mengelilingi meja sepanjang 7,8 m. Setelah 1.500 iterasi RRT* dengan rewiring aktif, jalur merapat menjadi 5,1 m mendekati batas optimum geometris. Latihan: ilustrasikan pada 4 simpul bagaimana satu proses rewiring dapat memangkas biaya cabang yang sudah ada.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian matematis ukuran radius optimal r_n berbasis volume bola unit d-dimensi.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil RRT dasar (Bab 6B) sebelum evaluasi masalah celah sempit (Bab 6D). Sumber: (Lynch &amp; Park, 2017; Choset et al., 2005).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan RRT* tepat saat solusi layak pertama ditemukan tanpa memberi waktu iterasi tambahan untuk proses rewiring.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan Celah Sempit (Narrow Passage) dan Strategi Penyampelan</h3></summary>
  <p><strong>Catatan:</strong> Penyebab menurunnya efisiensi sampel acak seragam saat harus menembus pintu kecil atau koridor rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena celah sempit dan memilih strategi bias penyampelan atau Bidirectional RRT untuk mempercepat konvergensi.</p>
  <h4>Poin bahasan</h4><p>Peluang kecil jatuhnya sampel acak seragam di dalam koridor sempit; pendekatan RRT-Connect (dua pohon tumbuh dari q_init dan q_goal saling mendekat); strategi bridge test dan informed sampling setelah solusi awal diperoleh.</p>
  <h4>Definisi &amp; notasi</h4><p>Narrow passage adalah wilayah sempit dalam C_free yang memiliki rasio volume sangat kecil dibanding total ruang konfigurasi sehingga jarang tersampel secara acak seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur RRT-Connect: (1) tumbuhkan pohon T_a satu langkah menuju sampel acak q_rand; (2) coba sambungkan pohon T_b secara greedy menuju q_new dari T_a hingga mentok rintangan; (3) tukar peran T_a dan T_b pada iterasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot yang harus memasukkan paket ke dalam celah rak sempit sering gagal dengan RRT satu pohon dalam 2 detik, namun RRT-Connect menemukan jalur dengan cepat karena pohon kedua dimulai langsung di dalam ruang sempit target. Latihan: bandingkan jumlah kegagalan sambung antara penyampelan seragam dan dua pohon pada peta dua kamar berpintu tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimalitas lanjutan seperti BIT* atau AIT*.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kinerja PRM/RRT/RRT* (Bab 6A-6C) sebelum masuk ke perbandingan akhir (Bab 6E). Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar batas iterasi hingga ratusan ribu tanpa memperbaiki strategi penyampelan atau memeriksa apakah margin inflasi sudah menutup celah sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Planner Graf vs Sampling dalam Praktik Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Kriteria pemilihan antara A*, PRM, RRT, dan RRT* sesuai dimensi C-space, batasan waktu, dan perubahan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode perencanaan gerak global yang paling tepat berdasarkan dimensi masalah, sifat kueri, dan target kualitas jalur.</p>
  <h4>Poin bahasan</h4><p>Dominasi A* pada navigasi mobile 2D; keunggulan PRM untuk manipulator multi-kueri di ruang statis; kecepatan RRT/RRT-Connect untuk perencanaan lengan single-query; nilai tambah RRT* saat ada anggaran waktu untuk optimasi panjang lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Single-query planner mencari satu pasangan awal-tujuan tanpa pra-komputasi peta jalan penuh; multi-query planner melakukan pra-komputasi graf sekali guna melayani banyak permintaan lintasan berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan praktis: (1) 2D mobile/peta grid -&gt; A* atau Weighted A*; (2) &gt;= 4 DoF statis berulang -&gt; PRM; (3) &gt;= 4 DoF dinamis cepat -&gt; RRT-Connect; (4) &gt;= 4 DoF dengan target lintasan pendek -&gt; RRT* diikuti shortcutting.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot gudang otonom di lantai datar memakai A* pada costmap 2D, sedangkan lengan 6-DoF pemetik objek di atas meja memakai RRT-Connect di MoveIt 2 untuk menghindari tabrakan dengan wadah. Latihan: tentukan pilihan perencana global beserta alasan teknis untuk empat skenario industri berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi lintasan berbasis gradien kontinu seperti CHOMP atau TrajOpt.</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun perencanaan global (Bab 4-6) dan beralih ke penghindaran rintangan lokal pada Bab 7. Sumber: (Choset et al., 2005; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menganggap RRT* selalu lebih baik daripada A* bahkan pada peta lantai datar 2D sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penghindaran Rintangan Lokal: Potential Field dan Bug Algorithms</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan teknik navigasi lokal berbasis medan gaya virtual dan algoritma refleks batas rintangan beserta kelemahan minimum lokal yang harus diwaspadai.</p>
  <details>
  <summary><h3>A. Konsep Medan Potensial Buatan (Artificial Potential Field)</h3></summary>
  <p><strong>Catatan:</strong> Analogikan robot sebagai partikel bermuatan yang ditarik menuju target dan ditolak oleh rintangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur superposisi medan potensial tarik-tolak dan alur gerak berbasis penurunan gradien negatif.</p>
  <h4>Poin bahasan</h4><p>Fungsi energi potensial total U(q) = U_att(q) + U_rep(q); gaya virtual F(q) = -grad U(q); sifat komputasi sangat ringan dan waktu tanggap tinggi; interpretasi vektor gaya sebagai arah kecepatan referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Artificial Potential Field (APF) membentuk permukaan energi virtual di workspace sehingga posisi target berada di lembah energi terendah dan rintangan berada pada puncak penghalang energi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_total(q) = -grad U_att(q) - grad U_rep(q) = F_att(q) + F_rep(q). Prosedur: (1) hitung vektor gaya tarik menuju q_goal; (2) jumlahkan gaya tolak seluruh rintangan dalam radius pengaruh d_0; (3) batasi magnitudo kecepatan agar aman bagi aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot bergerak menuju stasiun pengisian sambil melewati dua kursi terpisah, resultan gaya tarik dan tolak membelokkan lintasan secara mulus tanpa menjalankan pencarian graf ulang. Latihan: gambarkan arah vektor gaya resultan pada titik di antara satu rintangan dan tujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi navigasi eksak (navigation function) topologis yang bebas minimum lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar formulasi kuantitatif gaya tarik-tolak pada Bab 7B. Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan keluaran gaya F_total secara langsung tanpa saturasi sehingga kecepatan meledak saat robot berada sangat dekat dengan tepi rintangan.</p>
  </details>
  <details>
  <summary><h3>B. Formulasi Kuantitatif Gaya Tarik dan Gaya Tolak</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan numerik energi potensial parabolik, gaya tarik, dan gaya tolak jarak dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung magnitudo energi dan vektor gaya tarik serta gaya tolak pada kondisi jarak rintangan tertentu.</p>
  <h4>Poin bahasan</h4><p>Potensial tarik parabolik U_att dengan penguatan k_att; potensial tolak berbanding terbalik jarak kuadrat dengan ambang jarak pengaruh d_0 dan penguatan eta_rep; alasan pemotongan gaya tolak menjadi nol ketika d &gt; d_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak ke target d_g = ||q - q_goal|| (m); jarak ke titik rintangan terdekat d = ||q - q_obs|| (m); radius pengaruh rintangan d_0 (m); k_att (N/m atau satuan virtual) dan eta_rep parameter penguatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>U_att = 0,5 * k_att * d_g^2 sehingga |F_att| = k_att * d_g. Untuk d &lt;= d_0: U_rep = 0,5 * eta_rep * (1/d - 1/d_0)^2 sehingga |F_rep| = eta_rep * (1/d - 1/d_0) * (1/d^2). Untuk d &gt; d_0: U_rep = 0 dan F_rep = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui k_att = 2,0, posisi q = (3,0; 4,0) m terhadap q_goal = (0; 0) m sehingga d_g = 5,0 m. Maka U_att = 0,5 * 2,0 * 25,0 = 25,0 dan |F_att| = 2,0 * 5,0 = 10,0. Untuk rintangan dengan eta_rep = 0,5, d_0 = 2,0 m, dan d = 1,0 m, diperoleh U_rep = 0,5 * 0,5 * (1,0 - 0,5)^2 = 0,0625 dan |F_rep| = 0,5 * (1,0 - 0,5) * (1 / 1,0^2) = 0,25. Latihan: hitung |F_rep| ketika robot mendekat hingga d = 0,5 m.</p>
  <h4>Batas Cakupan</h4><p>Satuan gaya pada APF bersifat virtual (perintah arah gerak) dan bukan gaya kontak fisik aktuator.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber masalah osilasi dan minimum lokal yang dianalisis pada Bab 7C. Sumber: (Choset et al., 2005; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Lupa mematikan fungsi gaya tolak saat d &gt; d_0 sehingga rintangan yang sangat jauh ikut menarik atau mengganggu vektor arah.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan APF: Minimum Lokal, Osilasi Lorong, dan GNRON</h3></summary>
  <p><strong>Catatan:</strong> Kegagalan klasik medan potensial buatan ketika gaya tarik dan tolak saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fenomena minimum lokal, osilasi di celah sempit, serta masalah tujuan tidak terjangkau dekat rintangan (GNRON).</p>
  <h4>Poin bahasan</h4><p>Rintangan berbentuk huruf U yang menjebak robot di titik setimbang F_att + F_rep = 0; efek pantulan bolak-balik di koridor sempit; kondisi GNRON (Goal Non-Reachable with Obstacle Nearby) saat rintangan terletak sangat dekat dengan titik sasaran; strategi pelolosan sederhana (random walk atau wall-following).</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum lokal adalah konfigurasi q bukan tujuan yang memiliki gradien potensial nol sehingga robot berhenti permanen; GNRON terjadi karena gaya tolak mendominasi gaya tarik ketika jarak ke rintangan dan jarak ke target sama-sama kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi jebakan: pantau perpindahan robot delta_p selama jendela waktu T_stall (mis. 3,0 s). Jika delta_p &lt; eps_stall sementara jarak ke target masih jauh, aktifkan mode pemulihan (wall-following atau perpindahan samping acak) selama beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot terjebak tepat di tengah cekungan sofa berbentuk U karena gaya tarik menuju meja di balik sofa tepat dilawan gaya tolak dinding dalam sofa. Latihan: usulkan modifikasi potensial agar masalah GNRON berkurang ketika target terletak 0,4 m dari dinding.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian metode potensial harmonik (persamaan Laplace) secara analitis.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan kuat penggunaan Bug Algorithms (Bab 7D) atau DWA yang lebih terstruktur (Bab 8). Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan APF murni mampu keluar sendiri dari jebakan dinding berbentuk U tanpa logika pemulihan atau perencana global.</p>
  </details>
  <details>
  <summary><h3>D. Bug Algorithms: Bug1 dan Bug2 untuk Navigasi Berbasis Sensor Lokal</h3></summary>
  <p><strong>Catatan:</strong> Algoritma navigasi lokal sederhana yang menjamin konvergensi menuju target di bidang 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aturan gerak Bug1 dan Bug2 serta menelusuri lintasan keluar dari rintangan berbentuk poligon.</p>
  <h4>Poin bahasan</h4><p>Gerak lurus menuju tujuan (motion-to-goal) di sepanjang m-line; gerak menyusuri batas rintangan (boundary following); perbedaan titik lepas (leave point) Bug1 yang mengelilingi penuh rintangan dibanding Bug2 yang langsung meninggalkan rintangan saat memotong m-line lebih dekat ke target.</p>
  <h4>Definisi &amp; notasi</h4><p>m-line adalah garis lurus geometris dari posisi awal q_init ke q_goal. Hit point (H) adalah titik kontak pertama dengan rintangan; leave point (L) adalah titik di mana robot kembali melanjutkan gerak menuju tujuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan Bug2: (1) bergerak lurus di sepanjang m-line menuju q_goal; (2) bila bertemu rintangan pada titik H, susuri batas rintangan; (3) lepas dari batas saat kembali memotong m-line di titik L dengan jarak d(L, q_goal) &lt; d(H, q_goal); (4) ulangi hingga mencapai target atau kembali ke H (tujuan tidak terjangkau).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rintangan persegi panjang tunggal, Bug2 umumnya menempuh jarak lebih pendek dibanding Bug1 karena tidak perlu mengelilingi penuh perimeter benda sebelum menuju sasaran. Latihan: sketsa lintasan Bug1 dan Bug2 mengelilingi rintangan berbentuk huruf L.</p>
  <h4>Batas Cakupan</h4><p>Asumsi klasik Bug algorithms membutuhkan deteksi batas rintangan akurat dan posisi global (odometri bebas selip).</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif deterministik atas kelemahan minimum lokal APF (Bab 7C). Sumber: (Choset et al., 2005; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Bug2 langsung melepas batas di perpotongan m-line mana pun tanpa syarat jarak ke target lebih dekat daripada hit point sebelumnya sehingga terjadi siklus tak berujung.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Penghindaran Reaktif dengan Pemantau Keselamatan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan fungsi penghindaran lokal dengan zona pengereman keras dan penghentian darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang zona kecepatan bertingkat (normal, lambat, berhenti) sebagai lapisan pengaman terakhir di bawah algoritma penghindaran lokal.</p>
  <h4>Poin bahasan</h4><p>Pembagian radius sensor menjadi zona aman, zona perlambatan proporsional, dan zona berhenti keras (protective stop); pemantauan keusangan data sensor (watchdog timeout); pemisahan perintah navigasi AI dari interlock berhenti darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Watchdog timeout adalah batas waktu maksimum sejak pesan sensor terakhir diterima; jika terlampaui, kecepatan target otomatis dipaksa menjadi nol untuk mencegah robot bergerak buta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan: (1) jika jarak terdekat d &lt; d_stop, paksa v = 0 dan omega = 0; (2) jika d_stop &lt;= d &lt; d_slow, skalakan kecepatan v_aman = v_cmd * (d - d_stop) / (d_slow - d_stop); (3) jika usia pesan sensor t_age &gt; 0,25 s, hentikan motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika orang melangkah tiba-tiba ke depan robot hingga jarak 0,35 m (di bawah d_stop = 0,40 m), pengawas keselamatan langsung memotong kecepatan menjadi nol tanpa menunggu perencana lokal selesai menghitung rute baru. Latihan: tentukan nilai d_stop minimum jika v_max = 0,8 m/s dan perlambatan maksimum 1,0 m/s^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan standar perangkat keras keselamatan mesin bersertifikat (rujuk Buku 34 untuk ISO 10218-1:2025).</p>
  <h4>Keterkaitan</h4><p>Menjadi lapisan pengaman operasional untuk pengendali DWA (Bab 8) dan studi kasus ROS 2 (Bab 18). Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan perintah kecepatan terakhir terus dieksekusi oleh pengemudi motor ketika node LiDAR berhenti bekerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dynamic Window Approach (DWA) dan Kontrol Kinodinamik Lokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan cara memilih pasangan kecepatan linear dan sudut secara waktu nyata dengan mempertimbangkan batasan percepatan serta jarak henti robot.</p>
  <details>
  <summary><h3>A. Batasan Kinematik dan Dinamik pada Ruang Kecepatan (v, omega)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perintah kecepatan tidak boleh melompat seketika tanpa memperhatikan batas akselerasi dan torsi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan himpunan kecepatan yang layak (feasible) pada ruang kecepatan (v, omega) berdasarkan spesifikasi robot diferensial.</p>
  <h4>Poin bahasan</h4><p>Ruang kecepatan V_s dari batas fisik kecepatan motor; batasan percepatan linier a_max dan sudut alpha_max selama interval waktu kendali dt; lintasan busur melingkar berjari-jari v / omega pada robot penggerak diferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Velocity space V_s adalah himpunan pasangan (v, omega) yang mampu dihasilkan motor; admissible velocity V_a adalah himpunan kecepatan yang masih memungkinkan robot berhenti aman sebelum menabrak rintangan terdekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Radius kelengkungan trajektori sesaat R = v / omega (m) untuk omega != 0. Interval kecepatan yang terjangkau dalam satu langkah dt membentuk jendela dinamik V_d = [v_curr - a_max * dt, v_curr + a_max * dt] x [omega_curr - alpha_max * dt, omega_curr + alpha_max * dt].</p>
  <h4>Contoh &amp; latihan</h4><p>Robot penggerak diferensial dengan v = 0,6 m/s dan omega = 0,3 rad/s mengikuti busur lingkaran berjari-jari 2,0 m yang mudah diprediksi selama horison singkat 1-2 detik. Latihan: hitung batas kecepatan sudut jika radius belok minimum dibatasi 0,5 m pada kecepatan 0,4 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika selip ban pada kecepatan tinggi atau robot omnidirectional penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan numerik jendela dinamik dan jarak henti pada Bab 8B. Sumber: (Siegwart et al., 2011; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memilih kecepatan maksimum langsung dari V_s tanpa menyaring percepatan sehingga pengemudi motor tidak mampu mengikuti dan trajektori aktual melenceng jauh.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Jendela Dinamik dan Jarak Henti Aman</h3></summary>
  <p><strong>Catatan:</strong> Penentuan batas bawah-atas kecepatan yang dapat dicapai dalam satu siklus dan jarak henti maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang jendela dinamik kecepatan linier dan memverifikasi jarak henti aman pada robot mobile.</p>
  <h4>Poin bahasan</h4><p>Penyempitan ruang pencarian menjadi irisan V_r = V_s irisan V_d irisan V_a; syarat keselamatan jarak pengereman linier v^2 / (2 a_max); penyeimbangan durasi siklus dt terhadap ketajaman manuver.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak henti kinetik minimum dari kecepatan v dengan perlambatan konstan a_max adalah d_stop = v^2 / (2 * a_max) (m), belum termasuk jarak tanggap latensi sistem v * t_delay.</p>
  <h4>Rumus &amp; prosedur</h4><p>v_min_dyn = v_curr - a_max * dt; v_max_dyn = v_curr + a_max * dt; d_stop = v^2 / (2 * a_max). Setiap kandidat (v, omega) ditolak jika jarak ke rintangan sepanjang busurnya &lt;= d_stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui v_curr = 0,60 m/s, perlambatan/percepatan maksimum a_max = 0,80 m/s^2, dan selang siklus dt = 0,10 s. Maka v_min_dyn = 0,60 - 0,80 * 0,10 = 0,52 m/s dan v_max_dyn = 0,60 + 0,80 * 0,10 = 0,68 m/s. Pada kecepatan batas atas v = 0,68 m/s, jarak henti minimum adalah d_stop = (0,68)^2 / (2 * 0,80) = 0,4624 / 1,60 = 0,289 m. Latihan: tambahkan jarak tunda latensi 0,06 s dari Bab 1C pada perhitungan jarak henti total.</p>
  <h4>Batas Cakupan</h4><p>Asumsi perlambatan konstan berlaku pada lantai datar dengan gesekan cukup; lantai licin memerlukan penurunan nilai a_max efektif.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan anggaran latensi (Bab 1C) dengan pemilihan trajektori optimal pada Bab 8C. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien perlambatan spesifikasi pabrik tanpa memperhitungkan tambahan beban muatan dan gesekan lantai yang lebih rendah.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Objektif DWA: Heading, Clearance, dan Velocity</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan pasangan kecepatan terbaik melalui pembobotan tiga kriteria komplementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dan menala bobot fungsi objektif DWA untuk menyeimbangkan kecepatan laju, arah tujuan, dan jarak aman.</p>
  <h4>Poin bahasan</h4><p>Komponen heading (keselarasan arah akhir trajektori terhadap tujuan/jalur global); komponen clearance (jarak bebas terhadap rintangan terdekat); komponen velocity (mendorong robot bergerak cepat bila aman); pentingnya normalisasi ketiga suku sebelum dijumlahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi skor total G(v, omega) = alpha * heading(v, omega) + beta * dist(v, omega) + gamma * velocity(v, omega), dengan alpha, beta, gamma bobot positif yang telah dinormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penalaan bobot: (1) normalisasi masing-masing skor ke rentang [0, 1]; (2) naikkan beta jika robot terlalu menyerempet rintangan; (3) naikkan alpha jika robot terlalu ragu atau menyimpang dari jalur global; (4) naikkan gamma jika robot terlalu lambat di ruang terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Di koridor ramai orang, insinyur menaikkan bobot clearance agar robot menjaga jarak aman meski harus melambat, lalu saat keluar ke gudang kosong bobot velocity mendorong robot kembali ke kecepatan jelajah. Latihan: hitung skor total tiga kandidat kecepatan dengan bobot (0,4; 0,4; 0,2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi pengendali MPC nonlinear atau MPPI berbasis GPU.</p>
  <h4>Keterkaitan</h4><p>Meneruskan saringan jendela aman (Bab 8B) dan diintegrasikan dengan pelacakan jalur global (Bab 5). Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan heading (radian), dist (meter), dan velocity (m/s) secara mentah tanpa normalisasi sehingga salah satu suku mendominasi secara tidak sengaja.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan Perencana Global dengan Pengendali Lokal DWA</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme umpan titik sasaran sementara (local lookahead) dari rute global ke DWA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan jalur global hasil A* dengan DWA melalui titik pandang depan (lookahead) dan mekanisme pemulihan jalur.</p>
  <h4>Poin bahasan</h4><p>Pemilihan sub-goal pada jarak lookahead sepanjang jalur global; deteksi rintangan dinamis yang belum tercantum di peta statis; pemicuan perencanaan ulang global bila jalur lokal terblokir selama beberapa detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Lookahead distance l_d (m) adalah jarak sepanjang rute global tempat target sementara diproyeksikan bagi pengendali lokal agar robot bergerak halus mengikuti tikungan tanpa terpaku pada tujuan akhir jauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) ambil jalur global dari Bab 5; (2) perbarui local costmap dari sensor terkini (10-20 Hz); (3) pilih titik lookahead pada jarak l_d di depan posisi robot; (4) jalankan DWA menuju titik tersebut; (5) jika tidak ada kandidat aman selama T_fail, minta rencana global baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot menghadapi palet sementara yang diletakkan di tengah koridor. DWA segera menggeser arah lokal melewati celah samping; jika celah terlalu sempit dan DWA gagal mencari kandidat aman selama 2 detik, perencana global A* menghitung rute memutar melalui lorong sebelah. Latihan: analisis dampak jika l_d dipasang terlalu pendek (0,15 m) vs terlalu jauh (5,0 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan khusus plugin controller server di luar parameter inti DWA.</p>
  <h4>Keterkaitan</h4><p>Merupakan inti arsitektur hibrida yang dirakit utuh pada studi kasus Bab 18. Sumber: (Macenski et al., 2022; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Memberi DWA koordinat tujuan akhir di ruangan lain secara langsung sehingga robot terpancing lurus menabrak dinding pemisah antar-ruangan.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan DWA dan Pengantar Alternatif Modern (TEB/MPPI)</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman batas gerak DWA dan pengenalan singkat pengendali lokal lanjutan untuk navigasi lincah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi situasi saat DWA kurang optimal serta mengenal peran Timed Elastic Band (TEB) dan MPPI secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Kelemahan DWA pada manuver mundur-maju sempit dan robot non-lingkaran memanjang; ide dasar TEB yang mengoptimalkan pita waktu-ruang; ide dasar MPPI yang menyampel ribuan rollout trajektori; kriteria kapan cukup memakai DWA.</p>
  <h4>Definisi &amp; notasi</h4><p>Timed Elastic Band (TEB) memformulasikan lintasan lokal sebagai pita elastis konfigurasi dan selang waktu yang dioptimalkan terhadap rintangan; MPPI menggunakan penyampelan stokastik berbobot biaya pada horison prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan tingkat pengantar: (1) robot diferensial kompak dan lingkungan sedang -&gt; DWA memadai dan hemat CPU; (2) forklift atau robot memanjang ber-radius putar lebar -&gt; pertimbangkan TEB atau pengendali sadar jejak persegi panjang; (3) robot berkecepatan tinggi dengan CPU/GPU kuat -&gt; pertimbangkan MPPI.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk robot edukasi bulat berjari-jari 0,25 m di laboratorium, DWA jauh lebih mudah ditala dan hemat daya ketimbang mengaktifkan MPPI penuh. Latihan: buat tabel perbandingan singkat DWA dan TEB pada aspek kebutuhan komputasi dan kemampuan manuver parkir.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan optimasi kuadratik TEB maupun teori kontrol optimal stokastik MPPI.</p>
  <h4>Keterkaitan</h4><p>Menutup blok perencanaan dan navigasi (Bab 4-8) serta membuka blok persepsi visual pada Bab 9. Sumber: (Macenski et al., 2022; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengganti DWA ke algoritma yang lebih berat padahal akar kegagalan hanyalah ukuran resolusi costmap dan radius inflasi yang tidak konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Persepsi Visual dan Deteksi Objek untuk Robotika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara robot memahami citra kamera melalui ekstraksi informasi dasar, kalibrasi, serta penggunaan detektor objek terlatih untuk mengenali posisi benda di ruang 2D.</p>
  <details>
  <summary><h3>A. Model Kamera Lubang Jarum (Pinhole) dan Kalibrasi Intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Hubungan geometris antara titik 3D di dunia nyata dan koordinat piksel pada sensor citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan proyeksi titik 3D ke koordinat piksel 2D menggunakan matriks intrinsik kamera K serta memahami distorsi lensa.</p>
  <h4>Poin bahasan</h4><p>Panjang fokus efektif (f_x, f_y) dalam piksel; titik utama citra (c_x, c_y); parameter distorsi radial dan tangensial lensa; prosedur kalibrasi kamera memakai papan catur (checkerboard) untuk memperoleh matriks K.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks intrinsik kamera K adalah matriks segitiga atas 3 x 3 berisi f_x, f_y, c_x, dan c_y; hubungan proyeksi perspektif memetakan titik 3D (X, Y, Z) pada bingkai kamera ke piksel (u, v) = (f_x * X/Z + c_x, f_y * Y/Z + c_y).</p>
  <h4>Rumus &amp; prosedur</h4><p>u = f_x * (X / Z) + c_x; v = f_y * (Y / Z) + c_y. Prosedur kalibrasi: (1) cetak papan catur datar dengan ukuran kotak akurat; (2) ambil 15-25 foto dari berbagai sudut dan jarak; (3) estimasi K dan koefisien distorsi; (4) simpan hasil dalam berkas YAML kalibrasi ROS 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kamera dengan f_x = f_y = 600 piksel dan titik pusat (320, 240), objek di X = 0,12 m, Y = -0,06 m, Z = 0,80 m terproyeksi ke piksel u = 410 dan v = 195. Latihan: hitung ulang koordinat piksel apabila jarak kedalaman Z berkurang setengahnya menjadi 0,40 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan teori proyeksi kamera mata ikan (fisheye) atau stereo rectification penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib untuk estimasi pose 3D (Bab 10) dan visual servoing IBVS (Bab 12). Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter intrinsik perkiraan pabrik tanpa kalibrasi ulang sehingga terjadi galat sistematis saat menghitung ukuran atau jarak benda.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Objek 2D: Bounding Box, Skor Kepercayaan, dan IoU</h3></summary>
  <p><strong>Catatan:</strong> Cara kerja dan metrik evaluasi keluaran model deteksi objek satu tahap untuk persepsi robotika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung metrik Intersection over Union (IoU) antara dua kotak pembatas dan memahami peran ambang kepercayaan serta NMS.</p>
  <h4>Poin bahasan</h4><p>Format keluaran detektor (kelas, skor kepercayaan, kotak pembatas [x1, y1, x2, y2]); penyaringan prediksi lemah memakai ambang kepercayaan; eliminasi kotak ganda memakai Non-Maximum Suppression (NMS); metrik IoU dan mAP singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Intersection over Union (IoU) adalah rasio luas irisan terhadap luas gabungan antara kotak prediksi A dan kotak acuan B, bernilai pada rentang [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>IoU(A, B) = Luas(A irisan B) / Luas(A gabungan B) = Luas_irisan / (Luas(A) + Luas(B) - Luas_irisan). Prosedur NMS: urutkan kotak berdasarkan skor tertinggi, lalu buang kotak sekelas yang memiliki IoU &gt; ambang NMS (umumnya 0,45-0,50).</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui kotak A = [10, 10, 50, 50] (luas 40 * 40 = 1.600 px^2) dan kotak B = [30, 20, 70, 60] (luas 40 * 40 = 1.600 px^2). Irisannya adalah [30, 20, 50, 50] seluas 20 * 30 = 600 px^2. Luas gabungan = 1.600 + 1.600 - 600 = 2.600 px^2, sehingga IoU = 600 / 2.600 = 0,2308. Latihan: tentukan apakah kotak B akan dihapus oleh NMS jika ambang batas ditetapkan 0,45.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal jaringan konvolusi atau teknik pelatihan YOLO/DETR mendalam (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan deteksi awal untuk ekstraksi kedalaman dan estimasi pose pada Bab 10. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memasang ambang kepercayaan terlalu rendah (mis. 0,1) untuk memaksimalkan deteksi sehingga memicu perintah genggaman palsu pada bayangan atau latar.</p>
  </details>
  <details>
  <summary><h3>C. Segmentasi Instansi Pengantar untuk Memisahkan Objek dari Latar</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan masker piksel presisi dibanding kotak pembatas guna menghindari piksel meja saat estimasi genggaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keluaran bounding box, segmentasi semantik, dan segmentasi instansi serta memilihnya sesuai kebutuhan manipulasi robot.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan kotak pembatas pada objek miring atau bertumpuk; perbedaan segmentasi semantik (label kelas saja) dengan segmentasi instansi (label unik per objek); pemanfaatan masker biner untuk memotong data kedalaman (point cloud) objek.</p>
  <h4>Definisi &amp; notasi</h4><p>Segmentasi instansi menghasilkan masker biner per objek terpisah sehingga piksel latar belakang dan objek lain di dalam bounding box tidak tercampur dalam pemrosesan lanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) jalankan inferensi segmentasi instansi pada citra RGB; (2) lakukan erosi ringan 1-2 piksel pada tepi masker untuk membuang derau batas kedalaman; (3) gunakan masker tersebut untuk mengambil hanya titik 3D objek sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengambil botol yang diletakkan diagonal di samping kotak, kotak pembatas memuat banyak piksel meja dan kotak sebelah. Segmentasi instansi mengisolasi tepat siluet botol sehingga posisi pusat objek menjadi jauh lebih akurat. Latihan: pilih jenis keluaran visual yang paling hemat untuk pemetaan jalan kosong versus pemetikan buah bertumpuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan arsitektur segmentasi penuh atau augmentasi dataset berskala besar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan masker bersih bagi pemrosesan point cloud pada Bab 10B dan Bab 11. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Mengambil tepi masker segmentasi tanpa pemangkasan ringan sehingga loncatan kedalaman latar belakang ikut masuk ke rata-rata posisi objek.</p>
  </details>
  <details>
  <summary><h3>D. Tukar-Tambah Akurasi Deteksi vs Kecepatan Inferensi di Perangkat Tepi</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian ukuran model dan format kuantisasi agar memenuhi anggaran latensi siklus robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kompromi ukuran resolusi masukan dan presisi angka (FP32, FP16, INT8) berdasarkan target FPS dan akurasi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh resolusi citra (mis. 640x480 vs 320x320) terhadap deteksi objek kecil dan waktu inferensi; perbedaan eksekusi CPU, GPU mini, dan akselerator tepi; evaluasi konsistensi frame-rate pada beban kerja nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi inferensi menyatakan jumlah bit per bobot model (FP32: 32-bit, FP16: 16-bit, INT8: 8-bit); penurunan presisi mengurangi kebutuhan memori dan mempercepat hitungan dengan potensi penurunan tipis akurasi mAP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan model: (1) tetapkan batas atas t_inf dari anggaran latensi (Bab 1C); (2) uji tiga varian model (kecil, sedang, besar) pada perangkat target; (3) pilih model terakurat yang masih memiliki t_inf di bawah batas persentil ke-95.</p>
  <h4>Contoh &amp; latihan</h4><p>Model deteksi besar mencapai mAP 0,58 namun memakan 85 ms sehingga melampaui anggaran 25 ms dari Bab 1C. Beralih ke varian kecil ber-kuantisasi FP16 menurunkan t_inf ke 18 ms dengan mAP 0,53 yang tetap cukup untuk aplikasi pemilah besar. Latihan: evaluasilah apakah kamera 60 Hz bermanfaat jika waktu inferensi masih 40 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kernel CUDA atau perancangan arsitektur pemangkasan (pruning) jaringan saraf.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran latensi (Bab 1C) dengan kebutuhan pita lebar ROS 2 (Bab 16C). Sumber: (Corke et al., 2023; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kecepatan deteksi hasil pengujian pada GPU desktop kelas atas sebagai acuan kinerja di komputer mini onboard.</p>
  </details>
  <details>
  <summary><h3>E. Dataset Domain Robotika, Pencahayaan, dan Validasi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa model publik serbaguna sering gagal di lantai pabrik serta cara menyusun uji validasi realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang protokol pengumpulan data dan pengujian ketahanan detektor visual terhadap variasi cahaya, sudut pandang, dan latar pabrik.</p>
  <h4>Poin bahasan</h4><p>Pergeseran domain (domain shift) akibat perbedaan sudut kamera robot, silau logam, dan bayangan konveyor; pentingnya membagi data latih-uji berdasarkan sesi perekaman (bukan acak per bingkai video); pemantauan metrik false positive untuk mencegah gerakan salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain shift adalah penurunan kinerja model saat distribusi citra operasi nyata berbeda signifikan dari citra pelatihan yang dipakai sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi minimal: (1) rekam data uji pada minimal 3 kondisi pencahayaan (pagi, siang, lampu buatan); (2) sertakan objek yang terpotong sebagian dan latar ramai; (3) ukur laju deteksi palsu per menit operasi, bukan sekadar mAP statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Detektor objek yang dilatih dari foto katalog berlatar putih gagal mengenali baut baja berminyak di atas konveyor karet hitam akibat pantulan lampu LED. Penambahan 300 foto domain pabrik memperbaiki ketajaman deteksi secara nyata. Latihan: susun daftar periksa lima kondisi lingkungan sebelum menaruh detektor visual di jalur produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa manajemen dataset MLOps terdistribusi atau pipeline anotasi otomatis skala perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keandalan persepsi 2D sebelum melangkah ke estimasi pose 3D di Bab 10 dan validasi sim-to-real di Bab 19A. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Mengacak bingkai video berurutan ke himpunan latih dan uji sekaligus sehingga akurasi pengujian tampak tinggi palsu karena kebocoran data (data leakage).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Estimasi Pose 3D Objek dan Representasi Point Cloud Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengangkat informasi objek 2D menjadi koordinat dan orientasi 3D menggunakan sensor kedalaman serta pemrosesan awal awan titik.</p>
  <details>
  <summary><h3>A. Deproyeksi Piksel RGB-D menjadi Titik 3D di Kerangka Kamera</h3></summary>
  <p><strong>Catatan:</strong> Pembalikan model lubang jarum dengan data kedalaman Z terukur untuk memperoleh posisi ruang (X, Y, Z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat 3D objek di kerangka kamera dari pasangan koordinat piksel (u, v) dan nilai kedalaman Z.</p>
  <h4>Poin bahasan</h4><p>Keselarasan citra warna dan kedalaman (RGB-D alignment/registration); sumber galat kedalaman pada permukaan hitam, transparan, dan reflektif; satuan meter pada representasi standar robotika.</p>
  <h4>Definisi &amp; notasi</h4><p>Deproyeksi adalah pemetaan balik titik citra (u, v) dengan kedalaman terukur Z &gt; 0 (m) menjadi vektor 3D P_c = [X, Y, Z]^T di kerangka kamera memakai parameter intrinsik (f_x, f_y, c_x, c_y).</p>
  <h4>Rumus &amp; prosedur</h4><p>X = (u - c_x) * Z / f_x; Y = (v - c_y) * Z / f_y; Z = Z_terukur (m). Prosedur: ambil median kedalaman dari jendela 5x5 piksel atau masker ter-erosi agar tahan terhadap nilai nol (NaN) atau derau sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak terdeteksi di (u, v) = (410, 195) pada kamera f_x = f_y = 600, (c_x, c_y) = (320, 240) dengan median kedalaman Z = 0,80 m. Diperoleh X = (410 - 320) * 0,80 / 600 = 0,12 m dan Y = (195 - 240) * 0,80 / 600 = -0,06 m. Latihan: hitung ulang (X, Y, Z) bila kedalaman terbaca 1,20 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi kedalaman stereo pasif atau algoritma disparity matching.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan model proyeksi kamera Bab 9A dan menjadi masukan point cloud pada Bab 10B. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Membaca satu nilai piksel tunggal tepat di pusat bounding box yang kebetulan bernilai nol (hilang kedalaman) sehingga menghasilkan koordinat (0, 0, 0).</p>
  </details>
  <details>
  <summary><h3>B. Penyaringan Point Cloud: Voxel Grid, Pass-Through, dan Pemisahan Bidang Meja</h3></summary>
  <p><strong>Catatan:</strong> Pra-pemrosesan ringan untuk memangkas ribuan titik mentah menjadi awan titik objek yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rangkaian penyaringan point cloud guna mengisolasi titik objek di atas permukaan meja atau lantai.</p>
  <h4>Poin bahasan</h4><p>Pemotongan jarak menggunakan pass-through filter; penurunan kepadatan titik (downsampling) dengan voxel grid berukuran tetap (mis. 0,005 m); pembuangan titik pencilan (statistical outlier removal); pemisahan bidang datar meja dengan RANSAC plane fitting.</p>
  <h4>Definisi &amp; notasi</h4><p>Voxel grid membagi ruang 3D menjadi kubus kecil bersisi s_v (m) lalu mengganti semua titik di dalam satu kubus dengan satu titik pusatnya; RANSAC memperkirakan persamaan bidang ax + by + cz + d = 0 secara tahan terhadap titik pengganggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur isolasi objek: (1) pass-through filter z dalam [0,3; 1,5] m; (2) voxel grid downsampling s_v = 0,005 m; (3) estimasi bidang meja memakai RANSAC dengan ambang inlier 0,01 m lalu buang inlier meja; (4) kelompokkan sisa titik (Euclidean clustering).</p>
  <h4>Contoh &amp; latihan</h4><p>Kamera RGB-D menghasilkan 307.200 titik per bingkai. Setelah dipotong jarak dan disampel dengan voxel 5 mm, jumlah titik turun menjadi sekitar 12.000 sehingga proses pemisahan bidang meja berjalan lancar dalam waktu beberapa milidetik. Latihan: uraikan dampak jika s_v dipilih terlalu besar (0,08 m) untuk objek kecil seperti mur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan mesh permukaan Poisson atau rekonstruksi TSDF skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan klaster titik bersih untuk estimasi sumbu utama (Bab 10C) dan pemilihan genggaman (Bab 11). Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan RANSAC atau pengelompokan klaster pada seluruh point cloud mentah resolusi tinggi sehingga siklus persepsi melampaui anggaran latensi Bab 1C.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Orientasi Objek Menggunakan PCA dan Bounding Box Berorientasi</h3></summary>
  <p><strong>Catatan:</strong> Penentuan sumbu panjang dan arah hadap benda simetris sederhana tanpa jaringan estimasi pose berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara Principal Component Analysis (PCA) pada awan titik objek mengekstrak pusat massa dan orientasi utama.</p>
  <h4>Poin bahasan</h4><p>Perhitungan centroid dari rata-rata titik klaster; matriks kovariansi 3x3 sebaran titik; vektor eigen sebagai sumbu utama objek (panjang, lebar, tebal); batas metode PCA pada objek bulat atau ber-simetri lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>Centroid p_bar = (1/N) sum(p_i); matriks kovariansi C = (1/N) sum((p_i - p_bar)(p_i - p_bar)^T). Vektor eigen berpadanan dengan nilai eigen terbesar menunjukkan arah dimensi terpanjang objek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi: (1) hitung centroid p_bar; (2) bentuk matriks kovariansi C 3x3; (3) hitung dekomposisi eigen; (4) pastikan orientasi sumbu kanan (determinan matriks rotasi = +1) agar tidak terjadi pembalikan cermin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada balok kayu memanjang di atas meja, nilai eigen terbesar menunjukkan sumbu sejajar panjang balok sehingga rahang gripper sejajar dapat diarahkan tegak lurus sumbu panjang tersebut untuk genggaman stabil. Latihan: jelaskan mengapa PCA tidak cukup untuk menentukan orientasi bagian depan-belakang sebuah cangkir tanpa memperhatikan gagangnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma estimasi pose 6D berbasis deep learning seperti FoundationPose atau DenseFusion.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar geometris untuk penentuan pose pra-genggam di Bab 11 dan PBVS di Bab 13. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa aturan tangan kanan pada vektor eigen sehingga matriks rotasi hasil PCA bersifat pantulan (det = -1) dan membuat perencana gerak gagal.</p>
  </details>
  <details>
  <summary><h3>D. Registrasi Point Cloud dengan Iterative Closest Point (ICP) Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan awan titik hasil pengamatan dengan model CAD objek referensi secara iteratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur iterasi ICP (korespondensi titik terdekat dan optimasi transformasi kaku) beserta ketergantungannya pada tebakan awal.</p>
  <h4>Poin bahasan</h4><p>Masalah penyelarasan dua awan titik sumber dan target; pencarian pasangan titik terdekat; minimisasi kuadrat jarak titik-ke-titik atau titik-ke-bidang; risiko konvergensi ke minimum lokal apabila pose awal meleset jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>ICP adalah prosedur iteratif untuk mencari matriks transformasi kaku (R, t) dalam SE(3) yang meminimalkan rata-rata kuadrat jarak antara awan titik hasil sensor dan model referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah satu iterasi ICP: (1) untuk tiap titik q_i di awan sumber, cari titik terdekat p_i di model target; (2) hitung (R, t) yang meminimalkan sum ||R * q_i + t - p_i||^2; (3) terapkan (R, t); (4) ulangi hingga perubahan galat &lt; ambang atau iterasi maksimum tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah posisi kasar suatu rumah bantalan diperoleh dari centroid deteksi (Bab 10A), ICP menyempurnakan orientasinya terhadap model CAD dalam beberapa iterasi agar tepat masuk ke toleransi perakitan. Latihan: identifikasi penyebab ICP gagal menyelaraskan dua potongan benda berbentuk silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma registrasi global bebas tebakan awal seperti FPFH+TEASER++ secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan persepsi 3D (Bab 10B-10C) ke pengendalian posisi berbasis pose pada Bab 13. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan ICP tanpa menyaring outlier atau tanpa pose awal yang wajar sehingga transformasi melenceng dan mengunci pada bagian permukaan yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Kamera-ke-Robot (Hand-Eye Calibration)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan transformasi tetap antara kerangka optik kamera dan kerangka dasar atau ujung lengan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi eye-in-hand dan eye-to-hand serta memahami prinsip penyelesaian persamaan kalibrasi AX = XB.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi eye-to-hand (kamera diam menatap meja kerja) versus eye-in-hand (kamera terpasang di pergelangan lengan); penggunaan papan kalibrasi atau tag fiducial pada beberapa pose robot; pembaruan transformasi statis di tf2.</p>
  <h4>Definisi &amp; notasi</h4><p>Hand-eye calibration menentukan matriks transformasi kaku konstan X dalam SE(3) yang menghubungkan kerangka kamera terhadap pangkal robot (base_link) atau flensa alat (tool0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengambilan data: (1) gerakkan robot ke 12-20 pose berbeda yang mencakup variasi rotasi pada ketiga sumbu; (2) catat pose flensa dari kinematika maju dan pose marker dari kamera; (3) pecahkan persamaan AX = XB; (4) validasi dengan galat proyeksi ulang di bawah beberapa milimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel penyortir paket memakai kamera eye-to-hand di atas konveyor sehingga robot tetap bisa memantau kedatangan barang baru saat lengan sedang bergerak meletakkan barang sebelumnya. Latihan: tentukan apakah aplikasi pengelasan di dalam celah sempit lebih cocok memakai eye-in-hand atau eye-to-hand.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimasi kuaternion ganda untuk solusi tertutup AX = XB.</p>
  <h4>Keterkaitan</h4><p>Wajib diselesaikan sebelum koordinat deteksi Bab 10 diubah ke kerangka robot menggunakan tf2 pada Bab 17. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Mengambil seluruh sampel kalibrasi hanya dengan menggeser posisi translasi (X, Y, Z) tanpa variasi rotasi sehingga sistem persamaan tidak teridentifikasi unik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pembelajaran Mesin untuk Grasping dan Pemilihan Titik Genggam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip dasar pemilihan pose genggaman berbasis geometri kontak dan model pembelajaran mesin tingkat pengantar tanpa mengulang mekanika desain gripper di Buku 36.</p>
  <details>
  <summary><h3>A. Representasi Pose Genggaman (Grasp Pose) 4-DoF vs 6-DoF</h3></summary>
  <p><strong>Catatan:</strong> Cara menyatakan posisi, orientasi pendekatan, dan bukaan rahang agar dapat diprediksi oleh algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan representasi genggaman planar atas (4-DoF) dari genggaman ruang penuh (6-DoF) sesuai kompleksitas objek dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Parameter genggaman planar (x, y, z, theta_z, lebar w); parameter genggaman 6-DoF penuh pada SE(3) dengan vektor pendekatan fleksibel; pemisahan pose pra-genggam (pre-grasp) untuk menghindari tabrakan sebelum rahang menutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Grasp pose g menyatakan transformasi tujuan pusat alat (TCP) saat rahang menutup pada objek, ditambah lebar bukaan w (m); pada pendekatan 4-DoF, sumbu pendekatan selalu vertikal sejajar sumbu Z dunia (top-down grasp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan pre-grasp: hitung posisi mundur sebesar jarak pendekatan d_app (mis. 0,08-0,12 m) sepanjang sumbu negatif vektor pendekatan z_g: p_pre = p_grasp - d_app * z_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja penyortiran datar berisi kotak kemasan, genggaman 4-DoF top-down cukup cepat dan akurat. Namun untuk mengambil botol yang roboh rapat di sisi dinding wadah, genggaman 6-DoF miring diperlukan agar buku jari tidak menabrak dinding. Latihan: tuliskan parameter pose pre-grasp dan grasp vertikal untuk kotak setinggi 0,06 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanik rahang, kekuatan material jari, atau gripper vakum (rujuk Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menggunakan estimasi posisi objek Bab 10 sebagai dasar pencarian pose genggam. Sumber: (Lynch &amp; Park, 2017; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Mengirim lengan langsung ke pose genggaman akhir dari samping tanpa melewati pose pre-grasp sehingga jari menggeser jatuh objek sebelum menutup.</p>
  </details>
  <details>
  <summary><h3>B. Kerucut Gesekan, Form Closure, dan Gaya Normal Minimum</h3></summary>
  <p><strong>Catatan:</strong> Dasar fisika kontak yang menentukan apakah genggaman terprediksi akan menahan benda atau selip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut kerucut gesekan dan gaya jepit normal minimum pada gripper dua jari paralel untuk menahan benda terhadap gravitasi.</p>
  <h4>Poin bahasan</h4><p>Konsep force closure dan form closure pada kontak jari; koefisien gesek statis mu antara permukaan jari dan objek; sudut kerucut gesekan arctan(mu); alasan perlunya faktor keamanan SF dalam perhitungan gaya jepit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerucut gesekan memiliki setengah sudut theta_f = arctan(mu); gaya kontak tidak akan selip selama arah gaya resultan berada di dalam kerucut tersebut. Pada gripper dua jari paralel vertikal, gaya angkat total dari gesekan adalah 2 * mu * F_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat anti-selip vertikal: 2 * mu * F_n &gt;= SF * m * g, sehingga F_n &gt;= (SF * m * g) / (2 * mu) (N), dengan g = 9,81 m/s^2 dan SF faktor keamanan (lazim &gt;= 2,0 untuk memperhitungkan percepatan angkat). Sudut kerucut: theta_f = arctan(mu).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah objek bermassa m = 0,80 kg dijepit gripper dua jari paralel dengan koefisien gesek statis mu = 0,45 dan faktor keamanan SF = 2,0. Maka sudut kerucut gesekan theta_f = arctan(0,45) = 24,23 derajat, dan gaya normal minimum tiap jari adalah F_n = (2,0 * 0,80 * 9,81) / (2 * 0,45) = 15,696 / 0,90 = 17,44 N. Latihan: hitung ulang F_n jika permukaan jari dilapisi karet sehingga mu naik menjadi 0,75.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kontak lunak (soft finger) atau analisis tegangan deformasi benda rapuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan validasi fisika atas keluaran kandidat genggaman berbasis AI pada Bab 11C-11D. Sumber: (Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor percepatan gerak angkat sehingga gaya jepit yang pas-pasan untuk menahan diam justru membuat benda terlepas saat lengan dipercepat ke atas.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Prediksi Genggaman Berbasis Pembelajaran (Grasp Quality Map)</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan model yang langsung memetakan citra kedalaman menjadi skor kualitas genggaman di tiap piksel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur kerja peta kualitas genggaman berbasis citra (seperti konsep GG-CNN atau GraspNet tingkat pengantar).</p>
  <h4>Poin bahasan</h4><p>Perbedaan pendekatan analitis (butuh model CAD objek) dan pendekatan berbasis data (dapat menggenggam objek baru yang belum pernah dilihat); keluaran berupa peta skor kualitas q(u, v), sudut rotasi phi(u, v), dan lebar bukaan w(u, v).</p>
  <h4>Definisi &amp; notasi</h4><p>Grasp quality map Q(u, v) adalah matriks skor dalam [0, 1] yang menyatakan probabilitas keberhasilan genggaman paralel jika rahang berpusat di piksel citra kedalaman (u, v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi genggaman dari peta: (1) lakukan inferensi citra kedalaman untuk menghasilkan peta Q, Phi, dan W; (2) haluskan peta Q dengan filter Gaussian ringan untuk menyingkirkan puncak sesaat; (3) pilih piksel (u*, v*) dengan skor maksimum yang lolos uji bebas tabrakan rahang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak obat dan sebuah sikat gigi yang tidak memiliki file CAD dapat langsung dipetik dengan memilih puncak peta kualitas genggaman pada citra kedalaman dari atas meja. Latihan: sebutkan dua keuntungan dan dua risiko pendekatan berbasis data dibanding berbasis CAD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelatihan arsitektur jaringan konvolusi atau kurasi jutaan label sintetis (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menerima citra kedalaman terkalibrasi (Bab 9A &amp; 10A) dan dievaluasi kinerjanya di Bab 11E. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengeksekusi titik skor Q tertinggi tanpa memeriksa batas jangkauan kinematika lengan atau tabrakan badan gripper dengan tepi wadah.</p>
  </details>
  <details>
  <summary><h3>D. Pemeringkatan Kandidat Genggaman dan Penyaringan Tabrakan</h3></summary>
  <p><strong>Catatan:</strong> Tahap pasca-pemrosesan yang menyaring kandidat genggaman AI terhadap geometri lengan dan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur pemeringkatan kandidat top-K grasp agar hanya pose yang layak secara kinematik dan bebas tabrakan yang dieksekusi.</p>
  <h4>Poin bahasan</h4><p>Mengambil K kandidat skor tertinggi (bukan hanya 1); pemeriksaan kinematika balik (IK) apakah pose berada dalam jangkauan sendi; pemeriksaan tabrakan jari-jari dengan point cloud benda sekitar; pemilihan kandidat terdekat dengan konfigurasi sendi saat ini untuk waktu siklus singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyaringan kelayakan (feasibility filtering) adalah rangkaian uji biner (IK valid, batas sendi aman, bebas tabrakan) yang diterapkan pada daftar kandidat terurut sebelum dikirim ke perencana gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur top-K: (1) urutkan kandidat berdasarkan skor prediksi AI; (2) iterasi dari skor tertinggi; (3) uji keterjangkauan IK; (4) uji tabrakan model gripper pada pose grasp dan pre-grasp; (5) terima kandidat pertama yang lolos seluruh uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat peringkat 1 pada botol yang rapat ke dinding wadah gagal uji tabrakan jari. Sistem secara otomatis berpindah ke kandidat peringkat 3 yang sedikit lebih miring namun sepenuhnya bebas benturan. Latihan: urutkan tiga kriteria penyaringan dari yang paling murah secara komputasi ke yang paling mahal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemecah kinematika balik numerik Newton-Raphson secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran AI Bab 11C dengan perencana gerak RRT-Connect di Bab 6D. Sumber: (Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengembalikan 1 genggaman terbaik dari model AI sehingga seluruh misi gagal setiap kali satu kandidat itu terhalang tepi kotak.</p>
  </details>
  <details>
  <summary><h3>E. Metrik Evaluasi Grasping: Success Rate dan Picks Per Hour</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran keberhasilan genggaman secara objektif di laboratorium maupun lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung metrik tingkat keberhasilan genggaman (success rate) dan memisahkan kegagalan persepsi dari kegagalan kendali atau mekanik.</p>
  <h4>Poin bahasan</h4><p>Definisi keberhasilan angkat-dan-tahan (mis. terangkat 0,15 m dan bertahan 3 detik tanpa selip); laju petik per jam (PPH); kategorisasi akar masalah kegagalan (deteksi meleset, IK gagal, selip saat angkat, tabrakan wadah).</p>
  <h4>Definisi &amp; notasi</h4><p>Grasp Success Rate (GSR) = (jumlah percobaan berhasil / total percobaan) x 100 persen; Mean Picks Per Hour (MPPH) menghitung rata-rata jumlah objek berhasil dipindahkan dalam satu jam operasi kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>GSR = (N_sukses / N_total) * 100%. Prosedur audit percobaan: lakukan minimal 50 percobaan pada objek uji bervariasi dan catat kategori kegagalan tiap percobaan gagal agar perbaikan tepat sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 50 uji petik acak, 43 berhasil, 4 gagal akibat selip saat percepatan angkat, dan 3 gagal karena tabrakan dengan wadah. Diperoleh GSR = 86 persen, dengan prioritas perbaikan pertama pada gaya jepit/lapisan karet jari bukan pada model deteksi. Latihan: identifikasi penyebab kegagalan dominan dari tabel log uji coba.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji ketahanan fatigue gripper atau standar sertifikasi keandalan mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi sebelum beralih ke kendali visual loop tertutup (visual servoing) di Bab 12. Sumber: (Lynch &amp; Park, 2017; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat jumlah gagal tanpa memisahkan apakah penyebabnya deteksi kamera yang meleset, genggaman selip, atau jalur gerak menabrak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Visual Servoing: IBVS dan Matriks Interaksi Citra</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kendali robot loop tertutup yang menggunakan kesalahan posisi fitur langsung pada bidang citra kamera sebagai sinyal umpan balik.</p>
  <details>
  <summary><h3>A. Konsep Dasar Visual Servoing (Look-and-Move vs Direct)</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan umpan balik kamera secara kontinu untuk memandu robot menuju target secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kendali open-loop look-then-move dari closed-loop visual servoing serta peran kamera pada masing-masing skema.</p>
  <h4>Poin bahasan</h4><p>Kelemahan pendekatan look-then-move terhadap galat kalibrasi hand-eye; konsep umpan balik kesalahan visual s(t) - s* secara terus-menerus; klasifikasi berdasarkan tempat kamera (eye-in-hand vs eye-to-hand) dan ruang kesalahan (IBVS vs PBVS).</p>
  <h4>Definisi &amp; notasi</h4><p>Visual servoing adalah teknik kendali umpan balik yang menghitung kecepatan kamera v_c (6-vektor kecepatan linier dan sudut) dari kesalahan fitur visual e(t) = s(t) - s*, dengan s* fitur citra target yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum kendali proporsional dasar: e(t) = s(t) - s*; kecepatan kamera target v_c = -lambda * L_e^+ * e(t), di mana lambda &gt; 0 penguatan kendali dan L_e^+ pseudoinvers matriks interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tugas penyelarasan konektor presisi, robot yang hanya memakai look-then-move sering meleset 2-3 mm akibat kelenturan mekanis. Visual servoing mengoreksi sisa galat tersebut secara terus-menerus sampai fitur lubang di citra tepat berimpit dengan target. Latihan: sebutkan satu keunggulan utama IBVS dibanding look-then-move saat benda bergerak pelan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika aktuator tingkat torsi atau kendali impedansi berbasis gaya.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan model kamera lubang jarum Bab 9A menuju perhitungan matriks interaksi pada Bab 12B. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penguatan lambda terlalu besar tanpa mempertimbangkan latensi kamera sehingga sistem berosilasi dan fitur keluar dari bidang pandang.</p>
  </details>
  <details>
  <summary><h3>B. Image-Based Visual Servoing (IBVS) dan Matriks Interaksi (Image Jacobian)</h3></summary>
  <p><strong>Catatan:</strong> Hubungan diferensial antara laju perubahan posisi fitur piksel dan kecepatan gerak kamera 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur matriks interaksi L_s untuk satu titik fitur citra dan cara membentuk pseudoinvers untuk minimal tiga titik.</p>
  <h4>Poin bahasan</h4><p>Koordinat citra ternormalisasi (x, y) = ((u - c_x)/f_x, (v - c_y)/f_y); hubungan s_dot = L_s * v_c; dimensi L_s 2x6 untuk satu titik fitur; mengapa minimal 3 titik tak segaris (umumnya 4 titik sudut) diperlukan agar rank penuh untuk mengendalikan 6 DoF.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks interaksi L_s (Image Jacobian) menghubungkan kecepatan kamera 6-vektor v_c = [v_x, v_y, v_z, omega_x, omega_y, omega_z]^T terhadap kecepatan fitur di bidang citra ternormalisasi s_dot = [x_dot, y_dot]^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu titik fitur ternormalisasi (x, y) dengan kedalaman Z: baris pertama L_s = [-1/Z, 0, x/Z, x*y, -(1+x^2), y]; baris kedua L_s = [0, -1/Z, y/Z, 1+y^2, -x*y, -x]. Gabungkan beberapa titik menjadi matriks 2k x 6 lalu hitung pseudoinvers Moore-Penrose L_s^+.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengendalikan 6 derajat kebebasan ujung lengan menggunakan sudut persegi panjang (4 titik fitur), terbentuk matriks interaksi berukuran 8 x 6 yang ber-rank penuh dan memberikan arah gerak konvergen yang mulus. Latihan: jelaskan mengapa hanya 1 titik fitur (2 baris persamaan) tidak dapat mengendalikan rotasi roll kamera.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode berbasis momen citra (image moments) atau direct photometric visual servoing.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar contoh numerik kesalahan fitur IBVS pada Bab 12C dan perbandingan dengan PBVS di Bab 13. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan koordinat piksel mentah (u, v) dengan koordinat ternormalisasi (x, y) saat memasukkan ke rumus matriks interaksi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Kesalahan Fitur dan Proyeksi pada IBVS</h3></summary>
  <p><strong>Catatan:</strong> Contoh kuantitatif pemetaan posisi target 3D ke kesalahan piksel di bidang citra kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung proyeksi fitur citra (u, v) dan kesalahan piksel (e_u, e_v) relatif terhadap target pusat citra.</p>
  <h4>Poin bahasan</h4><p>Penerapan parameter intrinsik kamera; tanda positif/negatif kesalahan pada sumbu horizontal u (ke kanan) dan vertikal v (ke bawah); penggunaan galat ternormalisasi dalam perhitungan hukum kendali proporsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan fitur piksel terhadap titik target (u*, v*) adalah e_u = u - u* dan e_v = v - v* (piksel). Norma galat ||e|| = sqrt(e_u^2 + e_v^2) digunakan sebagai kriteria konvergensi penghentian servoing.</p>
  <h4>Rumus &amp; prosedur</h4><p>u = f_x * (X / Z) + c_x; v = f_y * (Y / Z) + c_y; e_u = u - u*; e_v = v - v*. Servoing dihentikan ketika ||e|| &lt; e_tol (mis. 3 piksel).</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui kamera f_x = f_y = 600 piksel dengan pusat target (u*, v*) = (c_x, c_y) = (320, 240). Objek berada di X = 0,12 m, Y = -0,06 m, Z = 0,80 m. Diperoleh u = 600 * (0,12 / 0,80) + 320 = 410,0 piksel dan v = 600 * (-0,06 / 0,80) + 240 = 195,0 piksel. Kesalahan fitur: e_u = 410,0 - 320 = +90,0 piksel dan e_v = 195,0 - 240 = -45,0 piksel. Latihan: tentukan arah gerak kamera (kiri/kanan, atas/bawah) agar objek bergerak ke pusat citra.</p>
  <h4>Batas Cakupan</h4><p>Contoh mengasumsikan sumbu Z optik sejajar jarak objek dan tanpa distorsi lensa besar.</p>
  <h4>Keterkaitan</h4><p>Menyambung model proyeksi Bab 9A dengan studi kasus perataan kamera Bab 12D. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda pada kecepatan translasi kamera akibat keliru memahami arah sumbu v yang mengarah ke bawah pada standar citra.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Estimasi Kedalaman Z pada Matriks Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh galat taksiran kedalaman terhadap kestabilan dan arah konvergensi IBVS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kesalahan estimasi Z mempengaruhi ukuran langkah serta kestabilan gerak pada IBVS.</p>
  <h4>Poin bahasan</h4><p>Pilihan memakai kedalaman aktual Z(t), kedalaman target konstan Z*, atau rata-rata (L_s + L_s*)/2; ketahanan IBVS terhadap sedikit galat kalibrasi intrinsik dan Z dibandingkan PBVS; efek melenceng apabila Z mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>L_s* adalah matriks interaksi yang dievaluasi sekali pada pose target dengan kedalaman Z*; pendekatan approximation ini menghindari pembaruan estimasi Z tiap bingkai namun tetap stabil di sekitar pose tujuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pilihan matriks: (1) L_s(t) aktual (butuh sensor kedalaman tiap siklus); (2) L_s* konstan (ringan dan stabil dekat tujuan); (3) rata-rata 0,5 * (L_s + L_s*) untuk lintasan lebih seimbang di citra maupun ruang 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kamera RGB tunggal tanpa sensor kedalaman, estimasi konstan Z* = 0,40 m untuk merapatkan ujung obeng ke lubang sekrup tetap konvergen secara mulus selama error rotasi awal tidak terlalu besar. Latihan: bandingkan dampak bila Z* diperkirakan 2 kali lebih besar versus 2 kali lebih kecil daripada jarak sebenarnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian stabilitas Lyapunov penuh untuk matriks L_s*.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar memahami kendala gerak klasik IBVS pada Bab 12E. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembacaan kedalaman mentah tanpa batas bawah (clamp) sehingga nilai Z yang melonjak mendekati nol menghasilkan lonjakan kecepatan kamera tak terhingga.</p>
  </details>
  <details>
  <summary><h3>E. Masalah Retreat Kamera dan Keluar Bidang Pandang (FoV)</h3></summary>
  <p><strong>Catatan:</strong> Fenomena klasik pada IBVS ketika fitur visual justru bergerak keluar lensa saat rotasi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus kamera mundur berlebihan (camera retreat) serta singularitas Chaumette dan langkah mitigasinya.</p>
  <h4>Poin bahasan</h4><p>Mengapa gerak garis lurus di ruang citra tidak selalu menghasilkan gerak lurus nyaman di ruang 3D; kasus rotasi 180 derajat di sekitar sumbu optik yang membuat kamera mundur menjauh; batas bidang pandang (Field of View) kamera.</p>
  <h4>Definisi &amp; notasi</h4><p>Camera retreat adalah perilaku gerak mundur tajam ke belakang sepanjang sumbu Z yang terjadi pada IBVS murni saat orientasi awal berbeda besar terhadap orientasi target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi praktis: (1) batasi rotasi awal sebelum memasuki mode IBVS menggunakan perencana gerak standar; (2) jaga kecepatan maksimum (v_max, omega_max) melalui saturasi; (3) siapkan logika pemulihan berhenti jika fitur hilang dari FoV lebih dari beberapa bingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot diperintahkan memutar 180 derajat menghadap stiker persegi dari dekat, IBVS murni menarik lengan mundur lurus hingga menyentuh batas jangkauan belakang sendi. Penanganan paling praktis adalah memakai gerakan kasar berbasis pose terlebih dahulu baru beralih ke IBVS untuk 10 cm terakhir. Latihan: uraikan mengapa rotasi murni kecil (&lt; 20 derajat) tetap aman bagi IBVS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali hybrid 2.5D visual servoing secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama membandingkan IBVS dengan Position-Based Visual Servoing (PBVS) di Bab 13. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan IBVS murni pada jarak awal jauh dengan beda sudut besar tanpa batas kecepatan atau pemantau kehilangan fitur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Position-Based Visual Servoing (PBVS) dan Perbandingan Kinerja Kontrol Visual</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kendali visual berbasis pose 3D penuh, integrasinya dengan estimasi pose, serta perbandingan praktis antara IBVS dan PBVS.</p>
  <details>
  <summary><h3>A. Arsitektur PBVS dan Kesalahan Pose di Ruang 3D SE(3)</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian langsung berdasarkan perbedaan posisi (X, Y, Z) dan orientasi (roll, pitch, yaw) di ruang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan vektor kesalahan pose 3D untuk translasi dan rotasi pada kendali PBVS.</p>
  <h4>Poin bahasan</h4><p>Penggunaan modul estimasi pose 3D (marker fiducial, ICP, atau detektor pose) di dalam loop kendali; lintasan lurus rapi di ruang Cartesian 3D; kebutuhan akurasi kalibrasi kamera intrinsik dan model objek yang tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PBVS, fitur kendali didefinisikan sebagai vektor pose 3D: kesalahan translasi e_t = t - t* (m) dan kesalahan rotasi dinyatakan dalam representasi sumbu-sudut theta * u (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum kendali translasi dan sudut PBVS: v_c = -lambda_v * e_t dan omega_c = -lambda_w * theta * u, dengan lambda_v dan lambda_w penguatan proporsional positif (1/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot lengan yang memasang komponen berpandu tag AprilTag menghitung pose relatif tag tiap bingkai kamera lalu menggerakkan ujung lengan dalam garis lurus mulus menuju offset perakitan. Latihan: uraikan perbedaan sifat lintasan kamera 3D antara PBVS dan IBVS untuk rotasi besar 90 derajat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan kinematika diferensial eksponensial Lie algebra se(3) tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menggunakan keluaran estimasi pose Bab 10 sebagai sinyal umpan balik kendali visual. Sumber: (Corke et al., 2023; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Memakai selisih langsung sudut Euler (roll/pitch/yaw) sebagai error rotasi di dekat sudut +-90 derajat sehingga memicu lompatan akibat gimbal lock.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas PBVS terhadap Galat Kalibrasi dan Keluar FoV</h3></summary>
  <p><strong>Catatan:</strong> Risiko utama PBVS ketika estimasi pose 3D berisiko membawa objek keluar dari bingkai kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua titik lemah PBVS (ketergantungan kuat pada akurasi pose 3D dan tidak adanya kendali eksplisit di bidang piksel).</p>
  <h4>Poin bahasan</h4><p>Galat kalibrasi intrinsik langsung berubah menjadi bias posisi akhir robot; lintasan lurus kamera 3D tidak menjamin fitur objek tetap terlihat di dalam citra; lonjakan derau estimasi pose pada jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Visibility loss adalah kondisi fitur objek keluar dari batas resolusi kamera selama eksekusi lintasan PBVS karena hukum kendali hanya mengoptimalkan jarak di ruang 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) pastikan kalibrasi intrinsik K akurat dengan galat reproyeksi rata-rata &lt; 0,5 piksel; (2) tapis derau estimasi pose memakai low-pass filter ringan; (3) batasi kecepatan sudut dan pantau status deteksi objek tiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melakukan koreksi rotasi 45 derajat menuju soket, lintasan lurus kamera justru menggeser soket keluar ke tepi kanan citra sehingga umpan balik terputus. Latihan: identifikasi tiga hal yang harus diperiksa apabila PBVS selalu berhenti 8 mm di samping lubang target.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrograman kuadratik kendali berbatas FoV (MPC visual).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelemahan IBVS (Bab 12E) untuk perbandingan menyeluruh pada Bab 13C. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan perintah kecepatan kamera tetap berjalan memakai pose terakhir ketika detektor kehilangan jejak marker.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Perbandingan IBVS vs PBVS vs Hybrid 2.5D</h3></summary>
  <p><strong>Catatan:</strong> Kriteria pemilihan metode visual servoing yang paling tepat untuk tugas industri dan riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan IBVS, PBVS, dan pendekatan hibrida dari segi ketahanan kalibrasi, kealamian lintasan 3D, dan risiko kehilangan fitur.</p>
  <h4>Poin bahasan</h4><p>IBVS tahan terhadap bias kalibrasi intrinsik dan menjaga fitur tetap di citra namun berisiko camera retreat; PBVS menghasilkan lintasan 3D lurus namun rentan kehilangan fitur dan butuh pose 3D akurat; Hybrid 2.5D memisahkan kendali rotasi (berbasis pose) dan translasi (berbasis citra).</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid 2.5D visual servoing menggabungkan satu fitur citra ternormalisasi dengan estimasi perubahan rotasi parsial guna memperoleh stabilitas global sekaligus menjaga objek tetap berada dalam pandangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan praktis: (1) tugas perataan halus tanpa model 3D presisi -&gt; IBVS; (2) tugas dengan tag fiducial/CAD akurat dan ruang bebas luas -&gt; PBVS; (3) rotasi awal besar dengan kebutuhan fitur selalu terlihat -&gt; pendekatan dua tahap (gerak kasar ke pose pra-align lalu IBVS halus).</p>
  <h4>Contoh &amp; latihan</h4><p>Penyelarasan lengan penyolder mikro memakai IBVS agar toleran terhadap sedikit perubahan suhu lensa, sementara docking AGV ke stasiun pengisian memakai PBVS dari pose AprilTag. Latihan: rekomendasikan skema visual servoing untuk robot pemetik buah di pohon.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian matematis penuh untuk kestabilan global metode hibrida 2.5D.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan inti visual servoing sebelum masuk ke paradigma pembelajaran penguatan (Bab 14). Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memilih PBVS hanya karena terasa lebih intuitif padahal tidak tersedia sensor kedalaman atau kalibrasi kamera yang cukup akurat.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Kecepatan Kamera ke Kecepatan Sendi Robot (Jacobian Manipulator)</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan keluaran visual servoing v_c menjadi perintah kecepatan sudut sendi q_dot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur transformasi kecepatan ruang kamera ke ruang sendi robot melalui adjoint transform dan invers Jacobian.</p>
  <h4>Poin bahasan</h4><p>Peran transformasi tetap kamera-ke-flensa (dari hand-eye calibration Bab 10E); Jacobian manipulator J(q) yang memetakan q_dot ke v_e; penanganan singularitas lengan memakai damped least-squares (DLS).</p>
  <h4>Definisi &amp; notasi</h4><p>Damped Least-Squares (DLS) atau invers Levenberg-Marquardt adalah invers aproksimasi J^T (J J^T + k^2 I)^{-1} yang mencegah ledakan kecepatan sendi ketika lengan mendekati posisi singular.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur konversi: (1) transformasikan v_c dari kerangka kamera ke kerangka ujung lengan v_e; (2) hitung q_dot = J_DLS(q) * v_e; (3) terapkan batas kecepatan maksimum tiap sendi q_dot_max sebelum mengirim perintah ke pengemudi motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lengan bergerak lurus menuju objek hingga siku hampir lurus penuh, determinan Jacobian mendekati nol. Dengan faktor redaman k = 0,05 pada DLS, kecepatan sendi tetap halus dan tidak memicu alarm over-speed. Latihan: uraikan bahaya pemakaian invers Jacobian eksak di dekat batas jangkauan penuh robot.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan simbolik matriks Jacobian manipulator 6-DoF tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kalibrasi hand-eye (Bab 10E) dan keluaran IBVS/PBVS (Bab 12-13). Sumber: (Lynch &amp; Park, 2017; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Mengirim kecepatan kamera v_c langsung ke fungsi kendali kerangka pangkal robot (base_link) tanpa memutar vektor sesuai orientasi kamera terkini.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Latensi, Oklusi, dan Deteksi Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Aspek rekayasa perangkat lunak penting agar loop visual servoing aman dijalankan pada robot nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kriteria berhenti yang stabil, filter penghalus keluaran kecepatan, serta pengaman saat objek tertutup sementara.</p>
  <h4>Poin bahasan</h4><p>Pembatasan laju perubahan kecepatan (slew-rate limit) agar tidak menyentak girboks; deteksi oklusi singkat dengan menahan/melambatkan kecepatan sebelum berhenti aman; kriteria berhenti ganda (error kecil selama minimal N bingkai berurutan).</p>
  <h4>Definisi &amp; notasi</h4><p>Slew-rate limit membatasi percepatan perubahan perintah kecepatan |v(k) - v(k-1)| / dt &lt;= a_max untuk melindungi mekanik dan mencegah lonjakan arus motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan loop: (1) jika deteksi hilang &lt; 0,2 s, turunkan kecepatan 50 persen; (2) jika hilang &gt;= 0,2 s, hentikan gerak (v = 0); (3) nyatakan konvergen hanya jika norma kesalahan di bawah ambang selama 5 bingkai berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tangan operator melintas sejenak di depan kamera saat uji coba, robot tidak langsung menyentak ke posisi acak melainkan melambat lalu berhenti tenang menunggu fitur kembali terlihat. Latihan: rancang diagram status kecil untuk mengelola siklus SEARCH, ALIGN, LOST, dan CONVERGED.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengamanan perangkat keras stop darurat tersertifikasi (rujuk Buku 34).</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bagian persepsi dan kontrol visual serta membuka bagian pembelajaran perilaku pada Bab 14. Sumber: (Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan visual servoing seketika hanya karena satu bingkai berderau kebetulan menunjukkan kesalahan di bawah ambang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konsep Pembelajaran Penguatan (Reinforcement Learning) untuk Robotika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka Markov Decision Process (MDP) dan konsep inti RL agar insinyur robotika memahami kapan dan bagaimana kebijakan gerak dapat dipelajari dari interaksi.</p>
  <details>
  <summary><h3>A. Kerangka Markov Decision Process (MDP) pada Sistem Fisik</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan interaksi robot dan lingkungan ke dalam status, aksi, transisi, dan ganjaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan masalah kendali atau navigasi robot menjadi komponen MDP (S, A, P, R, gamma) secara jelas.</p>
  <h4>Poin bahasan</h4><p>Status S (posisi, kecepatan, pembacaan sensor); aksi A (perintah kecepatan atau torsi diskret/kontinu); dinamika transisi P(s'|s, a); fungsi ganjaran R(s, a); faktor diskon gamma dalam [0, 1); sifat Markov dan tantangan pengamatan parsial (POMDP) pada sensor nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>MDP didefinisikan oleh tupel (S, A, P, R, gamma). Kebijakan (policy) pi(a|s) memetakan status s ke distribusi aksi a untuk memaksimalkan ekspektasi jumlah ganjaran terdiskon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspektasi imbalan total dari waktu t: G_t = r_{t+1} + gamma * r_{t+2} + gamma^2 * r_{t+3} + ... = sum_{k=0}^{inf} gamma^k * r_{t+k+1}, dengan 0 &lt;= gamma &lt; 1 untuk menjamin deret terbatas pada tugas berkelanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada robot mobile belajar menuju stasiun dok, status memuat jarak dan sudut ke dok serta 18 sinar LiDAR, aksi berupa (v, omega), ganjaran +10 saat berhasil dok, -10 saat menabrak, dan -0,05 tiap langkah agar cepat. Latihan: susun elemen MDP untuk tugas menyeimbangkan pendulum terbalik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan teori konvergensi stokastik MDP kontinu secara mendalam (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan return dan pembaruan TD(0) pada Bab 14B. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan informasi kecepatan dari vektor status robot dinamis sehingga melanggar asumsi sifat Markov dan membuat kebijakan gagal menstabilkan gerak.</p>
  </details>
  <details>
  <summary><h3>B. Return Terdiskon, Fungsi Nilai, dan Pembaruan Temporal-Difference TD(0)</h3></summary>
  <p><strong>Catatan:</strong> Cara agen memperkirakan nilai suatu kondisi berdasarkan pengalaman langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung return terdiskon G_0 dan melakukan satu langkah pembaruan fungsi nilai TD(0).</p>
  <h4>Poin bahasan</h4><p>Arti fungsi nilai status V(s) dan nilai aksi Q(s, a); persamaan Bellman secara intuitif; perbedaan Monte Carlo (menunggu episode selesai) dibanding Temporal Difference (belajar langsung tiap transisi); peran learning rate alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat TD (TD error) adalah delta_t = r_{t+1} + gamma * V(s_{t+1}) - V(s_t). Pembaruan TD(0) menggeser estimasi lama V(s_t) mendekati target r_{t+1} + gamma * V(s_{t+1}) sebesar fraksi alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>G_0 = r_0 + gamma * r_1 + gamma^2 * r_2. Pembaruan TD(0): V(s) &lt;- V(s) + alpha * (r + gamma * V(s') - V(s)), dengan 0 &lt; alpha &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk episode 3 langkah dengan ganjaran r_0 = -1,0, r_1 = -1,0, r_2 = 10,0 dan gamma = 0,90, diperoleh return G_0 = -1,0 + 0,90*(-1,0) + 0,81*(10,0) = 6,20. Pada pembaruan TD(0) dengan V(s) = 2,0, V(s') = 5,0, r = -1,0, gamma = 0,90, dan alpha = 0,20, galat TD = -1,0 + 0,90*5,0 - 2,0 = 1,50, sehingga V_baru(s) = 2,0 + 0,20*1,50 = 2,30. Latihan: hitung V_baru(s) apabila alpha diperbesar menjadi 0,50.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode eligibility traces TD(lambda) secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju konsep Q-learning dan metode aktor-kritik pada Bab 14C-14D. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memilih faktor alpha terlalu tinggi mendekati 1,0 pada lingkungan berderau sehingga estimasi nilai V(s) terus berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>C. Eksplorasi vs Eksploitasi dan Konsep Q-Learning</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan mencoba aksi baru yang belum diketahui terhadap memanfaatkan aksi terbaik yang sudah ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi epsilon-greedy dan persamaan pembaruan Q-learning tabular untuk ruang aksi diskret kecil.</p>
  <h4>Poin bahasan</h4><p>Dilema eksplorasi-eksploitasi; jadwal peluruhan epsilon dari eksplorasi tinggi di awal ke rendah saat konvergen; perbedaan on-policy (SARSA) dan off-policy (Q-learning); batas tabel Q saat ruang status robot bersifat kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Q-learning adalah algoritma off-policy yang mempelajari fungsi nilai aksi optimal Q*(s, a) tanpa memerlukan model dinamika transisi lingkungan P(s'|s, a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q(s, a) &lt;- Q(s, a) + alpha * (r + gamma * max_{a'} Q(s', a') - Q(s, a)). Strategi epsilon-greedy memilih aksi acak dengan peluang epsilon dan argmax_a Q(s, a) dengan peluang 1 - epsilon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grid navigasi 5x5 sederhana dengan 4 aksi diskret, agen cukup menyimpan tabel 25x4 untuk belajar menghindari sel beracun dan menemukan jalan terpendek ke target. Latihan: jelaskan mengapa strategi epsilon = 0 sejak awal membuat agen sering terjebak pada solusi buruk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Deep Q-Network (DQN), replay buffer, atau target network mendalam (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan peralihan ke policy gradient untuk aksi kontinu robotika di Bab 14D. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan Q-learning tabular langsung pada robot 6-DoF dengan ruang status dan torsi motor kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran Policy Gradient dan Actor-Critic untuk Aksi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan konseptual metode RL modern yang menghasilkan perintah kecepatan dan torsi kontinu secara mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran aktor (policy) dan kritikus (value function) pada algoritma kontinu seperti PPO dan SAC di tingkat konseptual.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan keluaran kontinu (kecepatan roda, torsi sendi) di robotika; ide memaksimalkan ekspektasi imbalan langsung terhadap parameter kebijakan; peran kritikus menurunkan variansi gradien melalui nilai advantage; gambaran singkat kestabilan PPO dan efisiensi sampel SAC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada arsitektur Actor-Critic, Actor merepresentasikan kebijakan pi_theta(a|s) yang memilih aksi kontinu, sedangkan Critic menaksir nilai status V_phi(s) untuk menilai seberapa lebih baik suatu aksi dibandingkan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur siklus pelatihan Actor-Critic: (1) kumpulkan sampel transisi (s, a, r, s') di simulator; (2) hitung estimasi advantage A = r + gamma * V(s') - V(s); (3) perbarui Critic agar galat prediksi mengecil; (4) perbarui Actor menaikkan peluang aksi ber-advantage positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melatih robot berkaki empat berjalan di medan tidak rata, jutaan langkah interaksi dikumpulkan secara paralel di simulator fisika menggunakan algoritma kelas Actor-Critic seperti PPO sebelum kebijakan diuji di perangkat keras nyata. Latihan: sebutkan perbedaan praktis utama antara PPO (on-policy) dan SAC (off-policy).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema Policy Gradient maupun rumus clipped surrogate objective PPO secara analitis (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum RL (Bab 14A-14C) sebelum membahas tantangan desain ganjaran di Bab 14E. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mencoba melatih Actor-Critic dari nol langsung pada perangkat keras robot nyata tanpa simulasi awal sehingga aktuator rentan rusak akibat aksi acak awal.</p>
  </details>
  <details>
  <summary><h3>E. Perancangan Fungsi Ganjaran (Reward Shaping) dan Risiko Hacking</h3></summary>
  <p><strong>Catatan:</strong> Keterampilan rekayasa terpenting dalam RL robotika agar perilaku yang dipelajari benar-benar sesuai tujuan fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang fungsi ganjaran yang memadukan target akhir, penalti keselamatan, serta kehalusan gerak tanpa memicu reward hacking.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ganjaran jarang (sparse) dan ganjaran rapat (dense shaping); komponen penalti konsumsi energi, lonjakan torsi (jerk), dan kedekatan rintangan; contoh perilaku curang akibat reward hacking.</p>
  <h4>Definisi &amp; notasi</h4><p>Reward hacking adalah fenomena agen menemukan cara memaksimalkan skor angka ganjaran melalui celah rumusan yang sama sekali tidak sesuai dengan maksud tugas rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur fungsi ganjaran umum: R = w_goal * R_goal + w_prog * R_progress - w_col * R_collision - w_act * ||u||^2 - w_smooth * ||u_t - u_{t-1}||^2. Verifikasi setiap bobot melalui kurva perilaku aktual, bukan hanya nilai reward kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika robot hanya diberi ganjaran +1 setiap kali mendekat ke target tanpa penalti berputar balik, robot belajar maju-mundur kecil di dekat garis untuk memanen skor tak terbatas. Latihan: perbaiki rumusan ganjaran robot pengantar supaya tidak berjalan mundur-maju di dekat tujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Inverse Reinforcement Learning (IRL) secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan praktis penting sebelum memilih alternatif Imitation Learning pada Bab 15. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan pelatihan hanya dari grafik reward yang menanjak tinggi tanpa menonton rekaman simulasi apakah gerak robot benar-benar aman dan masuk akal.</p>
  </details>
  <details>
  <summary><h3>F. Kapan Menggunakan RL vs Pengendali Klasik (PID/Perencana)</h3></summary>
  <p><strong>Catatan:</strong> Panduan keputusan rasional untuk menghindari penggunaan RL pada masalah yang sudah terpecahkan baik secara klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu masalah robotika lebih tepat diselesaikan dengan PID/perencana gerak klasik atau Reinforcement Learning.</p>
  <h4>Poin bahasan</h4><p>Keunggulan pengendali klasik (jaminan stabilitas, sedikit data, mudah diaudit); kekuatan RL pada kontak rumit, lokomosi berkaki, dan dinamika sulit dimodelkan; biaya komputasi dan verifikasi keselamatan kebijakan RL.</p>
  <h4>Definisi &amp; notasi</h4><p>Sample efficiency mengukur seberapa banyak interaksi data lingkungan yang dibutuhkan algoritma untuk mencapai kinerja target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) jika model kinematika/dinamika akurat dan ruang kerja terstruktur -&gt; gunakan PID, A*/RRT*, atau MPC; (2) jika dinamika kontak terlalu kompleks dimodelkan namun simulator paralel tersedia -&gt; pertimbangkan RL; (3) selalu lapisi keluaran RL dengan pembatas kecepatan/torsi keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan lengan industri 6-DoF dari titik A ke B tanpa kontak cukup memakai RRT-Connect dan kendali sendi klasik. Sebaliknya, melatih anjing robot melompat di atas bebatuan licin menjadi kandidat kuat bagi RL. Latihan: evaluasi tiga kasus robotika dan tentukan apakah RL dibenarkan secara teknis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya sewa klaster GPU atau perhitungan waktu pelatihan besar-besaran.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian RL dan membuka pendekatan belajar dari demonstrasi pada Bab 15. Sumber: (Sutton &amp; Barto, 2018; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Memakai RL berjuta iterasi untuk mengikuti garis lurus sederhana yang dapat ditangani pengendali proporsional dalam lima baris kode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pembelajaran Imitasi (Imitation Learning) dan Behavior Cloning Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara melatih kebijakan robot langsung dari demonstrasi operator manusia agar menghindari rumitnya perancangan fungsi ganjaran RL.</p>
  <details>
  <summary><h3>A. Konsep Learning from Demonstration (LfD) dan Akuisisi Data Ahli</h3></summary>
  <p><strong>Catatan:</strong> Metode perekaman gerakan ahli dari kinesthetic teaching, teleoperasi, hingga antarmuka VR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pengumpulan demonstrasi manusia yang paling bersih dan aman untuk melatih perilaku manipulasi atau navigasi robot.</p>
  <h4>Poin bahasan</h4><p>Pengertian kinesthetic teaching (menggerakkan lengan robot secara langsung dalam mode gravitasi nol), teleoperasi (joystick/space mouse/leader-follower), dan perekaman observasi-aksi yang sinkron waktu; pentingnya konsistensi demonstrator.</p>
  <h4>Definisi &amp; notasi</h4><p>Dataset demonstrasi ahli D = {(o_i, a_i)} berisi pasangan pengamatan sensor o_i (citra atau status sendi) dan tindakan ahli a_i yang direkam secara tersinkronisasi pada frekuensi kendali tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur akuisisi data berkualitas: (1) tetapkan frekuensi perekaman konstan (mis. 20-30 Hz); (2) pastikan semua demonstrasi memiliki kondisi awal bervariasi di sekitar ruang kerja; (3) buang segmen diam terlalu panjang atau gerakan ragu agar model tidak meniru keraguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator memandu dua lengan leader-follower selama 50 repetisi untuk belajar melipat kain atau menaruh kabel ke klip. Data kamera pergelangan dan sudut sendi disimpan selaras tiap 50 ms. Latihan: identifikasi kelebihan dan kekurangan kinesthetic teaching dibanding teleoperasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perangkat keras exoskeleton teleoperasi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dataset bagi pelatihan Behavior Cloning di Bab 15B. Sumber: (Corke et al., 2023; Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Merekam data demonstrasi dengan beberapa gaya berbeda yang saling bertentangan (mis. setengah ke kiri rintangan, setengah ke kanan) sehingga model rata-rata justru bergerak lurus menabrak rintangan.</p>
  </details>
  <details>
  <summary><h3>B. Behavior Cloning (BC) sebagai Pembelajaran Terawasi</h3></summary>
  <p><strong>Catatan:</strong> Pelatihan kebijakan robot dengan meminimalkan kesalahan prediksi aksi terhadap aksi demonstrator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan formulasi Behavior Cloning dan langkah dasar pelatihan serta penerapannya pada robotika.</p>
  <h4>Poin bahasan</h4><p>Pemetaan langsung pengamatan ke aksi menggunakan regresi (aksi kontinu) atau klasifikasi (aksi diskret); keuntungan kesederhanaan dan waktu pelatihan cepat dibanding RL; tidak memerlukan interaksi berbahaya selama pelatihan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Behavior Cloning mencari parameter theta yang meminimalkan fungsi rugi supervised L(theta) = sum ||pi_theta(o_i) - a_i||^2 pada dataset demonstrasi ahli D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah BC: (1) pisahkan dataset D berdasarkan sesi episode ke latih dan validasi; (2) normalisasi seluruh fitur masukan dan keluaran aksi; (3) latih kebijakan pi_theta dengan fungsi rugi MSE (aksi kontinu); (4) uji langsung di simulasi tertutup (closed-loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil skala kecil dilatih memakai 4.000 pasangan gambar kamera depan dan sudut kemudi pengemudi manusia untuk mengikuti jalur lintasan lab secara mulus setelah pelatihan singkat. Latihan: jelaskan mengapa nilai validasi MSE rendah belum menjamin robot berhasil menyelesaikan seluruh lintasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur kebijakan difusi (diffusion policy) atau action chunking transformer mendalam (rujuk Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan masalah distribusi melenceng pada Bab 15C. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu model Behavior Cloning semata dari rendahnya galat prediksi satu langkah offline tanpa mengujinya secara berantai di lingkungan tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Masalah Covariate Shift dan Kesalahan Kumulatif (Compounding Error)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kesalahan sangat kecil pada prediksi aksi dapat membuat robot keluar jalur secara fatal setelah beberapa detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pergeseran distribusi (covariate shift) serta pertumbuhan galat kuadratik terhadap panjang horison episode T.</p>
  <h4>Poin bahasan</h4><p>Mengapa data uji tertutup tidak lagi identik distribusinya dengan data latih ahli; bagaimana galat kecil e menggeser robot ke status asing yang belum pernah dicontohkan ahli; pertumbuhan kesalahan total sebanding T^2 pada BC murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Covariate shift terjadi ketika distribusi status yang dikunjungi kebijakan terlatih saat operasi nyata berbeda dari distribusi status yang dikunjungi demonstrator ahli selama perekaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis kualitatif: jika probabilitas melenceng satu langkah adalah epsilon, pada kebijakan terawasi murni kesalahan kumulatif sepanjang T langkah dapat membesar hingga orde O(T^2 * epsilon), jauh lebih cepat dibanding kasus data independen O(T * epsilon).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot mengikuti jalur lurus menyimpang sedikit ke kiri karena salah prediksi kecil. Karena operator manusia tidak pernah menyimpang sejauh itu saat merekam data latih, model bingung dan malah berbelok semakin tajam keluar dari jalur. Latihan: berikan dua cara operasional untuk mengurangi covariate shift tanpa mengganti algoritma.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian formal batas teorema Ross et al. secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi teknik agregasi data DAgger pada Bab 15D. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengumpulkan lebih banyak data ahli sempurna dari tengah jalur tanpa menyertakan contoh cara pulih dari posisi miring atau menyimpang.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar DAgger (Dataset Aggregation) dan Koreksi Manusia</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan interaktif yang melengkapi dataset dengan koreksi ahli tepat pada status yang gagal dihadapi robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan siklus iterasi DAgger untuk memutus rantai kesalahan kumulatif pada Behavior Cloning.</p>
  <h4>Poin bahasan</h4><p>Menjalankan kebijakan saat ini untuk melihat status mana yang rawan melenceng; meminta label aksi korektif ahli hanya pada status kunjungan kebijakan tersebut; menggabungkan data baru ke dataset induk dan melatih ulang kebijakan.</p>
  <h4>Definisi &amp; notasi</h4><p>DAgger adalah prosedur iteratif yang menyelaraskan distribusi data latih dengan distribusi status aktual yang dikunjungi kebijakan robot selama operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus DAgger: (1) latih pi_1 dari dataset awal D_1; (2) jalankan kebijakan campuran untuk mengumpulkan status baru s yang dikunjungi robot; (3) beri label aksi koreksi ahli a* pada status s tersebut; (4) gabungkan D &lt;- D gabungan D_baru lalu latih ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada robot pengemudi lorong, alih-alih merekam ulang 2 jam jalan lurus, penguji cukup membiarkan kebijakan berjalan lalu sesekali mengambil alih kemudi saat robot terlalu dekat ke dinding sehingga dataset langsung terisi contoh pemulihan yang paling bernilai. Latihan: susun prosedur aman saat melakukan pengumpulan data interaktif di laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Inverse RL atau adversarial imitation learning (GAIL).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Behavior Cloning (Bab 15B-15C) dan menunjukkan sinergi dengan RL di Bab 15E. Sumber: (Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan robot menabrak keras dahulu sebelum operator mengoreksi, alih-alih melakukan intervensi halus segera saat deviasi mulai tampak.</p>
  </details>
  <details>
  <summary><h3>E. Sinergi Imitation Learning dan RL (Warm-Start Policy)</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan kecepatan belajar dari demonstrasi dengan kemampuan penyempurnaan mandiri dari RL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi dua tahap: inisialisasi kebijakan memakai Behavior Cloning lalu penyempurnaan halus dengan Reinforcement Learning.</p>
  <h4>Poin bahasan</h4><p>Mengatasi kebuntuan eksplorasi awal RL di tugas kontak rumit; mengurangi waktu pelatihan RL secara drastis; kehati-hatian agar pembaruan RL tidak merusak stabilitas perilaku awal yang dipelajari dari manusia (catastrophic forgetting).</p>
  <h4>Definisi &amp; notasi</h4><p>Warm-start RL adalah skema pelatihan di mana bobot awal kebijakan Actor tidak diinisialisasi acak melainkan diambil dari hasil Behavior Cloning yang sudah memahami dasar tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur dua tahap: (1) kumpulkan 20-100 demonstrasi tugas inti dan latih kebijakan BC awal; (2) lanjutkan pelatihan fine-tuning dengan learning rate kecil di simulator RL menggunakan ganjaran tugas yang jelas; (3) uji perbandingan tingkat keberhasilan terhadap BC murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tugas memasukkan pasak ke lubang sempit (peg-in-hole), RL murni dari acak nyaris tak pernah menemukan lubang. Dengan warm-start 30 demonstrasi manusia, RL segera mulai di sekitar mulut lubang dan dengan cepat menyempurnakan gaya dorongnya. Latihan: jelaskan kapan tahap RL tambahan tidak lagi diperlukan setelah BC mencapai kinerja memadai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma offline RL atau conservative Q-learning.</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun pembelajaran robot (Bab 14-15) dan membuka integrasi perangkat lunak ROS 2 pada Bab 16. Sumber: (Sutton &amp; Barto, 2018; Lynch &amp; Park, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan learning rate RL awal yang terlalu besar sehingga langsung menghapus perilaku baik yang sudah diwariskan dari model Behavior Cloning.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Arsitektur ROS 2: Node, Topik, Service, Action, dan QoS DDS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fondasi middleware ROS 2 (termasuk rilis LTS Jazzy Jalisco Mei 2024-Mei 2029 dan Lyrical Luth Mei 2026) untuk menghubungkan modul AI, persepsi, perencanaan, dan aktuator secara modular.</p>
  <details>
  <summary><h3>A. Pergeseran dari ROS 1 ke ROS 2 dan Peran Middleware DDS</h3></summary>
  <p><strong>Catatan:</strong> Alasan arsitektural di balik penghapusan ROS Master tunggal dan adopsi standar komunikasi terdistribusi DDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur ROS 1 dan ROS 2 serta menjelaskan manfaat komunikasi peer-to-peer berbasis DDS bagi sistem robot nyata.</p>
  <h4>Poin bahasan</h4><p>Eliminasi titik gagal tunggal (roscore); mekanisme discovery otomatis berbasis DDS (Data Distribution Service); dukungan native multi-robot, keamanan jaringan, dan platform lintas OS; rilis LTS aktif Jazzy Jalisco (Mei 2024-Mei 2029) dan Lyrical Luth (Mei 2026).</p>
  <h4>Definisi &amp; notasi</h4><p>ROS 2 adalah kerangka kerja perangkat lunak robotika terdistribusi yang berjalan di atas standar DDS/RTPS; setiap node berperan setara (peer) dalam menemukan dan bertukar data melalui lapisan abstraksi rmw (ROS Middleware).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lingkungan kerja: (1) pastikan semua perangkat pada jaringan menggunakan ROS_DOMAIN_ID yang sama agar saling menemukan; (2) hindari pencampuran versi distribusi LTS yang berbeda tanpa jembatan; (3) periksa daftar node aktif dengan perintah ros2 node list.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gudang berisi 5 robot otonom, masing-masing robot dapat memakai ROS_DOMAIN_ID berbeda atau namespace unik sehingga lalu lintas data kamera robot A tidak membanjiri jaringan robot B. Latihan: sebutkan tiga risiko penggunaan ROS 1 di sistem industri dibanding ROS 2 LTS modern.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman plugin RMW khusus atau konfigurasi keamanan SROS2 penuh (di luar cakupan pengantar).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh pola komunikasi antar-modul pada Bab 16B-16F dan studi kasus Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan dua proyek robot berbeda pada jaringan Wi-Fi lab yang sama tanpa mengatur ROS_DOMAIN_ID sehingga topik /cmd_vel saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Paket, Workspace colcon, dan Pemodelan Node Modular</h3></summary>
  <p><strong>Catatan:</strong> Organisasi kode C++/Python ke dalam paket terstruktur yang dapat dikompilasi dan diuji secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur paket ROS 2 (package.xml, setup.py/CMakeLists.txt, node, launch file) dengan prinsip satu node satu tanggung jawab.</p>
  <h4>Poin bahasan</h4><p>Pemisahan folder src, build, install, dan log pada workspace colcon; deklarasi dependensi eksplisit di package.xml; konsep composable node untuk komunikasi zero-copy dalam satu proses; pemisahan parameter konfigurasi ke berkas YAML.</p>
  <h4>Definisi &amp; notasi</h4><p>Node ROS 2 adalah unit komputasi independen (mis. driver kamera, detektor objek, perencana jalur) yang mengelola publisher, subscriber, timer, dan parameter miliknya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuatan paket modular: (1) pisahkan node persepsi, node perencanaan, dan node jembatan perangkat keras ke paket berbeda; (2) gunakan file launch untuk menyusun parameter runtime; (3) bangun dengan colcon build --symlink-install untuk iterasi Python cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Node detektor objek membaca resolusi, ambang kepercayaan, dan nama topik kamera dari berkas params.yaml sehingga pergantian kamera tidak memerlukan pengubahan kode sumber. Latihan: rancang daftar 4 paket minimal untuk robot penyortir botol di atas meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pipeline CI/CD kontainer Docker atau orkestrasi Kubernetes untuk armada robot produksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung modularitas arsitektur hibrida Bab 3D dan integrasi studi kasus Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menulis alamat topik, parameter kamera, dan ambang jarak secara hard-coded di dalam badan skrip Python sehingga sulit digunakan ulang.</p>
  </details>
  <details>
  <summary><h3>C. Topik (Publish-Subscribe) dan Anggaran Pita Lebar Data Sensor</h3></summary>
  <p><strong>Catatan:</strong> Pola aliran data asinkron satu-ke-banyak beserta perhitungan kapasitas jaringan untuk citra kamera dan LiDAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan pita lebar (MB/s dan Mbps) topik citra kamera pada ROS 2 dan menilai kesesuaiannya terhadap jaringan.</p>
  <h4>Poin bahasan</h4><p>Aliran satu arah asinkron pada sensor_msgs/Image, sensor_msgs/LaserScan, dan geometry_msgs/Twist; perhitungan ukuran bingkai citra mentah RGB8; pentingnya kompresi citra atau pemrosesan lokal onboard bila melewati Wi-Fi.</p>
  <h4>Definisi &amp; notasi</h4><p>Topik adalah saluran komunikasi bertipe pesan kuat (strongly typed) dengan pola publish-subscribe. Untuk citra mentah resolusi W x H dengan bpp bita/piksel pada f Hz, pita lebar dalam satuan desimal SI adalah BW = (W * H * bpp * f) / 10^6 MB/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran 1 bingkai: B_frame = W * H * bpp (bita). Pita lebar: BW_MBps = (B_frame * f) / 10^6 (MB/s); BW_Mbps = (B_frame * 8 * f) / 10^6 (Mbps).</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran kamera mentah 640 x 480 RGB8 (3 bita/piksel) pada 30 Hz menghasilkan B_frame = 640 * 480 * 3 = 921.600 bita per bingkai. Pita lebarnya mencapai BW_MBps = (921.600 * 30) / 10^6 = 27,648 MB/s atau BW_Mbps = 221,184 Mbps. Angka ini dengan cepat menjenuhkan tautan Wi-Fi biasa bila tidak dikompresi atau diproses lokal. Latihan: hitung ulang pita lebar bila frame-rate deteksi diturunkan ke 10 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan belum memasukkan overhead header protokol DDS/UDP maupun paket retransmisi jaringan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan anggaran latensi (Bab 1C) dan pilihan resolusi inferensi (Bab 9D). Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengirim aliran citra mentah 1080p tanpa kompresi melalui Wi-Fi kantor ke laptop hanya untuk menjalankan node deteksi sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Service (Request-Response) vs Action (Goal-Feedback-Result)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan pola komunikasi sinkron singkat versus tugas jangka panjang yang dapat dipantau dan dibatalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dengan tepat antara Topik, Service, dan Action untuk tiap jenis interaksi antar-modul robotika.</p>
  <h4>Poin bahasan</h4><p>Service untuk perintah singkat satu kali (mis. reset odometri, panggil kalibrasi, aktifkan pengunci rem); Action untuk misi berdurasi lama (mis. navigasi menuju koordinat X, Y atau eksekusi gerak lengan) yang membutuhkan umpan balik progres dan fitur pembatalan (cancel).</p>
  <h4>Definisi &amp; notasi</h4><p>Service adalah panggilan permintaan-balasan singkat tanpa umpan balik progres; Action menggabungkan tiga mekanisme (goal, feedback berkala, result akhir) beserta kemampuan pembatalan misi di tengah jalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan pola: (1) aliran data sensor atau perintah kecepatan berulang -&gt; Topik; (2) perintah cepat &lt; 1 detik tanpa perlu progres -&gt; Service; (3) tugas gerak/misi &gt; 1 detik yang mungkin dibatalkan atau butuh progres -&gt; Action.</p>
  <h4>Contoh &amp; latihan</h4><p>Behavior Tree (Bab 2C) memanggil Action NavigateToPose agar dapat menampilkan persentase jarak tersisa sekaligus membatalkan misi segera jika baterai mendadak melemah. Latihan: tentukan pola komunikasi paling tepat (Topik, Service, atau Action) untuk lima fungsi robot gudang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman executor multi-threaded untuk mencegah deadlock callback service bersarang.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan arsitektur Behavior Trees (Bab 2) dengan komunikasi Nav2 pada Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memakai Service sinkron untuk tugas navigasi selama 30 detik sehingga pemanggil membeku tanpa bisa membatalkan gerak saat muncul bahaya.</p>
  </details>
  <details>
  <summary><h3>E. Quality of Service (QoS) DDS: Reliability, Durability, dan History</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan profil keandalan komunikasi agar data sensor berkecepatan tinggi tidak tersendat atau tidak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi kebijakan QoS Reliability (Best Effort vs Reliable), Durability (Volatile vs Transient Local), dan History sesuai karakteristik data.</p>
  <h4>Poin bahasan</h4><p>Ketidakcocokan QoS membuat publisher dan subscriber diam-diam tidak saling bertukar pesan; sensor kamera/LiDAR frekuensi tinggi umumnya memakai Best Effort + Keep Last(1-5); peta statis memakai Reliable + Transient Local agar node baru langsung menerima peta lama.</p>
  <h4>Definisi &amp; notasi</h4><p>QoS adalah kontrak kebijakan transmisi antara publisher dan subscriber. Pasangan hanya terhubung apabila kebijakan QoS keduanya kompatibel menurut aturan DDS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil praktis: (1) Sensor cepat (LiDAR/kamera): Reliability = BEST_EFFORT, Durability = VOLATILE, History = KEEP_LAST (depth 1-5); (2) Peta statis (/map): Reliability = RELIABLE, Durability = TRANSIENT_LOCAL, History = KEEP_LAST (depth 1); (3) Perintah kritis: RELIABLE.</p>
  <h4>Contoh &amp; latihan</h4><p>Node detektor baru tidak pernah menerima data /scan dari driver LiDAR karena subscriber meminta RELIABLE sementara driver menerbitkan dengan BEST_EFFORT. Setelah diselaraskan ke SensorDataQoS, data langsung mengalir tanpa menumpuk antrean lama. Latihan: pilih profil QoS yang tepat untuk topik /robot_description (URDF) dan topik /cmd_vel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi batas waktu Deadline atau Liveliness tingkat lanjut pada jaringan real-time keras.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci pemecahan masalah komunikasi pada sistem terintegrasi di Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan RELIABLE dengan depth antrean besar pada kamera Wi-Fi sehingga data basi terus diulang dan menunda tampilan aktuasi hingga beberapa detik.</p>
  </details>
  <details>
  <summary><h3>F. Perekaman Data (rosbag2) dan Visualisasi Diagnostik (RViz2)</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan rekaman data nyata untuk debugging offline, pelatihan AI, dan inspeksi visual sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rosbag2 untuk merekam/memutar ulang eksperimen serta RViz2 untuk memverifikasi topik sensor, peta, dan pose.</p>
  <h4>Poin bahasan</h4><p>Perekaman selektif topik inti (menghindari kepenuhan penyimpanan SSD); pemutaran ulang dengan use_sim_time untuk pengujian deterministik algoritma baru; visualisasi citra, point cloud, costmap, dan jalur di RViz2.</p>
  <h4>Definisi &amp; notasi</h4><p>rosbag2 adalah alat pencatat dan pemutar ulang aliran pesan ROS 2 berbasis berkas (MCAP atau SQLite) yang menjaga stempel waktu asli pesan agar pengujian dapat diulang persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur debugging efektif: (1) rekam hanya topik sumber (sensor, tf, status motor) saat uji lapangan; (2) putar ulang bag di kantor sambil memantau perencana jalur baru di RViz2; (3) bandingkan hasil algoritma lama vs baru pada data rekaman yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot gagal berbelok melewati pintu di lantai gudang, insinyur merekam sesi tersebut dengan rosbag2 lalu memutarnya kembali di laboratorium untuk menemukan bahwa resolusi costmap lokal terlalu kasar. Latihan: daftar empat topik wajib yang harus direkam sebelum mengevaluasi bug navigasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresi khusus penyimpanan cloud atau katalogisasi dataset terdistribusi.</p>
  <h4>Keterkaitan</h4><p>Mendukung validasi dataset persepsi (Bab 9E) dan verifikasi sim-to-real (Bab 19A). Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menguji ulang algoritma perencanaan jalur di dunia nyata tanpa merekam rosbag terlebih dahulu sehingga kondisi kegagalan sulit direproduksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Transformasi Koordinat Dinamis (tf2) dan Paket URDF pada ROS 2</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara melacak hubungan posisi serta orientasi antar-bagian badan robot dan sensor secara konsisten terhadap waktu menggunakan tf2 dan URDF.</p>
  <details>
  <summary><h3>A. Pohon Kerangka Koordinat Standar (map, odom, base_link, sensor)</h3></summary>
  <p><strong>Catatan:</strong> Konvensi baku REP-105 agar berbagai paket navigasi dan persepsi dapat bekerja sama tanpa salah arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hierarki pohon transformasi standar map -&gt; odom -&gt; base_link -&gt; sensor_frame sesuai konvensi robotika ROS 2.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat mulus namun mengalami drift pada kerangka odom dibanding sifat melompat namun bebas drift jangka panjang pada kerangka map; aturan arah sumbu standar (X maju, Y kiri, Z atas / aturan tangan kanan); larangan memiliki dua induk (multiple parents) dalam pohon tf2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon tf2 adalah graf pohon berarah asiklik di mana setiap kerangka koordinat anak memiliki tepat satu kerangka induk; transformasi T_{A}^{B} menyatakan posisi dan orientasi kerangka B relatif terhadap kerangka A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan komposisi berantai: jika diketahui map -&gt; odom dan odom -&gt; base_link serta base_link -&gt; camera_link, maka pose kamera di peta global adalah T_map^camera = T_map^odom * T_odom^base * T_base^camera.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat robot melihat kotak dari kamera di ujung lengan, sistem dapat langsung mengetahui koordinat kotak tersebut di kerangka map tanpa menulis perkalian matriks manual di tiap node. Latihan: gambar pohon tf2 untuk robot mobile berbekal satu LiDAR depan dan dua kamera samping.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap algoritma SLAM pembangkit transformasi map -&gt; odom.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kalibrasi hand-eye (Bab 10E) ke navigasi terpadu pada Bab 18. Sumber: (Macenski et al., 2022; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan transformasi dari dua sumber berbeda ke kerangka induk yang sama sehingga membuat pohon tf2 bercabang dan berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Transformasi 2D SE(2) Antar-Kerangka di tf2</h3></summary>
  <p><strong>Catatan:</strong> Contoh numerik pengubahan posisi titik deteksi sensor lokal ke kerangka koordinat global odom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat 2D suatu titik deteksi dari kerangka base_link menuju kerangka odom menggunakan matriks transformasi homogen SE(2).</p>
  <h4>Poin bahasan</h4><p>Struktur matriks rotasi 2D terhadap sudut yaw theta dan vektor translasi (x_r, y_r); tanda sinus dan cosinus pada rotasi berlawanan jarum jam; kehati-hatian pada satuan radian versus derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bidang 2D, jika robot berada di posisi (x_r, y_r) dengan orientasi yaw theta (rad) di kerangka odom, titik p_b = (x_b, y_b) di kerangka base_link ditransformasikan menjadi p_o = (x_o, y_o) di odom.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_o = x_r + cos(theta) * x_b - sin(theta) * y_b; y_o = y_r + sin(theta) * x_b + cos(theta) * y_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot berada di (x_r, y_r) = (2,0; 1,0) m dengan sudut yaw theta = 90 derajat (pi/2 rad, sehingga cos = 0 dan sin = 1). LiDAR mendeteksi objek pada p_b = (1,5; -0,5) m di kerangka base_link (1,5 m di depan, 0,5 m di kanan). Maka x_o = 2,0 + 0*(1,5) - 1*(-0,5) = 2,5 m dan y_o = 1,0 + 1*(1,5) + 0*(-0,5) = 2,5 m. Latihan: hitung posisi objek tersebut di odom bila sudut yaw robot berubah menjadi 0 derajat.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada gerak planar SE(2); transformasi 3D penuh menggunakan kuaternion satuan di tf2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengecekan kewajaran angka hasil lookupTransform pada node ROS 2 (Bab 18). Sumber: (Lynch &amp; Park, 2017; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut yaw dalam satuan derajat langsung ke fungsi trigonometri radian pada skrip Python atau C++.</p>
  </details>
  <details>
  <summary><h3>C. Deskripsi Fisik Robot dengan URDF dan Xacro</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan tautan (link), sendi (joint), geometri tabrakan, dan posisi sensor dalam berkas deklaratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur berkas URDF/Xacro untuk mendeskripsikan geometri visual, kolisi, serta kinematika robot ke robot_state_publisher.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tag visual (tampilan rapi) dan tag collision (bentuk sederhana untuk komputasi cepat); jenis joint (fixed, revolute, prismatic, continuous); penggunaan makro Xacro agar ukuran dan parameter tidak berulang; penerbitan otomatis tf2 dari /joint_states.</p>
  <h4>Definisi &amp; notasi</h4><p>URDF (Unified Robot Description Format) adalah format XML standar untuk mendefinisikan struktur fisik dan kinematika robot sebagai pasangan link (benda kaku) dan joint (penghubung gerak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) definisikan base_link di pusat rotasi roda/dasar; (2) pasang sensor tetap melalui fixed joint sesuai pengukuran jangka sorong atau CAD; (3) sederhanakan bentuk collision menjadi silinder/kotak; (4) validasi pohon dengan check_urdf.</p>
  <h4>Contoh &amp; latihan</h4><p>Kamera kedalaman yang dipasang miring 15 derajat ke bawah di depan tiang robot dideklarasikan sebagai fixed joint di Xacro sehingga robot_state_publisher otomatis menyiarkan transformasi statis yang tepat ke seluruh node lain. Latihan: tuliskan perbedaan antara geometry visual mesh halus dan geometry collision kotak sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika inersia mendalam untuk kendali torsi penuh atau format SDF simulasi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyediakan transformasi statis sensor yang dibaca oleh tf2 (Bab 17A) dan detektor tabrakan (Bab 4E). Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Memakai file mesh 3D berjuta poligon di dalam tag collision sehingga komputasi pemeriksaan tabrakan menjadi sangat lambat.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Waktu (Stempel Waktu) dan Buffer tf2</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan galat transformasi akibat perbedaan jam atau jeda komputasi persepsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja buffer interpolasi waktu pada tf2 dan langkah mengatasi pesan error extrapolation into the future.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan riwayat transformasi selama beberapa detik di dalam TransformListener; interpolasi data di antara dua stempel waktu; pentingnya memakai timestamp saat gambar diambil (bukan saat inferensi selesai); sinkronisasi jam antar-komputer menggunakan NTP atau chrony.</p>
  <h4>Definisi &amp; notasi</h4><p>TF extrapolation error terjadi ketika sebuah node meminta transformasi pada stempel waktu t yang lebih baru atau lebih tua daripada seluruh riwayat transformasi yang tersedia di buffer tf2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman kueri tf2: (1) selalu teruskan header.stamp asli dari pesan sensor ke keluaran deteksi; (2) gunakan timeout kecil (mis. 0,1 s) atau rclcpp/rclpy Time(0) hanya untuk visualisasi non-kritis; (3) sinkronkan jam sistem saat memakai lebih dari satu komputer onboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Node detektor memakan 40 ms untuk memproses citra. Saat hasil deteksi dicari transformasinya menggunakan timestamp asli pengambilan foto, tf2 menginterpolasi tepat posisi robot 40 ms yang lalu sehingga koordinat dunia tidak meleset saat robot berputar. Latihan: jelaskan efek buruk jika timestamp diganti dengan waktu sekarang (now) pada robot bergerak cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol sinkronisasi jam perangkat keras IEEE 1588 PTP.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman anggaran latensi (Bab 1C) dan persepsi 3D (Bab 10). Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menimpa header.stamp pada hasil deteksi dengan waktu akhir inferensi sehingga objek tampak bergeser mengikuti putaran kamera.</p>
  </details>
  <details>
  <summary><h3>E. Audit dan Pemecahan Masalah Pohon tf2</h3></summary>
  <p><strong>Catatan:</strong> Langkah sistematis untuk memeriksa keterhubungan, frekuensi siaran, dan arah kerangka koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kesalahan umum pohon tf2 (bingkai terputus, salah rotasi, frekuensi rendah) menggunakan alat bawaan ROS 2.</p>
  <h4>Poin bahasan</h4><p>Pemakaian view_frames untuk menggambar graf pohon tf2 lengkap dalam PDF; penggunaan tf2_echo untuk memverifikasi angka posisi dan orientasi antar-dua bingkai secara langsung; pemeriksaan sumbu visual di RViz2.</p>
  <h4>Definisi &amp; notasi</h4><p>TF Tree audit adalah proses memastikan seluruh daun kerangka sensor terhubung utuh ke bingkai akar global dengan laju pembaruan konsisten dan orientasi sumbu optik benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit 4 tahap: (1) jalankan view_frames dan pastikan hanya ada 1 akar (map); (2) pastikan semua transformasi dinamis (odom-&gt;base_link) berjalan &gt;= 20 Hz; (3) uji tf2_echo antar pasangan bingkai penting; (4) verifikasi di RViz2 bahwa panah merah (X) kamera/LiDAR menghadap depan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji perdana robot baru, peta terlihat berputar berlawanan arah saat robot berbelok kiri. Pemeriksaan tf2_echo dan RViz2 segera mengungkap bahwa IMU terpasang terbalik 180 derajat pada URDF. Latihan: susun daftar periksa debugging bila data point cloud kamera tampak melayang vertikal ke atas di RViz2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat pemantau telemetri jaringan tingkat perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keandalan kerangka koordinat sebelum integrasi penuh di Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan navigasi otonom tanpa terlebih dahulu memverifikasi orientasi sumbu merah-hijau-biru seluruh sensor di RViz2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Robot Mobile Otonom Berbasis ROS 2 dari Persepsi ke Navigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh komponen buku sebelumnya (arsitektur hibrida, costmap, A*, DWA, persepsi visual, tf2, dan ROS 2) dalam satu alur perancangan sistem nyata yang utuh.</p>
  <details>
  <summary><h3>A. Spesifikasi Misi, Ruang Kerja, dan Arsitektur Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Pendefinisian kebutuhan fungsional, batas keselamatan, dan pembagian modul sistem pengantar barang lorong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arsitektur hibrida tiga lapis berbasis ROS 2 untuk robot mobile pengantar barang di koridor kantor atau gudang ringan.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi robot (radius pembatas 0,28 m, kecepatan jelajah nominal 0,60 m/s, perlambatan maksimum 0,80 m/s^2); sensor (LiDAR 2D, kamera RGB-D, enkoder roda); pemetaan modul ke tiga lapis (BT Navigator, A* global planner, DWA local controller, dan watchdog keselamatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen spesifikasi misi merinci sasaran kinerja, dimensi fisik, lingkungan operasi, serta kriteria lulus uji yang mengikat seluruh parameter perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan sistem: (1) tetapkan footprint fisik dan margin d_safety = 0,12 m (r_inflate = 0,40 m sesuai Bab 4C); (2) alokasikan node ke paket terpisah; (3) rancang Behavior Tree misi (terima target -&gt; navigasi -&gt; deteksi stasiun -&gt; berhenti).</p>
  <h4>Contoh &amp; latihan</h4><p>Robot beroperasi di koridor sepanjang 18,0 m dan lebar 2,4 m yang sesekali dilewati pekerja. Sistem diprogram agar menurunkan kecepatan di bawah 0,3 m/s saat jarak manusia &lt; 1,2 m dan berhenti keras pada jarak &lt; 0,40 m. Latihan: identifikasi tiga kondisi lingkungan yang mengharuskan pembatalan misi otomatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi keselamatan mekanis/elektrik penuh (rujuk Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1-4 dan Bab 16-17 ke dalam satu desain kasus nyata. Sumber: (Macenski et al., 2022; Siegwart et al., 2011).</p>
  <h4>Kesalahan umum</h4><p>Mulai mengatur parameter navigasi sebelum mencatat ukuran footprint aktual dan batas perlambatan fisik robot.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Peta, Costmap, A*, dan DWA Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan parameter numerik dari Bab 4, Bab 5, dan Bab 8 ke dalam satu berkas konfigurasi navigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi konsistensi parameter resolusi peta, radius inflasi, jendela dinamik DWA, dan jarak henti pada sistem terpadu.</p>
  <h4>Poin bahasan</h4><p>Pemakaian peta grid resolusi 0,05 m/sel (Bab 4B) dengan inflasi 0,40 m (Bab 4C); pemilihan heuristik Euclidean/Octile untuk A* global (Bab 5B); pengaturan kecepatan linier maksimum 0,68 m/s dan jarak henti 0,289 m pada DWA (Bab 8B); frekuensi pembaruan costmap lokal 10 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi parameter berarti ukuran footprint, radius inflasi, serta batas percepatan/perlambatan di seluruh berkas konfigurasi global dan lokal merujuk pada spesifikasi fisik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat konsistensi: (1) pastikan r_inflate &gt;= r_robot + d_safety; (2) pastikan jangkauan sensor d_sensor &gt;&gt; d_stop + v_max * T_total; (3) pastikan lebar pintu minimum &gt;= 2 * r_inflate + margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lebar koridor 2,4 m dan r_inflate = 0,40 m, tersisa ruang bebas efektif 1,6 m sehingga robot dapat berpapasan aman dengan pekerja. Latihan: hitung lebar pintu tersempit yang masih dapat dilewati tanpa melanggar radius inflasi 0,40 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan plugin recovery khusus di luar standar Nav2.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perhitungan terverifikasi dari Bab 4B, 4C, 5B, dan 8B. Sumber: (Macenski et al., 2022; Choset et al., 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengatur footprint robot sebesar 0,28 m di perencana lokal tetapi lupa memperbarui parameter radius inflasi di perencana global.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Persepsi Visual untuk Identifikasi Target dan Dock</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan deteksi objek/marker berbasis kamera RGB-D dengan tf2 untuk menghasilkan pose sasaran navigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur data dari node deteksi kamera (RGB-D) menuju koordinat target 3D di kerangka map untuk memicu aksi docking.</p>
  <h4>Poin bahasan</h4><p>Penerimaan citra terkalibrasi (QoS Best Effort); deproyeksi kedalaman titik tengah target (Bab 10A); transformasi koordinat dari camera_link ke map memakai tf2 (Bab 17B) dengan timestamp asli; pemfilteran deteksi konsisten selama beberapa bingkai sebelum mengunci target.</p>
  <h4>Definisi &amp; notasi</h4><p>Pose locking adalah mekanisme menahan rata-rata pose target setelah terdeteksi stabil (mis. 5 bingkai berturut-turut dengan simpangan &lt; 0,03 m) agar perintah gerak tidak terganggu derau sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) deteksi stasiun dock di citra 2D (Bab 9B); (2) ambil median kedalaman Z untuk menghitung (X, Y, Z) kamera (Bab 10A); (3) transformasikan ke map melalui tf2; (4) kirim titik pra-dock ke Behavior Tree Navigator.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah robot selesai menavigasi koridor menuju area dekat stasiun dock, node persepsi mengunci lokasi marker stasiun pada jarak 1,2 m, lalu menyerahkan kendali akhir kepada loop perataan halus berbasis visual. Latihan: jelaskan mitigasi bila kamera sesaat kehilangan pandangan marker saat pekerja lewat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deteksi multi-objek simultan untuk manajemen inventaris gudang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9, Bab 10, Bab 12-13, dan Bab 17. Sumber: (Corke et al., 2023; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengirim pose deteksi mentah tiap bingkai baru sebagai goal pembatalan navigasi sehingga perencana global terus di-reset tanpa henti.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Waktu Siklus Koridor dan Verifikasi Pengujian Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi durasi tempuh nominal, dampak penghindaran rintangan, dan skenario uji penerimaan misi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu tempuh nominal misi dan merancang matriks skenario uji terima fungsional serta keselamatan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan waktu tempuh koridor lurus nominal t_travel = jarak / kecepatan; penambahan margin perlambatan tikungan dan gangguan dinamis; skenario uji statis, dinamis (manusia melintas), dan uji kegagalan (kabel sensor dicabut / watchdog).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tempuh nominal adalah durasi ideal menempuh rute bebas hambatan pada kecepatan jelajah konstan: t_travel = L_koridor / v_nom (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_travel = L_koridor / v_nom. Prosedur uji terima: uji setiap skenario minimal 5 kali berurutan dan catat metrik tingkat keberhasilan, jarak henti terdekat, dan latensi siklus melalui rosbag2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koridor sepanjang L_koridor = 18,0 m dengan kecepatan jelajah nominal v_nom = 0,60 m/s, waktu tempuh nominalnya adalah t_travel = 18,0 / 0,60 = 30,0 s (belum termasuk fase akselerasi/deselerasi dan penghindaran dinamis). Jika ditambah jeda docking dan bongkar muat, total waktu misi dapat diperkirakan secara realistis. Latihan: perkirakan waktu tempuh bila robot harus berhenti menunggu pekerja lewat selama 8 s di tengah koridor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi jadwal armada multi-robot atau analisis efisiensi daya baterai jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan metrik anggaran waktu Bab 1C dan rosbag2 Bab 16F. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menguji sistem hanya satu kali di lorong kosong tanpa skenario gangguan manusia atau simulasi hilangnya sinyal sensor.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Diagnostik Kegagalan Umum pada Stack ROS 2</h3></summary>
  <p><strong>Catatan:</strong> Panduan cepat menelusuri akar masalah saat robot diam, berputar di tempat, atau gagal mendeteksi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kegagalan umum sistem navigasi-persepsi ROS 2 secara terstruktur dari lapisan bawah ke atas.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berurutan: (1) koneksi fisik &amp; topik sensor (ros2 topic hz); (2) kompatibilitas QoS; (3) integritas pohon tf2 dan stempel waktu; (4) kejelasan costmap di RViz2; (5) perilaku Behavior Tree dan log recovery.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik bottom-up adalah metode pelacakan kesalahan mulai dari sumber data perangkat keras dan transformasi dasar sebelum memeriksa logika AI atau perencanaan tingkat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 langkah: (1) cek hz topik /scan dan /camera; (2) cek kecocokan QoS dengan ros2 topic info -v; (3) cek view_frames tf2; (4) pastikan robot berada di area putih (bebas) pada costmap; (5) baca alasan gagal terakhir pada log BT Navigator.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot hanya berputar di tempat setelah menerima goal baru. Pemeriksaan bottom-up menemukan bukan kesalahan A*, melainkan sel sekitar posisi awal robot di costmap lokal tertanda rintangan palsu akibat kabel yang menjuntai di depan LiDAR. Latihan: buat pohon keputusan singkat untuk melacak masalah detektor objek tidak menerbitkan koordinat 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnostik perangkat keras PLC atau troubleshooting kabel listrik industri (milik rumpun PLC/SCADA).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus terpadu sebelum masuk ke validasi sim-to-real dan etika AI di Bab 19. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah bobot A* atau DWA ketika robot tidak bergerak padahal akar masalahnya hanyalah ketidakcocokan QoS topik atau pohon tf2 terputus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Validasi Sim-to-Real, Etika AI Robotika, dan Peta Jalan Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas cara menjembatani kesenjangan antara simulasi dan dunia nyata, prinsip keselamatan serta etika penerapan AI fisik, dan peta jalan belajar lanjutan bagi pembaca.</p>
  <details>
  <summary><h3>A. Kesenjangan Sim-to-Real dan Domain Randomization</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kebijakan AI yang tampak sempurna di simulator sering gagal di dunia fisik serta strategi mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber kesenjangan sim-to-real (gesekan, pencahayaan, latensi) dan menerapkan prinsip domain randomization dasar.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fisika ideal simulator terhadap gesekan lantai, backlash girboks, derau sensor, dan latensi nyata; konsep domain randomization (mengacak tekstur, cahaya, massa, dan koefisien gesek saat pelatihan simulasi); uji bertahap di lingkungan nyata terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Sim-to-real gap adalah selisih kinerja sistem robot ketika dipindahkan dari simulator ke perangkat keras fisik akibat ketidaksempurnaan pemodelan lingkungan dan aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi aman: (1) uji logika inti di simulasi nominal; (2) lakukan pengujian ulang dengan gangguan derau, gesekan +-20 persen, dan latensi tambahan; (3) uji pertama di perangkat keras dengan kecepatan dibatasi 25-50 persen dari nilai nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebijakan navigasi yang dilatih di lantai simulator ber-gesekan tetap selalu selip saat berbelok di ubin keramik mengilap. Dengan mengacak koefisien gesek dan menambahkan derau LiDAR di simulasi, kebijakan menjadi jauh lebih adaptif saat uji lapangan. Latihan: daftarkan empat parameter fisika yang wajib divariasikan sebelum memindahkan kebijakan lengan robot ke dunia nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangunan simulator fisika berbasis GPU khusus atauidentifikasi sistem nonlinear penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan seluruh modul AI (Bab 9-15) dengan validasi lapangan (Bab 18D). Sumber: (Sutton &amp; Barto, 2018; Corke et al., 2023).</p>
  <h4>Kesalahan umum</h4><p>Memindahkan kebijakan hasil simulasi tanpa batas kecepatan rendah dan tombol henti darurat yang siap ditekan pada uji coba fisik pertama.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Regresi dan Benchmark Kinerja Sistem AI Robotika</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan metrik terukur dan skenario uji berulang agar setiap pembaruan perangkat lunak terbukti lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian benchmark terukur (keberhasilan misi, panjang lintasan, waktu siklus, dan pelanggaran margin aman) sebelum merilis versi baru.</p>
  <h4>Poin bahasan</h4><p>Kumpulan skenario uji baku (koridor kosong, rintangan mendadak, pencahayaan redup, objek baru); penyimpanan rekaman rosbag2 dan log angka kinerja; pencegahan regresi diam-diam ketika model persepsi diperbarui.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji regresi adalah verifikasi ulang otomatis atau terstruktur terhadap sekumpulan skenario acuan untuk memastikan perubahan baru tidak merusak perilaku yang sebelumnya sudah lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiap metrik versi baru terhadap versi acuan: (1) tingkat keberhasilan misi &gt;= baseline; (2) latensi persentil ke-95 &lt;= batas anggaran Bab 1C; (3) nol pelanggaran jarak berhenti minimum d_stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tim menaikkan versi detektor objek untuk mengenali produk baru, uji regresi di rosbag2 langsung menangkap bahwa laju false positive pada lampu sorot meningkat dua kali lipat sehingga rilis ditahan untuk perbaikan. Latihan: tentukan empat metrik utama untuk benchmark berkala robot pemetik barang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas infrastruktur continuous integration perangkat keras (HIL) skala perusahaan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan alat rosbag2 dari Bab 16F dan kriteria evaluasi Bab 11E. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengganti model AI di robot yang sudah beroperasi hanya karena demonstrasi satu klip video tampak lebih baik tanpa menjalankan benchmark lengkap.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan Operasional, Fallback Deterministik, dan Peran Manusia</h3></summary>
  <p><strong>Catatan:</strong> Prinsip desain fail-safe agar kesalahan prediksi AI tidak pernah berujung cedera manusia atau kerusakan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lapisan pengaman deterministik (safety envelope) dan alur eskalasi operator manusia di atas modul AI probabilistik.</p>
  <h4>Poin bahasan</h4><p>Alasan AI probabilistik tidak boleh menjadi satu-satunya penentu keselamatan; pemisahan perangkat keras E-stop dan pengawas jarak keras dari node AI; konsep human-in-the-loop ketika kepercayaan deteksi rendah atau robot terjebak.</p>
  <h4>Definisi &amp; notasi</h4><p>Safety envelope deterministik adalah batasan gerak keras (batas kecepatan, gaya, area kerja, watchdog sensor) yang tetap aktif dan tidak dapat ditembus oleh keluaran kebijakan AI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip 3 lapis proteksi: (1) lapisan perangkat keras/E-stop independen; (2) lapisan pengawas kecepatan/jarak deterministik (Bab 7E); (3) lapisan AI cerdas untuk efisiensi dan adaptasi tugas.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun model RL atau deteksi objek mengalami kebingungan dan meminta kecepatan penuh ke arah dinding, pengawas jarak deterministik tetap memotong kecepatan menjadi nol sebelum jarak menyentuh ambang henti keras. Latihan: susun prosedur serah terima kendali yang jelas ketika robot meminta bantuan operator.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur penilaian risiko resmi ISO 10218-1:2025 pada Buku 34.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali batas keselamatan yang ditetapkan di Bab 1E dan Bab 7E. Sumber: (Siegwart et al., 2011; Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kalimat 'akurasi model 99 persen' sebagai alasan untuk menonaktifkan pembatas jarak keras dan interlock keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Privasi Sensor Visual, Transparansi, dan Etika Penerapan AI Fisik</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan dampak penggunaan kamera, mikrofon, dan otonomi robot di ruang kerja bersama manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi isu privasi data sensor visual, keterjelasan niat gerak robot, dan akuntabilitas saat terjadi insiden.</p>
  <h4>Poin bahasan</h4><p>Minimisasi penyimpanan citra wajah pekerja pada log rosbag; pemberian indikator visual/suara jelas (lampu arah, nada peringatan) agar manusia memahami niat gerak robot; pencatatan log audit (black box) untuk investigasi insiden secara objektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi gerak (legibility) adalah kejelasan komunikasi niat pergerakan robot melalui isyarat lampu, tampilan, atau lintasan yang mudah ditebak oleh manusia di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa penerapan etis: (1) batasi penyimpanan video hanya untuk kebutuhan diagnostik teknis dengan kebijakan retensi jelas; (2) pasang indikator visual status (jalan, belok, menunggu, berhenti darurat); (3) rekam riwayat perintah dan pemicu berhenti darurat untuk audit.</p>
  <h4>Contoh &amp; latihan</h4><p>Robot pengantar koridor dilengkapi pita LED hijau saat berjalan lurus, kuning berkedip sebelum berbelok di tikungan, serta mengaburkan wajah secara otomatis pada log diagnostik jarak jauh. Latihan: rancang tiga prinsip tata kelola data sensor sebelum mengoperasikan robot kamera di rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kajian hukum regulasi perlindungan data lintas negara secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan teknis penerapan sistem otonom Bab 18. Sumber: (Macenski et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan dan mengunggah seluruh rekaman kamera ruang kerja pribadi tanpa pemberitahuan atau penyaringan data sensitif.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Belajar Lanjutan Menuju Robotika Cerdas Skala Produksi</h3></summary>
  <p><strong>Catatan:</strong> Penutup yang mengarahkan pembaca memilih spesialisasi berikutnya secara terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta jalan peningkatan kompetensi lanjutan setelah menuntaskan pengantar AI untuk robotika pada buku ini.</p>
  <h4>Poin bahasan</h4><p>Jalur A (Keselamatan dan Integrasi Pabrik -&gt; Buku 34 &amp; Buku 36); Jalur B (Navigasi &amp; SLAM Lanjut -&gt; EKF, AMCL, OctoMap, dan optimasi graf); Jalur C (Pembelajaran Mesin &amp; Persepsi Mendalam -&gt; Bidang 08 Ilmu Komputer); Jalur D (Rekayasa Perangkat Lunak ROS 2 Produksi -&gt; C++ real-time, SROS2, HIL).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta jalan kompetensi adalah urutan topik bertahap yang menghubungkan fondasi pengantar buku ini dengan proyek rekayasa otonom berstandar industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lanjutan yang disarankan: (1) kuasai satu proyek penuh di simulasi dan satu platform robot fisik kecil; (2) dalami satu jalur spesialisasi utama sesuai kebutuhan karier atau riset; (3) biasakan verifikasi angka dan dokumentasi terbuka pada setiap iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca berlatar Teknik Mesin yang ingin terjun ke integrasi sel cobot pabrik disarankan melanjutkan ke Buku 34 (keselamatan kolaboratif) dan Buku 36 (end-effector serta cycle time), sementara yang berminat pada riset persepsi dan RL dapat memperdalam landasan teorinya di Bidang 08. Latihan: tetapkan rencana belajar 12 pekan berdasarkan satu jalur spesialisasi pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjanjikan sertifikasi profesi tertentu atau jadwal kurikulum institusi eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan rangkaian 19 bab Blueprint Buku 35 secara utuh. Sumber: (Choset et al., 2005; Corke et al., 2023; Lynch &amp; Park, 2017; Macenski et al., 2022; Siegwart et al., 2011; Sutton &amp; Barto, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mempelajari SLAM 3D, deep RL, dan C++ real-time secara bersamaan sekaligus sebelum menuntaskan satu alur kerja pengantar dari sensor hingga aktuator.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Choset, H., Lynch, K. M., Hutchinson, S., Kantor, G. A., &amp; Burgard, W. (2005). <em>Principles of Robot Motion: Theory, Algorithms, and Implementations</em>. MIT Press. ISBN 978-0-262-03327-5 (ISBN-10: 0-262-03327-5).</li>
  <li>Siegwart, R., Nourbakhsh, I. R., &amp; Scaramuzza, D. (2011). <em>Introduction to Autonomous Mobile Robots</em> (ed. ke-2). MIT Press. ISBN 978-0-262-01535-6 (ISBN-10: 0-262-01535-8).</li>
  <li>Corke, P., Jachimczyk, W., &amp; Pillat, R. (2023). <em>Robotics, Vision and Control: Fundamental Algorithms in MATLAB</em> (ed. ke-3). Springer. ISBN 978-3-031-07261-1 (eBook ISBN: 978-3-031-07262-8).</li>
  <li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em>. Cambridge University Press. ISBN 978-1-107-15630-2 (ISBN-10: 1-107-15630-0).</li>
  <li>Sutton, R. S., &amp; Barto, A. G. (2018). <em>Reinforcement Learning: An Introduction</em> (ed. ke-2). MIT Press. ISBN 978-0-262-03924-6 (ISBN-10: 0-262-03924-9).</li>
  <li>Macenski, S., Foote, T., Gerkey, B., Lalancette, C., &amp; Woodall, W. (2022). Robot Operating System 2: Design, architecture, and uses in the wild. <em>Science Robotics</em>, 7(66). DOI: 10.1126/scirobotics.abm6074; dilengkapi dokumentasi resmi rilis ROS 2 (https://docs.ros.org/en/jazzy/Releases.html dan https://docs.ros.org/en/jazzy/The-ROS2-Project/Release-Schedule.html) untuk Jazzy Jalisco (LTS, 23 Mei 2024 sampai Mei 2029) dan Lyrical Luth (LTS, Mei 2026).</li>
</ol>
