<h1>Robot di Lantai Pabrik: End-Effector, Sel Robot, dan Integrasi</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> Efektor akhir (end-effector): gripper mekanik (paralel/angular), vakum, magnetik, welding torch, dispenser, spindel; quick-change; tool center point (TCP) dan kalibrasi; integrasi sel robot: layout, guarding, antarmuka ke PLC/conveyor (ranah PLC milik rumpun PLC, SCADA, dan Otomasi Pabrik); offline programming dan simulasi (RoboDK, simulator vendor); aplikasi: pick-and-place, palletizing, pengelasan (welding), pengecatan, machine tending; cycle time dan throughput. TIDAK membahas pemrograman PLC (milik rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas perancangan gripper khusus tingkat lanjut (di luar cakupan seri ini), dan tidak membahas pengelasan detail (milik rumpun Pengelasan dan Penyambungan di Teknik Produksi dan Manufaktur).</p>

<details>
<summary><h2>Bab 1: Peta Sistem Robot Industri di Lantai Pabrik</h2></summary>

<p><strong>Catatan:</strong> Memetakan posisi efektif efektor akhir, antarmuka mekanik, keselamatan sel, pemrograman luring, serta integrasi aplikasi pada lini produksi modern.</p>

  <details>
  <summary><h3>A. Anatomi sel robot industri dari manipulator hingga benda kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan enam lapisan fungsional sel robot industri beserta batas tanggung jawab mekanik, elektrik, dan sinyal kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manipulator, pengontrol, dan teach pendant</li>
    <li>Efektor akhir dan quick-change pada flensa ISO 9409-1</li>
    <li>Sistem pengaman fisik dan non-fisik</li>
    <li>Alur material pada konveyor dan jig benda kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sel robot</em> = kesatuan manipulator, kontroler, <em>end-effector</em>, jig benda kerja, dan sistem pengaman sesuai ISO 10218-2:2025; <em>TCP</em> (<em>Tool Center Point</em>) = titik acuan kerja di ujung alat [mm]; <em>DOF</em> = jumlah derajat kebebasan sendi robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi setiap subsistem dalam sel robot. 2. Kelompokkan subsistem ke lapisan mekanik, daya, sinyal keselamatan, dan sinyal proses. 3. Tandai titik serah terima antar-subsistem pada diagram blok sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sel palletizing terdiri atas robot 6-sumbu (payload 50 kg), gripper vakum 4-mangkuk, konveyor masuk/keluar, pagar pengaman setinggi 2,0 m, dan tirai cahaya pada pintu akses. Setiap elemen dipetakan ke lapisan daya (400 V AC / 6 bar) dan lapisan sinyal (24 V DC).</p>
  <p><strong>Latihan:</strong> Susun diagram blok lapisan fungsional untuk satu sel machine tending CNC dua mesin, lalu beri tanda batas antara ruang lingkup integrator robot dan ruang lingkup pemrogram PLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kode program ladder maupun desain peredam getaran internal lengan robot.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menetapkan kerangka dasar sel robot industri yang langsung dipakai pada Bab 1.B (<em>Klasifikasi robot industri berdasarkan konfigurasi dan kapasitas beban</em>). Rujukan: [S1b] [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan spesifikasi manipulator lebih dahulu tanpa mengunci massa <em>end-effector</em>, jalur kabel, dan ruang servis di sekitar jig sehingga sel gagal memenuhi waktu siklus atau jangkauan kerja.</p>

  </details>

  <details>
  <summary><h3>B. Klasifikasi robot industri berdasarkan konfigurasi dan kapasitas beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konfigurasi artikulasi, SCARA, delta, dan kartesian berdasarkan amplop kerja, kecepatan siklus, serta payload.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Artikulasi 6-sumbu untuk orientasi penuh</li>
    <li>SCARA 4-sumbu untuk perakitan vertikal cepat</li>
    <li>Robot delta untuk pick-and-place ringan berkecepatan tinggi</li>
    <li>Kartesian/gantry untuk jangkauan besar dan beban berat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Payload</em> (<em>m<sub>max</sub></em>) = massa total maksimum beban dan EOAT [kg]; <em>reach</em> (<em>R<sub>max</sub></em>) = jangkauan horizontal maksimum pergelangan [mm]; <em>S<sub>env</sub></em> = selubung kerja (<em>workspace envelope</em>) [m³].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat massa maksimum benda kerja dan efektor akhir. 2. Tentukan derajat kebebasan (DOF) yang diperlukan untuk orientasi. 3. Cocokkan jangkauan radial dan target waktu siklus terhadap lembar data pabrikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Lini pengemasan botol 0,5 kg dengan laju 100 unit/menit membutuhkan robot delta beramplop silinder diameter 1.130 mm (siklus 0,6 s/unit), sedangkan pemuatan blok mesin 18 kg ke CNC memerlukan robot artikulasi 6-sumbu berpayload 35 kg.</p>
  <p><strong>Latihan:</strong> Pilih konfigurasi robot paling sesuai untuk tiga tugas berbeda: pemasangan baut M6 vertikal, penyortiran biskuit ringan di konveyor bergerak, dan pengecatan rangka sepeda motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup robot bergerak otonom (AMR) maupun drone inspeksi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 1.A (<em>Anatomi sel robot industri dari manipulator hingga benda kerja</em>) dan memasok parameter masukan untuk Bab 1.C (<em>Antarmuka mekanik flensa pergelangan menurut ISO 9409-1</em>). Rujukan: [S8] [S9] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih robot SCARA untuk tugas yang memerlukan orientasi ruang 6-DOF, atau memakai robot 6-aksis berkapasitas besar untuk <em>pick-and-place</em> datar cepat yang justru memperburuk inersia dan konsumsi daya.</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka mekanik flensa pergelangan menurut ISO 9409-1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kecocokan pola baut, pin dowel, dan diameter lingkaran pitch antara flensa robot dan efektor akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode penamaan ISO 9409-1-D-n-d</li>
    <li>Peran pin dowel terhadap pengulangan posisi alat</li>
    <li>Kapasitas torsi dan momen lentur baut pengikat</li>
    <li>Pelat adaptor untuk pencocokan beda ukuran flensa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISO 9409-1-D-n-d: <em>D</em> = diameter lingkaran pitch baut [mm]; <em>n</em> = jumlah lubang baut pengikat; <em>d</em> = ukuran ulir metrik baut [mm]; <em>M<sub>t</sub></em> = torsi puncak pada antarmuka flensa [N·m]; <em>F<sub>s</sub></em> = gaya geser radial [N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca kode flensa pada lembar data robot (misalnya ISO 9409-1-50-4-M6). 2. Verifikasi jumlah baut n, diameter ulir d, dan diameter lingkaran pitch D. 3. Pastikan pin dowel terpasang presisi untuk mencegah pergeseran sudut saat tumbukan ringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah robot berflensa ISO 9409-1-50-4-M6 memiliki 4 baut M6 pada lingkaran pitch 50 mm. Dengan massa efektor 3,2 kg, massa benda kerja 4,5 kg, jarak titik berat 0,18 m dari flensa, dan percepatan 8,0 m/s^2, torsi total mencapai 24,68 Nm (statis 13,60 Nm ditambah dinamis 11,09 Nm).</p>
  <p><strong>Latihan:</strong> Hitung torsi statis dan dinamis pada flensa apabila massa benda kerja meningkat menjadi 6,0 kg pada jarak titik berat yang sama (0,18 m) dengan percepatan 6,5 m/s^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ulir non-standar atau pengelasan permanen braket ke flensa.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 1.B (<em>Klasifikasi robot industri berdasarkan konfigurasi dan kapasitas beban</em>) dan memasok parameter masukan untuk Bab 1.D (<em>Kriteria kinerja robot: akurasi posisi dan keterulangan (ISO 9283)</em>). Rujukan: [S4] [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai baut kelas kekuatan rendah (misalnya kelas 8.8 alih-alih 10.9/12.9) atau lupa memasang pin penetap (<em>dowel pin</em>) pada flensa ISO 9409-1 sehingga baut mengalami beban geser langsung dan kendur saat akselerasi puncak.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria kinerja robot: akurasi posisi dan keterulangan (ISO 9283)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keterulangan posisi (RP) dari akurasi posisi (AP) agar pembaca tidak salah memilih spesifikasi untuk aplikasi presisi maupun OLP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi RP dan AP menurut ISO 9283</li>
    <li>Pengaruh suhu dan beban terhadap drift posisi</li>
    <li>Kapan keterulangan cukup (teach-in) dan kapan akurasi mutlak wajib (OLP)</li>
    <li>Metode uji kubus 30 siklus pada 5 titik P1–P5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>RP</em> = keterulangan posisi (<em>pose repeatability</em>) [mm]; <em>AP</em> = akurasi posisi (<em>pose accuracy</em>) [mm]; <em>l̄</em> = rata-rata deviasi jarak terhadap titik centroid [mm]; <em>S<sub>l</sub></em> = simpangan baku jarak uji [mm] untuk <em>N</em> = 30 siklus menurut ISO 9283:1998.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>RP = l_bar + 3·S_l, dengan l_bar adalah rata-rata jarak setiap titik terukur ke pusat klaster dan S_l adalah simpangan baku jarak tersebut. Lakukan 30 kali pendekatan satu arah pada tiap sudut kubus uji sesuai ISO 9283.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Robot dengan spesifikasi RP = ±0,02 mm cocok untuk pengajaran manual (teach-in) di mesin CNC, tetapi penyimpangan akurasi absolut AP dapat mencapai 0,5–1,2 mm tanpa kalibrasi tambahan sehingga wajib dikompensasi saat memakai pemrograman luring (OLP).</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa dua robot identik dengan RP sama (±0,03 mm) dapat menghasilkan error perakitan berbeda ketika program OLP yang sama disalin langsung dari simulator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi defleksi elastis sendi secara waktu nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 1.C (<em>Antarmuka mekanik flensa pergelangan menurut ISO 9409-1</em>) dan memasok parameter masukan untuk Bab 1.E (<em>Alur kerja proyek integrasi dari survei hingga serah terima (FAT/SAT)</em>). Rujukan: [S5] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka keterulangan (<em>repeatability</em>) pada lembar data sama dengan akurasi absolut saat pemrograman luring (<em>offline programming</em>), sehingga posisi jig meleset beberapa milimeter tanpa kalibrasi lapangan.</p>

  </details>

  <details>
  <summary><h3>E. Alur kerja proyek integrasi dari survei hingga serah terima (FAT/SAT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan milestone proyek integrasi sel robot dari analisis kebutuhan produksi sampai uji terima pabrik dan lokasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi kebutuhan pengguna (URS) dan target takt time</li>
    <li>Desain konsep, simulasi jangkauan, dan kajian risiko awal</li>
    <li>Factory Acceptance Test (FAT) sebelum pengiriman</li>
    <li>Site Acceptance Test (SAT) dan pelatihan operator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>URS</em> = <em>User Requirement Specification</em>; <em>ICD</em> = <em>Interface Control Document</em>; <em>FAT</em> = uji terima di bengkel integrator; <em>SAT</em> = uji terima di lokasi pabrik; <em>OEE</em> = efektivitas peralatan menyeluruh [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target keluaran (unit/jam) dan kualitas pada URS. 2. Validasi siklus dan bebas tabrakan lewat simulasi. 3. Jalankan uji daya tahan FAT (misalnya 4–8 jam kontinu). 4. Lakukan SAT di lantai pabrik menggunakan benda kerja produksi aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada FAT sel palletizing, tim memverifikasi laju 8,00 palet/jam (768 kotak/jam) selama 2 jam kontinu dengan nol kesalahan penangkapan dan menguji seluruh pintu interlock sebelum unit dibongkar untuk dikirim ke pabrik.</p>
  <p><strong>Latihan:</strong> Buat daftar periksa ringkas berisi 6 item wajib uji saat SAT sel robot pengelasan yang baru dipasang di lantai produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen biaya konstruksi gedung atau perizinan limbah industri.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 1.D (<em>Kriteria kinerja robot: akurasi posisi dan keterulangan (ISO 9283)</em>) dan memasok parameter masukan untuk Bab 2.A (<em>Arsitektur gripper paralel dua-jari dan tiga-jari</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup FAT tanpa skenario beban penuh dan uji gangguan (hilang daya, benda kerja macet, sinyal PLC putus), sehingga masalah kritis baru terungkap saat lini produksi sudah menunggu SAT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Gripper Mekanik Paralel dan Angular</h2></summary>

<p><strong>Catatan:</strong> Membahas prinsip kerja, perhitungan gaya jepit gesek, pemilihan penggerak pneumatik versus elektrik, serta praktik pemasangan jari gripper.</p>

  <details>
  <summary><h3>A. Arsitektur gripper paralel dua-jari dan tiga-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan gripper paralel 2-jari dan konsentrik 3-jari untuk penanganan benda kerja prismatik maupun silindris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme rak-pinion dan baji pada rahang paralel</li>
    <li>Pemusatan otomatis pada gripper 3-jari konsentrik</li>
    <li>Toleransi bukaan rahang terhadap variasi dimensi benda</li>
    <li>Dampak panjang jari terhadap momen lentur pemandu linier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi geometri kontak utama (bidang sejajar atau silinder). 2. Pilih stroke bukaan minimal 2 kali toleransi dimensi + jarak bebas pendekatan. 3. Periksa batas momen rahang Mx, My, Mz pada grafik katalog.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk mengangkat poros silinder berdiameter 40 mm dengan toleransi ±0,5 mm, gripper 3-jari konsentrik dengan stroke 6 mm per jari memastikan pusat poros selalu berimpit dengan sumbu TCP meski ukuran batch berubah.</p>
  <p><strong>Latihan:</strong> Tentukan apakah gripper paralel 2-jari atau konsentrik 3-jari yang lebih tepat untuk memindahkan blok aluminium 60×40×30 mm dan jelaskan alasan geometrisnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanisme lentur (compliant mechanism) skala mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 1.E (<em>Alur kerja proyek integrasi dari survei hingga serah terima (FAT/SAT)</em>) dan memasok parameter masukan untuk Bab 2.B (<em>Gripper angular untuk ruang terbatas dan benda ringan</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>B. Gripper angular untuk ruang terbatas dan benda ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis gerak ayun rahang angular serta situasi di mana sudut bukaan besar menguntungkan atau justru merugikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kinematika ayunan rahang 15° hingga 180°</li>
    <li>Variasi jarak jepit terhadap posisi sudut kontak</li>
    <li>Keterbatasan paralelisme permukaan penjepitan</li>
    <li>Aplikasi penyortiran dan pengambilan dari nampan rapat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung posisi sudut kontak rahang pada diameter benda kerja aktual. 2. Pastikan proyeksi gaya normal sejajar dengan garis pusat benda. 3. Periksa ruang sapuan jari saat terbuka 180° agar tidak menyenggol dinding nampan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Gripper angular 180° memungkinkan rahang mundur sepenuhnya ke belakang bodi gripper saat keluar dari rak sempit selebar 70 mm sehingga menghemat langkah retraksi robot sebesar 45 mm per siklus.</p>
  <p><strong>Latihan:</strong> Uraikan dua risiko utama jika gripper angular dipakai pada benda kerja dengan variasi tinggi ±4 mm tanpa penyesuaian permukaan jari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan dinamika pegas pengembali internal rahang.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 2.A (<em>Arsitektur gripper paralel dua-jari dan tiga-jari</em>) dan memasok parameter masukan untuk Bab 2.C (<em>Perhitungan gaya jepit gesek dengan faktor keamanan dan percepatan</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan gaya jepit gesek dengan faktor keamanan dan percepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gaya jepit minimum yang diperlukan untuk mencegah selip benda kerja akibat gravitasi dan percepatan manipulator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model gaya gesek Coulomb pada dua permukaan kontak</li>
    <li>Kombinasi percepatan vertikal dan lateral robot</li>
    <li>Faktor keamanan S berdasarkan kondisi permukaan kering/berminyak</li>
    <li>Perbedaan cengkeraman gesek (friction grip) dan cengkeraman bentuk (form-fit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>min</sub></em> = gaya jepit minimum per jari [N]; <em>m</em> = massa benda kerja [kg]; <em>g</em> = percepatan gravitasi (9,81 m/s²); <em>a<sub>max</sub></em> = percepatan gerak puncak [m/s²]; <em>μ</em> = koefisien gesek statis kontak; <em>S</em> = faktor keamanan desain (umumnya 2,0–3,0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_min = (m · (g + a_max) · S) / (mu · n), dengan m massa benda (kg), g = 9,81 m/s^2, a_max percepatan puncak (m/s^2), S faktor keamanan (lazimnya 2,0–2,5), mu koefisien gesek statis, dan n jumlah jari penjepit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk benda kerja m = 2,5 kg, g = 9,81 m/s^2, a_max = 8,0 m/s^2, mu = 0,25 (baja-karet kering), n = 2 jari, dan S = 2,0: F_min = (2,5 × 17,81 × 2,0) / (0,25 × 2) = 178,10 N per jari.</p>
  <p><strong>Latihan:</strong> Hitung ulang F_min apabila permukaan benda terkena kabut oli sehingga mu turun menjadi 0,15 sementara percepatan diturunkan menjadi 5,0 m/s^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi kontak elemen hingga nonlinear pada rahang bergerigi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 2.B (<em>Gripper angular untuk ruang terbatas dan benda ringan</em>) dan memasok parameter masukan untuk Bab 2.D (<em>Penggerak gripper pneumatik versus servo-elektrik</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan koefisien gesek statis laboratorium kering untuk benda kerja berminyak atau berdebu di lantai pabrik, sehingga benda tergelincir saat robot bermanuver dengan percepatan maksimum.</p>

  </details>

  <details>
  <summary><h3>D. Penggerak gripper pneumatik versus servo-elektrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan teknologi aktuasi gripper berdasarkan kebutuhan kecepatan, kontrol gaya, efisiensi energi, dan kebersihan lingkungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catu udara terkompresi 4–6 bar dan katup 5/2</li>
    <li>Kontrol posisi dan arus/gaya pada gripper elektrik</li>
    <li>Deteksi benda kerja melalui sensor reed atau encoder internal</li>
    <li>Perbandingan kebisingan, biaya awal, dan konsumsi energi siklus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai apakah produksi menangani banyak varian ukuran benda dalam satu shift. 2. Bandingkan waktu buka-tutup (0,05–0,20 s pneumatik vs 0,15–0,40 s elektrik). 3. Periksa ketersediaan udara bertekanan kering dan kebutuhan ruang bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sel perakitan baterai memerlukan gripper servo-elektrik karena mampu mengatur gaya jepit tepat 15 N dengan bukaan terprogram 28 mm atau 42 mm dalam satu program tanpa pergantian rahang mekanik.</p>
  <p><strong>Latihan:</strong> Susun tabel keputusan singkat (4 kriteria) antara gripper pneumatik dan elektrik untuk sel pengemasan komponen kaca tipis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian penggerak motor brushless internal gripper.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 2.C (<em>Perhitungan gaya jepit gesek dengan faktor keamanan dan percepatan</em>) dan memasok parameter masukan untuk Bab 2.E (<em>Desain permukaan jari dan bantalan anti-selip praktis</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>E. Desain permukaan jari dan bantalan anti-selip praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih material lapisan kontak rahang dan alur V untuk menaikkan keandalan cengkeraman tanpa merusak permukaan benda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur V 90° untuk stabilitas benda silindris</li>
    <li>Bantalan poliuretan dan elastomer untuk benda mudah tergores</li>
    <li>Baja dikeraskan bertekstur untuk benda kasar berminyak</li>
    <li>Panjang efektif jari dan pengaruhnya pada pengurangan gaya aktual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>min</sub></em> = gaya jepit minimum per jari [N]; <em>m</em> = massa benda kerja [kg]; <em>g</em> = percepatan gravitasi (9,81 m/s²); <em>a<sub>max</sub></em> = percepatan gerak puncak [m/s²]; <em>μ</em> = koefisien gesek statis kontak; <em>S</em> = faktor keamanan desain (umumnya 2,0–3,0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak kontak efektif L dari titik tumpu panduan rahang. 2. Cek kurva penurunan gaya terhadap panjang jari pada katalog. 3. Pilih material lapisan kontak sesuai kekasaran dan batas tekan benda kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menambahkan bantalan poliuretan Shore 80A menaikkan koefisien gesek terhadap permukaan aluminium halus dari 0,20 menjadi 0,45 sehingga gaya jepit yang dibutuhkan turun lebih dari separuh pada beban yang sama.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa memperpanjang jari gripper dari 40 mm menjadi 110 mm dapat mempercepat keausan pemandu linier meskipun massa benda kerja tidak berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis polimer elastomer baru.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 2.D (<em>Penggerak gripper pneumatik versus servo-elektrik</em>) dan memasok parameter masukan untuk Bab 3.A (<em>Jenis mangkuk vakum dan pemilihan material bibir</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan koefisien gesek statis laboratorium kering untuk benda kerja berminyak atau berdebu di lantai pabrik, sehingga benda tergelincir saat robot bermanuver dengan percepatan maksimum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: End-Effector Vakum dan Magnetik</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan ukuran mangkuk vakum, generator vakum Venturi versus pompa, keselamatan gagal daya, serta gripper magnetik permanen dan elektromagnet.</p>

  <details>
  <summary><h3>A. Jenis mangkuk vakum dan pemilihan material bibir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan geometri mangkuk vakum datar, bellows, dan oval terhadap kekakuan serta kontur permukaan benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mangkuk datar untuk pelat kaku dan kaca rata</li>
    <li>Mangkuk bellows untuk kompensasi tinggi dan permukaan melengkung</li>
    <li>Mangkuk oval untuk profil sempit seperti kardus lipat</li>
    <li>Pemilihan NBR, silikon, dan poliuretan terhadap suhu dan oli</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>v</sub></em> = gaya angkat vakum teoretis [N]; <em>ΔP</em> = selisih tekanan vakum terhadap atmosfer [kPa]; <em>A<sub>eff</sub></em> = luas efektif bibir mangkuk [m²]; <em>n<sub>cup</sub></em> = jumlah mangkuk; <em>S</em> = faktor keamanan angkat (≥ 2,0 horizontal, ≥ 4,0 vertikal); <em>Q<sub>v</sub></em> = laju hisap bebas [NL/min].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa porositas dan kekakuan benda kerja. 2. Pilih bentuk datar untuk beban lateral tinggi dan bellows bila dibutuhkan penyerapan kejut vertikal. 3. Verifikasi ketahanan kimia material bibir terhadap lingkungan pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Lembaran baja licin datar 1 mm diangkat dengan mangkuk datar NBR berdiameter 80 mm untuk meminimalkan geseran horizontal, sedangkan kantong plastik fleksibel memakai mangkuk bellows 1,5 lipatan berbibir silikon lunak.</p>
  <p><strong>Latihan:</strong> Pilih jenis mangkuk dan material yang cocok untuk memindahkan panel kaca bertemperatur 90 °C dan kardus bergelombang yang sedikit miring.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia manufaktur karet sintetis.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 2.E (<em>Desain permukaan jari dan bantalan anti-selip praktis</em>) dan memasok parameter masukan untuk Bab 3.B (<em>Perhitungan gaya angkat vakum dan jumlah mangkuk</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah mangkuk vakum dari gaya angkat teoretis tanpa menyertakan faktor keamanan beban dinamis (percepatan dan gaya sentrifugal) atau kehilangan vakum akibat permukaan benda bergelombang.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan gaya angkat vakum dan jumlah mangkuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas angkat mangkuk vakum pada kondisi angkat horizontal maupun vertikal serta menentukan jumlah mangkuk minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tekan diferensial atmosfer F = ΔP · A</li>
    <li>Kriteria gaya angkat vertikal dengan percepatan vertikal</li>
    <li>Kriteria gesekan lateral saat akselerasi horizontal</li>
    <li>Faktor keamanan S = 2,0 untuk pelat kedap udara dan 2,5–3,0 untuk benda berpori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>v</sub></em> = gaya angkat vakum teoretis [N]; <em>ΔP</em> = selisih tekanan vakum terhadap atmosfer [kPa]; <em>A<sub>eff</sub></em> = luas efektif bibir mangkuk [m²]; <em>n<sub>cup</sub></em> = jumlah mangkuk; <em>S</em> = faktor keamanan angkat (≥ 2,0 horizontal, ≥ 4,0 vertikal); <em>Q<sub>v</sub></em> = laju hisap bebas [NL/min].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>F_th,vert = m·(g + a_vert)·S dan F_th,horiz = m·(g + a_horiz / mu)·S. Ambil F_th = maks(F_th,vert, F_th,horiz), lalu pastikan n · ΔP · A_cup lebih besar atau sama dengan F_th.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk pelat m = 12,0 kg, a_vert = 3,0 m/s^2, a_horiz = 4,0 m/s^2, mu = 0,5, S = 2,0, ΔP = 60 kPa: F_th,vert = 307,44 N dan F_th,horiz = 427,44 N. Empat mangkuk Ø80 mm (A_cup = 50,27 cm^2 per mangkuk) menghasilkan kapasitas total 1.206,37 N, memberi cadangan aman yang sangat lega.</p>
  <p><strong>Latihan:</strong> Hitung jumlah mangkuk Ø60 mm minimal yang diperlukan untuk mengangkat pelat 15,0 kg dengan ΔP = 55 kPa, mu = 0,4, a_horiz = 3,5 m/s^2, dan S = 2,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis dinamika aliran kompresibel di dalam nosel ejektor.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 3.A (<em>Jenis mangkuk vakum dan pemilihan material bibir</em>) dan memasok parameter masukan untuk Bab 3.C (<em>Ejektor Venturi versus pompa vakum elektrik</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah mangkuk vakum dari gaya angkat teoretis tanpa menyertakan faktor keamanan beban dinamis (percepatan dan gaya sentrifugal) atau kehilangan vakum akibat permukaan benda bergelombang.</p>

  </details>

  <details>
  <summary><h3>C. Ejektor Venturi versus pompa vakum elektrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi operasi, waktu bangun vakum (evacuation time), dan dampak biaya energi antara generator Venturi dan pompa listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip Venturi multistage dan konsumsi udara tekan</li>
    <li>Pompa vakum listrik ringkas untuk cobot tanpa jaringan udara</li>
    <li>Volume mati selang dan pengaruhnya pada waktu bangun vakum</li>
    <li>Fitur tiup-balik (blow-off) untuk pelepasan cepat benda ringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>v</sub></em> = gaya angkat vakum teoretis [N]; <em>ΔP</em> = selisih tekanan vakum terhadap atmosfer [kPa]; <em>A<sub>eff</sub></em> = luas efektif bibir mangkuk [m²]; <em>n<sub>cup</sub></em> = jumlah mangkuk; <em>S</em> = faktor keamanan angkat (≥ 2,0 horizontal, ≥ 4,0 vertikal); <em>Q<sub>v</sub></em> = laju hisap bebas [NL/min].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume udara yang harus dievakuasi (mangkuk + selang + manifold). 2. Bandingkan debit puncak ejektor Venturi terhadap pompa elektrik. 3. Periksa waktu pelepasan agar tidak menghambat takt time.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel palletizing kardus berpori, ejektor Venturi dipasang sedekat mungkin dengan mangkuk agar panjang selang di bawah 0,3 m, memangkas waktu bangun vakum dari 0,42 s menjadi 0,14 s per siklus.</p>
  <p><strong>Latihan:</strong> Jelaskan kapan pompa vakum elektrik lebih ekonomis dibanding ejektor Venturi meskipun harga beli awalnya lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi CFD ruang campur Venturi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 3.B (<em>Perhitungan gaya angkat vakum dan jumlah mangkuk</em>) dan memasok parameter masukan untuk Bab 3.D (<em>Deteksi vakum dan mitigasi risiko jatuh saat hilang daya</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah mangkuk vakum dari gaya angkat teoretis tanpa menyertakan faktor keamanan beban dinamis (percepatan dan gaya sentrifugal) atau kehilangan vakum akibat permukaan benda bergelombang.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi vakum dan mitigasi risiko jatuh saat hilang daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang sakelar vakum digital dan mekanisme katup penahan agar benda kerja tidak jatuh mendadak ketika pasokan udara atau listrik terputus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ambang vacuum switch dengan histeresis</li>
    <li>Katup satu arah (check valve) dan tangki buffer vakum</li>
    <li>Interlock izin gerak robot berbasis konfirmasi vakum</li>
    <li>Pengujian jatuh terkendali pada skenario E-Stop</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>v</sub></em> = gaya angkat vakum teoretis [N]; <em>ΔP</em> = selisih tekanan vakum terhadap atmosfer [kPa]; <em>A<sub>eff</sub></em> = luas efektif bibir mangkuk [m²]; <em>n<sub>cup</sub></em> = jumlah mangkuk; <em>S</em> = faktor keamanan angkat (≥ 2,0 horizontal, ≥ 4,0 vertikal); <em>Q<sub>v</sub></em> = laju hisap bebas [NL/min].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang lulus vakum (misalnya -55 kPa pada sistem -70 kPa) untuk konfirmasi pegangan aman. 2. Pasang check valve dekat mangkuk pada beban berat. 3. Uji skenario pemutusan udara saat FAT di dalam zona aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika tekanan kerja normal -65 kPa dan ambang alarm disetel pada -45 kPa, sakelar vakum langsung menahan perintah lepas-percepat robot ketika kebocoran bibir mangkuk mulai terjadi.</p>
  <p><strong>Latihan:</strong> Rancang langkah pengujian FAT untuk memvalidasi katup penahan vakum saat terjadi kehilangan tekanan udara mendadak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman blok fungsi diagnostik PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 3.C (<em>Ejektor Venturi versus pompa vakum elektrik</em>) dan memasok parameter masukan untuk Bab 3.E (<em>End-effector magnetik: permanen-switchable dan elektromagnet</em>). Rujukan: [S2b] [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah mangkuk vakum dari gaya angkat teoretis tanpa menyertakan faktor keamanan beban dinamis (percepatan dan gaya sentrifugal) atau kehilangan vakum akibat permukaan benda bergelombang.</p>

  </details>

  <details>
  <summary><h3>E. End-effector magnetik: permanen-switchable dan elektromagnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih gripper magnetik untuk pelat baja feromagnetik serta mengendalikan risiko magnetisasi sisa dan pelat menempel ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tahan magnetik terhadap ketebalan pelat dan celah udara (air gap)</li>
    <li>Magnet permanen dengan aktuator pneumatik (fail-safe saat mati listrik)</li>
    <li>Elektromagnet untuk pelepasan sangat cepat pada lembaran tipis</li>
    <li>Pemisahan pelat ganda (destacking) menggunakan fanner magnetik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>mag</sub></em> = gaya tarik magnetik nominal pada kontak rata [N]; <em>g<sub>air</sub></em> = celah udara/ketebalan lapisan cat [mm]; <em>k<sub>mat</sub></em> = faktor permeabilitas baja kerja; <em>S</em> = faktor keamanan pelepasan dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan material benda bersifat feromagnetik. 2. Ukur celah udara akibat cat, karat, atau minyak (celah 0,5 mm dapat memangkas gaya tahan drastis). 3. Verifikasi pemisahan pelat ganda sebelum robot mengangkat tumpukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Gripper magnet permanen-switchable mampu menahan pelat baja 8 mm secara aman meski daya listrik terputus saat E-Stop, tetapi pada pelat tipis 0,8 mm diperlukan pisau udara atau fanner magnet untuk mencegah dua lembar terangkat bersamaan.</p>
  <p><strong>Latihan:</strong> Bandingkan risiko keselamatan antara elektromagnet dan magnet permanen-switchable ketika sel kehilangan daya listrik total saat membawa pelat 20 kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis domain magnetik material langka.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 3.D (<em>Deteksi vakum dan mitigasi risiko jatuh saat hilang daya</em>) dan memasok parameter masukan untuk Bab 3.F (<em>Penanganan benda kerja berpori dan permukaan kasar dengan vakum</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tebal lapisan cat, karat, atau celah udara 0,2–0,5 mm yang menurunkan gaya tarik efektif magnet secara drastis sehingga pelat baja terlepas saat akselerasi vertikal.</p>

  </details>

  <details>
  <summary><h3>F. Penanganan benda kerja berpori dan permukaan kasar dengan vakum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan pemilihan generator vakum berdebit tinggi dan bibir mangkuk berbusa agar kebocoran udara pada kardus bergelombang atau kayu tidak memicu kegagalan angkat.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan laju alir kebocoran (leakage flow) pada benda kedap versus benda berpori, pemilihan foam gripper berlobang banyak, serta kenaikan faktor keamanan S menjadi 2,5–3,0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_bocor (debit kebocoran udara, L/menit); ΔP_kerja (tekanan vakum efektif saat terangkat, kPa); faktor keamanan benda berpori S = 2,5–3,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji angkat sampel aktual untuk mengukur penurunan tekanan vakum saat diangkat. 2. Gunakan ejektor aliran tinggi atau foam gripper berkatup periksa mikro agar lubang tidak tertutup tetap mempertahankan vakum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kardus bergelombang bekas menyerap kebocoran udara 4 kali lebih tinggi dari pelat kaca; menaikkan faktor keamanan dari 2,0 ke 3,0 dan mengganti mangkuk Ø50 mm ke foam gripper memulihkan keandalan angkat hingga 99,8%.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa pemakaian katup satu arah (check valve) mikro pada setiap port foam gripper penting saat mengangkat kotak yang hanya menutup 60% luas bantalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pemilihan praktis vakum permukaan berpori; tidak membahas teori aliran gas bertekanan rendah di dalam pori material.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan mangkuk vakum Bab 3.A–D untuk kasus kemasan kardus yang digunakan pada studi palletizing Bab 13. Rujukan: [S10] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas angkat kardus berpori memakai nilai vakum maksimum pompa saat saluran tertutup rapat (dead-head vacuum), bukan tekanan vakum aktual saat terjadi kebocoran permukaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: End-Effector Proses — Torch, Dispenser, dan Spindel</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan pertimbangan integrasi alat proses seperti obor las, kepala dispenser perekat, dan spindel pemesinan ringan pada pergelangan robot.</p>

  <details>
  <summary><h3>A. Integrasi welding torch dan bracket tahan tumbukan (collision clutch)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan obor las pada robot dengan aman melalui kopling anti-tumbukan, manajemen kabel, dan proteksi percikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut gooseneck torch 22°–45° terhadap akses celah las</li>
    <li>Kopling pelepas tumbukan dengan sinyal stop instan</li>
    <li>Dress pack terpandu agar kabel tidak melilit sendi 6</li>
    <li>Posisi stasiun pembersih nozzle dan pemotong kawat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>CTWD</em> = jarak ujung kontak ke benda kerja [mm]; <em>F<sub>trip</sub></em> = gaya ambang pemicu <em>collision clutch</em> [N]; <em>t<sub>stop</sub></em> = waktu henti darurat pascatumbukan [ms]; <em>m<sub>EOAT</sub></em> = massa rakitan obor dan braket [kg].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih sudut gooseneck yang meminimalkan singularitas pergelangan. 2. Pasang collision clutch terhubung ke input E-Stop/safe stop. 3. Pastikan radius lengkung minimum dress pack terjaga di seluruh rentang gerak sumbu 4–6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemasangan bracket pelepas magnetik berjarak sinyal 1 ms melindungi sumbu 6 dan gooseneck dari pembengkokan permanen ketika posisi jig bergeser 3 mm akibat benda kerja melengkung.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga pengecekan mekanik wajib saat mengarahkan dress pack obor las melewati sendi pergelangan robot 6-sumbu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan gas pelindung, kawat las, atau inspeksi radiografi lasan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 3.F (<em>Penanganan benda kerja berpori dan permukaan kasar dengan vakum</em>) dan memasok parameter masukan untuk Bab 4.B (<em>Kepala dispenser perekat, sealant, dan pasta termal</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengaktifkan kembali reset TCP setelah <em>collision clutch</em> terpicu atau membiarkan selang gas pelindung tertekuk pada sudut rotasi sumbu-6 ekstrem.</p>

  </details>

  <details>
  <summary><h3>B. Kepala dispenser perekat, sealant, dan pasta termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan katup dispenser ke robot untuk menghasilkan lintasan manik perekat yang seragam di sepanjang profil 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Katup volumetrik versus berbasis waktu-tekanan</li>
    <li>Sinkronisasi sinyal bukaan katup dengan kecepatan TCP</li>
    <li>Pengaruh sudut kemiringan nosel terhadap lebar manik</li>
    <li>Stasiun pembersih (purge) untuk mencegah penyumbatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Q<sub>disp</sub></em> = debit keluaran perekat [mL/s]; <em>v<sub>TCP</sub></em> = kecepatan gerak ujung nosel [mm/s]; <em>w<sub>bead</sub></em> = lebar manik perekat [mm]; <em>p<sub>feed</sub></em> = tekanan suplai material [bar].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan debit volumetrik konstan Q terhadap kecepatan linier v sehingga luas penampang manik A = Q / v terjaga. 2. Berikan waktu tunda awal (pre-flow) dan potong aliran lebih awal (early-off) pada sudut tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk manik sealant berpenampang 6 mm^2 pada kecepatan TCP 120 mm/s, sistem dispensing volumetrik harus mengalirkan Q = 0,72 cm^3/s; saat robot melambat ke 60 mm/s di tikungan, aliran diturunkan proporsional ke 0,36 cm^3/s.</p>
  <p><strong>Latihan:</strong> Jelaskan penyebab penumpukan gumpalan perekat di sudut lintasan persegi jika katup waktu-tekanan tidak disinkronkan dengan perlambatan kecepatan TCP.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji geser kimiawi kekuatan ikatan lem.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 4.A (<em>Integrasi welding torch dan bracket tahan tumbukan (collision clutch)</em>) dan memasok parameter masukan untuk Bab 4.C (<em>Spindel deburring, pemolesan, dan pemesinan ringan</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyinkronkan sinyal awal/akhir katup dispenser terhadap percepatan TCP sehingga terjadi gumpalan perekat di titik sudut dan jalur tipis di segmen lurus berkecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Spindel deburring, pemolesan, dan pemesinan ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai batasan kekakuan robot artikulasi ketika dipakai bersama spindel berkecepatan tinggi untuk penghalusan tepi dan pengeboran ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekakuan struktural robot dibanding mesin CNC gantry</li>
    <li>Kompensasi compliance aksial/radial untuk deburring tepi</li>
    <li>Getaran, chatter, dan batas gaya dorong pada lengan robot</li>
    <li>Pengelolaan debu/chip dan pendinginan udara spindel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>n<sub>s</sub></em> = putaran spindel [rpm]; <em>f<sub>z</sub></em> = pemakanan per gigi [mm/gigi]; <em>F<sub>c</sub></em> = gaya potong tangensial [N]; <em>k<sub>comp</sub></em> = kekakuan unit komplians aktif/pasif [N/mm].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gaya potong radial berada di bawah batas kekakuan lengan (biasanya kurang dari 100–250 N pada robot medium). 2. Gunakan holder pegas/pneumatik pada deburring benda cor agar variasi ukuran terserap tanpa mematahkan pahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penghalusan tepi (deburring) aluminium cor dengan unit compliance pneumatik 25 N menyerap variasi garis belah cetakan ±2 mm tanpa meninggalkan gouge pada permukaan benda kerja.</p>
  <p><strong>Latihan:</strong> Mengapa robot artikulasi 6-sumbu kurang disarankan untuk frais baja keras berpresisi ±0,01 mm dibanding mesin milling CNC?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan geometri pahat karbida.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 4.B (<em>Kepala dispenser perekat, sealant, dan pasta termal</em>) dan memasok parameter masukan untuk Bab 4.D (<em>Integrasi kamera visi dan sensor gaya-torsi di pergelangan</em>). Rujukan: [S11] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan spindel kaku tanpa komplians pada benda kerja hasil coran bervariasi toleransi sehingga pahat cepat patah atau permukaan benda mengalami cacat gores.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi kamera visi dan sensor gaya-torsi di pergelangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan sensor proses pada flensa robot untuk mendukung koreksi posisi, inspeksi cepat, dan kontrol gaya kontak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan eye-in-hand versus kamera statis (eye-to-hand)</li>
    <li>Beban tambahan dan jarak titik berat sensor F/T</li>
    <li>Proteksi kabel dan konektor M8/M12 dari percikan serta tekukan</li>
    <li>Kalibrasi offset relatif kamera/sensor terhadap TCP alat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>FOV</em> = bidang pandang kamera [mm × mm]; <em>res</em> = resolusi piksel efektif [mm/px]; <em>F<sub>z</sub>, T<sub>z</sub></em> = gaya dan torsi sumbu sensor pergelangan [N, N·m]; <em>f<sub>s</sub></em> = frekuensi cuplik sinyal [Hz].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan sensor F/T di antara flensa robot dan quick-change agar semua alat dapat membaca gaya. 2. Lakukan kompensasi beban nol (gravity bias) setiap kali ganti end-effector. 3. Lindungi lensa kamera dengan udara tekan pembersih bila lingkungan berdebu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sensor gaya-torsi 6-sumbu di pergelangan menaikkan massa tetap sebesar 0,9 kg sehingga payload tersedia pada robot 10 kg turun menjadi 9,1 kg untuk end-effector ditambah benda kerja.</p>
  <p><strong>Latihan:</strong> Bandingkan kelebihan dan keterbatasan pemasangan kamera eye-in-hand dibandingkan kamera statis di atas meja kerja pada aplikasi pick-and-place acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman deteksi objek berbasis deep learning.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 4.C (<em>Spindel deburring, pemolesan, dan pemesinan ringan</em>) dan memasok parameter masukan untuk Bab 4.E (<em>Manajemen daya, udara, dan saluran utilitas menuju end-effector</em>). Rujukan: [S9] [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pencahayaan sekitar pabrik masuk langsung ke FOV kamera tanpa pelindung lampu/filter sehingga akurasi deteksi posisi berubah antara sif siang dan malam.</p>

  </details>

  <details>
  <summary><h3>E. Manajemen daya, udara, dan saluran utilitas menuju end-effector</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menata saluran pneumatik, kabel daya, dan sinyal I/O dari basis robot hingga ujung lengan tanpa memicu kelelahan kabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan rute kabel daya dan kabel sinyal sensor</li>
    <li>Kabel fleksibilitas tinggi khusus torsi robot</li>
    <li>Pelepas regangan (strain relief) pada sendi 3 dan sendi 5</li>
    <li>Perhitungan radius tekuk minimum selama lintasan terburuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>R<sub>bend</sub></em> = radius lengkung minimum kabel fleksibel [mm]; <em>I<sub>rated</sub></em> = arus kerja kontinu [A]; <em>p<sub>air</sub></em> = tekanan udara kering [bar]; <em>N<sub>cycle</sub></em> = umur lentur teruji [juta siklus].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kabel khusus kelas torsi robotik (rating siklus tekuk tinggi). 2. Ikat dengan braket putar atau dress pack bergelombang yang tidak menjepit saat sendi mencapai batas sudut. 3. Verifikasi lintasan sumbu 6 ±270° pada kecepatan penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kabel kontrol standar yang dipakai pada sumbu 6 sering putus akibat kelelahan tembaga dalam hitungan bulan, sedangkan kabel torsi robotik dengan radius tekuk 10 kali diameter luar bertahan jutaan siklus.</p>
  <p><strong>Latihan:</strong> Buat daftar periksa 5 poin saat memeriksa dress pack pada akhir pengujian FAT.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi impedansi saluran transmisi Ethernet industri.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 4.D (<em>Integrasi kamera visi dan sensor gaya-torsi di pergelangan</em>) dan memasok parameter masukan untuk Bab 5.A (<em>Prinsip penguncian mekanik dan desain fail-safe pada tool changer</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel sinyal 24 VDC dan selang daya servo terlalu kencang tanpa kelonggaran gerak sumbu-5/6 sehingga konduktor patah akibat kelelahan lentur dalam beberapa bulan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem Quick-Change (Tool Changer)</h2></summary>

<p><strong>Catatan:</strong> Membahas mekanisme pengunci otomatis, transfer utilitas udara/elektrik/data, interlock anti-lepas, dan penataan rak penyimpanan alat.</p>

  <details>
  <summary><h3>A. Prinsip penguncian mekanik dan desain fail-safe pada tool changer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana master dan tool plate terkunci secara presisi tanpa lepas saat kehilangan tekanan udara atau listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme bola pengunci (ball-lock) dan cam pneumatik</li>
    <li>Prinsip self-locking saat tekanan udara hilang</li>
    <li>Sensor posisi terkunci (lock) dan terbuka (unlock)</li>
    <li>Keterulangan posisi sambungan master-tool</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>lock</sub></em> = kapasitas gaya kunci mekanik [N]; <em>M<sub>cap</sub></em> = batas momen lentur antarmuka [N·m]; <em>t<sub>swap</sub></em> = waktu siklus pergantian alat [s]; <em>PL<sub>interlock</sub></em> = tingkat kinerja interlock anti-lepas (ISO 13849-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kapasitas payload dan batas momen Mz/Mxy unit quick-change. 2. Pastikan mekanisme pengunci tetap terkunci secara mekanis ketika pasokan udara 6 bar terputus. 3. Konfirmasikan kedua sensor proximity membaca kondisi aman sebelum robot bergerak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan keterulangan sambungan ±0,015 mm, sel robot dapat berganti dari gripper paralel ke penyedot vakum tanpa perlu mengkalibrasi ulang TCP setiap kali pergantian alat.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa sistem quick-change tidak boleh mengandalkan tekanan pegas udara tunggal tanpa penguncian mekanis self-locking.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji metalurgi keausan bola baja.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 4.E (<em>Manajemen daya, udara, dan saluran utilitas menuju end-effector</em>) dan memasok parameter masukan untuk Bab 5.B (<em>Modul utilitas: pneumatik, elektrik, vakum, dan bus komunikasi</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan katup pelepas <em>tool changer</em> langsung ke DO standar tanpa interlock ganda berbasis sensor kehadiran dok, sehingga berisiko alat terlepas di udara saat robot bergerak.</p>

  </details>

  <details>
  <summary><h3>B. Modul utilitas: pneumatik, elektrik, vakum, dan bus komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kombinasi modul samping untuk menyalurkan udara bertekanan, sinyal 24 V DC, daya las, atau jaringan Ethernet melalui tool changer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin kontak pegas (pogo pin) dan rating arus</li>
    <li>Katup cek anti-bocor pada port udara dan vakum</li>
    <li>Modul khusus tegangan tinggi untuk welding atau servo</li>
    <li>Penyelarasan toleransi kontak saat penyambungan otomatis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>v</sub></em> = gaya angkat vakum teoretis [N]; <em>ΔP</em> = selisih tekanan vakum terhadap atmosfer [kPa]; <em>A<sub>eff</sub></em> = luas efektif bibir mangkuk [m²]; <em>n<sub>cup</sub></em> = jumlah mangkuk; <em>S</em> = faktor keamanan angkat (≥ 2,0 horizontal, ≥ 4,0 vertikal); <em>Q<sub>v</sub></em> = laju hisap bebas [NL/min].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua kebutuhan saluran setiap alat (jumlah pin, arus, tekanan, laju alir udara). 2. Gunakan modul standar yang sama pada master dan seluruh tool plate. 3. Sisakan cadangan 15–20% pin untuk pengembangan masa depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu sel fleksibel mengintegrasikan modul 4 port udara 6 bar (G1/8) dan 12 pin sinyal 24 V DC pada sisi kiri serta kanan tool changer sehingga waktu ganti alat penuh turun dari 15 menit manual menjadi 6 detik otomatis.</p>
  <p><strong>Latihan:</strong> Hitung jumlah minimum port udara dan pin listrik jika satu sel berganti antara gripper pneumatik 2-jari (2 port, 2 sensor) dan gripper vakum (2 port, 1 sakelar vakum, 1 blow-off).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi kabel serat optik kecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 5.A (<em>Prinsip penguncian mekanik dan desain fail-safe pada tool changer</em>) dan memasok parameter masukan untuk Bab 5.C (<em>Interlock keselamatan anti-lepas (unlatch protection)</em>). Rujukan: [S10].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan jumlah mangkuk vakum dari gaya angkat teoretis tanpa menyertakan faktor keamanan beban dinamis (percepatan dan gaya sentrifugal) atau kehilangan vakum akibat permukaan benda bergelombang.</p>

  </details>

  <details>
  <summary><h3>C. Interlock keselamatan anti-lepas (unlatch protection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pelepasan alat secara tidak sengaja saat robot masih berada di udara atau bergerak melintasi sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Logika interlock perangkat keras dan zona ruang rak (docking zone)</li>
    <li>Sinyal hadir-di-rak (tool present) sebelum perintah unlock</li>
    <li>Prosedur pemulihan manual jika pelepasan macet</li>
    <li>Kepatuhan terhadap ISO 10218-2 untuk pegangan beban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>lock</sub></em> = kapasitas gaya kunci mekanik [N]; <em>M<sub>cap</sub></em> = batas momen lentur antarmuka [N·m]; <em>t<sub>swap</sub></em> = waktu siklus pergantian alat [s]; <em>PL<sub>interlock</sub></em> = tingkat kinerja interlock anti-lepas (ISO 13849-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Syaratkan sinyal posisi robot berada di zona rak alat (safe zone). 2. Syaratkan sensor mendeteksi alat sudah duduk di dudukan rak. 3. Gunakan katup bistabil atau pengaman dua langkah untuk perintah unlock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika terjadi perintah unlock keliru saat robot sedang mengangkat benda kerja seberat 8 kg di luar zona rak, katup pengaman memutus udara unlock selama sinyal zona rak tidak aktif sehingga alat tetap terkunci rapat.</p>
  <p><strong>Latihan:</strong> Tuliskan tiga kondisi logika DAN (AND) yang wajib terpenuhi sebelum perintah unlock pada tool changer boleh diaktifkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi sirkuit listrik kategori keselamatan tingkat komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 5.B (<em>Modul utilitas: pneumatik, elektrik, vakum, dan bus komunikasi</em>) dan memasok parameter masukan untuk Bab 5.D (<em>Desain stasiun dok (tool stand) dan strategi tata letak</em>). Rujukan: [S2b] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan katup pelepas <em>tool changer</em> langsung ke DO standar tanpa interlock ganda berbasis sensor kehadiran dok, sehingga berisiko alat terlepas di udara saat robot bergerak.</p>

  </details>

  <details>
  <summary><h3>D. Desain stasiun dok (tool stand) dan strategi tata letak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merencanakan posisi, penutup pelindung debu, dan kemudahan akses perawatan pada rak penyimpanan end-effector.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penutup pelindung pin kontak dari debu dan percikan</li>
    <li>Jarak bebas vertikal dan horizontal untuk lintasan masuk/keluar</li>
    <li>Penempatan di luar jalur kerja utama tetapi tetap dalam jangkauan nyaman</li>
    <li>Identifikasi otomatis ID alat (code pin atau RFID)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>lock</sub></em> = kapasitas gaya kunci mekanik [N]; <em>M<sub>cap</sub></em> = batas momen lentur antarmuka [N·m]; <em>t<sub>swap</sub></em> = waktu siklus pergantian alat [s]; <em>PL<sub>interlock</sub></em> = tingkat kinerja interlock anti-lepas (ISO 13849-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Orientasikan pin dok sejajar dengan lintasan masuk linier robot (pendekatan pelan 50–100 mm/s). 2. Sediakan penutup otomatis untuk melindungi pogo pin pada sel pengelasan atau pemesinan. 3. Gunakan kode identifikasi fisik agar robot tidak mengambil alat yang salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggunaan penutup berpegas pada tool stand menjaga pin sinyal tetap bersih dari debu aluminium sehingga tingkat kegagalan pembacaan sensor turun mendekati nol selama satu tahun operasi.</p>
  <p><strong>Latihan:</strong> Sebutkan dua keuntungan menambahkan kode identifikasi alat (RFID atau biner proximity) pada sel robot yang memiliki empat end-effector berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pondasi beton rak alat.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 5.C (<em>Interlock keselamatan anti-lepas (unlatch protection)</em>) dan memasok parameter masukan untuk Bab 5.E (<em>Analisis waktu tukar alat terhadap fleksibilitas batch</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan katup pelepas <em>tool changer</em> langsung ke DO standar tanpa interlock ganda berbasis sensor kehadiran dok, sehingga berisiko alat terlepas di udara saat robot bergerak.</p>

  </details>

  <details>
  <summary><h3>E. Analisis waktu tukar alat terhadap fleksibilitas batch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung apakah penambahan quick-change ekonomis berdasarkan frekuensi pergantian produk dan pengurangan downtime.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan waktu tukar manual vs otomatis</li>
    <li>Pengaruh ukuran batch terhadap kehilangan produksi</li>
    <li>Biaya tambahan master plate dan tool plate per alat</li>
    <li>Risiko kesalahan manusia saat pergantian manual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Analisis waktu tukar alat terhadap fleksibilitas batch</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 5.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan waktu per shift = N_ganti × (t_manual − t_otomatis). Bandingkan tambahan keluaran tahunan terhadap biaya investasi unit quick-change dan tool stand.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Apabila lini mengganti produk 6 kali per shift (2 shift/hari, 250 hari/tahun) dan quick-change memangkas waktu ganti dari 12 menit menjadi 0,5 menit, pabrik menghemat 34.500 menit (575 jam) per tahun.</p>
  <p><strong>Latihan:</strong> Hitung penghematan jam per tahun jika pergantian alat hanya terjadi 2 kali per minggu selama 50 minggu dengan selisih waktu 10 menit, lalu nilai apakah quick-change otomatis masih mendesak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis perpajakan depresiasi aset.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 5.D (<em>Desain stasiun dok (tool stand) dan strategi tata letak</em>) dan memasok parameter masukan untuk Bab 6.A (<em>Konsep frame basis, flensa, dan Tool Center Point (TCP)</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Analisis waktu tukar alat terhadap fleksibilitas batch</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Tool Center Point (TCP) dan Kalibrasi</h2></summary>

<p><strong>Catatan:</strong> Membahas konsep bingkai koordinat alat, metode kalibrasi 4-titik dan 6-titik, kalibrasi objek kerja, serta pemeliharaan drift TCP di lantai pabrik.</p>

  <details>
  <summary><h3>A. Konsep frame basis, flensa, dan Tool Center Point (TCP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan transformasi bingkai koordinat homogen dari basis robot ke ujung aktif alat sehingga orientasi rotasi berlangsung tepat di ujung alat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan T_base_tcp = T_base_flange · T_flange_tcp</li>
    <li>Kebutuhan definisi translasi (X, Y, Z) dan orientasi (Rx, Ry, Rz)</li>
    <li>Manfaat TCP untuk gerakan reorientasi di sekitar titik kontak</li>
    <li>Perbedaan TCP simetris (obor las/gripper) dan TCP majemuk (multi-alat)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISO 9409-1-D-n-d: <em>D</em> = diameter lingkaran pitch baut [mm]; <em>n</em> = jumlah lubang baut pengikat; <em>d</em> = ukuran ulir metrik baut [mm]; <em>M<sub>t</sub></em> = torsi puncak pada antarmuka flensa [N·m]; <em>F<sub>s</sub></em> = gaya geser radial [N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan titik asal TCP di ujung fisik kerja (ujung kawat las, pusat rahang tertutup, atau muka mangkuk vakum). 2. Uji rotasi Rx/Ry/Rz pada teach pendant; bila TCP benar, ujung fisik tetap diam di titik acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan nilai offset TCP (X = 0, Y = 0, Z = 185,4 mm), memutar alat sebesar 30° di sekeliling sumbu Y membuat ujung kawat las tetap berada di sambungan pelat tanpa mengayun melebar.</p>
  <p><strong>Latihan:</strong> Apa gejala visual yang terlihat di lantai pabrik saat operator memutar orientasi obor las apabila nilai Z pada TCP lebih pendek 25 mm dari panjang fisik aktualnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik kinematika invers redundan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 5.E (<em>Analisis waktu tukar alat terhadap fleksibilitas batch</em>) dan memasok parameter masukan untuk Bab 6.B (<em>Metode kalibrasi TCP 4-titik dan evaluasi error residual</em>). Rujukan: [S8] [S9] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai baut kelas kekuatan rendah (misalnya kelas 8.8 alih-alih 10.9/12.9) atau lupa memasang pin penetap (<em>dowel pin</em>) pada flensa ISO 9409-1 sehingga baut mengalami beban geser langsung dan kendur saat akselerasi puncak.</p>

  </details>

  <details>
  <summary><h3>B. Metode kalibrasi TCP 4-titik dan evaluasi error residual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan prosedur standar menyentuh satu titik acuan tajam dari empat orientasi berbeda untuk menghitung offset translasi TCP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pemilihan jarum acuan yang kaku dan stabil</li>
    <li>Keragaman sudut orientasi antar-4 pendekatan (minimal beda 30°–45°)</li>
    <li>Pembacaan mean error dan max error hasil perhitungan kontroler</li>
    <li>Kriteria penerimaan error sesuai toleransi aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang jarum kalibrasi kaku di meja kerja. 2. Dekatkan ujung alat dari 4 orientasi berbeda (tekan tombol rekam tiap posisi). 3. Periksa error residual pada layar kontroler (lazimnya di bawah 0,5 mm untuk las/penanganan umum, di bawah 0,2 mm untuk presisi tinggi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Empat titik perekaman dengan variasi sudut 40° menghasilkan TCP (X = 12,3 mm, Y = −4,8 mm, Z = 210,6 mm) dan error residual maksimum 0,32 mm sehingga memenuhi syarat aplikasi pengelasan MIG/MAG.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa error residual terlihat kecil semu namun TCP sebenarnya tidak akurat jika keempat orientasi pendekatan hanya berbeda kurang dari 5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi laser tracker 6-DOF internal pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 6.A (<em>Konsep frame basis, flensa, dan Tool Center Point (TCP)</em>) dan memasok parameter masukan untuk Bab 6.C (<em>Metode 6-titik (elongator) untuk penentuan orientasi sumbu alat</em>). Rujukan: [S8] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

  <details>
  <summary><h3>C. Metode 6-titik (elongator) untuk penentuan orientasi sumbu alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi nilai translasi dengan penentuan arah sumbu X dan Z alat menggunakan metode titik asal dan dua titik arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan orientasi sumbu alat menjadi kritis (dispenser, pemotong, spindel)</li>
    <li>Prosedur definisi origin, titik +X, dan titik +Z/bidang XZ</li>
    <li>Dampak kesalahan orientasi terhadap kompensasi sudut lintasan</li>
    <li>Validasi dengan menggerakkan jog linier pada sumbu +Z tool</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Metode 6-titik (elongator) untuk penentuan orientasi sumbu alat</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 6.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan translasi dengan metode 4-titik. 2. Pindahkan ujung alat secara linier sejajar sumbu pemotong/obor ke arah +Z (atau +X) untuk merekam arah sumbu. 3. Uji dengan jog tool +Z; alat harus mundur lurus sepanjang poros fisiknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada spindel pemotong yang dimiringkan 45° terhadap flensa, penetapan orientasi 6-titik memungkinkan program menggeser alat lurus keluar dari lubang tanpa menggores dinding samping benda kerja.</p>
  <p><strong>Latihan:</strong> Mengapa metode 4-titik saja belum memadai ketika Anda ingin memprogram jarak mundur lurus (retract) untuk kepala dispenser bersudut 30°?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi quaternion ke sudut Euler ZYZ secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 6.B (<em>Metode kalibrasi TCP 4-titik dan evaluasi error residual</em>) dan memasok parameter masukan untuk Bab 6.D (<em>Kalibrasi Work Object / User Frame pada jig dan meja kerja</em>). Rujukan: [S8] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Metode 6-titik (elongator) untuk penentuan orientasi sumbu alat</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Kalibrasi Work Object / User Frame pada jig dan meja kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan bingkai koordinat lokal di atas meja atau jig agar seluruh program mudah digeser saat posisi meja berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode 3-titik: origin, arah +X, dan titik bidang XY</li>
    <li>Keuntungan memisahkan koordinat robot dan koordinat jig</li>
    <li>Pemulihan cepat saat jig digeser atau dipindah ke sel kembar</li>
    <li>Pengurangan waktu teach ulang setelah perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sentuh sudut acuan jig (origin O). 2. Geser sepanjang tepi referensi untuk titik X1 (+X). 3. Sentuh satu titik lain di bidang permukaan meja (Y1) untuk mendefinisikan normal bidang XY.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat meja jig palet bergeser 4 mm akibat perbaikan baut jangkar, operator cukup mengajarkan ulang 3 titik Work Object dalam 2 menit dan seluruh 96 titik penempatan kotak otomatis ikut tergeser presisi.</p>
  <p><strong>Latihan:</strong> Jelaskan penghematan waktu pemeliharaan yang diperoleh dari penggunaan User Frame pada sel palletizing dengan empat ukuran palet berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem kalibrasi dinamis berbasis sensor waktu nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 6.C (<em>Metode 6-titik (elongator) untuk penentuan orientasi sumbu alat</em>) dan memasok parameter masukan untuk Bab 6.E (<em>Pemantauan drift TCP dan verifikasi rutin menggunakan blok ukur</em>). Rujukan: [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan drift TCP dan verifikasi rutin menggunakan blok ukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun rutinitas pemeriksaan cepat pasca-tumbukan ringan atau pergantian bahan habis pakai seperti tip obor las.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor kalibrasi TCP otomatis (laser beam fork)</li>
    <li>Pemeriksaan harian dengan blok ukur mekanik</li>
    <li>Tanda fisik keausan mangkuk vakum dan bantalan rahang</li>
    <li>Pencatatan riwayat perubahan TCP dalam log perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan rutinitas verifikasi menyentuh pin acuan setiap awal shift atau setelah ganti kontak tip. 2. Bandingkan selisih terhadap batas toleransi (misalnya 0,5 mm). 3. Apabila melebihi batas, hentikan produksi dan periksa kebengkokan bracket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Stasiun pengelasan otomatis memeriksa posisi ujung kawat setiap 20 siklus menggunakan gerbang laser ganda; selisih sebesar 0,8 mm langsung memicu peringatan benturan gooseneck sebelum menghasilkan cacat las.</p>
  <p><strong>Latihan:</strong> Susun prosedur respons singkat (3 langkah) bagi operator bila pemeriksaan TCP awal shift menunjukkan selisih 1,8 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengelasan ulang atau penggantian gear harmonik sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 6.D (<em>Kalibrasi Work Object / User Frame pada jig dan meja kerja</em>) dan memasok parameter masukan untuk Bab 7.A (<em>Pemetaan amplop kerja (work envelope) dan zona singularitas</em>). Rujukan: [S5] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Tata Letak (Layout) Sel Robot dan Ruang Kerja</h2></summary>

<p><strong>Catatan:</strong> Merancang tata letak sel robot yang efisien, bebas tabrakan, mudah diakses perawatan, dan mematuhi amplop jangkauan aman.</p>

  <details>
  <summary><h3>A. Pemetaan amplop kerja (work envelope) dan zona singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan posisi mesin, konveyor, dan palet di dalam zona jangkauan optimal robot tanpa terjebak pada singularitas pergelangan atau bahu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangkauan maksimum versus jangkauan efektif 30%–85%</li>
    <li>Titik singularitas pergelangan (sumbu 5 mendekati 0°)</li>
    <li>Pembatasan ruang gerak melalui software limit dan mechanical stop</li>
    <li>Dampak ketinggian pedestal terhadap jangkauan lantai dan palet tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pemetaan amplop kerja (work envelope) dan zona singularitas</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 7.A</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar potongan samping dan denah atas amplop kerja dari katalog. 2. Tempatkan titik ambil dan letak jauh dari batas ekstensi penuh (maksimal 85% radius). 3. Verifikasi ketinggian pedestal agar tumpukan palet teratas tercapai dengan sudut siku nyaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengangkat basis robot palletizing dengan pedestal setinggi 600 mm membuat robot dapat menjangkau lapisan ke-8 palet (tinggi 1.850 mm) sambil tetap mengambil kotak dengan lancar dari konveyor setinggi 750 mm.</p>
  <p><strong>Latihan:</strong> Identifikasi dua risiko mekanik dan lintasan apabila titik pengambilan benda kerja diletakkan pada 98% jangkauan maksimum robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan baut angkur beton pedestal.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 6.E (<em>Pemantauan drift TCP dan verifikasi rutin menggunakan blok ukur</em>) dan memasok parameter masukan untuk Bab 7.B (<em>Penempatan periferal: konveyor, jig, rak palet, dan ruang operator</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Pemetaan amplop kerja (work envelope) dan zona singularitas</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>B. Penempatan periferal: konveyor, jig, rak palet, dan ruang operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan urutan tata letak perangkat pendukung agar sudut sapuan putar sumbu 1 (base) seminimal mungkin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut putar kecil untuk memangkas waktu siklus</li>
    <li>Akses ergonomis operator pada area pemuatan manual</li>
    <li>Posisi lemari kontroler, teach pendant, dan kotak utilitas di luar pagar</li>
    <li>Jalur forklift dan perlindungan bollard baja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>conv</sub></em> = kecepatan linier konveyor [m/s]; <em>res<sub>enc</sub></em> = resolusi enkoder [pulsa/mm]; <em>t<sub>sync</sub></em> = jendela waktu sinkronisasi tangkap [s]; <em>N<sub>box</sub></em> = kapasitas tumpukan per palet [unit/palet].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun aliran material berbentuk U atau L di depan robot dengan sudut sapuan kurang dari 120°. 2. Letakkan lemari kontroler menghadap area kerja agar teknisi dapat melihat sel saat melakukan tuning. 3. Pastikan jalur forklift terpisah dengan bollard pengaman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memindahkan posisi palet keluar dari sudut 180° di belakang robot menjadi sudut 90° di samping kanan memangkas waktu transit per siklus sebesar 0,35 s dan menaikkan keluaran harian ribuan unit.</p>
  <p><strong>Latihan:</strong> Rancang denah konseptual berbentuk sketsa deskriptif untuk satu sel pick-and-place yang melayani satu konveyor masuk, satu meja inspeksi visi, dan dua palet keluar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perencanaan sistem ventilasi HVAC pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 7.A (<em>Pemetaan amplop kerja (work envelope) dan zona singularitas</em>) dan memasok parameter masukan untuk Bab 7.C (<em>Akses perawatan, jalur evakuasi, dan ruang pembersihan</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengompensasi jeda latensi kamera/enkoder terhadap kecepatan konveyor saat robot mulai turun menjemput benda kerja bergerak.</p>

  </details>

  <details>
  <summary><h3>C. Akses perawatan, jalur evakuasi, dan ruang pembersihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan teknisi memiliki ruang kerja aman untuk pelumasan, penggantian motor, dan pembersihan lantai sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pintu akses dan jarak bebas lemari kontroler</li>
    <li>Ruang aman berdiri di dalam sel saat mode T1 (teach)</li>
    <li>Pencegahan jebakan terjepit (pinch/crush hazard) antara robot dan dinding</li>
    <li>Pencahayaan dalam sel dan drainase area basah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Akses perawatan, jalur evakuasi, dan ruang pembersihan</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 7.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan jarak minimal 500 mm antara bodi luar robot yang berputar dan pagar tetap untuk mencegah bahaya terjepit tubuh menurut ISO 10218-2. 2. Sediakan bukaan pintu pemeliharaan di belakang robot agar penggantian kabel basis mudah dilakukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pagar pengaman yang diperlebar 300 mm di sisi belakang sel menghilangkan titik jepit antara counterweight robot dan kisi baja sekaligus memungkinkan teknisi masuk membawa troli perkakas.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga titik yang wajib diperiksa terhadap bahaya terjepit saat meninjau model CAD 3D tata letak sel robot sebelum produksi pagar dimulai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan pencahayaan arsitektural ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 7.B (<em>Penempatan periferal: konveyor, jig, rak palet, dan ruang operator</em>) dan memasok parameter masukan untuk Bab 7.D (<em>Sel robot tunggal versus sel ganda atau kooperatif</em>). Rujukan: [S2b].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Akses perawatan, jalur evakuasi, dan ruang pembersihan</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Sel robot tunggal versus sel ganda atau kooperatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah produksi membutuhkan satu robot besar, dua robot bekerja bergantian, atau meja putar (index table).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meja putar 2-stasiun untuk menghilangkan waktu tunggu operator</li>
    <li>Dua robot dalam satu ruang kerja dengan zone interlocking</li>
    <li>Pengurangan footprint lantai dan biaya sistem pengaman bersama</li>
    <li>Trade-off redundansi saat satu robot berhenti perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sel robot tunggal versus sel ganda atau kooperatif</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 7.D</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu siklus robot dengan waktu muat/bongkar manual. 2. Bila waktu tunggu tinggi, tambahkan meja putar atau dual-zone sehingga satu sisi dikerjakan robot sementara sisi lain dimuat operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel las dengan waktu las 45 s dan waktu pasang jig manual 25 s, meja putar 2-stasiun menyembunyikan seluruh waktu pasang jig sehingga efisiensi pemanfaatan robot naik dari 64% menjadi mendekati 95%.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko tabrakan dan kebutuhan zona interlocking ketika dua robot berbagi satu meja benda kerja yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma perencanaan gerak multi-robot.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 7.C (<em>Akses perawatan, jalur evakuasi, dan ruang pembersihan</em>) dan memasok parameter masukan untuk Bab 7.E (<em>Penempatan stasiun luar sel dan konektivitas utilitas pabrik</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Sel robot tunggal versus sel ganda atau kooperatif</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan stasiun luar sel dan konektivitas utilitas pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merencanakan titik suplai listrik 3-fasa, udara terkompresi, jaringan pabrik, serta pembuangan asap atau debu di sekitar sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas daya puncak dan grounding khusus kontroler</li>
    <li>Filter-regulator-lubricator (FRL) dan tekanan udara stabil</li>
    <li>Titik drop jaringan Ethernet pabrik</li>
    <li>Pipa hisap asap las dan penahan kebocoran pelumas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>R<sub>bend</sub></em> = radius lengkung minimum kabel fleksibel [mm]; <em>I<sub>rated</sub></em> = arus kerja kontinu [A]; <em>p<sub>air</sub></em> = tekanan udara kering [bar]; <em>N<sub>cycle</sub></em> = umur lentur teruji [juta siklus].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan unit FRL utama di luar pagar agar pembacaan manometer dan penyetelan aman tanpa masuk ke sel. 2. Beri jalur kabel overhead atau parit lantai tertutup agar tidak terlindas forklift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memasang unit FRL dengan katup pengunci (lockout/tagout) tepat di samping pintu akses sel memastikan teknisi dapat membuang tekanan udara sisa sebelum membuka pelindung sel.</p>
  <p><strong>Latihan:</strong> Tuliskan empat data utilitas utama yang wajib diserahkan integrator sel kepada tim fasilitas pabrik sebelum instalasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain sistem pipa kompresor induk.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 7.D (<em>Sel robot tunggal versus sel ganda atau kooperatif</em>) dan memasok parameter masukan untuk Bab 8.A (<em>Penilaian risiko sel robot berdasarkan ISO 10218-2</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel sinyal 24 VDC dan selang daya servo terlalu kencang tanpa kelonggaran gerak sumbu-5/6 sehingga konduktor patah akibat kelelahan lentur dalam beberapa bulan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sistem Pengaman Sel (Guarding) dan Jarak Aman ISO 13855</h2></summary>

<p><strong>Catatan:</strong> Membahas analisis risiko sel robot, pagar fisik, tirai cahaya, pemindai laser area, jarak aman minimum, dan tingkat kinerja keselamatan PL.</p>

  <details>
  <summary><h3>A. Penilaian risiko sel robot berdasarkan ISO 10218-2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya mekanik, elektrik, dan proses di setiap fase hidup sel (instalasi, teach, produksi, perawatan) sebelum memilih pengaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah identifikasi bahaya, estimasi risiko, dan reduksi risiko</li>
    <li>Hirarki pengamanan: desain aman inheren, pelindung, dan prosedur</li>
    <li>Bahaya khusus selama mode teach-in dan pemulihan macet</li>
    <li>Dokumentasi penilaian risiko sebagai syarat serah terima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>PL</em> = <em>Performance Level</em> (a–e, ISO 13849-1:2023); <em>MTTF<sub>d</sub></em> = waktu rata-rata ke kegagalan berbahaya [tahun]; <em>DC</em> = cakupan diagnostik [%]; <em>CCF</em> = kegagalan penyebab bersama (skor ≥ 65); <em>P<sub>limit</sub></em> = batas gaya/tekanan kontak kolaboratif (ISO/TS 15066).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua tugas operator di sekitar sel. 2. Nilai tingkat keparahan (S), frekuensi paparan (F), dan kemungkinan menghindar (P). 3. Terapkan pengurangan risiko hingga seluruh bahaya kritis berada pada level dapat diterima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Tugas pengosongan kardus tersangkut di dekat konveyor masuk diklasifikasikan sebagai risiko tinggi sehingga wajib dilengkapi pintu interlock berkategori PL d serta sakelar penahan (three-position enabling device) saat mode manual.</p>
  <p><strong>Latihan:</strong> Identifikasi dua bahaya yang muncul secara khusus pada saat perawatan ketika operator berada di dalam sel yang masih bertegangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi hukum K3 lintas negara.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 7.E (<em>Penempatan stasiun luar sel dan konektivitas utilitas pabrik</em>) dan memasok parameter masukan untuk Bab 8.B (<em>Pagar fisik, kunci pintu interlock, dan perimeter sel</em>). Rujukan: [S2b] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Penilaian risiko sel robot berdasarkan ISO 10218-2</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>B. Pagar fisik, kunci pintu interlock, dan perimeter sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tinggi pagar, ukuran bukaan kisi, dan jenis sakelar interlock pintu agar bagian tubuh tidak mencapai zona bahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan jarak pagar dan ukuran celah kisi</li>
    <li>Sakelar pintu mekanis versus magnetik berkode (RFID)</li>
    <li>Kunci pengaman dengan penundaan buka (guard locking)</li>
    <li>Tinggi pagar standar 1,8–2,0 m dan jarak celah bawah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>PL</em> = <em>Performance Level</em> (a–e, ISO 13849-1:2023); <em>MTTF<sub>d</sub></em> = waktu rata-rata ke kegagalan berbahaya [tahun]; <em>DC</em> = cakupan diagnostik [%]; <em>CCF</em> = kegagalan penyebab bersama (skor ≥ 65); <em>P<sub>limit</sub></em> = batas gaya/tekanan kontak kolaboratif (ISO/TS 15066).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi celah kisi pagar tidak memungkinkan tangan menembus ke jarak jangkauan berbahaya. 2. Gunakan guard locking apabila waktu henti robot melebihi 1–2 s atau jika alat masih berputar (spindel).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel spindel deburring yang masih berputar 4 s setelah listrik diputus, pintu akses dilengkapi guard locking sehingga pintu baru terbuka setelah sensor putaran berhenti mengirim sinyal aman.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa sakelar pintu RFID berkode lebih sulit dimanipulasi (bypass) dibanding sakelar limit lidah mekanis biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban angin pada pagar luar ruangan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 8.A (<em>Penilaian risiko sel robot berdasarkan ISO 10218-2</em>) dan memasok parameter masukan untuk Bab 8.C (<em>Tirai cahaya (light curtain) dan pemindai laser area</em>). Rujukan: [S2b] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan syarat <em>Performance Level</em> (misalnya memasang komponen PL c pada fungsi yang wajib PL d) tanpa verifikasi perhitungan SISTEMA atau validasi jarak henti aktual.</p>

  </details>

  <details>
  <summary><h3>C. Tirai cahaya (light curtain) dan pemindai laser area</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pelindung optik non-fisik untuk area bongkar-muat manual agar produksi tetap ergonomis dan aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resolusi jari (14 mm), tangan (30 mm), dan tubuh</li>
    <li>Mode muting terkontrol untuk lewatnya palet di konveyor</li>
    <li>Pemindai laser area untuk zona peringatan dan zona henti</li>
    <li>Integrasi reset eksternal di luar zona berbahaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>S</em> = jarak aman minimum perangkat pengaman [mm]; <em>K</em> = kecepatan pendekatan tubuh manusia (2.000 mm/s awal, atau 1.600 mm/s bila <em>S</em> &gt; 500 mm); <em>T</em> = waktu henti total sistem [s]; <em>C</em> = jarak intrusi tambahan [mm]; <em>d</em> = resolusi deteksi [mm].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih resolusi sesuai bagian tubuh yang berpotensi masuk. 2. Pastikan operator tidak bisa berdiri di antara tirai cahaya dan robot tanpa terdeteksi. 3. Pasang tombol reset di luar pagar dengan pandangan penuh ke seluruh isi sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Stasiun konveyor palet masuk dilengkapi tirai cahaya berpasangan dengan dua pasang sensor muting bersilangan sehingga hanya palet persegi berkecepatan konveyor yang diizinkan melintas tanpa memicu stop sel.</p>
  <p><strong>Latihan:</strong> Sebutkan dua perbedaan operasional antara zona peringatan (warning zone) dan zona pengaman (protective zone) pada pemindai laser area.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain elektronik dioda pemancar inframerah internal.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 8.B (<em>Pagar fisik, kunci pintu interlock, dan perimeter sel</em>) dan memasok parameter masukan untuk Bab 8.D (<em>Perhitungan jarak aman minimum menurut ISO 13855</em>). Rujukan: [S6b] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta kecepatan <em>K</em> = 1.600 mm/s secara langsung tanpa memeriksa terlebih dahulu hasil <em>K</em> = 2.000 mm/s, atau lupa menambahkan waktu respons katup rem dan PLC keselamatan ke dalam <em>T</em>.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan jarak aman minimum menurut ISO 13855</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak pemasangan minimum tirai cahaya atau scanner agar robot telah berhenti penuh sebelum operator menjangkau titik bahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum S = K · T + C</li>
    <li>Kecepatan pendekatan tubuh K = 1.600 mm/s atau 2.000 mm/s</li>
    <li>Waktu henti total T = t_sensor + t_logika + t_henti_robot</li>
    <li>Jarak intrusi C berdasarkan resolusi tirai cahaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>S</em> = jarak aman minimum perangkat pengaman [mm]; <em>K</em> = kecepatan pendekatan tubuh manusia (2.000 mm/s awal, atau 1.600 mm/s bila <em>S</em> &gt; 500 mm); <em>T</em> = waktu henti total sistem [s]; <em>C</em> = jarak intrusi tambahan [mm]; <em>d</em> = resolusi deteksi [mm].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S = K · T + C. Hitung awal dengan K = 2.000 mm/s; apabila hasil S melebihi 500 mm, hitung ulang menggunakan K = 1.600 mm/s (nilai minimum akhir S tetap 500 mm), dengan C = 8 · (d − 14) mm untuk resolusi d = 14–40 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan waktu respons tirai cahaya 20 ms, relay keselamatan 30 ms, waktu henti penuh robot 190 ms (total T = 0,240 s), dan resolusi tirai d = 30 mm (C = 8 × (30 − 14) = 128 mm): S = 1.600 × 0,240 + 128 = 512,0 mm.</p>
  <p><strong>Latihan:</strong> Hitung jarak aman S apabila waktu henti penuh robot meningkat menjadi 280 ms karena beban payload lebih berat, sedangkan resolusi tirai cahaya tetap 30 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel jarak melangkahi pagar horizontal pada ISO 13857 secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 8.C (<em>Tirai cahaya (light curtain) dan pemindai laser area</em>) dan memasok parameter masukan untuk Bab 8.E (<em>Performance Level (PL) ISO 13849-1 dan konsep robot kolaboratif (ISO/TS 15066)</em>). Rujukan: [S6b].</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta kecepatan <em>K</em> = 1.600 mm/s secara langsung tanpa memeriksa terlebih dahulu hasil <em>K</em> = 2.000 mm/s, atau lupa menambahkan waktu respons katup rem dan PLC keselamatan ke dalam <em>T</em>.</p>

  </details>

  <details>
  <summary><h3>E. Performance Level (PL) ISO 13849-1 dan konsep robot kolaboratif (ISO/TS 15066)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan target tingkat keandalan fungsi keselamatan (PL d / Cat 3) serta membedakan pengamanan sel berpagar dari operasi kolaboratif tanpa pagar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian PL a hingga PL e dan arsitektur kanal ganda (Cat 3)</li>
    <li>Persyaratan E-Stop dan enabling device 3-posisi</li>
    <li>Empat mode operasi kolaboratif pada ISO/TS 15066</li>
    <li>Batas gaya dan tekanan kontak pada Power and Force Limiting (PFL)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>PL</em> = <em>Performance Level</em> (a–e, ISO 13849-1:2023); <em>MTTF<sub>d</sub></em> = waktu rata-rata ke kegagalan berbahaya [tahun]; <em>DC</em> = cakupan diagnostik [%]; <em>CCF</em> = kegagalan penyebab bersama (skor ≥ 65); <em>P<sub>limit</sub></em> = batas gaya/tekanan kontak kolaboratif (ISO/TS 15066).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan PLr dari penilaian risiko (sel robot industri lazimnya membutuhkan PL d Cat 3 untuk interlock dan E-Stop). 2. Jika memilih mode kolaboratif tanpa pagar, pastikan kecepatan, massa efektif, dan bentuk ujung alat telah diuji sesuai batas gaya/tekanan ISO/TS 15066.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menempelkan ujung tajam seperti pisau atau obor las ke robot kolaboratif otomatis membatalkan keamanan tanpa pagar sehingga sel tetap memerlukan pagar pengaman atau pengurangan kecepatan berbasis jarak (SSM).</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa penggunaan istilah 'cobot' tidak serta-merta membebaskan integrator dari kewajiban melakukan penilaian risiko sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkodean keselamatan jaringan PROFIsafe atau CIP Safety.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 8.D (<em>Perhitungan jarak aman minimum menurut ISO 13855</em>) dan memasok parameter masukan untuk Bab 8.F (<em>Zona keselamatan dinamis (Speed and Separation Monitoring / SSM)</em>). Rujukan: [S1b] [S3] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan syarat <em>Performance Level</em> (misalnya memasang komponen PL c pada fungsi yang wajib PL d) tanpa verifikasi perhitungan SISTEMA atau validasi jarak henti aktual.</p>

  </details>

  <details>
  <summary><h3>F. Zona keselamatan dinamis (Speed and Separation Monitoring / SSM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip perlambatan otomatis kecepatan robot berdasarkan jarak aktual operator yang terpantau pemindai laser area tanpa harus selalu menghentikan sel secara penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian zona hijau (kecepatan penuh), zona kuning (kecepatan aman berkurang), dan zona merah (henti aman); perhitungan jarak pemisahan pelindung Sp(t).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SSM (Speed and Separation Monitoring); Sp(t) jarak pemisahan pelindung minimum; v_h kecepatan pendekatan manusia (m/s); T_r waktu reaksi sistem; T_s waktu berhenti robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu henti robot pada dua tingkat kecepatan (100% dan 30%). 2. Petakan zona peringatan kuning yang menurunkan kecepatan secara terkendali sebelum operator sempat mencapai zona merah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan menurunkan kecepatan robot ke 25% saat operator melangkah di jarak 1,8 m (zona kuning), laju produksi turun sementara namun sel terhindar dari siklus stop-start penuh ketika operator hanya berjalan melintasi lorong.</p>
  <p><strong>Latihan:</strong> Sebutkan satu keuntungan produktivitas dan satu tantangan pemeliharaan dari penerapan SSM menggunakan pemindai laser lantai dibanding pagar baja permanen.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual operasi SSM; perhitungan lengkap jarak berhenti adaptif merujuk pada ISO/TS 15066:2016 dan ISO 10218-2:2025.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan jarak aman statis ISO 13855 pada Bab 8.D dengan pengamanan fleksibel robot kolaboratif pada Bab 8.E. Rujukan: [S3] Bagian 5.5; [S2b] Klausul 5.10.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan pemindai laser lantai terlalu rendah atau dekat debu/serpihan logam sehingga pantulan palsu terus-menerus memicu perlambatan yang tidak perlu dan menggoda operator mematikan sensor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Antarmuka Sinyal Sel ke PLC dan Konveyor</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan peta sinyal digital, handshake otomatis, pengawasan zona tabrakan, serta sinkronisasi konveyor pada batas antarmuka robot dan PLC.</p>

  <details>
  <summary><h3>A. Batas tanggung jawab sinyal antara pengontrol robot dan PLC lini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel antarmuka I/O bersih yang memisahkan tugas kendali gerak robot dari kendali logika lini pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal kendali status (Ready, Running, Fault, Home)</li>
    <li>Sinyal siklus operasi (Start, Cycle Complete, Part Present)</li>
    <li>Sinyal keselamatan terpisah dari sinyal proses biasa</li>
    <li>Prinsip dokumentasi ICD (Interface Control Document)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>scan</sub></em> = waktu pindai siklus PLC [ms]; <em>t<sub>lat</sub></em> = latensi komunikasi <em>fieldbus</em> [ms]; <em>DI/DO</em> = sinyal digital masuk/keluar 24 VDC; <em>watchdog</em> = penghitung detak pengawas koneksi aktif [ms].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat dokumen ICD berisi nama sinyal, arah (Robot→PLC atau PLC→Robot), tipe (DO/DI/bit fieldbus), tegangan, dan kondisi fail-safe. 2. Sepakati nilai logika aktif-tinggi atau aktif-rendah sejak awal desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dokumen ICD menetapkan 16 bit input dan 16 bit output dari robot ke PLC melalui fieldbus sehingga tim robot dan tim PLC dapat menguji program masing-masing secara paralel dengan simulasi bit sebelum penyatuan di lokasi.</p>
  <p><strong>Latihan:</strong> Kelompokkan enam sinyal berikut ke dalam arah Robot→PLC atau PLC→Robot: Home_Position, Part_Ready_Conveyor, Gripper_Alarm, Request_Cycle_Start, Safety_Door_Closed, dan EStop_Active_Robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan rutin PLC atau konfigurasi HMI/SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 8.F (<em>Zona keselamatan dinamis (Speed and Separation Monitoring / SSM)</em>) dan memasok parameter masukan untuk Bab 9.B (<em>Protokol handshake digital untuk pengambilan dan peletakan aman</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme <em>watchdog</em> dan status <em>handshake</em> saat terjadi gangguan jaringan sehingga robot terus melanjutkan gerakan terakhir tanpa menunggu izin ulang dari PLC sel.</p>

  </details>

  <details>
  <summary><h3>B. Protokol handshake digital untuk pengambilan dan peletakan aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang urutan sinyal jabat tangan (handshake) agar robot tidak masuk ke konveyor atau mesin saat benda kerja belum terkunci stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan Request → Acknowledge → Complete → Clear</li>
    <li>Penggunaan bit detak jantung (heartbeat) untuk deteksi putus komunikasi</li>
    <li>Time-out kesalahan jika konfirmasi tidak diterima tepat waktu</li>
    <li>Pencegahan pemicuan ganda saat sinyal masih tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>scan</sub></em> = waktu pindai siklus PLC [ms]; <em>t<sub>lat</sub></em> = latensi komunikasi <em>fieldbus</em> [ms]; <em>DI/DO</em> = sinyal digital masuk/keluar 24 VDC; <em>watchdog</em> = penghitung detak pengawas koneksi aktif [ms].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mesin/konveyor mengirim Part_Ready = 1. 2. Robot masuk, menjepit, lalu mengirim Entry_Clear = 1 setelah keluar. 3. Mesin baru boleh menggeser konveyor atau menutup pintu saat Entry_Clear = 1 aktif kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan bit heartbeat yang berkedip setiap 0,5 s, pengontrol robot segera menghentikan siklus secara terkendali bila kabel jaringan terputus lebih dari 2,0 s sehingga menghindari pengambilan di udara kosong.</p>
  <p><strong>Latihan:</strong> Gambar atau tuliskan secara berurutan lima langkah handshake antara robot pemuat dan pintu otomatis mesin CNC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi switch jaringan EtherNet/IP atau PROFINET.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 9.A (<em>Batas tanggung jawab sinyal antara pengontrol robot dan PLC lini</em>) dan memasok parameter masukan untuk Bab 9.C (<em>Interlocking zona ruang bersama (interference zone)</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme <em>watchdog</em> dan status <em>handshake</em> saat terjadi gangguan jaringan sehingga robot terus melanjutkan gerakan terakhir tanpa menunggu izin ulang dari PLC sel.</p>

  </details>

  <details>
  <summary><h3>C. Interlocking zona ruang bersama (interference zone)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah dua robot atau robot dan meja gerak saling bertabrakan ketika menggunakan ruang fisik yang saling tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kubus zona interferensi di pengontrol robot</li>
    <li>Prioritas masuk pertama (mutex) melalui sinyal izin</li>
    <li>Pengawasan posisi aman berbasis perangkat keras vs perangkat lunak</li>
    <li>Prosedur pelepasan kunci zona saat terjadi alarm di tengah zona</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Interlocking zona ruang bersama (interference zone)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 9.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas XYZ kubus tumpang tindih dengan margin minimal 50 mm. 2. Sebelum masuk, robot meminta izin (Zone_Req) dan menunggu sinyal aman dari perangkat lain. 3. Segera lepas izin saat keluar penuh dari batas kubus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua robot pengemas yang menjangkau palet tengah bergantian memakai satu sinyal interlock zona: Robot A tidak dapat memasukinya sebelum sinyal Zone_Clear dari Robot B menyala aktif.</p>
  <p><strong>Latihan:</strong> Jelaskan bahaya yang timbul apabila salah satu robot dipindahkan ke mode manual dan digerakkan keluar zona tanpa memperbarui status sinyal interlock.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain PLC keselamatan dual-channel.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 9.B (<em>Protokol handshake digital untuk pengambilan dan peletakan aman</em>) dan memasok parameter masukan untuk Bab 9.D (<em>Sinkronisasi konveyor: indexed stop versus conveyor tracking</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Interlocking zona ruang bersama (interference zone)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Sinkronisasi konveyor: indexed stop versus conveyor tracking</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi dan kompleksitas antara penghentian benda di stopper fisik dan pelacakan benda bergerak dengan encoder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi stopper mekanik dan waktu tunggu pengindeksan</li>
    <li>Encoder kuadratur pada poros konveyor untuk conveyor tracking</li>
    <li>Batas kecepatan sabuk dan jendela tangkap (tracking window)</li>
    <li>Kalibrasi arah dan skala pulsa/mm encoder</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>conv</sub></em> = kecepatan linier konveyor [m/s]; <em>res<sub>enc</sub></em> = resolusi enkoder [pulsa/mm]; <em>t<sub>sync</sub></em> = jendela waktu sinkronisasi tangkap [s]; <em>N<sub>box</sub></em> = kapasitas tumpukan per palet [unit/palet].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah waktu siklus mengizinkan stopper berhenti sejenak. 2. Untuk konveyor bergerak kontinu, pasang encoder pada roller bebas selip dan hitung resolusi pulsa per milimeter. 3. Tetapkan garis start, antre, dan abort window.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk produksi 30 unit/menit (2,0 s/unit), stopper pengindeks pneumatik jauh lebih murah dan andal, sedangkan pada penyortiran 110 unit/menit diperlukan conveyor tracking terhubung ke encoder 1.000 PPR.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga faktor mekanik yang dapat menyebabkan error posisi pengambilan saat menggunakan conveyor tracking meskipun nilai kalibrasi encoder sudah benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkabelan inverter motor konveyor.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 9.C (<em>Interlocking zona ruang bersama (interference zone)</em>) dan memasok parameter masukan untuk Bab 9.E (<em>Penanganan alarm, restart, dan pemulihan produksi (recovery)</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengompensasi jeda latensi kamera/enkoder terhadap kecepatan konveyor saat robot mulai turun menjemput benda kerja bergerak.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan alarm, restart, dan pemulihan produksi (recovery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan transisi mode otomatis, jeda siklus, dan urutan kembali ke posisi awal (safe homing) setelah gangguan sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pause/cycle stop versus E-Stop darurat</li>
    <li>Syarat pemulihan aman sebelum mode auto dilanjutkan</li>
    <li>Pemilihan strategi homing berbasis jalur balik terverifikasi</li>
    <li>Pencatatan kode alarm dan reset tunggal oleh operator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Penanganan alarm, restart, dan pemulihan produksi (recovery)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 9.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan alarm ringan (tunggu benda kerja) dan alarm kritis (pintu terbuka/tumbukan). 2. Setelah gangguan teratasi, wajibkan konfirmasi visual sel kosong sebelum reset. 3. Pastikan robot kembali ke posisi Home melalui lintasan naik bebas tabrakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika terjadi E-Stop di dalam rongga mesin CNC, tombol Auto-Home dinonaktifkan untuk mencegah lengan menghantam rahang chuck; teknisi wajib menarik lengan lurus keluar pada mode manual terlebih dahulu.</p>
  <p><strong>Latihan:</strong> Uraikan mengapa tombol Auto-Reset tidak boleh langsung menjalankan gerakan linier lurus menuju posisi Home dari sembarang titik di dalam sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arsitektur basis data logging SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 9.D (<em>Sinkronisasi konveyor: indexed stop versus conveyor tracking</em>) dan memasok parameter masukan untuk Bab 10.A (<em>Arsitektur alur kerja OLP dari model CAD ke program robot</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Penanganan alarm, restart, dan pemulihan produksi (recovery)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemrograman Luring (Offline Programming / OLP) dan Simulasi</h2></summary>

<p><strong>Catatan:</strong> Membahas alur kerja RoboDK dan simulator vendor, pemodelan digital twin sel, deteksi tabrakan, validasi waktu siklus, serta ekspor pasca-prosesor.</p>

  <details>
  <summary><h3>A. Arsitektur alur kerja OLP dari model CAD ke program robot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan tahapan mengubah model CAD 3D sel dan benda kerja menjadi kode robot siap jalan tanpa menghentikan lini produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Impor berkas STEP/IGES sel, jig, dan end-effector</li>
    <li>Pemilihan model robot akurat dari pustaka simulator</li>
    <li>Penyusunan target lintasan, kecepatan, dan jenis gerak</li>
    <li>Ekspor kode spesifik vendor melalui post-processor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Impor model CAD dalam satuan milimeter dengan titik asal jelas. 2. Definisikan frame meja, jig, dan TCP tepat sesuai data mekanik. 3. Simulasikan seluruh urutan siklus lalu jalankan post-processor vendor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan menyiapkan seluruh lintasan pengelasan 120 titik pada RoboDK saat sel masih dirakit secara mekanik, waktu commissioning di lantai pabrik berkurang dari 10 hari menjadi 2,5 hari.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga jenis berkas CAD/informasi teknis yang wajib tersedia sebelum memulai simulasi OLP sebuah sel baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan parametrik CAD mekanik tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 9.E (<em>Penanganan alarm, restart, dan pemulihan produksi (recovery)</em>) dan memasok parameter masukan untuk Bab 10.B (<em>Perbandingan RoboDK versus simulator resmi vendor</em>). Rujukan: [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan RoboDK versus simulator resmi vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai platform netral lintas merek (RoboDK) dan kapan wajib memakai simulator asli pabrikan (RobotStudio, RoboGuide, MotoSim).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan multivendor dan kemudahan otomasi Python API di RoboDK</li>
    <li>Keakuratan emulator pengontrol asli pada simulator vendor</li>
    <li>Perbedaan perhitungan waktu siklus (perkiraan vs virtual controller)</li>
    <li>Penggunaan gabungan untuk studi konsep lalu verifikasi akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Perbandingan RoboDK versus simulator resmi vendor</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 10.B</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan simulator multivendor untuk studi tata letak awal atau pabrik yang memakai banyak merek robot. 2. Gunakan simulator resmi vendor untuk validasi akhir waktu siklus eksak, konfigurasi keselamatan, dan uji logika I/O pengontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Selisih estimasi waktu siklus pada simulator kinematik murni dapat mencapai ±10–15%, sedangkan emulator virtual controller pabrikan biasanya akurat hingga dalam rentang ±2–3% dari mesin nyata.</p>
  <p><strong>Latihan:</strong> Tentukan pilihan simulator yang paling tepat untuk dua proyek: pabrik dengan 5 merek robot berbeda yang membuat jalur pemotongan baru, serta proyek optimasi siklus 0,1 s pada satu robot merek tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lisensi komersial atau perbandingan harga langganan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 10.A (<em>Arsitektur alur kerja OLP dari model CAD ke program robot</em>) dan memasok parameter masukan untuk Bab 10.C (<em>Deteksi tabrakan, batas sendi, dan pencegahan singularitas di simulasi</em>). Rujukan: [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Perbandingan RoboDK versus simulator resmi vendor</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>C. Deteksi tabrakan, batas sendi, dan pencegahan singularitas di simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai alat uji simulasi untuk menangkap kesalahan lintasan, jepitan kabel, dan lonjakan kecepatan sendi sebelum program dikirim ke pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan peta pasangan pemeriksaan tabrakan (collision matrix)</li>
    <li>Deteksi mendekati batas sudut sendi sumbu 4 dan 6</li>
    <li>Peringatan singularitas pergelangan saat gerak linier</li>
    <li>Pengujian lintasan mundur dan ganti alat otomatis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan deteksi tabrakan antara lengan, alat, benda kerja, jig, dan pagar. 2. Periksa grafik sudut sendi; beri margin minimal 5°–10° dari batas fisik. 3. Ganti gerakan linier melintasi singularitas menjadi gerakan sendi (MoveJ) di ruang bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Simulasi mengungkap bahwa saat mengambil kotak di sudut terjauh palet, sumbu 5 mendekati 0,8° sehingga memicu lonjakan kecepatan putar sumbu 4 dan 6; memutar orientasi gripper 15° melenyapkan masalah singularitas tersebut.</p>
  <p><strong>Latihan:</strong> Jelaskan perbedaan antara kesalahan batas jangkauan (out of reach) dan kesalahan singularitas pergelangan ketika keduanya terjadi di ruang simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pembentuk lintasan optimal RRT*.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 10.B (<em>Perbandingan RoboDK versus simulator resmi vendor</em>) dan memasok parameter masukan untuk Bab 10.D (<em>Validasi akurasi OLP terhadap dunia nyata dan kalibrasi stasiun</em>). Rujukan: [S9] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

  <details>
  <summary><h3>D. Validasi akurasi OLP terhadap dunia nyata dan kalibrasi stasiun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjembatani selisih antara model CAD ideal dan posisi fisik sesungguhnya di lantai pabrik menggunakan kalibrasi frame dan TCP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber utama perbedaan: posisi meja, toleransi jig, dan defleksi robot</li>
    <li>Penyesuaian Work Object di tempat sebelum menjalankan kecepatan penuh</li>
    <li>Uji jalan lambat (dry run 10%–25%) sambil siap menekan E-Stop</li>
    <li>Pembaruan balik koordinat dunia nyata ke berkas simulasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>RP</em> = keterulangan posisi (<em>pose repeatability</em>) [mm]; <em>AP</em> = akurasi posisi (<em>pose accuracy</em>) [mm]; <em>l̄</em> = rata-rata deviasi jarak terhadap titik centroid [mm]; <em>S<sub>l</sub></em> = simpangan baku jarak uji [mm] untuk <em>N</em> = 30 siklus menurut ISO 9283:1998.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan TCP fisik dan CAD bernilai identik. 2. Kalibrasi ulang posisi jig fisik memakai 3-titik di lokasi. 3. Jalankan uji langkah-demi-langkah (step mode) pada kecepatan 10% untuk memverifikasi celah tabrakan nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pergeseran sudut meja kerja sebesar 1,2° yang tak terlihat mata dapat menyebabkan selisih posisi 16 mm di jarak 800 mm; pembaruan 3-titik User Frame menghilangkan seluruh deviasi tersebut tanpa mengubah ratusan titik target.</p>
  <p><strong>Latihan:</strong> Susun prosedur uji aman 4 langkah saat pertama kali memuat program hasil OLP ke dalam pengontrol robot nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi kesalahan termal sendi robot secara otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 10.C (<em>Deteksi tabrakan, batas sendi, dan pencegahan singularitas di simulasi</em>) dan memasok parameter masukan untuk Bab 10.E (<em>Manajemen versi program dan post-processor</em>). Rujukan: [S5] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka keterulangan (<em>repeatability</em>) pada lembar data sama dengan akurasi absolut saat pemrograman luring (<em>offline programming</em>), sehingga posisi jig meleset beberapa milimeter tanpa kalibrasi lapangan.</p>

  </details>

  <details>
  <summary><h3>E. Manajemen versi program dan post-processor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar kode robot hasil ekspor simulator tidak tertimpa secara keliru oleh revisi cepat di lantai pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penamaan program dan tanggal cadangan (backup)</li>
    <li>Pengecekan unit kecepatan, zona blending (cnt/zone), dan nama tool</li>
    <li>Risiko penyuntingan langsung di teach pendant tanpa sinkronisasi</li>
    <li>Pengarsipan cadangan lengkap pengontrol sebelum perubahan besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Manajemen versi program dan post-processor</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 10.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan salinan cadangan pengontrol sebelum mengunggah revisi baru. 2. Standarkan penamaan berbasis revisi dan nomor komponen. 3. Catat setiap perubahan offset atau kecepatan pada log sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggunaan satu berkas post-processor terstandar memastikan setiap ekspor RoboDK otomatis memasukkan deklarasi nomor TCP, zona blending halus, dan baris pemanggilan interlock yang benar ke dalam program.</p>
  <p><strong>Latihan:</strong> Mengapa modifikasi langsung satu baris kecepatan di teach pendant wajib dicatat dan disinkronkan kembali ke model simulasi induk?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alur CI/CD perangkat lunak enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 10.D (<em>Validasi akurasi OLP terhadap dunia nyata dan kalibrasi stasiun</em>) dan memasok parameter masukan untuk Bab 11.A (<em>Gerak titik-ke-titik (MoveJ / PTP) versus gerak linier (MoveL)</em>). Rujukan: [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Manajemen versi program dan post-processor</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Optimasi Gerak — PTP, Linier, Sirkular, dan Blending</h2></summary>

<p><strong>Catatan:</strong> Membahas pemilihan jenis interpolasi gerak, radius blending sudut, kecepatan dan akselerasi, serta dampaknya pada umur mekanik dan waktu siklus.</p>

  <details>
  <summary><h3>A. Gerak titik-ke-titik (MoveJ / PTP) versus gerak linier (MoveL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis interpolasi yang tepat antara perpindahan cepat bebas dan lintasan lurus presisi di dekat benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik kecepatan sendi maksimum pada MoveJ</li>
    <li>Lintasan lurus terkendali pada MoveL dan batas singularitas</li>
    <li>Penggunaan MoveJ untuk transit jauh di udara bebas</li>
    <li>Penggunaan MoveL untuk masuk/keluar jig dan proses garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Gerak titik-ke-titik (MoveJ / PTP) versus gerak linier (MoveL)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 11.A</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan MoveJ pada ruang terbuka antar-stasiun untuk memangkas waktu transit dan menghindari singularitas. 2. Gunakan MoveL hanya saat alat harus bergerak lurus (pendekatan terakhir, mengambil, mengelas, atau melepas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengganti segmen transit balik sejauh 1,2 m dari MoveL menjadi MoveJ memangkas waktu perjalanan dari 0,95 s menjadi 0,62 s sekaligus menurunkan lonjakan kecepatan sumbu pergelangan.</p>
  <p><strong>Latihan:</strong> Tentukan jenis gerak (MoveJ atau MoveL) untuk setiap segmen berikut: mendekati lubang pin 50 mm terakhir, melintasi dari konveyor ke meja palet, dan menarik rahang ke atas keluar dari cetakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi spline orde tinggi internal servo.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 10.E (<em>Manajemen versi program dan post-processor</em>) dan memasok parameter masukan untuk Bab 11.B (<em>Gerak sirkular (MoveC) untuk busur, lubang, dan sudut melengkung</em>). Rujukan: [S8] [S9].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Gerak titik-ke-titik (MoveJ / PTP) versus gerak linier (MoveL)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>B. Gerak sirkular (MoveC) untuk busur, lubang, dan sudut melengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai tiga titik pembentuk busur untuk menghasilkan lintasan melingkar halus pada dispenser, pemotongan, atau pengelasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur titik awal, titik tengah (via point), dan titik akhir</li>
    <li>Hindari busur lebih besar dari 180° dalam satu perintah</li>
    <li>Jarak minimal antar-titik pembentuk agar tidak gagal hitung</li>
    <li>Konsistensi orientasi TCP sepanjang busur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Gerak sirkular (MoveC) untuk busur, lubang, dan sudut melengkung</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 11.B</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah lingkaran penuh 360° menjadi minimal dua perintah MoveC masing-masing 180° (atau empat segmen 90°). 2. Jaga jarak titik antara cukup lebar agar tidak memicu kesalahan numerik kolinear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menutup manik sealant pada tutup silinder Ø100 mm dengan dua segmen MoveC 180° menjaga kecepatan TCP tetap konstan 100 mm/s dan mencegah perubahan ketebalan manik di sepanjang keliling.</p>
  <p><strong>Latihan:</strong> Mengapa memberikan satu perintah MoveC dengan tiga titik yang hampir segaris dapat menghasilkan error atau gerak melompat tak terduga pada pengontrol robot?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi kecepatan sudut pada sudut sempit.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 11.A (<em>Gerak titik-ke-titik (MoveJ / PTP) versus gerak linier (MoveL)</em>) dan memasok parameter masukan untuk Bab 11.C (<em>Zone data / blending radius untuk gerak kontinu tanpa berhenti</em>). Rujukan: [S8] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Gerak sirkular (MoveC) untuk busur, lubang, dan sudut melengkung</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>C. Zone data / blending radius untuk gerak kontinu tanpa berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur kelonggaran sudut lintasan (fine vs zone/CNT) agar robot tidak berhenti total di titik perantara yang tidak perlu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan titik henti akurat (fine) dan sudut halus (zone/CNT)</li>
    <li>Penghematan waktu siklus di titik transisi udara</li>
    <li>Kapan wajib memakai fine (saat baca sensor atau buka/tutup gripper)</li>
    <li>Risiko memotong sudut terlalu besar hingga menyenggol jig</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Zone data / blending radius untuk gerak kontinu tanpa berhenti</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 11.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang titik fine hanya pada posisi kontak fisik (ambil, letak, titik baca kamera). 2. Terapkan zone/CNT sedang (misalnya 20–50 mm atau CNT50–100) pada titik lewat udara agar akselerasi/deselerasi mulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengubah tiga titik transit udara di atas konveyor dari fine menjadi blending radius 50 mm menghilangkan enam fase pengereman-percepatan penuh dan memangkas waktu siklus sebesar 0,48 s.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko yang dapat terjadi jika titik tepat sebelum masuk ke lubang mesin CNC diberi blending radius 100 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori filter pemulusan jerk orde lima.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 11.B (<em>Gerak sirkular (MoveC) untuk busur, lubang, dan sudut melengkung</em>) dan memasok parameter masukan untuk Bab 11.D (<em>Pengaturan kecepatan, percepatan, dan kompensasi beban (payload data)</em>). Rujukan: [S9] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Zone data / blending radius untuk gerak kontinu tanpa berhenti</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Pengaturan kecepatan, percepatan, dan kompensasi beban (payload data)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyetel parameter beban aktual (massa, titik berat, inersia) agar kontroler mengoptimalkan torsi tanpa getaran atau alarm kelebihan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak setting payload terlalu rendah (overshoot, getaran)</li>
    <li>Dampak setting payload terlalu tinggi (robot melambat tidak perlu)</li>
    <li>Penurunan kecepatan saat membawa benda kerja berat/rapuh</li>
    <li>Pengawasan suhu motor dan umur gear harmonik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pengaturan kecepatan, percepatan, dan kompensasi beban (payload data)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 11.D</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan massa total aktual (end-effector + benda kerja) ke tabel tool/payload. 2. Gunakan rutin identifikasi beban otomatis pabrikan bila tersedia. 3. Bedakan nilai payload saat membawa benda dan saat kembali kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Robot yang kembali kosong tanpa beban dapat berlari 100% akselerasi karena massa hanya 3,2 kg (alat saja), sedangkan saat membawa kaca 4,5 kg akselerasi dibatasi 60% untuk menghindari retak atau selip mangkuk vakum.</p>
  <p><strong>Latihan:</strong> Uraikan dua gejala mekanik yang muncul pada ujung robot bila data titik berat Z pada payload disetel 0 mm padahal alat menjorok 220 mm dari flensa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyetelan gain PID arus servo motor.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 11.C (<em>Zone data / blending radius untuk gerak kontinu tanpa berhenti</em>) dan memasok parameter masukan untuk Bab 11.E (<em>Pertimbangan keausan, kebisingan, dan konsumsi energi lintasan</em>). Rujukan: [S5] [S9].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Pengaturan kecepatan, percepatan, dan kompensasi beban (payload data)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Pertimbangan keausan, kebisingan, dan konsumsi energi lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan pencapaian takt time minimum dengan pengurangan stres mekanik serta penghematan daya listrik pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kubik antara percepatan tinggi dan beban termal motor</li>
    <li>Waktu siklus sesuai takt time vs lari tercepat lalu menunggu</li>
    <li>Pengurangan suara kejut pengereman dengan override tepat</li>
    <li>Pemanfaatan pengereman regeneratif pada lintas vertikal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pertimbangan keausan, kebisingan, dan konsumsi energi lintasan</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 11.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika robot selesai lebih cepat dari takt time lini lalu menganggur menunggu mesin, turunkan override kecepatan (misalnya dari 100% ke 75%). 2. Catat penurunan arus motor dan kenaikan kestabilan siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menurunkan kecepatan robot pemuat CNC dari 100% menjadi 65% memperpanjang waktu gerak dari 9,0 s menjadi 12,0 s tanpa mengubah total siklus sel 132 s, namun memangkas beban puncak motor dan keausan sabuk secara nyata.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa menyetel robot selalu pada kecepatan 100% padahal waktu tunggu konveyor 4 detik merupakan praktik pemeliharaan yang buruk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit harmonisa listrik pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 11.D (<em>Pengaturan kecepatan, percepatan, dan kompensasi beban (payload data)</em>) dan memasok parameter masukan untuk Bab 12.A (<em>Anatomi siklus pick-and-place 8 segmen</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Pertimbangan keausan, kebisingan, dan konsumsi energi lintasan</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Pick-and-Place</h2></summary>

<p><strong>Catatan:</strong> Merancang solusi pick-and-place berkecepatan tinggi, pemilihan pendekatan, penumpukan rapi, serta penanganan variasi posisi benda.</p>

  <details>
  <summary><h3>A. Anatomi siklus pick-and-place 8 segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah satu siklus pemindahan barang menjadi delapan elemen waktu terukur untuk menemukan bottleneck utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan, tutup gripper, angkat, transit</li>
    <li>Pendekatan letak, buka gripper, tarik balik, kembali</li>
    <li>Waktu tunda sensor (debounce) dan respons katup pneumatik</li>
    <li>Pemisahan waktu tetap mekanik dari waktu gerak robot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sel robot</em> = kesatuan manipulator, kontroler, <em>end-effector</em>, jig benda kerja, dan sistem pengaman sesuai ISO 10218-2:2025; <em>TCP</em> (<em>Tool Center Point</em>) = titik acuan kerja di ujung alat [mm]; <em>DOF</em> = jumlah derajat kebebasan sendi robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur atau simulasikan tiap segmen waktu. 2. Identifikasi segmen terpanjang untuk dioptimalkan terlebih dahulu (jarak transit, kecepatan katup, atau radius blending).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan 0,35 s pendekatan, 0,18 s tutup gripper, 0,30 s angkat, 0,72 s transit, 0,32 s letak, 0,15 s buka gripper, 0,28 s tarik balik, dan 0,65 s kembali, total siklus T = 2,95 s menghasilkan 1.220,3 pcs/jam ideal atau 1.037,3 pcs/jam pada efisiensi 85%.</p>
  <p><strong>Latihan:</strong> Hitung laju keluaran efektif (efisiensi 85%) apabila pengurangan jarak transit dan blending memangkas total waktu siklus dari 2,95 s menjadi 2,40 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi dinamika robot delta paralel secara matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 11.E (<em>Pertimbangan keausan, kebisingan, dan konsumsi energi lintasan</em>) dan memasok parameter masukan untuk Bab 12.B (<em>Penanganan benda acak dengan bantuan visi 2D</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan spesifikasi manipulator lebih dahulu tanpa mengunci massa <em>end-effector</em>, jalur kabel, dan ruang servis di sekitar jig sehingga sel gagal memenuhi waktu siklus atau jangkauan kerja.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan benda acak dengan bantuan visi 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan pemandu visi 2D pada pick-and-place konveyor atau meja datar untuk menghapus kebutuhan pemandu mekanik mahal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi wajib pencahayaan konsisten dan kontras latar</li>
    <li>Kalibrasi piksel-ke-milimeter dan offset kamera ke robot</li>
    <li>Penyaringan benda bertumpuk atau posisi terbalik</li>
    <li>Batas kecepatan akuisisi dan pemrosesan gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>FOV</em> = bidang pandang kamera [mm × mm]; <em>res</em> = resolusi piksel efektif [mm/px]; <em>F<sub>z</sub>, T<sub>z</sub></em> = gaya dan torsi sumbu sensor pergelangan [N, N·m]; <em>f<sub>s</sub></em> = frekuensi cuplik sinyal [Hz].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur pencahayaan LED terisolasi dari lampu pabrik atau sinar matahari jendela. 2. Kunci posisi fokus lensa. 3. Pastikan robot hanya mengambil benda yang memiliki orientasi bebas tabrakan rahang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggunaan lampu latar (backlight) di bawah sabuk transparan menaikkan keandalan deteksi orientasi komponen plastik hitam dari 88% menjadi 99,6% dalam kondisi siklus 1,2 s.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga faktor lingkungan pabrik yang dapat mengacaukan akurasi sistem pick-and-place berbasis kamera visi 2D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bin-picking 3D berbasis awan titik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 12.A (<em>Anatomi siklus pick-and-place 8 segmen</em>) dan memasok parameter masukan untuk Bab 12.C (<em>Desain fixture umpan dan buffer untuk menjaga kelancaran siklus</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pencahayaan sekitar pabrik masuk langsung ke FOV kamera tanpa pelindung lampu/filter sehingga akurasi deteksi posisi berubah antara sif siang dan malam.</p>

  </details>

  <details>
  <summary><h3>C. Desain fixture umpan dan buffer untuk menjaga kelancaran siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun mekanisme penyangga sementara (buffer) agar fluktuasi pasokan hulu tidak langsung menghentikan robot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bowl feeder, tray feeder, dan konveyor akumulasi</li>
    <li>Sensor deteksi kosong (low-level) dan penuh (high-level)</li>
    <li>Kelebihan buffer untuk menutup pergantian nampan manual</li>
    <li>Pencegahan kemacetan orientasi pada saluran gravitasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Desain fixture umpan dan buffer untuk menjaga kelancaran siklus</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 12.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kapasitas buffer minimal untuk menutup durasi isi ulang operator (misalnya 3–5 menit). 2. Letakkan sensor pengawas agar sistem peringatan aktif sebelum lini berhenti total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Konveyor akumulasi sepanjang 2,5 m menampung 18 komponen sekaligus sehingga operator dapat mengganti kotak umpan selama 25 s tanpa memutus operasi robot.</p>
  <p><strong>Latihan:</strong> Mengapa pemanfaatan buffer hulu sering kali lebih efektif menaikkan throughput dibanding menaikkan kecepatan robot sebesar 10%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi antrean kejadian diskrit kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 12.B (<em>Penanganan benda acak dengan bantuan visi 2D</em>) dan memasok parameter masukan untuk Bab 12.D (<em>Dual-gripper dan multi-pick untuk menggandakan throughput</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Desain fixture umpan dan buffer untuk menjaga kelancaran siklus</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Dual-gripper dan multi-pick untuk menggandakan throughput</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai dua alat atau mangkuk majemuk dalam satu flensa untuk memindahkan dua benda atau menukar sekaligus dalam satu kunjungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keuntungan memangkas frekuensi perjalanan transit balik</li>
    <li>Syarat jarak pitch benda kerja tetap atau adjustable</li>
    <li>Penambahan massa efektor terhadap kapasitas payload</li>
    <li>Manajemen kondisi bila hanya satu benda yang terdeteksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu transit relatif terhadap waktu tutup/buka gripper. 2. Apabila transit mendominasi lebih dari 50% siklus, uji kelayakan gripper ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel perakitan dengan jarak tempuh jauh, gripper ganda memotong setengah perjalanan kembali sehingga laju efektif naik sekitar 35–45% meski massa end-effector bertambah 1,8 kg.</p>
  <p><strong>Latihan:</strong> Uraikan kendala logika pemrograman yang muncul apabila satu buah benda hilang atau jatuh pada operasi dual-gripper.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pneumatik katup majemuk internal.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 12.C (<em>Desain fixture umpan dan buffer untuk menjaga kelancaran siklus</em>) dan memasok parameter masukan untuk Bab 12.E (<em>Penjaminan mutu dan penanganan kegagalan tangkap (drop/miss pick)</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>E. Penjaminan mutu dan penanganan kegagalan tangkap (drop/miss pick)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun strategi pemulihan cepat dan penolakan barang cacat agar satu kali gagal jepit tidak menimbulkan kerusakan beruntun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi jepit melalui sensor magnetik atau vakum</li>
    <li>Kebijakan coba ulang terbatas (maksimal 1–2 kali retry)</li>
    <li>Jalur buang (reject chute) untuk benda rusak atau miring</li>
    <li>Pelacakan angka kegagalan per jam sebagai indikator keausan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Penjaminan mutu dan penanganan kegagalan tangkap (drop/miss pick)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 12.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sinyal konfirmasi segera setelah pengangkatan awal 30 mm. 2. Jika gagal, kembalikan ke posisi tunggu atau tandai sebagai miss-pick lalu coba ambil benda berikutnya. 3. Hentikan sel dan panggil operator setelah 3 kegagalan beruntun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Batas 3 kegagalan vakum beruntun langsung menghentikan robot dan menyalakan lampu kuning agar operator membersihkan residu debu pada bibir mangkuk sebelum tingkat kerusakan melonjak.</p>
  <p><strong>Latihan:</strong> Tuliskan diagram alir keputusan singkat saat sensor vakum membaca gagal tangkap tepat setelah robot mengangkat benda 50 mm dari konveyor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pembelajaran mesin prediksi kerusakan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 12.D (<em>Dual-gripper dan multi-pick untuk menggandakan throughput</em>) dan memasok parameter masukan untuk Bab 13.A (<em>Pemilihan pola lapisan (layer pattern) dan stabilitas tumpukan</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Penjaminan mutu dan penanganan kegagalan tangkap (drop/miss pick)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Palletizing dan Depalletizing</h2></summary>

<p><strong>Catatan:</strong> Membahas pola susunan lapisan kardus, kalkulasi laju palet/jam, interlayer sheet, tata letak dua palet, dan pemilihan robot palletizer 4-sumbu vs 6-sumbu.</p>

  <details>
  <summary><h3>A. Pemilihan pola lapisan (layer pattern) dan stabilitas tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun orientasi kotak antar-lapisan agar tumpukan kuat menahan getaran transportasi dan mudah diangkat robot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kolom lurus versus pola interlocking (saling mengunci)</li>
    <li>Orientasi label kode batang selalu menghadap luar</li>
    <li>Penggunaan lembaran penyekat (slip sheet / interlayer)</li>
    <li>Ruang bebas antar-kotak untuk rahang atau mangkuk besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pemilihan pola lapisan (layer pattern) dan stabilitas tumpukan</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 13.A</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dimensi kotak (P×L×T) dan ukuran palet (misalnya 1.200×1.000 mm). 2. Rancang lapisan ganjil dan genap bersilang bila memungkinkan untuk mengunci beban. 3. Pastikan tidak ada kotak yang menjorok keluar batas palet (overhang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Susunan 12 kotak per lapisan dalam 8 lapisan menghasilkan total 96 kotak per palet dengan pola selang-seling yang menaikkan ketahanan tumpukan terhadap gaya geser saat pengereman truk.</p>
  <p><strong>Latihan:</strong> Jelaskan dua alasan praktis mengapa orientasi kotak menghadap luar untuk label barcode sering membatasi kebebasan memilih pola interlocking penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ketahanan kotak kardus standar ECT/BCT.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 12.E (<em>Penjaminan mutu dan penanganan kegagalan tangkap (drop/miss pick)</em>) dan memasok parameter masukan untuk Bab 13.B (<em>Perhitungan waktu siklus, tukar palet, dan kapasitas palletizing</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Pemilihan pola lapisan (layer pattern) dan stabilitas tumpukan</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan waktu siklus, tukar palet, dan kapasitas palletizing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas aktual per jam dengan memperhitungkan waktu pengisian kotak dan waktu tunggu penggantian palet penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan waktu isi penuh satu palet</li>
    <li>Dampak waktu tukar palet terhadap throughput efektif</li>
    <li>Strategi dua stasiun palet untuk tukar palet tanpa berhenti</li>
    <li>Perbandingan multi-pick kotak per siklus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>c</sub></em> = waktu siklus bersih per unit [s/unit]; <em>T<sub>takt</sub></em> = laju permintaan lini [s/unit]; <em>Q<sub>shift</sub></em> = keluaran per giliran kerja [unit/shift]; <em>CAPEX</em> = investasi modal awal [Rp]; <em>ΔOpex</em> = penghematan biaya operasi tahunan [Rp/tahun]; <em>PP</em> = <em>Payback Period</em> [tahun].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_palet = N_kotak × t_siklus + t_tukar_palet. Laju palet per jam = 3.600 / T_palet (dalam satuan detik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk 96 kotak/palet, waktu rata-rata 4,5 s/kotak, dan waktu tukar palet 18,0 s: T_palet = 96 × 4,5 + 18,0 = 450,0 s, sehingga kapasitas mencapai 8,00 palet/jam (setara 768,0 kotak/jam).</p>
  <p><strong>Latihan:</strong> Hitung kapasitas palet/jam dan kotak/jam apabila penggunaan gripper 2-kotak menurunkan waktu efektif menjadi 2,8 s/kotak sementara waktu tukar palet tetap 18,0 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan armada forklift gudang.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 13.A (<em>Pemilihan pola lapisan (layer pattern) dan stabilitas tumpukan</em>) dan memasok parameter masukan untuk Bab 13.C (<em>Robot palletizer khusus 4-sumbu versus robot 6-sumbu</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>Payback Period</em> hanya dari harga unit robot dengan mengabaikan biaya pagar pengaman, PLC keselamatan, instalasi utilitas, pelatihan operator, dan revisi jig.</p>

  </details>

  <details>
  <summary><h3>C. Robot palletizer khusus 4-sumbu versus robot 6-sumbu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kapasitas jangkauan, kecepatan vertikal, serta fleksibilitas pergerakan kedua jenis manipulator pada lini akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan mekanisme paralel 4-sumbu untuk beban berat cepat</li>
    <li>Kelebihan 6-sumbu bila dibutuhkan orientasi memiringkan kotak atau slip sheet</li>
    <li>Ketinggian tumpukan maksimum yang diizinkan</li>
    <li>Biaya perawatan dan luas tapak dasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>conv</sub></em> = kecepatan linier konveyor [m/s]; <em>res<sub>enc</sub></em> = resolusi enkoder [pulsa/mm]; <em>t<sub>sync</sub></em> = jendela waktu sinkronisasi tangkap [s]; <em>N<sub>box</sub></em> = kapasitas tumpukan per palet [unit/palet].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila seluruh operasi hanya angkat-putar vertikal di bidang datar, pertimbangkan palletizer 4-sumbu. 2. Bila produk perlu dibalik, disusun miring, atau menangani banyak jenis barang campur, pilih robot 6-sumbu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Palletizer 4-sumbu berpayload 180 kg mampu mencapai 20–28 siklus/menit secara hemat energi, sedangkan robot 6-sumbu dipakai di sel yang juga bertugas mengangkat palet kosong secara miring.</p>
  <p><strong>Latihan:</strong> Sebutkan satu skenario operasional ketika robot palletizer 4-sumbu tidak dapat menggantikan robot 6-sumbu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kinematika linkage paralel empat batang.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 13.B (<em>Perhitungan waktu siklus, tukar palet, dan kapasitas palletizing</em>) dan memasok parameter masukan untuk Bab 13.D (<em>Gripper khusus palletizing: vakum, rahang jepit, dan garpu (fork)</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengompensasi jeda latensi kamera/enkoder terhadap kecepatan konveyor saat robot mulai turun menjemput benda kerja bergerak.</p>

  </details>

  <details>
  <summary><h3>D. Gripper khusus palletizing: vakum, rahang jepit, dan garpu (fork)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan jenis end-effector terhadap kemasan karton tertutup, karung fleksibel, dan krat terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vakum area luas (foam gripper) untuk karton beragam ukuran</li>
    <li>Garpu bawah (bag gripper) untuk karung beras/semen fleksibel</li>
    <li>Rahang penjepit samping untuk kotak kayu atau karton terbuka</li>
    <li>Integrasi mekanisme pengangkat palet kosong dan slip sheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kekuatan lem tutup karton atas sebelum memakai vakum. 2. Untuk karung berpori atau lentur, gunakan garpu penopang bawah dengan penekan atas (top presser) agar tidak sobek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Foam vacuum gripper memungkinkan robot memindahkan kotak kecil, sedang, maupun dua kotak berdampingan sekaligus tanpa perlu mengganti jarak antar-mangkuk secara mekanik.</p>
  <p><strong>Latihan:</strong> Mengapa mengangkat krat minuman plastik terbuka memakai mangkuk vakum dari atas bukan solusi yang layak?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain ejektor pneumatik internal foam gripper.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 13.C (<em>Robot palletizer khusus 4-sumbu versus robot 6-sumbu</em>) dan memasok parameter masukan untuk Bab 13.E (<em>Depalletizing dan tantangan variasi posisi lapisan</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>E. Depalletizing dan tantangan variasi posisi lapisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola perbedaan tinggi tumpukan, kotak sedikit bergeser, atau palet melengkung saat proses pembongkaran otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor laser pengukur tinggi sebelum pendekatan</li>
    <li>Penyesuaian kecepatan turun saat mencari kontak lapisan atas</li>
    <li>Penanganan lapisan rusak atau plastik pembungkus sisa</li>
    <li>Posisi penempatan sementara untuk penyelarasan ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>conv</sub></em> = kecepatan linier konveyor [m/s]; <em>res<sub>enc</sub></em> = resolusi enkoder [pulsa/mm]; <em>t<sub>sync</sub></em> = jendela waktu sinkronisasi tangkap [s]; <em>N<sub>box</sub></em> = kapasitas tumpukan per palet [unit/palet].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang sensor jarak pada end-effector untuk mendeteksi permukaan aktual lapisan atas. 2. Kurangi kecepatan pendekatan menjadi di bawah 150 mm/s saat jarak sisa kurang dari 80 mm. 3. Hentikan siklus bila kemiringan tumpukan melampaui toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sensor jarak optik pada gripper memangkas kesalahan tabrakan vertikal hingga nol saat tinggi palet kayu bervariasi ±20 mm akibat keausan atau kelembapan gudang.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko kerusakan end-effector apabila robot depalletizing hanya mengandalkan tinggi koordinat tetap dari berkas program tanpa sensor permukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma visi 3D segmentasi kotak acak.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 13.D (<em>Gripper khusus palletizing: vakum, rahang jepit, dan garpu (fork)</em>) dan memasok parameter masukan untuk Bab 14.A (<em>Konfigurasi sel pengelasan robot dan peran positioner</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengompensasi jeda latensi kamera/enkoder terhadap kecepatan konveyor saat robot mulai turun menjemput benda kerja bergerak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Pengelasan (Welding) dan Pengecatan (Painting)</h2></summary>

<p><strong>Catatan:</strong> Membahas arsitektur sel robot pengelasan dan pengecatan, tata letak jig/booth, manajemen kabut cat/asap, dan keselamatan khusus lingkungan berbahaya.</p>

  <details>
  <summary><h3>A. Konfigurasi sel pengelasan robot dan peran positioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang hubungan antara manipulator las dan sumbu eksternal (meja putar/tilting) agar jalur las selalu berada di posisi ergonomis bagi gravitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinasi gerakan robot dan positioner 1–2 sumbu</li>
    <li>Keuntungan pengelasan posisi datar (downhand)</li>
    <li>Konsep sel kembar (dual-bay) untuk pemuatan aman paralel</li>
    <li>Tirai las tahan radiasi UV di sekeliling pagar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Payload</em> (<em>m<sub>max</sub></em>) = massa total maksimum beban dan EOAT [kg]; <em>reach</em> (<em>R<sub>max</sub></em>) = jangkauan horizontal maksimum pergelangan [mm]; <em>S<sub>env</sub></em> = selubung kerja (<em>workspace envelope</em>) [m³].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang akses torch pada sudut bebas tabrakan terhadap klem jig. 2. Tempatkan tirai PVC hijau/merah pelindung radiasi busur di seluruh sisi pandang operator. 3. Gunakan meja putar 2-stasiun agar operator memuat di sisi aman sambil robot mengelas di sisi tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penambahan positioner 2-sumbu terkoordinasi memungkinkan benda kerja rangka tabung diputar sehingga obor las terus berada pada posisi vertikal optimal tanpa menyentuh batas putaran kabel dress pack.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga komponen wajib pelindung keselamatan khusus yang membedakan sel pengelasan robot dari sel pick-and-place standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter arus, tegangan, WPS, atau uji cacat lasan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 13.E (<em>Depalletizing dan tantangan variasi posisi lapisan</em>) dan memasok parameter masukan untuk Bab 14.B (<em>Penanganan toleransi jig dan sistem pelacak kampuh dasar</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih robot SCARA untuk tugas yang memerlukan orientasi ruang 6-DOF, atau memakai robot 6-aksis berkapasitas besar untuk <em>pick-and-place</em> datar cepat yang justru memperburuk inersia dan konsumsi daya.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan toleransi jig dan sistem pelacak kampuh dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengantisipasi pergeseran tipis benda kerja tipis pada jig melalui fitur pencarian sentuh (touch sensing) dan pelacakan sambungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian referensi mekanik dengan ujung kawat las</li>
    <li>Stabilitas klem jig terhadap distorsi panas</li>
    <li>Batas koreksi pergeseran posisi sebelum bagian dianggap gagal</li>
    <li>Manajemen kebersihan permukaan klem dari percikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Penanganan toleransi jig dan sistem pelacak kampuh dasar</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 14.B</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan touch sensing pada 2–3 titik referensi bila toleransi potong pelat lebih besar dari ±0,5 mm. 2. Terapkan offset hasil bacaan ke koordinat blok program berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rutin touch sensing menambah 3–4 s per benda kerja tetapi memangkas tingkat cacat las meleset hingga di bawah 0,5% pada komponen rangka yang dipotong menggunakan plasma.</p>
  <p><strong>Latihan:</strong> Mengapa toleransi jepit jig yang longgar tidak bisa diselesaikan hanya dengan menaikkan kecepatan robot?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan sinyal sensor laser pelacak kampuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 14.A (<em>Konfigurasi sel pengelasan robot dan peran positioner</em>) dan memasok parameter masukan untuk Bab 14.C (<em>Arsitektur sel pengecatan (painting) dan area berbahaya ATEX/IECEx</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Penanganan toleransi jig dan sistem pelacak kampuh dasar</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur sel pengecatan (painting) dan area berbahaya ATEX/IECEx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan persyaratan khusus robot pengecatan tahan ledakan, tekanan positif internal, dan pemisahan kontroler di luar booth.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi atmosfer uap pelarut mudah terbakar (Zona 1)</li>
    <li>Robot berlengan tertutup dan bertekanan positif (purging)</li>
    <li>Penempatan kabinet listrik di luar ruang semprot</li>
    <li>Pelindung sarung antistatik untuk menjaga kebersihan lengan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Arsitektur sel pengecatan (painting) dan area berbahaya ATEX/IECEx</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 14.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi sertifikasi zona ledakan (ATEX/IECEx) seluruh perangkat di dalam booth. 2. Pasang sistem pemantauan tekanan udara buang dan aliran laminar ke bawah (downdraft). 3. Jaga kabel listrik dan selang cat tetap terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Robot pengecatan bertekanan positif memutus daya seketika apabila tekanan purge di dalam rongga lengan turun di bawah ambang aman sehingga percikan internal tidak pernah mencapai uap pelarut di luar.</p>
  <p><strong>Latihan:</strong> Jelaskan alasan teknis mengapa robot pick-and-place standar tidak boleh dipasang langsung di dalam booth pengecatan berbasis pelarut tanpa sertifikasi tahan ledakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia formulasi cat atau viskositas pelarut.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 14.B (<em>Penanganan toleransi jig dan sistem pelacak kampuh dasar</em>) dan memasok parameter masukan untuk Bab 14.D (<em>Perencanaan lintasan pengecatan: overlap, jarak semprot, dan kecepatan konstan</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Arsitektur sel pengecatan (painting) dan area berbahaya ATEX/IECEx</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Perencanaan lintasan pengecatan: overlap, jarak semprot, dan kecepatan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keseragaman ketebalan lapisan cat dengan mempertahankan jarak tegak lurus, kecepatan konstan, dan pemicuan pistol cat di luar benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lead-in dan lead-out di luar tepi benda kerja</li>
    <li>Persentase tumpang tindih (overlap) 50%–66% antar-lintasan</li>
    <li>Jarak nozel tegak lurus (standoff) konstan</li>
    <li>Pengaturan lebar kipas dan laju alir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Perencanaan lintasan pengecatan: overlap, jarak semprot, dan kecepatan konstan</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 14.D</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dan akhiri gerakan di luar tepi panel agar fase akselerasi tidak menimbulkan genangan cat. 2. Gunakan pemicu ON/OFF katup tepat pada garis tepi panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan jarak semprot konstan 220 mm dan overlap 50% antar-pass sejajar, ketebalan lapisan kering tetap seragam meski kecepatan perpindahan berubah antar-area datar dan sudut.</p>
  <p><strong>Latihan:</strong> Apa dampak visual pada permukaan panel apabila operator memicu pistol semprot tepat saat robot baru mulai bergerak dari keadaan diam di atas tepi benda kerja?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pemulihan serbuk powder coating.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 14.C (<em>Arsitektur sel pengecatan (painting) dan area berbahaya ATEX/IECEx</em>) dan memasok parameter masukan untuk Bab 14.E (<em>Ekstraksi asap, pengelolaan limbah filter, dan perlindungan sensor</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Perencanaan lintasan pengecatan: overlap, jarak semprot, dan kecepatan konstan</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi asap, pengelolaan limbah filter, dan perlindungan sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keandalan jangka panjang sel pengelasan dan pengecatan melalui pembuangan partikel udara serta perawatan terjadwal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hood ekstraksi asap lokal di atas stasiun las</li>
    <li>Pengawasan penurunan tekanan (delta-P) pada filter booth</li>
    <li>Perlindungan lensa visi dan sensor pintu dari asap/kabut cat</li>
    <li>Jadwal pembersihan rutin untuk mencegah kebakaran residu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ekstraksi asap, pengelolaan limbah filter, dan perlindungan sensor</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 14.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang sakelar perbedaan tekanan pada filter booth atau penghisap asap. 2. Jadwalkan pembersihan lapisan residu mudah terbakar di lantai dan dinding booth setiap akhir minggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pengawasan perbedaan tekanan filter memungkinkan perawatan terjadwal dilakukan saat akhir pekan sebelum penurunan aliran udara mengakibatkan asap las mengotori sensor optik di dalam sel.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga risiko operasional jika filter ekstraksi asap pada sel pengelasan dibiarkan tersumbat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi baku mutu udara ambien regional.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 14.D (<em>Perencanaan lintasan pengecatan: overlap, jarak semprot, dan kecepatan konstan</em>) dan memasok parameter masukan untuk Bab 15.A (<em>Karakteristik siklus machine tending dan rasio utilisasi</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Ekstraksi asap, pengelolaan limbah filter, dan perlindungan sensor</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Machine Tending (CNC, Injeksi, dan Stamping)</h2></summary>

<p><strong>Catatan:</strong> Merancang otomatisasi pemuatan-pembongkaran mesin produksi dengan mempertimbangkan waktu mesin, dual-gripper, peniupan chip, dan utilisasi sel.</p>

  <details>
  <summary><h3>A. Karakteristik siklus machine tending dan rasio utilisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi mesin produksi dan tingkat kesibukan robot untuk menentukan apakah satu robot perlu melayani beberapa mesin sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu siklus mesin (T_mesin) dibanding waktu tukar benda (T_tukar)</li>
    <li>Rumus utilisasi mesin dan utilisasi robot</li>
    <li>Ambang kelayakan multi-mesin (2 hingga 4 CNC per robot)</li>
    <li>Penanganan prioritas bila dua mesin selesai bersamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>scan</sub></em> = waktu pindai siklus PLC [ms]; <em>t<sub>lat</sub></em> = latensi komunikasi <em>fieldbus</em> [ms]; <em>DI/DO</em> = sinyal digital masuk/keluar 24 VDC; <em>watchdog</em> = penghitung detak pengawas koneksi aktif [ms].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_sel = T_mesin + T_tukar. Utilisasi mesin = T_mesin / T_sel dan utilisasi robot = T_tukar / T_sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk satu mesin CNC dengan waktu pemesinan 120,0 s dan waktu bongkar-muat robot 12,0 s: T_sel = 132,0 s, utilisasi CNC = 90,9%, dan utilisasi robot hanya 9,1%. Kondisi ini sangat ideal untuk satu robot melayani hingga 2–3 mesin CNC berdekatan.</p>
  <p><strong>Latihan:</strong> Hitung utilisasi mesin dan robot apabila satu robot yang sama melayani 3 mesin CNC serupa secara bergantian tanpa tabrakan jadwal (abaikan waktu jalan antar-mesin).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penjadwalan antrean stokastik pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 14.E (<em>Ekstraksi asap, pengelolaan limbah filter, dan perlindungan sensor</em>) dan memasok parameter masukan untuk Bab 15.B (<em>Dual-gripper untuk memangkas waktu tunggu pintu mesin CNC</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme <em>watchdog</em> dan status <em>handshake</em> saat terjadi gangguan jaringan sehingga robot terus melanjutkan gerakan terakhir tanpa menunggu izin ulang dari PLC sel.</p>

  </details>

  <details>
  <summary><h3>B. Dual-gripper untuk memangkas waktu tunggu pintu mesin CNC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai dua rahang bertolak belakang agar robot mengeluarkan benda jadi lalu langsung memasukkan bahan mentah dalam satu kali masuk ke dalam mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi sudut 90° atau 180° antara rahang kosong dan rahang isi</li>
    <li>Pengurangan separuh waktu pintu mesin terbuka</li>
    <li>Penyesuaian ruang bebas di dalam rongga kerja CNC</li>
    <li>Pengukuran bobot ganda terhadap payload pergelangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil bahan mentah di meja umpan dengan Rahang A. 2. Masuk ke CNC, ambil benda jadi dengan Rahang B. 3. Putar sumbu 6 sebesar 180° dan masukkan bahan mentah dengan Rahang A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel bubut CNC dengan waktu jalan mesin pendek (35 s), dual-gripper memangkas waktu tukar benda dari 16 s menjadi 9 s sehingga keluaran per shift naik sekitar 16%.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko benturan ruang dalam jika dual-gripper dipakai pada mesin CNC kecil tanpa terlebih dahulu menguji orientasi putar 180° dalam simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan internal mekanisme putar rahang.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 15.A (<em>Karakteristik siklus machine tending dan rasio utilisasi</em>) dan memasok parameter masukan untuk Bab 15.C (<em>Antarmuka pintu otomatis, cekam chuck/ragum, dan air blow</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka pintu otomatis, cekam chuck/ragum, dan air blow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persyaratan sinyal dan urutan pembersihan geram (chip) agar benda kerja duduk rata pada permukaan datum mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal aman pintu terbuka penuh sebelum lengan masuk</li>
    <li>Peniupan udara (air blow) pada rahang chuck sebelum benda dipasang</li>
    <li>Konfirmasi tekanan cekam hidrolik/pneumatik sebelum robot melepas</li>
    <li>Penggunaan sensor duduk benda (part seating check)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Antarmuka pintu otomatis, cekam chuck/ragum, dan air blow</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 15.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfirmasi spindel berhenti total dan pintu terbuka penuh. 2. Aktifkan semburan udara pembersih geram pada permukaan referensi. 3. Tunggu sinyal cekam tertutup penuh sebelum gripper membuka rahang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu serpihan geram aluminium setebal 0,2 mm yang tertinggal di rahang chuck dapat membuat seluruh dimensi bubut melenceng keluar toleransi; penambahan semburan udara 1,5 s di ujung gripper mencegah cacat tersebut.</p>
  <p><strong>Latihan:</strong> Susun urutan 5 langkah aman antara pembukaan pintu mesin CNC, aktivasi air blow, penutupan chuck, dan penarikan mundur robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman G-code mesin CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 15.B (<em>Dual-gripper untuk memangkas waktu tunggu pintu mesin CNC</em>) dan memasok parameter masukan untuk Bab 15.D (<em>Integrasi dengan mesin injeksi plastik dan press stamping</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Antarmuka pintu otomatis, cekam chuck/ragum, dan air blow</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Integrasi dengan mesin injeksi plastik dan press stamping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan kebutuhan khusus kecepatan keluar cetakan, pelindung panas, dan antarmuka keselamatan standar industri (seperti Euromap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan runner/sprue dan pendinginan sebelum tumpuk</li>
    <li>Sinyal aman cetakan terbuka penuh pada mesin injeksi</li>
    <li>Kecepatan sangat tinggi dan pemisahan sisa pelat pada press stamping</li>
    <li>Perlindungan lengan terhadap suhu tinggi dan oli semprot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Integrasi dengan mesin injeksi plastik dan press stamping</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 15.D</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan izin masuk menggunakan interlock langsung cetakan terbuka (tidak hanya timer). 2. Gunakan pelindung suhu pada jari gripper plastik panas atau vakum silikon tahan panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada mesin injeksi 300 ton, penggunaan antarmuka standar cetakan terbuka memastikan lengan robot selalu berada di luar ruang cetak sebelum silinder penutup hidrolik bergerak maju.</p>
  <p><strong>Latihan:</strong> Mengapa keterlambatan keluar dari ruang cetakan injeksi atau mesin stamping membawa risiko kerusakan alat jauh lebih parah daripada mesin pick-and-place?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter suhu barel dan tekanan injeksi plastik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 15.C (<em>Antarmuka pintu otomatis, cekam chuck/ragum, dan air blow</em>) dan memasok parameter masukan untuk Bab 15.E (<em>Penempatan laci/rak bahan (drawer system) dan operasi tanpa awak</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Integrasi dengan mesin injeksi plastik dan press stamping</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan laci/rak bahan (drawer system) dan operasi tanpa awak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sistem penyimpanan benda kerja yang dapat diisi ulang operator tanpa menghentikan mesin produksi (lights-out ready).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem laci tarik ganda dengan interlock zona aman</li>
    <li>Konveyor palet bertingkat untuk stok 4–8 jam</li>
    <li>Pengukuran hasil inspeksi (go/no-go gauge) sebelum pemuatan ke kotak jadi</li>
    <li>Penghentian otomatis aman saat stok bahan baku habis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Penempatan laci/rak bahan (drawer system) dan operasi tanpa awak</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 15.E</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kapasitas total rak terhadap durasi satu shift malam (misalnya 8 jam). 2. Sediakan slot khusus komponen reject jika terintegrasi pengukur dimensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penambahan menara laci 6 tingkat berkapasitas 360 blok mentah memungkinkan dua mesin CNC terus berjalan otomatis selama 6 jam setelah jam kerja shift siang berakhir.</p>
  <p><strong>Latihan:</strong> Hitung jumlah slot bahan mentah minimal yang diperlukan pada rak agar satu mesin CNC dengan siklus sel 132 s dapat beroperasi tanpa awak selama 4 jam penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem pengenalan suara atau dasbor SCADA jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 15.D (<em>Integrasi dengan mesin injeksi plastik dan press stamping</em>) dan memasok parameter masukan untuk Bab 16.A (<em>Metode pemecahan waktu siklus dan diagram Gantt sel</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Penempatan laci/rak bahan (drawer system) dan operasi tanpa awak</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Cycle Time, Throughput, dan Bottleneck</h2></summary>

<p><strong>Catatan:</strong> Membahas teknik pengukuran waktu siklus, pemetaan grafik Gantt elemen kerja, identifikasi bottleneck, OEE sel, dan perhitungan biaya per unit.</p>

  <details>
  <summary><h3>A. Metode pemecahan waktu siklus dan diagram Gantt sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan operasi paralel dan serial pada sel robot untuk menemukan waktu tunggu tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan waktu internal (robot di dalam zona kritis) vs eksternal</li>
    <li>Penggambaran batang paralel antara robot, konveyor, dan mesin</li>
    <li>Identifikasi slack time dan idle time</li>
    <li>Pengukuran lapangan menggunakan perekam video atau timer pengontrol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>c</sub></em> = waktu siklus bersih per unit [s/unit]; <em>T<sub>takt</sub></em> = laju permintaan lini [s/unit]; <em>Q<sub>shift</sub></em> = keluaran per giliran kerja [unit/shift]; <em>CAPEX</em> = investasi modal awal [Rp]; <em>ΔOpex</em> = penghematan biaya operasi tahunan [Rp/tahun]; <em>PP</em> = <em>Payback Period</em> [tahun].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat awal dan akhir setiap sub-kegiatan minimal 10 siklus berturut-turut. 2. Plot pada diagram Gantt horizontal. 3. Cari jalur kritis (critical path) yang menentukan total waktu siklus sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Diagram Gantt menunjukkan bahwa robot menghabiskan 1,2 s menunggu konveyor selesai memindahkan kotak baru; mempercepat kecepatan robot tidak akan menaikkan keluaran sebelum waktu indeks konveyor diperpendek.</p>
  <p><strong>Latihan:</strong> Jelaskan perbedaan antara waktu siklus ideal robot (robot cycle time) dan waktu siklus sel total (cell cycle time).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak simulasi lini pabrik diskrit skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 15.E (<em>Penempatan laci/rak bahan (drawer system) dan operasi tanpa awak</em>) dan memasok parameter masukan untuk Bab 16.B (<em>Menentukan bottleneck dan batas throughput efektif</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>Payback Period</em> hanya dari harga unit robot dengan mengabaikan biaya pagar pengaman, PLC keselamatan, instalasi utilitas, pelatihan operator, dan revisi jig.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan bottleneck dan batas throughput efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas jam maksimum dari elemen paling lambat serta efek efisiensi ketersediaan, kinerja, dan kualitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi stasiun dengan waktu siklus terlama</li>
    <li>Hubungan takt time pelanggan dan cycle time sel</li>
    <li>Pengaruh OEE (Availability × Performance × Quality)</li>
    <li>Dampak penghentian mikro (micro-stop) pada output shift</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Menentukan bottleneck dan batas throughput efektif</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 16.B</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput_efektif = (3.600 / T_bottleneck) × OEE. Bila T_bottleneck lebih besar dari takt time pelanggan, kapasitas tidak memenuhi target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sel dengan bottleneck 2,95 s/unit memiliki kapasitas teoretis 1.220,3 unit/jam. Pada OEE 85%, throughput efektif menjadi 1.037,3 unit/jam. Apabila terjadi micro-stop 5 menit tiap jam akibat benda macet, ketersediaan turun dan hasil melorot di bawah 950 unit/jam.</p>
  <p><strong>Latihan:</strong> Hitung throughput efektif per shift 7,5 jam kerja apabila T_bottleneck = 3,6 s, Availability = 92%, Performance = 95%, dan Quality = 98%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi beban pajak atau biaya tenaga kerja lintas negara.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 16.A (<em>Metode pemecahan waktu siklus dan diagram Gantt sel</em>) dan memasok parameter masukan untuk Bab 16.C (<em>Strategi sistematis memangkas waktu siklus sebesar 10%–30%</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Menentukan bottleneck dan batas throughput efektif</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>C. Strategi sistematis memangkas waktu siklus sebesar 10%–30%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan perbaikan praktis dari biaya terendah hingga modifikasi mekanik tanpa mengorbankan keselamatan maupun umur mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Hapus titik henti fine yang tidak perlu (blending)</li>
    <li>2. Ganti MoveL udara menjadi MoveJ</li>
    <li>3. Tumpang-tindih perintah pra-buka/tutup gripper di udara</li>
    <li>4. Perpendek langkah angkat/pendekatan dan atur ulang tata letak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>c</sub></em> = waktu siklus bersih per unit [s/unit]; <em>T<sub>takt</sub></em> = laju permintaan lini [s/unit]; <em>Q<sub>shift</sub></em> = keluaran per giliran kerja [unit/shift]; <em>CAPEX</em> = investasi modal awal [Rp]; <em>ΔOpex</em> = penghematan biaya operasi tahunan [Rp/tahun]; <em>PP</em> = <em>Payback Period</em> [tahun].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan satu perubahan dalam satu waktu, lalu ukur ulang rata-rata 10 siklus berturut-turut dan catat perubahan arus/suhu motor untuk memastikan tidak ada kelebihan beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengaktifkan perintah buka gripper 0,08 s sebelum robot mencapai titik pelepasan final dan menambahkan blending 30 mm di titik transit udara sering kali menghemat 0,25–0,40 s per siklus tanpa biaya perangkat keras baru.</p>
  <p><strong>Latihan:</strong> Urutkan tiga tindakan optimasi dari yang paling aman dan berbiaya terendah untuk sebuah sel pick-and-place yang saat ini kurang 8% dari target output harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modifikasi perangkat keras motor servo.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 16.B (<em>Menentukan bottleneck dan batas throughput efektif</em>) dan memasok parameter masukan untuk Bab 16.D (<em>Menghitung OEE khusus sel robot industri</em>). Rujukan: [S11] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>Payback Period</em> hanya dari harga unit robot dengan mengabaikan biaya pagar pengaman, PLC keselamatan, instalasi utilitas, pelatihan operator, dan revisi jig.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung OEE khusus sel robot industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kinerja nyata sel selama operasi produksi normal menggunakan tiga pilar Availability, Performance, dan Quality.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi downtime terencana versus tidak terencana</li>
    <li>Kinerja nyata dibanding ideal cycle time</li>
    <li>Pengurangan produk reject akibat salah jepit atau las cacat</li>
    <li>Penggunaan papan catatan produksi untuk menemukan akar masalah utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>c</sub></em> = waktu siklus bersih per unit [s/unit]; <em>T<sub>takt</sub></em> = laju permintaan lini [s/unit]; <em>Q<sub>shift</sub></em> = keluaran per giliran kerja [unit/shift]; <em>CAPEX</em> = investasi modal awal [Rp]; <em>ΔOpex</em> = penghematan biaya operasi tahunan [Rp/tahun]; <em>PP</em> = <em>Payback Period</em> [tahun].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>OEE = Availability × Performance × Quality. Availability = Waktu_Jalan / Waktu_Terencana; Performance = (Jumlah_Total × T_ideal) / Waktu_Jalan; Quality = Jumlah_Baik / Jumlah_Total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dalam shift 450 menit terencana, sel mengalami 45 menit downtime (Availability = 405/450 = 90,0%), memproduksi 7.800 unit pada siklus ideal 3,0 s (Performance = 23.400/24.300 = 96,3%), dan 7.644 unit lolos mutu (Quality = 98,0%). Hasil OEE = 0,90 × 0,963 × 0,98 = 84,9%.</p>
  <p><strong>Latihan:</strong> Identifikasi pilar OEE mana yang paling mendesak diperbaiki bila Availability 96%, Performance 95%, tetapi Quality hanya 82% karena banyak kotak penyok.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi pelaporan ERP keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 16.C (<em>Strategi sistematis memangkas waktu siklus sebesar 10%–30%</em>) dan memasok parameter masukan untuk Bab 16.E (<em>Evaluasi kelayakan tekno-ekonomi (ROI dan Payback Period sederhana)</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Menghitung OEE khusus sel robot industri</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi kelayakan tekno-ekonomi (ROI dan Payback Period sederhana)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perkiraan pengembalian modal sel robot dari penghematan waktu siklus, pengurangan cacat, dan penataan ulang tenaga kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya modal total (robot, efektor, pagar, integrasi, pelatihan)</li>
    <li>Penghematan tahunan operasional dan pengurangan scrap</li>
    <li>Perhitungan sederhana Payback Period = CAPEX / Penghematan_Tahunan</li>
    <li>Kualitas ergonomi dan keselamatan sebagai nilai tambah non-tunai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>c</sub></em> = waktu siklus bersih per unit [s/unit]; <em>T<sub>takt</sub></em> = laju permintaan lini [s/unit]; <em>Q<sub>shift</sub></em> = keluaran per giliran kerja [unit/shift]; <em>CAPEX</em> = investasi modal awal [Rp]; <em>ΔOpex</em> = penghematan biaya operasi tahunan [Rp/tahun]; <em>PP</em> = <em>Payback Period</em> [tahun].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan seluruh biaya investasi awal hingga serah terima SAT (jangan hanya harga unit robot). 2. Kurangkan biaya perawatan tahunan dari penghematan kotor tahunan. 3. Hitung titik impas dalam satuan tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk investasi total sel CAPEX = Rp1,20 miliar (manipulator Rp480 juta atau 40%, efektor/jig/pagar/integrasi Rp720 juta atau 60%) dengan penghematan tahunan bersih Rp480 juta/tahun, Payback Period sederhana = 1,20 / 0,48 = 2,50 tahun (30 bulan) dan ROI tahunan sederhana = 40%.</p>
  <p><strong>Latihan:</strong> Mengapa hanya membandingkan harga beli manipulator robot tanpa memasukkan biaya end-effector dan sistem pengaman dapat menyebabkan kesalahan anggaran proyek yang besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema sewa pembiayaan atau insentif pajak korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 16.D (<em>Menghitung OEE khusus sel robot industri</em>) dan memasok parameter masukan untuk Bab 17.A (<em>Pelaksanaan Factory Acceptance Test (FAT) yang ketat</em>). Rujukan: [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>Payback Period</em> hanya dari harga unit robot dengan mengabaikan biaya pagar pengaman, PLC keselamatan, instalasi utilitas, pelatihan operator, dan revisi jig.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Commissioning, FAT, SAT, dan Pemecahan Masalah</h2></summary>

<p><strong>Catatan:</strong> Menyusun daftar periksa verifikasi sistematis dari pengujian pabrik hingga lantai produksi serta panduan diagnostik cepat gangguan sel robot.</p>

  <details>
  <summary><h3>A. Pelaksanaan Factory Acceptance Test (FAT) yang ketat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji fungsionalitas, keselamatan, dan ketahanan sel di fasilitas integrator sebelum unit dibongkar dan dikirim ke pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi semua fungsi E-Stop, pintu interlock, dan tirai cahaya</li>
    <li>Uji siklus kontinu tanpa henti minimal 4 jam</li>
    <li>Pemeriksaan kesesuaian dokumentasi manual, skema elektrik, dan cadangan program</li>
    <li>Pencatatan daftar temuan minor (punch list) sebelum pengiriman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Pelaksanaan Factory Acceptance Test (FAT) yang ketat</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 17.A</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan daftar periksa uji satu per satu bersama wakil pelanggan. 2. Uji setiap kondisi gagal (putus udara, benda hilang, pintu dibuka paksa). 3. Dokumentasikan foto dan video nilai throughput aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu kali simulasi putus udara saat FAT mengungkap bahwa katup penahan vakum tidak terpasang sesuai skema; perbaikan dilakukan di bengkel integrator dalam 2 jam dibanding tertunda berhari-hari di lantai pabrik pelanggan.</p>
  <p><strong>Latihan:</strong> Tuliskan lima item uji keselamatan yang wajib lolos 100% dan tidak boleh ditunda sebagai catatan minor saat FAT.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul denda keterlambatan kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 16.E (<em>Evaluasi kelayakan tekno-ekonomi (ROI dan Payback Period sederhana)</em>) dan memasok parameter masukan untuk Bab 17.B (<em>Instalasi lokasi dan Site Acceptance Test (SAT)</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Pelaksanaan Factory Acceptance Test (FAT) yang ketat</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>B. Instalasi lokasi dan Site Acceptance Test (SAT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan sel terpasang rata, terhubung kuat ke lantai dan utilitas, serta mencapai target produksi menggunakan bahan baku asli pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan perataan (leveling) dan torsi baut angkur lantai</li>
    <li>Verifikasi ulang jarak aman dan pemindaian sensor pasca-instalasi</li>
    <li>Uji produksi bertahap dengan bahan baku dan fluktuasi asli</li>
    <li>Penyerahan berkas backup akhir dan pelatihan operator shift</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Instalasi lokasi dan Site Acceptance Test (SAT)</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 17.B</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kencangkan baut angkur sesuai torsi spesifikasi dan beri tanda cat garis (witness mark). 2. Lakukan uji ulang jarak aman ISO 13855 karena lantai lokasi dapat memengaruhi waktu henti atau pantulan cahaya. 3. Jalankan uji produksi penuh bersama operator asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggunaan benda kerja aktual saat SAT sering kali mengungkap variasi dimensi atau residu oli permukaan yang tidak muncul saat memakai sampel bersih ketika FAT.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa tanda cat garis (witness mark) pada baut angkur dasar robot berguna selama inspeksi bulanan tim perawatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perizinan bangunan pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 17.A (<em>Pelaksanaan Factory Acceptance Test (FAT) yang ketat</em>) dan memasok parameter masukan untuk Bab 17.C (<em>Panduan diagnostik gangguan umum pada end-effector dan sel</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Instalasi lokasi dan Site Acceptance Test (SAT)</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>C. Panduan diagnostik gangguan umum pada end-effector dan sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pendekatan eliminasi berurutan untuk menemukan akar masalah gangguan gripper, vakum, TCP, dan sinyal komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala benda jatuh atau selip (tekanan, keausan bantalan, percepatan)</li>
    <li>Gejala robot berhenti diam menunggu sinyal (periksa layar I/O dan handshake)</li>
    <li>Gejala posisi melenceng tiba-tiba (jig geser, TCP bengkok, zeroing hilang)</li>
    <li>Penggunaan mode langkah tunggal untuk isolasi titik gangguan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Panduan diagnostik gangguan umum pada end-effector dan sel</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 17.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati kode alarm dan simpan tangkapan layar sebelum melakukan reset. 2. Periksa kondisi fisik (tekanan udara, selang terlipat, sensor kotor) sebelum mengubah angka program. 3. Uji satu subsistem terisolasi untuk memastikan akar masalah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika robot berhenti di atas konveyor tanpa alarm keras, pemeriksaan tabel I/O dalam 10 detik langsung memperlihatkan sinyal Part_Ready belum aktif akibat lensa sensor fotolistrik tertutup debu kardus.</p>
  <p><strong>Latihan:</strong> Susun tiga kemungkinan penyebab paling awal yang harus diperiksa secara berurutan bila sebuah gripper vakum tiba-tiba sering gagal mengangkat kardus pada pertengahan shift.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan papan sirkuit daya pengontrol servo.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 17.B (<em>Instalasi lokasi dan Site Acceptance Test (SAT)</em>) dan memasok parameter masukan untuk Bab 17.D (<em>Strategi pemeliharaan preventif dan daftar suku cadang kritis</em>). Rujukan: [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Panduan diagnostik gangguan umum pada end-effector dan sel</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Strategi pemeliharaan preventif dan daftar suku cadang kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal inspeksi harian, mingguan, bulanan, dan tahunan agar keandalan sel tetap terjaga tanpa kejutan downtime panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan harian sensor optik, lensa visi, dan filter udara</li>
    <li>Pemeriksaan bulanan kekencangan baut flensa, dress pack, dan witness mark</li>
    <li>Jadwal penggantian oli/gemuk gear dan baterai encoder tahunan</li>
    <li>Penyimpanan suku cadang aus cepat (bantalan jari, mangkuk vakum, kabel fleksibel)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Strategi pemeliharaan preventif dan daftar suku cadang kritis</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 17.D</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan perawatan berdasarkan periode waktu dan jam operasi pengontrol. 2. Simpan minimal 1 set lengkap barang habis pakai (mangkuk vakum, jari elastomer, sakelar pintu) di gudang lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggantian baterai encoder secara preventif sebelum jatuh tempo tahunan mencegah hilangnya data titik nol (mastering/zeroing) yang dapat menghentikan produksi selama satu shift penuh.</p>
  <p><strong>Latihan:</strong> Daftar empat suku cadang kritis berbiaya rendah yang wajib selalu tersedia di lemari perawatan sel palletizing vakum.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem manajemen perawatan CMMS.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 17.C (<em>Panduan diagnostik gangguan umum pada end-effector dan sel</em>) dan memasok parameter masukan untuk Bab 17.E (<em>Dokumentasi teknis akhir dan serah terima pelatihan operator</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Strategi pemeliharaan preventif dan daftar suku cadang kritis</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi teknis akhir dan serah terima pelatihan operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tim pabrik mampu mengoperasikan, membersihkan, dan memulihkan sel secara mandiri pasca-proyek selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambar mekanik 2D/3D, skema pneumatik, dan diagram pengkabelan</li>
    <li>Tabel ICD sinyal dan arsip cadangan program terbaru</li>
    <li>Prosedur standar operasi (SOP) singkat bergambar di luar pagar</li>
    <li>Kurikulum pelatihan terpisah untuk operator produksi dan teknisi perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>F<sub>lock</sub></em> = kapasitas gaya kunci mekanik [N]; <em>M<sub>cap</sub></em> = batas momen lentur antarmuka [N·m]; <em>t<sub>swap</sub></em> = waktu siklus pergantian alat [s]; <em>PL<sub>interlock</sub></em> = tingkat kinerja interlock anti-lepas (ISO 13849-1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempelkan kartu panduan pemulihan cepat dan lokasi tombol E-Stop tepat di samping panel operator. 2. Berikan latihan praktik langsung pada skenario gangguan umum sebelum tanda tangan berita acara SAT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sel yang dilengkapi SOP pemulihan visual satu halaman di pintu panel menurunkan waktu rata-rata perbaikan (MTTR) gangguan kecil dari 25 menit menjadi di bawah 5 menit pada shift malam.</p>
  <p><strong>Latihan:</strong> Bandingkan tiga topik pelatihan yang harus diprioritaskan bagi operator produksi dibanding teknisi perawatan listrik/mekanik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi kompetensi operator tingkat nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 17.D (<em>Strategi pemeliharaan preventif dan daftar suku cadang kritis</em>) dan memasok parameter masukan untuk Bab 18.A (<em>Studi kasus 1: Sel pick-and-place cepat dengan panduan visi 2D</em>). Rujukan: [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan katup pelepas <em>tool changer</em> langsung ke DO standar tanpa interlock ganda berbasis sensor kehadiran dok, sehingga berisiko alat terlepas di udara saat robot bergerak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu — Integrasi Sel Robot Multi-Komponen</h2></summary>

<p><strong>Catatan:</strong> Menyatukan seluruh konsep dari Bab 1–17 pada tiga studi kasus industri realistis mulai dari definisi kebutuhan hingga validasi akhir.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Sel pick-and-place cepat dengan panduan visi 2D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang dan memverifikasi satu sel penyortiran komponen logam 2,5 kg dari konveyor menuju palet sortir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi kebutuhan target 1.000 pcs/jam</li>
    <li>Pemilihan gripper paralel pneumatik berdasar gaya 178,10 N</li>
    <li>Jarak aman tirai cahaya ISO 13855 = 512,0 mm</li>
    <li>Pencapaian output efektif 1.037,3 pcs/jam pada OEE 85%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>FOV</em> = bidang pandang kamera [mm × mm]; <em>res</em> = resolusi piksel efektif [mm/px]; <em>F<sub>z</sub>, T<sub>z</sub></em> = gaya dan torsi sumbu sensor pergelangan [N, N·m]; <em>f<sub>s</sub></em> = frekuensi cuplik sinyal [Hz].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya jepit dan pilih flensa ISO 9409-1. 2. Susun layout berbentuk U sudut sapuan kecil. 3. Validasi jarak tirai cahaya dan waktu siklus 8 segmen sebelum eksekusi FAT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kombinasi gripper paralel 2-jari (F_min = 178,10 N), lampu latar visi 2D, blending udara 30 mm, dan tirai cahaya resolusi 30 mm pada jarak 512,0 mm menghasilkan sel ringkas dengan target keluaran 1.037,3 pcs/jam terlampaui aman.</p>
  <p><strong>Latihan:</strong> Evaluasi bagaimana perubahan material benda kerja dari baja ke aluminium berlapis oli memengaruhi pilihan lapisan jari dan nilai gaya jepit minimum pada studi kasus ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuatan kode program pengontrol spesifik merek.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 17.E (<em>Dokumentasi teknis akhir dan serah terima pelatihan operator</em>) dan memasok parameter masukan untuk Bab 18.B (<em>Studi kasus 2: Sel palletizing kardus dua stasiun otomatis</em>). Rujukan: [S4] [S6b] [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pencahayaan sekitar pabrik masuk langsung ke FOV kamera tanpa pelindung lampu/filter sehingga akurasi deteksi posisi berubah antara sif siang dan malam.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Sel palletizing kardus dua stasiun otomatis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sel akhir lini pengemasan berisi 96 kotak per palet dengan target 7,5 palet/jam menggunakan robot 6-sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan 4 mangkuk vakum Ø80 mm berkapasitas 1.206,37 N</li>
    <li>Pola susunan 12 kotak × 8 lapis dengan slip sheet</li>
    <li>Tata letak 2 stasiun palet agar pergantian palet tanpa berhenti</li>
    <li>Perhitungan laju aktual 8,00 palet/jam (768,0 kotak/jam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>v<sub>conv</sub></em> = kecepatan linier konveyor [m/s]; <em>res<sub>enc</sub></em> = resolusi enkoder [pulsa/mm]; <em>t<sub>sync</sub></em> = jendela waktu sinkronisasi tangkap [s]; <em>N<sub>box</sub></em> = kapasitas tumpukan per palet [unit/palet].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi gaya vakum pada skenario akselerasi horizontal terburuk. 2. Atur konveyor masuk dengan stopper berpasangan dan light curtain bermuting. 3. Simulasikan akses lapisan ke-8 dan uji skenario putus udara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan kapasitas angkat vakum 1.206,37 N terhadap kebutuhan terberat 427,44 N (benda 12 kg), serta total waktu palet 450,0 s, sel ini memenuhi target 7,5 palet/jam dengan margin aman yang nyaman.</p>
  <p><strong>Latihan:</strong> Identifikasi dua modifikasi tata letak atau end-effector yang dapat ditempuh apabila pabrik menaikkan target menjadi 11 palet/jam di masa depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan struktur rak gudang bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 18.A (<em>Studi kasus 1: Sel pick-and-place cepat dengan panduan visi 2D</em>) dan memasok parameter masukan untuk Bab 18.C (<em>Studi kasus 3: Sel machine tending dual-gripper melayani dua CNC</em>). Rujukan: [S6b] [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengompensasi jeda latensi kamera/enkoder terhadap kecepatan konveyor saat robot mulai turun menjemput benda kerja bergerak.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Sel machine tending dual-gripper melayani dua CNC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai arsitektur sel pemuatan dua mesin CNC dengan siklus mesin 120 s dan waktu tukar benda 12 s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio utilisasi satu CNC 90,9% dan robot 9,1%</li>
    <li>Pemakaian dual-gripper dengan konfirmasi air blow dan part seating</li>
    <li>Pagar fisik dengan guard locking selama spindel berputar</li>
    <li>Integrasi laci stok 6 tingkat untuk operasi tanpa awak 4 jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>s<sub>stroke</sub></em> = langkah buka-tutup rahang per jari [mm]; <em>F<sub>grip</sub></em> = gaya jepit nominal pada titik referensi jari [N]; <em>L<sub>arm</sub></em> = jarak titik kontak benda dari sumbu rahang [mm]; <em>t<sub>act</sub></em> = waktu aktuasi buka/tutup [s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi diagram Gantt tumpang tindih dua mesin. 2. Pastikan protokol interlock pintu dan chuck mematuhi prinsip fail-safe. 3. Verifikasi torsi flensa terhadap bobot dua benda ditambah dual-gripper.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan satu robot melayani dua mesin CNC bergantian, utilisasi robot meningkat mendekati 18%–22% sementara waktu tunggu kedua mesin tetap rendah, sehingga biaya investasi sel per mesin CNC turun hampir separuh.</p>
  <p><strong>Latihan:</strong> Hitung dampak penambahan satu mesin CNC ketiga terhadap risiko tabrakan jadwal apabila waktu bongkar-muat tetap 12 s dan waktu jalan mesin tetap 120 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan G-code pemesinan CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 18.B (<em>Studi kasus 2: Sel palletizing kardus dua stasiun otomatis</em>) dan memasok parameter masukan untuk Bab 18.D (<em>Perbandingan ketidaksesuaian umum saat integrasi pertama kali</em>). Rujukan: [S2b] [S10] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jari gripper terlalu panjang melebihi batas lengan momen rekomendasi pabrikan sehingga pin panduan cepat aus dan gaya jepit aktual turun di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan ketidaksesuaian umum saat integrasi pertama kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum lima jebakan desain berulang yang sering terjadi di proyek sel robot perdana beserta cara pencegahannya sejak tahap konsep.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meremehkan torsi dinamis akibat lengan alat terlalu panjang</li>
    <li>Lupa menyediakan ruang pemeliharaan dan titik LOTO luar pagar</li>
    <li>Menyalin hasil simulasi OLP tanpa kalibrasi 3-titik jig</li>
    <li>Mengabaikan kebutuhan udara pembersih dan pelindung percikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>M<sub>dyn</sub></em> = momen torsi dinamis akibat lengan alat [N·m]; <em>ΔC</em> = pembengkakan biaya revisi terhadap anggaran awal [%]; <em>Δt<sub>SAT</sub></em> = deviasi jadwal uji terima di lokasi [minggu].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa tinjauan desain (Design Review) sebelum pemesanan komponen panjang (lead time lama) untuk menangkap kelima jebakan ini di atas kertas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel pick-and-place perdana dengan nilai kontrak Rp950 juta, pengabaian verifikasi torsi dinamis saat tinjauan desain memicu revisi braket adaptor dan jalur dress pack senilai Rp85 juta (8,9% anggaran) serta keterlambatan SAT selama 2 minggu karena waktu tunggu pemesinan ulang pelat flensa.</p>
  <p><strong>Latihan:</strong> Pilih dua jebakan dari daftar di atas yang paling relevan dengan proyek otomasi pabrik skala menengah dan susun tindakan pencegahannya di fase desain konsep.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sengketa hukum pengadaan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 18.C (<em>Studi kasus 3: Sel machine tending dual-gripper melayani dua CNC</em>) dan memasok parameter masukan untuk Bab 18.E (<em>Daftar periksa kesiapan produksi (Production Readiness Checklist)</em>). Rujukan: [S2b] [S11] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda tinjauan desain (<em>Design Review</em>) hingga komponen dengan waktu tunggu panjang sudah dipesan sehingga revisi braket dan <em>dress pack</em> menumpuk di tahap instalasi.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan produksi (Production Readiness Checklist)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan alat evaluasi ringkas untuk memastikan sel benar-benar layak beralih dari proyek integrasi menuju operasi harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesiapan mekanik, TCP terkalibrasi, dan torsi baut terverifikasi</li>
    <li>Kesiapan keselamatan (ISO 10218-2, ISO 13855, PL d) tuntas diuji</li>
    <li>Kesiapan dokumen ICD, cadangan program, dan suku cadang</li>
    <li>Kesiapan tim operator shift dan teknisi perawatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>t<sub>scan</sub></em> = waktu pindai siklus PLC [ms]; <em>t<sub>lat</sub></em> = latensi komunikasi <em>fieldbus</em> [ms]; <em>DI/DO</em> = sinyal digital masuk/keluar 24 VDC; <em>watchdog</em> = penghitung detak pengawas koneksi aktif [ms].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap item dengan status Lulus/Tunda/Gagal. 2. Pastikan nol item keselamatan berada pada status Tunda sebelum izin operasi komersial diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada serah terima sel palletizing dua stasiun, kriteria kelulusan Production Readiness mensyaratkan 0 item kritis kategori PL d berstatus Tunda, deviasi kalibrasi TCP &lt; 0,3 mm pada 30 siklus uji, verifikasi waktu henti E-stop sesuai batas ISO 13855, dan uji ketahanan operasi otomatis selama 4 jam penuh tanpa alarm.</p>
  <p><strong>Latihan:</strong> Tambahkan tiga kriteria khusus untuk daftar periksa kesiapan produksi apabila sel yang dibangun adalah sel pengecatan di area mudah terbakar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit keuangan akhir proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 18.D (<em>Perbandingan ketidaksesuaian umum saat integrasi pertama kali</em>) dan memasok parameter masukan untuk Bab 19.A (<em>Evolusi standar keselamatan: ISO 10218-1/2:2011 menuju edisi 2025</em>). Rujukan: [S2b] [S6b] [S7].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme <em>watchdog</em> dan status <em>handshake</em> saat terjadi gangguan jaringan sehingga robot terus melanjutkan gerakan terakhir tanpa menunggu izin ulang dari PLC sel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis, Transisi Standar Baru, dan Arah Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Menyimpulkan evolusi keselamatan ISO 10218 edisi 2025, tren integrasi digital twin dan robot cerdas, serta peta belajar lanjutan di dalam seri.</p>

  <details>
  <summary><h3>A. Evolusi standar keselamatan: ISO 10218-1/2:2011 menuju edisi 2025</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti pembaruan utama edisi terbaru ISO 10218 terkait penggabungan aturan robot kolaboratif, keselamatan siber dasar, dan klasifikasi fungsi keselamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyatuan ketentuan ISO/TS 15066 ke dalam ISO 10218-1 dan 10218-2 edisi 2025</li>
    <li>Penekanan baru pada proteksi siber jaringan kontroler sel</li>
    <li>Pembaruan klasifikasi tingkat kinerja fungsi keselamatan</li>
    <li>Dampak pada dokumentasi penilaian risiko integrator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>PL</em> = <em>Performance Level</em> (a–e, ISO 13849-1:2023); <em>MTTF<sub>d</sub></em> = waktu rata-rata ke kegagalan berbahaya [tahun]; <em>DC</em> = cakupan diagnostik [%]; <em>CCF</em> = kegagalan penyebab bersama (skor ≥ 65); <em>P<sub>limit</sub></em> = batas gaya/tekanan kontak kolaboratif (ISO/TS 15066).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa edisi standar yang disyaratkan pada kontrak proyek pelanggan dan otoritas setempat. 2. Perbarui templat penilaian risiko dan daftar periksa FAT agar selaras dengan transisi edisi 2025.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penerapan ISO 10218:2025 menghilangkan kebingungan pemisahan antara aturan robot industri biasa dan cobot karena seluruh persyaratan gaya kontak PFL kini diselaraskan langsung di dalam satu rangkaian standar.</p>
  <p><strong>Latihan:</strong> Mengapa penting mencantumkan tahun edisi standar (misalnya 2011 atau 2025) di dalam spesifikasi kebutuhan teknis proyek sel robot baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi keamanan siber jaringan enterprise penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 18.E (<em>Daftar periksa kesiapan produksi (Production Readiness Checklist)</em>) dan memasok parameter masukan untuk Bab 19.B (<em>Digital twin, OLP adaptif, dan pemeliharaan prediktif sel</em>). Rujukan: [S1b] [S2b] [S3].</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan syarat <em>Performance Level</em> (misalnya memasang komponen PL c pada fungsi yang wajib PL d) tanpa verifikasi perhitungan SISTEMA atau validasi jarak henti aktual.</p>

  </details>

  <details>
  <summary><h3>B. Digital twin, OLP adaptif, dan pemeliharaan prediktif sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bagaimana integrasi data arus motor, siklus vakum, dan model 3D membantu mengantisipasi kerusakan sebelum lini berhenti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan tren waktu bangun vakum untuk mendeteksi keausan bibir mangkuk</li>
    <li>Pemantauan perubahan arus sumbu untuk mendeteksi gesekan gear</li>
    <li>Simulasi ulang skenario perubahan produk secara cepat tanpa downtime</li>
    <li>Batasan ketersediaan data dan biaya sensor tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em><sup>B</sup>T<sub>T</sub></em> = matriks transformasi homogen 4×4 dari basis robot ke TCP; <em>e<sub>TCP</sub></em> = galat posisi hasil kalibrasi 4-titik [mm]; <em>WObj</em> = sistem koordinat benda kerja (<em>work object</em>); <em>Δt<sub>sim</sub></em> = selisih waktu siklus simulasi terhadap aktual [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari data yang sudah tersedia di pengontrol (jam jalan, arus, suhu motor, hitungan siklus katup). 2. Tetapkan ambang peringatan tren sebelum membangun sistem analitik kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kenaikan bertahap waktu bangun vakum dari 0,15 s menjadi 0,32 s selama dua minggu menjadi indikator awal retak mikro pada bibir mangkuk sehingga penggantian dapat dijadwalkan sebelum terjadi jatuh barang.</p>
  <p><strong>Latihan:</strong> Sebutkan dua parameter sederhana yang sudah tersedia di dalam sel robot standar dan dapat dipakai untuk peringatan dini perawatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan model kecerdasan buatan mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 19.A (<em>Evolusi standar keselamatan: ISO 10218-1/2:2011 menuju edisi 2025</em>) dan memasok parameter masukan untuk Bab 19.C (<em>Integrasi robot bergerak otonom (AMR) dan mobile manipulator</em>). Rujukan: [S11] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai panjang TCP dari gambar CAD mentah tanpa melakukan kalibrasi 4-titik setelah alat terpasang, sehingga rotasi di sekitar ujung alat melenceng dari pusat kerja.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi robot bergerak otonom (AMR) dan mobile manipulator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peluang penggabungan manipulasi tetap dengan transportasi otonom sebagai langkah lanjutan pasca-otomatisasi sel statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan tata letak antara sel tetap dan mobile manipulator</li>
    <li>Tantangan kalibrasi ulang posisi meja setiap kali AMR merapat</li>
    <li>Koordinasi pengisian daya baterai dan keselamatan ruang bersama</li>
    <li>Kapan sel tetap tetap jauh lebih ekonomis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Integrasi robot bergerak otonom (AMR) dan mobile manipulator</em> = parameter desain, antarmuka, dan kriteria verifikasi operasional untuk integrasi sel robot industri pada <em>Bab 19.C</em> sesuai acuan ISO 10218-2:2025 [S2b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kestabilan posisi docking fisik atau visi penuntun di setiap stasiun. 2. Evaluasi laju produksi; untuk laju tinggi di satu titik, sel tetap selalu unggul kecepatan dan kekakuannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mobile manipulator membantu pabrik dengan puluhan mesin tersebar yang masing-masing hanya butuh diisi ulang satu kali per jam, sehingga biaya satu robot dapat dibagi ke lebih banyak stasiun.</p>
  <p><strong>Latihan:</strong> Berikan satu alasan teknis mengapa AMR dengan lengan kolaboratif belum mampu menggantikan robot palletizing tetap berpayload 180 kg pada lini minuman cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemetaan dan lokalisasi SLAM.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 19.B (<em>Digital twin, OLP adaptif, dan pemeliharaan prediktif sel</em>) dan memasok parameter masukan untuk Bab 19.D (<em>Ringkasan kerangka pengambilan keputusan integrator sel</em>). Rujukan: [S2b] [S3] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan parameter <em>Integrasi robot bergerak otonom (AMR) dan mobile manipulator</em> dari proyek sebelumnya secara langsung tanpa memverifikasi ulang beban puncak aktual, toleransi pemasangan, dan batas keselamatan sel target.</p>

  </details>

  <details>
  <summary><h3>D. Ringkasan kerangka pengambilan keputusan integrator sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh rumus dan gerbang verifikasi utama buku ini dalam satu urutan logis desain sel dari awal sampai selesai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kerja: Kebutuhan Output → Efektor Akhir → Tata Letak → Pengaman → Antarmuka → Simulasi → Uji FAT/SAT</li>
    <li>Tujuh angka kunci yang wajib dihitung ulang di setiap proyek</li>
    <li>Pentingnya menjaga keseimbangan kecepatan, keandalan, dan keamanan</li>
    <li>Pencatatan asumsi rekayasa pada berkas proyek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Boundary Scope</em> = batas tanggung jawab teknis antar-rumpun seri Teknik Mesin (Integrasi Sel Robot vs. Otomasi PLC/SCADA vs. Pengelasan vs. Sensor/Aktuator); <em>ICD</em> = dokumen serah terima antarmuka lintas disiplin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bekukan data benda kerja dan target takt time. 2. Pilih dan hitung keamanan efektor akhir. 3. Rancang tata letak, jarak aman ISO 13855, dan peta sinyal ICD. 4. Validasi lewat OLP lalu buktikan melalui FAT dan SAT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Integrasi yang sukses mengikuti urutan disiplin: tidak pernah memilih pagar atau menulis baris program sebelum payload, torsi flensa, gaya pegang aman, dan waktu siklus bottleneck selesai diverifikasi.</p>
  <p><strong>Latihan:</strong> Susun satu lembar ringkasan alur keputusan 7 langkah yang siap ditempel di papan kerja tim perancang sel otomasi pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup topik baru di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung hasil Bab 19.C (<em>Integrasi robot bergerak otonom (AMR) dan mobile manipulator</em>) dan memasok parameter masukan untuk Bab 19.E (<em>Jembatan ke buku dan rumpun terkait dalam seri Teknik Mesin</em>). Rujukan: [S2b] [S4] [S6b] [S10] [S11] [S12].</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur tanggung jawab integrasi sel robot dengan perancangan internal PLC/SCADA atau metalurgi las dalam satu dokumen tanpa batas ICD yang jelas.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke buku dan rumpun terkait dalam seri Teknik Mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca ke buku pendamping yang tepat saat kebutuhan proyek melampaui batas cakupan buku integrasi sel ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rujukan ke rumpun PLC, SCADA, dan Otomasi Pabrik untuk pemrograman pengendali lini</li>
    <li>Rujukan ke rumpun Pengelasan dan Penyambungan untuk metalurgi dan parameter las</li>
    <li>Rujukan ke rumpun Sensor dan Aktuator untuk prinsip transduser tingkat lanjut</li>
    <li>Penutup dan rekomendasi praktik langsung di proyek nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Boundary Scope</em> = batas tanggung jawab teknis antar-rumpun seri Teknik Mesin (Integrasi Sel Robot vs. Otomasi PLC/SCADA vs. Pengelasan vs. Sensor/Aktuator); <em>ICD</em> = dokumen serah terima antarmuka lintas disiplin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi masalah yang dihadapi (logika lini vs fisika pengelasan vs prinsip sensor). 2. Lanjutkan membaca pada buku pendamping yang sesuai rumpunnya tanpa mencampur tanggung jawab desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Insinyur yang telah menguasai integrasi sel robot ini dapat langsung bekerja sama secara efektif dengan insinyur otomasi dari rumpun PLC, SCADA, dan Otomasi Pabrik serta insinyur dari rumpun Pengelasan dan Penyambungan ketika membangun lini perakitan otomotif terpadu.</p>
  <p><strong>Latihan:</strong> Tentukan rumpun buku pendamping mana yang harus dibuka bila tim Anda perlu: (a) menulis fungsi PID di PLC, (b) memilih kawat las baja tahan karat, dan (c) memahami fisika sel beban strain gauge.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi teknis dari rumpun buku pendamping tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup buku ini melanjutkan sintesis keputusan dari Bab 19.D (<em>Ringkasan kerangka pengambilan keputusan integrator sel</em>) dan mengarahkan pembaca ke buku pendamping pada rumpun <em>PLC, SCADA, dan Otomasi Pabrik</em>, <em>Pengelasan dan Penyambungan</em>, serta <em>Sensor dan Aktuator</em>. Rujukan: [S1b] [S2b] [S11].</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur tanggung jawab integrasi sel robot dengan perancangan internal PLC/SCADA atau metalurgi las dalam satu dokumen tanpa batas ICD yang jelas.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li><strong>[S1a]</strong> ISO 10218-1:2011 — <em>Robots and robotic devices — Safety requirements for industrial robots — Part 1: Robots</em>. International Organization for Standardization.</li>
  <li><strong>[S1b]</strong> ISO 10218-1:2025 — <em>Robotics — Safety requirements — Part 1: Industrial robots</em>. International Organization for Standardization.</li>
  <li><strong>[S2a]</strong> ISO 10218-2:2011 — <em>Robots and robotic devices — Safety requirements for industrial robots — Part 2: Robot systems and integration</em>. International Organization for Standardization.</li>
  <li><strong>[S2b]</strong> ISO 10218-2:2025 — <em>Robotics — Safety requirements — Part 2: Industrial robot applications and robot cells</em>. International Organization for Standardization.</li>
  <li><strong>[S3]</strong> ISO/TS 15066:2016 — <em>Robots and robotic devices — Collaborative robots</em>. International Organization for Standardization.</li>
  <li><strong>[S4]</strong> ISO 9409-1:2004 — <em>Manipulating industrial robots — Mechanical interfaces — Part 1: Plates</em>. International Organization for Standardization.</li>
  <li><strong>[S5]</strong> ISO 9283:1998 — <em>Manipulating industrial robots — Performance criteria and related test methods</em>. International Organization for Standardization.</li>
  <li><strong>[S6a]</strong> ISO 13855:2010 — <em>Safety of machinery — Positioning of safeguards with respect to the approach speeds of parts of the human body</em>. International Organization for Standardization.</li>
  <li><strong>[S6b]</strong> ISO 13855:2024 — <em>Safety of machinery — Positioning of safeguards with respect to the approach of parts of the human body</em>. International Organization for Standardization.</li>
  <li><strong>[S7]</strong> ISO 13849-1:2023 — <em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>. International Organization for Standardization.</li>
  <li><strong>[S8]</strong> Craig, J. J. (2018). <em>Introduction to Robotics: Mechanics and Control</em> (4th ed.). Pearson.</li>
  <li><strong>[S9]</strong> Siciliano, B., Sciavicco, L., Villani, L., & Oriolo, G. (2009). <em>Robotics: Modelling, Planning and Control</em>. Springer.</li>
  <li><strong>[S10]</strong> Hesse, S., & Monkman, G. (2007). <em>Robot Grippers</em>. Wiley-VCH.</li>
  <li><strong>[S11]</strong> Nof, S. Y. (Ed.). (1999). <em>Handbook of Industrial Robotics</em> (2nd ed.). Wiley.</li>
  <li><strong>[S12]</strong> RoboDK (2024). <em>RoboDK Documentation: Robot Calibration, TCP Definition, and Offline Programming</em>.</li>
</ul>
