<h1>Tangan yang Peka: Kontrol Gerak Sendi dan Force Control</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN &mdash; Kontrol Mekatronika dan Robotika / Robotika dan Sistem Robot Cerdas (Buku 33)</p>
<p><strong>Batas Cakupan:</strong> Kontrol robot mencakup <em>joint space</em> versus <em>operational (task) space control</em>; PID sendi; kompensasi gravitasi, gesekan, dan defleksi; <em>feedforward</em>; <em>computed torque</em> (dinamik terinversi) tingkat pengantar; <em>impedance</em> dan <em>admittance control</em>; <em>force control</em> (<em>direct</em> dan <em>indirect</em>); <em>coordinated motion</em> dan <em>coordinated robot</em>; <em>tuning motion controller</em>; pembatasan kecepatan, akselerasi, dan jerk; serta antarmuka ke <em>safety</em> (<em>stop rate-limited</em>). Tidak membahas teori kendali penuh (ruang keadaan, penalaan robust/adaptif, milik rumpun Teori Sistem Kendali), tidak membahas algoritma gripper detail (milik Buku 36 Kontrol Mekatronika dan Robotika), dan tidak membahas kendali cerdas (fuzzy/neural) mendalam (milik bidang 08 ILMU KOMPUTER).</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ol>
<li>Siciliano, B., &amp; Khatib, O. (Eds.). (2016). <em>Springer Handbook of Robotics</em> (2nd ed., ISBN 978-3-319-32550-7 / eBook 978-3-319-32552-1, DOI 10.1007/978-3-319-32552-1). Springer. https://searchworks.stanford.edu/view/11818175</li>
<li>Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2009). <em>Robotics: Modelling, Planning and Control</em> (ISBN 978-1-84628-641-4 / eBook 978-1-84628-642-1). Springer. https://www.mathworks.com/academia/books/robotics-sciavicco.html</li>
<li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em> (1st ed., ISBN 978-1-107-15630-2). Cambridge University Press. https://books.google.com/books/about/Modern_Robotics.html?id=YUkTnQAACAAJ</li>
<li>Hogan, N. (1985). <em>Impedance Control: An Approach to Manipulation: Part I&mdash;Theory</em>. <em>Journal of Dynamic Systems, Measurement, and Control</em>, 107(1), 1&ndash;7, DOI 10.1115/1.3140702. https://www.semanticscholar.org/paper/Impedance-Control%3A-An-Approach-to-Manipulation%3A-Hogan/2ec225fe0745aeba026002a98cea18cd57c58b06</li>
<li>ISO/TS 15066:2016. <em>Robots and robotic devices &mdash; Collaborative robots</em> (15 Februari 2016). ISO. https://cdn.standards.iteh.ai/samples/62996/37daa360128440ccbc94e9782c9e1748/ISO-TS-15066-2016.pdf</li>
</ol>

<h2>Daftar Bab Buku 33</h2>
<ol>
<li>Bab 1: Posisi dan Peta Kontrol Gerak Sendi serta Interaksi Gaya (5 subbab)</li>
<li>Bab 2: Arsitektur Loop Kontrol Manipulator dan Antarmuka Drive (5 subbab)</li>
<li>Bab 3: Model Kinematika Diferensial, Jacobian, dan Singularitas untuk Kontrol (5 subbab)</li>
<li>Bab 4: Dinamika Pengantar Manipulator: Inersia, Coriolis, dan Gravitasi (5 subbab)</li>
<li>Bab 5: Kontrol Ruang Sendi Desentralisasi dan PID Sendi (5 subbab)</li>
<li>Bab 6: Kompensasi Gravitasi, Gesekan, dan Backlash pada Sendi (5 subbab)</li>
<li>Bab 7: Kontrol Feedforward Posisi, Kecepatan, dan Torsi (5 subbab)</li>
<li>Bab 8: Computed Torque Control dan Linearisasi Dinamik Terinversi (5 subbab)</li>
<li>Bab 9: Kontrol Ruang Operasional (Task Space) dan Resolusi Redundansi (5 subbab)</li>
<li>Bab 10: Pengukuran Gaya dan Torsi: Sensor 6-Sumbu, Kalibrasi, dan Derau (5 subbab)</li>
<li>Bab 11: Kontrol Gaya Tidak Langsung: Compliance dan Stiffness Control (5 subbab)</li>
<li>Bab 12: Impedance Control: Prinsip, Model Target, dan Stabilitas Kontak (5 subbab)</li>
<li>Bab 13: Admittance Control untuk Manipulator Kaku dan Berasio Roda Gigi Tinggi (5 subbab)</li>
<li>Bab 14: Kontrol Gaya Langsung dan Hybrid Position-Force Control (5 subbab)</li>
<li>Bab 15: Transisi Kontak Bebas ke Terkendala dan Mitigasi Impak (5 subbab)</li>
<li>Bab 16: Coordinated Motion dan Sistem Multi-Robot Terkoordinasi (5 subbab)</li>
<li>Bab 17: Penalaan (Tuning) Motion Controller dan Validasi Performa (6 subbab)</li>
<li>Bab 18: Pembatasan Kecepatan, Akselerasi, dan Jerk pada Pengendali Gerak (6 subbab)</li>
<li>Bab 19: Antarmuka ke Sistem Keselamatan, Stop Rate-Limited, dan Sintesis (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Posisi dan Peta Kontrol Gerak Sendi serta Interaksi Gaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi kontrol gerak sendi dan kontrol gaya dalam arsitektur manipulator industri serta kolaboratif, membedakan kendali tanpa kontak dari kendali interaksi mekanis.</p>
  <details>
  <summary><h3>A. Peta Tugas Manipulator: Gerak Bebas versus Interaksi Kontak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rezim gerak tanpa kontak dan rezim kontak terkendala pada lengan robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan operasi manipulator industri ke dalam domain gerak bebas atau interaksi mekanis berdasarkan pertukaran energi dan kendala lingkungan.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi tugas pick-and-place, pengelasan busur, perakitan peg-in-hole, dan pemolesan kontur; peran kekakuan lingkungan terhadap pemilihan hukum kendali; perbedaan sasaran posisi terhadap sasaran gaya kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerak bebas (unconstrained motion) berarti gaya eksternal pada ujung efektor f_e = 0 (N); interaksi kontak menghasilkan f_e ≠ 0 dan torsi m_e ≠ 0 (N·m) yang terhubung ke sendi lewat transposisi Jacobian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilahan: (1) identifikasi derajat kebebasan (DOF) yang terkendala permukaan; (2) ukur kekakuan lingkungan k_e = ΔF/Δx (N/m); (3) pilih kontrol gerak untuk sumbu bebas dan kontrol interaksi untuk sumbu terkendala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pengecatan otomotif bekerja di rezim bebas (k_e ≈ 0), sedangkan pemolesan pelat aluminium melibatkan k_e ≈ 10^4–10^6 N/m. Latihan: klasifikasikan tiga stasiun sel kerja perakitan motor listrik ke dalam bebas, kontak lunak, atau kontak kaku.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan taksonomi kendali manipulator; desain mekanisme gripper dan penginderaan taktil jari dirujuk ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Membuka fondasi Bab 1 dan menjadi dasar pemilihan arsitektur loop pada Bab 2. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontrol posisi kaku pada tugas kontak kaku sehingga selisih posisi sub-milimeter menimbulkan lonjakan gaya berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki Perencanaan Lintasan, Kontrol Gerak, dan Kontrol Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan peran perencana gerak, pengendali posisi, dan pengendali gaya dalam siklus waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan masukan-keluaran serta frekuensi cuplik antara generator lintasan, pengendali gerak, pengendali gaya, dan penggerak servo.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi lapis supervisi, lapis interpolasi lintasan, lapis umpan balik gerak/gaya, dan lapis torsi arus motor; selisih laju cuplik tipikal (100 Hz hingga 4 kHz); anggaran latensi komunikasi fieldbus.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode cuplik T_s (s) menentukan laju pembaruan hukum kendali f_s = 1/T_s (Hz). Sinyal referensi q_d(t) (rad) atau x_d(t) (m) mengalir turun, sedangkan pembacaan encoder q(t) dan wrench f_e(t) mengalir naik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi anggaran waktu: T_comm + T_calc + T_act ≤ T_s, dengan waktu tunda transport φ_delay = 2π f T_delay (rad) membatasi margin fasa pada frekuensi potong ω_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada EtherCAT 1 kHz (T_s = 1 ms), bila perhitungan dinamika invers memakan 0,25 ms dan transfer 0,35 ms, tersisa 0,40 ms untuk margin deterministik. Latihan: hitung margin fasa yang hilang pada 20 Hz akibat tunda 2 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci spesifikasi protokol EtherCAT atau arsitektur RTOS; fokus pada antarmuka sinyal kendali.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab 1A dan menjadi pijakan pemodelan blok kendali pada Bab 2. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi loop arus dengan loop posisi sehingga menimbulkan alias atau beban komputasi tidak realistis.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Joint Space dan Operational (Task) Space</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan dan batas perumusan kendali di koordinat sendi dibandingkan koordinat ujung efektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ruang koordinat kendali yang sesuai bagi stabilitas, akurasi lintasan Kartesius, dan kemudahan pemrograman tugas.</p>
  <h4>Poin bahasan</h4><p>Representasi vektor sudut sendi q ∈ ℝ^n terhadap pose ujung efektor x ∈ SE(3); kebutuhan kinematika invers pada kontrol ruang sendi; ketergantungan Jacobian pada kontrol ruang tugas; pengaruh singularitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat sendi q = [q_1, ..., q_n]^T dalam rad atau m (sendi prismatik). Koordinat operasional x = [p^T, ϕ^T]^T memuat posisi p (m) dan orientasi minimal ϕ (rad) atau kuaternion satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan kecepatan diferensial ẋ = J(q)q̇ dan pemetaan gaya statis τ = J^T(q)f_e. Evaluasi bilangan kondisi κ(J) = σ_max/σ_min sebelum memilih pengendali berbasis task space.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot artikulasi 6-DOF pada jalur pengelasan lurus lebih tepat memakai referensi task space untuk menjaga kecepatan linear v_tcp = 12 mm/s konstan. Latihan: bandingkan jumlah evaluasi trigonometri per siklus antara kontrol PD sendi dan kontrol task space.</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh kinematika maju Denavit-Hartenberg berada di buku kinematika sebelumnya; Bab 3 hanya membahas bentuk diferensial yang relevan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan formal sebelum masuk ke Jacobian Bab 3 dan kontrol sendi Bab 5. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Mengira galat sudut sendi kecil selalu menghasilkan galat posisi TCP kecil tanpa memperhitungkan panjang lengan tuas.</p>
  </details>
  <details>
  <summary><h3>D. Batas Disiplin: Kontrol Robot versus Teori Kendali Lanjut dan AI</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan antara rekayasa kontrol robot praktis dengan teori ruang keadaan atau kendali cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik yang dicakup buku ini serta merujuk teori kendali robust/adaptif dan pembelajaran mesin ke rumpun yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara pengendali industri standar (PID, feedforward, computed torque pengantar, impedance, admittance, hybrid) dan teori Lyapunov/H-infinity/MPC; batas kendali fuzzy dan jaringan saraf; hubungan ke Buku 36 gripper.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkup buku menggunakan model parameter kaku yang diketahui secara nominal M(q), C(q,q̇), g(q). Parameter ketidakpastian ΔM dan adaptasi daring berada di luar lingkup inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa batas cakupan: (1) pastikan tidak menuntut pembuktian H-infinity atau optimasi konveks; (2) rujuk kestabilan dasar ke analisis kutub/margin; (3) batasi pembahasan safety pada antarmuka stop rate-limited.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot 6-DOF berasio gigi N_g = 100 dengan torsi gravitasi 10 N·m dan K_p = 200 N·m/rad, PID murni tanpa integrator menyisakan galat statis 0,05 rad, sedangkan PID + kompensasi gravitasi 90% memangkas galat sisa menjadi 0,005 rad dengan waktu hitung ≈ 0,12 ms pada siklus 1 kHz. Latihan: petakan lima masalah proyek otomasi ke Buku 33, rumpun Teori Sistem Kendali, atau bidang 08 Ilmu Komputer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan mata kuliah teori kendali nonlinear lanjut, desain gripper mekanis, atau reinforcement learning.</p>
  <h4>Keterkaitan</h4><p>Mempertegas kontrak cakupan Buku 33 dan menjadi pagar setiap bab berikutnya. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan algoritma jaringan saraf atau SMC orde tinggi tanpa model fisik dasar sendi yang sudah terkalibrasi.</p>
  </details>
  <details>
  <summary><h3>E. Indikator Kinerja Kontrol Gerak dan Kontak di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik kuantitatif untuk mengevaluasi keberhasilan pengendali posisi, kecepatan, dan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan metrik transien serta tunak untuk tracking lintasan dan regulasi gaya kontak.</p>
  <h4>Poin bahasan</h4><p>Galat pelacakan RMS, galat maksimum, waktu naik, overshoot posisi, riak gaya kontak, waktu penetapan kontak, dan daya puncak aktuator; spesifikasi pengulangan ISO 9283 sebagai konteks ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat posisi e_q = q_d - q (rad), galat gaya e_f = f_d - f_e (N), serta galat akar kuadrat rata-rata e_RMS = √((1/N)∑ e_k^2). Overshoot persen OS% = ((y_max - y_ss)/y_ss)·100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) rekam sinyal aktual dan referensi pada ≥10× bandwidth loop; (2) pisahkan fase akselerasi, gerak konstan, dan kontak tunak; (3) laporkan nilai rata-rata, puncak, dan deviasi standar dari minimal 5 siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila batas galat kontur laser 0,08 mm dan hasil e_RMS = 0,03 mm dengan e_max = 0,11 mm pada sudut tajam, maka optimasi feedforward akselerasi masih dibutuhkan. Latihan: hitung e_RMS dari lima sampel galat [0,02; -0,05; 0,04; -0,03; 0,01] mm.</p>
  <h4>Batas Cakupan</h4><p>Metrik keandalan jangka panjang (MTBF) dan biaya siklus hidup pabrik tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan evaluasi kuantitatif bagi Bab 5, Bab 14, dan Bab 17. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas lintasan hanya dari galat posisi rata-rata sambil mengabaikan lonjakan puncak saat pembalikan arah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Loop Kontrol Manipulator dan Antarmuka Drive</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur kaskade arus-kecepatan-posisi pada penggerak servo manipulator serta jalur sinyal antara pengendali utama, drive, dan sensor.</p>
  <details>
  <summary><h3>A. Struktur Loop Kaskade Arus, Kecepatan, dan Posisi</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga lapisan umpan balik bersarang yang menjadi standar penggerak servo robot industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi, sinyal masukan-keluaran, dan urutan penalaan pada loop arus, loop kecepatan, serta loop posisi.</p>
  <h4>Poin bahasan</h4><p>Loop arus/torsi terdalam dengan PWM inverter; loop kecepatan tengah berbasis turunan posisi atau tachometer; loop posisi terluar; pemisahan skala waktu 5–10× antar-lapisan untuk mencegah interaksi resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta torsi motor K_t (N·m/A), torsi elektromagnetik τ_m = K_t i_q (N·m), kecepatan sudut motor ω_m (rad/s), rasio reduksi roda gigi N_g (tak berdimensi), dan torsi sisi beban τ_l ≈ N_g η_g τ_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan bandwidth: ω_c,arus ≥ 5 ω_c,kec ≥ 25 ω_c,pos. Jika ω_c,pos = 15 Hz, targetkan ω_c,kec ≥ 75 Hz dan ω_c,arus ≥ 375 Hz agar loop dalam mendekati gain satu pada frekuensi kerja loop luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor servo dengan K_t = 0,8 N·m/A dan reduktor harmonic drive N_g = 100 (η_g = 0,85) menghasilkan torsi keluaran 68 N·m pada arus 1 A. Latihan: tentukan rentang bandwidth aman loop kecepatan bila loop arus dibatasi 400 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian daya IGBT, modulasi vektor ruang (SVPWM), atau termal inverter.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan arsitektur waktu nyata dari Bab 1 untuk mendukung kontrol PID sendi di Bab 5. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan penguatan loop posisi ketika loop kecepatan masih lamban sehingga memicu osilasi frekuensi rendah yang sulit diredam.</p>
  </details>
  <details>
  <summary><h3>B. Mode Perintah Drive: Posisi, Kecepatan, dan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan antarmuka perintah CST, CSV, dan CSP pada servo drive modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode operasi drive yang tepat agar selaras dengan hukum kendali gerak maupun gaya yang diimplementasikan di kontroler pusat.</p>
  <h4>Poin bahasan</h4><p>Cyclic Synchronous Position (CSP), Cyclic Synchronous Velocity (CSV), dan Cyclic Synchronous Torque (CST); tanggung jawab penutupan loop di sisi drive versus sisi kontroler robot; syarat computed torque dan impedance control.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode CSP menerima q_d(k) (rad); CSV menerima q̇_d(k) (rad/s); CST menerima τ_d(k) (N·m) atau arus referensi i_q,d(k) (A) pada setiap periode sinkron T_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) gunakan CSP untuk tugas gerak industri standar yang mengandalkan penalaan pabrikan drive; (2) gunakan CST ketika mengimplementasikan kompensasi dinamika invers, impedance, atau kontrol torsi langsung dari kontroler pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan kolaboratif yang menjalankan impedance control wajib beroperasi pada mode CST agar torsi keluaran mengikuti τ = J^T F_imp + g(q). Latihan: jelaskan mengapa admittance control dapat berjalan di atas mode CSP sedangkan impedance control membutuhkan CST.</p>
  <h4>Batas Cakupan</h4><p>Rincian register objek CiA 402 spesifik vendor tidak dicantumkan; pembahasan dibatasi pada konsep sinyal kendali.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur drive ke strategi computed torque (Bab 8), impedance (Bab 12), dan admittance (Bab 13). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengirim perintah torsi di mode posisi atau menambahkan feedforward torsi tanpa mematikan loop posisi internal sehingga terjadi konflik kendali.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Posisi Sendi: Encoder Motor vs Encoder Sisi Beban</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan penempatan sensor pada sisi motor dan sisi keluaran roda gigi terhadap fleksibilitas transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelebihan dan keterbatasan encoder tunggal di motor dibandingkan sistem dual-encoder untuk akurasi beban.</p>
  <h4>Poin bahasan</h4><p>Encoder inkremental dan absolut; efek puntiran elastis roda gigi (torsional compliance); backlash dan histeresis transmisi; strategi umpan balik dual-loop untuk meredam getaran elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut motor θ_m (rad) dan sudut beban q (rad) dihubungkan oleh q_ideal = θ_m / N_g, dengan defleksi elastis δ = θ_m / N_g - q dan torsi pegas transmisi τ_s = k_t δ (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi linier efektif di ujung efektor: Δx ≈ L_arm · (2π / (CPR · N_g)) (m), dengan L_arm panjang lengan efektif dan CPR hitungan per putaran encoder setelah kuadratur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: encoder 17-bit (131.072 cnt/rev) pada N_g = 80 dengan lengan 0,8 m memberi resolusi Δx ≈ 0,48 μm. Latihan: hitung defleksi sudut beban jika torsi 120 N·m diterapkan pada harmonic drive dengan k_t = 15.000 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Prinsip fisika optik/magnetik internal encoder dibahas di rumpun sensor dan aktuator, bukan di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman kualitas sinyal kecepatan di Bab 5 dan batas kekakuan kontrol di Bab 17. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan encoder sisi motor identik dengan posisi ujung efektor saat memikul beban berat di luar sumbu.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Kecepatan dari Sinyal Posisi Diskret dan Derau Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas trade-off antara keterlambatan fasa dan amplifikasi derau saat menurunkan sinyal encoder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode estimasi kecepatan yang menekan derau kuantisasi tanpa mengorbankan margin fasa loop derivatif.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi mundur sederhana, rata-rata bergerak jendela, filter lolos-rendah orde satu (LPF), dan pengamat kecepatan sederhana; dampak resolusi encoder rendah terhadap getaran gain D.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi mundur v_k = (q_k - q_{k-1})/T_s (rad/s). Pada resolusi kuantisasi Δq, batas deviasi derau kecepatan mendekati σ_v ≈ Δq / (√6 · T_s) untuk derau kuantisasi tak berkorelasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Filter kecepatan orde satu diskret: v_f[k] = α v_f[k-1] + (1 - α) v_k, dengan α = exp(-2π f_cut T_s) dan tunda fasa φ(f) = -arctan(f / f_cut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Δq = 0,001 rad dan T_s = 1 ms, diferensiasi mentah memunculkan lonjakan 1 rad/s per hitungan; memasang LPF f_cut = 50 Hz meredam lonjakan frekuensi tinggi tetapi menambah tunda sekitar 3,2 ms. Latihan: hitung nilai α untuk f_cut = 40 Hz pada T_s = 2 ms.</p>
  <h4>Batas Cakupan</h4><p>Pengamat Kalman lanjutan atau estimasi adaptif tidak dibahas mendalam; fokus pada metode praktis pengendali gerak.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung terhadap penalaan gain D pada Bab 5 dan Bab 17. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan laju cuplik tanpa meningkatkan resolusi encoder sehingga derau diferensiasi membesar secara linier terhadap 1/T_s.</p>
  </details>
  <details>
  <summary><h3>E. Saturasi Aktuator, Batas Termal Motor, dan Anti-Windup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak batas torsi puncak serta kontinu motor terhadap respons integrator dan kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema saturasi torsi dan anti-windup agar pengendali pulih cepat tanpa overshoot berbahaya saat aktuator jenuh.</p>
  <h4>Poin bahasan</h4><p>Batas torsi puncak sesaat τ_max terhadap torsi kontinu τ_cont (batasan I²t); fenomena integrator windup; teknik clamping (conditional integration) dan back-calculation.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal perintah u(t) dan keluaran tersaturasi u_sat = clip(u, -τ_max, τ_max). Selisih saturasi e_sat = u_sat - u (N·m) menjadi sinyal koreksi anti-windup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Back-calculation integrator: ẋ_I = e + (1/T_t)·(u_sat - u), dengan konstanta pelacakan T_t tipikal ≈ √(T_I T_D) atau 0,1–0,5 T_I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat robot menabrak pembatas mekanis sementara, clamping menghentikan penumpukan suku integral sehingga begitu hambatan dilepas, torsi tidak melampaui τ_max secara berkepanjangan. Latihan: bandingkan respons langkah dengan dan tanpa clamping saat τ_max = 15 N·m dan torsi tunak 12 N·m.</p>
  <h4>Batas Cakupan</h4><p>Proteksi perangkat keras IGBT dan pemodelan termal lilitan motor detail berada di bidang teknik kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pengaman penting sebelum menerapkan kontrol PID (Bab 5), gaya (Bab 14), dan batas aman (Bab 19). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan suku integral terus tumbuh saat torsi jenuh sehingga menyebabkan hantaman besar saat galat akhirnya berbalik tanda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Model Kinematika Diferensial, Jacobian, dan Singularitas untuk Kontrol</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan kecepatan dan gaya statis berbasis Jacobian sebagai jembatan matematis antara koordinat sendi dan koordinat operasional.</p>
  <details>
  <summary><h3>A. Jacobian Geometris dan Pemetaan Kecepatan Twist</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Jacobian geometris untuk memetakan vektor kecepatan sendi ke kecepatan linear serta sudut ujung efektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks Jacobian geometris untuk manipulator serial dan menafsirkan kolomnya secara fisis.</p>
  <h4>Poin bahasan</h4><p>Twist spasial dan bodi; kontribusi kolom sendi revolut (z_i × (p_e - p_i), z_i) dan prismatik (z_i, 0); perbedaan Jacobian geometris J(q) terhadap Jacobian analitis J_a(q).</p>
  <h4>Definisi &amp; notasi</h4><p>Twist v_e = [ṗ_e^T, ω_e^T]^T ∈ ℝ^6 dengan ṗ_e (m/s) dan ω_e (rad/s). Matriks Jacobian J(q) ∈ ℝ^{6×n} memenuhi v_e = J(q)q̇.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perakitan: (1) hitung posisi tiap sendi p_i dan vektor sumbu z_i dalam kerangka dasar; (2) isi kolom ke-i sesuai tipe sendi; (3) verifikasi dimensi (m/rad untuk blok atas, tak berdimensi untuk blok bawah pada sendi revolut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan planar 2-DOF panjang L_1 = 0,5 m dan L_2 = 0,4 m, blok linear Jacobian bernilai 2×2. Saat q_1 = 0 dan q_2 = π/2, kolom pertama adalah [-0,4; 0,5]^T m/rad. Latihan: susun kolom kedua Jacobian planar pada konfigurasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penurunan kinematika maju posisi penuh tidak diulang; diasumsikan pembaca telah mengenal transformasi homogen SE(3).</p>
  <h4>Keterkaitan</h4><p>Dasar pemetaan kecepatan bagi kontrol ruang operasional (Bab 9) dan manipulasi gaya (Bab 12–14). Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan blok linear dan angular pada Jacobian dengan format twist yang dipakai pustaka perangkat lunak robot.</p>
  </details>
  <details>
  <summary><h3>B. Transposisi Jacobian untuk Pemetaan Gaya Statis ke Torsi Sendi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan prinsip kerja maya untuk mengubah wrench ujung efektor menjadi vektor torsi sendi ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi sendi yang dibutuhkan untuk menopang atau menghasilkan gaya-torsi kontak tertentu pada ujung efektor.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja maya τ^T δq = w_e^T δx; pemisahan torsi akibat gaya eksternal f_e dari torsi beban dinamis; sifat dualitas antara pemetaan kecepatan dan pemetaan gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Wrench ujung efektor w_e = [f_e^T, m_e^T]^T ∈ ℝ^6 (N dan N·m). Torsi sendi statis τ = J^T(q) w_e ∈ ℝ^n (N·m atau N untuk sendi prismatik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) nyatakan f_e dan m_e dalam kerangka acuan yang sama dengan J(q); (2) kalikan transpose J^T(q) dengan w_e; (3) periksa konvensi tanda (gaya robot ke lingkungan vs gaya lingkungan ke robot).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika robot planar menekan dinding dengan gaya 20 N sepanjang sumbu x dan elemen baris pertama J adalah [-0,4; -0,4], maka τ = [-8; -8] N·m untuk menahan gaya reaksi tersebut. Latihan: hitung torsi sendi jika m_e = 5 N·m ditambahkan pada sumbu z.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan momen inersia atau gesekan statis sendi; persamaan berlaku murni pada kondisi kesetimbangan statis.</p>
  <h4>Keterkaitan</h4><p>Rumus inti pada kontrol compliance (Bab 11), impedance (Bab 12), dan kontrol gaya langsung (Bab 14). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan invers Jacobian J^{-1} alih-alih transpose J^T ketika memetakan gaya ke torsi sehingga arah dan satuan torsi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Singularitas dan Indeks Manipulabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali konfigurasi kehilangan derajat kebebasan serta pengaruhnya terhadap kecepatan sendi dan kontrol gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kedekatan singularitas manipulator menggunakan nilai singular dan indeks manipulabilitas Yoshikawa.</p>
  <h4>Poin bahasan</h4><p>Singularitas batas ruang kerja, singularitas siku, dan singularitas pergelangan tangan (wrist); arti fisik nilai singular σ_i; indeks manipulabilitas w(q); amplifikasi kecepatan ekstrem saat det(J) → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi nilai singular J = U Σ V^T dengan σ_1 ≥ ... ≥ σ_r ≥ 0. Indeks Yoshikawa w(q) = √(det(J(q)J^T(q))) = ∏ σ_i (satuan bergantung skala panjang lengan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi numerik: (1) hitung nilai singular σ_min dan bilangan kondisi κ(J) = σ_max/σ_min; (2) tetapkan ambang peringatan operasional (misalnya σ_min &lt; 0,05 atau κ &gt; 30); (3) hentikan invers langsung ketika melewati ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan planar 2-DOF, w(q) = L_1 L_2 |sin q_2| mencapai puncak saat q_2 = ±90° dan menjadi nol saat lurus penuh (q_2 = 0°) atau terlipat (q_2 = 180°). Latihan: hitung κ(J) saat L_1 = L_2 = 0,5 m dan q_2 = 5°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ulang geometri lengan untuk menghindari singularitas; fokus pada penanganan di lapis kendali.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat keamanan numerik sebelum invers Jacobian pada Bab 9 dan Bab 14. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Memakai determinan det(J) mentah untuk menilai kedekatan singularitas tanpa menormalisasi satuan antara komponen linear dan angular.</p>
  </details>
  <details>
  <summary><h3>D. Damped Least Squares (DLS) untuk Inversi Terkendali Dekat Singularitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode Levenberg-Marquardt / Damped Least Squares untuk menjaga kecepatan sendi tetap berhingga dekat singularitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan invers semu teredam guna mencegah lonjakan perintah kecepatan sendi saat manipulator melintasi daerah dekat singular.</p>
  <h4>Poin bahasan</h4><p>Fungsi biaya gabungan galat kecepatan dan norma kecepatan sendi; parameter redaman λ; trade-off antara kelancaran gerakan dan galat pelacakan; penjadwalan λ adaptif berdasarkan σ_min.</p>
  <h4>Definisi &amp; notasi</h4><p>Invers teredam J^* = J^T (J J^T + λ^2 I)^{-1}, dengan faktor redaman λ ≥ 0. Untuk nilai singular σ_i, penguatan teredam menjadi σ_i / (σ_i^2 + λ^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih batas kecepatan sendi q̇_max dan ambang σ_0; (2) atur λ^2 = λ_max^2 (1 - (σ_min/σ_0)^2) untuk σ_min &lt; σ_0 dan λ = 0 di luarnya; (3) terapkan q̇ = J^* v_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika σ_min = 0,01 dengan invers murni memberi faktor 100×, penggunaan λ = 0,05 menekan faktor tersebut menjadi 0,01/(0,0001+0,0025) ≈ 3,85×. Latihan: tentukan nilai maksimum fungsi f(σ) = σ/(σ^2 + λ^2) untuk λ = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perencanaan jalur yang memang menghindari konfigurasi singular secara geometris.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada kontrol task space Bab 9 dan transisi orientasi pergelangan tangan. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai λ konstan terlalu besar sehingga menimbulkan galat pelacakan konstan bahkan jauh dari titik singular.</p>
  </details>
  <details>
  <summary><h3>E. Manipulator Redundan dan Proyeksi Null-Space</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemanfaatan derajat kebebasan ekstra untuk tugas sekunder tanpa mengganggu lintasan ujung efektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hukum kecepatan ruang nol agar lengan 7-DOF dapat menghindari batas sendi atau rintangan sembari menjaga pose TCP.</p>
  <h4>Poin bahasan</h4><p>Manipulator redundan (n &gt; m); invers semu Moore-Penrose J^†; operator proyeksi ruang nol N(q) = I - J^† J; fungsi potensi penghindaran batas sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n &gt; m, kecepatan sendi q̇ = J^† v_d + (I - J^† J) q̇_0 memenuhi J q̇ = v_d untuk sembarang vektor tugas sekunder q̇_0 ∈ ℝ^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma proyeksi: (1) hitung J^† = J^T (J J^T)^{-1} (atau versi teredam); (2) bentuk q̇_0 = k_0 ∂H/∂q untuk memaksimalkan jarak dari batas sendi; (3) proyeksikan lewat (I - J^† J).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot kolaboratif 7-DOF mempertahankan posisi obeng tepat di atas sekrup sementara siku dinaikkan menjauhi meja kerja melalui q̇_0. Latihan: buktikan secara aljabar bahwa J(I - J^† J) = 0 ketika J berperingkat penuh baris.</p>
  <h4>Batas Cakupan</h4><p>Optimasi hierarki multi-tugas dengan lebih dari dua prioritas (quadratic programming) dibahas ringkas sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemetaan gerak sekunder dalam Bab 9 dan koordinasi dual-arm Bab 16. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan suku q̇_0 tanpa proyeksi null-space sehingga ujung efektor melenceng dari lintasan utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dinamika Pengantar Manipulator: Inersia, Coriolis, dan Gravitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan dinamika benda kaku manipulator secara operasional untuk kebutuhan perancangan kompensasi torsi dan kontrol berbasis model.</p>
  <details>
  <summary><h3>A. Persamaan Dinamika Euler-Lagrange Manipulator Kaku</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur baku persamaan gerak manipulator sebagai dasar feedforward dan computed torque.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran masing-masing suku dalam persamaan manipulator serta memverifikasi dimensi fisik tiap komponen.</p>
  <h4>Poin bahasan</h4><p>Matriks inersia bergantung konfigurasi M(q); matriks efek Coriolis dan sentrifugal C(q,q̇); vektor gravitasi g(q); vektor torsi gesekan τ_f(q̇); kontribusi gaya kontak eksternal J^T(q)w_e.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk matriks baku: M(q)q̈ + C(q,q̇)q̇ + g(q) + τ_f(q̇) = τ - J^T(q)w_e, dengan M(q) ∈ ℝ^{n×n} simetris definit positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi model: (1) pastikan M(q) = M^T(q) &gt; 0; (2) periksa satuan tiap suku adalah N·m (sendi revolut) atau N (sendi prismatik); (3) uji kondisi statis (q̇=0, q̈=0) memberikan τ = g(q) + J^T w_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan 1-DOF bermassa m = 2 kg dengan pusat massa l_c = 0,25 m memiliki I = ml_c^2 + I_c dan g(q) = mgl_c cos q (horizontal = 0). Latihan: hitung torsi gravitasi maksimum jika I_c = 0,04 kg·m^2 dan q = 0° vs q = 90°.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat penurunan panjang tensor inersia dari integral volume atau dinamika fleksibilitas link kontinu.</p>
  <h4>Keterkaitan</h4><p>Fondasi model untuk kompensasi gravitasi (Bab 6), feedforward (Bab 7), dan computed torque (Bab 8). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada suku J^T(q)w_e ketika lingkungan mendorong ujung efektor melawan arah gerak positif.</p>
  </details>
  <details>
  <summary><h3>B. Sifat Fisik Penting: Simetri, Positif Definit, dan Ṁ - 2C Skew-Symmetry</h3></summary>
  <p><strong>Catatan:</strong> Membahas sifat struktural dinamika robot yang menjamin kestabilan kontrol PD dengan kompensasi gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sifat pasivitas dan kesimetrian miring Ṁ - 2C untuk memeriksa konsistensi model dinamika.</p>
  <h4>Poin bahasan</h4><p>Batas atas dan bawah nilai eigen matriks M(q); sifat skew-symmetric Ṁ(q) - 2C(q,q̇) dengan simbol Christoffel; konsekuensi pasivitas dari torsi ke kecepatan sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang vektor v ∈ ℝ^n, berlaku v^T (Ṁ(q) - 2C(q,q̇)) v = 0 serta λ_min ||v||^2 ≤ v^T M(q) v ≤ λ_max ||v||^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit numerik: (1) pilih q dan q̇ acak; (2) hitung turunan waktu Ṁ secara numerik atau analitik; (3) periksa norma matriks (Ṁ - 2C) + (Ṁ - 2C)^T harus mendekati nol hingga presisi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dalam simulasi energi mekanis total bertambah saat τ = 0 dan gesekan nol, besar kemungkinan definisi matriks C(q,q̇) tidak konsisten dengan M(q). Latihan: periksa apakah matriks skew-symmetric 2×2 selalu memiliki elemen diagonal nol.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kestabilan LaSalle lengkap diserahkan ke literatur teori kendali nonlinear.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas desain PD plus gravitasi (Bab 6) dan pasivitas impedance control (Bab 12). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Memfaktorkan suku Coriolis secara sembarang sehingga merusak sifat pasivitas dan menggagalkan uji energi numerik.</p>
  </details>
  <details>
  <summary><h3>C. Efek Inersia Terrefleksi Motor versus Inersia Lengan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio reduksi roda gigi N_g memengaruhi dominasi inersia motor terhadap kopling antar-sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan inersia motor terrefleksi terhadap inersia link untuk memutuskan apakah kontrol desentralisasi memadai.</p>
  <h4>Poin bahasan</h4><p>Inersia rotor J_m; inersia terrefleksi sisi beban N_g^2 J_m; efek peredaman kopling dinamika oleh rasio roda gigi tinggi; perbedaan robot direct-drive terhadap robot berasio tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total inersia efektif pada sendi i: M_{eff,ii} = M_{link,ii}(q) + N_{g,i}^2 J_{m,i} (kg·m^2). Rasio dominansi motor R_m = (N_g^2 J_m) / M_{link,max}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila R_m ≫ 1 (misalnya R_m &gt; 5), efek perubahan konfigurasi lengan dan kopling Coriolis berkurang drastis sehingga PID desentralisasi bekerja cukup baik; bila R_m &lt; 1, dinamika multivariabel wajib dikompensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor berinersia J_m = 2×10^{-4} kg·m^2 dengan N_g = 100 memiliki inersia terrefleksi 2,0 kg·m^2. Bila inersia link bervariasi 0,3–0,8 kg·m^2, variasi total inersia hanya sekitar 22%. Latihan: hitung ulang variasi jika N_g = 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elastisitas gigi atau defleksi sabuk penggerak pada frekuensi resonansi tinggi.</p>
  <h4>Keterkaitan</h4><p>Membantu memilih antara kontrol PID sendi independen (Bab 5) dan computed torque (Bab 8). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku N_g^2 ketika menghitung inersia ekuivalen di sisi beban sehingga salah memilih rasio reduksi atau gain servo.</p>
  </details>
  <details>
  <summary><h3>D. Model Gesekan Sendi: Viscous, Coulomb, dan Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen gesekan utama pada transmisi robot dan pengaruhnya pada gerak lambat serta kontrol gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan kurva gesekan statis-dinamis pada sendi untuk keperluan kompensasi feedforward maupun analisis stick-slip.</p>
  <h4>Poin bahasan</h4><p>Gesekan kental (viscous) b q̇; gesekan kering Coulomb f_c sign(q̇); efek Stribeck saat berpindah dari diam ke bergerak; fenomena stick-slip pada kecepatan sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Stribeck standar: τ_f(q̇) = [f_c + (f_s - f_c)exp(-(q̇/v_s)^2)] sign(q̇) + b q̇ (N·m), dengan f_s torsi gesek statis dan v_s kecepatan Stribeck (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi eksperimental: jalankan sendi pada 8–10 tingkat kecepatan konstan maju dan mundur setelah mengurangkan gravitasi, lalu regresi torsi terhadap q̇ untuk memperoleh f_c dan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika f_c = 1,8 N·m dan b = 0,4 N·m·s/rad, pada q̇ = 0,5 rad/s gesekan total mencapai 2,0 N·m (90% didominasi Coulomb). Latihan: jelaskan mengapa transisi tanda sign(q̇) dekat nol dapat memicu chattering bila dikompensasi mentah.</p>
  <h4>Batas Cakupan</h4><p>Model gesekan dinamis mikro seperti LuGre tidak diturunkan secara rinci; dibahas sebagai opsi lanjutan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada kompensasi gesekan Bab 6 dan perbaikan sensitivitas estimasi gaya tanpa sensor Bab 10. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengkompensasi gesekan Coulomb memakai fungsi sign() diskontinu tanpa zona transisi tanh() sehingga memicu getaran halus saat diam.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Beban Ujung Efektor (Payload) terhadap Model Dinamika</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan massa, pusat massa, dan inersia ketika robot membawa benda kerja dengan bobot berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui parameter beban (payload) secara sistematis agar akurasi pelacakan dan batas torsi tetap terjaga.</p>
  <h4>Poin bahasan</h4><p>Parameter inersia beban (m_p, r_{com}, I_p); pergeseran torsi gravitasi dan matriks M(q); dampak kesalahan setting payload pada deteksi tabrakan kolaboratif dan kontrol gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan torsi gravitasi statis akibat beban: Δg(q) = J_v^T(q) [0, 0, -m_p g]^T + J_ω^T(q) (r_{com} × m_p g_vec).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi payload: (1) masukkan m_p dan offset pusat massa di kontroler sebelum uji; (2) ukur galat posisi saat lengan dihentikan horizontal; (3) bandingkan torsi prediksi dengan torsi terukur pada dua postur berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: benda kerja 5 kg dengan offset 0,15 m dari flens menghasilkan torsi gravitasi tambahan sekitar 7,36 N·m pada sendi pergelangan. Latihan: hitung galat estimasi gaya eksternal vertikal jika massa beban 2 kg lupa dimasukkan ke model.</p>
  <h4>Batas Cakupan</h4><p>Prosedur identifikasi otomatis penuh berbasis least squares hanya diringkas sebagai rujukan praktikum.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kalibrasi bias sensor gaya (Bab 10) dan pemantauan torsi keselamatan (Bab 19). Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan massa beban nol pada robot kolaboratif saat membawa pahat 3 kg sehingga robot salah memicu alarm tabrakan terus-menerus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kontrol Ruang Sendi Desentralisasi dan PID Sendi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan, implementasi diskret, dan batasan praktis kontrol PID independen pada tiap sendi manipulator.</p>
  <details>
  <summary><h3>A. Kontrol Proporsional-Derivatif (PD) Sendi dan Peredaman Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana aksi P dan D membentuk pegas-peredam virtual pada setiap sumbu sendi manipulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan penguatan K_p dan K_d terhadap frekuensi alami serta rasio redaman sistem sendi orde dua.</p>
  <h4>Poin bahasan</h4><p>Model linier sendi terisolasi J_eff q̈ + B_eff q̇ = τ; peran K_p menentukan kekakuan dan waktu naik; peran K_d membentuk redaman aktif dan menekan overshoot.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali PD: τ = K_p e_q + K_d ė_q, dengan e_q = q_d - q (rad), K_p (N·m/rad), dan K_d (N·m·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan parameter orde dua: ω_n = √(K_p / J_eff) dan ζ = (B_eff + K_d) / (2√(J_eff K_p)). Untuk redaman kritis (ζ = 1), pilih K_d = 2√(J_eff K_p) - B_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila J_eff = 0,5 kg·m^2, B_eff = 0,2 N·m·s/rad, dan target ω_n = 10 rad/s pada ζ = 1, maka K_p = 50 N·m/rad dan K_d = 9,8 N·m·s/rad. Latihan: hitung overshoot jika K_d diturunkan menjadi 4,8 N·m·s/rad.</p>
  <h4>Batas Cakupan</h4><p>Analisis hanya akurat pada kondisi linier tanpa saturasi torsi maupun resonansi fleksibel roda gigi.</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh skema kontrol gerak sendi dan batu loncatan ke Bab 6–8. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan K_p tinggi dengan K_d terlalu kecil sehingga sendi mengalami osilasi tajam setiap kali menerima perubahan referensi langkah.</p>
  </details>
  <details>
  <summary><h3>B. Aksi Integral (PID) untuk Menghilangkan Galat Tunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penambahan suku integral guna mengatasi gangguan konstan seperti gravitasi tak terkompensasi dan gesekan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang komponen integral PID dengan batas penguatan aman untuk menekan galat tunak tanpa merusak stabilitas.</p>
  <h4>Poin bahasan</h4><p>Posisi nol dan kutub akibat integrator; kompromi antara kecepatan penghapusan galat tunak dan penurunan margin fasa; bahaya osilasi limit cycle bila berinteraksi dengan gesekan Coulomb.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum PID standar: τ = K_p e_q + K_i ∫ e_q dt + K_d ė_q, dengan K_i = K_p / T_i (N·m/(rad·s)) dan T_i waktu integral (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan penempatan T_i: pilih T_i ≥ 5/ω_n hingga 10/ω_n agar sudut fasa negatif integrator tidak menggerus margin fasa di dekat frekuensi potong ω_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika torsi gravitasi tak terkompensasi sebesar 6 N·m dan K_p = 120 N·m/rad, kontrol PD menyisakan galat tunak 0,05 rad (2,86°); menambahkan K_i = 40 N·m/(rad·s) menghilangkan galat tersebut secara bertahap. Latihan: estimasi waktu untuk menghilangkan 90% galat awal bila T_i = 0,8 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penalaan auto-tune relay berbasis teori kendali adaptif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol PD di subbab 5A dan dibandingkan dengan kompensasi gravitasi eksplisit di Bab 6. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan K_i besar untuk melawan beban gravitasi yang berubah-ubah cepat sehingga terjadi overshoot besar saat lengan melewati titik vertikal.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Diskret PID dan Derivative-on-Measurement</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma PID waktu diskret yang aman terhadap lonjakan referensi langkah (derivative kick).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan hukum PID dalam kode kontroler berwaktu cuplik tetap T_s dengan derivatif berbasis pengukuran.</p>
  <h4>Poin bahasan</h4><p>Diskretisasi Tustin (bilinear) dan Euler mundur; penyebab derivative kick saat e_q melompat seketika; penggantian K_d ė_q menjadi -K_d q̇ terfilter.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diskret: u[k] = K_p e[k] + I[k] + D[k], dengan I[k] = I[k-1] + K_i T_s e[k] dan D[k] = α D[k-1] - K_d (1-α) (q[k]-q[k-1])/T_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan implementasi tiap siklus T_s: (1) baca q[k]; (2) hitung e[k] = q_d[k] - q[k]; (3) hitung P, D (dari q), dan I tentatif; (4) jenuhkan u[k] ke ±τ_max dan lakukan anti-windup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika referensi melompat 0,1 rad dalam 1 ms dengan K_d = 5, derivatif atas galat menghasilkan hentakan 500 N·m, sedangkan derivative-on-measurement menghindari lonjakan tersebut. Latihan: tuliskan pseudokode lima baris pembaruan D[k] terfilter.</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi fixed-point arithmetic mikrokontroler tidak dibahas; diasumsikan floating-point 32/64-bit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain kontinu (5A–5B) ke praktik kode real-time pada drive (Bab 2) dan validasi tuning (Bab 17). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menghitung suku derivatif langsung dari perubahan sinyal referensi tangga sehingga aktuator mengalami kejut mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas PID Desentralisasi terhadap Kopling Antar-Sendi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi di mana interaksi inersia dan Coriolis antar-sendi mulai merusak kinerja PID independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas kecepatan dan percepatan saat strategi PID desentralisasi masih dapat dipertahankan.</p>
  <h4>Poin bahasan</h4><p>Istilah gangguan kopling d_i(q,q̇,q̈) = ∑_{j≠i} M_{ij} q̈_j + C_i q̇; pengaruh rasio gigi; skenario beban berubah mendadak pada sendi bahu akibat ayunan lengan bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gangguan efektif pada sendi i: M_{eff,ii} q̈_i + B_{eff,i} q̇_i + d_i(t) = τ_i, dengan rasio gangguan terhadap torsi kendali r_d = ||d||/||τ||.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sensitivitas: (1) gerakkan hanya sendi 2 sementara sendi 1 dikunci di posisi referensi; (2) ukur penyimpangan puncak sendi 1; (3) bila penyimpangan melebihi toleransi tugas, aktifkan feedforward dinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika sendi 2 berakselerasi 10 rad/s^2 dengan elemen kopling M_{12} = 0,8 kg·m^2, sendi 1 menerima torsi gangguan mendadak 8 N·m. Latihan: hitung galat posisi sementara sendi 1 jika K_{p,1} = 160 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Desain pengendali multivariabel LQR/H-infinity penuh tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perlunya feedforward torsi pada Bab 7 dan computed torque pada Bab 8. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan gangguan kopling kecepatan tinggi hanya dengan menaikkan K_p sampai mendekati batas getaran resonansi mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Set-Point dengan Profil Trajektori Halus</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan peran pembentukan referensi halus agar pengendali PID sendi bekerja dalam daerah linier tanpa hentakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang masukan referensi posisi-kecepatan trapezoidal dan S-curve sederhana sebagai input aman bagi loop sendi.</p>
  <h4>Poin bahasan</h4><p>Kegagalan referensi langkah murni; perbandingan profil trapezoidal (percepatan diskontinu) terhadap S-curve (jerk terbatas); sinkronisasi waktu tiba antar-sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil trapesium memiliki batas v_max (rad/s) dan a_max (rad/s^2); waktu akselerasi t_a = v_max / a_max dan jarak akselerasi Δq_a = 0,5 a_max t_a^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek profil segitiga vs trapesium: jika jarak total Δq &lt; v_max^2 / a_max, kecepatan puncak tereduksi menjadi v_peak = √(Δq · a_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Δq = 1,0 rad, v_max = 2 rad/s, dan a_max = 4 rad/s^2, t_a = 0,5 s, Δq_a = 0,5 rad, sehingga profil menjadi segitiga sempurna berdurasi total 1,0 s. Latihan: hitung durasi total jika Δq = 2,0 rad.</p>
  <h4>Batas Cakupan</h4><p>Optimasi lintasan bebas rintangan (RRT/PRM) merupakan topik perencanaan gerak terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan referensi untuk Bab 7 (feedforward) dan Bab 18 (pembatasan kecepatan, akselerasi, dan jerk). Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memberikan perintah loncatan sudut langsung ke pengendali posisi saat pengujian laboratorium sehingga memicu arus puncak berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kompensasi Gravitasi, Gesekan, dan Backlash pada Sendi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik kompensasi nonlinier praktis yang ditambahkan ke pengendali sendi guna meningkatkan ketelitian dan kelancaran gerak.</p>
  <details>
  <summary><h3>A. Kompensasi Gravitasi Eksplisit (PD + g(q))</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan model torsi gravitasi langsung ke keluaran PD untuk mencapai kestabilan titik setel tanpa ketergantungan pada integrator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang hukum kendali PD dengan kompensasi gravitasi dan menghitung penurunan galat tunak pada berbagai postur lengan.</p>
  <h4>Poin bahasan</h4><p>Bentuk hukum kendali τ = K_p e_q - K_d q̇ + g(q); alasan kestabilan global asimtotik pada regulasi titik setel; keuntungan pada mode ajar-tangan (hand-guiding / zero-gravity mode).</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi kompensasi gravitasi τ_g = ĝ(q) (N·m) dengan galat model Δg = g(q) - ĝ(q). Galat posisi tunak sisa menjadi e_{q,ss} = K_p^{-1} Δg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi: (1) kunci lengan pada 3–4 postur statis terukur; (2) catat arus motor rata-rata saat diam; (3) cocokkan parameter massa efektif dan panjang pusat massa m_i l_{c,i}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan horizontal dengan torsi gravitasi 25 N·m, bila ĝ(q) akurat 95% (Δg = 1,25 N·m) dan K_p = 250 N·m/rad, galat tunak turun dari 0,1 rad menjadi hanya 0,005 rad. Latihan: jelaskan mengapa mode hand-guiding cukup menetapkan K_p = 0 dan K_d kecil.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup regulasi titik setel; untuk pelacakan lintasan cepat diperlukan feedforward inersia di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menggantikan beban kerja integrator Bab 5 dan menjadi fitur inti robot kolaboratif (ISO/TS 15066). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah tanda gravitasi terbalik pada konfigurasi terpasang di langit-langit sehingga lengan justru jatuh lebih cepat.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Gesekan Viscous dan Coulomb dengan Zona Halus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengimbangi torsi gesekan sendi tanpa memicu chattering pada kecepatan mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan feedforward gesekan berbasis kecepatan referensi yang terhaluskan oleh fungsi hiperbolik tangen.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kompensasi berbasis q̇ aktual versus q̇_d referensi; penggunaan tanh(q̇/ε) untuk menghaluskan transisi Coulomb; risiko over-compensation yang menyebabkan osilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model kompensasi halus: τ̂_f(q̇_d) = f̂_c tanh(q̇_d / v_0) + b̂ q̇_d (N·m), dengan v_0 parameter kehalusan (mis. 0,02–0,05 rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konservatif industri: terapkan faktor skala 0,7–0,9 pada f̂_c hasil identifikasi untuk mencegah efek redaman negatif ketika suhu pelumas berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika f̂_c = 2,0 N·m dan v_0 = 0,05 rad/s, pada q̇_d = 0,05 rad/s kompensasi menghasilkan tanh(1)·2,0 ≈ 1,52 N·m secara mulus. Latihan: hitung nilai kompensasi pada q̇_d = 0,01 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi gesekan berbasis perubahan suhu pelumas daring hanya disebut sebagai praktik pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan parameter identifikasi gesekan dari Bab 4 untuk memperbaiki tracking arah bolak-balik Bab 7. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kompensasi gesekan lebih dari 100% sehingga sendi tidak berhenti tepat di target melainkan berayun perlahan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Backlash Roda Gigi dan Strategi Mitigasi Kendali</h3></summary>
  <p><strong>Catatan:</strong> Membahas ketidaklinieran celah bebas (deadzone) pada transmisi roda gigi dan cara meredam efek loncatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala backlash pada sinyal galat posisi serta memilih mitigasi mekanis atau perangkat lunak yang realistis.</p>
  <h4>Poin bahasan</h4><p>Celah sudut θ_b (deadzone) saat pembalikan arah gerak; limit cycle pada dual-encoder; strategi pra-beban mekanis versus bias torsi dan pengurangan gain di dekat kecepatan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar celah sisi beban θ_b (rad) setara galat posisi Δx_b = L_arm · θ_b (m). Pada lengan 0,6 m, celah 1 arcmin (0,00029 rad) menghasilkan selisih 0,17 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji identifikasi backlash: perintahkan langkah maju kecil lalu mundur dengan besar yang sama sambil merekam perbedaan posisi ujung efektor menggunakan dial indicator atau laser tracker.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aplikasi pemesinan ringan, penambahan motor penggerak kembar bermuatan lawan arah (anti-backlash preload) lebih efektif daripada memaksa gain PID tinggi. Latihan: hitung selisih posisi TCP untuk θ_b = 2 arcmin dan lengan 1,0 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur roda gigi presisi atau perakitan reducer sikloidal.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan penempatan dual-encoder pada Bab 2 dan batas kepekaan force control Bab 10. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan backlash mekanis hanya dengan menaikkan gain integral yang justru memperparah bunyi tumbukan gigi.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Defleksi Elastis Roda Gigi Berbasis Model Pegas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan koreksi posisi terhadap kelenturan torsi transmisi saat robot menahan beban statis berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut defleksi torsi akibat torsi gravitasi atau beban eksternal untuk mengoreksi referensi posisi motor.</p>
  <h4>Poin bahasan</h4><p>Kekakuan torsi katalog reducer k_t (N·m/rad); pergeseran elastis δ = τ / k_t; kompensasi feedforward sudut motor θ_{m,comp} = N_g (q_d + τ̂ / k_t).</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi sudut beban akibat torsi total τ̂: δ = τ̂ / k_t (rad). Untuk beban 200 N·m pada reducer k_t = 40.000 N·m/rad, defleksi mencapai 0,005 rad (0,29°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) estimasi torsi statis τ̂ = ĝ(q_d) + J^T w_e; (2) hitung δ = τ̂ / k_t; (3) tambahkan δ ke referensi sudut sebelum dikalikan N_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan 1,2 m, defleksi 0,005 rad menyebabkan penurunan ujung efektor sebesar 6 mm jika tanpa koreksi. Latihan: hitung sisa galat setelah koreksi bila estimasi kekakuan k_t meleset 15%.</p>
  <h4>Batas Cakupan</h4><p>Model fleksibilitas multi-mode frekuensi tinggi di atas resonansi pertama berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan presisi statis manipulator berasio tinggi tanpa harus mengganti struktur mekanis. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi defleksi elastis menggunakan konstanta kekakuan linier tunggal pada torsi rendah di mana kurva reducer bersifat nonlinier.</p>
  </details>
  <details>
  <summary><h3>E. Audit Mode Zero-Gravity dan Keselamatan Tangan Operator</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keamanan praktis ketika manipulator dioperasikan dalam mode kompensasi gravitasi untuk pengajaran manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist pengujian stabilitas dan keamanan saat robot dijalankan pada mode hand-guiding.</p>
  <h4>Poin bahasan</h4><p>Uji keseimbangan melayang (drift nol); pengaruh galat torsi gesekan terhadap rasa ringan lengan; syarat tombol dead-man tiga posisi dan batas kecepatan saat hand-guiding.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya dorong operator yang dirasakan F_hand ≈ ||J^{-T} (Δg + τ_f)|| (N). Redaman virtual ringan B_v &gt; 0 dipasang untuk mencegah lengan melaju bebas saat dilepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) tekan dead-man dan lepaskan lengan di 5 postur berbeda; (2) pastikan drift posisi &lt; 10 mm dalam 5 detik; (3) verifikasi batas kecepatan TCP ≤ 250 mm/s sesuai mode ajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kompensasi gravitasi kurang 1,5 N·m pada jangkauan 0,75 m, operator harus menahan sekitar 2 N agar lengan tidak turun perlahan. Latihan: sebutkan tiga hal yang wajib dicek ulang setelah mengganti gripper.</p>
  <h4>Batas Cakupan</h4><p>Standar sertifikasi lengkap keselamatan sel robot dibahas lebih terarah pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan aplikasi langsung kompensasi model menuju standar keselamatan ISO/TS 15066. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan seluruh redaman sendi (K_d = 0) pada mode zero-gravity sehingga lengan terasa liar dan sulit dikendalikan operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kontrol Feedforward Posisi, Kecepatan, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penambahan jalur umpan maju (feedforward) berbasis lintasan referensi untuk memangkas galat pelacakan tanpa menaikkan gain umpan balik secara ekstrem.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Umpan Maju versus Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran antisipatif feedforward dari peran korektif feedback dalam sistem kendali gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa feedforward dapat menurunkan galat pelacakan lintasan tanpa mengurangi margin stabilitas loop tertutup.</p>
  <h4>Poin bahasan</h4><p>Diagram blok dua derajat kebebasan (2-DOF control); ketergantungan feedback pada galat yang sudah terjadi; kebutuhan model fisik bagi feedforward; kekebalan terhadap derau sensor karena memakai sinyal referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total torsi perintah: τ = τ_ff(q_d, q̇_d, q̈_d) + τ_fb(e_q, ė_q). Bila τ_ff sempurna, e_q → 0 bahkan dengan gain feedback sedang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan perancangan: (1) pastikan kestabilan loop tertutup feedback terlebih dahulu; (2) tambahkan τ_ff secara bertahap dari 0% hingga 100%; (3) ukur penurunan e_RMS pada kecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan feedforward pada robot gantry dapat memangkas galat sudut tajam dari 1,2 mm menjadi 0,15 mm tanpa memicu osilasi. Latihan: sebutkan alasan feedforward tidak mampu menolak gangguan eksternal tak terduga seperti tumbukan.</p>
  <h4>Batas Cakupan</h4><p>Teori inversi sistem non-minimum phase lanjutan tidak dibahas dalam bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengendali PID sendi (Bab 5) dan menjadi pendahulu computed torque (Bab 8). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan feedforward berbasis referensi q̈_d yang mengandung lonjakan tak terfilter sehingga justru mengejutkan aktuator.</p>
  </details>
  <details>
  <summary><h3>B. Feedforward Kecepatan untuk Mengurangi Galat Ramp</h3></summary>
  <p><strong>Catatan:</strong> Membahas pengumpan maju sinyal kecepatan referensi guna menghilangkan keterlambatan pelacakan pada gerak konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien K_{vff} agar respons posisi mengikuti lintasan kecepatan tetap dengan galat fasa minimal.</p>
  <h4>Poin bahasan</h4><p>Hubungan galat ramp e_ss dengan K_p dan gesekan viscous B_eff; jalur bypass kecepatan langsung ke masukan loop kecepatan drive; efek penyetelan K_{vff} 90–100%.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali PD + VFF: u_v = K_{vff} q̇_d + K_p (q_d - q). Pada sistem ideal, K_{vff} = 100% menghilangkan lag kecepatan tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penalaan: (1) jalankan profil trapesium kecepatan konstan; (2) amati galat e_q pada segmen datar; (3) naikkan K_{vff} dari 0% sampai galat datar mendekati nol tanpa overshoot saat deselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika galat pelacakan pada segmen datar 1 rad/s adalah +0,04 rad, menaikkan K_{vff} ke 0,95 umumnya memangkas galat tersebut menjadi di bawah 0,003 rad. Latihan: hitung tanda galat bila K_{vff} disetel terlalu tinggi (115%).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur mode kecepatan atau loop kaskade yang menyediakan input velocity feedforward.</p>
  <h4>Keterkaitan</h4><p>Praktik standar pada servo drive (Bab 2) dan diuji ulang dalam prosedur tuning Bab 17. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan K_{vff} di atas 100% untuk menutupi kompensasi gesekan yang kurang sehingga menyebabkan posisi mendahului target saat mulai bergerak.</p>
  </details>
  <details>
  <summary><h3>C. Feedforward Akselerasi Inersia pada Sendi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan injeksi torsi proporsional terhadap percepatan referensi guna menekan galat puncak saat mulai dan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gain feedforward akselerasi K_{aff} dari estimasi inersia efektif sendi dan memverifikasinya pada profil percepatan.</p>
  <h4>Poin bahasan</h4><p>Kontribusi torsi inersia J_eff q̈_d selama fase akselerasi; perbedaan respons K_{aff} pada beban kosong versus beban penuh; efek keterlambatan fasa drive terhadap penyetelan aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi feedforward akselerasi: τ_{aff} = K_{aff} q̈_d = Ĵ_{eff} q̈_d (N·m). Rasio akurasi ρ_J = Ĵ_{eff}/J_{eff}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) berikan profil S-curve berdurasi pendek; (2) amati galat puncak selama fase percepatan; (3) sesuaikan K_{aff} hingga galat berbalik tanda dari tertinggal menjadi mendahului lalu pilih titik tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila J_eff = 0,8 kg·m^2 dan percepatan referensi 15 rad/s^2, motor membutuhkan 12 N·m seketika. Tanpa K_{aff}, loop PD harus menunggu galat membesar dulu untuk menghasilkan torsi tersebut. Latihan: hitung torsi feedforward saat beban menambah inersia 0,3 kg·m^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoreksi variasi matriks inersia silang M_{ij}(q) antar-sendi; hal tersebut ditangani di subbab 7D dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Bekerja optimal bersama profil halus S-curve (Bab 5E dan Bab 18). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menghitung K_{aff} berdasarkan nilai inersia rotor saja tanpa memasukkan beban lengan terrefleksi.</p>
  </details>
  <details>
  <summary><h3>D. Feedforward Dinamika Penuh Berbasis Model Referensi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas feedforward satu sumbu menjadi model dinamika multivariabel lengkap yang dievaluasi pada lintasan referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan feedforward dinamika referensi terhadap computed torque dalam hal kepekaan derau dan beban komputasi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi M(q_d)q̈_d + C(q_d,q̇_d)q̇_d + g(q_d); keunggulan bebas derau encoder dibanding umpan balik status penuh; pengurangan komputasi melalui evaluasi offline atau algoritma Newton-Euler rekursif.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali PD + dinamika referensi: τ = M̂(q_d)q̈_d + Ĉ(q_d,q̇_d)q̇_d + ĝ(q_d) + K_p e_q + K_d ė_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implementasi: (1) pastikan lintasan referensi terdiferensialkan hingga orde dua; (2) hitung τ_ff memakai Newton-Euler rekursif (kompleksitas O(n)); (3) jumlahkan dengan koreksi PD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada siklus kendali T_s = 1 ms untuk lintasan pengepakan berulang, memindahkan perhitungan dinamika RNEA ke tahap offline memangkas waktu komputasi real-time dari 0,22 ms menjadi 0,04 ms (penghematan sekitar 82%). Latihan: jelaskan mengapa feedforward referensi lebih tahan derau pengukuran daripada computed torque penuh.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis penuh algoritma rekursif Newton-Euler (RNEA) dirujuk ke buku teks robotika utama.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju linearisasi umpan balik computed torque pada Bab 8. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan feedforward dinamika referensi sementara indeks waktu tunda antara referensi dan aktuator belum disinkronkan.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Tunda Waktu dan Sinkronisasi Sinyal Feedforward</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek ketidakcocokan fasa antara jalur feedforward dan jalur feedback akibat latensi bus komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan penundaan waktu referensi q_d dengan keluaran feedforward agar tidak terjadi galat semu saat transien cepat.</p>
  <h4>Poin bahasan</h4><p>Sumber latensi (interpolasi, fieldbus, filter kecepatan); efek pergeseran 1–2 ms pada kecepatan 3 rad/s; teknik buffer tunda (FIFO) pada sinyal referensi umpan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat posisi semu akibat mismatch tunda Δt pada kecepatan q̇_d: e_{delay} ≈ q̇_d · Δt (rad). Pada q̇_d = 3 rad/s dan Δt = 2 ms, muncul galat semu 0,006 rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sinkronisasi: (1) ukur total tunda loop arus/drive dari perintah torsi ke perubahan kecepatan; (2) terapkan tunda padanan sebesar N_d siklus pada referensi posisi yang dibandingkan ke encoder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika torsi feedforward tiba 2 ms lebih cepat daripada pembacaan posisi di bus, menambahkan penundaan 2 siklus (1 kHz) pada q_d menyamakan waktu tiba keduanya. Latihan: hitung galat posisi semu di ujung lengan 0,9 m akibat Δt = 3 ms pada kecepatan sendi 2 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme sinkronisasi jam hardware IEEE 1588 / distributed clocks secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan detail implementasi kritis sebelum masuk ke Bab 8 dan penalaan Bab 17. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menilai model dinamika meleset padahal penyebab sebenarnya adalah ketidaksinkronan dua siklus komunikasi antara perintah dan bacaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Computed Torque Control dan Linearisasi Dinamik Terinversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep pengantar computed torque control (inverse dynamics control) yang membatalkan nonlinieritas manipulator secara real-time.</p>
  <details>
  <summary><h3>A. Konsep Linearisasi Umpan Balik (Inverse Dynamics)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan ide inti computed torque untuk mengubah dinamika manipulator nonlinier terkopel menjadi sistem linier terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk hukum kendali dinamik terinversi dan menunjukkan persamaan galat linier orde dua yang dihasilkan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan loop dalam (pembatalan nonlinieritas) dan loop luar (pengendali linier PD/PID); peran matriks inersia aktual M(q); persamaan sistem ekuivalen q̈ = a_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali: τ = M̂(q) a_q + n̂(q,q̇), dengan n̂ = Ĉ(q,q̇)q̇ + ĝ(q) + τ̂_f dan sinyal bantu a_q = q̈_d + K_v ė_q + K_p e_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika model eksak (M̂=M, n̂=n), substitusi menghasilkan persamaan galat terpisah: ë_q + K_v ė_q + K_p e_q = 0 untuk setiap sendi secara seragam di seluruh ruang kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan diagonal K_p = ω_n^2 I dan K_v = 2ζ ω_n I membuat semua sendi memiliki respons seragam ω_n = 15 rad/s tanpa peduli apakah lengan sedang terentang atau terlipat. Latihan: turunkan persamaan galat apabila K_p = 100 dan K_v = 20.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tingkat pengantar; analisis ketahanan robust L_2-gain atau adaptive inverse dynamics berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Mengangkat prinsip dinamika Bab 4 dan feedforward Bab 7 ke skema berbasis status penuh. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Mengira K_p pada computed torque bersatuan sama dengan K_p PID biasa (padahal di sini bersatuan s^{-2} karena dikalikan M(q)).</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Komputasi Real-Time dan Persyaratan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi tuntutan perangkat keras, mode drive, dan kualitas pembacaan sensor agar computed torque dapat bekerja stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan penerapan computed torque pada platform robot berdasarkan kecepatan CPU, mode CST, dan resolusi encoder.</p>
  <h4>Poin bahasan</h4><p>Persyaratan wajib mode torsi (CST); kompleksitas hitung O(n) Newton-Euler versus O(n^3) matriks eksplisit; amplifikasi derau pengukuran kecepatan q̇ dalam suku Coriolis kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran komputasi per siklus T_s: T_{RNEA} + T_{kin} + T_{comm} ≤ T_s. Suku Coriolis tumbuh sebanding kuadrat kecepatan (∝ q̇^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa kelayakan: (1) pastikan drive mendukung pembaruan torsi langsung minimal 500–1.000 Hz; (2) pastikan derau kecepatan cukup rendah; (3) uji determinisme jitter &lt; 10% dari T_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan 6-DOF memerlukan sekitar beberapa ratus operasi perkalian-penjumlahan per siklus memakai Newton-Euler, sehingga mudah dijalankan &lt; 0,1 ms pada CPU industri modern. Latihan: jelaskan konsekuensi jika computed torque dijalankan di atas mode posisi CSP.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kode C++/SIMD atau kompilasi FPGA di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pembahasan antarmuka drive Bab 2 dan kualitas estimasi kecepatan. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan computed torque pada kontroler lamban (misal 50 Hz) dengan derau encoder tinggi sehingga motor berdengung keras.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Ketidakcocokan Model (Model Mismatch) pada Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana galat parameter massa, inersia, atau beban memengaruhi sisa dinamika tak terbatalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suku gangguan residual akibat ketidakpastian model dan menjelaskan peran loop luar dalam meredamnya.</p>
  <h4>Poin bahasan</h4><p>Definisi galat ΔM = M - M̂ dan Δn = n - n̂; sifat persamaan galat non-ideal; penambahan aksi integral luar untuk menghilangkan offset beban tak terduga; batas kestabilan saat M̂ terlalu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan galat aktual: ë_q + K_v ė_q + K_p e_q = η(q,q̇,q̈), dengan η = M^{-1}(ΔM a_q + Δn) (rad/s^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan mitigasi praktis: (1) batasi over-estimation M̂ ≤ 1,2 M; (2) tambahkan koreksi integral terbatas K_i ∫ e_q dt pada a_q bila terdapat bias beban statis; (3) perbarui parameter payload sebelum operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila massa beban sebenarnya 4 kg tetapi di model tercatat 1 kg (Δm = 3 kg) pada jari-jari lengan efektif 0,5 m, terdapat galat inersia ΔI = 3 × 0,5^2 = 0,75 kg·m^2; saat percepatan referensi a_q = 8 rad/s^2, defisit torsi ΔM a_q = 6 N·m tampak sebagai keterlambatan yang memicu overshoot saat berhenti. Latihan: tunjukkan bahwa suku gangguan η akan nol apabila ΔM = 0 dan Δn = 0.</p>
  <h4>Batas Cakupan</h4><p>Desain pengendali robust sliding-mode atau kompensator adaptif penuh dirujuk ke literatur teori kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Memperjelas transisi dari model ideal (8A) ke perlindungan keselamatan dan validasi tuning (Bab 17). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan computed torque bebas dari kesalahan model sehingga membiarkan parameter payload default ketika mengganti alat kerja.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Praktis: PID + g(q) vs Feedforward vs Computed Torque</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks keputusan teknis untuk memilih arsitektur kontrol gerak sendi paling efisien bagi suatu aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan data, beban komputasi, ketahanan derau, dan kinerja pelacakan ketiga skema utama.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kuantitatif dan kualitatif pada robot industri berasio tinggi versus cobot/direct-drive; faktor biaya pemeliharaan dan kemudahan penalaan teknisi lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria evaluasi: (1) R_m = N_g^2 J_m / M_{link}; (2) kecepatan operasi puncak; (3) ketersediaan parameter CAD/identifikasi; (4) target galat RMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: pilih PID + g(q) untuk posisi lambat berasio tinggi; pilih Feedforward untuk jalur berkecepatan tinggi dengan model referensi stabil; pilih Computed Torque untuk robot direct-drive/kolaboratif atau dasar Impedance Control.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot paletisasi besar berasio gigi 120 cukup memakai PID + feedforward, sedangkan robot bedah atau cobot ringan sangat diuntungkan oleh computed torque. Latihan: susun rekomendasi pengendali bagi robot SCARA pick-and-place 200 siklus/menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis perbandingan harga lisensi perangkat lunak antar-vendor.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan klaster kontrol ruang sendi Bab 5–8 sebelum melangkah ke ruang operasional Bab 9. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan computed torque penuh pada robot industri sederhana yang tidak memiliki data inersia terverifikasi sehingga justru lebih sulit ditala.</p>
  </details>
  <details>
  <summary><h3>E. Koneksi Computed Torque ke Dinamika Ruang Operasional</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana konsep pembatalan dinamika yang sama dapat diperluas langsung ke koordinat ujung efektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis persamaan dasar kontrol dinamika ruang tugas sebagai penghubung antara Bab 8 dan Bab 9–12.</p>
  <h4>Poin bahasan</h4><p>Hubungan percepatan Kartesius ẍ = J q̈ + J̇ q̇; matriks inersia ruang tugas Λ(q) = (J M^{-1} J^T)^{-1}; persiapan konsep impedance control berbasis dinamika invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika q̈ = J^{-1}(a_x - J̇ q̇), substitusi ke persamaan dinamika memberikan τ = M J^{-1}(a_x - J̇ q̇) + C q̇ + g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi syarat: persamaan hanya terdefinisi baik selama matriks J(q) tidak singular (σ_min &gt; ambang aman); dekat singularitas wajib beralih ke skema teredam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan a_x = ẍ_d + K_v ė_x + K_p e_x, galat posisi Kartesius e_x juga meluruh secara linier seragam tanpa tergantung orientasi siku lengan. Latihan: periksa satuan tiap suku pada rumus J̇ q̇.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan dinamika penuh manipulator redundan dengan konsistensi inersia (dynamically consistent inverse).</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual langsung menuju Bab 9 (Task Space) dan Bab 12 (Impedance Control). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku J̇ q̇ dalam percepatan Kartesius sehingga muncul kesalahan dinamis besar saat lengan berputar cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kontrol Ruang Operasional (Task Space) dan Resolusi Redundansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perancangan hukum kendali posisi dan orientasi langsung pada koordinat ujung efektor serta pengelolaan manipulator redundan.</p>
  <details>
  <summary><h3>A. Pengendali PD Ruang Operasional Berbasis Transposisi Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skema sederhana kontrol ruang tugas tanpa memerlukan invers matriks Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang hukum kendali PD Kartesius dengan kompensasi gravitasi memakai J^T(q) dan menjelaskan perilakunya dekat singularitas.</p>
  <h4>Poin bahasan</h4><p>Konsep pegas-peredam virtual pada TCP; keunggulan tidak pernah meledak di dekat singularitas; kompromi dinamika tak seragam dibanding invers dinamika.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali: τ = J^T(q) (K_{p,x} e_x - K_{d,x} ẋ) + g(q), dengan K_{p,x} (N/m untuk posisi) dan K_{d,x} (N·s/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kestabilan dasar: pilih K_{p,x} dan K_{d,x} matriks diagonal definit positif. Gaya virtual yang dihasilkan oleh pegas di TCP adalah f_v = K_{p,x} e_x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila galat posisi TCP sebesar 2 mm dan K_{p,x} = 1.500 N/m, pengendali menciptakan gaya tarik virtual 3 N menuju target. Latihan: bandingkan jumlah operasi hitung skema J^T terhadap J^{-1} pada lengan 6-DOF.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pelacakan lintasan berkecepatan sangat tinggi karena tidak membatalkan kopel inersia.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendamping alami bagi stiffness control pada Bab 11 dan impedance control pada Bab 12. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2).</p>
  <h4>Kesalahan umum</h4><p>Mengira K_{p,x} dapat dinaikkan tak terbatas untuk mengatasi beban berat di titik singular padahal proyeksi torsi pada arah singular tetap nol.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Galat Orientasi: Euler, Rotasi Matriks, dan Kuaternion</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi jebakan gimbal lock dan diskontinuitas sudut saat merancang pengendali orientasi 3D ujung efektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor galat orientasi bebas singularitas menggunakan matriks rotasi atau kuaternion satuan.</p>
  <h4>Poin bahasan</h4><p>Kelemahan sudut Euler (gimbal lock pada pitch ±90°); definisi galat rotasi axis-angle; rumusan vektor galat kuaternion e_o = 2(η_e ε_d - η_d ε_e - ε_d × ε_e); konsistensi tanda double-cover q dan -q.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuaternion satuan Q = (η, ε) dengan η ∈ ℝ, ε ∈ ℝ^3, dan η^2 + ||ε||^2 = 1. Galat rotasi kecil e_o ∈ ℝ^3 sepadan dengan sudut putar δθ·k̂ (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan Q_d · Q ≥ 0 (balik tanda Q_d bila negatif agar mengambil jalur putar terpendek); (2) hitung e_o; (3) kalikan dengan matriks kekakuan orientasi K_{p,o} (N·m/rad).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika target dan pose saat ini berjarak 10° (0,1745 rad) di sekitar sumbu z, kuaternion menghasilkan setengah-sudut sin(5°) ≈ 0,0872 sehingga rumus e_o = 2(η_e ε_d - η_d ε_e - ε_d × ε_e) memberi vektor galat [0; 0; 0,174] rad tanpa loncatan ±180°. Latihan: cek bahwa ketika Q = Q_d, nilai e_o = [0; 0; 0].</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan eksponensial/logaritma grup Lie SO(3) secara mendalam; rujuk Lynx &amp; Park (2017) untuk formalisme geometris.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan kontrol pose 6-DOF pada Bab 9, kontrol gaya 6-sumbu (Bab 14), dan sinkronisasi multi-robot (Bab 16). Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan dua sudut Euler secara naif melintasi batas ±π sehingga robot berputar hampir satu putaran penuh untuk koreksi 2 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Inverse Kinematics Terintegrasi (CLIK) vs Kontrol Torsi Ruang Tugas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan loop posisi Kartesius berbasis kecepatan (CLIK) terhadap pendekatan berbasis torsi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur kontrol ruang tugas yang sesuai dengan kapabilitas drive (CSP/CSV vs CST).</p>
  <h4>Poin bahasan</h4><p>Algoritma Closed-Loop Inverse Kinematics q̇_d = J^†(v_d + K_c e_x); keuntungan untuk robot industri ber-mode CSP; keterbatasan dinamika dibanding kontrol torsi langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan CLIK: q̇_d = J^*(q) [v_d + K_c e_x], diikuti integrasi q_d(k) = q_d(k-1) + q̇_d T_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penalaan: pilih matriks K_c (satuan s^{-1}) sehingga bandwidth koreksi kinematik berada sedikit di bawah bandwidth loop posisi sendi dalam (misalnya K_c = 10–30 s^{-1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila galat posisi TCP sebesar 5 mm dan K_c = 20 s^{-1}, CLIK menghasilkan koreksi kecepatan 100 mm/s ke arah target yang kemudian dikonversi ke sudut sendi. Latihan: identifikasi penyebab melesetnya pelacakan bila K_c terlalu besar pada robot ber-loop lamban.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kendala tabrakan berbasis QP dalam IK tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjembatani mode drive CSP/CSV (Bab 2) dengan referensi ruang tugas di Bab 13 (admittance) dan Bab 16. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kecepatan sendi setelah perkalian J^* sehingga memerintahkan laju sendi melebihi kemampuan aktuator.</p>
  </details>
  <details>
  <summary><h3>D. Inersia Ruang Operasional Λ(q) dan Konsistensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep massa efektif ujung efektor yang dirasakan lingkungan saat kontak maupun akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa inersia efektif berubah terhadap postur dan bagaimana Λ(q) dipakai dalam kontrol ruang tugas.</p>
  <h4>Poin bahasan</h4><p>Definisi Λ(q) = (J M^{-1} J^T)^{-1}; elipsoid inersia dinamis; hubungan langsung ke gaya tumbukan pada robot kolaboratif; perbedaan antara massa lengan total dan massa efektif TCP.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik ruang tugas: K = 0,5 ẋ^T Λ(q) ẋ (J). Pada arah satuan û, massa efektif terarah adalah m_{eff}(û) = (û^T Λ^{-1} û)^{-1} (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung Λ^{-1} = J M^{-1} J^T (aman dihindari singularitas karena selalu terdefinisi); (2) ambil komponen translasi 3×3 untuk menghitung massa efektif benturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat lengan menumbuk penghalang dari arah radial penuh, massa efektif jauh lebih besar daripada dari arah tangensial karena kekakuan geometris siku. Latihan: sebutkan dampak massa efektif terhadap batas kecepatan aman ISO/TS 15066.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan algoritma dinamika konsisten penuh untuk rantai bercabang (humanoid).</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan gaya impak pada Bab 12, Bab 15, dan antarmuka keselamatan Bab 19. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa total manipulator sebagai pengganti massa efektif saat menghitung energi benturan pada berbagai konfigurasi.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Ruang Tugas pada Manipulator 7-DOF dengan Prioritas Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Memadukan pelacakan pose ujung efektor dengan tugas sekunder penghindaran batas sendi serta singularitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok kendali null-space yang menjaga keamanan sendi saat TCP tetap melakukan tugas operasional.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi tugas utama (pose TCP 6-DOF) dan tugas sekunder (pusat rentang sendi / manipulabilitas); stabilitas redaman ruang nol; risiko gerakan siku tak terduga dekat operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali torsi dengan ruang nol: τ = J^T F_x + (I - J^T J^{†T}) τ_0 + g(q), dengan τ_0 = -K_{0,p}(q - q_c) - K_{0,d} q̇.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) verifikasi peringkat baris penuh dari J; (2) tetapkan q_c di tengah rentang mekanis sendi; (3) batasi torsi ruang nol agar tidak mengganggu kontak lembut TCP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot 7-DOF melakukan inspeksi di dalam kabin mesin sambil memosisikan sikut jauh dari dinding tanpa memutus sudut pandang kamera di ujungnya. Latihan: jelaskan pentingnya menyertakan suku redaman -K_{0,d} q̇ pada τ_0.</p>
  <h4>Batas Cakupan</h4><p>Menghindari perencanaan gerak global multi-rintangan yang dibahas di bidang perencanaan lintasan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan kemampuan redundansi yang siap dipasangkan ke kontrol interaksi Bab 11–14. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ruang nol tanpa redaman sehingga siku robot berayun bebas terus-menerus walaupun ujung efektor diam di tempat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengukuran Gaya dan Torsi: Sensor 6-Sumbu, Kalibrasi, dan Derau</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan instrumentasi pengukuran wrench ujung efektor, kompensasi berat alat, serta estimasi torsi eksternal tanpa sensor khusus.</p>
  <details>
  <summary><h3>A. Prinsip Sensor Force-Torque (F/T) 6-Sumbu di Pergelangan</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara kerja, spesifikasi utama, dan pemasangan mekanis sensor F/T berbasis strain gauge pada flens robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih spesifikasi rentang ukur, resolusi, kekakuan, dan perlindungan beban lebih sensor F/T sesuai aplikasi.</p>
  <h4>Poin bahasan</h4><p>Komponen tiga gaya (F_x, F_y, F_z) dan tiga momen (M_x, M_y, M_z); matriks kalibrasi silang (crosstalk); rasio beban berlebih aman; kebutuhan kerangka transformasi tool frame.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal mentah jembatan s ∈ ℝ^6 diubah ke wrench w_s = K_{cal} s (N dan N·m). Kekakuan aksial/radial tipikal berkisar 10^6–10^8 N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi wrench dari sensor (S) ke ujung alat (T): w_T = Ad_{T_ST}^T w_S, yang menyertakan momen lengan tuas r_{ST} × f_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat ujung gerinda berada 0,18 m dari pusat sensor F/T dan menerima gaya samping 30 N, sensor juga membaca momen sebesar 5,4 N·m. Latihan: sebutkan risiko merusak sensor F/T berrentang 50 N apabila robot bergerak ke dinding dalam mode posisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi MEMS atau desain rangkaian penguat jembatan Wheatstone.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data umpan balik utama bagi impedance, admittance, dan hybrid control (Bab 12–14). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Melupakan offset pusat alat sehingga besar gaya dan momen pada titik kontak aktual selalu meleset.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Gravitasi Alat dan Penghapusan Bias (Tare)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur menghilangkan pembacaan berat sendiri gripper atau perkakas dari pengukuran gaya interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan memvalidasi kompensasi berat alat agar pembacaan gaya eksternal mendekati nol pada semua orientasi gerak bebas.</p>
  <h4>Poin bahasan</h4><p>Bias suhu/offset nol saat statis (tare); pemisahan kontribusi gaya berat alat m_t g dan momen pusat massa r_t × m_t g pada kerangka sensor yang ikut berputar; pengujian pada enam orientasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya interaksi bersih: f_e = f_meas - f_bias - R_S^T(q) [0, 0, -m_t g]^T; momen bersih: m_e = m_meas - m_bias - r_t × (R_S^T [0, 0, -m_t g]^T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi bias: (1) posisikan alat di minimal 6 orientasi berbeda dalam ruang bebas; (2) catat data rata-rata tiap pose; (3) selesaikan kuadrat terkecil linier untuk m_t, r_t, dan bias nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gripper seberat 1,2 kg tampak sebagai gaya +11,77 N atau -11,77 N ketika pergelangan dibalik 180° bila kompensasi orientasi mati. Latihan: hitung perubahan pembacaan F_z saat pergelangan dimiringkan 60° dari vertikal untuk alat 2 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi percepatan inersia alat saat manuver ekstrem &gt; 3G (disebut ringkas di poin batas).</p>
  <h4>Keterkaitan</h4><p>Wajib dijalankan sebelum mengaktifkan kontrol gaya tidak langsung/langsung pada Bab 11–14. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Melakukan tare sekali di pose vertikal lalu langsung mengubah orientasi robot tanpa kompensasi gravitasi dinamis sehingga gaya semu memicu gerak tak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Penyaringan Derau Gaya, Resonansi Alat, dan Trade-Off Tunda</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek getaran struktur dan derau elektronik pada kestabilan loop kontrol gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter lolos-rendah pada sinyal sensor F/T yang cukup meredam getaran tanpa menghancurkan margin fasa kontak.</p>
  <h4>Poin bahasan</h4><p>Spektrum derau elektronik vs frekuensi getaran lengan; dampak filter Butterworth orde 1/2 terhadap tunda fasa; fenomena instabilitas kontak akibat filter terlalu agresif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda kelompok filter orde satu dengan frekuensi potong f_c: τ_g ≈ 1 / (2π f_c) (s). Pada f_c = 10 Hz, τ_g ≈ 15,9 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman praktis: tetapkan f_c minimal 3–5× bandwidth loop gaya ω_{c,f}, serta gunakan deadband kecil (misalnya 0,2–0,5 N) di dekat nol untuk menghindari drift admittance saat tidak ada kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang LPF 5 Hz untuk menghilangkan derau pada pemolesan kaku memicu tunda &gt; 30 ms sehingga kontrol gaya langsung mudah berosilasi. Latihan: hitung frekuensi potong minimal bila target bandwidth loop gaya 8 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan sinyal adaptif berbasis wavelet tidak dibahas dalam bab dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas performa nyata dari admittance control (Bab 13) dan direct force control (Bab 14). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memasang filter rata-rata bergerak berjendela panjang agar grafik gaya tampak halus padahal pengendali menjadi tidak stabil saat menumbuk permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Torsi Eksternal Berbasis Arus Motor dan Momentum Observer</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif sensorless untuk mendeteksi kontak atau gaya interaksi melalui pengukuran arus dan model dinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan, batas resolusi, dan sensitivitas gesekan dari estimasi torsi eksternal berbasis arus dibandingkan sensor F/T.</p>
  <h4>Poin bahasan</h4><p>Hubungan τ_ext ≈ M q̈ + C q̇ + g + τ_f - K_t i_q; kelemahan akurasi akibat rasio roda gigi dan gesekan besar; ide dasar Generalized Momentum Observer untuk menghindari q̈.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan momentum p = M(q)q̇; sinyal residual r(t) = K_o (p(t) - ∫(τ_cmd - C^T q̇ - g - τ_f + r) dt) mendekati τ_ext terfilter orde satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan: gunakan estimasi motor untuk deteksi tabrakan kasar atau hand-guiding robot kolaboratif; gunakan sensor F/T pergelangan untuk pemolesan/perakitan yang menuntut resolusi &lt; 1 N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sendi dengan gesekan Coulomb 3 N·m dan ketidakpastian model 10%, resolusi gaya eksternal di ujung lengan 0,6 m sulit lebih baik dari ~1 N. Latihan: sebutkan mengapa momentum observer disukai dibanding invers dinamika langsung.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis penuh residual isolasi lokasi tabrakan berada pada literatur khusus deteksi tabrakan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi kontak bagi Bab 15 (mitigasi impak) dan keselamatan Bab 19. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menghitung τ_ext memakai percepatan numerik q̈ dari encoder resolusi rendah sehingga sinyal deteksi penuh derau palsu.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Torsi Sendi (Joint Torque Sensor) pada Robot Kolaboratif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran sensor torsi terintegrasi di setiap sendi untuk memampukan kontrol impedansi dan deteksi kontak di seluruh tubuh lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik sensor torsi sendi terhadap sensor F/T pergelangan tunggal dari sudut pandang keselamatan dan jangkauan.</p>
  <h4>Poin bahasan</h4><p>Konstruksi elastis strain gauge di sisi keluaran reducer; keuntungan menghilangkan pengaruh gesekan dan nonlinieritas gigi; kemampuan merasakan dorongan di siku/lengan bawah; kompromi kekakuan dan biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal torsi sendi terukur τ_J (N·m) memungkinkan umpan balik torsi dalam: τ_m = τ_d + K_{tp}(τ_d - τ_J) + K_{td}(τ̇_d - τ̇_J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji komparatif: jika kontak harus dideteksi di seluruh segmen lengan (link 1–6) bukan hanya di ujung alat, pilih arsitektur bersensor torsi sendi atau sel kulit taktil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator mendorong siku cobot untuk membuka ruang kerja; sensor F/T pergelangan tidak merasakan dorongan tersebut, sedangkan sensor torsi sendi 2–3 langsung merespons lembut. Latihan: identifikasi tiga keuntungan pengendalian torsi langsung di sisi keluaran reducer.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain mekanik pegas torsi atau kompensasi termal jembatan sensor internal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menyiapkan platform instrumentasi bagi kontrol interaksi Bab 11–14. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor F/T di pergelangan cukup untuk melindungi operator jika bagian siku lengan berisiko membentur tubuh manusia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kontrol Gaya Tidak Langsung: Compliance dan Stiffness Control</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kontrol interaksi tidak langsung yang mengatur gaya kontak lewat hubungan kekakuan pegas virtual tanpa memaksakan loop umpan balik gaya tertutup.</p>
  <details>
  <summary><h3>A. Kepatuhan Pasif Mekanis versus Kepatuhan Aktif Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan komponen compliance pasif seperti Remote Center Compliance (RCC) terhadap pengaturan kekakuan di kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara kepatuhan pasif, kepatuhan aktif, atau kombinasi keduanya sesuai frekuensi gangguan kontak.</p>
  <h4>Poin bahasan</h4><p>Mekanisme RCC untuk perakitan peg-in-hole cepat; batas bandwidth kepatuhan aktif akibat tunda loop servo; keuntungan kekakuan yang dapat diprogram ulang pada kepatuhan aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan pasif k_p (N/m) bereaksi seketika tanpa latensi (tunda = 0 ms). Kepatuhan aktif bekerja hingga batas bandwidth kontroler (umumnya 5–30 Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) gunakan RCC pasif pada impak berkecepatan tinggi (&gt; 0,5 m/s) dan geometri berulang; (2) gunakan kepatuhan aktif saat profil kekakuan harus berubah antar-langkah proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penyisipan pin silindris berdiameter 10 mm dengan celas 0,02 mm berjalan lebih mulus memakai RCC yang menyatukan pusat kekakuan di ujung pin. Latihan: sebutkan dua skenario ketika kepatuhan aktif unggul atas pegas mekanis.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanik detail bantalan elastomer RCC berada di ranah perancangan mekanikal, bukan bab ini.</p>
  <h4>Keterkaitan</h4><p>Membuka rumpun kontrol gaya tidak langsung sebelum masuk ke stiffness (11B) dan impedance (Bab 12). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kepatuhan aktif semata untuk meredam tumbukan mikro berfrekuensi &gt; 100 Hz yang melampaui bandwidth servo.</p>
  </details>
  <details>
  <summary><h3>B. Active Stiffness Control di Ruang Sendi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengubah gain proporsional sendi agar lengan bertindak seperti pegas torsi terprogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara matriks kekakuan sendi K_q dan kekakuan translasi yang muncul di ujung efektor.</p>
  <h4>Poin bahasan</h4><p>Modulasi gain K_{p,i} pada hukum PD + g(q); pengaruh postur terhadap anisotropi kekakuan TCP; keterbatasan pengendalian arah kekakuan independen di ruang Kartesius.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kekakuan sendi: τ = K_q (q_d - q) - D_q q̇ + g(q). Hubungan ke kekakuan ujung efektor: K_x = J^{-T} K_q J^{-1} (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan cepat: pada titik tanpa singularitas, untuk memperoleh kekakuan Kartesius target K_x, atur K_q ≈ J^T K_x J (umumnya menghasilkan matriks tak diagonal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lengan memiliki kekakuan sendi konstan K_q = diag(200, 100) N·m/rad, saat siku terentang lurus kekakuan radial bisa melonjak 10× lebih kaku dari arah tangensial. Latihan: hitung matriks K_x jika J adalah matriks identitas 2×2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilitas peralihan mendadak dari kekakuan tinggi ke rendah.</p>
  <h4>Keterkaitan</h4><p>Memperluas kontrol PD + g(q) Bab 6 menjadi alat pengatur gaya pasif sederhana. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan K_{p,i} sendi tanpa menyesuaikan kompensasi gravitasi sehingga lengan melorot turun di bawah berat sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Cartesian Stiffness Control untuk Kontak Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan definisi matriks kekakuan virtual langsung ke koordinat ujung efektor agar sejajar dengan geometri benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang matriks kekakuan Kartesius K_d diagonal terhadap kerangka tugas dan menghitung gaya kontak statis saat terjadi penetrasi virtual.</p>
  <h4>Poin bahasan</h4><p>Definisi pose kesetimbangan virtual x_0; rotasi matriks kekakuan K_d = R_t K_{local} R_t^T; gaya kontak statis f_e = K_d (x_0 - x).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya kontak tunak dalam sumbu normal n̂: f_n = k_{d,n} · Δx_n (N), dengan penetrasi referensi virtual Δx_n = x_{0,n} - x_{surf,n} (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) definisikan sumbu tugas (z normal permukaan, x–y tangensial); (2) atur k_{d,z} lunak (mis. 200–500 N/m) dan k_{d,x}, k_{d,y} kaku (mis. 2.000–5.000 N/m); (3) terapkan τ = J^T (K_d (x_0 - x) - D_d ẋ) + g(q).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menekan permukaan dengan gaya 15 N memakai k_{d,z} = 300 N/m, operator memprogram referensi virtual x_{0,z} sedalam 50 mm di belakang permukaan dinding. Latihan: berapa perubahan gaya jika tinggi permukaan meleset ±2 mm?</p>
  <h4>Batas Cakupan</h4><p>Stiffness control murni belum mengatur massa tampak saat kontak dinamis cepat; hal itu diperbaiki oleh impedance control di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Penghubung langsung dari Bab 9A menuju model pegas-peredam-massa Hogan pada Bab 12. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Mengatur kekakuan normal terlalu tinggi (mis. 10.000 N/m) sehingga variasi tinggi meja 1 mm memicu lonjakan gaya 10 N tak terduga.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Gaya Kontak terhadap Galat Geometri Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ketidakpastian posisi benda kerja memengaruhi gaya aktual pada kontrol kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas kekakuan virtual agar toleransi posisi lingkungan tetap menghasilkan gaya dalam rentang proses yang aman.</p>
  <h4>Poin bahasan</h4><p>Hubungan Δf_e = k_{eq} Δx_{env}, dengan kekakuan seri k_{eq} = (k_d k_e)/(k_d + k_e); kondisi ketika lingkungan sangat kaku (k_e ≫ k_d).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika k_e ≫ k_d, berlaku k_{eq} ≈ k_d sehingga galat gaya akibat kesalahan lokasi benda Δx_{env} sebesar Δf_e ≈ k_d · Δx_{env} (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain batas kekakuan: jika toleransi benda ±Δx_{tol} dan variasi gaya yang diizinkan ±Δf_{tol}, maka pilih k_d ≤ Δf_{tol} / Δx_{tol}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proses deburring dengan Δx_{tol} = ±1,5 mm dan Δf_{tol} = ±3 N, nilai maksimum kekakuan normal yang diizinkan adalah 2.000 N/m. Latihan: hitung variasi gaya aktual jika k_d dinaikkan menjadi 6.000 N/m pada toleransi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengompensasi deformasi plastis permukaan benda kerja yang lunak.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa regulasi gaya presisi tinggi pada permukaan tak rata memerlukan direct force control (Bab 14). Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Memilih k_d berdasarkan target kekakuan gerak bebas tanpa mengecek batas Δf_{tol}/Δx_{tol} ketika terjadi kontak.</p>
  </details>
  <details>
  <summary><h3>E. Kopling Redaman dalam Kepatuhan Aktif</h3></summary>
  <p><strong>Catatan:</strong> Membahas pentingnya menyertakan matriks redaman terarah D_d agar perilaku pegas virtual tidak memicu pantulan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai redaman kritis virtual yang menjaga energi kontak tetap terdisipasi secara aman.</p>
  <h4>Poin bahasan</h4><p>Hubungan rasio redaman ζ dengan kekakuan virtual K_d dan massa efektif Λ(q); risiko osilasi saat robot terlepas dari permukaan lunak; rumus desain D_d.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap sumbu lokal dengan massa efektif m_{eff} (kg) dan kekakuan k_d (N/m), redaman kritis adalah d_{crit} = 2√(m_{eff} k_d) (N·s/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyetelan: pilih d_d = 2ζ √(m_{eff} k_d) dengan ζ antara 0,7 dan 1,0 untuk respons kontak tanpa pantulan berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila m_{eff} = 4 kg dan k_d = 400 N/m, redaman kritis d_{crit} = 2√1600 = 80 N·s/m. Latihan: hitung gaya redaman seketika saat kecepatan mendekat 0,1 m/s dengan d_d = 64 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis redaman viskoelastis internal dari material permukaan lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan melengkapi persyaratan energi untuk Bab 12 (Impedance Control). Sumber: Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memasang matriks K_d tinggi tetapi D_d mendekati nol sehingga ujung efektor memantul-mantul saat menyentuh benda kerja keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Impedance Control: Prinsip, Model Target, dan Stabilitas Kontak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah teori dan implementasi impedance control menurut kerangka Neville Hogan agar manipulator menampilkan dinamika interaksi terprogram terhadap lingkungan.</p>
  <details>
  <summary><h3>A. Konsep Dasar Hogan: Mengendalikan Perilaku Dinamik, Bukan Sekadar Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan filosofi inti Hogan bahwa lingkungan inersial menuntut manipulator bertindak sebagai impedansi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan alasan fisik di balik dualitas impedansi (input gerak, output gaya) versus admitansi (input gaya, output gerak).</p>
  <h4>Poin bahasan</h4><p>Pasangan variabel usaha-aliran (effort-flow); mengapa massa lingkungan tidak dapat dihubungkan dengan sumber aliran murni tanpa lompatan gaya; definisi impedansi target orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Model impedansi target 1-DOF: m_d ẍ̃ + d_d ẋ̃ + k_d x̃ = f_e, dengan x̃ = x - x_d deviasi pose (m) dan f_e gaya eksternal (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kausalitas fisik: (1) identifikasi apakah lingkungan bersifat kaku/inersial atau lunak; (2) bila lingkungan adalah massa bebas/dinding kaku, modelkan robot sebagai impedansi Z_r(s) = F(s)/V(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan parameter m_d = 5 kg, d_d = 40 N·s/m, dan k_d = 80 N/m, dorongan tangan 16 N menggeser ujung efektor sejauh 0,2 m secara halus. Latihan: jelaskan perbedaan filosofis antara mengatur gaya konstan versus mengatur rasio gaya terhadap simpangan.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan nonlinear multi-port bond graph lengkap dirujuk langsung ke Hogan (1985).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual utama Bab 12 dan dibandingkan langsung dengan admittance di Bab 13. Sumber: Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengira impedance control akan otomatis melacak gaya referensi konstan padahal ia mengatur respons dinamik terhadap penyimpangan posisi.</p>
  </details>
  <details>
  <summary><h3>B. Formulasi Impedance Control Berbasis Dinamika Invers</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum torsi manipulator agar respons ujung efektor benar-benar mengikuti matriks inersia, redaman, dan kekakuan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis persamaan impedance control dengan pembentukan inersia (inertia shaping) menggunakan sensor gaya maupun tanpa pembentukan inersia.</p>
  <h4>Poin bahasan</h4><p>Hukum kendali M_d ë_x + D_d ė_x + K_d e_x = f_e; kebutuhan umpan balik f_e ketika M_d ≠ Λ(q); penyederhanaan tanpa sensor F/T bila M_d = Λ(q).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kendali lengkap: τ = M J^{-1}(ẍ_d + M_d^{-1}(D_d ė_x + K_d e_x - f_e) - J̇ q̇) + C q̇ + g + J^T f_e, dengan e_x = x_d - x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implementasi: (1) jika robot tidak memiliki sensor F/T cepat, pilih M_d = Λ(q) sehingga suku f_e saling menghilangkan; (2) jika ada sensor F/T, batasi rasio M_d/Λ(q) ≥ 0,5 demi kestabilan derau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menggerakkan beban berat pada robot kolaboratif bersensor torsi sendi, penggunaan M_d = 0,6 Λ membuat robot terasa lebih ringan bagi operator tanpa memicu osilasi. Latihan: tunjukkan bahwa suku f_e hilang tepat ketika M_d = Λ(q).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi adaptif parameter M_d daring terhadap benda kerja tak dikenal.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan model dinamika ruang operasional dari Bab 8E dan Bab 9D. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan M_d terlalu kecil (misalnya 0,05 Λ) yang mengamplifikasi derau sensor gaya hingga 20× lipat dan memicu getaran liar.</p>
  </details>
  <details>
  <summary><h3>C. Impedance Control di Ruang Sendi untuk Kepatuhan Multi-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan varian impedance di koordinat sendi yang tahan terhadap singularitas dan efektif bagi benturan di seluruh tubuh lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun hukum impedansi sendi dengan sensor torsi sendi untuk robot kolaboratif.</p>
  <h4>Poin bahasan</h4><p>Bentuk τ = K_{p,q}(q_d - q) + K_{d,q}(q̇_d - q̇) + g(q) + loop torsi dalam; keuntungan keamanan bila lengan bawah atau siku bersentuhan dengan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan impedansi sendi tertutup: M_q q̈̃ + D_q q̇̃ + K_q q̃ = τ_ext, dengan K_q (N·m/rad) dan D_q (N·m·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: (1) dorong link 3 dengan tangan pada mode siaga; (2) ukur torsi lawan saat simpangan 0,1 rad; (3) pastikan lengan kembali lembut ke q_d tanpa overshoot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot meja 7-DOF dengan K_q = diag(150, 150, 100, 80, 40, 40, 20) N·m/rad, kontak ringan di siku dapat diserap dengan aman sementara pergelangan tetap cukup mantap. Latihan: hitung torsi pemulih sendi bahu pada deviasi 0,08 rad.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan kekakuan arah Kartesius murni secara simultan di semua titik kontak.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan sensor torsi sendi (Bab 10E) dan skenario kolaborasi manusia-robot Bab 19. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan impedansi ruang sendi menjamin kekuatan seragam di ujung efektor di seluruh sudut jangkauan lengan.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas Interaksi dan Pasivitas Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi energi yang menjamin manipulator stabil saat menyentuh sembarang lingkungan pasif (termasuk dinding kaku).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep coupled stability dan batas frekuensi digital Z-width yang membatasi kekakuan virtual aman.</p>
  <h4>Poin bahasan</h4><p>Syarat pasivitas: energi masuk ke sistem selalu terbatas oleh energi tersimpan awal; efek waktu cuplik T_s sebagai sumber energi semu (non-pasif); definisi daerah Z-width (k_d vs d_d aman).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas stabilitas digital sederhana (pendekatan Colgate-Brown): d_d &gt; (k_d T_s)/2 + |b_m|, dengan b_m redaman fisik minimum mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas: (1) cek apakah T_s cukup kecil terhadap kekakuan target k_d; (2) bila muncul dengung saat menyentuh logam keras, turunkan k_d atau tingkatkan redaman fisik/virtual d_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika T_s = 1 ms dan k_d = 4.000 N/m, diperlukan redaman minimum sekitar 2 N·s/m hanya untuk melawan energi diskretisasi — belum termasuk tunda filter sensor. Latihan: hitung ulang kebutuhan redaman minimum bila T_s membesar ke 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuasi-linier passivity observer lanjutan berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Mendasari batas kekakuan di Bab 11, Bab 13, dan pencegahan pantulan Bab 15. Sumber: Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar gain kekakuan virtual pada frekuensi cuplik lambat lalu menyentuh meja baja sehingga lengan segera bergetar tak terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Variable Impedance Control untuk Tugas Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penjadwalan nilai K_d dan D_d selama tahapan tugas seperti mendekat, menyentuh, menggeser, lalu melepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang profil transisi kekakuan halus antar-fase operasi guna menghindari lonjakan torsi mendadak.</p>
  <h4>Poin bahasan</h4><p>Perubahan kekakuan bertahap vs seketika (step change); risiko injeksi energi saat K_d dinaikkan mendadak ketika galat posisi ≠ 0; penggunaan interpolasi linier atau sigmoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pegas virtual U = 0,5 k_d(t) ||x_d - x||^2. Laju perubahan energi U̇ = 0,5 k̇_d ||e_x||^2 + k_d e_x^T ė_x menunjukkan lonjakan energi bila k̇_d &gt; 0 besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) saat e_x besar, turunkan atau tahan k_d; (2) naikkan k_d secara halus selama 100–300 ms setelah e_x mendekati nol; (3) pastikan d_d diperbarui mengikuti 2ζ√(m_d k_d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penyisipan konektor, robot mendekat dengan k_d tinggi (3.000 N/m), beralih lunak ke k_d rendah (400 N/m) saat mendeteksi kontak, lalu mengunci kembali setelah terpasang. Latihan: jelaskan efek buruk jika k_d dinaikkan 5× dalam 1 ms saat e_x = 10 mm.</p>
  <h4>Batas Cakupan</h4><p>Optimasi profil impedansi berbasis pembelajaran penguatan (RL) dirujuk ke bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada transisi kontak bebas ke terkendala di Bab 15 dan perakitan otomatis. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Mengubah profil kekakuan secara diskontinu saat robot sedang menahan simpangan besar sehingga memicu sentakan gaya berbahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Admittance Control untuk Manipulator Kaku dan Berasio Roda Gigi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur admittance control yang mengubah pembacaan gaya eksternal menjadi modifikasi lintasan posisi untuk dijalankan di atas robot industri ber-mode CSP.</p>
  <details>
  <summary><h3>A. Arsitektur Dasar Admittance Control (Inner Position, Outer Force)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan struktur dua loop pada admittance control yang memampukan robot industri konvensional memiliki sifat lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan filter massa-pegas-peredam virtual untuk menghitung pergeseran referensi posisi dari pembacaan sensor F/T.</p>
  <h4>Poin bahasan</h4><p>Sensor F/T di pergelangan sebagai masukan luar; penyelesaian numerik persamaan dinamika admitansi; pengiriman x_cmd = x_d + Δx ke kontroler posisi dalam (CSP).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan admitansi target: M_a Δẍ + D_a Δẋ + K_a Δx = f_e - f_d, dengan M_a (kg), D_a (N·s/m), dan K_a (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskretisasi integrasi (semi-implicit Euler): (1) Δẍ = M_a^{-1}(f_e - f_d - D_a Δẋ - K_a Δx); (2) Δẋ[k] = Δẋ[k-1] + Δẍ T_s; (3) Δx[k] = Δx[k-1] + Δẋ[k] T_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tugas pengajaran manual ringan (K_a = 0), bila M_a = 10 kg dan D_a = 50 N·s/m, dorongan 10 N menghasilkan kecepatan tunak 0,2 m/s yang halus. Latihan: hitung konstanta waktu respons kecepatan τ = M_a / D_a.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan sensor gaya eksternal nyata karena robot berasio gigi tinggi menutupi gaya kontak pada arus motor.</p>
  <h4>Keterkaitan</h4><p>Komplemen langsung bagi impedance control (Bab 12) untuk platform industri ber-mode CSP (Bab 2). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memilih massa virtual M_a terlalu kecil (&lt; 1 kg) pada robot berat sehingga derau sensor F/T langsung memicu getaran hebat pada posisi perintah.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Impedance Control vs Admittance Control</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan perbandingan teknis langsung untuk memutuskan skema interaksi terbaik berdasarkan jenis robot dan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara impedance dan admittance berdasarkan rasio roda gigi, ketersediaan mode CST/CSP, dan kekakuan permukaan benda kerja.</p>
  <h4>Poin bahasan</h4><p>Keunggulan admittance pada lingkungan lunak dan gerak bebas (presisi posisi sangat tinggi berkat loop posisi dalam); keunggulan impedance pada lingkungan sangat kaku; sensitivitas masing-masing terhadap gesekan dan derau.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator keputusan utama: rasio roda gigi N_g, mode drive tersedia (CST vs CSP), kekakuan lingkungan k_e, serta keberadaan sensor F/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: (1) robot industri N_g besar dengan CSP → pilih Admittance; (2) robot direct-drive/cobot dengan CST/sensor torsi sendi → pilih Impedance; (3) hindari M_a kecil saat kontak ke baja kaku tanpa redaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengampelasan bodi plastik otomotif dengan robot 6-axis FANUC/KUKA standar efektif memakai admittance, sedangkan perakitan presisi tinggi cobot bersensor torsi sendi cocok memakai impedance. Latihan: isi tabel keputusan untuk tiga jenis manipulator berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan hibrid impedance-admittance kompleks hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman Bab 12 dan Bab 13 sebelum masuk ke kontrol gaya langsung Bab 14. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Mengira admittance control selalu stabil pada lingkungan sangat kaku (k_e tinggi) sama seperti impedance control berbandwidth tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas Admittance pada Lingkungan Kaku dan Pengaturan M_a, D_a</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa admittance control rentan berosilasi ketika ujung alat menabrak dinding baja kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas bawah massa virtual M_a dan redaman D_a berdasarkan waktu tunda loop posisi dalam serta kekakuan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Interaksi antara k_e lingkungan, tunda loop posisi dalam τ_d, dan inersia virtual M_a; aturan praktis batas kestabilan; efek penambahan compliance mekanis seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan batas frekuensi alami kontak: ω_c = √(k_e / M_a) harus tetap jauh di bawah bandwidth loop posisi dalam ω_{bw,pos} (idealnya ω_c ≤ 0,2–0,3 ω_{bw,pos}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur stabilisasi: (1) jika terjadi getaran saat menyentuh logam kaku, naikkan D_a atau M_a; (2) pasang lapisan karet/pegas tipis untuk menurunkan k_e efektif; (3) periksa tidak ada overshoot di loop posisi dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika k_e = 50.000 N/m dan ω_{bw,pos} = 20 rad/s, memilih M_a = 10 kg memberi ω_c ≈ 71 rad/s (tidak stabil). Meningkatkan M_a atau menurunkan k_e efektif (via pegas 2.000 N/m) membawa ω_c ke 14 rad/s. Latihan: hitung k_e maksimum bila M_a = 25 kg dan batas ω_c = 8 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Penurunan kriteria Nyquist penuh untuk loop tertutup berwaktu tunda diserahkan ke rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin penyaringan sinyal Bab 10C dan redaman kritis Bab 11E. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan penguatan posisi dalam terlalu agresif dengan harapan mempercepat admittance padahal justru mempersempit margin fasa kontak.</p>
  </details>
  <details>
  <summary><h3>D. Admittance Tanpa Pegas (K_a = 0) untuk Hand-Guiding dan Teleoperasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas penerapan admittance murni peredam-massa agar operator dapat menggerakkan robot industri besar dengan mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konfigurasi deadband gaya, batas kecepatan aman, dan batas ruang kerja pada mode pengajaran admittance.</p>
  <h4>Poin bahasan</h4><p>Hilangnya titik balik posisi (K_a = 0); kebutuhan deadband kecil terhadap drift sensor; saturasi kecepatan maksimum Δẋ_max; pemotongan gaya terhadap dinding virtual (virtual fixtures).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gerak: M_a Δẍ + D_a Δẋ = f_{db}(f_e), dengan f_{db} = 0 jika ||f_e|| &lt; f_{thresh} dan f_{db} = f_e - f_{thresh} f̂_e di luarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implementasi: (1) lakukan tare sensor F/T (Bab 10B); (2) pasang f_{thresh} = 2–3× puncak derau; (3) batasi ||Δẋ|| ≤ 0,25 m/s saat operator membimbing lengan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot pembawa blok mesin 80 kg dapat digeser operator hanya dengan dorongan 15 N memakai M_a = 20 kg dan D_a = 150 N·s/m (v_ss = 0,1 m/s). Latihan: hitung jarak berhenti bebas setelah gaya dilepas.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur teleoperasi bilateral berjarak jauh dengan tunda internet tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mode admittance ke persyaratan kecepatan kolaboratif ISO/TS 15066 pada Bab 19. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Melupakan deadband pada K_a = 0 sehingga bias sensor 0,3 N membuat robot terus melayang perlahan tanpa ada yang menyentuh.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Referensi Posisi dan Pencegahan Drift pada Admittance Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjaga keamanan ruang kerja saat pergeseran Δx mulai mendekati batas jangkauan atau singularitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan batas simpangan (soft clamp) pada keluaran admittance dan prosedur reset halus saat kembali ke mode posisi normal.</p>
  <h4>Poin bahasan</h4><p>Pembatasan Δx_min ≤ Δx ≤ Δx_max; pemantauan bilangan kondisi Jacobian sebelum mengirim ke CLIK; bumpless transfer saat mematikan admittance.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pergeseran aman: Δx_{sat} = clip(Δx, -Δx_{max}, Δx_{max}). Saat kembali ke mode posisi, reset x_d ← x_{aktual} agar tidak ada lompatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bumpless transfer: (1) bekukan referensi gaya; (2) samakan posisi target dengan posisi aktual encoder; (3) turunkan keluaran Δx secara linier ke nol dalam 0,5 s sambil memantau torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pemolesan mengikuti lekuk permukaan ±20 mm, batas Δx_{max} = ±35 mm memastikan robot tidak terjun bebas menabrak meja apabila benda kerja tiba-tiba lepas. Latihan: sebutkan dua bahaya jika tidak melakukan reset x_d saat mematikan mode admittance.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma perencanaan jalur ulang otomatis jika benda kerja hilang total.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka pembahasan kontrol gaya langsung pada Bab 14. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mematikan mode admittance di tengah simpangan 40 mm sehingga kontroler posisi langsung melesatkan robot kembali dengan kecepatan maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kontrol Gaya Langsung dan Hybrid Position-Force Control</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengendalian gaya tertutup secara langsung (PI/PID gaya) dan pemisahan sumbu ortogonal melalui hybrid position-force control.</p>
  <details>
  <summary><h3>A. Loop Umpan Balik Gaya Langsung (PI/PID Force Control)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan struktur pengendali yang membandingkan gaya aktual f_e langsung terhadap target gaya konstan f_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang hukum kontrol gaya PI sederhana beserta batas kecepatan gerak bebas sebelum kontak tercapai.</p>
  <h4>Poin bahasan</h4><p>Perbandingan regulasi gaya terhadap kekakuan tidak langsung; fungsi aksi integral untuk menghapus galat gaya akibat ketidaktahuan posisi permukaan; batas kecepatan saat e_f besar tanpa kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum gaya kecepatan (PI luar): ẋ_f = K_{pf} (f_d - f_e) + K_{if} ∫ (f_d - f_e) dt (m/s), dengan f_d gaya tekan target (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: (1) jenuhkan perintah kecepatan |ẋ_f| ≤ v_{search} (mis. 10–30 mm/s) saat belum menyentuh permukaan; (2) gunakan anti-windup ketat agar integrator tidak meledak saat f_e = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menekan kepala poles dengan f_d = 20 N di atas permukaan bergelombang ±5 mm, suku integral PI memaksa robot selalu menjaga gaya 20 N tanpa perlu tahu tinggi pasti permukaan. Latihan: hitung kecepatan gerak bebas bila f_d = 25 N, f_e = 0, dan K_{pf} = 0,002 m/(N·s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol gaya dengan estimasi kekakuan lingkungan secara adaptif daring.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol gaya tidak langsung Bab 11–13 dengan akurasi tunak lebih tinggi. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Memasang K_{if} besar sebelum kontak terjadi sehingga begitu permukaan tersentuh, robot menghantam dengan kecepatan jenuh.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi Ruang Tugas dan Matriks Seleksi S</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan metode Raibert-Craig dalam membagi enam sumbu ruang tugas menjadi sumbu kontrol posisi dan sumbu kontrol gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks seleksi diagonal S untuk memisahkan arah gerak bebas dari arah kendala kontak pada tugas nyata.</p>
  <h4>Poin bahasan</h4><p>Prinsip ortogonalitas arah posisi dan gaya; definisi constraint frame (C-frame); pasangan matriks S dan (I - S); contoh penentuan untuk permukaan datar, alur (slot), dan engsel pintu.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks seleksi diagonal S = diag(s_1, ..., s_6) dengan s_i ∈ {0, 1}: s_i = 1 untuk kontrol posisi, dan 1 - s_i = 1 untuk kontrol gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan C-frame: (1) sejajarkan sumbu normal permukaan sebagai sumbu gaya (s_i = 0); (2) jadikan sumbu gerak tangensial sebagai sumbu posisi (s_i = 1); (3) transformasikan sinyal ke kerangka dasar lewat rotasi R_C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tugas mengampelas meja datar (normal z), gerak x, y dan orientasi diatur posisi (S = diag(1, 1, 0, 1, 1, 1)), sedangkan sumbu z diatur gaya tekan konstan (I - S = diag(0, 0, 1, 0, 0, 0)). Latihan: tentukan matriks S untuk tugas memutar gagang pintu atau memasang pasak silindris.</p>
  <h4>Batas Cakupan</h4><p>Formalisme geometris penuh proyeksi kinostatik dua arah pada kendala non-holonomik berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Inti dari arsitektur hybrid position-force control pada subbab 14C. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengatur posisi dan gaya secara bersamaan pada sumbu yang sama (keduanya bernilai 1) sehingga dua pengendali saling berebut kendali.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Hybrid Position-Force Control</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua cabang pengendali posisi dan pengendali gaya menjadi satu perintah torsi atau posisi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan mengimplementasikan diagram blok hybrid control berbasis torsi maupun berbasis kecepatan/posisi.</p>
  <h4>Poin bahasan</h4><p>Cabang posisi: τ_p = J^T R_C S R_C^T F_{pos}; cabang gaya: τ_f = J^T R_C (I - S) R_C^T F_{force}; kompensasi gravitasi dan dinamika; keuntungan menggunakan C-frame yang ikut bergerak pada kontur lengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi gabungan: τ = τ_p + τ_f + g(q) (atau versi dengan kompensasi dinamika M, C). Pada versi industri CSP, kedua cabang dijumlahkan sebagai koreksi posisi x_cmd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kerja: (1) ukur pose dan wrench dalam C-frame; (2) jalankan pengendali posisi pada elemen S; (3) jalankan pengendali gaya pada elemen (I-S); (4) kembalikan hasil ke kerangka dasar lalu kirim ke robot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: robot melakukan pengelasan gesek aduk (friction stir welding) di mana laju gerak sepanjang lintasan diatur presisi (posisi), sementara gaya tekan aksial dijaga 8 kN (gaya). Latihan: gambarkan jalur sinyal untuk kasus permukaan melengkung ketika arah normal z selalu berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilitas peralihan kontinu antar-jenis kontak (hybrid automaton switching).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan transformasi wrench Bab 10A dan representasi orientasi Bab 9B. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengurangan dan seleksi S dalam kerangka dasar (base frame) saat permukaan kerja miring 45 derajat.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Gesekan Permukaan dan Efek Orientasi Alat pada Gaya</h3></summary>
  <p><strong>Catatan:</strong> Membahas gangguan gaya gesek tangensial μ F_n saat robot menggeser alat di atas permukaan dengan gaya tekan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi gaya gesek terhadap pembacaan sensor F/T dan mencegah salah tafsir arah normal.</p>
  <h4>Poin bahasan</h4><p>Koefisien gesek dinamis μ antara alat dan benda kerja; kemiringan vektor gaya total sebesar sudut gesek atan(μ); pengaruhnya terhadap estimasi normal permukaan secara waktu nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gerak tangensial dengan kecepatan v_t, gaya reaksi total adalah f_e = f_n n̂ - μ |f_n| (v_t / ||v_t||) (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi mitigasi: gunakan arah normal yang diketahui dari CAD atau filter komponen gaya tangensial ketika menghitung orientasi kepatuhan permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat memoles baja dengan gaya tekan 40 N dan μ = 0,25, muncul gaya gesek samping 10 N. Jika sensor tidak dipisahkan menurut C-frame, gaya gesek itu dapat membengkokkan lintasan posisi. Latihan: hitung besar sudut kemiringan resultan gaya terhadap normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan keausan abrasif mata poles atau perubahan suhu lokal.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas kerja hybrid control Bab 14C pada aplikasi pengampelasan, deburring, dan pemolesan nyata. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap vektor gaya terukur selalu tegak lurus permukaan walaupun pahat sedang bergerak kencang secara tangensial.</p>
  </details>
  <details>
  <summary><h3>E. Parallel Position-Force Control sebagai Alternatif Praktis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skema paralel tanpa matriks seleksi tegas ketika permukaan kontak memiliki ketidakpastian geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan parallel control terhadap hybrid control dalam menangani arah kontak yang tidak pasti.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan langsung keluaran posisi lunak dan keluaran gaya berprioritas tinggi; dominasi aksi integral gaya pada sumbu terkendala; penghapusan kebutuhan ganti matriks S saat bergerak di sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk umum paralel: x_cmd = x_d + x_f, dengan cabang gaya memiliki aksi integral (PI) sehingga pada sumbu kaku gaya tetap menang mencapai f_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan: (1) pastikan cabang posisi memiliki penguatan lebih kecil di dekat sumbu kontak; (2) aktifkan PI gaya dengan batas kecepatan rendah; (3) uji transisi melintasi sudut 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembersihan burr cetakan cor dengan target gaya f_d = 15 N dan variasi tepi cetakan Δx = 4 mm, cabang posisi lunak (k_p = 500 N/m) hanya menimbulkan bias 2 N yang langsung dikalahkan oleh aksi integral cabang gaya hingga f_e = 15 N tercapai stabil tanpa switching matriks S. Latihan: jelaskan mengapa cabang gaya harus memiliki aksi integral agar menang pada arah terkendala.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan multi-arah penuh dirujuk ke literatur Siciliano et al. (2009).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka analisis fase kontak mendadak pada Bab 15. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aksi integral pada kedua cabang posisi dan gaya secara paralel sehingga memicu konflik integrasi tanpa batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Transisi Kontak Bebas ke Terkendala dan Mitigasi Impak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas momen paling rawan dalam kontrol interaksi, yaitu saat manipulator yang bergerak bebas tiba-tiba menumbuk permukaan kaku dan berpindah ke mode gaya.</p>
  <details>
  <summary><h3>A. Fisika Impak Saat Kontak Awal pada Manipulator</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan gaya sesaat (impact spike) yang terjadi ketika lengan berkecepatan v_0 menumbuk benda kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi energi tumbukan serta faktor yang paling dominan menentukan besar gaya puncak impak.</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya puncak dengan kecepatan mendekat v_0, massa efektif terarah m_{eff}, dan kekakuan kontak k_e; durasi impak yang lebih singkat dari periode cuplik kontroler; peran koefisien restitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan pegas-massa tanpa redaman: F_{peak} ≈ v_0 √(m_{eff} k_e) (N). Energi kinetik tumbukan E_k = 0,5 m_{eff} v_0^2 (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi bahaya: (1) hitung F_{peak} untuk kecepatan mendekat terencana; (2) bandingkan dengan batas beban lebih sensor F/T (biasanya 3–5× rentang nominal); (3) turunkan v_0 bila melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan bermassa efektif 6 kg yang menabrak baja (k_e = 10^5 N/m) pada 0,1 m/s menghasilkan F_{peak} ≈ 77 N — cukup besar untuk membahayakan sensor F/T 50 N. Latihan: hitung ulang F_{peak} jika v_0 diturunkan ke 0,02 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan perambatan gelombang kejut elastis pada batang panjang.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep massa efektif dari Bab 9D untuk merancang protokol pendekatan aman. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Mengira kontroler gaya 100 Hz dapat menahan lonjakan impak berdurasi 5 ms padahal sinyal sensor baru terbaca setelah tumbukan selesai.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Pendekatan Aman (Guard Motion &amp; Reduced Speed)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur pencarian permukaan berbasis kecepatan rendah dan penghentian berbasis ambang gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan mesin keadaan (state machine) empat tahap untuk berpindah mulus dari ruang bebas ke kontak terkendala.</p>
  <h4>Poin bahasan</h4><p>Tahap: (1) pendekatan cepat di jarak aman; (2) pencarian lambat (guarded move) v_s ≈ 5–20 mm/s; (3) deteksi kontak melewati ambang f_{det} dalam N siklus konfirmasi; (4) transisi ke mode gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang deteksi aman: f_{det} ≥ max(3 σ_{noise}, 0,05 f_d), dengan konfirmasi 2–3 siklus berurutan untuk menapis lonjakan palsu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perancangan: pastikan jarak perlambatan d_{stop} = v_s^2 / (2 a_{max}) cukup kecil sehingga deformasi kontak saat berhenti tetap di bawah batas elastis alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika v_s = 15 mm/s dan perlambatan maksimum 0,5 m/s^2, jarak henti hanya 0,225 mm. Latihan: tuliskan syarat keluar dari tahap guarded move jika permukaan tidak ditemukan dalam jarak pencarian maksimum 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencarian permukaan berbasis kamera 3D atau sensor jarak optik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ketepatan deteksi bias sensor dari Bab 10B dan batas percepatan Bab 18. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memulai pencarian kontak langsung pada kecepatan kerja normal 250 mm/s yang selalu merusak pahat atau memicu alarm beban lebih.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Pantulan (Contact Bouncing) Saat Peralihan Pengendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab terjadinya siklus menyentuh-memantul-menyentuh berulang dan cara meredamnya secara efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang transisi bumpless serta redaman sementara saat beralih dari mode posisi ke mode kontrol gaya.</p>
  <h4>Poin bahasan</h4><p>Pengaruh overshoot gaya awal terhadap hilangnya kontak; pengosongan integrator gaya saat peralihan; penambahan suku redaman kecepatan tinggi sementara selama 100–200 ms pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi tetap kontak: f_e(t) &gt; 0 sepanjang transisi. Gaya minimum pada respons langkah teredam kritis memastikan tidak ada pelepasan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah peralihan mulus: (1) inisialisasi output posisi cabang gaya sama dengan posisi kontak aktual; (2) mulai integrator dari nol; (3) tingkatkan target gaya f_d secara ramp (mis. 0 → f_d dalam 0,3 s), bukan langkah mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menerapkan ramp gaya 0 → 25 N selama 0,25 s saat memoles kaca mencegah lonjakan pantulan yang sering meretakkan tepi kaca. Latihan: jelaskan dua alasan pantulan tetap terjadi meskipun v_s sudah rendah.</p>
  <h4>Batas Cakupan</h4><p>Analisis bifurkasi impak berulang pada sistem nonlinear berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan peredaman impedansi Bab 12D dan pembatasan akselerasi Bab 18. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengirim target gaya f_d = 30 N secara instan tepat pada siklus pertama ketika sensor membaca f_e = 1 N.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Pelepasan Kontak (Loss of Contact) yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Membahas langkah perlindungan agar robot tidak melesat cepat menembus ruang kosong ketika permukaan kerja tiba-tiba habis atau benda terjatuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan monitor batas posisi, batas kecepatan, dan batas gaya minimum untuk mendeteksi kehilangan kontak.</p>
  <h4>Poin bahasan</h4><p>Fenomena runaway akibat galat f_d - f_e terus besar ketika benda lepas; penguncian kecepatan maksimum selama mode gaya; kembali otomatis ke mode posisi siaga bila melampaui jangkauan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria loss-of-contact: f_e &lt; f_{min} dan pergeseran melewati batas bidang kerja x_n &lt; x_{limit} selama lebih dari T_{hold} (mis. 50 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) hentikan integrator gaya seketika; (2) aktifkan deselerasi lembut; (3) kembalikan sistem ke status siaga dan laporkan kode kejadian ke PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat ujung benda kerja terlepas dari ragum di tengah proses pengikisan, monitor batas z menahan lengan agar tidak turun menghantam meja mesin. Latihan: tentukan nilai T_{hold} yang tepat agar getaran sesaat tidak disalahartikan sebagai hilangnya benda.</p>
  <h4>Batas Cakupan</h4><p>Integrasi logika interlock darurat eksternal dibahas terpusat pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus penuh operasi kontak: dekati → sentuh → tekan → lepas aman. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Tidak memasang batas posisi bawah saat menjalankan kontrol gaya konstan sehingga robot melaju turun sampai menabrak fondasi sel.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Impak dengan Elemen Pegas-Redam Seri (SEA) Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep Series Elastic Actuator (SEA) sebagai alternatif perangkat keras untuk menurunkan impak secara alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan dan trade-off kekakuan mekanis rendah pada aktuator elastis seri dibanding robot industri kaku.</p>
  <h4>Poin bahasan</h4><p>Susunan motor–pegas terkalibrasi–beban; isolasi roda gigi dari guncangan impak; pembacaan torsi dari defleksi pegas τ = k_s (θ_m - q); batas bandwidth gerak cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami terkopel beban ω_s = √(k_s / J_l) membatasi bandwidth kontrol torsi dan kekakuan maksimum yang dapat disimulasikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi aplikasi: pertimbangkan SEA ketika keselamatan benturan dan penginderaan torsi murah menjadi prioritas utama (mis. robot rehabilitasi atau exoskeleton), bukan pada pemesinan CNC presisi mikron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan exoskeleton yang memakai pegas k_s = 100 N·m/rad dapat menyerap kejut mendadak dan mengukur torsi dengan akurat hanya lewat encoder ganda di kedua sisi pegas. Latihan: sebutkan satu kerugian utama SEA terhadap akurasi posisi beban.</p>
  <h4>Batas Cakupan</h4><p>Perancangan elemen pegas mekanis presisi dan kontrol actuator variable stiffness (VSA) hanya sebagai pengantar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan wawasan perangkat keras yang melengkapi strategi perangkat lunak Bab 11–14. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702).</p>
  <h4>Kesalahan umum</h4><p>Mengira kontroler perangkat lunak bisa sepenuhnya meniru kelembutan pasif pegas mekanis pada frekuensi benturan sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Coordinated Motion dan Sistem Multi-Robot Terkoordinasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyelarasan gerak antar-sumbu, robot dengan positioner eksternal, serta manipulasi objek bersama oleh dua lengan robot.</p>
  <details>
  <summary><h3>A. Konsep Dasar Coordinated Motion dan Sinkronisasi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan gerak sendi independen terhadap gerak terkoordinasi yang mempertahankan profil lintasan serta rasio kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penjadwalan waktu bersama agar seluruh sumbu memulai, melintasi titik penting, dan berhenti secara serempak.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi waktu (time scaling) s(t) ∈ [0, 1]; koordinasi linier vs kurva lingkaran; perbedaan gerak PTP tersinkronisasi terhadap lintasan CP (continuous path).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika lintasan tiap sumbu ditulis q_i(s) dengan s(t) parameter waktu bersama, maka q̇_i = (dq_i/ds) ṡ(t) sehingga rasio kecepatan selalu konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung durasi minimum tiap sumbu T_i berdasarkan v_{max,i} dan a_{max,i}; (2) pilih T_{sync} = max(T_i); (3) skalakan ulang profil kecepatan sumbu lain agar selesai tepat di T_{sync}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sendi 1 membutuhkan 1,2 s dan sendi 2 membutuhkan 0,8 s, memperlambat sendi 2 agar sama-sama selesai dalam 1,2 s mencegah gerakan menyentak di akhir jalur. Latihan: hitung faktor skala kecepatan sendi 2 dalam kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi waktu minimum lintasan spline multi-titik secara numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan profil referensi halus Bab 5E pada skala multi-sumbu dan multi-mesin. Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan setiap sumbu berjalan dengan batas kecepatan maksimumnya sendiri saat melakukan interpolasi garis lurus.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Robot dengan Sumbu Eksternal (Positioner / Linear Track)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ruang kerja dan menjaga kecepatan las atau lem konstan saat benda kerja ikut berputar di atas meja putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung transformasi kinematika relatif antara ujung efektor robot terhadap kerangka benda kerja yang bergerak.</p>
  <h4>Poin bahasan</h4><p>Hubungan master-slave antara robot dan positioner; rantai transformasi T_{base→tool} = T_{base→part}(q_p) · T_{part→tool}; pemeliharaan kecepatan relatif konstan terhadap benda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pose relatif terhadap benda kerja: p_{rel} = R_p^T(q_p) (p_{tcp} - p_p). Kecepatan relatif wajib mengikuti spesifikasi proses v_{rel,d}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah setup: (1) kalibrasi titik pusat sumbu putar positioner terhadap base robot; (2) deklarasikan kerangka benda kerja dinamis; (3) periksa batas kecepatan total gabungan robot + meja putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengelas pipa berdiameter besar di atas rotary table, meja berputar menjaga posisi las tetap di puncak pipa (flat position) sementara robot bergerak minimal. Latihan: identifikasi akibat pada lebar jalur las bila kalibrasi pusat meja meleset 3 mm.</p>
  <h4>Batas Cakupan</h4><p>Integrasi PLC penggerak eksternal dibahas pada Buku 19–21; di sini fokus pada kinematika kendali koordinasinya.</p>
  <h4>Keterkaitan</h4><p>Menjadi praktik umum industri sebelum koordinasi penuh dua manipulator pada subbab 16C–16D. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memprogram titik robot secara independen dari sudut meja putar sehingga kecepatan relatif alat terhadap benda berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>C. Manipulasi Bimanual (Dual-Arm): Master-Slave vs Simetris</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua strategi utama ketika dua lengan robot memegang dan memindahkan satu objek kaku secara bersama-sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur koordinasi master-slave atau kontrol simetris berdasarkan kekakuan objek dan akurasi sinkronisasi.</p>
  <h4>Poin bahasan</h4><p>Kendala rantai kinematik tertutup; timbulnya gaya internal destruktif bila terdapat selisih posisi sub-milimeter antar-lengan; arsitektur master-slave (satu posisi, satu impedansi/gaya) versus koordinasi objek.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala jarak kaku: ||p_1(t) - p_2(t)|| = L_{objek}. Gaya internal f_{int} = 0,5 (f_1 - f_2) meremas atau menarik benda tanpa menggerakkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) gunakan master-slave dengan lengan kedua bermode impedance lembut jika kontroler keduanya berbeda merek; (2) gunakan koordinasi objek simetris jika kedua lengan berbagi jam deterministik yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua robot mengangkat balok kayu panjang 2 m; memberi kepatuhan aksial lembut pada lengan slave mencegah balok tertekuk atau memicu alarm torsi bila lantai tidak rata. Latihan: hitung gaya internal yang timbul bila k_d = 3.000 N/m dan galat posisi antar-lengan 2 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika rantai tertutup penuh (closed-chain constraints) dirujuk ke buku teks robotika lanjut.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kontrol impedansi (Bab 12) untuk melindungi objek dan mekanisme saat kerja sama dua lengan. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kedua lengan sama-sama pada mode posisi kaku penuh (CSP) saat mencengkeram satu balok baja kaku.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Objek Terdistribusi dan Kontrol Gaya Internal</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan pemisahan antara gaya penggerak objek (resultan eksternal) dan gaya genggam internal (squeeze force).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks genggaman (grasp matrix) sederhana untuk mendistribusikan beban objek ke kedua manipulator.</p>
  <h4>Poin bahasan</h4><p>Definisi matriks genggaman G; dekomposisi gaya luar w_obj = G w_12 dan komponen ruang nol w_int; penyeimbangan beban tak simetris berdasarkan kapasitas masing-masing lengan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya resultan objek: w_o = w_1 + w_2 (pada titik pusat massa objek). Distribusi proporsional: w_i = α_i w_o dengan ∑ α_i = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kendali: (1) tentukan lintasan pose objek x_o(t); (2) hitung gaya yang dibutuhkan objek w_o(t); (3) bagi ke kedua tangan sesuai faktor beban α_i dan tambahkan komponen gaya jepit f_{int,d} di ruang nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lengan A berkapasitas 20 kg dan lengan B 10 kg mengangkat beban 15 kg bersama, pengaturan α_A = 2/3 dan α_B = 1/3 memberi pembebanan 10 kg pada A dan 5 kg pada B. Latihan: buktikan bahwa f_{int} = [+F; -F] tidak mengubah gaya total pada objek.</p>
  <h4>Batas Cakupan</h4><p>Kontrol genggaman jari multi-phalanx terperinci berada pada cakupan Buku 36.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep pemetaan gaya statis (Bab 3B) ke ruang multi-manipulator. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Membagi beban 50-50 secara kaku tanpa memperhatikan perbedaan kapasitas torsi atau orientasi pusat massa benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Komunikasi dan Pencegahan Tabrakan Antar-Robot</h3></summary>
  <p><strong>Catatan:</strong> Menangani isu latensi jaringan, jitter, dan zona interferensi bersama pada sel kerja multi-robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol penguncian zona aman dan pemantauan detak waktu antar-kontroler koordinasi.</p>
  <h4>Poin bahasan</h4><p>Efek jitter jaringan terhadap gaya internal; pemisahan komunikasi koordinasi real-time vs supervisi PLC; mekanisme handshaking zona interferensi; reaksi darurat berpasangan (coupled E-stop).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas jitter sinkronisasi Δt_{jit} pada kecepatan bersama v menghasilkan selisih posisi Δx_{err} ≈ v · Δt_{jit} (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist koordinasi aman: (1) gunakan clock terdistribusi untuk sinkronisasi &lt; 100 μs pada gerak terkopel kaku; (2) definisikan zona eksklusi saling mengunci; (3) hubungkan sinyal fault agar kedua robot melakukan berhenti terkoordinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan 0,5 m/s, latensi tak terkompensasi sebesar 4 ms menghasilkan pergeseran relatif 2 mm antar-ujung lengan. Latihan: jelaskan mengapa E-stop harus memicu berhenti terkoordinasi pada dua lengan yang sedang memikul beban bersama.</p>
  <h4>Batas Cakupan</h4><p>Detail keamanan siber jaringan industri dirujuk ke rumpun otomasi pabrik (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi masukan persyaratan keselamatan terintegrasi di Bab 19. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan satu robot secara mendadak ketika robot lainnya masih terus mendorong objek bersama yang sedang dipegang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penalaan (Tuning) Motion Controller dan Validasi Performa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis penalaan pengendali gerak dan gaya di lantai produksi maupun laboratorium, lengkap dengan indikator diagnostik.</p>
  <details>
  <summary><h3>A. Urutan Penalaan Loop Kaskade dari Dalam ke Luar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin penalaan berurutan mulai dari loop arus, kecepatan, posisi, hingga feedforward dan loop gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi urutan penalaan baku agar setiap lapisan memberikan fondasi stabil bagi lapisan di atasnya.</p>
  <h4>Poin bahasan</h4><p>Alasan tidak boleh menyetel K_p posisi sebelum loop kecepatan stabil; verifikasi polaritas encoder dan motor di awal; pencatatan baseline parameter sebelum perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan wajib: (1) Loop arus/torsi → (2) Loop kecepatan → (3) Loop posisi (PD/PID) → (4) Feedforward &amp; kompensasi → (5) Loop gaya/impedansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist awal sebelum mengaktifkan torsi: (1) uji putar manual arah positif encoder; (2) batasi τ_max ke 20–30% selama uji pertama; (3) pastikan tombol E-stop dalam jangkauan tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menala K_{p,pos} terlebih dahulu pada motor baru sering menyebabkan getaran tajam yang sebenarnya berasal dari resonansi loop kecepatan belum ditala. Latihan: urutkan lima tahap penalaan beserta sinyal yang diamati pada tiap tahap.</p>
  <h4>Batas Cakupan</h4><p>Penalaan otomatis pabrik berbasis identifikasi frekuensi khusus vendor diperlakukan sebagai pelengkap.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh struktur loop dari Bab 2 dan Bab 5–8 ke dalam praktik lapangan. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Mengubah empat atau lima parameter gain sekaligus sehingga mustahil mengetahui perubahan mana yang memperbaiki atau merusak respons.</p>
  </details>
  <details>
  <summary><h3>B. Penalaan Bandwidth, Margin Fasa, dan Margin Penguatan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan parameter gain di domain waktu dengan ukuran stabilitas klasik di domain frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan respons frekuensi loop terbuka (Bode) untuk menentukan batas aman bandwidth pengendali.</p>
  <h4>Poin bahasan</h4><p>Definisi frekuensi potong ω_c, margin fasa (target tipikal 45°–60°), dan margin penguatan (≥ 6 dB); hubungan antara tunda transport dan penurunan margin fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin fasa PM = 180° + ∠L(jω_c). Penurunan fasa akibat tunda waktu murni T_d pada ω_c adalah Δφ = ω_c T_d · (180°/π) (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) lakukan sapuan sinus (chirp) amplitudo kecil untuk memetakan respons frekuensi; (2) identifikasi frekuensi resonansi mekanis pertama f_r; (3) batasi bandwidth kerja ≤ 0,2–0,3 f_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila frekuensi resonansi mekanis struktur lengan berada di 40 Hz, membatasi bandwidth loop posisi di sekitar 8–12 Hz menjaga agar resonansi tidak terpicu. Latihan: hitung pengurangan margin fasa pada ω_c = 62,8 rad/s (10 Hz) akibat tunda total 3 ms.</p>
  <h4>Batas Cakupan</h4><p>Sintesis loop-shaping kompleks berbasis H-infinity berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan stabilitas ilmiah bagi penalaan PID Bab 5 dan filter derau Bab 10. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap respons langkah tampak cepat sudah menjamin stabilitas tanpa memeriksa margin fasa saat beban bertambah.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi dan Penekanan Resonansi Mekanis (Notch Filter)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali getaran frekuensi tinggi akibat elastisitas kopling atau lengan panjang dan meredamnya dengan filter takik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang parameter frekuensi pusat dan lebar pita notch filter untuk meredam puncak resonansi mekanis.</p>
  <h4>Poin bahasan</h4><p>Pola derau resonansi pada spektrum arus/kecepatan (FFT); perbedaan anti-resonansi dan resonansi; penempatan notch filter di jalur perintah torsi; batas jumlah filter agar margin fasa tidak terkikis.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih notch filter orde dua: H(s) = (s^2 + 2ζ_z ω_0 s + ω_0^2) / (s^2 + 2ζ_p ω_0 s + ω_0^2), dengan ζ_z &lt; ζ_p menentukan kedalaman redaman di ω_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rekam sinyal kecepatan/arus saat osilasi ringan; (2) jalankan FFT untuk membaca puncak resonansi f_0; (3) pasang notch filter tepat di f_0 dengan faktor kualitas moderat dan uji ulang margin fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan panjang menunjukkan puncak getaran di 58 Hz yang membatasi kenaikan gain kecepatan. Memasang notch filter pada 58 Hz dengan kedalaman -15 dB memungkinkan gain naik 30% tanpa dengung. Latihan: jelaskan risiko memasang notch filter terlalu dekat dengan bandwidth loop kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ulang kekakuan struktur rangka robot.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyaringan derau sinyal Bab 2D dan Bab 10C. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memasang notch filter untuk menutupi kelonggaran baut mekanis atau kopling retak yang seharusnya diperbaiki secara fisik.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Galat Pelacakan Melalui Peta Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Membaca bentuk kurva galat e_q(t) untuk mengidentifikasi akar masalah mekanis maupun penyetelan gain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan gejala spesifik pada grafik e_q(t) dan arus motor menuju tindakan perbaikan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pola lag konstan saat kecepatan datar (kurang VFF/gesekan); lonjakan di sudut percepatan (kurang AFF); lonjakan pembalikan arah (backlash/Coulomb); osilasi pelan 1–3 Hz (K_i besar/K_d kecil); dengung &gt; 50 Hz (derau/resonansi).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kuadratik lingkaran (circularity test): membandingkan jari-jari lintasan aktual terhadap lingkaran ideal untuk memvisualkan lonjakan kuadran (quadrant glitch).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel diagnosis cepat: jalankan profil maju-mundur trapesium dan lintasan melingkar, lalu pisahkan gejala per fase (akselerasi, konstan, pembalikan, diam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tonjolan simetris tepat saat melewati sumbu 0°, 90°, 180°, dan 270° pada uji lingkaran menandakan dominasi gesekan Coulomb atau backlash pada saat salah satu sumbu berhenti berbalik arah. Latihan: identifikasi kemungkinan penyebab jika e_q hanya besar saat fase akselerasi namun nol saat kecepatan konstan.</p>
  <h4>Batas Cakupan</h4><p>Analisis vibrasi bearing detail berbasis envelope spectrum berada pada rumpun pemeliharaan prediktif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh gejala dari Bab 4–7 ke keputusan perbaikan parameter yang terukur. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan semua gain ketika melihat lonjakan kecil tanpa memeriksa terlebih dahulu apakah lonjakan terjadi akibat gesekan atau saturasi torsi.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Parameter Loop Gaya dan Uji Kontak Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur pengujian bertahap untuk menala K_{pf}, K_{if}, M_a, D_a, atau K_d pada benda uji aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kestabilan dan pengulangan kontrol interaksi melalui uji kontak lunak ke kaku secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan blok busa atau pegas lunak saat uji awal sebelum menyentuh aluminium/baja; pengukuran waktu penetapan kontak, overshoot gaya puncak, dan riak gaya tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator lulus tipikal: overshoot gaya ≤ 20% dari f_d, riak gaya tunak ≤ ±10% atau sesuai toleransi proses, serta zero bouncing setelah 0,2 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji: (1) uji pada busa padat (k_e rendah); (2) uji pada karet tebal (k_e sedang); (3) baru uji pada pelat logam (k_e tinggi) sambil mencatat suhu motor dan arus puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyetel impedance control langsung di atas meja baja saat gain belum terbukti sering mengakibatkan getaran berisik yang merusak sensor F/T. Latihan: susun metrik pengujian 5 siklus berturut-turut untuk validasi f_d = 15 N.</p>
  <h4>Batas Cakupan</h4><p>Uji ketahanan keausan ribuan jam tidak dibahas dalam bab validasi parameter ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan validasi untuk Bab 11–15 sebelum rilis ke lingkungan produksi. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menilai tuning gaya berhasil hanya pada satu titik kerja datar tanpa mengujinya pada orientasi dan kekakuan permukaan berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi Baseline Parameter dan Uji Regresi Beban</h3></summary>
  <p><strong>Catatan:</strong> Mencatat seluruh parameter akhir serta melakukan uji ketahanan terhadap variasi beban kerja (+10–20% massa) dan variasi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar dokumentasi parameter kontroler yang dapat diaudit dan diulang saat pemeliharaan atau penggantian unit.</p>
  <h4>Poin bahasan</h4><p>Pencatatan versi firmware, gain K_p/K_i/K_d, VFF/AFF, parameter payload, frekuensi filter, dan batas saturasi; uji regresi setelah pembaruan perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji amplop beban: verifikasi e_RMS dan overshoot tetap memenuhi spesifikasi pada beban kosong (0%), nominal (100%), dan batas atas (+10% hingga toleransi pabrikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format catatan rilis parameter: tanggal uji, nomor seri robot, massa alat, hasil e_RMS, hasil F_{peak}, tangkapan grafik respons, serta tanda tangan penguji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan berkas parameter baseline memungkinkan penggantian servo drive yang rusak di pabrik diselesaikan dalam 20 menit dengan kinerja identik. Latihan: sebutkan empat parameter paling kritis yang wajib dicatat ulang setelah mengganti gearbox sendi.</p>
  <h4>Batas Cakupan</h4><p>Sistem manajemen konfigurasi perangkat lunak pabrik (Git/PLM) dibahas di rumpun rekayasa perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan ketertelusuran mutu menuju pembatasan gerak (Bab 18) dan keselamatan (Bab 19). Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Mengubah gain langsung di lapangan tanpa menyimpan cadangan parameter lama sehingga kehilangan titik acuan stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pembatasan Kecepatan, Akselerasi, dan Jerk pada Pengendali Gerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pembatasan kinematik (kecepatan, akselerasi, dan jerk) untuk melindungi struktur mekanis, menjaga kualitas lintasan, dan memenuhi batas keselamatan.</p>
  <details>
  <summary><h3>A. Batas Kecepatan dan Akselerasi Ruang Sendi vs Ruang Tugas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penerapan batas kinematik pada masing-masing motor sendi dari batas kecepatan ujung efektor (TCP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan memvalidasi apakah lintasan ruang tugas yang direncanakan melanggar batas kecepatan atau percepatan sendi.</p>
  <h4>Poin bahasan</h4><p>Batas spesifikasi motor/reducer (v_{q,max}, a_{q,max}); batas proses aplikasi (v_{tcp,max}); implikasi daerah dekat singularitas di mana v_{tcp} kecil dapat memicu v_q sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan kecepatan: q̇ = J^{-1} ẋ. Syarat aman: |q̇_i| ≤ v_{q,max,i} dan |q̈_i| ≤ a_{q,max,i} untuk seluruh i = 1, ..., n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma pemangkasan proporsional: hitung r_v = max_i(|q̇_i| / v_{q,max,i}); jika r_v &gt; 1, skalakan seluruh kecepatan referensi q̇ ← q̇ / r_v agar arah lintasan TCP tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat robot melewati dekat singularitas pergelangan dengan kecepatan TCP 50 mm/s, sendi 4 bisa diminta berputar 300°/s (melebihi batas 180°/s). Faktor skala r_v = 1,67 menurunkan v_{tcp} menjadi 30 mm/s secara aman. Latihan: hitung ulang v_{tcp} aman jika r_v = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan rasio roda gigi dan ukuran motor pada fase desain mesin berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep penskalaan waktu dari Bab 16A dan menjadi prasyarat batas aman kolaboratif Bab 19. Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Memotong q̇_i per sendi secara independen (clip individual) tanpa penskalaan proporsional sehingga lintasan TCP berbelok keluar jalur.</p>
  </details>
  <details>
  <summary><h3>B. Pembatasan Jerk dengan Profil S-Curve</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembatasan turunan ketiga posisi (jerk) memangkas getaran struktur dan memperpanjang umur transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun parameter profil gerak S-curve 7-segmen sederhana serta membandingkan eksitasi getarannya terhadap profil trapesium.</p>
  <h4>Poin bahasan</h4><p>Definisi jerk j = d^3 q / dt^3 (rad/s^3 atau m/s^3); hubungan lonjakan torsi dengan perubahan percepatan mendadak; pengurangan overshoot akibat berkurangnya energi pada frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh segmen S-curve: (1) jerk +, (2) a konstan +, (3) jerk -, (4) v konstan, (5) jerk -, (6) a konstan -, (7) jerk +. Waktu naik percepatan t_j = a_{max} / j_{max}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan: atur t_j minimal 1–2× periode resonansi struktur pertama (T_r = 1/f_r) agar eksitasi getaran berkurang drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lengan memiliki resonansi 10 Hz (T_r = 0,1 s) dan a_{max} = 5 rad/s^2, memilih j_{max} = 50 rad/s^3 (t_j = 0,1 s) membuat gerak berhenti jauh lebih tenang dibanding trapesium. Latihan: hitung tambahan waktu tempuh akibat mengganti trapesium ke S-curve dengan t_j = 0,1 s.</p>
  <h4>Batas Cakupan</h4><p>Penurunan analitik lengkap solusi kuartik S-curve untuk jarak super pendek dirujuk ke pustaka perencanaan lintasan.</p>
  <h4>Keterkaitan</h4><p>Memperhalus masukan bagi feedforward Bab 7 dan meningkatkan umur gearbox di lapangan. Sumber: Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas jerk tanpa mempedulikan kemampuan dτ/dt loop arus sehingga motor tetap gagal mengikuti kurva percepatan.</p>
  </details>
  <details>
  <summary><h3>C. Penskalaan Kecepatan Berbasis Batas Torsi Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan batas kecepatan dan percepatan tidak hanya pada spesifikasi katalog kinematik, tetapi juga pada sisa kapasitas torsi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kelayakan dinamika suatu profil percepatan terhadap kurva torsi-kecepatan motor (torque-speed curve).</p>
  <h4>Poin bahasan</h4><p>Kurva torsi kontinu vs puncak terhadap kecepatan; kontribusi torsi gravitasi dan Coriolis yang memakan headroom akselerasi; penskalaan dinamis a_{max} pada postur lengan terentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi tersisa untuk akselerasi: τ_{avail} = τ_{max}(q̇) - |g(q) + C q̇ + τ_f|. Percepatan aman terpenuhi bila ||M(q) q̈|| ≤ τ_{avail}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) identifikasi titik beban terberat (mis. lengan horizontal penuh); (2) hitung torsi gravitasi; (3) pastikan sisa torsi masih mencukupi percepatan maksimum tanpa menyentuh batas jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila motor memberi torsi puncak 50 N·m dan gravitasi lengan saat terentang memakan 35 N·m, hanya tersisa 15 N·m untuk akselerasi. Jika inersia efektif 3 kg·m^2, percepatan aman maksimum adalah 5 rad/s^2. Latihan: hitung ulang bila beban dilepas sehingga gravitasi turun ke 20 N·m.</p>
  <h4>Batas Cakupan</h4><p>Analisis kehilangan tegangan bus DC akibat regenerative braking saat deselerasi ekstrem hanya disebut singkat.</p>
  <h4>Keterkaitan</h4><p>Menghindari saturasi aktuator dan integrator windup yang dibahas pada Bab 2E. Sumber: Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan percepatan maksimum konstan di seluruh ruang kerja berdasarkan nilai yang hanya layak saat lengan terlipat dekat pangkal.</p>
  </details>
  <details>
  <summary><h3>D. Filter Shaper Input untuk Mengurangi Getaran Residu</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik input shaping (seperti ZV shaper) sebagai cara membentuk referensi agar getaran fleksibel langsung padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo dan waktu tunda pulsa dasar Zero-Vibration (ZV) shaper dari frekuensi alami serta redaman terukur.</p>
  <h4>Poin bahasan</h4><p>Konvolusi sinyal referensi dengan deretan impuls terkalibrasi; perbedaan input shaping terhadap LPF (input shaping tidak menambah tunda sebesar LPF untuk peredaman yang sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mode berfrekuensi ω_d = ω_n √(1 - ζ^2) dan faktor K = exp(-ζπ / √(1 - ζ^2)), pulsa ZV terdiri dari A_1 = 1/(1+K) pada t=0 dan A_2 = K/(1+K) pada t_2 = π/ω_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) ukur periode getaran sisa T_d dan peluruhan logaritmik ζ; (2) hitung A_1, A_2, dan t_2; (3) konvolusikan perintah posisi atau kecepatan dengan kedua impuls tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot ringan bergetar di 5 Hz (T_d = 0,2 s) dengan redaman sangat kecil (ζ ≈ 0,05, K ≈ 0,85), pulsa A_1 = 0,54 dan A_2 = 0,46 yang berjarak 0,1 s mampu menghapus sebagian besar getaran sisa. Latihan: cek bahwa jumlah A_1 + A_2 selalu sama dengan 1.</p>
  <h4>Batas Cakupan</h4><p>Shaper multimode tahan ketidakpastian tinggi (ZVD/EI) cukup dirujuk ke literatur khusus kendali getaran.</p>
  <h4>Keterkaitan</h4><p>Alternatif pelengkap S-curve (18B) dan notch filter (17C) pada struktur lengan sangat fleksibel. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter frekuensi ω_d yang salah jauh (&gt; 20%) sehingga input shaper justru tidak meredam atau bahkan menambah waktu tunda.</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan Kecepatan Berbasis Jarak (Speed and Separation Monitoring)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mekanisme penyesuaian batas kecepatan secara dinamis berdasarkan jarak aman manusia-robot sesuai ISO/TS 15066.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan gerak maksimum robot yang diizinkan agar robot selalu sempat berhenti sebelum terjadi kontak dengan operator.</p>
  <h4>Poin bahasan</h4><p>Komponen jarak pemisahan pelindung (S_p): jarak gerak operator, jarak reaksi robot, jarak henti robot, dan margin ketidakpastian sensor; peralihan mulus dari 100% kecepatan ke reduksi lalu berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus jarak aman dasar (ISO/TS 15066): S_p(t_0) ≥ S_h + S_r + S_s + C + Z_d + Z_r, dengan S_r jarak reaksi dan S_s jarak henti robot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan implementasi: jika jarak terukur mendekati S_p, turunkan faktor skala kecepatan α_{ssm} ∈ [0, 1] secara proporsional hingga mencapai berhenti terkendali saat menyentuh ambang minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila operator berjalan 1,6 m/s mendekati zona kerja sementara total waktu reaksi dan berhenti robot 0,35 s, sistem harus menjaga jarak pemisahan jauh di atas 0,56 m ditambah jarak henti robot dan margin sensor. Latihan: sebutkan dampak keterlambatan pemindai laser 50 ms terhadap jarak S_r.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain sensor area laser/LiDAR dan penempatan tirai cahaya dibahas di standar keselamatan mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar operasional langsung menuju keselamatan terintegrasi pada Bab 19. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan hanya ketika sensor sudah tepat di batas minimum sehingga jarak deselerasi fisik tidak mencukupi.</p>
  </details>
  <details>
  <summary><h3>F. Pembatasan Daya dan Gaya Tumbukan (Power and Force Limiting)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan batas kecepatan aman berbasis massa efektif dan batas biomekanis tubuh manusia untuk kontak yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi kecepatan maksimum yang tidak melampaui ambang gaya kontak transien maupun kuasi-statis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kontak transien (dapat memantul bebas) terhadap kontak kuasi-statis (terjepit); parameter massa efektif gabungan m_R dan m_H; hubungan kecepatan relatif v_{rel} dengan kekakuan area tubuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan energi batas ISO/TS 15066 (Lampiran A): v_{rel,max} = F_{max} / √(μ_c k_H), dengan massa tereduksi μ_c = (1/m_H + 1/m_R)^{-1} (kg) dan kekakuan jaringan k_H (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi keselamatan: (1) identifikasi area tubuh yang paling berisiko kontak (mis. tangan vs dada vs kepala); (2) gunakan nilai F_{max} dan k_H acuan Lampiran A ISO/TS 15066; (3) uji langsung dengan alat ukur gaya biofidelik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk skenario kontak dengan m_R = 4 kg, m_H = 2 kg (massa tereduksi μ_c = 1,33 kg), kekakuan jaringan k_H = 50.000 N/m, dan batas gaya F_{max} = 160 N, rumus memberi batas kecepatan relatif aman v_{rel,max} = 160 / √(1,33 × 50.000) ≈ 0,62 m/s (lebih ketat bila k_H meningkat seperti pada area kepala). Latihan: jelaskan mengapa massa robot tereduksi m_R pada rumus selalu lebih kecil daripada massa total fisik lengan.</p>
  <h4>Batas Cakupan</h4><p>Penilaian risiko penuh (risk assessment) sel kolaboratif wajib dilakukan oleh personel keselamatan tersertifikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik massa efektif Bab 9D dan impak Bab 15A ke regulasi kolaboratif Bab 19. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu angka kecepatan seragam (mis. 250 mm/s) di semua lintasan tanpa mempertimbangkan risiko penjepitan (clamping) benda tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Antarmuka ke Sistem Keselamatan, Stop Rate-Limited, dan Sintesis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguraikan antarmuka antara pengendali gerak/gaya dengan subsistem keselamatan fungsional, kategori penghentian rate-limited, serta sintesis desain Buku 33.</p>
  <details>
  <summary><h3>A. Kategori Penghentian Keselamatan (Stop Category 0, 1, dan 2)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga kategori penghentian standar keselamatan mesin dan dampaknya terhadap mekanisme serta beban robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kategori stop yang paling sesuai untuk situasi darurat, gangguan perangkat lunak, maupun jeda operasional.</p>
  <h4>Poin bahasan</h4><p>Stop Kategori 0 (pemutusan daya instan + rem mekanis); Stop Kategori 1 (deselerasi terkendali lalu daya diputus); Stop Kategori 2 (deselerasi terkendali sementara daya servo tetap dipertahankan/monitored stop).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu penghentian t_{stop,1} ≤ t_{stop,0} umumnya tercapai tanpa hentakan rem mendadak bila pengendali tetap hidup dan bus DC menyerap energi regenerasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) gunakan Kat. 2 untuk akses operator singkat tanpa risiko kegagalan drive; (2) gunakan Kat. 1 untuk E-stop normal agar lintasan tidak melenceng; (3) cadangkan Kat. 0 untuk kegagalan kritis hardware/daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot pengangkat berat 100 kg, Kat. 1 menghentikan motor secara halus dalam 0,3 s sebelum rem mekanis mengunci, menghindari beban kejut pada gearbox. Latihan: jelaskan alasan Kat. 2 tidak boleh digunakan bila terjadi fault sensor posisi.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain rangkaian relay keselamatan dual-channel berada di ranah rekayasa keselamatan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Mendasari perancangan stop rate-limited pada subbab 19B dan keselamatan sel kolaboratif. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Kat. 0 pada semua kondisi berhenti ringan sehingga rem mekanis cepat aus dan lengan terayun di luar jalur.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Antarmuka Stop Rate-Limited</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjamin perintah penghentian selalu mematuhi batas perlambatan serta jerk maksimum selama kondisi fault ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang generator lintasan penghentian yang mengambil alih referensi dari pengendali gerak/gaya tanpa menimbulkan lonjakan torsi.</p>
  <h4>Poin bahasan</h4><p>Batas perlambatan aman a_{stop} dan jerk j_{stop}; pembedaan antara berhenti di tempat (stop on path) terhadap berhenti cepat per sendi; mekanisme pengambilalihan prioritas (override) terhadap output mode posisi/gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil perlambatan rate-limited: q̇_{cmd}(t) = max(0, q̇_0 - a_{stop} t) (atau versi S-curve terbatas jerk). Jarak henti d_{stop} = q̇_0^2 / (2 a_{stop}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur peralihan aman: (1) segera nonaktifkan integrator posisi/gaya; (2) bekukan target terakhir; (3) jalankan ramp kecepatan menuju nol di jalur prioritas tinggi; (4) verifikasi kecepatan aktual &lt; ambang berhenti nol sebelum melepas pengawasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lengan melaju 2 rad/s dan batas a_{stop} = 4 rad/s^2, stop rate-limited membawa lengan berhenti halus dalam 0,5 s dengan sudut henti 0,5 rad tanpa menabrak pagar pengaman. Latihan: hitung ulang waktu dan jarak henti bila perlambatan dipacu ke 8 rad/s^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi safety PLC bersertifikat SIL3/PLe secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penutup antarmuka kontrol gerak dan gaya dengan subsistem safety. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengirim perintah q̇_cmd = 0 secara instan ketika mendeteksi peringatan keselamatan sehingga memicu pengereman kejut berbahaya.</p>
  </details>
  <details>
  <summary><h3>C. Safe Torque Off (STO), Safe Operating Stop (SOS), dan Safe Limited Speed (SLS)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi keselamatan terintegrasi pada servo drive modern yang berinteraksi langsung dengan kontroler robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan skenario operasional ke fungsi STO, SOS, dan SLS tanpa memutus komunikasi atau mereset posisi kalibrasi.</p>
  <h4>Poin bahasan</h4><p>STO (mencegah motor menghasilkan torsi baru namun tanpa memotong catu daya logika); SOS (memantau motor tetap diam di jendela posisi sempit); SLS (memantau kecepatan tidak melampaui ambang aman).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika fungsi SLS aktif dengan batas v_{sls} dan kecepatan aktual melewati v_{sls} + margin selama t_{flt}, drive segera menaikkan eskalasi ke SS1/STO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur integrasi: kontroler robot mengeksekusi pembatasan kecepatan perangkat lunak terlebih dahulu (mis. 90% v_{sls}); fungsi keselamatan drive berperan sebagai pengawas independen berlapis kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat teknisi membuka pintu pengaman untuk inspeksi visual, SLS membatasi kecepatan ke 250 mm/s sehingga lengan tetap bisa bergerak lambat tanpa risiko fatal. Latihan: sebutkan perbedaan fungsional utama antara STO dan penghentian rem mekanis darurat.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi resmi fungsi keselamatan mengikuti dokumen IEC 61800-5-2 dan manual produsen drive.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur drive Bab 2 dengan mekanisme batas kecepatan Bab 18. Sumber: ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots; Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pembatasan kecepatan pada kode aplikasi non-safety semata sebagai pengganti fungsi SLS bersertifikat.</p>
  </details>
  <details>
  <summary><h3>D. Watchdog, Deteksi Anomali Torsi, dan Degradasi Halus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlindungan waktu nyata terhadap macetnya CPU kontroler, kabel sensor putus, atau nilai NaN dalam perhitungan dinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun mekanisme watchdog dan pemeriksaan validitas numerik (sanity check) sebelum setiap perintah torsi dikirim ke aktuator.</p>
  <h4>Poin bahasan</h4><p>Heartbeat/watchdog antarkontroler dan drive; deteksi angka NaN/Inf pada keluaran komputasi invers Jacobian/dinamika; batas lonjakan dτ/dt; prosedur fallback ke mode aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan wajib setiap siklus T_s: isfinite(τ_i) ∧ (|τ_i| ≤ τ_{max,i}) ∧ (|τ_i - τ_{prev,i}| ≤ Δτ_{max}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons gagal-aman: bila satu kali saja perhitungan menghasilkan NaN atau detak komunikasi putus melampaui T_{wd} (mis. 3–5 siklus), segera alihkan ke stop rate-limited atau STO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembagian dengan nol di dekat singularitas dapat menyuntikkan nilai NaN ke perintah torsi. Lapis sanitasi menangkap nilai tersebut dan menggantinya dengan penghentian halus sebelum drive merusak motor. Latihan: tentukan batas Δτ_{max} per siklus 1 ms bila motor maksimum 40 N·m dan waktu naik 20 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengujian penetrasi keamanan siber atau redundansi komputasi pesawat.</p>
  <h4>Keterkaitan</h4><p>Melindungi seluruh algoritma berbasis invers (Bab 8, 9, 12) dari kegagalan perangkat lunak lapangan. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pengecualian floating-point tidak tertangkap pada loop real-time yang langsung mengirim sinyal sampah ke motor.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terpadu: Alur Desain Sel Perakitan Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh materi Buku 33 dalam satu alur perancangan sistematis mulai dari pemilihan ruang kontrol hingga uji keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun arsitektur kontrol lengkap untuk aplikasi perakitan peg-in-hole berbasis lengan robot kolaboratif atau industri.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi tugas (kecepatan, toleransi, gaya tekan target); pemilihan arsitektur (PD+g+FF vs impedance vs admittance vs hybrid); instrumentasi F/T dan tare; mesin keadaan transisi kontak; penalaan dan stop rate-limited.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter studi kasus tipikal: diameter pasak 12 mm, celas 0,03 mm, gaya tekan aksial f_d = 15 N, kecepatan pendekatan 10 mm/s, serta batas benturan sesuai ISO/TS 15066.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 6 tahap: (1) pemetaan DOF bebas &amp; terkendala; (2) pemilihan mode drive; (3) kalibrasi sensor &amp; payload; (4) desain hukum interaksi &amp; batas transisi; (5) penalaan bertahap dari busa ke logam; (6) audit safety &amp; dokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan berasio tinggi tanpa mode CST, kombinasi admittance lunak lateral (x, y) dan direct force ramping aksial (z) ditambah stop rate-limited memenuhi target siklus &lt; 4 detik. Latihan: susun ulang keputusan arsitektur apabila platform diganti cobot bersensor torsi sendi.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanisme gripper pembuka-tutup pasak dirujuk ke Buku 36; integrasi MES pabrik dirujuk ke Buku 21.</p>
  <h4>Keterkaitan</h4><p>Sintesis terapan seluruh Bab 1–18 dalam satu skenario rekayasa utuh. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke penulisan kode kontrol gaya tanpa memetakan toleransi mekanis, kapasitas beban, dan strategi keselamatan awal.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Buku 33 dan Peta Lanjutan ke Disiplin Terkait</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pencapaian konseptual Buku 33 serta mengarahkan pembaca ke buku atau bidang pendalaman berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi pengetahuan kontrol gerak sendi dan force control terhadap ekosistem robotika, kendali lanjut, dan AI.</p>
  <h4>Poin bahasan</h4><p>Peta ringkas: gerak bebas (PID, FF, Computed Torque) → interaksi (Stiffness, Impedance, Admittance, Hybrid) → implementasi (Tuning, Pembatasan, Safety); jembatan ke gripper (Buku 36), kendali lanjut, dan pembelajaran mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencapaian kompetensi inti mencakup kemampuan memilih hukum kendali, merumuskan satuan SI yang konsisten, memvalidasi keamanan kontak, dan mendiagnosis gejala tuning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan langkah lanjut: (1) perancangan mekanisme jari/gripper → Buku 36; (2) teori stabilitas nonlinear/robust/MPC → rumpun Teori Sistem Kendali; (3) kendali adaptif berbasis jaringan saraf/RL → bidang 08 Ilmu Komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sel kolaboratif terpadu, modul visi komputer memperbarui pose objek di laju 30 Hz (33,3 ms) sementara loop kontrol gerak sendi dan gaya Buku 33 berjalan di 1 kHz (1 ms), menjaga galat posisi di bawah 0,1 mm dan galat gaya di bawah 1 N. Latihan: tuliskan rencana belajar 3 bulan menuju integrasi kamera dan gripper cerdas.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas tegas agar Buku 33 tetap ringkas, fokus, dan tidak mengulang materi buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan struktur Buku 33 secara utuh dan terintegrasi. Sumber: Siciliano &amp; Khatib (2016), Springer Handbook of Robotics (2nd ed., ISBN 978-3-319-32550-7); Siciliano et al. (2009), Robotics: Modelling, Planning and Control (ISBN 978-1-84628-641-4); Lynch &amp; Park (2017), Modern Robotics: Mechanics, Planning, and Control (ISBN 978-1-107-15630-2); Hogan (1985), Impedance Control: An Approach to Manipulation Part I—Theory (DOI 10.1115/1.3140702); ISO/TS 15066:2016, Robots and robotic devices — Collaborative robots.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontrol gaya saja mampu menyelesaikan masalah perakitan yang sebenarnya berasal dari desain mekanis yang buruk atau visi yang meleset.</p>
  </details>
</details>
