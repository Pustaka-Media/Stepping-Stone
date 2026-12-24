<h1>Odometri dan Kinematika Robot Bergerak</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Buku 31 membahas lokomosi dan kinematika robot bergerak di bidang datar SE(2), mencakup konfigurasi penggerak diferensial, kemudi Ackermann (model sepeda), platform omnidirectional/mecanum, serta skid-steer/tracked, kendala non-holonomik, integrasi odometri berbasis encoder roda (Euler, midpoint, dan busur lingkaran eksak), analisis sumber galat sistematis maupun non-sistematis, model gerak probabilistik, kalibrasi UMBmark, fusi sensor encoder dan IMU (filter komplementer dan EKF), pengantar lokalisasi berbasis landmark, pencocokan sapuan LiDAR (ICP/likelihood field), AMCL, pengantar SLAM, serta keselamatan operasi AMR/AGV. Kinematika dan dinamika manipulator rantai terbuka tetap dibahas pada Buku 28-30, sedangkan kendali gerak dan perencanaan lintasan lanjut menjadi cakupan buku berikutnya.</p>

<details>
<summary><h2>Bab 1: Pengantar Robot Bergerak dan Lokomosi Beroda</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini membedakan robot bergerak dari manipulator tetap serta memperkenalkan ragam mekanisme lokomosi roda.</p>

  <details>
  <summary><h3>A. Manipulator tetap vs robot bergerak (mobile robot)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ruang konfigurasi, interaksi lingkungan, dan kendala gerak antara lengan robot tetap dengan platform robot bergerak (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang kerja terbatas manipulator vs ruang operasi terbuka robot bergerak.</li>
    <li>Penggunaan posisi global (x, y, theta) pada bidang datar 2D.</li>
    <li>Ketiadaan sendi tertanam pada lantai sebagai sumber selip dan ketidakpastian.</li>
    <li>Tantangan tambahan: odometri, lokalisasi, navigasi, dan penghindaran rintangan.</li>
    <li>Contoh penerapan AGV, AMR gudang, robot pembersih, dan wahana inspeksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot bergerak tidak terikat pada basis diam sehingga posisinya di dunia nyata (pose) selalu diestimasi relatif terhadap kerangka global menggunakan model gerak dan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pose robot planar: xi_I = [x, y, theta]^T in SE(2), dengan x, y posisi (m) dan theta orientasi hadap (rad).</p>
  <ul>
    <li>Tetapkan kerangka global inersial {I} dan kerangka lokal robot {R}.</li>
    <li>Definisikan sumbu x lokal ke depan arah gerak utama robot.</li>
    <li>Ukur sudut theta berlawanan arah jarum jam dari sumbu X global ke sumbu x lokal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot bergerak berada di x = 2,5 m, y = -1,0 m, menghadap arah +Y global. Tuliskan vektor pose xi_I dalam radian. Kunci jawaban: xi_I = [2,5, -1,0, pi/2]^T.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan konsep dasar robot bergerak di bidang datar 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik transisi dari manipulator Buku 28-30 menuju sistem gerak otonom Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pengukuran putaran roda selalu menjamin posisi global yang eksak seperti encoder sendi lengan robot.</p>
  </details>

  <details>
  <summary><h3>B. Ragam konfigurasi roda dan lokomosi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan jenis roda standar (fixed, steerable, caster, Swedish/mecanum, dan spherical) beserta derajat kebebasan geraknya (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda standar tetap: menggelinding maju-mundur tanpa selip samping.</li>
    <li>Roda kemudi (steerable standard wheel): dapat diarahkan sudut kemudinya.</li>
    <li>Roda caster: poros kemudi berada di luar titik kontak roda.</li>
    <li>Roda omnidirectional (Swedish/mecanum) dengan roller miring di keliling roda.</li>
    <li>Perbandingan daya dukung beban, kesederhanaan kontrol, dan kemampuan lantai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan jenis roda menentukan apakah robot dapat langsung bergerak menyamping (holonomik) atau hanya maju-mundur dan berbelok (non-holonomik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Roda standar memiliki kendala tanpa selip lateral: v_lateral = 0; roda Swedish membebaskan arah gerak sepanjang sumbu roller dengan sudut gamma.</p>
  <ul>
    <li>Identifikasi apakah ruang operasi sempit membutuhkan gerak menyamping tanpa berputar.</li>
    <li>Pertimbangkan kondisi lantai rata (indoor) vs kasar (outdoor).</li>
    <li>Pilih kombinasi roda yang menjamin stabilitas statis minimal tiga titik kontak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Platform gudang mengangkut beban berat 500 kg di lantai beton rata dan hanya bergerak di lorong lurus berbelok 90 derajat. Manakah lebih efisien: differential drive atau mecanum? Kunci jawaban: Differential drive lebih efisien, tahan beban besar, dan bebas keausan roller kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis suspensi atau aktuator hidrolik berat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pilihan kinematika pada Bab 3 sampai Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang roda mecanum di lantai berkerikil atau berlubang sehingga roller tersangkut dan odometri rusak.</p>
  </details>

  <details>
  <summary><h3>C. Stabilitas statis, pusat massa, dan traksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kestabilan poligon penyangga dan batas kemiringan saat robot bergerak membawa beban atau mengerem mendadak (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi poligon penyangga (support polygon) dari titik kontak roda.</li>
    <li>Syarat proyeksi vertikal pusat massa berada di dalam poligon penyangga.</li>
    <li>Perbandingan konfigurasi 3 roda vs 4 roda (kebutuhan suspensi pada 4 roda).</li>
    <li>Pengaruh ketinggian pusat massa saat akselerasi dan pengereman.</li>
    <li>Koefisien gesek statis mu antara roda dan lantai terhadap gaya dorong maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot beroda stabil secara statis apabila garis vertikal dari pusat massanya jatuh di dalam poligon yang dibentuk oleh titik-titik kontak rodanya dengan lantai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya traksi maksimum tanpa selip: F_max = mu * m * g. Batas guling saat akselerasi datar: a_max < (d / h) * g, dengan d jarak mendatar ke roda tepi dan h tinggi pusat massa.</p>
  <ul>
    <li>Proyeksikan pusat massa gabungan robot dan muatan ke bidang lantai.</li>
    <li>Pastikan jarak horizontal d ke tepi poligon cukup aman saat mengerem.</li>
    <li>Periksa apakah roda penggerak menerima beban normal memadai agar tidak selip.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot bermassa m = 20 kg memiliki tinggi pusat massa h = 0,4 m dan jarak roda depan ke pusat massa d = 0,25 m (g = 9,81 m/s^2). Hitung batas perlambatan maksimum sebelum terbalik ke depan. Kunci jawaban: a_max = (0,25 / 0,4) * 9,81 = 6,13 m/s^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis bidang datar statis dan deselerasi linier sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat keselamatan mekanis sebelum perancangan kecepatan maksimum AMR di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan baterai dan muatan berat terlalu tinggi pada dasar roda sempit sehingga robot mudah terguling saat mengerem.</p>
  </details>

  <details>
  <summary><h3>D. Konsep derajat kebebasan dan mobilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan derajat kebebasan pose bidang (3), derajat kebebasan instan (steerability + mobility), dan kemampuan manuver robot (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat mobilitas delta_m dari jumlah kendala roda independen.</li>
    <li>Derajat steerability delta_s dari jumlah roda kemudi aktif independen.</li>
    <li>Derajat manuverabilitas total delta_M = delta_m + delta_s.</li>
    <li>Perbedaan robot diferensial (delta_m = 2, delta_s = 0), mobil Ackermann (delta_m = 1, delta_s = 1), dan omni (delta_m = 3, delta_s = 0).</li>
    <li>Implikasi praktis bagi perencanaan lintasan parkir paralel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mobilitas menyatakan jumlah arah gerak langsung tanpa memutar roda kemudi terlebih dahulu, sedangkan manuverabilitas menambahkan fleksibilitas pengaturan sudut kemudi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta_M = delta_m + delta_s; untuk bidang datar nilai maksimum adalah 3 (x, y, theta independen).</p>
  <ul>
    <li>Hitung jumlah kendala independen tanpa selip lateral dari seluruh roda tetap.</li>
    <li>Kurangkan dari 3 untuk memperoleh delta_m.</li>
    <li>Tambahkan jumlah arah kemudi independen untuk memperoleh delta_M.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot memiliki dua roda penggerak tetap sejajar dan satu roda caster pasif di belakang (differential drive). Tentukan delta_m, delta_s, dan delta_M. Kunci jawaban: delta_m = 2 (maju-mundur dan putar di tempat), delta_s = 0, delta_M = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada mekanisme roda standar bidang datar.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu membedakan kemampuan gerak model Bab 3, Bab 4, dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap robot dengan delta_M = 2 tidak dapat mencapai seluruh titik pose (x, y, theta) di ruangan bebas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan kebutuhan lokomosi aplikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih arsitektur roda paling tepat berdasarkan kriteria manuver, biaya, presisi odometri, dan kondisi lantai (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan differential drive untuk robot indoor sederhana dan AMR gudang.</li>
    <li>Keunggulan Ackermann untuk kendaraan berkecepatan tinggi di luar ruangan.</li>
    <li>Keunggulan omnidirectional/mecanum untuk dok presisi ruang sempit.</li>
    <li>Keunggulan tracked (rantai tank) untuk medan lumpur, pasir, dan tangga.</li>
    <li>Trade-off keandalan odometri terhadap jenis kontak lantai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur lokomosi optimal menyeimbangkan kebutuhan gerak, keandalan mekanik, biaya aktuator, dan akurasi odometri pada lingkungan kerja target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria keputusan: [Ruang gerak sempit?, Kecepatan tinggi?, Lantai tidak rata?, Toleransi biaya & perawatan].</p>
  <ul>
    <li>Daftarkan syarat utama lingkungan dan tugas robot.</li>
    <li>Coret jenis roda yang tidak memenuhi syarat permukaan lantai.</li>
    <li>Pilih konfigurasi paling sederhana yang masih memenuhi target manuver.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot patroli kebun berumput basah harus membawa kamera 10 kg dengan kecepatan 2 m/s dan tidak membutuhkan gerak menyamping. Arsitektur mana yang tepat? Kunci jawaban: Skid-steer 4 roda karet kasar atau tracked ringan (bukan mecanum atau roda kecil keras).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus seleksi konseptual tingkat awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pengantar sebelum masuk ke transformasi kerangka SE(2) di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih platform omni/mecanum mahal untuk tugas lorong lurus yang sebenarnya cukup dilayani differential drive.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kerangka Koordinat dan Transformasi Bidang SE(2)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum aljabar posisi, orientasi, dan kecepatan robot dalam bidang datar 2D sebagai fondasi kinematika seluruh platform beroda.</p>

  <details>
  <summary><h3>A. Matriks rotasi 2D dan transformasi homogen SE(2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan transformasi titik dan vektor antara kerangka global {I} dan kerangka lokal robot {R} menggunakan matriks 3 x 3 (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks rotasi R(theta) berukuran 2 x 2 dan sifat ortogonal R^T = R^(-1).</li>
    <li>Matriks transformasi homogen T in SE(2) yang menggabungkan rotasi dan translasi.</li>
    <li>Konversi kecepatan dari kerangka global xi_dot_I ke kerangka lokal xi_dot_R.</li>
    <li>Menghindari perangkap perubahan sudut melintasi batas +pi dan -pi.</li>
    <li>Kesinambungan konsep dari SE(3) manipulator pada Buku 28.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam robotika bergerak planar, posisi dan orientasi robot direpresentasikan sebagai elemen grup Lie SE(2) yang memetakan koordinat sensor lokal ke peta global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R(theta) = [[cos theta, -sin theta], [sin theta, cos theta]]; xi_dot_R = R_I^R(theta) xi_dot_I, dengan R_I^R = [[cos t, sin t, 0], [-sin t, cos t, 0], [0, 0, 1]].</p>
  <ul>
    <li>Identifikasi posisi (x, y) dan sudut hadap theta robot di kerangka global.</li>
    <li>Bangun matriks R(theta) untuk memutar vektor lokal ke global.</li>
    <li>Gunakan R(theta)^T untuk memutar vektor global ke kerangka lokal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot berada di (1, 2) menghadap theta = pi/2 (+Y global). Sensor depan melihat titik rintangan di p_R = (3, 0)^T m. Tentukan posisi rintangan di kerangka global. Kunci jawaban: p_I = R(pi/2) p_R + [1, 2]^T = [0, 3]^T + [1, 2]^T = [1, 5]^T m.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gerak bidang datar 2D (3 DOF: x, y, theta).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada seluruh persamaan kinematika maju Bab 3 sampai Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan p_R dengan R^T alih-alih R saat mengubah koordinat sensor lokal ke peta global.</p>
  </details>

  <details>
  <summary><h3>B. Kecepatan bodi (twist 2D) dan laju global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan vektor kecepatan lokal robot (v_x, v_y, omega) terhadap laju perubahan pose global (x_dot, y_dot, theta_dot) (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kecepatan maju v_x, kecepatan samping v_y, dan laju belok omega.</li>
    <li>Persamaan kinematika universal dari lokal ke global.</li>
    <li>Persamaan terbalik dari global ke lokal.</li>
    <li>Kasus khusus v_y = 0 untuk robot diferensial dan mobil Ackermann.</li>
    <li>Sifat invariansi laju putar omega = theta_dot pada bidang datar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan bodi dinyatakan pada kerangka yang menempel pada robot, sedangkan pembaruan posisi di peta selalu memakai integrasi kecepatan di kerangka global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_dot = v_x cos(theta) - v_y sin(theta); y_dot = v_x sin(theta) + v_y cos(theta); theta_dot = omega.</p>
  <ul>
    <li>Hitung kecepatan lokal (v_x, v_y, omega) dari kecepatan putar roda.</li>
    <li>Putar (v_x, v_y) memakai sudut hadap theta saat ini.</li>
    <li>Integrasikan (x_dot, y_dot, theta_dot) terhadap waktu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot diferensial (v_y = 0) berjalan maju v_x = 1,0 m/s pada arah theta = 30 derajat. Hitung x_dot dan y_dot. Kunci jawaban: x_dot = 0,866 m/s; y_dot = 0,500 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bidang datar tanpa kemiringan pitch atau roll.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti rumus integrasi odometri pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan v_x * dt langsung ke x tanpa memproyeksikannya memakai cos(theta) dan sin(theta).</p>
  </details>

  <details>
  <summary><h3>C. Pusat rotasi sesaat (ICR / ICC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menginterpretasikan gerak bidang benda tegar setiap saat sebagai rotasi murni mengelilingi satu titik bernama pusat rotasi sesaat (ICC) (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik ICC (Instantaneous Center of Curvature).</li>
    <li>Jari-jari belok R = v / omega dan posisi tegak lurus terhadap sumbu gerak.</li>
    <li>Kasus khusus gerak lurus (omega = 0, ICC berada di tak hingga).</li>
    <li>Kasus khusus putar di tempat (v = 0, ICC berada tepat di pusat poros roda).</li>
    <li>Syarat seluruh sumbu roda tetap bertemu di satu titik ICC agar tidak terjadi selip samping.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap saat, gerak robot beroda non-holonomik merupakan busur lingkaran yang berpusat di titik perpotongan garis-garis perpanjangan sumbu roda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jari-jari kelengkungan R = v / omega; kelengkungan lintasan kappa = 1/R = omega / v.</p>
  <ul>
    <li>Tarik garis perpanjangan sepanjang sumbu poros setiap roda tetap.</li>
    <li>Tentukan titik potongnya sebagai ICC.</li>
    <li>Hitung jarak dari titik tengah robot ke ICC sebagai jari-jari belok R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot bergerak maju v = 0,8 m/s sambil berbelok omega = 0,4 rad/s. Hitung jari-jari belok R dan kelengkungan kappa. Kunci jawaban: R = 0,8 / 0,4 = 2,0 m; kappa = 0,5 m^(-1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku sesaat untuk lintasan lengkung mulus dengan asumsi tanpa selip.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk menurunkan kinematika diferensial (Bab 3) dan Ackermann (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi v dengan omega tanpa memeriksa kasus omega = 0 (pembagian dengan nol pada gerak lurus).</p>
  </details>

  <details>
  <summary><h3>D. Normalisasi sudut (angle wrapping) ke [-pi, pi]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah lonjakan diskontinuitas pada galat orientasi saat sudut melewati batas 180 derajat atau -180 derajat (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab lonjakan 2 pi ketika menghitung theta_target - theta_aktual.</li>
    <li>Fungsi pembungkus sudut berbasis atan2(sin(d), cos(d)).</li>
    <li>Penggunaan pada pengontrol arah hadap agar robot selalu berputar lewat sudut terpendek.</li>
    <li>Aplikasi pada filter Kalman saat menginovasi selisih heading.</li>
    <li>Pengujian batas nilai -179 derajat vs +179 derajat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena sudut 2D bersifat periodik modulo 2 pi, setiap operasi pengurangan atau rata-rata sudut wajib dinormalisasi ke selang (-pi, pi].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>wrap(d) = atan2(sin(d), cos(d)).</p>
  <ul>
    <li>Hitung selisih mentah d = theta_ref - theta_cur.</li>
    <li>Terapkan fungsi wrap(d) agar selalu berada pada rentang -pi sampai +pi.</li>
    <li>Gunakan hasil terbungkus ke dalam hukum kendali sudut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sudut saat ini theta_cur = 170 derajat dan target theta_ref = -170 derajat. Berapa selisih mentah vs selisih setelah normalisasi? Kunci jawaban: Selisih mentah -340 derajat; setelah normalisasi +20 derajat (berputar 20 derajat berlawanan jarum jam).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk representasi sudut yaw 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan bug fatal putar balik 340 derajat pada modul navigasi dan lokalisasi Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dua sudut (-170 dan +170 derajat) secara aritmetika menjadi 0 derajat alih-alih 180 derajat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan konversi kecepatan dan titik sensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan konversi pose, kecepatan bodi, dan posisi sensor LiDAR yang terpasang offset terhadap pusat robot (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan transformasi tetap ^R_S T dari sensor LiDAR ke pusat robot.</li>
    <li>Menggabungkan ^I_R T * ^R_S T untuk memperoleh posisi titik LiDAR di peta global.</li>
    <li>Menghitung kecepatan linier titik sensor saat robot berputar omega.</li>
    <li>Pengaruh offset pemasangan LiDAR terhadap akurasi estimasi kecepatan sudut.</li>
    <li>Verifikasi dimensi dan urutan perkalian matriks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor jarang berada tepat di titik tengah poros roda; menggabungkan transformasi berantai T_IS = T_IR * T_RS memetakan pembacaan mentah sensor ke peta global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p_I = R_IR (R_RS p_S + t_RS) + t_IR.</p>
  <ul>
    <li>Tentukan posisi dan sudut pemasangan sensor di kerangka lokal robot.</li>
    <li>Ubah titik pantulan sensor (r, phi) dari polar ke Kartesius lokal.</li>
    <li>Terapkan perkalian transformasi berantai menuju kerangka global {I}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sensor LiDAR terpasang 0,2 m tepat di depan pusat robot tanpa rotasi. Robot berada di (0, 0) menghadap theta = 0. Titik pantulan terdeteksi di (1,5, 0)^T m pada kerangka LiDAR. Berapa posisinya di global? Kunci jawaban: (1,7, 0,0)^T m.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan sensor 2D planar.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam pemetaan landmark dan odometri visual/LiDAR pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung posisi rintangan langsung dari pusat robot tanpa menambahkan offset fisik sensor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Kinematika Robot Penggerak Diferensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara tuntas kinematika maju, kinematika mundur, dan batas gerak platform dua roda penggerak independen.</p>

  <details>
  <summary><h3>A. Geometri dan parameter platform diferensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan jari-jari roda r dan jarak antar roda (wheelbase/track width) L pada robot penggerak diferensial (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik pusat robot tepat di tengah garis penghubung kedua roda penggerak.</li>
    <li>Jari-jari roda kiri r_L dan kanan r_R serta jarak sumbu L.</li>
    <li>Kontribusi roda caster hanya sebagai penopang bebas.</li>
    <li>Asumsi gerak menggelinding murni tanpa selip memanjang maupun melintang.</li>
    <li>Sensitivitas arah hadap terhadap ketidakcocokan r_L dan r_R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Performa kinematis robot diferensial ditentukan terutama oleh dua parameter fisik yang terukur: jari-jari efektif roda r dan jarak antar titik kontak kedua roda L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan tangensial roda kiri: v_L = r phi_dot_L; roda kanan: v_R = r phi_dot_R.</p>
  <ul>
    <li>Ukur diameter efektif roda pada kondisi beban penuh.</li>
    <li>Ukur jarak tengah-ke-tengah antara tapak ban kiri dan kanan sebagai L.</li>
    <li>Tetapkan arah putar positif kedua roda ke arah depan robot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot memiliki roda berjari-jari r = 0,05 m dan kecepatan sudut roda kanan phi_dot_R = 10 rad/s. Hitung kecepatan linier roda kanan. Kunci jawaban: v_R = 0,05 * 10 = 0,5 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua roda memiliki jari-jari nominal sama sebelum tahap kalibrasi Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan kinematika maju dan mundur pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak L dari sisi luar ban atau sisi dalam ban alih-alih titik tengah tapak ban.</p>
  </details>

  <details>
  <summary><h3>B. Kinematika maju diferensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hubungan dari kecepatan sudut kedua roda (phi_dot_L, phi_dot_R) ke kecepatan maju v dan laju sudut omega (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan linier pusat robot sebagai rata-rata v_L dan v_R.</li>
    <li>Kecepatan sudut sebagai selisih (v_R - v_L) dibagi lebar jejak L.</li>
    <li>Penulisan matriks Jacobian penggerak 2 x 2.</li>
    <li>Konversi menuju kecepatan global (x_dot, y_dot, theta_dot).</li>
    <li>Interpretasi tiga kasus dasar: lurus, belok halus, dan putar di tempat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada penggerak diferensial, penjumlahan kecepatan roda mendorong gerak maju sedangkan selisih keduanya memutar badan robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>v = (r/2)(phi_dot_R + phi_dot_L); omega = (r/L)(phi_dot_R - phi_dot_L).</p>
  <ul>
    <li>Baca kecepatan putar roda kiri dan kanan dari encoder.</li>
    <li>Evaluasi v = (v_R + v_L)/2 dan omega = (v_R - v_L)/L.</li>
    <li>Proyeksikan ke kerangka global memakai sudut theta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Diketahui r = 0,1 m, L = 0,4 m, phi_dot_L = 4 rad/s, phi_dot_R = 6 rad/s. Hitung v, omega, dan jari-jari belok R. Kunci jawaban: v_L = 0,4 m/s, v_R = 0,6 m/s; v = 0,5 m/s; omega = (0,6 - 0,4)/0,4 = 0,5 rad/s; R = 1,0 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tanpa selip pada permukaan datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti perhitungan odometri di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan (v_L - v_R) sehingga tanda belok ke kiri menjadi negatif alih-alih positif.</p>
  </details>

  <details>
  <summary><h3>C. Kinematika mundur diferensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perintah kecepatan roda (phi_dot_L, phi_dot_R) dari perintah kecepatan robot (v_cmd, omega_cmd) beserta pembatasan saturasi motor (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus invers langsung untuk v_L dan v_R.</li>
    <li>Skala proporsional bila salah satu roda melebihi batas kecepatan maksimum.</li>
    <li>Mengapa pemotongan (clipping) independen merusak kelengkungan lintasan.</li>
    <li>Pemanfaatan pada pengontrol navigasi standar (topik cmd_vel).</li>
    <li>Batas kecepatan rotasi maksimum saat bergerak maju penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinematika mundur menerjemahkan perintah kecepatan tingkat tinggi dari perencana gerak menjadi target putaran motor kiri dan kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>phi_dot_R = (v + (L/2) omega) / r; phi_dot_L = (v - (L/2) omega) / r.</p>
  <ul>
    <li>Terima perintah target (v_cmd, omega_cmd).</li>
    <li>Hitung nilai phi_dot_R dan phi_dot_L mentah.</li>
    <li>Jika max(|phi_dot_R|, |phi_dot_L|) > phi_max, bagi keduanya dengan faktor skala yang sama agar kelengkungan tetap terjaga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dengan r = 0,1 m, L = 0,4 m, diinginkan robot maju 0,5 m/s sambil berputar +0,5 rad/s. Hitung target kecepatan sudut kedua roda. Kunci jawaban: v_R = 0,5 + 0,1 = 0,6 m/s (6 rad/s); v_L = 0,5 - 0,1 = 0,4 m/s (4 rad/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan batas torsi atau akselerasi motor (tanggung jawab profil kecepatan).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada lapisan kontrol kecepatan bawah robot bergerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong hanya kecepatan roda yang melebihi batas sehingga robot tidak lagi mengikuti jari-jari belok yang diperintahkan.</p>
  </details>

  <details>
  <summary><h3>D. Model diferensial berjarak (unicycle offset)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kecepatan suatu titik kendali P yang berada pada jarak offset d di depan pusat poros roda (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan robot diferensial tidak bisa mengendalikan posisi lateral pusat poros secara langsung.</li>
    <li>Teknik linearisasi umpan balik dengan memilih titik kontrol di depan poros sejauh d.</li>
    <li>Hubungan kecepatan titik P terhadap (v, omega) melalui matriks invertibel.</li>
    <li>Menentukan jarak offset d agar kelincahan dan kestabilan seimbang.</li>
    <li>Implikasi pada desain dudukan gripper atau kamera depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggeser titik kendali sejauh d > 0 di depan tengah poros, kita dapat langsung memerintahkan kecepatan (x_dot_P, y_dot_P) dua arah di bidang datar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[x_dot_P, y_dot_P]^T = [[cos t, -d sin t], [sin t, d cos t]] [v, omega]^T; determinan matriks selalu d != 0.</p>
  <ul>
    <li>Pilih titik referensi P sejauh d di sumbu x lokal depan robot.</li>
    <li>Inversikan matriks 2 x 2 untuk memperoleh (v, omega) dari (x_dot_P, y_dot_P).</li>
    <li>Konversi (v, omega) ke kecepatan roda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika robot berada di theta = 0 dan ingin titik P (d = 0,2 m) bergerak lurus ke kiri (x_dot_P = 0, y_dot_P = 0,4 m/s), berapa perintah (v, omega)? Kunci jawaban: v = 0 m/s dan omega = 0,4 / 0,2 = 2,0 rad/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengendalikan sudut hadap theta secara terpisah dari posisi titik P.</p>

  <h4>Keterkaitan</h4>
  <p>Populer untuk pelacakan lintasan sederhana pada robot AMR.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai d terlalu kecil sehingga invers 1/d memicu lonjakan kecepatan putar motor yang tidak realistis.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak gerak lingkaran dan persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis profil waktu kecepatan roda untuk menghasilkan manuver melingkar dan lintasan persegi tertutup (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung durasi tempuh dan rasio v_R/v_L untuk satu lingkaran penuh berjari-jari R.</li>
    <li>Menghitung sudut putar roda untuk berbelok 90 derajat di tempat.</li>
    <li>Memeriksa kelayakan lintasan terhadap batas kecepatan roda.</li>
    <li>Mengenal sumber kesalahan sudut saat transisi berhenti-putar-maju.</li>
    <li>Menyiapkan uji benchmark persegi (UMBmark) untuk kalibrasi Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji gerak persegi empat sisi searah dan berlawanan jarum jam merupakan tolok ukur klasik untuk mengukur kualitas parameter r dan L robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Putar di tempat sebesar sudut delta_theta: jarak busur tiap roda s_R = +(L/2) delta_theta, s_L = -(L/2) delta_theta.</p>
  <ul>
    <li>Hitung total putaran roda (rad) yang diperlukan untuk menempuh panjang sisi L_side.</li>
    <li>Hitung putaran roda berlawanan arah untuk belok 90 derajat di tempat.</li>
    <li>Jumlahkan total perpindahan pada empat sisi dan bandingkan dengan titik awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot r = 0,05 m, L = 0,3 m berputar di tempat sebesar 90 derajat (pi/2 rad). Berapa radian setiap roda harus berputar? Kunci jawaban: s = (0,3/2)*(pi/2) = 0,2356 m; sudut roda = 0,2356 / 0,05 = 4,712 rad (roda kanan maju, roda kiri mundur).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skenario gerak tanpa selip ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi skenario uji standar untuk kalibrasi odometri pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi L dengan 2 saat menghitung jarak tempuh busur putar di tempat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kinematika Mobil Kemudi Ackermann</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas model sepeda (bicycle model) serta geometri sudut roda depan kiri-kanan agar kendaraan dapat berbelok tanpa selip lateral.</p>

  <details>
  <summary><h3>A. Model sepeda (bicycle model) kinematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan kendaraan empat roda kemudi depan menjadi dua roda ekivalen (depan kemudi, belakang tetap) guna menurunkan persamaan gerak (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak sumbu roda (wheelbase) l dan sudut kemudi depan phi.</li>
    <li>Acuan titik referensi di tengah poros roda belakang.</li>
    <li>Persamaan kecepatan: x_dot = v cos t, y_dot = v sin t, theta_dot = (v / l) tan(phi).</li>
    <li>Batas sudut kemudi fisik phi_max dan kaitannya dengan jari-jari belok minimum.</li>
    <li>Keadaan diam tidak bisa berputar di tempat (v = 0 berarti omega = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model sepeda menangkap dinamika kinematis inti mobil beroda empat melalui satu sudut kemudi efektif phi dan jarak sumbu roda l.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>omega = (v / l) tan(phi); jari-jari belok poros belakang R = l / tan(phi).</p>
  <ul>
    <li>Ukur jarak sumbu roda depan ke belakang l.</li>
    <li>Tetapkan kecepatan maju poros belakang v dan sudut kemudi phi.</li>
    <li>Hitung omega dan integrasikan pose.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah mobil robot memiliki l = 0,5 m, melaju v = 2 m/s dengan sudut kemudi phi = 30 derajat. Hitung laju belok omega dan jari-jari belok R. Kunci jawaban: tan(30) = 0,5774; omega = (2/0,5)*0,5774 = 2,31 rad/s; R = 0,866 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada kecepatan rendah-menengah saat selip ban dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemodelan mobil otonom dan forklift AGV.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap model sepeda tetap akurat pada kecepatan balap tinggi di mana gaya sentrifugal memicu sudut selip ban.</p>
  </details>

  <details>
  <summary><h3>B. Geometri kemudi Ackermann sejati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut belok roda depan bagian dalam dan luar yang berbeda agar perpanjangan sumbu keempat roda bertemu di satu titik ICC (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kedua roda depan tidak boleh berbelok dengan sudut sama persis.</li>
    <li>Hubungan sudut dalam phi_in dan sudut luar phi_out terhadap lebar trek w dan wheelbase l.</li>
    <li>Penurunan dari segitiga siku-siku terhadap titik ICC.</li>
    <li>Dampak ketidakcocokan Ackermann terhadap keausan ban dan galat odometri.</li>
    <li>Pendekatan mekanisme trapesium empat batang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geometri Ackermann mencegah ban depan saling menyeret saat berbelok dengan memastikan sudut roda bagian dalam lebih tajam daripada roda bagian luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cot(phi_out) - cot(phi_in) = w / l, atau tan(phi_in) = l / (R - w/2) dan tan(phi_out) = l / (R + w/2).</p>
  <ul>
    <li>Tentukan jari-jari belok target R dari sudut kemudi virtual phi.</li>
    <li>Hitung phi_in menggunakan R - w/2.</li>
    <li>Hitung phi_out menggunakan R + w/2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk kendaraan dengan l = 2,0 m, w = 1,2 m, berbelok dengan jari-jari tengah R = 4,0 m, hitung phi_in dan phi_out. Kunci jawaban: tan(phi_in) = 2/3,4 = 0,5882 -> 30,5 derajat; tan(phi_out) = 2/4,6 = 0,4348 -> 23,5 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada geometri kinematis datar tanpa sudut camber atau caster suspensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi model sepeda subbab A untuk implementasi mekanis fisik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggerakkan kedua roda depan dengan sudut sama sehingga timbul selip lateral yang merusak estimasi odometri.</p>
  </details>

  <details>
  <summary><h3>C. Kinematika titik referensi pusat massa atau depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan persamaan model sepeda bila titik acuan dipindah dari poros belakang ke pusat massa atau bumper depan (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sudut selip kinematis beta pada pusat massa.</li>
    <li>Hubungan tan(beta) = (l_r / l) tan(phi).</li>
    <li>Perubahan persamaan x_dot = v cos(theta + beta) dan y_dot = v sin(theta + beta).</li>
    <li>Mengapa poros belakang tetap paling sederhana untuk perencanaan parkir.</li>
    <li>Menghitung sapuan bumper depan (swept path) saat berbelok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika titik acuan dipindahkan maju sejauh l_r dari poros belakang, arah gerak sesaat titik tersebut miring sebesar sudut beta terhadap sumbu badan kendaraan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>beta = atan( (l_r / l) tan(phi) ); theta_dot = (v / l) cos(beta) tan(phi) (bila v diukur di pusat massa).</p>
  <ul>
    <li>Tentukan jarak l_r dari poros belakang ke pusat massa.</li>
    <li>Hitung sudut beta dari sudut kemudi phi.</li>
    <li>Gunakan theta + beta untuk memproyeksikan kecepatan ke kerangka global.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika pusat massa tepat di tengah (l_r = l/2) dan sudut kemudi phi = 30 derajat, hitung sudut beta. Kunci jawaban: beta = atan(0,5 * 0,5774) = atan(0,2887) = 16,1 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada selip dinamik ban samping.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis stabilitas lintasan mobil pada sistem kendali lanjut.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai theta murni saat mengukur kecepatan di tengah mobil sehingga arah gerak tergeser.</p>
  </details>

  <details>
  <summary><h3>D. Batas kelengkungan dan ruang putar minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan radius belok minimum dan kelengkungan maksimum kendaraan Ackermann untuk perencanaan lorong kerja (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan R_min = l / tan(phi_max).</li>
    <li>Menghitung radius terluar yang disapu sudut bumper depan.</li>
    <li>Menghitung radius terdalam roda belakang.</li>
    <li>Perbandingan lebar lorong putar balik (U-turn) Ackermann vs differential drive.</li>
    <li>Pemanfaatan lintasan Dubins dan Reeds-Shepp secara konseptual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas fisik sudut kemudi memaksa kendaraan Ackermann menempuh busur dengan radius minimal R_min sehingga ruang gerak harus dirancang lebih lebar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_min = l / tan(phi_max); kappa_max = tan(phi_max) / l.</p>
  <ul>
    <li>Ukur batas mekanis sudut kemudi virtual phi_max.</li>
    <li>Hitung R_min pada pusat poros belakang.</li>
    <li>Tambahkan jarak diagonal ke ujung bumper depan untuk memperoleh radius sapuan terluar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Kendaraan AGV forklift memiliki l = 1,2 m dan phi_max = 45 derajat. Hitung R_min dan kappa_max. Kunci jawaban: R_min = 1,2 / 1 = 1,2 m; kappa_max = 0,833 m^(-1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada batasan kinematis geometris.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain kendaraan dengan kendala non-holonomik pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan lebar jalan belok dengan lebar bodi kendaraan tanpa menambahkan perbedaan lintasan dalam-luar (off-tracking).</p>
  </details>

  <details>
  <summary><h3>E. Latihan estimasi odometri kendaraan Ackermann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan pembaruan pose untuk mobil robot dengan sensor kecepatan poros belakang dan potensiometer/encoder kemudi (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca kecepatan v dari encoder roda belakang dan sudut phi dari sensor kemudi.</li>
    <li>Menghitung pertambahan sudut delta_theta = (v / l) tan(phi) dt.</li>
    <li>Mengevaluasi perbedaan kecepatan roda kiri dan kanan belakang saat berbelok.</li>
    <li>Menangani kasus sensor kemudi berderau atau offset titik nol kemudi.</li>
    <li>Menyiapkan metode kalibrasi offset kemudi lurus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keakuratan odometri kendaraan Ackermann sangat bergantung pada presisi titik nol (straight-ahead offset) sensor sudut kemudi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila kecepatan kedua roda belakang diketahui, omega = (v_R - v_L) / w juga dapat digunakan sebagai pembanding atau fusi.</p>
  <ul>
    <li>Ambil pembacaan v dan phi pada tiap langkah waktu dt.</li>
    <li>Periksa dan kurangkan offset kalibrasi sudut kemudi.</li>
    <li>Perbarui x, y, dan theta memakai integrasi titik tengah (midpoint).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mobil l = 1,0 m berjalan lurus 10 m tetapi sensor kemudi memiliki bias salah nol sebesar +1 derajat (0,01745 rad). Berapa penyimpangan sudut hadap akhir? Kunci jawaban: delta_theta = (10 / 1,0) * tan(1 deg) = 0,1746 rad (10 derajat melenceng!).</p>

  <h4>Batas Cakupan</h4>
  <p>Model tanpa selip ban pada kecepatan rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan pentingnya kalibrasi parameter yang dibahas tuntas pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan galat nol kemudi kecil karena mengira 1 derajat tidak signifikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kinematika Robot Omnidirectional dan Mecanum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas platform holonomik beroda Swedish/mecanum dan omni-3 yang mampu bergerak ke segala arah bidang secara instan.</p>

  <details>
  <summary><h3>A. Prinsip kerja roda Swedish dan mecanum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan geometri roller miring bersudut gamma pada keliling roda mecanum (45 derajat) dan roda omni (90 derajat) (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah bebas gelinding roller pasif pada permukaan lantai.</li>
    <li>Komposisi vektor kecepatan pusat roda dari gerak dorong aktif dan gelinding roller.</li>
    <li>Perbedaan konfigurasi susunan X (standar) vs O pada empat roda mecanum.</li>
    <li>Mengapa sudut roller yang salah membuat robot tidak dapat berputar di tempat.</li>
    <li>Trade-off getaran mekanis akibat celah antar roller.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Roda mecanum memisahkan arah dorong aktif bermotor dari arah luncur pasif roller sehingga kombinasi empat roda mampu menghasilkan tiga komponen kecepatan bidang independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan kontak sepanjang sumbu aktif: u_i = [cos g, sin g] v_wheel; sudut roller mecanum lazim gamma = +-45 derajat.</p>
  <ul>
    <li>Periksa pola garis roller bila dilihat dari atas (membentuk huruf X).</li>
    <li>Tetapkan arah positif tiap motor ke depan robot.</li>
    <li>Turunkan hubungan antara kecepatan bodi dan putaran tiap roda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika keempat roda mecanum yang dipasang membentuk pola X diputar maju dengan kecepatan sama, ke mana robot bergerak? Kunci jawaban: Seluruh komponen gaya lateral saling meniadakan sehingga robot melaju lurus ke depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kontak lantai rata sempurna dengan keempat roda menyentuh lantai bersamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan matriks Jacobian empat roda pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang empat roda mecanum dengan kemiringan seragam (semua kiri) sehingga robot kehilangan kemampuan bergerak menyamping.</p>
  </details>

  <details>
  <summary><h3>B. Matriks Jacobian empat roda mecanum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan kinematika mundur dan kinematika maju (pseudoinvers) untuk platform mecanum simetris persegi panjang (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi setengah panjang l_x dan setengah lebar l_y jarak roda ke pusat.</li>
    <li>Persamaan kecepatan roda omega_1..omega_4 sebagai fungsi (v_x, v_y, omega).</li>
    <li>Matriks Jacobian H(0) berukuran 4 x 3 dengan rank 3.</li>
    <li>Menggunakan pseudoinvers Moore-Penrose H^+ untuk kinematika maju dari 4 encoder.</li>
    <li>Deteksi selip roda melalui komponen ruang nol (nullspace) keempat encoder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena terdapat empat roda untuk tiga derajat kebebasan, sistem mecanum bersifat berlebih (overdetermined) sehingga memungkinkan pengecekan selip dari konsistensi keempat encoder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>omega_1 = (v_x - v_y - (l_x+l_y)w)/r; omega_2 = (v_x + v_y + (l_x+l_y)w)/r; omega_3 = (v_x + v_y - (l_x+l_y)w)/r; omega_4 = (v_x - v_y + (l_x+l_y)w)/r (urutan FL, FR, RL, RR).</p>
  <ul>
    <li>Hitung perintah kecepatan keempat roda dari (v_x, v_y, omega).</li>
    <li>Untuk odometri, kalikan vektor encoder dengan pseudoinvers 3 x 4.</li>
    <li>Pantau residu konsistensi omega_1 + omega_2 - (omega_3 + omega_4) untuk mendeteksi selip.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk robot mecanum l_x = 0,2 m, l_y = 0,15 m, r = 0,05 m, hitung kecepatan keempat roda saat bergerak murni ke samping kiri (v_x = 0, v_y = 0,5 m/s, w = 0). Kunci jawaban: omega_1 = -10, omega_2 = +10, omega_3 = +10, omega_4 = -10 rad/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada susunan pola X standar di permukaan rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep pseudoinvers dari aljabar linier dan Jacobian Buku 29 ke robot bergerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan keempat roda memiliki kontak gaya normal merata (sering butuh suspensi rocker-bogie sederhana).</p>
  </details>

  <details>
  <summary><h3>C. Platform omni tiga roda simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kinematika maju dan mundur robot holonomik tiga roda omni berjarak sudut 120 derajat (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas tiga titik kontak tanpa memerlukan suspensi tambahan.</li>
    <li>Jarak radial d dari pusat robot ke tiap titik kontak roda.</li>
    <li>Matriks Jacobian persegi 3 x 3 yang selalu invertibel.</li>
    <li>Keseimbangan arah gerak bebas selip di segala sudut.</li>
    <li>Penggunaan populer pada robot sepak bola beroda dan riset laboratorium.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Platform tiga roda omni memberikan kendali holonomik penuh dengan matriks Jacobian persegi 3 x 3 yang bebas dari ketidaksamaan kontak roda keempat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk roda bersudut alpha_i terhadap sumbu x lokal: r omega_i = -sin(alpha_i) v_x + cos(alpha_i) v_y + d omega.</p>
  <ul>
    <li>Tetapkan sudut posisi ketiga roda (misalnya 30, 150, 270 derajat).</li>
    <li>Susun tiga baris persamaan menjadi matriks 3 x 3.</li>
    <li>Inversikan matriks tersebut sekali saja di awal program untuk odometri waktu nyata.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika ketiga roda omni dipasang pada radius d = 0,2 m dan robot berputar di tempat omega = 2 rad/s (v_x = v_y = 0), berapa kecepatan linier tangensial tiap roda? Kunci jawaban: r omega_i = d * omega = 0,4 m/s pada semua roda.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi beban terdistribusi rata sehingga traksi tiap roda sebanding.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh elegan sistem holonomik berderajat 3 penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang satu roda agak bergeser radial tanpa memperbarui nilai d_i di baris matriksnya.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan roda omni dan perbandingan efisiensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis rugi selip roller dan perbedaan kebutuhan torsi motor ketika bergerak lurus vs bergerak menyamping pada robot mecanum (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa bergerak menyamping pada roda mecanum 45 derajat membutuhkan gaya normal dan torsi lebih besar.</li>
    <li>Hilangnya sebagian energi akibat gesekan roller kecil.</li>
    <li>Pengaruh ketidakakuratan kecepatan menyamping terhadap drift odometri.</li>
    <li>Kapan menggunakan holonomik penuh vs hanya saat manuver docking.</li>
    <li>Batas beban dan kecepatan maksimum aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski secara kinematis dapat melaju ke semua arah sama mudahnya, secara fisis gerak lateral roda mecanum memiliki selip lebih tinggi dan efisiensi energi lebih rendah dibanding gerak maju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan geser efektif lateral memerlukan pembatalan komponen vektor depan-belakang antar pasangan roda.</p>
  <ul>
    <li>Gunakan arah gerak maju utama untuk perjalanan jauh antar ruang.</li>
    <li>Manfaatkan gerak lateral dan diagonal hanya saat menyelaraskan posisi di dekat stasiun dok.</li>
    <li>Kompensasi drift odometri memakai sensor IMU (Bab 12).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa robot mecanum yang menempuh 10 meter menyamping biasanya memiliki galat odometri jauh lebih besar daripada menempuh 10 meter lurus ke depan? Kunci jawaban: Karena roller miring mengalami gesekan, getaran, dan selip mikro lebih besar saat komponen gaya saling meniadakan secara diagonal.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fisis praktis tingkat konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan penggunaan IMU dan LiDAR sebagai koreksi wajib pada robot omni di Bab 12-14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan odometri roda mecanum murni untuk navigasi jarak jauh tanpa fusi sensor.</p>
  </details>

  <details>
  <summary><h3>E. Latihan deteksi selip pada platform mecanum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan persamaan ruang nol dari keempat kecepatan encoder untuk mendeteksi secara waktu nyata apakah ada roda mecanum yang selip (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi nilai residu konsistensi s = omega_1 + omega_2 - omega_3 - omega_4.</li>
    <li>Menentukan ambang deteksi selip di atas derau kuantisasi encoder.</li>
    <li>Tindakan saat selip terdeteksi (menurunkan bobot kepercayaan odometri pada filter).</li>
    <li>Perbandingan akurasi dengan pengecekan giroskop IMU.</li>
    <li>Interpretasi bila keempat roda selip serentak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelebihan satu persamaan pada robot empat roda mecanum dapat dimanfaatkan sebagai detektor kesehatan odometri bawaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gerak tanpa selip: omega_1 + omega_2 - (omega_3 + omega_4) = 0.</p>
  <ul>
    <li>Baca keempat nilai omega_i dari encoder pada tiap siklus.</li>
    <li>Hitung residu s = omega_1 + omega_2 - omega_3 - omega_4.</li>
    <li>Jika |s| melampaui ambang batas, tandai data odometri kurang andal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Encoder mencatat omega = [10, 10, 10, 6]^T rad/s saat robot diperintahkan maju lurus. Hitung residu selip s dan diagnosis masalahnya. Kunci jawaban: s = 10 + 10 - (10 + 6) = +4 rad/s (tak nol), menandakan roda 4 kemungkinan selip atau tersangkut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendeteksi selip asimetris; selip serentak semua roda tetap membutuhkan IMU.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinematika berlebih dengan diagnostik keandalan sensor di Bab 11-12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal residu padahal selip satu roda langsung merusak estimasi pose.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kendala Holonomik, Non-Holonomik, dan Tracked</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan makna matematis kendala gerak tanpa selip serta memperkenalkan robot berantai (tracked/skid-steer).</p>

  <details>
  <summary><h3>A. Perbedaan kendala holonomik dan non-holonomik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kendala posisi yang dapat diintegrasikan (holonomik) dari kendala kecepatan yang tidak dapat diintegrasikan (non-holonomik) (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kendala holonomik h(q) = 0 yang membatasi ruang konfigurasi.</li>
    <li>Definisi kendala non-holonomik Pfaffian A(q) q_dot = 0 yang hanya membatasi arah kecepatan sesaat.</li>
    <li>Mengapa robot beroda diferensial dan mobil tetap bisa diparkir di segala posisi (x, y, theta).</li>
    <li>Uji kualitatif tidak terintegrasinya kendala samping.</li>
    <li>Implikasi terhadap perancangan perencana lintasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kendala non-holonomik membatasi ke mana robot dapat bergerak sesaat, namun tidak mengurangi ruang pose yang dapat dicapai melalui rangkaian manuver bolak-balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kendala tanpa selip samping: sin(theta) x_dot - cos(theta) y_dot = 0.</p>
  <ul>
    <li>Tuliskan syarat kecepatan lateral nol di kerangka lokal robot.</li>
    <li>Ubah ke koordinat global (x_dot, y_dot, theta_dot).</li>
    <li>Periksa apakah kendala membatasi arah kecepatan tanpa mengunci hubungan posisi akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada arah theta = 90 derajat, apa arti persamaan sin(theta) x_dot - cos(theta) y_dot = 0? Kunci jawaban: x_dot = 0, artinya robot tidak boleh bergerak menyamping ke kiri atau kanan sumbu X global.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi kinematis tanpa penurunan lengkap braket Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara formal alasan di balik batasan manuver Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kendala non-holonomik dengan ketidakterjangkauan posisi di ruangan.</p>
  </details>

  <details>
  <summary><h3>B. Robot beroda skid-steer dan tracked (tank)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kinematika pendekatan untuk platform empat roda kaku (skid-steer) dan rantai (tracked) yang berbelok melalui selip terencana (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme belok dengan membedakan kecepatan sisi kiri dan kanan sambil menggeser tapak.</li>
    <li>Konsep lebar jejak efektif (effective track width) L_eff > L fisik.</li>
    <li>Faktor efisiensi selip yang bergantung pada jenis tanah atau lantai.</li>
    <li>Mengapa odometri murni platform skid-steer sangat cepat menyimpang saat berbelok.</li>
    <li>Penggunaan wajib sensor giroskop IMU untuk mengukur omega.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari differential drive, robot skid-steer dan tracked wajib mengalami selip samping saat berbelok sehingga lebar jejak efektifnya selalu lebih besar dari lebar fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan kinematis: v = (v_R + v_L)/2; omega = (v_R - v_L) / L_eff, dengan L_eff = chi * L (faktor chi lazim 1,2 sampai 2,5).</p>
  <ul>
    <li>Lakukan uji putar 360 derajat di permukaan kerja aktual.</li>
    <li>Hitung rasio sudut teoritis terhadap sudut nyata untuk mengestimasi L_eff.</li>
    <li>Gantikan omega encoder dengan bacaan giroskop bila tersedia.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot skid-steer dengan lebar fisik L = 0,5 m berputar di tempat sejauh 180 derajat menurut encoder, tetapi sebenarnya hanya berputar 120 derajat. Estimasi L_eff. Kunci jawaban: L_eff = 0,5 * (180/120) = 0,75 m (faktor chi = 1,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pendekatan kinematis untuk odometri awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting untuk robot lapangan dan konstruksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai lebar fisik L langsung seperti differential drive sehingga perkiraan sudut belok meleset 30 hingga 50 persen.</p>
  </details>

  <details>
  <summary><h3>C. Uji keterjangkauan lokal dan manuver parkir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif bagaimana kombinasi maju, belok, dan mundur menghasilkan pergeseran lateral bersih pada robot non-holonomik (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi parkir paralel pada mobil Ackermann.</li>
    <li>Kombinasi komutator empat langkah (maju-belok, mundur-belok).</li>
    <li>Perbedaan ruang konfigurasi dapat dijangkau (reachable) vs tidak bisa bergerak lateral instan.</li>
    <li>Mengapa pengontrol PID posisi garis lurus gagal untuk robot beroda non-holonomik.</li>
    <li>Peran perencana lintasan kinodinamis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat non-holonomik memungkinkan robot bergeser ke arah yang semula terlarang melalui kombinasi urutan rotasi dan translasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran lateral bersih dihasilkan dari efek urutan komutator gerak (tidak komutatif).</p>
  <ul>
    <li>Rancang manuver parkir memakai rangkaian busur lingkaran dan segmen lurus.</li>
    <li>Hindari memberi perintah kecepatan lateral langsung pada platform non-holonomik.</li>
    <li>Gunakan pengontrol pelacakan lintasan atau orientasi bertahap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa robot diferensial tidak bisa mengikuti titik target tepat di samping kanannya (0, -1, 0) dengan hanya satu langkah garis lurus? Kunci jawaban: Karena memiliki kendala non-holonomik v_y = 0; robot wajib berputar menghadap target dulu lalu maju (atau melengkung).</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuitif tanpa bukti teorema Rashevskii-Chow formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kendala dengan strategi navigasi AMR Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengendalikan (x, y, theta) robot diferensial dengan pengendali linier bebas sumbu seperti robot mecanum.</p>
  </details>

  <details>
  <summary><h3>D. Robot gandengan (trailer) dan artikulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan kinematika dasar kendaraan traktor-trailer yang memiliki satu sudut lipat hitch beta antara kepala penarik dan kereta (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tambahan sudut gandengan phi_trailer terhadap bodi traktor.</li>
    <li>Kecenderungan trailer memotong tikungan lebih ke dalam (off-tracking).</li>
    <li>Risiko jackknife saat mundur apabila sudut lipat melebihi batas.</li>
    <li>Ketidakstabilan gerak mundur dibanding gerak maju.</li>
    <li>Aplikasi pada traktor penarik logistik pabrik (tugger AGV).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan trailer menambah satu variabel keadaan dan menimbulkan kendala non-holonomik baru yang membuat manuver mundur menjadi sangat sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju sudut trailer terhadap traktor: beta_dot = -(v / l_trailer) sin(beta) + omega_traktor (bila sambungan tepat di atas poros belakang).</p>
  <ul>
    <li>Pantau sudut lipat hitch beta dengan encoder sudut.</li>
    <li>Jaga |beta| < beta_max saat berbelok maupun mundur.</li>
    <li>Perluas jari-jari belok di tikungan sempit untuk memberi ruang off-tracking trailer.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada saat traktor bergerak maju lurus (omega_traktor = 0) dengan trailer miring beta = +15 derajat, apakah sudut beta cenderung membesar atau mengecil? Kunci jawaban: beta_dot = -(v/l) sin(15) < 0 sehingga sudut beta mengecil (trailer meluruskan diri secara stabil).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan satu trailer sumbu tunggal tanpa artikulasi ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran ragam platform industri di luar robot tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lintasan maju yang langsung dibalik untuk mundur tanpa menjaga kestabilan sudut lipat trailer.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih model kinematika tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kesesuaian model kinematika (diferensial, Ackermann, omni, skid-steer) untuk beragam kasus tugas robotika (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah ada selip sistemik akibat desain roda.</li>
    <li>Memeriksa apakah kendala non-holonomik hadir.</li>
    <li>Menentukan jumlah parameter fisik yang harus dikalibrasi.</li>
    <li>Memutuskan apakah sensor IMU wajib dipadukan sejak hari pertama.</li>
    <li>Menyusun ringkasan arsitektur kinematika proyek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih model kinematika yang tepat menjaga akurasi navigasi tetap tinggi tanpa menambah kerumitan perhitungan yang tidak perlu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan: [2 roda + caster -> diferensial | 4 roda kemudi depan -> Ackermann | mecanum/omni -> holonomik | tracked/4WD kaku -> skid-steer].</p>
  <ul>
    <li>Periksa mekanisme penggerak dan jumlah roda aktif.</li>
    <li>Tentukan daftar parameter r, L, l, w, atau L_eff yang dibutuhkan.</li>
    <li>Identifikasi risiko galat terbesar dan kebutuhan sensor tambahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot AMR gudang memiliki 2 roda tengah penggerak, 4 caster sudut bebas, dan sensor encoder + IMU. Model kinematika mana yang paling akurat? Kunci jawaban: Model diferensial (karena seluruh penopang tambahan adalah caster bebas yang tidak mengunci gerak).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis seleksi model atas Bab 3 sampai Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup bagian pemodelan gerak sebelum masuk ke odometri waktu nyata di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model skid-steer yang rumit pada platform 2 roda penggerak + 4 caster yang sebenarnya adalah differential drive murni.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Odometri Berbasis Encoder Roda</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengubah pulsa diskrit encoder roda menjadi estimasi perubahan posisi dan orientasi robot secara berurutan terhadap waktu.</p>

  <details>
  <summary><h3>A. Resolusi encoder, PPR/CPR, dan pembacaan pulsa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi selisih cacahan pulsa encoder (delta_ticks) menjadi perpindahan sudut dan jarak tempuh linier roda dalam satuan meter (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan PPR (pulses per revolution), CPR (counts dengan quadrature x4), dan rasio gearbox N.</li>
    <li>Menghitung jarak tempuh per satu hitungan pulsa (meter/tick).</li>
    <li>Pengaruh resolusi kuantisasi pada kecepatan sangat lambat.</li>
    <li>Penanganan overflow/rollover counter integer 16-bit atau 32-bit.</li>
    <li>Pemilihan laju sampel pembacaan (umumnya 50-200 Hz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Odometri dimulai dengan mengubah cacahan diskrit sinyal kuadratur encoder menjadi jarak linier tiap roda dalam setiap interval sampling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta_s = (2 pi r * delta_ticks) / (CPR_motor * N_gear).</p>
  <ul>
    <li>Catat jumlah ticks per putaran penuh di sisi roda setelah melewati gearbox.</li>
    <li>Hitung selisih ticks_now - ticks_prev dengan aman terhadap overflow.</li>
    <li>Kalikan dengan keliling roda dibagi total ticks per putaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Motor memiliki encoder 1000 CPR, gearbox N = 20, dan jari-jari roda r = 0,05 m. Berapa jarak tempuh roda untuk delta_ticks = 1000? Kunci jawaban: Total ticks/putaran roda = 20.000; delta_s = (2 pi * 0,05) * (1000 / 20000) = 0,01571 m (15,71 mm).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pembacaan encoder kuadratur bebas dari lonjakan derau listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan utama bagi algoritma integrasi odometri pada subbab B-C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor rasio gearbox N atau faktor quadrature 4 sehingga jarak tempuh meleset 4x atau Nx.</p>
  </details>

  <details>
  <summary><h3>B. Integrasi odometri Euler vs titik tengah (Midpoint)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi pembaruan pose diskrit metode Euler maju dengan metode midpoint (Runge-Kutta orde 2) pada lintasan melengkung (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus integrasi Euler: memakai sudut theta_k lama.</li>
    <li>Rumus integrasi midpoint: memakai sudut rata-rata theta_k + delta_theta/2.</li>
    <li>Mengapa metode Euler menyimpang secara sistematis saat robot berbelok.</li>
    <li>Menghitung perpindahan busur tengah delta_s = (delta_s_R + delta_s_L)/2.</li>
    <li>Menghitung perubahan sudut delta_theta = (delta_s_R - delta_s_L)/L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengevaluasi fungsi cosinus dan sinus pada sudut tengah langkah waktu, metode midpoint memangkas galat diskretisasi saat robot bergerak melengkung dengan biaya komputasi hampir nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_{k+1} = x_k + delta_s cos(theta_k + delta_theta/2); y_{k+1} = y_k + delta_s sin(theta_k + delta_theta/2); theta_{k+1} = wrap(theta_k + delta_theta).</p>
  <ul>
    <li>Hitung delta_s_L dan delta_s_R pada selang dt.</li>
    <li>Hitung delta_s dan delta_theta.</li>
    <li>Perbarui posisi x, y memakai sudut tengah lalu perbarui theta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot di (0, 0, 0) menempuh delta_s = 0,5 m sembari berbelok delta_theta = 0,2 rad. Bandingkan nilai y baru dari Euler vs midpoint. Kunci jawaban: Euler: y = 0,5 * sin(0) = 0,000 m; Midpoint: y = 0,5 * sin(0,1) = 0,0499 m (jauh lebih akurat).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada langkah sampling cukup kecil (dt <= 0,05 s).</p>

  <h4>Keterkaitan</h4>
  <p>Standar industri pada paket navigasi ROS dan perangkat keras robot bergerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung update posisi memakai theta lama saat berbelok sehingga robot selalu terlihat bergerak keluar dari lingkaran asli.</p>
  </details>

  <details>
  <summary><h3>C. Solusi busur lingkaran eksak untuk odometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan pembaruan pose eksak berdasarkan persamaan busur lingkaran konstan ketika kecepatan roda diasumsikan tetap dalam satu langkah sampling (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perpindahan lokal (dx, dy) untuk busur dengan R = delta_s / delta_theta.</li>
    <li>Penanganan khusus saat |delta_theta| sangat kecil (mendekati nol) memakai deret Taylor atau midpoint.</li>
    <li>Pemisahan bersih antara perpindahan kerangka lokal dan rotasi ke kerangka global.</li>
    <li>Kesetaraan matematis dengan peta eksponensial SE(2).</li>
    <li>Kelebihan saat laju sampling encoder lambat (misalnya 10-20 Hz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi eksak busur lingkaran bebas dari galat diskretisasi apabila rasio kecepatan roda konstan selama satu selang pencuplikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila |delta_theta| > 1e-6: R = delta_s / delta_theta; dx_R = R sin(delta_theta); dy_R = R (1 - cos(delta_theta)). Bila kecil: gunakan midpoint.</p>
  <ul>
    <li>Evaluasi delta_s dan delta_theta.</li>
    <li>Periksa ambang batas |delta_theta| untuk menghindari pembagian nol.</li>
    <li>Putar (dx_R, dy_R) dengan R(theta_k) lalu tambahkan ke pose lama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot di (0, 0, 0) menempuh delta_s = 1,0 m dan berbelok delta_theta = pi/2 rad (seperempat lingkaran). Hitung posisi akhir (x, y) eksak. Kunci jawaban: R = 1,0 / (pi/2) = 0,6366 m; dx_R = R * 1 = 0,6366 m; dy_R = R * (1 - 0) = 0,6366 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap memerlukan ambang cabang untuk menghindari 0/0 pada gerak lurus.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di perpustakaan robotika modern dan implementasi peta eksponensial SE(2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan cabang khusus saat delta_theta = 0 sehingga muncul nilai NaN begitu robot berjalan lurus.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi kecepatan dan penyaringan sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi kecepatan linier v dan sudut omega untuk pesan odometri tanpa memperkuat derau kuantisasi encoder (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan dasar v = delta_s / dt dan omega = delta_theta / dt.</li>
    <li>Masalah kuantisasi pada kecepatan sangat lambat (pulsa nol diselingi pulsa satu).</li>
    <li>Metode pengukuran selang waktu antar pulsa (period measurement) vs cacah pulsa.</li>
    <li>Penggunaan filter lolos rendah eksponensial ringan untuk tampilan kecepatan.</li>
    <li>Alasan jangan menyaring nilai posisi mentah dengan filter yang memberi jeda fase besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun pembaruan pose x, y, theta dapat dilakukan langsung dari delta_s, estimasi kecepatan sesaat v dan omega memerlukan perhatian terhadap derau kuantisasi encoder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Filter eksponensial: v_filt = alpha * v_raw + (1 - alpha) * v_filt_prev (0 < alpha <= 1).</p>
  <ul>
    <li>Hitung delta_s dan delta_theta dari selisih counter terbaru.</li>
    <li>Bagi dengan selang waktu nyata dt (bukan konstanta tebakan).</li>
    <li>Terapkan filter ringan hanya bila kecepatan dipakai untuk umpan balik PID.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Encoder mengirim 1 tick tiap 0,1 s pada laju baca 0,02 s. Apa yang terbaca jika memakai metode cacah pulsa mentah? Kunci jawaban: Empat sampel terbaca 0 m/s diikuti satu sampel melompat tinggi (efek gigi gergaji).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemrosesan sinyal perangkat lunak dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan data kecepatan untuk pengontrol PID dan prediksi filter Kalman di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dt nominal tetap padahal sistem operasi non-real-time memiliki jitter waktu antar pembacaan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak numerik odometri 4 langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan penelusuran manual pembaruan pose (x, y, theta) selama 4 langkah waktu memakai metode midpoint (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan pose awal (0, 0, 0) dan lebar jejak L = 0,5 m.</li>
    <li>Menghitung delta_s dan delta_theta tiap langkah.</li>
    <li>Mengisi tabel x, y, theta secara berurutan.</li>
    <li>Memeriksa kelayakan fisik total jarak tempuh dibanding jarak garis lurus awal ke akhir.</li>
    <li>Membandingkan hasil akhir dengan posisi sebenarnya bila tersedia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi tabel beberapa langkah memastikan alur perhitungan odometri dipahami utuh sebelum ditulis ke mikrokontroler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom tabel: [k | ds_L | ds_R | ds | dtheta | x | y | theta].</p>
  <ul>
    <li>Gunakan nilai ds_L dan ds_R yang diberikan tiap langkah.</li>
    <li>Hitung sudut tengah theta + dtheta/2.</li>
    <li>Perbarui koordinat x, y, dan theta langkah demi langkah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada langkah 1 dari pose (0,0,0), ds_L = 0,2 m dan ds_R = 0,2 m. Pada langkah 2, ds_L = 0,1 m dan ds_R = 0,2 m (L = 0,5 m). Hitung pose akhir langkah 2 dengan midpoint. Kunci jawaban: Akhir L1: (0,2, 0, 0). L2: ds = 0,15 m, dtheta = 0,2 rad, sudut tengah 0,1 rad -> x = 0,2 + 0,15 cos(0,1) = 0,3493 m, y = 0,15 sin(0,1) = 0,0150 m, theta = 0,2 rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan aritmetika dasar berurutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman akumulasi galat pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai x dan y lama yang sudah tertimpa atau memakai derajat alih-alih radian di fungsi cos/sin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sumber Galat dan Akumulasi Drift Odometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara sistematis galat sistematis maupun tak sistematis serta cara ketidakpastian pose tumbuh seiring jarak tempuh.</p>

  <details>
  <summary><h3>A. Galat sistematis vs galat non-sistematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan seluruh penyebab penyimpangan odometri ke dalam dua kelompok besar agar strategi penanganannya tepat sasaran (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sistematis: beda diameter roda, salah ukuran L, bias kemudi, resolusi terbatas.</li>
    <li>Galat non-sistematis: selip lantai licin, gundukan, kerikil, perubahan beban, lantai miring.</li>
    <li>Mengapa galat sistematis dapat diperbaiki melalui kalibrasi (Bab 10).</li>
    <li>Mengapa galat non-sistematis hanya bisa dikoreksi oleh sensor luar (IMU/LiDAR/peta).</li>
    <li>Dominasi galat sistematis di lantai datar vs non-sistematis di luar ruangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membedakan galat sistematis dari galat acak menentukan kapan perbaikan cukup dilakukan dengan kalibrasi meteran/perangkat lunak dan kapan membutuhkan sensor tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat total = galat sistematis (dapat dikalibrasi) + galat non-sistematis (stokastik/acak).</p>
  <ul>
    <li>Jalankan robot di lantai rata bersih berulang kali.</li>
    <li>Jika titik akhir selalu melenceng ke arah dan jarak yang sama, itu galat sistematis.</li>
    <li>Jika titik akhir menyebar acak di segala arah, itu galat non-sistematis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot selalu melengkung sedikit ke kiri ketika diperintahkan maju lurus 5 m pada lantai bersih. Jenis galat apa ini dan apa penyebab utamanya? Kunci jawaban: Galat sistematis, kemungkinan besar diameter roda kanan sedikit lebih besar daripada roda kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksonomi diagnostik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu langsung prosedur kalibrasi di Bab 10 dan fusi sensor di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mengkalibrasi parameter roda padahal penyimpangan sebenarnya disebabkan selip lantai basah.</p>
  </details>

  <details>
  <summary><h3>B. Dampak kesalahan diameter roda dan lebar jejak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sensitivitas linier dan sudut terhadap galat kecil pada jari-jari roda dan lebar jejak L (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat skala jarak akibat rata-rata diameter roda meleset sebesar epsilon_r.</li>
    <li>Kelengkungan palsu (robot melengkung padahal maju lurus) akibat selisih E_d = D_R / D_L.</li>
    <li>Galat sudut belok berulang akibat kesalahan lebar jejak E_b = L_aktual / L_nominal.</li>
    <li>Alasan kesalahan 1 mm pada roda berdiameter 100 mm sudah menghasilkan drift besar di 10 meter.</li>
    <li>Pengaruh tekanan ban karet dan beban muatan terhadap jari-jari efektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih ukuran sekecil 0,5 persen antara ban kiri dan kanan sudah cukup membuat robot menyimpang puluhan sentimeter setelah menempuh 10 meter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika D_R = 1,01 D_L dan robot berjalan lurus sejauh S = 10 m, sudut melenceng semu sekitar delta_theta = (0,01 * S) / L.</p>
  <ul>
    <li>Hitung efek selisih rasio E_d terhadap penyimpangan sudut per meter.</li>
    <li>Hitung efek rasio E_b terhadap galat sudut setiap belokan 90 derajat.</li>
    <li>Catat kedua rasio sebagai target estimasi di kalibrasi UMBmark.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot L = 0,5 m melaju sejauh S = 5 m dengan D_R hanya 1 persen lebih besar dari D_L. Berapa perkiraan simpangan sudut akhir bila keduanya berputar sama banyak? Kunci jawaban: delta_theta ≈ (0,01 * 5) / 0,5 = 0,10 rad (5,7 derajat).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gerak datar tanpa selip.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk memformulasi UMBmark pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan beban muatan berat tidak memengaruhi jari-jari efektif ban karet.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa galat sudut mendominasi drift posisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara geometris bahwa galat orientasi delta_theta tumbuh menjadi galat posisi lateral yang membesar sebanding dengan jarak tempuh (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat posisi awal e_pos tetap konstan jika orientasi benar.</li>
    <li>Galat sudut e_theta menimbulkan galat posisi lateral sebesar S * sin(e_theta) ≈ S * e_theta.</li>
    <li>Pertumbuhan tak terbatas (unbounded growth) bila tidak ada koreksi eksternal.</li>
    <li>Mengapa sensor giroskop IMU sangat bernilai tinggi bagi robot bergerak.</li>
    <li>Perhitungan toleransi sudut untuk akurasi dok 5 cm setelah 20 meter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam odometri jangka panjang, kesalahan orientasi merupakan musuh utama karena setiap kesalahan kecil akan terproyeksi menjadi simpangan samping yang terus membesar seiring jarak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat lateral akibat kesalahan sudut awal: e_lat = S * sin(delta_theta) ≈ S * delta_theta (untuk radian kecil).</p>
  <ul>
    <li>Tentukan toleransi simpangan posisi maksimum e_lat pada jarak tempuh S.</li>
    <li>Hitung batas kesalahan orientasi yang diizinkan delta_theta <= e_lat / S.</li>
    <li>Bandingkan batas tersebut dengan kualitas odometri roda saat ini.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot bergerak sejauh 20 m tanpa melihat landmark dan membutuhkan akurasi samping lebih baik dari 0,2 m. Berapa batas kesalahan sudut awal maksimumnya? Kunci jawaban: delta_theta <= 0,2 / 20 = 0,01 rad (sekitar 0,57 derajat).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis geometris satu segmen lurus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi fusi giroskop pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Fokus memperbaiki akurasi skala jarak (panjang) padahal penyimpangan utama di ruangan berasal dari kesalahan sudut belok.</p>
  </details>

  <details>
  <summary><h3>D. Model kovarians galat odometri (pertumbuhan elips)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan ketidakpastian pose (x, y, theta) sebagai matriks kovarians 3 x 3 yang terus membesar saat robot melangkah (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti elips ketidakpastian (uncertainty ellipse) 1-sigma dan 2-sigma di sekitar pose.</li>
    <li>Propagasi kovarians memakai Jacobian gerak F_p dan Jacobian derau F_u.</li>
    <li>Asumsi derau gerak proporsional terhadap jarak tempuh |delta_s_L| dan |delta_s_R|.</li>
    <li>Bentuk pisang (banana-shaped distribution) ketidakpastian saat sudut theta sangat tidak pasti.</li>
    <li>Peran matriks kovarians sebagai masukan prediksi EKF (Bab 12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain memperkirakan nilai pose tunggal, sistem navigasi profesional selalu memantau seberapa besar keraguan (kovarians) atas estimasi pose tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sigma_p(k+1) = F_p Sigma_p(k) F_p^T + F_u Sigma_u F_u^T.</p>
  <ul>
    <li>Tetapkan koefisien derau k_r dan k_l per meter jarak tempuh roda.</li>
    <li>Bentuk matriks kovarians input Sigma_u = diag(k_r |ds_R|, k_l |ds_L|).</li>
    <li>Perbarui matriks Sigma_p di setiap langkah prediksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila varians sudut awal adalah sigma_theta^2 = 0,0001 rad^2 (0,01 rad) dan robot bergerak maju S = 10 m tanpa derau baru, kira-kira berapa simpangan baku posisi lateral sigma_y? Kunci jawaban: sigma_y ≈ S * sigma_theta = 10 * 0,01 = 0,10 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan linearisasi orde satu (valid saat ketidakpastian sudut kecil).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai langkah prediksi Extended Kalman Filter di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan matriks kovarians odometri nol sehingga filter menolak mempercayai koreksi sensor LiDAR atau landmark.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnostik sumber galat dari plot lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pola sebaran titik akhir dari 10 kali uji bolak-balik guna menentukan tindakan perbaikan paling efisien (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola klaster rapat namun bergeser jauh dari titik nol -> galat sistematis.</li>
    <li>Pola menyebar berbentuk kipas melebar -> galat orientasi acak.</li>
    <li>Pola bergeser memanjang searah sumbu maju -> galat skala jari-jari roda.</li>
    <li>Pola meloncat satu kali secara acak -> selip lokal di satu segmen lantai.</li>
    <li>Rencana aksi perbaikan berdasarkan pola.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membaca pola sebaran uji lapangan menghemat banyak waktu perbaikan dengan mengarahkan tim tepat ke akar masalah fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rata-rata galat (bias) mengukur galat sistematis; simpangan baku (spread) mengukur galat non-sistematis.</p>
  <ul>
    <li>Catat koordinat akhir (dx, dy, dtheta) dari 5 sampai 10 kali percobaan ulang.</li>
    <li>Hitung nilai rata-rata dan simpangan baku.</li>
    <li>Cocokkan pola terhadap tabel gejala galat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dari 5 percobaan gerak maju 5 m, simpangan akhir x selalu sekitar +0,12 m dengan simpangan baku 0,01 m. Apa kesimpulan dan tindakan terbaik? Kunci jawaban: Bias skala jarak sistematis sekitar +2,4 persen; perbaiki parameter jari-jari efektif roda r di kode odometri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan diagnostik eksperimental sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data masukan untuk prosedur kalibrasi formal di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan dari hanya satu kali uji coba tanpa melihat pola sebaran pengulangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Model Gerak Probabilistik Odometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan model gerak odometri tiga langkah (rot1, trans, rot2) yang dipakai secara luas dalam lokalisasi filter partikel dan SLAM.</p>

  <details>
  <summary><h3>A. Dekomposisi (delta_rot1, delta_trans, delta_rot2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah selisih dua pose odometri berturutan menjadi tiga gerak elementer yang mudah dimodelkan deraunya (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung gerak putar awal delta_rot1 mengarah ke posisi baru.</li>
    <li>Menghitung gerak translasi lurus delta_trans.</li>
    <li>Menghitung gerak putar akhir delta_rot2 menuju orientasi akhir.</li>
    <li>Keunggulan independensi praktis terhadap frekuensi pencuplikan.</li>
    <li>Penanganan khusus saat delta_trans sangat kecil (putar di tempat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model odometri standar dalam robotika probabilistik memisahkan tiap langkah gerak menjadi putar-maju-putar untuk mempermudah penambahan derau Gaussian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d_trans = sqrt((x' - x)^2 + (y' - y)^2); d_rot1 = atan2(y' - y, x' - x) - theta; d_rot2 = theta' - theta - d_rot1.</p>
  <ul>
    <li>Ambil dua pembacaan pose odometri berturutan (x, y, theta) dan (x', y', theta').</li>
    <li>Hitung d_trans, d_rot1, dan d_rot2 memakai normalisasi sudut.</li>
    <li>Gunakan ketiganya dalam simulasi partikel atau prediksi filter.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Odometri berpindah dari (0, 0, 0) ke (1, 1, pi/2). Hitung d_trans, d_rot1, dan d_rot2. Kunci jawaban: d_trans = sqrt(2) = 1,414 m; d_rot1 = atan2(1,1) - 0 = pi/4; d_rot2 = pi/2 - 0 - pi/4 = pi/4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila selang antar sampel cukup singkat agar lintasan mendekati garis lurus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar model prediksi gerak pada lokalisasi Monte Carlo (MCL) di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa kasus gerak mundur sehingga d_rot1 terlihat melompat sebesar pi (180 derajat).</p>
  </details>

  <details>
  <summary><h3>B. Empat parameter derau alpha_1 sampai alpha_4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami makna fisik keempat koefisien derau model gerak odometri untuk penalaan filter lokalisasi (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>alpha_1: kontribusi galat rotasi akibat gerak rotasi.</li>
    <li>alpha_2: kontribusi galat rotasi akibat gerak translasi.</li>
    <li>alpha_3: kontribusi galat translasi akibat gerak translasi.</li>
    <li>alpha_4: kontribusi galat translasi akibat gerak rotasi.</li>
    <li>Contoh nilai awal wajar untuk lantai dalam ruangan vs luar ruangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat parameter alpha menentukan bentuk dan laju penyebaran awan partikel saat robot bergerak tanpa koreksi sensor luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>var(rot1) = a1 d_rot1^2 + a2 d_trans^2; var(trans) = a3 d_trans^2 + a4 (d_rot1^2 + d_rot2^2); var(rot2) = a1 d_rot2^2 + a2 d_trans^2.</p>
  <ul>
    <li>Tentukan nilai awal kecil untuk alpha_1..alpha_4 pada lantai rata bersih.</li>
    <li>Perbesar alpha_1 dan alpha_2 jika robot sering melenceng sudut di lantai licin.</li>
    <li>Validasi penyebaran awan partikel terhadap sebaran aktual robot di lapangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika robot sering selip jarak saat berbelok di tempat, parameter alpha mana yang terutama harus dinaikkan? Kunci jawaban: alpha_4 (galat translasi akibat rotasi) dan alpha_1 (galat rotasi akibat rotasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penalaan kualitatif dan model varians kuadratik standar.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat menyetel filter AMCL atau lokalisasi berbasis peta di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel seluruh nilai alpha mendekati nol sehingga partikel tidak pernah cukup menyebar untuk menangkap selip nyata.</p>
  </details>

  <details>
  <summary><h3>C. Sampling partikel dari model gerak odometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan algoritma penarikan sampel pose baru (x_t, y_t, theta_t) untuk satu partikel filter menggunakan derau acak nol-rata (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan sampel derau nol-rata ke d_rot1, d_trans, dan d_rot2.</li>
    <li>Mengevaluasi posisi baru dari (d_rot1_hat, d_trans_hat, d_rot2_hat).</li>
    <li>Menghasilkan distribusi melengkung alami (banana shape) untuk banyak partikel.</li>
    <li>Kecepatan eksekusi ribuan partikel secara waktu nyata.</li>
    <li>Pentingnya menyamakan satuan derau terhadap radian dan meter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alih-alih menghitung integral kontinu, filter partikel mensimulasikan ratusan hingga ribuan hipotesis pose dengan menambahkan derau acak ke setiap perintah odometri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_hat = x + d_trans_hat * cos(theta + d_rot1_hat); y_hat = y + d_trans_hat * sin(theta + d_rot1_hat); theta_hat = theta + d_rot1_hat + d_rot2_hat.</p>
  <ul>
    <li>Hitung varians dari d_rot1, d_trans, d_rot2 memakai alpha_1..alpha_4.</li>
    <li>Ambil tiga bilangan acak Gaussian sesuai varians masing-masing.</li>
    <li>Perbarui posisi partikel memakai nilai terganggu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika robot punya 500 partikel yang semuanya bermula di (0,0,0) lalu maju 1 m lurus dengan varians sudut kecil, seperti apa bentuk sebaran partikel setelah 1 m? Kunci jawaban: Berbentuk busur tipis mirip bulan sabit atau pisang di sekitar x = 1 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tahap pembobotan sensor LiDAR (dibahas pada Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan odometri Bab 7-8 langsung dengan algoritma lokalisasi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan derau Gaussian langsung ke (x, y) tanpa memutar melalui d_rot1 sehingga bentuk fisik penyebaran meleset.</p>
  </details>

  <details>
  <summary><h3>D. Menangani gerak mundur dan putar di tempat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah lompatan artifisial sebesar pi radian pada d_rot1 ketika robot bergerak mundur dalam model gerak probabilistik (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa atan2(dy, dx) mengarah ke belakang saat robot mundur.</li>
    <li>Mendeteksi gerak mundur memakai produk titik antara arah hadap dan vektor perpindahan.</li>
    <li>Membalik tanda d_trans menjadi negatif saat mundur agar d_rot1 tetap kecil.</li>
    <li>Menetapkan d_rot1 = 0 bila d_trans < ambang minimum (misalnya 0,005 m).</li>
    <li>Dampak positif terhadap stabilitas penyebaran partikel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa penyesuaian arah mundur, model putar-maju-putar akan mengira robot berputar 180 derajat lalu maju, sehingga menyuntikkan derau sudut raksasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dx cos(theta) + dy sin(theta) < 0: setel d_trans = -d_trans dan sesuaikan d_rot1 = wrap(d_rot1 + pi).</p>
  <ul>
    <li>Hitung perpindahan (dx, dy) dan periksa proyeksinya ke arah hadap robot.</li>
    <li>Jika proyeksi negatif (gerak mundur), balik tanda d_trans dan geser d_rot1 sebesar pi.</li>
    <li>Jika |d_trans| < 0,005 m, abaikan d_rot1 dan masukkan seluruh perubahan sudut ke d_rot2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot di (0, 0, 0) mundur lurus ke (-0,5, 0, 0). Apa nilai (d_rot1, d_trans, d_rot2) tanpa vs dengan koreksi mundur? Kunci jawaban: Tanpa koreksi: (pi, +0,5, -pi); dengan koreksi mundur: (0, -0,5, 0) sehingga derau sudut tidak meledak.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus tepi implementasi perangkat lunak lokalisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan model probabilistik pada manuver parkir dan dok mundur.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penanganan gerak mundur pada AGV yang rutin bergerak maju-mundur di stasiun pengisian.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan EKF Gaussian vs partikel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan cukup memakai representasi elips Gaussian (EKF) dibanding sebaran awan partikel (MCL) berdasarkan bentuk ketidakpastian (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan elips Gaussian: sangat hemat memori dan cepat dihitung.</li>
    <li>Kelebihan partikel: mampu menangkap sebaran multi-modal (robot bingung di dua lorong identik).</li>
    <li>Risiko kesalahan linearisasi EKF saat ketidakpastian sudut besar.</li>
    <li>Biaya komputasi partikel saat ruangan sangat luas.</li>
    <li>Kombinasi penggunaan di sistem navigasi nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Representasi Gaussian ideal untuk melacak satu hipotesis pose yang sudah diketahui awalnya, sedangkan partikel unggul ketika lokasi awal tidak diketahui atau ambigu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>EKF: 1 mean + 1 kovarians 3 x 3 | MCL: himpunan N hipotesis (x_i, y_i, theta_i, w_i).</p>
  <ul>
    <li>Tentukan apakah robot sudah mengetahui posisi awalnya (tracking) atau tidak (global localization).</li>
    <li>Pertimbangkan kapasitas CPU terpasang.</li>
    <li>Pilih pendekatan Gaussian untuk pelacakan cepat atau partikel untuk lingkungan ambigu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot penyedot debu diangkat pengguna lalu ditaruh di ruang lain tanpa diberi tahu posisinya (kidnapped robot). Pendekatan mana lebih cocok? Kunci jawaban: Filter partikel (MCL), karena mampu menyebar hipotesis di seluruh ruangan sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan konseptual sebelum membahas masing-masing metode pada Bab 12 dan Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup paruh pertama buku sebelum beralih ke kalibrasi, IMU, lokalisasi, dan SLAM di Bab 10-18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan EKF tunggal saat posisi awal belum diketahui sehingga filter terjebak di titik yang salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kalibrasi Odometri Sistematis (UMBmark)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan prosedur kalibrasi baku Borenstein-Feng (UMBmark) untuk mengukur dan mengoreksi kesalahan diameter roda serta lebar jejak secara kuantitatif.</p>

  <details>
  <summary><h3>A. Prinsip uji persegi dua arah (CW dan CCW)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menjalankan lintasan persegi searah jarum jam (CW) dan berlawanan arah jarum jam (CCW) dapat memisahkan efek beda diameter roda dari salah lebar jejak (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan lebar jejak E_b menyebabkan galat sudut berakumulasi searah saat berbelok.</li>
    <li>Kesalahan rasio diameter E_d menyebabkan lintasan lurus melengkung konsisten.</li>
    <li>Pada arah CW dan CCW, efek E_b saling berlawanan sedangkan efek E_d searah.</li>
    <li>Menjalankan minimal 5 kali percobaan per arah untuk meredam derau acak.</li>
    <li>Posisi pengukuran akhir terhadap titik awal memakai pita ukur atau penanda lantai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua arah UMBmark dirancang secara khusus sehingga dua galat sistematis terbesar robot diferensial terpisah bersih menjadi dua persamaan aljabar independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E_b = L_aktual / L_nominal; E_d = D_R / D_L.</p>
  <ul>
    <li>Tandai titik awal dan sumbu acuan X-Y pada lantai rata minimal 5 m x 5 m.</li>
    <li>Jalankan robot menempuh persegi sisi L_side (misalnya 4 m) sebanyak 5 kali CW.</li>
    <li>Ulangi 5 kali CCW dan catat koordinat akhir (x_err, y_err) terhadap titik awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila pada uji CW robot selalu berhenti 20 cm di sebelah kanan titik awal dan pada uji CCW berhenti 20 cm di sebelah kiri titik awal, parameter mana yang dominan salah? Kunci jawaban: Kesalahan lebar jejak E_b (karena efek berbalik tanda antara CW dan CCW).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada robot penggerak diferensial dua roda di permukaan datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah praktis untuk memperbaiki galat sistematis yang diklasifikasi pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan uji satu arah sehingga tidak bisa membedakan apakah robot salah diameter ban atau salah ukuran lebar jejak L.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung faktor koreksi E_b dan E_d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus rata-rata simpangan x dan y dari kelompok CW dan CCW untuk memperoleh parameter koreksi E_b dan E_d (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung pusat klaster (x_cg_cw, y_cg_cw) dan (x_cg_ccw, y_cg_ccw).</li>
    <li>Menghitung konstanta sudut alpha dari selisih klaster CW dan CCW.</li>
    <li>Menghitung rasio E_b = (pi/2) / (pi/2 - alpha) (untuk alpha dalam radian, atau E_b = 90 / (90 - alpha_deg)) atau bentuk koreksi lebar jejak L_aktual.</li>
    <li>Menghitung rasio diameter E_d = (R + L_aktual/2) / (R - L_aktual/2).</li>
    <li>Memasukkan konstanta koreksi c_L dan c_R ke firmware odometri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus UMBmark mengubah pengamatan koordinat akhir lapangan menjadi nilai koreksi diameter dan lebar jejak yang siap ditanamkan ke kode robot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>alpha = (x_cg_cw - x_cg_ccw) / (-4 * L_side); beta = (x_cg_cw + x_cg_ccw) / (-4 * L_side); R = (L_side / 2) / sin(beta/2).</p>
  <ul>
    <li>Hitung rata-rata galat (x_err, y_err) untuk kelompok CW dan CCW.</li>
    <li>Evaluasi alpha dan beta dalam radian.</li>
    <li>Hitung E_b dan E_d lalu terapkan faktor kompensasi pada pembacaan encoder kiri/kanan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika hasil kalibrasi memberikan E_d = D_R / D_L = 1,01 (roda kanan 1 persen lebih besar), bagaimana faktor koreksi c_R dan c_L agar kedua roda setara? Kunci jawaban: c_R = 2 / (1 + 1/E_d) ≈ 1,005 dan c_L = 2 / (1 + E_d) ≈ 0,995 (kalikan pembacaan encoder masing-masing).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan sudut kecil berlaku selama galat per sisi masih wajar (di bawah beberapa derajat).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan di fungsi konversi pulsa encoder Bab 7 A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan koreksi terbalik tanda sehingga simpangan robot justru menjadi dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Kalibrasi faktor skala jarak (linear scale)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan faktor koreksi jari-jari efektif roda rata-rata r_eff melalui uji gerak lurus jarak terukur (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur jarak tempuh sebenarnya S_nyata memakai pita ukur laser atau meteran baja.</li>
    <li>Membandingkan terhadap jarak yang dilaporkan odometri S_odom.</li>
    <li>Menghitung faktor koreksi skala E_s = S_nyata / S_odom.</li>
    <li>Pentingnya menjalankan uji pada kondisi beban muatan kerja normal.</li>
    <li>Mengulangi uji maju dan mundur untuk mengecek simetri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah rasio kedua roda dan lebar jejak seimbang, kalibrasi skala memastikan 10,00 meter di peta digital tepat sama dengan 10,00 meter di lantai pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>r_eff_baru = r_eff_lama * (S_nyata / S_odom).</p>
  <ul>
    <li>Perintahkan robot melaju lurus sejauh 5 sampai 10 m.</li>
    <li>Ukur jarak nyata antar tanda awal dan akhir menggunakan meteran akurat.</li>
    <li>Perbarui parameter jari-jari efektif roda dengan faktor rasio S_nyata / S_odom.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot r = 0,0500 m diperintahkan melaju 5,00 m menurut odometri, tetapi meteran mencatat 4,90 m. Hitung r_eff baru. Kunci jawaban: r_eff = 0,0500 * (4,90 / 5,00) = 0,0490 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan lantai datar tanpa selip ban.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kalibrasi E_b dan E_d menjadi tiga parameter lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi skala jarak sebelum memperbaiki kelengkungan lintasan akibat E_d.</p>
  </details>

  <details>
  <summary><h3>D. Validasi pasca-kalibrasi dan metrik akurasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ulang lintasan persegi setelah parameter baru diterapkan untuk mengukur penurunan galat maksimum E_max (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung jarak rata-rata dari titik awal r_cg_cw dan r_cg_ccw.</li>
    <li>Definisi metrik ringkas E_max = max(r_cg_cw, r_cg_ccw).</li>
    <li>Target wajar penurunan galat setelah kalibrasi (biasanya membaik 5 sampai 10 kali lipat).</li>
    <li>Menyimpan parameter kalibrasi per unit robot (bukan disamakan antar unit produksi).</li>
    <li>Jadwal kalibrasi ulang periodik saat tapak ban mulai aus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan kalibrasi dibuktikan dengan pengulangan uji persegi yang menunjukkan klaster titik akhir berkumpul jauh lebih dekat ke titik nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>r_cg = sqrt(x_cg^2 + y_cg^2); E_max = max(r_cg_cw, r_cg_ccw).</p>
  <ul>
    <li>Jalankan kembali 5 uji CW dan 5 uji CCW dengan parameter baru.</li>
    <li>Hitung E_max baru dan bandingkan dengan nilai sebelum kalibrasi.</li>
    <li>Simpan nilai kalibrasi final dalam berkas konfigurasi tiap robot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebelum kalibrasi tercatat klaster CW di (0,18, 0,24) m dan CCW di (-0,15, 0,20) m. Hitung E_max awal. Kunci jawaban: r_cw = sqrt(0,0324+0,0576) = 0,30 m; r_ccw = 0,25 m; maka E_max = 0,30 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar benchmark lapangan dalam ruangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus perbaikan odometri murni sebelum masuk ke sensor luar Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya kalibrasi sudah beres tanpa menjalankan satu putaran validasi ulang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak angka lengkap kalibrasi UMBmark</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio koreksi parameter lebar jejak dan skala dari satu set data pengujian lapangan sederhana (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rata-rata galat CW dan CCW dari 3 sampel per arah.</li>
    <li>Mengevaluasi perkiraan galat sudut belok per tikungan 90 derajat.</li>
    <li>Menentukan apakah L_aktual harus diperbesar atau diperkecil.</li>
    <li>Memeriksa kelayakan angka hasil kalibrasi (biasanya berubah kurang dari 5 persen).</li>
    <li>Mendokumentasikan parameter sebelum dan sesudah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan numerik ringkas memastikan alur pengubahan data meteran menjadi angka konfigurasi robot berjalan bebas salah tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika galat sudut belok 90 derajat sebesar +2 derajat (belok berlebihan/over-steering), berarti L_nominal terlalu besar dibanding L_aktual sehingga nilai L di firmware perlu diturunkan: L_aktual = L_nominal * (theta_perintah / theta_aktual).</p>
  <ul>
    <li>Evaluasi arah kecenderungan putar berlebih atau kurang.</li>
    <li>Hitung faktor koreksi sudut aktual / sudut perintah.</li>
    <li>Sesuaikan nilai L_aktual dan uji ulang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot L = 0,40 m diperintahkan berputar 360 derajat (1 putaran penuh), tetapi berhenti di 369 derajat (over-steering 2,5 persen). Hitung L_aktual terkoreksi. Kunci jawaban: L_aktual = 0,40 * (360 / 369) = 0,3902 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh penyederhanaan uji putar tunggal untuk memahami arah koreksi L.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar sebelum kalibrasi sensor IMU di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoreksi L ke arah yang salah sehingga belok 369 derajat makin melebar menjadi 378 derajat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sensor Proprioseptif dan Eksteroseptif untuk Robot Bergerak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara kerja, karakteristik derau, dan batas operasi sensor utama yang melengkapi odometri roda.</p>

  <details>
  <summary><h3>A. Sensor IMU: giroskop dan akselerometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan besaran yang diukur oleh giroskop MEMS dan akselerometer serta sumber drift bias waktu (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Giroskop mengukur kecepatan sudut omega_z (rad/s) langsung tanpa bergantung selip roda.</li>
    <li>Akselerometer mengukur percepatan linier plus komponen gravitasi.</li>
    <li>Masalah bias giroskop (zero-rate offset) yang terintegrasi menjadi drift sudut.</li>
    <li>Random walk sudut akibat derau putih pengukuran.</li>
    <li>Kalibrasi cepat bias diam saat robot dinyalakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Giroskop MEMS merupakan pendamping terbaik encoder roda karena tetap mengukur putaran badan secara akurat meskipun roda sedang selip di lantai licin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>omega_ukur = omega_asli + b_g + n_g; estimasi bias diam: b_g_hat = rata-rata omega_ukur selama 2-5 detik diam.</p>
  <ul>
    <li>Jaga robot diam sempurna selama beberapa detik saat startup untuk mengestimasi bias b_g.</li>
    <li>Kurangkan b_g dari setiap pembacaan mentah giroskop.</li>
    <li>Pantau perubahan bias akibat pemanasan suhu chip IMU.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Giroskop memiliki bias sisa 0,002 rad/s setelah kalibrasi. Berapa derajat drift sudut yang terakumulasi setelah 100 detik? Kunci jawaban: 0,002 * 100 = 0,20 rad = 11,46 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengukuran yaw bidang datar 2D dari IMU 6-sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk fusi sensor EKF di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan keluaran akselerometer dua kali untuk mendapatkan posisi x, y tanpa sensor luar (drift tumbuh kuadratik sangat cepat).</p>
  </details>

  <details>
  <summary><h3>B. Sensor jarak ultrasonik, inframerah, dan ToF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan jangkauan, sudut pancaran, laju baca, dan kelemahan sensor jarak sederhana untuk deteksi halangan dekat (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ultrasonik: kerucut lebar, tahan kaca/bening, rentan pantulan miring dan crosstalk.</li>
    <li>Inframerah (IR) triangulasi: murah, pendek, peka warna/kilap permukaan.</li>
    <li>Time-of-Flight (ToF) optik tunggal: sempit, cepat, akurasi baik pada jarak pendek.</li>
    <li>Pemakaian utama sebagai bumper virtual pengaman.</li>
    <li>Batas kemampuan dalam mendukung lokalisasi peta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor jarak murah sangat berguna untuk mencegah tabrakan jarak dekat, tetapi terlalu sempit atau berderau untuk pemetaan geometris presisi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ultrasonik: jarak d = (c_suara * t_tof) / 2, dengan c_suara sekitar 343 m/s pada 20 derajat C.</p>
  <ul>
    <li>Pilih ultrasonik untuk mendeteksi dinding kaca transparan yang ditembus laser.</li>
    <li>Jadwalkan penembakan bergantian agar tidak saling mengganggu (crosstalk).</li>
    <li>Gabungkan dengan sensor LiDAR untuk perlindungan lengkap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pulsa ultrasonik kembali setelah waktu tempuh bolak-balik t = 0,010 s pada suhu 20 derajat C. Hitung jarak rintangan. Kunci jawaban: d = (343 * 0,010) / 2 = 1,715 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian elektronika pengkondisi sinyal analog.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur keselamatan robot pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang satu sensor ultrasonik untuk mendeteksi kaki kursi tipis atau benda berbulu yang menyerap suara.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip kerja LiDAR 2D planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pengukuran jarak berbasis laser putar (range & bearing), karakteristik derau, dan batas operasi LiDAR 2D (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format keluaran LaserScan: vektor jarak r_i pada sudut theta_i berjarak tetap.</li>
    <li>Rentang ukur lazim (0,1 m sampai 20-50 m) dan frekuensi putar (5-20 Hz).</li>
    <li>Masalah kaca bening, cermin, dan permukaan hitam penyerap sinar laser.</li>
    <li>Distorsi gerakan (motion skew) ketika robot berputar cepat selama satu sapuan.</li>
    <li>Keunggulan sebagai sensor utama lokalisasi dalam ruangan (indoor).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LiDAR 2D menghasilkan penampang akurat geometri ruangan di sekitar robot sehingga menjadi tulang punggung lokalisasi AMCL dan SLAM modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik pantulan lokal: x_i = r_i cos(alpha_i), y_i = r_i sin(alpha_i) untuk setiap berkas i dengan r_min <= r_i <= r_max.</p>
  <ul>
    <li>Filter titik di luar rentang r_min..r_max serta nilai NaN/Inf.</li>
    <li>Masking sudut yang terhalang tiang rangka robot sendiri.</li>
    <li>Kompensasi waktu tiap berkas bila robot berputar cepat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Berkas LiDAR pada sudut 30 derajat mengembalikan jarak r = 4,0 m. Tentukan koordinat lokal (x, y) titik tersebut. Kunci jawaban: x = 4,0 cos(30) = 3,464 m; y = 4,0 sin(30) = 2,000 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada LiDAR 2D planar bidang datar; LiDAR 3D hanya disinggung konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai masukan scan matching (Bab 14) dan MCL (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kaca jendela atau pintu geser kaca otomatis terdeteksi oleh LiDAR standar tanpa sensor ultrasonik pendamping.</p>
  </details>

  <details>
  <summary><h3>D. Kamera monokuler, stereo, dan penanda visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan peran kamera untuk deteksi penanda fiducial (AprilTag/ArUco) dan pengamatan lingkungan kaya tekstur (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kode visual fiducial untuk mengetahui pose absolut presisi tinggi saat docking.</li>
    <li>Perbedaan kamera monokuler (tanpa skala langsung) vs kamera stereo/RGB-D (berjarak).</li>
    <li>Ketergantungan terhadap pencahayaan, blur gerak, dan kalibrasi intrinsik kamera.</li>
    <li>Beban komputasi pemrosesan citra dibanding LiDAR 2D.</li>
    <li>Peran sebagai sensor komplemen di ruangan simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penanda visual seperti AprilTag menyediakan cara berbiaya rendah untuk mereset galat odometri hingga presisi sentimeter di titik penting seperti stasiun pengisian daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transformasi kamera-ke-penanda ^C_M T digabungkan dengan lokasi peta penanda ^I_M T untuk mendapatkan pose robot ^I_R T.</p>
  <ul>
    <li>Kalibrasi parameter intrinsik kamera (panjang fokus dan distorsi lensa).</li>
    <li>Pasang penanda fiducial datar pada lokasi tetap yang tercatat di peta.</li>
    <li>Gunakan estimasi pose penanda untuk mengoreksi akumulasi drift.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa kamera monokuler tunggal tidak bisa langsung mengetahui jarak metrik ke dinding polos tanpa referensi ukuran diketahui? Kunci jawaban: Karena proyeksi perspektif kehilangan informasi skala kedalaman (scale ambiguity).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual tanpa algoritma fitur citra ORB/SIFT rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan persepsi visual dengan koreksi landmark di Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang penanda fiducial kecil di area lampu silau sehingga pembacaan pose melompat-lompat.</p>
  </details>

  <details>
  <summary><h3>E. GNSS/GPS dan RTK untuk robot luar ruangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai tingkat akurasi, batasan gedung tinggi/kanopi pohon, serta integrasi GNSS-RTK pada robot bergerak luar ruangan (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi GPS standar (2-5 m) vs koreksi diferensial RTK (1-3 cm).</li>
    <li>Efek multipath pantulan sinyal dari dinding gedung dan hilangnya sinyal di bawah atap.</li>
    <li>Laju pembaruan rendah (1-10 Hz) dibanding IMU dan encoder (50-200 Hz).</li>
    <li>Konversi lintang-bujur (WGS84) ke koordinat bidang lokal ENU (East-North-Up).</li>
    <li>Alasan GNSS tidak memberi informasi arah hadap saat robot diam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang terbuka, GNSS-RTK memberikan referensi posisi global bebas drift jangka panjang, tetapi tetap membutuhkan odometri dan IMU untuk mengisi celah antar sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinat posisi ENU (e, n) dihitung relatif terhadap satu titik asal peta global (lat0, lon0).</p>
  <ul>
    <li>Konversi data satelit ke kerangka meteran lokal ENU.</li>
    <li>Periksa status kualitas solusi (Fix vs Float vs Single) sebelum memasukkan ke filter.</li>
    <li>Naikkan kovarians pengukuran secara otomatis bila kualitas sinyal memburuk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa robot traktor diam yang hanya memakai satu antena GPS tunggal tidak bisa mengetahui ke arah mana hidungnya menghadap? Kunci jawaban: Satu antena GPS hanya melaporkan posisi titik (x, y); arah hadap membutuhkan gerak maju atau dua antena terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan integrasi GNSS tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta pilihan sensor antara lingkungan indoor dan outdoor.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sinyal GPS kualitas buruk (multipath) untuk langsung menimpa estimasi odometri yang jauh lebih halus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Fusi Sensor Dasar: Odometri dan IMU</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan encoder roda dan giroskop IMU untuk menekan laju pertumbuhan galat orientasi secara drastis.</p>

  <details>
  <summary><h3>A. Filter komplementer untuk estimasi sudut yaw</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang filter komplementer sederhana yang memadukan prediksi cepat giroskop dengan rujukan orientasi jangka panjang (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan giroskop pada frekuensi tinggi (mulus, tahan selip sesaat).</li>
    <li>Kelebihan encoder atau magnetometer pada jangka panjang (tidak punya drift bias waktu).</li>
    <li>Persamaan penggabungan berbobot tetap alpha.</li>
    <li>Pemilihan konstanta alpha berdasarkan waktu tanggap yang diinginkan.</li>
    <li>Kesederhanaan komputasi pada mikrokontroler kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter komplementer memberikan cara paling sederhana dan ringkas untuk menggabungkan dua sensor sudut yang saling menutupi kelemahan masing-masing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>theta_k = wrap( alpha * (theta_{k-1} + omega_gyro * dt) + (1 - alpha) * theta_ref ), dengan alpha lazim 0,95 sampai 0,99.</p>
  <ul>
    <li>Normalisasi selisih antara sudut prediksi giroskop dan sudut referensi.</li>
    <li>Terapkan bobot komplementer untuk menghasilkan sudut koreksi.</li>
    <li>Simpan sudut baru untuk siklus berikutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dengan alpha = 0,98, theta_gyro = 10,0 derajat, dan theta_ref = 10,5 derajat, hitung sudut keluaran filter. Kunci jawaban: 0,98(10,0) + 0,02(10,5) = 9,80 + 0,21 = 10,01 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi ringan saat sumber daya komputasi terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar intuitif sebelum beralih ke Extended Kalman Filter (EKF) di subbab B-D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sudut secara linier biasa tanpa normalisasi wrap saat melewati batas 180/-180 derajat.</p>
  </details>

  <details>
  <summary><h3>B. Langkah prediksi Extended Kalman Filter (EKF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan langkah prediksi keadaan dan kovarians EKF untuk model gerak robot bergerak non-linier (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor keadaan x_k = [x, y, theta]^T.</li>
    <li>Prediksi rata-rata pose memakai fungsi transisi non-linier g(x_{k-1}, u_k).</li>
    <li>Linearisasi memakai matriks Jacobian F_k = dg/dx.</li>
    <li>Pembaruan matriks kovarians P_k^- = F_k P_{k-1} F_k^T + Q_k.</li>
    <li>Arti matriks derau proses Q_k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada langkah prediksi, EKF memajukan estimasi pose dan sekaligus memperbesar elips ketidakpastian P sesuai derau gerak model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x_hat^- = g(x_hat, u); P^- = F P F^T + Q.</p>
  <ul>
    <li>Hitung pose prediksi memakai persamaan midpoint dari Bab 7.</li>
    <li>Evaluasi Jacobian F terhadap variabel (x, y, theta).</li>
    <li>Perbarui matriks kovarians P^-.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika robot diam dan encoder melaporkan gerak nol tetapi matriks Q tetap bernilai positif kecil, apa yang terjadi pada P^- tiap siklus? Kunci jawaban: Ketidakpastian P^- terus meningkat sedikit demi sedikit.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model 3-keadaan planar tanpa meluaskan ke bias IMU penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan langsung bagi langkah koreksi di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengevaluasi ulang Jacobian F pada sudut theta terbaru sehingga elips ketidakpastian menghadap arah yang keliru.</p>
  </details>

  <details>
  <summary><h3>C. Langkah koreksi (update) EKF dengan pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan pembaruan Bayesian EKF menggunakan inovasi pengukuran, matriks penguatan Kalman K, dan kovarians pengukuran R (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor inovasi y = z - h(x_hat^-).</li>
    <li>Kovarians inovasi S = H P^- H^T + R.</li>
    <li>Penguatan Kalman K = P^- H^T S^(-1) sebagai bobot kepercayaan relatif.</li>
    <li>Pembaruan estimasi pose x_hat = x_hat^- + K y.</li>
    <li>Pembaruan kovarians P = (I - K H) P^- (selalu mengecilkan ketidakpastian).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah koreksi EKF menyeimbangkan keyakinan terhadap model gerak (P^-) dengan ketelitian sensor luar (R) melalui penguatan Kalman yang optimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>K = P^- H^T (H P^- H^T + R)^(-1); x_hat = x_hat^- + K (z - h(x_hat^-)); P = (I - K H) P^-.</p>
  <ul>
    <li>Hitung selisih pengukuran nyata z terhadap prediksi sensor h(x_hat^-).</li>
    <li>Hitung penguatan Kalman K.</li>
    <li>Koreksi pose x_hat dan perkecil matriks kovarians P.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk kasus 1D dengan P^- = 4,0, H = 1, dan R = 1,0 (sensor 4x lebih akurat secara varians), hitung penguatan Kalman K. Kunci jawaban: K = 4,0 / (4,0 + 1,0) = 0,8 (filter memercayai 80 persen pengukuran baru).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pengukuran dengan derau Gaussian mendekati nol-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti lokalisasi berbasis landmark pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan normalisasi sudut pada vektor inovasi y saat pengukuran berupa sudut heading.</p>
  </details>

  <details>
  <summary><h3>D. Menala matriks Q dan R secara sistematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur nilai kovarians derau proses Q dan derau pengukuran R agar EKF responsif sekaligus mulus tanpa berosilasi (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna rasio relatif antara Q dan R (bukan sekadar angka absolut).</li>
    <li>Mengambil nilai awal R langsung dari lembar data sensor (simpangan baku kuadrat).</li>
    <li>Gejala R terlalu kecil (filter mengikuti derau lonjakan sensor).</li>
    <li>Gejala Q terlalu kecil (filter terlalu percaya diri dan menolak koreksi sensor).</li>
    <li>Penggunaan uji inovasi terstandar (NIS) secara konseptual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penalaan EKF adalah seni menyelaraskan seberapa besar kita memercayai model kinematika terhadap seberapa besar kita memercayai sensor eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_ii = sigma_sensor_i^2 (satuan m^2 atau rad^2).</p>
  <ul>
    <li>Ukur varians diam setiap sensor untuk mengisi diagonal R.</li>
    <li>Ukur drift odometri per meter untuk mengisi dasar Q.</li>
    <li>Uji pada lintasan berbelok dan periksa kelancaran estimasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika Anda mengalikan baik Q maupun R dengan angka 10, bagaimana dampaknya terhadap penguatan Kalman K dalam kondisi tunak? Kunci jawaban: Hampir tidak berubah, karena K ditentukan oleh rasio relatif P^- terhadap R.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan penalaan praktis lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung implementasi paket fusi sensor standar seperti robot_localization.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel diagonal Q dan R secara acak tanpa memperhatikan satuan kuadrat (meter vs radian).</p>
  </details>

  <details>
  <summary><h3>E. Latihan penolakan outlier (gating Mahalanobis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah satu pembacaan sensor rusak atau lompatan multipath merusak estimasi pose EKF dengan uji jarak Mahalanobis (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan selisih sederhana |z - h(x)| tidak memperhitungkan besar ketidakpastian saat ini.</li>
    <li>Rumus kuadrat jarak Mahalanobis d^2 = y^T S^(-1) y.</li>
    <li>Ambang chi-kuadrat untuk menolak outlier (misalnya d^2 > 9,21 untuk 2 DOF pada keyakinan 99 persen).</li>
    <li>Tindakan saat outlier terdeteksi: lewati langkah koreksi untuk sampel tersebut.</li>
    <li>Kewaspadaan bila terjadi penolakan beruntun (tanda robot sudah hilang posisi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji gating statistik melindungi estimasi pose dari data salah seperti pantulan kaca, penanda visual salah baca, atau lonjakan sinyal GPS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terima pengukuran hanya bila d^2 = y^T S^(-1) y <= gamma_thresh.</p>
  <ul>
    <li>Hitung inovasi y dan matriks kovarians inovasi S.</li>
    <li>Evaluasi skalar d^2 = y^T S^(-1) y.</li>
    <li>Tolak pembaruan bila melebihi ambang gamma_thresh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk pengukuran skalar 1D dengan y = 0,6 m dan S = 0,04 m^2, hitung d^2. Apakah diterima pada ambang 9,0 (3-sigma)? Kunci jawaban: d^2 = 0,36 / 0,04 = 9,0 (tepat di batas; nilai lebih besar ditolak).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perlindungan tingkat pengukuran tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan EKF di lingkungan industri yang ramai orang dan forklift.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima semua pembaruan pengukuran mentah tanpa saringan sehingga satu pantulan liar menggeser posisi robot beberapa meter.</p>
  </details>

  <details>
  <summary><h3>F. Sinkronisasi waktu antar sensor (timestamping)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi keterlambatan data (latency) dan perbedaan laju pencuplikan antara encoder, IMU, dan LiDAR saat melakukan fusi sensor (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mencampurkan pose odometri sekarang dengan hasil kamera 100 ms lalu menimbulkan osilasi.</li>
    <li>Pentingnya menyertakan stempel waktu perangkat keras saat pengukuran diambil.</li>
    <li>Penggunaan buffer riwayat pose pendek untuk mencari pose yang tepat sesuai waktu sensor.</li>
    <li>Interpolasi linier antara dua stempel waktu encoder terdekat.</li>
    <li>Konsep sinkronisasi jam sistem (NTP/PTP) pada robot multi-komputer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fusi sensor presisi menuntut keselarasan waktu pengambilan data, bukan keselarasan waktu kedatangan paket pesan di CPU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pose interpolasi pada t_s antara t_k dan t_{k+1}: faktor u = (t_s - t_k) / (t_{k+1} - t_k).</p>
  <ul>
    <li>Gunakan jam monotonik seragam untuk memberi stempel waktu pada semua data sensor.</li>
    <li>Cari posisi interpolasi odometri pada waktu tepat pengambilan data sensor luar.</li>
    <li>Catat dan ukur besar latency rata-rata tiap saluran sensor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot berputar 2 rad/s (115 deg/s). Jika data kamera memiliki latensi tak terkompensasi sebesar 0,05 s, berapa besar kesalahan sudut pencocokannya? Kunci jawaban: 2 * 0,05 = 0,10 rad (5,7 derajat selisih!).</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar praktik implementasi sistem tertanam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi sistem fusi Bab 12 dan pemetaan SLAM Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan latensi 50-100 ms pemrosesan gambar saat menggabungkan dengan pose odometri saat ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pengantar Lokalisasi Berbasis Dead Reckoning dan Landmark</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan konsep lokalisasi global dari perhitungan mati hingga pencocokan fitur lingkungan (landmark) yang diketahui lokasinya.</p>

  <details>
  <summary><h3>A. Batas fundamental dead reckoning murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum mengapa sistem navigasi tidak bisa bergantung selamanya pada encoder dan IMU tanpa pengamatan fitur luar (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat integrasi terbuka yang mengakumulasi derau tanpa pernah mengoreksinya.</li>
    <li>Pertumbuhan varians posisi tanpa batas seiring waktu tempuh.</li>
    <li>Kebutuhan pengamatan eksogen (landmark, dinding, tanda visual, satelit).</li>
    <li>Peran dead reckoning sebagai jembatan mulus antar pengamatan eksternal.</li>
    <li>Hubungan antara jarak maksimum bebas koreksi dengan akurasi sensor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dead reckoning sangat baik untuk memperkirakan gerak relatif dalam jangka pendek, tetapi pasti melenceng tanpa batas dalam jangka panjang tanpa koreksi absolut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>var(x(T)) -> tak hingga saat T -> tak hingga tanpa pengukuran luar.</p>
  <ul>
    <li>Tentukan jarak maksimum aman robot berjalan hanya dengan odometri.</li>
    <li>Rancang sebaran landmark atau stasiun referensi sesuai jarak tersebut.</li>
    <li>Gunakan dead reckoning untuk memprediksi posisi di antara dua landmark.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot memiliki drift lateral 1 persen jarak tempuh. Jika akurasi lorong mensyaratkan galat di bawah 0,3 m, maksimal berapa meter robot boleh berjalan tanpa melihat landmark? Kunci jawaban: 0,3 / 0,01 = 30 meter.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep teoretis dasar sistem navigasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7-12 dengan teknik koreksi peta Bab 13-16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penambahan encoder beresolusi sangat tinggi menghilangkan selip roda.</p>
  </details>

  <details>
  <summary><h3>B. Jenis landmark alami dan buatan (artifisial)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan dan keterbatasan landmark buatan (reflektor retro, AprilTag) terhadap fitur alami (sudut dinding, tiang) (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Landmark buatan: mudah dikenali, minim salah asosiasi, butuh instalasi.</li>
    <li>Landmark alami: tanpa modifikasi gedung, rawan berubah saat perabot dipindah.</li>
    <li>Syarat landmark yang baik: diam, mudah dibedakan dari latar, terlihat dari berbagai sudut.</li>
    <li>Jarak pandang efektif dan kerapatan penempatan di koridor panjang.</li>
    <li>Pemakaian reflektor silinder laser pada AGV industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan antara landmark buatan dan alami ditentukan oleh keseimbangan antara biaya modifikasi lingkungan dan kebutuhan keandalan tinggi di area padat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar peta landmark: L = { (id_j, x_j, y_j) } untuk j = 1..M.</p>
  <ul>
    <li>Survey lingkungan untuk mencari fitur struktural permanen (tiang beton, sudut ruang).</li>
    <li>Tambahkan penanda buatan pada lorong panjang polos yang minim ciri.</li>
    <li>Catat koordinat global tiap penanda dengan presisi tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa koridor rumah sakit panjang yang lurus dan berdinding rata sulit bagi lokalisasi LiDAR alami? Kunci jawaban: Terjadi degenerasi longitudinal: semua penampang dinding terlihat sama sehingga posisi maju-mundur sulit dibedakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada taksonomi operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input model pengukuran pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan objek bergerak seperti meja dorong atau kardus tumpukan sebagai landmark referensi peta.</p>
  </details>

  <details>
  <summary><h3>C. Model pengukuran jarak-sudut (range-bearing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan geometris yang memprediksi jarak r dan sudut bearing phi ke suatu landmark (l_x, l_y) dari pose robot (x, y, theta) (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jarak Euclidean r = sqrt(dx^2 + dy^2).</li>
    <li>Rumus sudut relatif phi = wrap(atan2(dy, dx) - theta).</li>
    <li>Menurunkan matriks Jacobian pengukuran H berukuran 2 x 3 untuk EKF.</li>
    <li>Triangulasi minimal dua atau tiga landmark untuk mengunci posisi 2D.</li>
    <li>Sensitivitas posisi terhadap sudut pengamatan (DOP geometris).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pengukuran range-bearing menghubungkan koordinat landmark pada peta digital dengan bacaan polar yang keluar dari sensor LiDAR atau kamera.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dx = l_x - x; dy = l_y - y; r = sqrt(dx^2 + dy^2); phi = wrap(atan2(dy, dx) - theta).</p>
  <ul>
    <li>Hitung selisih (dx, dy) dari pose robot prediksi ke koordinat landmark.</li>
    <li>Evaluasi prediksi jarak dan sudut (r_pred, phi_pred).</li>
    <li>Bandingkan dengan pengukuran sensor aktual untuk membentuk inovasi EKF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot di (1, 1) menghadap theta = pi/2 melihat landmark di (1, 5). Hitung prediksi (r, phi). Kunci jawaban: dx = 0, dy = 4; r = 4,0 m; atan2(4,0) = pi/2 -> phi = pi/2 - pi/2 = 0 rad (tepat di depan).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bidang datar 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai fungsi h(x) pada langkah koreksi EKF Bab 12 C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan sudut hadap robot theta saat menghitung prediksi sudut relatif phi.</p>
  </details>

  <details>
  <summary><h3>D. Masalah asosiasi data (data association)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tantangan mencocokkan fitur yang baru dilihat sensor dengan daftar landmark di peta saat tidak ada label ID unik (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan landmark ber-ID (AprilTag) vs tanpa ID (sudut dinding dari LiDAR).</li>
    <li>Pencocokan tetangga terdekat berbasis jarak Mahalanobis.</li>
    <li>Bahaya salah asosiasi yang bisa membuat estimasi pose melompat fatal.</li>
    <li>Strategi membuang pengamatan ambigu bila dua landmark terlalu berdekatan.</li>
    <li>Penggunaan validasi konsistensi kelompok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asosiasi data yang salah jauh lebih merusak lokalisasi dibandingkan tidak menerima pengukuran baru sama sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J_match = argmin_j [ (z - h(x, l_j))^T S_j^(-1) (z - h(x, l_j)) ] dengan syarat nilai minimum < ambang.</p>
  <ul>
    <li>Untuk tiap pengamatan baru, hitung prediksi terhadap semua landmark kandidat.</li>
    <li>Pilih kandidat dengan jarak Mahalanobis terkecil.</li>
    <li>Tolak jika melampaui ambang atau terdapat dua kandidat yang jaraknya nyaris sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika robot melihat satu tiang baru tanpa ID tepat di tengah dua tiang peta dengan jarak Mahalanobis masing-masing 1,1 dan 1,2, apa keputusan teraman? Kunci jawaban: Tolak pengukuran karena ambigu; tunggu hingga pengamatan berikutnya lebih jelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar praktis metode tetangga terdekat individual (NN).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan krusial antara lokalisasi ber-ID dan dunia nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa mencocokkan setiap fitur yang terlihat dengan landmark terdekat tanpa batas jarak gating.</p>
  </details>

  <details>
  <summary><h3>E. Latihan koreksi satu langkah EKF-landmark</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan hitungan manual satu pembaruan inovasi saat robot menerima bacaan jarak ke sebuah landmark tetap (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan pose prediksi dan kovarians awal.</li>
    <li>Menghitung prediksi jarak r_pred terhadap pengukuran r_ukur.</li>
    <li>Menghitung pergeseran pose menuju titik lingkaran berjari-jari r_ukur.</li>
    <li>Memeriksa bahwa ketidakpastian arah sepanjang garis pandang berkurang tajam.</li>
    <li>Memahami mengapa satu pengukuran jarak tidak langsung mengunci sudut tegak lurus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu pengukuran jarak ke sebuah landmark hanya memperkecil ketidakpastian di sepanjang arah garis pandang menuju landmark tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah tegak lurus garis pandang tetap membutuhkan pengamatan sudut (bearing) atau landmark kedua.</p>
  <ul>
    <li>Evaluasi dx, dy, dan r_pred.</li>
    <li>Bandingkan dengan r_ukur untuk mengetahui inovasi jarak.</li>
    <li>Periksa apakah posisi koreksi mendekati jarak ukur.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot memprediksi berada di x = 2,0 m dengan landmark tepat di depan di x = 5,0 m (r_pred = 3,0 m). Pengukuran akurat LiDAR menyatakan r_ukur = 2,8 m. Ke mana estimasi x bergeser? Kunci jawaban: Bergeser maju mendekati landmark menuju x ≈ 2,2 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi geometris satu dimensi untuk pemahaman intuitif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan landmark sebelum masuk ke pencocokan sapuan LiDAR (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu pengamatan jarak tunggal dapat memperbaiki ketidakpastian arah kiri-kanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Peta Lingkungan dan Pencocokan Sapuan (Scan Matching)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan representasi peta grid hunian (occupancy grid) serta cara menaksir perpindahan robot dari tumpang-tindih dua sapuan LiDAR.</p>

  <details>
  <summary><h3>A. Peta occupancy grid 2D dan resolusi sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan representasi dunia 2D sebagai matriks sel probabilitas hunian (bebas, terisi, tidak diketahui) beserta pertimbangan ukuran sel (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti nilai sel peta: 0 (bebas), 100 (dinding/terisi), -1 (belum dipetakan).</li>
    <li>Pengaruh resolusi sel (misalnya 0,02 m vs 0,05 m vs 0,10 m) terhadap memori dan ketajaman.</li>
    <li>Konversi koordinat metrik (x, y) ke indeks baris-kolom (row, col) peta.</li>
    <li>Asumsi independensi antar sel untuk efisiensi komputasi.</li>
    <li>Penggunaan format log-odds saat memperbarui probabilitas hunian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta occupancy grid membagi ruang kerja menjadi kisi seragam yang mudah digunakan bersama oleh modul lokalisasi, deteksi rintangan, dan perencana jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>col = floor((x - origin_x) / res); row = floor((y - origin_y) / res).</p>
  <ul>
    <li>Tentukan resolusi standar (umumnya 0,05 m/sel untuk navigasi indoor AMR).</li>
    <li>Konversi koordinat titik ujung LiDAR menjadi indeks sel.</li>
    <li>Perbarui nilai peluang sel sepanjang berkas laser memakai log-odds.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Peta berukuran 20 m x 20 m dengan resolusi 0,05 m per sel. Berapa jumlah total sel yang disimpan? Kunci jawaban: (20/0,05) * (20/0,05) = 400 * 400 = 160.000 sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi bidang datar 2D tanpa struktur bertingkat 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format peta baku bagi AMCL (Bab 15) dan SLAM (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih resolusi terlalu halus (misalnya 5 mm) pada area gudang sangat luas sehingga menghabiskan memori CPU.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Iterative Closest Point (ICP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan langkah iteratif algoritma ICP untuk menyelaraskan dua awan titik LiDAR berurutan guna mendapatkan estimasi gerak (dx, dy, dtheta) (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: gunakan prediksi odometri sebagai tebakan transformasi awal.</li>
    <li>Langkah 2: pasangkan tiap titik sapuan baru ke titik terdekat di sapuan acuan.</li>
    <li>Langkah 3: hitung rotasi dan translasi optimal yang meminimalkan jumlah kuadrat jarak pasangan.</li>
    <li>Langkah 4: ulangi sampai perubahan transformasi lebih kecil dari ambang konvergensi.</li>
    <li>Keterbatasan ICP bila tebakan awal melenceng jauh (terjebak minimum lokal).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma ICP menaksir pergeseran robot dengan cara menggeser dan memutar hasil sapuan laser terbaru hingga paling pas menumpuk di atas sapuan sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan E(R, t) = sum_i || R p_i + t - q_{j(i)} ||^2.</p>
  <ul>
    <li>Sediakan tebakan awal dari odometri roda.</li>
    <li>Cari pasangan titik terdekat antar kedua sapuan dan tolak pasangan yang berjarak terlalu jauh.</li>
    <li>Selesaikan rotasi dan translasi optimal lalu ulangi iterasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa ICP hampir selalu diberi tebakan awal dari odometri roda sebelum iterasi dimulai? Kunci jawaban: Karena tanpa tebakan awal yang cukup dekat, pencarian tetangga terdekat akan salah memasangkan dinding dan terjebak di minimum lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran algoritmik praktis tanpa penurunan SVD lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar dari LiDAR odometry yang langsung digunakan dalam SLAM Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan ICP pada koridor lurus polos tanpa mengontrol ambang pergeseran arah maju.</p>
  </details>

  <details>
  <summary><h3>C. Pencocokan sapuan ke peta (scan-to-map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pencocokan sapuan-ke-sapuan (rentan drift) dari pencocokan sapuan-ke-peta global (bebas drift akumulatif) (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa scan-to-scan berturutan masih menumpuk sedikit galat tiap langkah.</li>
    <li>Keunggulan mencocokkan langsung ke peta referensi atau likelihood field.</li>
    <li>Fungsi skor jarak Gaussian antara titik laser dengan dinding peta terdekat.</li>
    <li>Kombinasi penggunaan dengan prediksi odometri.</li>
    <li>Biaya komputasi pencarian grid lokal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencocokkan pembacaan LiDAR ke peta global mengunci posisi robot ke struktur ruangan tetap sehingga drift tidak lagi terakumulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Likelihood field: p(z | x, m) sebanding dengan jumlah exp(-d_i^2 / (2 sigma_hit^2)).</p>
  <ul>
    <li>Proyeksikan ujung setiap berkas laser ke koordinat peta.</li>
    <li>Cari jarak d_i ke sel dinding terdekat di peta.</li>
    <li>Evaluasi skor kecocokan total untuk beberapa hipotesis pose.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah robot memakai scan-to-scan LiDAR murni tanpa penutupan loop. Setelah 100 meter di ruangan besar, apakah masih mungkin muncul drift? Kunci jawaban: Ya, karena galat kecil dari tiap penyelarasan berurutan tetap terjumlahkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip evaluasi likelihood field.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model sensor inti bagi lokalisasi partikel AMCL pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kompensasi offset posisi pemasangan sensor LiDAR saat memproyeksikan titik ke peta.</p>
  </details>

  <details>
  <summary><h3>D. Menangani objek dinamis dan oklusi sementara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pejalan kaki atau forklift melintas merusak pencocokan peta dan menurunkan kualitas lokalisasi (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak titik pantulan manusia atau barang sementara yang tidak ada di peta.</li>
    <li>Penggunaan bobot kuat (robust kernel / Huber) agar titik jauh tidak mendominasi skor.</li>
    <li>Ambang jarak buang (rejection distance) dalam ICP.</li>
    <li>Memakai model campuran sensor z_hit + z_short + z_rand.</li>
    <li>Menghindari memasukkan objek dinamis ke peta permanen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkungan nyata selalu berubah; algoritma pencocokan yang baik mengabaikan sebagian titik yang tidak cocok agar tetap terkunci pada dinding permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak dibatasi: kontribusi galat tiap titik dipotong bila ||e_i|| > d_max.</p>
  <ul>
    <li>Gunakan ambang jarak maksimum saat memasangkan titik di ICP.</li>
    <li>Berikan komponen bobot acak seragam z_rand pada model sensor partikel.</li>
    <li>Pastikan jumlah titik permanen dinding tetap lebih banyak daripada objek bergerak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila 20 persen titik LiDAR mengenai orang yang lewat dan 80 persen mengenai dinding tetap, apakah metode pencocokan berbasis robust loss masih akurat? Kunci jawaban: Ya, karena 80 persen titik dinding tetap membentuk konsensus kuat di lokasi pose benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip ketahanan praktis di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Penting bagi operasi AMR di gudang aktif dan rumah sakit.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kuadrat galat mentah tanpa pembatas sehingga satu objek baru menarik keseluruhan estimasi pose.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung transformasi sederhana dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pencocokan manual pergeseran translasi sederhana dari dua pasangan titik koresponden tanpa rotasi (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung pusat massa (centroid) awan titik baru dan acuan.</li>
    <li>Menentukan vektor translasi t = centroid_ref - centroid_baru.</li>
    <li>Menghitung sisa galat residu setelah pergeseran.</li>
    <li>Menafsirkan apakah masih tersisa komponen rotasi dtheta.</li>
    <li>Memeriksa kelayakan dengan prediksi odometri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung perpindahan dari selisih centroid dua pasangan titik memberi intuisi langsung cara kerja tahap minimasi pada ICP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t_opt = p_bar_ref - p_bar_new (untuk rotasi nol).</p>
  <ul>
    <li>Hitung rata-rata x dan y untuk kedua pasang titik.</li>
    <li>Kurangkan rata-rata titik acuan dengan titik baru.</li>
    <li>Periksa apakah seluruh titik sudah berhimpit atau masih miring.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Titik acuan q1=(2, 1), q2=(2, 3); titik sapuan baru p1=(1, 1), p2=(1, 3). Tentukan translasi t dan residu. Kunci jawaban: centroid q=(2,2), centroid p=(1,2) -> t = (1, 0) m dengan residu nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus translasi murni untuk kejelasan konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar sebelum masuk ke algoritma lokalisasi partikel Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasangkan titik p1 ke q2 secara silang sehingga estimasi pergeseran menjadi salah total.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Lokalisasi Peta dengan Filter Partikel (MCL/AMCL)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum cara kerja lokalisasi Monte Carlo berbasis awan partikel yang menjadi standar industri robot bergerak.</p>

  <details>
  <summary><h3>A. Siklus prediksi-bobot-resampling MCL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan tiga tahap berulang dalam algoritma Monte Carlo Localization (MCL) menggunakan model gerak odometri dan peta (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (Prediksi): geser setiap partikel memakai model odometri probabilistik Bab 9.</li>
    <li>Tahap 2 (Pembobotan): beri bobot tiap partikel berdasarkan kecocokan LiDAR terhadap peta.</li>
    <li>Tahap 3 (Resampling): duplikasi partikel berbobot tinggi dan buang partikel berbobot rendah.</li>
    <li>Normalisasi seluruh bobot agar berjumlah 1.</li>
    <li>Estimasi pose akhir sebagai rata-rata terbobot klaster partikel utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter partikel melacak posisi robot dengan menyebarkan ratusan hipotesis pose lalu secara bertahap menyaring hipotesis yang cocok dengan pengamatan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>w_i_baru = w_i_lama * p(z_t | x_t^[i], m); normalisasi: w_i = w_i / sum_j w_j.</p>
  <ul>
    <li>Inisialisasi partikel (di sekitar pose awal atau menyebar rata di area bebas peta).</li>
    <li>Saat robot bergerak melewati ambang jarak/sudut, jalankan prediksi lalu pembobotan.</li>
    <li>Lakukan resampling ketika ukuran sampel efektif N_eff turun di bawah ambang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dari 4 partikel diperoleh bobot mentah [0,1, 0,6, 0,2, 0,1]. Hitung bobot ternormalisasi dan tentukan partikel mana yang paling mungkin bertahan saat resampling. Kunci jawaban: Jumlahnya 1,0 sehingga sudah ternormalisasi; partikel 2 (bobot 0,6) memiliki peluang 60 persen terpilih.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep dan siklus algoritma MCL 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan model gerak Bab 9 dengan peta occupancy grid Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan resampling di setiap siklus walaupun robot sedang diam sehingga keragaman partikel cepat habis (particle deprivation).</p>
  </details>

  <details>
  <summary><h3>B. Adaptive MCL (AMCL) dan jumlah partikel dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana AMCL menyesuaikan jumlah partikel secara dinamis agar hemat CPU saat posisi sudah yakin namun tetap aman saat ragu (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide dasar KLD-sampling: pakai ribuan partikel saat tersebar luas di awal.</li>
    <li>Kurangi otomatis hingga ratusan partikel saat awan sudah mengerucut di satu lokasi.</li>
    <li>Menentukan batas min_particles dan max_particles.</li>
    <li>Menetapkan ambang update gerak update_min_d dan update_min_a.</li>
    <li>Pemulihan kidnapped robot melalui suntikan partikel acak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AMCL menyeimbangkan ketangguhan pencarian global dengan efisiensi pemrosesan sehingga dapat berjalan mulus pada komputer tertanam berdaya rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh tipikal: max_particles = 2000, min_particles = 200, update_min_d = 0,15 m, update_min_a = 0,15 rad.</p>
  <ul>
    <li>Setel min_particles dan max_particles sesuai kecepatan CPU.</li>
    <li>Gunakan ambang gerak agar pembaruan tidak berjalan saat robot diam.</li>
    <li>Pantau penyebaran partikel saat melewati area simetris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa disarankan tidak menyetel update_min_d = 0 pada AMCL di robot diam? Kunci jawaban: Karena pembaruan berulang dari derau laser diam tanpa gerak akan memaksa partikel runtuh terlalu cepat pada satu titik semu.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada parameter praktis paket AMCL.</p>

  <h4>Keterkaitan</h4>
  <p>Standar de facto lokalisasi industri pada platform ROS/ROS 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang min_particles terlalu kecil (misalnya 20) sehingga robot kehilangan posisi ketika mengalami selip mendadak.</p>
  </details>

  <details>
  <summary><h3>C. Inisialisasi pose awal dan lokalisasi global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga skenario awal: pose tracking, global localization, dan pemulihan kidnapped robot (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pose tracking: pose awal diketahui operator; konvergensi instan dan akurat.</li>
    <li>Global localization: partikel tersebar merata di seluruh sel bebas; perlu gerak agar konvergen.</li>
    <li>Kidnapped robot: robot dipindahkan saat beroperasi tanpa tahu; deteksi turunnya bobot rata-rata.</li>
    <li>Strategi penempatan stasiun pengisian sebagai titik inisialisasi tetap.</li>
    <li>Peran simetri gedung terhadap waktu konvergensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memulai dari perkiraan pose awal selalu jauh lebih cepat dan andal daripada menuntut algoritma menebak lokasi di gedung yang memiliki banyak ruangan identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran sampel efektif: N_eff = 1 / sum(w_i^2).</p>
  <ul>
    <li>Gunakan koordinat stasiun pengisian atau masukan operator untuk inisialisasi awal bila tersedia.</li>
    <li>Jika harus global, gerakkan robot melewati beberapa sudut ruangan untuk memecah simetri.</li>
    <li>Periksa konvergensi varians klaster partikel sebelum mengizinkan kecepatan tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk N = 100 partikel dengan bobot merata sama besar w_i = 0,01, berapa nilai N_eff? Kunci jawaban: N_eff = 1 / (100 * 0,0001) = 100 (keragaman maksimal).</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi operasional sistem lokalisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori partikel dengan operasi harian AMR.</p>

  <h4>Kesalahan umum</h4>
  <p>Memerintahkan robot bergerak cepat sebelum awan partikel selesai konvergen pada satu posisi.</p>
  </details>

  <details>
  <summary><h3>D. Mendiagnosis kegagalan lokalisasi (jump & drift)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali gejala dan penyebab utama saat estimasi posisi robot tiba-tiba melompat atau perlahan bergeser dari peta sebenarnya (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala 1: partikel membesar lalu melompat -> alpha terlalu besar atau selip berat.</li>
    <li>Gejala 2: robot menembus dinding di peta -> alpha terlalu kecil atau skala odometri salah.</li>
    <li>Gejala 3: robot bergeser di lorong panjang polos -> kurang fitur longitudinal.</li>
    <li>Gejala 4: peta sudah usang karena tata letak rak berubah.</li>
    <li>Checklist pengecekan TF, stempel waktu, dan parameter alpha.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mayoritas kasus lokalisasi melenceng di lapangan disebabkan oleh kualitas odometri yang belum dikalibrasi, parameter alpha yang tidak realistis, atau peta yang tidak lagi mutakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria kesehatan: rasio jarak inovasi rata-rata dan ukuran kovarians klaster partikel tetap kecil.</p>
  <ul>
    <li>Verifikasi terlebih dahulu akurasi odometri roda mentah tanpa peta.</li>
    <li>Cocokkan arah sapuan LiDAR visual terhadap garis dinding peta.</li>
    <li>Sesuaikan alpha_1..alpha_4 dan perbarui peta jika tata letak berubah besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika sapuan LiDAR berputar berlawanan arah dengan putaran robot pada visualisasi peta, di mana letak bug paling mungkin? Kunci jawaban: Kesalahan tanda transformasi mounting LiDAR (terpasang terbalik 180 derajat / sumbu z menghadap bawah).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemecahan masalah operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah debugging buta pada sistem navigasi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti algoritma lokalisasi tanpa memperbaiki parameter odometri dan kalibrasi mounting sensor terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan jejak pemilihan resampling sistematik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan satu langkah pemilihan ulang partikel (systematic resampling) secara manual untuk memahami cara partikel berbobot besar digandakan (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun fungsi distribusi kumulatif (CDF) dari bobot ternormalisasi.</li>
    <li>Menentukan satu titik awal acak u_0 dalam selang [0, 1/N].</li>
    <li>Melangkah seragam sebesar 1/N sepanjang garis CDF.</li>
    <li>Mencatat indeks partikel mana yang terpilih berapa kali.</li>
    <li>Mengatur ulang semua bobot partikel baru menjadi seragam 1/N.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resampling sistematik lebih disukai dibanding acak independen karena memiliki varians rendah dan waktu komputasi linier O(N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>u_m = u_0 + m / N, untuk m = 0, ..., N - 1.</p>
  <ul>
    <li>Hitung jumlah kumulatif bobot c_i = sum_{j<=i} w_j.</li>
    <li>Tarik satu angka acak u_0 dan bentuk N penunjuk berjarak 1/N.</li>
    <li>Salin partikel sesuai segmen CDF tempat setiap penunjuk mendarat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Ada 4 partikel dengan bobot [0,1, 0,6, 0,2, 0,1] (CDF: [0,1, 0,7, 0,9, 1,0]). Dengan u_0 = 0,05 dan langkah 0,25, partikel mana saja yang terpilih? Kunci jawaban: Penunjuk [0,05, 0,30, 0,55, 0,80] mendarat pada partikel [1, 2, 2, 3].</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi langkah tunggal ukuran kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pemahaman utuh siklus AMCL sebelum masuk ke SLAM di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereset seluruh bobot menjadi 1/N setelah proses resampling selesai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Pemetaan dan SLAM</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan masalah ayam-dan-telur SLAM (membangun peta sekaligus melokalisasi diri) serta pentingnya penutupan loop.</p>

  <details>
  <summary><h3>A. Masalah ayam-dan-telur dalam SLAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan timbal balik antara estimasi pose robot dan pembangunan peta dalam Simultaneous Localization and Mapping (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk membangun peta akurat diperlukan pose robot yang akurat.</li>
    <li>Untuk melokalisasi pose robot diperlukan peta yang akurat.</li>
    <li>Pemisahan tahap pemetaan awal (offline mapping) vs lokalisasi rutin (AMCL).</li>
    <li>Konsep dasar SLAM sebagai estimasi bersama (pose + peta).</li>
    <li>Mengapa peta hasil SLAM harus diperiksa kualitasnya sebelum dipakai operasional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SLAM menyelesaikan paradoks ayam-dan-telur dengan mengoptimalkan lintasan robot dan bentuk peta secara bersamaan saat robot menjelajahi lingkungan baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi bersama: p(x_{1:t}, m | z_{1:t}, u_{1:t}).</p>
  <ul>
    <li>Kendarai robot pelan dan mulus saat merekam peta awal ruangan.</li>
    <li>Hindari melewati keramaian atau area yang banyak berubah saat memetakan.</li>
    <li>Simpan peta bersih setelah proses penutupan loop berhasil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa robot biasanya dipandu dengan kecepatan lebih lambat saat merekam peta SLAM dibanding saat beroperasi harian? Kunci jawaban: Untuk meminimalkan selip roda, distorsi gerak LiDAR, dan menjaga tumpang tindih tinggi antar sapuan laser.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul peta occupancy grid yang dipakai pada Bab 14 dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan SLAM secara terus-menerus pada operasional gudang statis padahal lokalisasi AMCL jauh lebih stabil.</p>
  </details>

  <details>
  <summary><h3>B. Penutupan loop (loop closure) dan koreksi drift</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara deteksi kunjungan ulang ke tempat lama (loop closure) meluruskan seluruh lintasan dan peta yang sebelumnya melengkung akibat drift (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa peta tampak terbelah dua atau dinding miring sebelum loop closure.</li>
    <li>Deteksi kecocokan tempat menggunakan scan matching terhadap riwayat simpul lama.</li>
    <li>Optimasi pose-graph untuk mendistribusikan koreksi galat sepanjang lintasan.</li>
    <li>Risiko loop closure palsu (false loop closure) di gedung yang sangat simetris.</li>
    <li>Strategi mengemudi membentuk lingkaran tertutup saat memetakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan loop adalah mekanisme terkuat pada SLAM karena mampu menghapus drift yang telah menumpuk selama ratusan meter dalam satu koreksi global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kendala tepi grafik: e_{ij} = (z_{ij} - hat{z}_{ij}(x_i, x_j)).</p>
  <ul>
    <li>Saat memetakan gedung, selalu kembali melintasi titik awal atau persimpangan utama.</li>
    <li>Tunggu peta melurus otomatis saat sistem mendeteksi kecocokan tempat lama.</li>
    <li>Periksa visual apakah ada dinding ganda tersisa sebelum menyimpan peta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Saat memetakan lorong persegi panjang, dinding awal terlihat ganda dan tergeser 40 cm ketika robot kembali ke titik mula. Fitur apa yang harus terjadi untuk menyatukannya? Kunci jawaban: Loop closure yang mendeteksi kemiripan sapuan lalu menjalankan optimasi pose-graph.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual tanpa penurunan aljabar optimasi non-linier Gauss-Newton.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani antara pemetaan dasar dan penggunaan paket SLAM modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peta sudah jadi setelah satu lintasan ujung ke ujung tanpa pernah menutup loop.</p>
  </details>

  <details>
  <summary><h3>C. Tiga keluarga algoritma SLAM modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara ringkas prinsip kerja EKF-SLAM, FastSLAM (partikel), dan Graph-SLAM (optimasi) untuk lingkungan industri (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>EKF-SLAM: melacak landmark dalam satu matriks kovarians besar (biaya kuadratik).</li>
    <li>FastSLAM / GMapping: tiap partikel membawa peta kecil sendiri.</li>
    <li>Graph-SLAM / Cartographer / SLAM Toolbox: menyimpan pose sebagai simpul dan mengoptimasi kendala.</li>
    <li>Keunggulan Graph-SLAM pada peta gedung sangat luas.</li>
    <li>Pilihan praktis berdasarkan ukuran area dan sensor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma SLAM berbasis grafik kini mendominasi aplikasi robot bergerak karena skalabilitasnya yang baik dan kemudahan menangani koreksi loop closure.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kompleksitas kasar: EKF-SLAM O(M^2) terhadap jumlah landmark M; Graph-SLAM lebih hemat karena matriks informasi jarang (sparse).</p>
  <ul>
    <li>Gunakan SLAM berbasis grafik (seperti SLAM Toolbox atau Cartographer) untuk gudang dan pabrik.</li>
    <li>Simpan peta raster final untuk dijalankan bersama lokalisasi AMCL ringan.</li>
    <li>Sesuaikan rentang laser maksimum dan ambang loop closure.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa EKF-SLAM klasik jarang dipakai untuk memetakan gudang besar dengan puluhan ribu fitur? Kunci jawaban: Karena biaya komputasi dan memori matriks kovariansnya tumbuh kuadratik terhadap jumlah fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan arsitektural tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan perangkat lunak pemetaan tanpa terjebak detail implementasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoptimalkan parameter GMapping pada ruang raksasa yang sebenarnya lebih cocok ditangani Graph-SLAM.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga kualitas peta dan pembersihan pasca-SLAM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun langkah pemeriksaan mutu dan pembersihan ringan peta occupancy grid sebelum digunakan untuk navigasi otonom (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa kelurusan dinding dan kesikuan sudut ruangan.</li>
    <li>Menghapus artefak bayangan kaki manusia atau troli sementara di editor gambar.</li>
    <li>Menandai area terlarang (keep-out zone) seperti tangga atau kaca bening di lapisan terpisah.</li>
    <li>Memvalidasi skala peta dengan mengukur satu koridor nyata memakai meteran.</li>
    <li>Menyimpan metadata origin dan resolusi secara konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta yang bersih menghasilkan perencanaan jalur mulus dan mencegah robot salah berhenti akibat bayangan objek sementara yang tergambar di peta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi skala: |jarak_peta - jarak_meteran| / jarak_meteran <= 1 persen.</p>
  <ul>
    <li>Buka citra peta hasil SLAM dan periksa sudut siku serta ketebalan dinding.</li>
    <li>Bersihkan bercak titik liar yang berasal dari pejalan kaki saat perekaman.</li>
    <li>Uji satu garis ukur di peta terhadap lebar koridor fisik sebenarnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada peta resolusi 0,05 m, jarak antara dua dinding utama terukur 100 piksel sedangkan meteran lapangan menunjukkan 5,0 m. Apakah skala peta valid? Kunci jawaban: 100 * 0,05 = 5,0 m, valid tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik operasional rekayasa peta 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan peta siap digunakan oleh perencana jalur dan sistem keselamatan di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Meninggalkan bekas pintu kaca tertutup atau bayangan forklift di peta sehingga robot menganggap lorong buntu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan merancang rute perekaman peta gedung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun strategi lintasan pengemudian manual saat memetakan bangunan multi-ruang agar loop closure berhasil baik (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memulai dari area berfitur jelas (bukan di tengah lapangan kosong).</li>
    <li>Menelusuri batas luar terlebih dahulu membentuk satu loop besar.</li>
    <li>Melintasi ruangan dalam dengan selalu kembali ke koridor utama.</li>
    <li>Mengendalikan kecepatan putar lebih halus di tiap sudut pintu.</li>
    <li>Memverifikasi hasil saat kembali ke titik awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas peta SLAM sangat dipengaruhi oleh disiplin rute perekaman manual yang dipilih oleh operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip rute: loop luar dulu -> ruang cabang -> kembali tutup loop ke titik awal.</p>
  <ul>
    <li>Rencanakan urutan ruangan dan pastikan semua pintu dilewati pelan.</li>
    <li>Hindari putar balik cepat di ambang pintu sempit.</li>
    <li>Tutup loop di simpul awal sebelum menekan simpan peta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa disarankan memperlambat laju belok saat melewati ambang pintu sempit ketika merekam peta? Kunci jawaban: Perubahan pandangan tiba-tiba dari ruang sempit ke ruang luas membuat scan matching mudah kehilangan tumpang tindih bila robot berputar cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pelaksanaan lapangan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan pemetaan sebelum masuk ke aplikasi industri AMR/AGV pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memetakan tiap ruangan terpisah tanpa melintasi kembali koridor penghubung sehingga terjadi pergeseran sudut antar ruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Keamanan, Inspeksi, dan Operasi AMR/AGV</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum integrasi sistem kinematika, odometri, dan sensor dalam standar operasi serta keselamatan kendaraan robot otonom di industri.</p>

  <details>
  <summary><h3>A. Arsitektur keselamatan dan zona perlindungan LiDAR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan konsep zona peringatan (warning zone) dan zona berhenti darurat (protective stop) berbasis LiDAR keselamatan (Siegwart et al., 2011, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona pelambatan (warning zone) untuk mengurangi kecepatan saat manusia mendekat.</li>
    <li>Zona henti protektif (protective zone) yang langsung mengaktifkan rem motor.</li>
    <li>Hubungan ukuran zona terhadap kecepatan gerak dan jarak pengereman fisik.</li>
    <li>Pemisahan perangkat keras keselamatan (safety PLC / certified LiDAR) dari perangkat lunak navigasi.</li>
    <li>Penghentian darurat fisik (E-stop) yang mudah dijangkau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak zona henti protektif harus selalu lebih panjang dari total jarak reaksi sensor ditambah jarak pengereman maksimum kendaraan pada kecepatan saat itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>d_stop = v * t_reaction + v^2 / (2 * a_brake) + d_margin.</p>
  <ul>
    <li>Tentukan kecepatan operasi maksimum v dan perlambatan pengereman aman a_brake.</li>
    <li>Tambahkan jarak reaksi perangkat keras t_reaction dan margin keamanan.</li>
    <li>Uji zona secara fisik dengan target uji standar sebelum operasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: AMR bergerak v = 1,5 m/s, waktu reaksi sistem t = 0,2 s, deselerasi pengereman aman a = 1,5 m/s^2, margin 0,2 m. Hitung jarak minimum zona henti protektif. Kunci jawaban: d_stop = 1,5(0,2) + 2,25/3,0 + 0,2 = 0,3 + 0,75 + 0,2 = 1,25 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar rekayasa keselamatan fungsional (bukan panduan sertifikasi hukum penuh).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan batas stabilitas dan pengereman dari Bab 1 C ke operasi lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perangkat lunak navigasi biasa untuk pengereman darurat tanpa sirkuit safety terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan AGV jalur tetap dan AMR otonom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan arsitektur panduan, fleksibilitas rute, dan kebutuhan odometri antara AGV klasik dengan AMR modern (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>AGV: mengikuti pita magnetik, garis optik, atau reflektor kaku; berhenti bila ada penghalang.</li>
    <li>AMR: menggunakan peta SLAM, AMCL, dan perencana jalur dinamis untuk memutari rintangan.</li>
    <li>Kebutuhan kalibrasi odometri dan kualitas sensor masing-masing sistem.</li>
    <li>Biaya instalasi awal vs fleksibilitas perubahan tata letak pabrik.</li>
    <li>Skenario industri yang masih memilih AGV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan AGV atau AMR bergantung pada seberapa sering tata letak lantai kerja berubah serta kebutuhan menghindari rintangan dinamis secara mandiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>AGV: navigasi 1D mengikuti rel virtual | AMR: navigasi 2D penuh pada peta occupancy grid.</p>
  <ul>
    <li>Evaluasi kestabilan jalur dan kepadatan lalu lintas manusia.</li>
    <li>Pertimbangkan kemudahan pemeliharaan pita magnetik vs peta digital.</li>
    <li>Pilih arsitektur yang paling sesuai dengan target siklus logistik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah pabrik memindahkan tata letak stasiun perakitan setiap bulan. Sistem mana yang lebih adaptif? Kunci jawaban: AMR, karena pembaruan jalur cukup lewat peta perangkat lunak tanpa membongkar pita magnetik di lantai.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan arsitektural tingkat operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh materi odometri dan peta ke produk nyata industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira AMR tidak memerlukan pemeliharaan odometri atau pembaruan peta sama sekali.</p>
  </details>

  <details>
  <summary><h3>C. Inspeksi pra-operasi dan diagnostik kesehatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa inspeksi harian untuk memastikan sistem roda, encoder, IMU, dan LiDAR berada dalam kondisi sehat (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan visual keausan tapak ban dan tekanan udara (bila pneumatik).</li>
    <li>Pemeriksaan kebersihan kaca sensor LiDAR dan lensa kamera.</li>
    <li>Uji kewajaran pembacaan encoder saat roda diputar perlahan.</li>
    <li>Pemeriksaan bias nol giroskop saat robot diam.</li>
    <li>Pengecekan status tegangan baterai dan fungsi E-stop.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi singkat sebelum operasi harian mencegah kegagalan navigasi yang disebabkan oleh debu lensa, ban kempes, atau kabel sensor longgar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist rutin: [Ban & Mekanik | Kebersihan Optik | Zero-bias IMU | Uji E-stop | Status Baterai].</p>
  <ul>
    <li>Bersihkan jendela optik LiDAR dengan kain mikrofiber bersih.</li>
    <li>Periksa tidak ada kotoran atau kabel melilit poros roda.</li>
    <li>Pastikan estimasi pose saat di dok pengisian cocok dengan titik peta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Debu tipis menempel di kaca pelindung depan LiDAR sehingga sebagian berkas memantul jarak 0,05 m. Apa dampak berbahayanya pada operasi? Kunci jawaban: Sistem proteksi mengira ada rintangan tepat di depan bumper dan memicu berhenti darurat palsu terus-menerus.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pemeliharaan preventif dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek operasional jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keausan ban tidak merata yang perlahan mengubah rasio diameter roda E_d dan merusak kalibrasi.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan aman, batas akselerasi, dan ergonomi muatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas kecepatan linier, kecepatan sudut, dan akselerasi maksimum agar muatan tidak bergeser atau tumpah serta tetap aman bagi sekitar (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membatasi percepatan tangensial agar beban di atas dek tidak tergelincir.</li>
    <li>Membatasi percepatan sentripetal a_c = v * omega saat menikung.</li>
    <li>Mengurangi kecepatan otomatis di tikungan tajam, lorong sempit, dan persimpangan.</li>
    <li>Penerapan profil S-curve untuk membatasi jerk saat mulai dan berhenti.</li>
    <li>Hubungan antara batas akselerasi dengan pengurangan selip roda (menjaga akurasi odometri).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membatasi akselerasi tidak hanya menjaga keamanan muatan dan manusia, melainkan juga mencegah ban selip sehingga akurasi odometri meningkat tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat tanpa selip muatan: sqrt(a_tan^2 + (v * omega)^2) <= mu_muatan * g.</p>
  <ul>
    <li>Ukur koefisien gesek statis antara muatan dan permukaan dek robot.</li>
    <li>Tetapkan batas akselerasi maksimum di bawah batas selip roda maupun muatan.</li>
    <li>Turunkan kecepatan jelajah secara otomatis saat melewati area padat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot melaju v = 1,2 m/s sambil berbelok omega = 0,5 rad/s. Hitung percepatan sentripetal yang dirasakan muatan. Kunci jawaban: a_c = 1,2 * 0,5 = 0,6 m/s^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas operasi kinodinamis tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan koefisien gesek Bab 1 C dengan performa odometri Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang akselerasi sangat tinggi untuk mengejar waktu siklus sehingga roda sering spin-out saat start dan merusak estimasi posisi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan audit kesiapan navigasi di lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan pengujian penerimaan akhir (acceptance test) sebuah robot bergerak mulai dari gerak lurus, putar, pengenalan rintangan, hingga dok presisi (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: akurasi skala lurus dan kalibrasi UMBmark lolos target.</li>
    <li>Uji 2: fusi IMU menahan drift sudut saat satu roda melintas permukaan agak licin.</li>
    <li>Uji 3: AMCL stabil selama 10 putaran mengelilingi area kerja.</li>
    <li>Uji 4: zona keselamatan menghentikan robot sebelum menyentuh objek uji.</li>
    <li>Uji 5: toleransi posisi docking berulang memenuhi spesifikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian berjenjang dari lapisan mekanis terbawah hingga navigasi otonom memastikan setiap galat terdeteksi dan diperbaiki di lapisannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan validasi: Odometri -> IMU -> Peta -> Lokalisasi -> Safety -> Docking.</p>
  <ul>
    <li>Jalankan setiap uji secara berurutan dan catat hasil terukur.</li>
    <li>Jangan lanjut ke uji otonom penuh sebelum uji keamanan dan odometri lulus.</li>
    <li>Dokumentasikan parameter akhir sebagai baseline pemeliharaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika AMR meleset 8 cm saat docking ke stasiun pengisian dengan toleransi 2 cm, lapisan mana yang paling awal diperiksa? Kunci jawaban: Periksa akurasi peta lokal, offset posisi kamera/penanda visual docking, dan kalibrasi akhir roda sebelum mengubah perencana jalur.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa penerimaan teknis ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rangkuman menyeluruh sebelum bab penutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan uji otonom penuh 24 jam tanpa memvalidasi keselamatan dan odometri per lapisan terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>F. Manajemen pemulihan kesalahan (recovery behaviors)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang perilaku pemulihan terstruktur saat robot tersangkut, kehilangan arah, atau terhalang lama oleh rintangan sementara (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemulihan bertahap: tunggu sebentar -> bersihkan costmap lokal -> putar perlahan memindai -> mundur aman.</li>
    <li>Batas jumlah percobaan ulang sebelum meminta bantuan operator.</li>
    <li>Mengirim notifikasi status terukur (lokasi terakhir, kode kesalahan, foto/scan).</li>
    <li>Mencegah robot berputar tanpa henti di area macet.</li>
    <li>Menjamin rem dan lampu indikator aktif selama menunggu bantuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Robot otonom yang handal bukan robot yang tidak pernah menemui halangan, melainkan robot yang pulih dengan aman dan tahu kapan harus memanggil bantuan manusia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pemulihan: [Wait -> Clear Local Map -> Slow Rotate -> Safe Backup -> Alert Operator].</p>
  <ul>
    <li>Tetapkan waktu tunggu wajar agar pejalan kaki sempat lewat.</li>
    <li>Bersihkan bekas objek sementara di peta lokal biaya.</li>
    <li>Batas maksimal 2-3 kali percobaan sebelum masuk mode siaga aman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Lorong diblokir penuh oleh palet kayu yang sedang dibongkar selama 5 menit. Apa perilaku yang paling tepat? Kunci jawaban: Setelah gagal merencanakan jalur alternatif dan menunggu batas waktu, hentikan robot di sisi aman, nyalakan indikator, dan kirim peringatan ke operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip manajemen misi tingkat atas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi desain operasi harian AMR.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan robot terus-menerus memaksa maju mundur berulang kali di hadapan penghalang permanen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Sistem dan Transisi ke Kontrol Gerak</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum alur rekayasa menyeluruh dari pemilihan roda hingga sistem lokalisasi terpadu serta mengarahkan ke tahap kontrol gerak lanjutan.</p>

  <details>
  <summary><h3>A. Peta alur rekayasa dari kinematika hingga lokalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan ketergantungan seluruh komponen perangkat lunak robot bergerak mulai dari encoder hingga navigasi (Lynch & Park, 2017, Bab 13).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapisan 1: Driver motor & encoder -> kecepatan roda dan pulsa mentah.</li>
    <li>Lapisan 2: Kinematika maju & kalibrasi UMBmark -> odometri murni.</li>
    <li>Lapisan 3: Fusi EKF bersama giroskop IMU -> pose halus tahan selip singkat.</li>
    <li>Lapisan 4: Persepsi LiDAR/kamera & peta -> koreksi lokalisasi AMCL.</li>
    <li>Lapisan 5: Perencana lintasan, keselamatan, dan kontrol gerak (Buku 33).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami arsitektur berlapis memudahkan isolasi masalah karena setiap lapisan memublikasikan keluaran terstandar bagi lapisan di atasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Encoder + IMU -> EKF (odom) -> AMCL (map->odom) -> Navigasi & Safety.</p>
  <ul>
    <li>Bangun dan uji setiap lapisan dari bawah ke atas secara terpisah.</li>
    <li>Pastikan kerangka transformasi TF (map -> odom -> base_link -> sensor) membentuk pohon utuh tanpa siklus.</li>
    <li>Dokumentasikan frekuensi dan latensi setiap topik data.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dalam pohon transformasi standar robot bergerak, mengapa transformasi odom bersifat kontinu mulus sedangkan koreksi map->odom boleh melompat kecil? Kunci jawaban: Pengontrol kecepatan lokal butuh umpan balik mulus (odom) agar tidak tersentak, sementara koreksi peta global (map->odom) menyerap perbaikan drift sesaat.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis arsitektur perangkat lunak atas seluruh Bab 1-17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian robot bergerak dan mengarahkan ke perancangan pengendali lintasan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan pembaruan pose AMCL yang melompat-lompat langsung ke dalam loop PID roda motor.</p>
  </details>

  <details>
  <summary><h3>B. Menghubungkan odometri ke perencana dan pengendali lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran pose dan kecepatan terestimasi sebagai umpan balik bagi pengontrol pelacakan lintasan seperti Pure Pursuit atau Stanley (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan pembacaan pose global akurat dari AMCL untuk memilih titik target (lookahead point).</li>
    <li>Kebutuhan kecepatan linier dan sudut saat ini dari odometri terfusi.</li>
    <li>Konversi keluaran pengontrol (v_cmd, omega_cmd) melalui kinematika mundur Bab 3-5.</li>
    <li>Pengaruh jeda (latency) lokalisasi terhadap osilasi pelacakan pada kecepatan tinggi.</li>
    <li>Kaitan menuju perancangan kontrol dinamis penuh pada Buku 33.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh usaha kalibrasi odometri dan fusi sensor bertujuan menyediakan satu hal bagi pengendali: informasi posisi dan kecepatan yang akurat, mulus, dan tepat waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus tertutup: Sensor -> Estimasi Pose -> Kontrol Lintasan -> Kinematika Mundur -> Motor.</p>
  <ul>
    <li>Pasok estimasi pose halus dari EKF ke pengendali kecepatan lokal.</li>
    <li>Evaluasi simpangan lintasan lateral (cross-track error) sepanjang uji jalan.</li>
    <li>Sesuaikan jarak lookahead sebanding dengan kecepatan gerak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada pelacakan lintasan kecepatan tinggi, bila estimasi pose terlambat 150 ms, gejala apa yang lazim muncul pada gerak robot? Kunci jawaban: Robot berbelok terlambat lalu mengoreksi berlebihan sehingga mulai berosilasi kiri-kanan (zigzag).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar antarmuka kontrol tanpa menurunkan hukum Pure Pursuit penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Buku 31 ke Buku 33 (motion control).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan pengendali lintasan untuk menutupi keterlambatan data estimasi pose.</p>
  </details>

  <details>
  <summary><h3>C. Ringkasan perbandingan empat arsitektur platform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan perbandingan komprehensif differential drive, Ackermann, omnidirectional/mecanum, dan skid-steer berdasarkan sifat kinematika dan odometri (Siegwart et al., 2011, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Differential drive: non-holonomik, 2 parameter kalibrasi, ideal indoor rata.</li>
    <li>Ackermann: non-holonomik, radius belok terbatas, ideal kecepatan tinggi dan outdoor.</li>
    <li>Mecanum/Omni: holonomik penuh, selip roller tinggi, ideal manuver sempit & docking.</li>
    <li>Skid-steer/Tracked: selip belok besar, wajib IMU, ideal medan berat tidak rata.</li>
    <li>Pemilihan strategi sensor minimal tiap platform.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan arsitektur roda di awal proyek langsung menentukan kerumitan kode kinematika, akurasi odometri bawaan, dan anggaran sensor tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan utama: [Mobilitas | Akurasi Odometri | Ketahanan Medan | Kebutuhan IMU].</p>
  <ul>
    <li>Tinjau lingkungan lantai dan syarat ruang putar proyek.</li>
    <li>Cocokkan dengan keunggulan dan kelemahan masing-masing platform.</li>
    <li>Alokasikan anggaran sensor IMU/LiDAR sesuai risiko selip platform.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Platform mana yang paling sedikit membutuhkan kalibrasi ulang akibat selip samping dan paling sederhana untuk robot edukasi indoor? Kunci jawaban: Differential drive dua roda penggerak dengan caster bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman akhir atas Bab 3 sampai Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan desain sistem baru pada proyek robotika mendatang.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih platform berdasarkan tampilan semata tanpa mempertimbangkan akurasi odometri dan kebutuhan ruang manuver.</p>
  </details>

  <details>
  <summary><h3>D. Batas kinematika menuju dinamika robot bergerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi ketika model kinematika murni tidak lagi cukup sehingga pengaruh massa, inersia, dan gesekan ban dinamis perlu dipertimbangkan (Siciliano et al., 2010, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan tinggi dengan percepatan lateral besar (timbul sudut selip ban).</li>
    <li>Medan miring menanjak atau menurun (gaya berat m g sin alpha).</li>
    <li>Muatan sangat berat yang mengubah titik pusat massa dan traksi roda.</li>
    <li>Kontrol torsi langsung pada motor dengan penggerak daya besar.</li>
    <li>Kaitan konseptual dengan persamaan Lagrange/Newton-Euler di Buku 30.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinematika dan odometri bekerja luar biasa baik selama ban tidak selip; begitu gaya sentrifugal atau kemiringan melampaui traksi ban, pemodelan dinamika wajib masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kecepatan menikung tanpa selip: v_max = sqrt(mu * g * R).</p>
  <ul>
    <li>Evaluasi rasio percepatan lateral terhadap koefisien gesek ban-lantai.</li>
    <li>Periksa kebutuhan torsi motor menanjak tanjakan maksimum.</li>
    <li>Pertimbangkan kendali dinamik bila beroperasi di dekat batas traksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Robot melaju di jalan basah (mu = 0,3) dan harus melewati tikungan berjari-jari R = 3,0 m (g = 9,81 m/s^2). Hitung kecepatan maksimum sebelum mulai selip ke samping. Kunci jawaban: v_max = sqrt(0,3 * 9,81 * 3,0) = sqrt(8,829) = 2,97 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghubung konseptual ke studi dinamika kendaraan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 30 (dinamika manipulator) dengan dinamika wahana bergerak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan model kinematika kecepatan rendah pada robot balap atau truk otonom berkecepatan tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi akhir: spesifikasi sistem navigasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dokumen spesifikasi teknis ringkas satu halaman untuk sistem kinematika, odometri, dan lokalisasi sebuah robot bergerak baru (Siegwart et al., 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan jenis platform roda dan parameter geometri dasar (r, L, atau l).</li>
    <li>Target resolusi encoder dan frekuensi pencuplikan odometri.</li>
    <li>Rencana prosedur kalibrasi UMBmark dan skala jarak.</li>
    <li>Paket sensor tambahan (IMU, LiDAR, kamera/RTK) beserta alasan pemilihannya.</li>
    <li>Arsitektur perangkat lunak lokalisasi (EKF + AMCL/SLAM) dan target akurasi akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi yang ringkas dan terukur menyatukan seluruh konsep Buku 31 menjadi rancangan siap bangun dan siap uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format spesifikasi: [Platform | Parameter | Sensor | Kalibrasi | Fusi & Peta | Target Akurasi | Safety].</p>
  <ul>
    <li>Tentukan skenario misi dan lingkungan operasi utama.</li>
    <li>Isi tiap baris spesifikasi dengan angka target realistis.</li>
    <li>Verifikasi bahwa batas keselamatan dan laju pembaruan konsisten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk robot pengantar makanan restoran di lantai keramik rata, tentukan pasangan sensor lokalisasi paling efisien secara biaya dan keandalan. Kunci jawaban: Differential drive + encoder roda + IMU 6-sumbu + LiDAR 2D planar (AMCL) ditambah bumper/ultrasonik pengaman kaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perancangan tingkat sistem penutup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang spesifikasi navigasi tanpa mencantumkan target akurasi numerik dan prosedur pengujian kalibrasinya.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Siegwart, R., Nourbakhsh, I. R., &amp; Scaramuzza, D. (2011). <em>Introduction to Autonomous Mobile Robots</em> (ed. ke-2). MIT Press. <a href="https://books.google.co.id/books?id=gUbQ9_weg88C">https://books.google.co.id/books?id=gUbQ9_weg88C</a></li>
  <li>Lynch, K. M., &amp; Park, F. C. (2017). <em>Modern Robotics: Mechanics, Planning, and Control</em>. Cambridge University Press. <a href="https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6">https://www.cambridge.org/core/books/modern-robotics/57C3BB1C6D5CB40320FA96E5FA3BCEC6</a></li>
  <li>Siciliano, B., Sciavicco, L., Villani, L., &amp; Oriolo, G. (2010). <em>Robotics: Modelling, Planning and Control</em>. Springer. <a href="https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC">https://books.google.com/books/about/Robotics.html?id=jPCAFmE-logC</a></li>
</ul>
